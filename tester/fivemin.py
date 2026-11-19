"""The 5-minute layer. A separate set of testers (m5_*) that confirm the 15m/1H setup on 5m bars and enter/exit on 5m bars.

It is ADDITIVE: it writes to data/bars5, data/live5, data/trades5, data/plan5.csv.gz and reports/summary_5m.md and never touches
the 15m scoreboard, so the existing forward record is not disturbed. Its forward clock is `forward_start_5m` in data/meta.json.

How it works
  1. The 15m context (setup, direction, checklist, opp score, 1H ribbon) is the same panel as before, with today's 15m bars
     built from the 5m bars (so everything is on one data source).
  2. On every CLOSED 5m bar we add 5m ribbon / momentum / squeeze, extend the checklist from 6 to 8 checks, and compute opp5 with
     the same weights as the 15m opp (checklist/8, squeeze timing on 5m, 5m momentum, extension, volatility rank).
  3. Entry = the next 5m bar's open. Exits use YOUR plan (+13% target, -25% stop, time stop) walked on 5m bars (plan.simulate).
Everything is a model of the STOCK move converted to an option return, not real option P&L.
"""
import glob
import zlib
from pathlib import Path

import numpy as np
import pandas as pd

from . import core, plan, report
from .variants import FIRE_WINDOW, GAP_SKIP_ATR, MAX_PER_DAY, MIN_TIGHT_BARS, SCAN

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
BARS5, LIVE5, TRADES5, REPORTS = DATA / "bars5", DATA / "live5", DATA / "trades5", ROOT / "reports"
HIST_DAYS = 15            # 5m trading days kept for the indicators
SEED_DAYS, FRESH_DAYS = 20, 5
STORE15_DAYS = 70
THIN5 = 30


# ---------------- bars ----------------
def to_15m(d5):
    """15m bars (09:30-aligned) built from 5m bars; a bucket is kept only if all three 5m bars are present."""
    g = d5.resample("15min", offset="30min")
    out = g.agg({"Open": "first", "High": "max", "Low": "min", "Close": "last", "Volume": "sum"})
    out = out[g["Close"].count() == 3]
    return out.dropna(subset=["Close"])


def load_store(dirpath, days):
    files = sorted(Path(dirpath).glob("*.csv.gz"))[-days:]
    if not files:
        return {}
    df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    df.index = pd.to_datetime(df.pop("time"), utc=True).dt.tz_convert(core.NY)
    return {t: g.drop(columns="ticker") for t, g in df.groupby("ticker")}


