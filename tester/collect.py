"""Entry points:
    python -m tester.collect seed     one-time: download ~58 days of bars and replay them through every tester
    python -m tester.collect live     every 15 min in market hours: log what each tester would do on the newest bars
    python -m tester.collect live5    every 5 min in market hours: the 5-minute layer (tester/fivemin.py)
    python -m tester.collect settle   after the close: store the day's bars, simulate exits, update the reports
"""
import json
import os
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import yfinance as yf

from . import core, engine, fivemin, plan, quotes, report, schwab
from .variants import VARIANTS

ROOT = Path(__file__).resolve().parent.parent
DATA, BARS, LIVE, TRADES, REPORTS = (ROOT / "data", ROOT / "data" / "bars", ROOT / "data" / "live",
                                     ROOT / "data" / "trades", ROOT / "reports")
UNIVERSE = ROOT / "universe.txt"
SEED_PERIOD, FRESH_PERIOD = "58d", "5d"


# ---------------- Data ----------------
def universe():
    out = []
    for line in UNIVERSE.read_text().splitlines():
        t = line.split("#")[0].strip().upper().replace(".", "-")
        if t:
            out.append(t)
    return list(dict.fromkeys(out))


def use_schwab():
    """DATA_SOURCE=schwab switches the bar source; the default stays Yahoo so nothing changes until you flip it."""
    if os.environ.get("DATA_SOURCE", "").lower() != "schwab":
        return False
    if not schwab.configured():
        print("DATA_SOURCE=schwab but the SCHWAB_* secrets are missing: using Yahoo")
        schwab.AUTH_FAILED = True
    return not schwab.AUTH_FAILED


def fetch_minutes(tickers, minutes, days):
    """Bars at any size: Schwab if enabled (falls back to Yahoo if Schwab auth fails), else Yahoo."""
    if use_schwab():
        try:
            return schwab.fetch_bars(tickers, minutes, days, core.regular_et)
        except schwab.SchwabAuthError as e:
            print("SCHWAB AUTH FAILED, falling back to Yahoo:", e)
    return yahoo(tickers, f"{min(days, 58)}d", minutes=minutes)


def fetch(tickers, period, chunk=25, minutes=15):
    if use_schwab():
        return fetch_minutes(tickers, minutes, int(period.rstrip("d")))
    return yahoo(tickers, period, chunk, minutes)


def yahoo(tickers, period, chunk=25, minutes=15):
    out = {}
    todo = list(tickers)
    for attempt in range(2):
        for i in range(0, len(todo), chunk):
            batch = todo[i:i + chunk]
            try:
                h = yf.download(batch, period=period, interval=f"{minutes}m", auto_adjust=True,
                                group_by="ticker", progress=False, threads=True)
            except Exception as e:
                print("download failed:", type(e).__name__, str(e)[:100])
                continue
            for t in batch:
                try:
                    x = h[t] if isinstance(h.columns, pd.MultiIndex) else h      # one-ticker batches come back flat
                    d = core.regular_et(x.dropna(subset=["Close"]))
                    if len(d) >= 10:
                        out[t] = d
                except Exception:
                    pass
            time.sleep(1)
        todo = [t for t in tickers if t not in out]
        if not todo:
            break
        print("retrying", len(todo), "tickers with no data")
        time.sleep(5)
    if todo:
        print("no data for:", todo)
    return out


STORE_DAYS = 70          # day files read back for indicator history (>= MAX_DAYS)


def load_store(tickers):
    files = sorted(BARS.glob("*.csv.gz"))[-STORE_DAYS:]
    if not files:
        return {}
    df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    df.index = pd.to_datetime(df.pop("time"), utc=True).dt.tz_convert(core.NY)
    return {t: g.drop(columns="ticker") for t, g in df.groupby("ticker") if t in tickers}


