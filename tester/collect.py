"""Entry points:
    python -m tester.collect seed     one-time: download ~58 days of bars and replay them through every tester
    python -m tester.collect live     every 15 min in market hours: log what each tester would do on the newest bars
    python -m tester.collect settle   after the close: store the day's bars, simulate exits, update the reports
    python -m tester.collect settle5  only the 5-minute part: store 5-minute bars and rebuild reports/confirm5.md
    python -m tester.collect settle2  only plan v2: rebuild reports/plan2.md (6% spread rule + mid-limit entry on real quotes)
"""
import json
import os
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import yfinance as yf

from . import confirm5, core, engine, plan, plan2, quotes, report, schwab
from .variants import VARIANTS

ROOT = Path(__file__).resolve().parent.parent
DATA, BARS, LIVE, TRADES, REPORTS = (ROOT / "data", ROOT / "data" / "bars", ROOT / "data" / "live",
                                     ROOT / "data" / "trades", ROOT / "reports")
BARS5 = ROOT / "data" / "bars5"            # the same day files, 5-minute bars (see tester/confirm5.py)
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


SOURCES = {}             # interval -> {ticker: "schwab" | "yahoo"}: where each ticker's fresh bars came from in this run
RETRY_MAX = 60           # a Schwab retry for the tickers it missed, only when it answered most of them (so a dead token is not retried)