def save_store(bars5, now):
    BARS5.mkdir(parents=True, exist_ok=True)
    after_close = (now.hour * 60 + now.minute) >= (16 * 60 + 10)
    allb = pd.concat([d.assign(ticker=t) for t, d in bars5.items()])
    for day, g in allb.groupby(allb.index.normalize()):
        if day.date() >= now.date() and not after_close:
            continue
        f = BARS5 / f"{day:%Y-%m-%d}.csv.gz"
        if f.exists():
            continue
        out = g.copy()
        out.insert(0, "time", out.index.tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ"))
        out.round(4).to_csv(f, index=False)


def merged(tickers, fetch5):
    """Stored 5m history + fresh 5m bars. fetch5(tickers, days) -> {ticker: frame}."""
    store = load_store(BARS5, HIST_DAYS)
    missing = [t for t in tickers if t not in store]
    fresh = fetch5(tickers, SEED_DAYS if missing else FRESH_DAYS)
    out = {}
    for t in tickers:
        parts = [x for x in (store.get(t), fresh.get(t)) if x is not None]
        if parts:
            d = pd.concat(parts)
            out[t] = d[~d.index.duplicated(keep="last")].sort_index()
    return out


def bars15_context(tickers, bars5):
    """15m bars for the existing panel: stored 15m history for older days, 5m-derived 15m bars from the first 5m day on."""
    store15 = _store15(tickers)
    out = {}
    for t, d5 in bars5.items():
        new = to_15m(d5)
        if new.empty:
            continue
        old = store15.get(t)
        if old is not None:
            old = old[old.index < new.index[0].normalize()]
            d = pd.concat([old, new])
        else:
            d = new
        out[t] = d[~d.index.duplicated(keep="last")].sort_index()
    return out


def _store15(tickers):
    f = sorted((DATA / "bars").glob("*.csv.gz"))[-STORE15_DAYS:]
    if not f:
        return {}
    df = pd.concat([pd.read_csv(x) for x in f], ignore_index=True)
    df.index = pd.to_datetime(df.pop("time"), utc=True).dt.tz_convert(core.NY)
    return {t: g.drop(columns="ticker") for t, g in df.groupby("ticker") if t in tickers}


# ---------------- features ----------------
def build_panel5(bars5, bars15, now):
    """One row per ticker per CLOSED 5m bar, with the 15m/1H context as of that moment (no look-ahead) and the 5m score."""
    p15 = core.build_panel(bars15, now)
    if p15.empty:
        return p15
    ctx_cols = ["ticker", "end", "setup", "dir", "chk", "agree5", "opp", "rib_1h", "atr", "sma20", "gap_atr"]
    ctx = p15[ctx_cols].rename(columns={c: c + "_15" for c in ctx_cols if c not in ("ticker", "end", "atr", "sma20", "gap_atr")})
    ctx = ctx.rename(columns={"end": "end15"})
    ctx["end"] = ctx["end15"]
    rank = ctx.sort_values("end").groupby("ticker").atr.last().rank(pct=True)
    frames = []
    for t, raw in bars5.items():
        d = core.last_days(raw, HIST_DAYS)
        f = core.build_tf(d, 5, now)
        if f is None or t not in set(ctx.ticker):
            continue
        f = f.drop(columns=["mom", "pxv", "run_aqua", "run_red"]).rename(columns={c: c + "_5" for c in ("sq", "mcol", "rib", "fired", "tight", "pre_black")})
        m = pd.merge_asof(f.sort_values("end"), ctx[ctx.ticker == t].drop(columns="ticker").sort_values("end"), on="end", direction="backward")
        m["ticker"] = t
        m["date"] = m["end"].dt.normalize()
        m["entry"] = m.groupby("date")["open"].shift(-1)           # next 5m bar's open = hypothetical fill
        m["mins"] = m["end"].dt.hour * 60 + m["end"].dt.minute
        frames.append(m)
    if not frames:
        return pd.DataFrame()
    df = pd.concat(frames, ignore_index=True)
    df = df[df.setup_15.notna() & df.atr.notna() & df.sma20.notna()].copy()
    df["atr_rank"] = df.ticker.map(rank).fillna(0.5)
    return score5(df)


def score5(df):
    dr = df["dir_15"]
    agree = ((dr == 1) & (df.rib_5 == "lime")) | ((dr == -1) & (df.rib_5 == "red"))      # 5m ribbon agrees with the trade side
    mom = df.mcol_5 == np.where(dr == 1, "aqua", "red")                                     # 5m momentum bar in the trade direction
    df["agree5m"], df["mom5m"] = agree, mom
    chk8 = df.chk_15 + agree.astype(int) + mom.astype(int)                                 # 6 checks on 15m/1H + 2 on 5m
    comp = df.sq_5.map({"orange": 25, "red": 20, "black": 10}).fillna(0).values
    real = df.fired_5.notna() & (df.tight_5 >= MIN_TIGHT_BARS)
    fire = np.where(~real, 0, np.where(df.fired_5 <= FIRE_WINDOW // 2, 25, np.where(df.fired_5 <= FIRE_WINDOW, 20,
                    np.where(df.fired_5 <= 2 * FIRE_WINDOW, 10, 0))))
    e = dr * (df.close / df.sma20 - 1) * 100
    ext = np.where(e.isna(), 0, np.where(e <= df.atr, 15, np.where(e <= 2 * df.atr, 8, 0)))
    xs = np.column_stack([chk8 / 8, np.maximum(comp, fire) / 25, mom.astype(float), ext / 15, df.atr_rank.values])
    df["chk8"] = chk8
    df["opp5"] = xs @ core.CUR_W
    df["setup5"] = df.setup_15.astype(bool) & agree & mom
    df["hot_fire5"] = (df.fired_5 <= FIRE_WINDOW) & (df.tight_5 >= MIN_TIGHT_BARS)
    return df