def save_store(bars, now):
    """One immutable file per finished trading day (data/bars/YYYY-MM-DD.csv.gz), so git history stays small."""
    BARS.mkdir(parents=True, exist_ok=True)
    after_close = (now.hour * 60 + now.minute) >= (16 * 60 + 10)
    allbars = pd.concat([d.assign(ticker=t) for t, d in bars.items()])
    for day, g in allbars.groupby(allbars.index.normalize()):
        if day.date() >= now.date() and not after_close:
            continue
        f = BARS / f"{day:%Y-%m-%d}.csv.gz"
        if f.exists():
            continue
        out = g.copy()
        out.insert(0, "time", out.index.tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ"))
        out.round(4).to_csv(f, index=False)


def merged_bars(tickers, period=FRESH_PERIOD):
    store = load_store(tickers)
    missing = [t for t in tickers if t not in store]
    fresh = fetch(tickers, SEED_PERIOD if missing else period)
    bars = {}
    for t in tickers:
        parts = [x for x in (store.get(t), fresh.get(t)) if x is not None]
        if not parts:
            continue
        d = pd.concat(parts)
        bars[t] = d[~d.index.duplicated(keep="last")].sort_index()
    return bars


def sectors(tickers):
    """data/sectors.csv (ticker, sector): fetched once per ticker from Yahoo and kept in the repo."""
    f = DATA / "sectors.csv"
    known = dict(pd.read_csv(f).values) if f.exists() else {}
    todo = [t for t in tickers if known.get(t, "Unknown") in ("", "Unknown") or not isinstance(known.get(t), str)]
    for t in todo:
        try:
            s = yf.Ticker(t).info.get("sector") or "Unknown"
        except Exception:
            s = "Unknown"
        known[t] = s
        time.sleep(0.3)
    if todo:
        DATA.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(sorted(known.items()), columns=["ticker", "sector"]).to_csv(f, index=False)
        print("sectors updated:", len(todo), "looked up,", sum(known.get(t) == "Unknown" for t in todo), "unknown")
    return known


def meta():
    f = DATA / "meta.json"
    return json.loads(f.read_text()) if f.exists() else {}


def save_meta(m):
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / "meta.json").write_text(json.dumps(m, indent=1))


def market_open_now(now):
    return now.weekday() < 5 and (9 * 60 + 45) <= now.hour * 60 + now.minute <= (16 * 60 + 10)


# ---------------- live ----------------
def live():
    now = core.now_et()
    if not market_open_now(now) and not os.environ.get("FORCE_LIVE"):
        print("market closed, nothing to do:", now)
        return
    tickers = universe()
    if not list(BARS.glob("*.csv.gz")):
        print("no stored history yet - running seed first")
        seed()
    bars = merged_bars(tickers)
    panel = core.build_panel(bars, now)
    today = now.normalize()
    rows = panel[panel.date == today].copy() if len(panel) else panel
    LIVE.mkdir(parents=True, exist_ok=True)
    f = LIVE / f"{today:%Y-%m-%d}.csv"
    seen = set()
    if f.exists():
        old = pd.read_csv(f)
        seen = set(zip(old.ticker, old.end))
    last_end = rows.end.max() if len(rows) else None
    new = rows[[(t, str(e)) not in seen for t, e in zip(rows.ticker, rows.end)]] if len(rows) else rows
    flagged = 0
    if len(new):
        new = new.assign(variants=engine.live_flags(new))
        new = new[new.variants != ""]
        flagged = len(new)
        if flagged:
            cols = ["end", "ticker", "close", "dir", "setup", "opp", "sq", "mcol", "rib", "rib_1h",
                    "fired", "tight", "run_dir", "variants"]
            out = new[cols].assign(lag_min=((now - new.end).dt.total_seconds() / 60).round(0),
                                   end=new.end.astype(str), logged_at=str(now))
            out.to_csv(f, mode="a", header=not f.exists(), index=False)
    run = pd.DataFrame([dict(run_at=str(now), last_bar_end=str(last_end), tickers=int(rows.ticker.nunique()) if len(rows) else 0,
                             new_flagged=flagged)])
    run.to_csv(LIVE / "runs.csv", mode="a", header=not (LIVE / "runs.csv").exists(), index=False)
    print(f"{now:%H:%M} ET | bars through {last_end} | {flagged} new flagged rows")
    if flagged:
        print(new.sort_values("opp", ascending=False).head(10)[["ticker", "end", "dir", "opp", "variants"]].to_string(index=False))
    quotes.run(now, new if flagged else None)      # real option bid/ask for the new signals and re-quotes of earlier ones (never raises)


def live5():
    """Every 5 min in market hours: the 5-minute layer only (separate workflow, never touches the 15m scoreboard)."""
    now = core.now_et()
    if not market_open_now(now) and not os.environ.get("FORCE_LIVE"):
        print("market closed, nothing to do:", now)
        return
    fivemin.live5(now, universe(), fetch_minutes5)