def fetch(tickers, period, chunk=25, interval="15m"):
    out, src = {}, {}
    if interval in ("5m", "15m") and schwab.available():          # real-time Schwab bars first; Yahoo (delayed) is the last resort
        days, minutes = int(str(period).rstrip("d")), int(interval[:-1])
        try:
            out = schwab.fetch(tickers, days, minutes)
            miss = [t for t in tickers if t not in out]
            if out and miss and len(miss) <= RETRY_MAX:             # one more try before any ticker is read from Yahoo
                print(f"Schwab retry for {len(miss)} tickers")
                time.sleep(2)
                out.update(schwab.fetch(miss, days, minutes))
        except Exception as e:
            print("Schwab failed:", type(e).__name__, str(e)[:120], "-> using Yahoo")
            out = {}
        src = {t: "schwab" for t in out}
    todo = [t for t in tickers if t not in out]
    if not todo:
        SOURCES[interval] = src
        return out
    for attempt in range(2):
        for i in range(0, len(todo), chunk):
            batch = todo[i:i + chunk]
            try:
                h = yf.download(batch, period=period, interval=interval, auto_adjust=True,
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
                        src[t] = "yahoo"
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
    SOURCES[interval] = src
    return out


def source_share(interval="15m"):
    """(share of tickers whose fresh bars came from Schwab, number of tickers) for the last fetch of that interval in this run."""
    s = SOURCES.get(interval, {})
    return (sum(v == "schwab" for v in s.values()) / len(s) if s else 0.0), len(s)


def log_sources(now, stage, only=None):
    """data/sources.csv: one row per run and interval, so the dashboard can show how much of every day was real-time Schwab data."""
    rows = []
    for iv, s in SOURCES.items():
        if only and iv != only:
            continue
        n_s = sum(v == "schwab" for v in s.values())
        rows.append(dict(logged_at=str(now), stage=stage, interval=iv, tickers=len(s), schwab=n_s, yahoo=len(s) - n_s,
                         schwab_share=round(n_s / len(s), 3) if s else 0.0))
    if rows:
        f = DATA / "sources.csv"
        DATA.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(rows).to_csv(f, mode="a", header=not f.exists(), index=False)


def mark_schwab_era(now):
    """meta.schwab_start = the first settled day whose bars were (at least) 90% real-time Schwab. Trades from that day on are also scored as kind 'forward_schwab'."""
    m = meta()
    share, n = source_share("15m")
    if "schwab_start" not in m and n >= 100 and share >= 0.9 and (now.hour * 60 + now.minute) >= (16 * 60 + 10):
        m["schwab_start"] = str(now.date())
        save_meta(m)
        print("Schwab era starts", m["schwab_start"])


STORE_DAYS = 70          # day files read back for indicator history (>= MAX_DAYS)


def load_store(tickers, folder=None):
    files = sorted((folder or BARS).glob("*.csv.gz"))[-STORE_DAYS:]
    if not files:
        return {}
    df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    df.index = pd.to_datetime(df.pop("time"), utc=True).dt.tz_convert(core.NY)
    return {t: g.drop(columns="ticker") for t, g in df.groupby("ticker") if t in tickers}


def save_store(bars, now, folder=None):
    """One immutable file per finished trading day (data/bars/YYYY-MM-DD.csv.gz), so git history stays small."""
    folder = folder or BARS
    folder.mkdir(parents=True, exist_ok=True)
    after_close = (now.hour * 60 + now.minute) >= (16 * 60 + 10)
    allbars = pd.concat([d.assign(ticker=t) for t, d in bars.items()])
    for day, g in allbars.groupby(allbars.index.normalize()):
        if day.date() >= now.date() and not after_close:
            continue
        f = folder / f"{day:%Y-%m-%d}.csv.gz"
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


def merged_bars5(tickers, period=FRESH_PERIOD):
    """5-minute twin of merged_bars: stored day files + a fresh Yahoo download (Yahoo keeps ~60 days of 5-minute bars, so the first run fills ~58 days)."""
    store = load_store(tickers, BARS5)
    missing = [t for t in tickers if t not in store]
    fresh = fetch(tickers, SEED_PERIOD if missing else period, interval="5m")
    bars = {}
    for t in tickers:
        parts = [x for x in (store.get(t), fresh.get(t)) if x is not None]
        if parts:
            d = pd.concat(parts)
            bars[t] = d[~d.index.duplicated(keep="last")].sort_index()
    return bars


def settle5():
    """Stores the day's 5-minute bars and re-scores every settled 15-minute entry with the 5-minute confirmation (tester/confirm5.py). Never raises."""
    try:
        now = core.now_et()
        bars5 = merged_bars5(universe())
        log_sources(now, "settle5", "5m")
        if bars5:
            save_store(bars5, now, BARS5)
        confirm5.run(TRADES, BARS5, DATA, REPORTS, now)
    except Exception as e:
        print("5-minute confirmation skipped:", type(e).__name__, str(e)[:160])


def settle2():
    """Plan v2: the 6% spread rule + mid-limit entry scored on the real entry quotes (tester/plan2.py). Needs the 5-minute bars stored by settle5. Never raises."""
    try:
        plan2.run(TRADES, BARS5, DATA / "quotes", DATA, REPORTS, core.now_et())
    except Exception as e:
        print("plan v2 skipped:", type(e).__name__, str(e)[:160])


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


def schwab_alert(now):
    """Yahoo is the last resort. When Schwab answered less than half of the tickers (dead or missing token), say so loudly ONCE a day: the job ends with an
    error AFTER all data is saved, which makes GitHub email you. Re-authorise Schwab and update SCHWAB_REFRESH_TOKEN."""
    share, n = source_share("15m")
    if schwab.available() and n and share >= 0.5:
        return
    f = DATA / "schwab_alert.txt"
    today = str(now.date())
    if f.exists() and f.read_text().strip() == today:
        return
    f.write_text(today)
    why = "the Schwab secrets are not set" if not schwab.available() else f"Schwab answered only {share:.0%} of {n} tickers"
    print(f"::error::Schwab real-time data is not being used ({why}). Tester is on delayed Yahoo data. Re-authorise Schwab and update SCHWAB_REFRESH_TOKEN.")
    sys.exit(3)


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
            bsrc = SOURCES.get("15m", {})
            out = new[cols].assign(lag_min=((now - new.end).dt.total_seconds() / 60).round(0),
                                   end=new.end.astype(str), logged_at=str(now),
                                   bar_source=new.ticker.map(bsrc).fillna("stored"))
            if f.exists():                                  # files written before the source tag existed get the new column (old rows: "unknown")
                old = pd.read_csv(f)
                if "bar_source" not in old.columns:
                    old.assign(bar_source="unknown").to_csv(f, index=False)
            out.to_csv(f, mode="a", header=not f.exists(), index=False)
    run = pd.DataFrame([dict(run_at=str(now), last_bar_end=str(last_end), tickers=int(rows.ticker.nunique()) if len(rows) else 0,
                             new_flagged=flagged)])
    run.to_csv(LIVE / "runs.csv", mode="a", header=not (LIVE / "runs.csv").exists(), index=False)
    print(f"{now:%H:%M} ET | bars through {last_end} | {flagged} new flagged rows")
    if flagged:
        print(new.sort_values("opp", ascending=False).head(10)[["ticker", "end", "dir", "opp", "variants"]].to_string(index=False))
    quotes.run(now, new if flagged else None)      # real option bid/ask for the new signals and re-quotes of earlier ones (never raises)
    log_sources(now, "live", "15m")
    schwab_alert(now)


# ---------------- settle ----------------
def settle(bars=None, save=True):
    now = core.now_et()
    if bars is None:
        bars = merged_bars(universe())
    if save:
        save_store(bars, now)
    log_sources(now, "settle", "15m")
    mark_schwab_era(now)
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
    try:
        quotes.summary(write=True)                  # reports/spreads.csv: real spreads and real round trips
    except Exception as e:
        print("quotes summary skipped:", type(e).__name__, str(e)[:100])
    settle5()                                       # 5-minute bars + the 5-minute confirmation scoreboard (reports/confirm5.md)
    settle2()                                       # 6% spread rule + mid-limit entry on real quotes (reports/plan2.md)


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
    {"live": live, "settle": settle, "seed": seed, "settle5": settle5, "settle2": settle2}[sys.argv[1]]()