# ---------------- testers ----------------
def _rib_dir(df):
    return np.where(df.rib_1h_15 == "lime", 1, -1)


V5 = [
    dict(name="m5_parent_15m", group="5m vs 15m", mask=lambda d: d.setup_15.astype(bool) & (d.opp_15 >= 70), key="opp_15",
         note="the old 15m rule (setup and opp>=70) entered on the first 5m bar: the like-for-like parent"),
    dict(name="m5_confirm", group="5m confirm", mask=lambda d: d.setup5 & (d.opp5 >= 70), key="opp5"),
    dict(name="m5_opp85", group="5m confirm", mask=lambda d: d.setup5 & (d.opp5 >= 85), key="opp5"),
    dict(name="m5_fire", group="5m confirm", mask=lambda d: (d.agree5_15 >= 4) & (d.dir_15 == _rib_dir(d)) & d.hot_fire5 & d.agree5m, key="opp5"),
    dict(name="control_random", group="control", mask=lambda d: np.ones(len(d), bool), rand=True, dirfn=_rib_dir, key="opp5"),
]


def _mask(df, v):
    m = np.asarray(v["mask"](df), bool) & df.mins.between(*SCAN).values
    return m & (df.gap_atr <= GAP_SKIP_ATR).values


def live_flags(df):
    names = np.array([v["name"] for v in V5])
    hits = np.column_stack([_mask(df, v) for v in V5])
    return [",".join(names[r]) for r in hits]


def _pick(df, v, day):
    m = _mask(df, v) & df.entry.notna().values
    if not m.any():
        return df.iloc[0:0].assign(side=[])
    side = np.asarray(v["dirfn"](df)) if v.get("dirfn") else df["dir_15"].values
    c = df[m].assign(side=side[m])
    if v.get("rand"):
        c = c.assign(key=np.random.default_rng(zlib.crc32(f"5m{day}".encode())).random(len(c)))
    else:
        c = c.assign(key=c[v["key"]])
    c = c.sort_values(["end", "key"], ascending=[True, False])
    taken, out = set(), []
    for idx, r in zip(c.index, c.itertuples()):
        if len(out) >= MAX_PER_DAY:
            break
        if r.ticker in taken:
            continue
        taken.add(r.ticker)
        out.append(idx)
    return c.loc[out]


def run_day(day_df, day, kind):
    rows = []
    for v in V5:
        for _, r in _pick(day_df, v, day).iterrows():
            rows.append(dict(date=day, kind=kind, variant=v["name"], group=v["group"], ticker=r.ticker,
                             side="CALL" if int(r.side) == 1 else "PUT", decision_end=r.end, entry=r.entry,
                             atr_pct=r.atr, opp5=round(r.opp5, 1), opp15=round(r.opp_15, 1), chk8=int(r.chk8),
                             setup5=bool(r.setup5), sq5=r.sq_5, mcol5=r.mcol_5, rib5=r.rib_5, rib_1h=r.rib_1h_15))
    return pd.DataFrame(rows)