def fetch_minutes5(tickers, days):
    return fetch_minutes(tickers, 5, days)


# ---------------- settle ----------------
def settle(bars=None, save=True):
    now = core.now_et()
    if bars is None:
        bars = merged_bars(universe())
    if save:
        save_store(bars, now)
    panel = core.build_panel(bars, now)
    if panel.empty:
        print("no panel (not enough data)")
        return
    m = meta()
    if "forward_start" not in m:
        m["forward_start"] = str(now.date())
        save_meta(m)
    panel["sector"] = panel.ticker.map(sectors(sorted(bars)))
    TRADES.mkdir(parents=True, exist_ok=True)
    after_close = (now.hour * 60 + now.minute) >= (16 * 60 + 10)
    quality = []
    for day in sorted(panel.date.unique()):
        d = pd.Timestamp(day)
        if d.date() >= now.date() and not after_close:
            continue
        f = TRADES / f"{d:%Y-%m-%d}.csv"
        sub = panel[panel.date == day]
        if sub.ticker.nunique() < 5:
            continue
        if f.exists():
            # testers added after this day was settled are filled in afterwards and labelled "replay"
            old = pd.read_csv(f) if f.stat().st_size > 0 else pd.DataFrame(columns=["variant"])
            missing = [v["name"] for v in VARIANTS if v["name"] not in set(old["variant"])]
            if missing:
                add = engine.run_day(sub, d.date(), "replay", only=missing)
                if len(add):
                    pd.concat([old, add], ignore_index=True).to_csv(f, index=False)
                    print(f"{d:%Y-%m-%d} backfilled {len(add)} trades for {sorted(add.variant.unique())}")
            continue
        kind = "forward" if str(d.date()) >= m["forward_start"] else "replay"
        tr = engine.run_day(sub, d.date(), kind)
        if len(tr):
            tr.to_csv(f, index=False)
        else:
            f.write_text("variant\n")
        print(f"{d:%Y-%m-%d} {kind}: {len(tr)} hypothetical trades")
        lf = LIVE / f"{d:%Y-%m-%d}.csv"
        if kind == "forward" and lf.exists():
            live_rows = pd.read_csv(lf)
            recomputed = sub.assign(variants=engine.live_flags(sub))
            recomputed = recomputed[recomputed.variants != ""]
            keys_live = set(zip(live_rows.ticker, live_rows.end))
            keys_re = set(zip(recomputed.ticker, recomputed.end.astype(str)))
            quality.append(dict(date=str(d.date()), live_rows=len(keys_live), recomputed_rows=len(keys_re),
                                matched=len(keys_live & keys_re), missed_live=len(keys_re - keys_live)))
    q_file = DATA / "quality.csv"
    if quality:
        pd.DataFrame(quality).to_csv(q_file, mode="a", header=not q_file.exists(), index=False)
    scored = plan.compute(TRADES, BARS)          # your exits: +13% target / -25% stop / time stop on every entry
    report.write_reports(TRADES, DATA, REPORTS, pd.read_csv(q_file) if q_file.exists() else None, plan=scored)
    print("reports updated")
    try:                                              # 5-minute layer: separate files, never allowed to break the 15m settle
        fivemin.settle5(now, universe(), fetch_minutes5, m, save_meta)
    except schwab.SchwabAuthError:
        pass
    except Exception as e:
        print("5m settle skipped:", type(e).__name__, str(e)[:200])
    try:
        quotes.summary(write=True)                  # reports/spreads.csv: real spreads and real round trips
    except Exception as e:
        print("quotes summary skipped:", type(e).__name__, str(e)[:100])


def seed():
    tickers = universe()
    print("seeding", len(tickers), "tickers")
    bars = merged_bars(tickers, SEED_PERIOD)
    m = meta()
    if "forward_start" not in m:
        m["forward_start"] = str(core.now_et().date())
        save_meta(m)
    settle(bars=bars, save=True)


if __name__ == "__main__":
    {"live": live, "live5": live5, "settle": settle, "seed": seed}[sys.argv[1]]()
    if schwab.AUTH_FAILED:                            # the run still finished (Yahoo fallback); fail it so GitHub e-mails you
        print("::error::Schwab refresh token expired or rejected. Re-authorize and update the SCHWAB_REFRESH_TOKEN secret.")
        sys.exit(3)