# ---------------- entry points (called from collect.py) ----------------
def live5(now, tickers, fetch5):
    bars5 = merged(tickers, fetch5)
    panel = build_panel5(bars5, bars15_context(tickers, bars5), now)
    LIVE5.mkdir(parents=True, exist_ok=True)
    today = now.normalize()
    rows = panel[panel.date == today].copy() if len(panel) else panel
    f = LIVE5 / f"{today:%Y-%m-%d}.csv"
    seen = set()
    if f.exists():
        old = pd.read_csv(f)
        seen = set(zip(old.ticker, old.end))
    new = rows[[(t, str(e)) not in seen for t, e in zip(rows.ticker, rows.end)]] if len(rows) else rows
    flagged = 0
    if len(new):
        new = new.assign(variants=live_flags(new))
        new = new[new.variants != ""]
        flagged = len(new)
        if flagged:
            cols = ["end", "ticker", "close", "dir_15", "setup5", "opp5", "opp_15", "chk8", "sq_5", "mcol_5", "rib_5", "variants"]
            out = new[cols].assign(lag_min=((now - new.end).dt.total_seconds() / 60).round(0), end=new.end.astype(str), logged_at=str(now))
            out.to_csv(f, mode="a", header=not f.exists(), index=False)
    last_end = rows.end.max() if len(rows) else None
    pd.DataFrame([dict(run_at=str(now), last_bar_end=str(last_end), tickers=int(rows.ticker.nunique()) if len(rows) else 0,
                       new_flagged=flagged)]).to_csv(LIVE5 / "runs5.csv", mode="a", header=not (LIVE5 / "runs5.csv").exists(), index=False)
    print(f"{now:%H:%M} ET | 5m bars through {last_end} | {flagged} new flagged rows")
    return panel


def settle5(now, tickers, fetch5, meta, save_meta):
    bars5 = merged(tickers, fetch5)
    save_store(bars5, now)
    panel = build_panel5(bars5, bars15_context(tickers, bars5), now)
    if panel.empty:
        print("5m: no panel (not enough data)")
        return
    if "forward_start_5m" not in meta:
        meta["forward_start_5m"] = str(now.date())
        save_meta(meta)
    TRADES5.mkdir(parents=True, exist_ok=True)
    after_close = (now.hour * 60 + now.minute) >= (16 * 60 + 10)
    for day in sorted(panel.date.unique()):
        d = pd.Timestamp(day)
        f = TRADES5 / f"{d:%Y-%m-%d}.csv"
        if f.exists() or (d.date() >= now.date() and not after_close):
            continue
        sub = panel[panel.date == day]
        if sub.ticker.nunique() < 5:
            continue
        kind = "forward" if str(d.date()) >= meta["forward_start_5m"] else "replay"
        tr = run_day(sub, d.date(), kind)
        (tr.to_csv(f, index=False) if len(tr) else f.write_text("variant\n"))
        print(f"5m {d:%Y-%m-%d} {kind}: {len(tr)} hypothetical trades")
    P = plan.compute(TRADES5, BARS5, bar_min=5)
    write_report(P)


def write_report(P):
    REPORTS.mkdir(parents=True, exist_ok=True)
    if P is None or P.empty:
        return
    P.to_csv(DATA / "plan5.csv.gz", index=False)
    s = report.summarize_plan(P)
    s["verdict"] = [report.plan_verdict(r) if r.n else "no closed trades" for r in s.itertuples()]
    cols = ["variant", "n", "pending", "days", "win_pct", "win_lo", "win_hi", "be_win", "avg_ret", "vs_control", "target_pct", "stop_pct", "time_pct", "p_luck", "verdict"]
    out = ["# 5-minute layer (m5_*): scored with your exit plan, entries and exits on 5m bars", "",
           "Separate from the 15m scoreboard. Option return is MODELLED from the stock move (see README), not real option P&L.",
           "`m5_parent_15m` is the old 15m rule entered on 5m bars: a 5m variant only adds value if it beats it AND `control_random`.", ""]
    for kind in ("forward", "replay"):
        for prof in sorted(s.profile.unique()):
            g = s[(s.kind == kind) & (s.profile == prof)]
            if len(g):
                out += [f"## {kind.title()} - profile {prof}", "", report.md(g[[c for c in cols if c in g.columns]]), ""]
    (REPORTS / "summary_5m.md").write_text("\n".join(out))
    print("5m report updated")
