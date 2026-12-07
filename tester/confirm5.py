"""Five-minute confirmation AFTER the 15-minute signal.

Why: every tester so far reads only 15-minute bars. The plan is: the 15-minute chart gives the signal, then the 5-minute chart decides whether and
when to enter. This layer re-uses every settled 15-minute entry in data/trades and asks one question for each signal:
"what if I had waited for the 5-minute chart to agree, and what if it never did?"

Rule (fixed before any result, the same for every tester; D = +1 for a call, -1 for a put):
  The 15-minute signal bar ends at T. The next two 5-minute bars AFTER the signal are looked at in turn: the one ending at T+5 minutes, then the one ending at
  T+10 (so the longest wait is 10 minutes). A 5-minute bar CONFIRMS when, in the trade direction:
      FULL  = 5-minute trend ribbon on the side (lime for calls, red for puts)  AND  5-minute momentum bar in the direction (aqua / red)
              AND  5-minute squeeze fresh (orange/red now, or fired within 4 bars after >= 4 orange/red bars: the same "fresh" as the 15-minute checklist)
      LITE  = ribbon and momentum only (no squeeze condition). Secondary, shown for information.
  Entry (always the next 5-minute open, scored on 5-minute bars):
      immediate     at T, no 5-minute condition (what the 15-minute tester assumes, but scored on 5-minute bars)
      confirm       at the open after the FIRST confirming 5-minute bar (so at T+5 or T+10 minutes)
      not_confirmed signals where no bar confirmed: entered at T+10 minutes anyway (same waiting time, no confirmation), the matched control
  The question is confirm versus not_confirmed (same signals, same plan, same delay). A paired-by-day sign-flip test is used; only FORWARD days count.

Exits are the plan.py exits, simulated on 5-minute bars (intra-bar path is finer than on 15-minute bars). Two plans are scored:
  plan13  the plan the 15-minute scoreboard uses (+13% target, -25% stop, 2 days for A / 7 days for B)
  plan15  your current rules where the tester can model them: +15% target, -25% stop, 1-day maximum (limit-only exits and the 6% spread filter need real quotes and are NOT modelled)

Outputs: data/confirm5.csv.gz (every simulated trade), data/confirm5_summary.csv, reports/confirm5.md
"""
import glob
import json
from pathlib import Path

import numpy as np
import pandas as pd

from . import core, plan, report
from .variants import NO_ENTRY_WEEKDAYS, PLAN

BAR_MIN = 5
WAIT_OFFSETS = (1, 2)         # the next two 5-minute bars AFTER the signal: bars ending at T+5 and T+10 minutes (entry at that bar's close = the next open)
THIN_TRADES, THIN_DAYS = 30, 8
N_FLIPS = 20000
PLANS = {
    "plan13": {k: dict(v) for k, v in PLAN.items()},
    "plan15": {"A": dict(label="7 DTE, 1-day max, +15%", days=1, lev=16.0, theta=6.5, target=15.0),
               "B": dict(label="21 DTE, 1-day max, +15%", days=1, lev=10.0, theta=2.3, target=15.0)},
}
STORE_DAYS = 70


# ---------------- data ----------------
def load_frames(bars5_dir, tickers=None, last_n=STORE_DAYS):
    """data/bars5/*.csv.gz -> {ticker: OHLCV DataFrame in ET} (the format core.build_tf expects)."""
    files = sorted(glob.glob(str(Path(bars5_dir) / "*.csv.gz")))[-last_n:]
    if not files:
        return {}
    df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    df.index = pd.to_datetime(df.pop("time"), utc=True).dt.tz_convert(core.NY)
    return {t: g.drop(columns="ticker") for t, g in df.groupby("ticker") if tickers is None or t in tickers}


def features(frames, now):
    """Per ticker: 5-minute ribbon / momentum colour / fresh-squeeze at every closed 5-minute bar, keyed by bar END in UTC."""
    out = {}
    for t, raw in frames.items():
        d = core.last_days(raw)
        if len(d) < 200:
            continue
        f = core.build_tf(d, BAR_MIN, now)
        if f is None or not len(f):
            continue
        fresh = (f.sq.isin(["orange", "red"]) | ((f.fired <= core.FIRE_WINDOW) & (f.tight >= core.MIN_TIGHT_BARS))).values
        ends = pd.DatetimeIndex(f["end"]).tz_convert("UTC")
        out[t] = dict(pos={e: i for i, e in enumerate(ends)}, rib=f["rib"].values, mcol=f["mcol"].values, fresh=fresh)
    return out


def bar_flags(F, tk, t_utc, side):
    """[(lite, full)] for the decision bars in WAIT_OFFSETS (None, None when the bar is missing)."""
    f = F.get(tk)
    out = []
    for o in WAIT_OFFSETS:
        i = f["pos"].get(t_utc + pd.Timedelta(minutes=BAR_MIN * o)) if f else None
        if i is None:
            out.append((None, None))
            continue
        lite = bool(f["rib"][i] == ("lime" if side == 1 else "red") and f["mcol"][i] == ("aqua" if side == 1 else "red"))
        out.append((lite, bool(lite and f["fresh"][i])))
    return out


def first_confirm(flags, level):
    """Offset (in 5-minute bars after T, from WAIT_OFFSETS) of the first confirming bar for level 'lite' or 'full', else None. A missing bar never confirms."""
    k = 0 if level == "lite" else 1
    for o, fl in zip(WAIT_OFFSETS, flags):
        if fl[k]:
            return o
    return None


# ---------------- scoring ----------------
def load_signals(trades_dir):
    files = [f for f in sorted(glob.glob(str(Path(trades_dir) / "*.csv"))) if Path(f).stat().st_size > 20]
    frames = [pd.read_csv(f, usecols=["date", "kind", "variant", "group", "ticker", "side", "decision_end"]) for f in files]
    frames = [f for f in frames if len(f)]
    if not frames:
        return pd.DataFrame()
    tr = pd.concat(frames, ignore_index=True)
    tr = tr[tr["group"] != "exit rule"]
    return tr[~pd.to_datetime(tr["date"]).dt.weekday.isin(NO_ENTRY_WEEKDAYS)].reset_index(drop=True)


def compute(trades_dir, bars5_dir, now=None, feats=None, bars=None):
    """One row per (signal, plan, profile, level, arm). Signals are the settled 15-minute entries of every tester."""
    now = core.now_et() if now is None else now
    tr = load_signals(trades_dir)
    if tr.empty:
        return pd.DataFrame()
    bars = plan.load_bars(bars5_dir) if bars is None else bars
    if feats is None:
        feats = features(load_frames(bars5_dir, set(tr["ticker"])), now)
    cache, rows = {}, []

    def sim(tk, start, side, pname, prof):
        b = bars[tk]
        i = b["index"].get(start)
        if i is None:
            return None
        key = (tk, start, side, pname, prof)
        if key not in cache:
            res = plan.simulate(b, i, side, PLANS[pname][prof], bar_min=BAR_MIN)
            cache[key] = (b["open"][i], res)
        return cache[key]

    for r in tr.itertuples():
        if r.ticker not in bars or r.ticker not in feats:
            continue
        t_utc = pd.Timestamp(r.decision_end).tz_convert("UTC")
        side = 1 if r.side == "CALL" else -1
        flags = bar_flags(feats, r.ticker, t_utc, side)
        if all(f[0] is None for f in flags):
            continue                                            # no 5-minute data for this signal
        base = dict(date=r.date, kind=r.kind, variant=r.variant, group=r.group, ticker=r.ticker, side=r.side, signal_end=r.decision_end)
        last = WAIT_OFFSETS[-1]
        for pname in PLANS:
            for prof in PLANS[pname]:
                arms = [("all", "immediate", 0)]
                for level in ("full", "lite"):
                    o = first_confirm(flags, level)
                    arms.append((level, "confirm", o) if o is not None else (level, "not_confirmed", last))
                for level, arm, o in arms:
                    start = t_utc + pd.Timedelta(minutes=BAR_MIN * o)
                    s = sim(r.ticker, start, side, pname, prof)
                    if s is None:
                        continue
                    entry, res = s
                    rows.append(dict(base, plan=pname, profile=prof, level=level, arm=arm, offset_min=BAR_MIN * o,
                                     entry=entry, reason=res["reason"], ret_pct=res["ret_pct"], days_held=res["days"], exit_time=res["exit_time"]))
    return pd.DataFrame(rows)


# ---------------- statistics ----------------
def flip_p(x, seed=7):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    if len(x) < THIN_DAYS:
        return np.nan
    s = np.random.default_rng(seed).choice(np.array([-1.0, 1.0], dtype=np.float32), size=(N_FLIPS, len(x)))
    return float((1 + (np.abs((s * x.astype(np.float32)).mean(axis=1)) >= abs(x.mean()) - 1e-9).sum()) / (N_FLIPS + 1))


def _stat(g):
    g = g[g.reason != "pending"]
    return dict(n=len(g), avg=g.ret_pct.mean() if len(g) else np.nan, win=100 * (g.ret_pct > 0).mean() if len(g) else np.nan)


def summarize(df):
    """Rows per (kind, plan, profile, level, variant) plus a pooled 'ALL signals (unique)' row that counts each signal once."""
    if df.empty:
        return pd.DataFrame()
    df = df[df.reason != "pending"].copy()
    df["sig"] = df["date"] + "|" + df["ticker"] + "|" + df["signal_end"] + "|" + df["side"]
    out = []
    pooled = df.drop_duplicates(["kind", "sig", "plan", "profile", "level", "arm"]).assign(variant="ALL signals (unique)")
    for (kind, pname, prof), blk in pd.concat([df, pooled]).groupby(["kind", "plan", "profile"]):
        imm = blk[blk.arm == "immediate"]
        for variant, g in blk.groupby("variant"):
            gi = imm[imm.variant == variant]
            for level in ("full", "lite"):
                gl = g[g.level == level]
                c, nc = gl[gl.arm == "confirm"], gl[gl.arm == "not_confirmed"]
                si, sc, sn = _stat(gi), _stat(c), _stat(nc)
                dd = (c.groupby("date").ret_pct.mean() - nc.groupby("date").ret_pct.mean()).dropna()
                diff = sc["avg"] - sn["avg"] if sc["n"] and sn["n"] else np.nan
                p = flip_p(dd.values)
                nsig = sc["n"] + sn["n"]
                if kind not in ("forward", "forward_schwab"):
                    verdict = "replay (not scored)"
                elif sc["n"] < THIN_TRADES or sn["n"] < THIN_TRADES or len(dd) < THIN_DAYS:
                    verdict = "too thin"
                elif diff > 0 and p < 0.05 and sc["avg"] > 0:
                    verdict = "5m filter helps"
                elif diff > 0 and p < 0.05:
                    verdict = "better than unconfirmed, still negative"
                else:
                    verdict = "no gain"
                out.append(dict(kind=kind, plan=pname, profile=prof, level=level, variant=variant, days=len(dd), signals=nsig,
                                confirm_rate=100 * sc["n"] / nsig if nsig else np.nan,
                                n_immediate=si["n"], avg_immediate=si["avg"], win_immediate=si["win"],
                                n_confirm=sc["n"], avg_confirm=sc["avg"], win_confirm=sc["win"],
                                n_not_confirmed=sn["n"], avg_not_confirmed=sn["avg"], win_not_confirmed=sn["win"],
                                confirm_minus_not=diff, p_luck=p, verdict=verdict))
    return pd.DataFrame(out)


def write_reports(df, data_dir, reports_dir):
    data_dir, reports_dir = Path(data_dir), Path(reports_dir)
    data_dir.mkdir(parents=True, exist_ok=True)
    reports_dir.mkdir(parents=True, exist_ok=True)
    df.assign(exit_time=df.exit_time.astype(str)).round(4).to_csv(data_dir / "confirm5.csv.gz", index=False)
    try:
        start = json.loads((data_dir / "meta.json").read_text()).get("schwab_start")
    except Exception:
        start = None
    s = summarize(report.add_era(df, start, report.schwab_days(data_dir)))          # adds kind 'forward_schwab' (real-time Schwab days only) next to 'forward' (all forward days)
    s.round(3).to_csv(data_dir / "confirm5_summary.csv", index=False)
    L = ["# Five-minute confirmation after the 15-minute signal", "",
         "Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). "
         "`confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.", "",
         "Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.", ""]
    if s.empty:
        L.append("No 5-minute data yet.")
    else:
        cols = ["variant", "days", "signals", "confirm_rate", "avg_immediate", "avg_confirm", "win_confirm", "avg_not_confirmed", "win_not_confirmed",
                "confirm_minus_not", "p_luck", "verdict"]
        for (pname, prof, kind), blk in s[s.level == "full"].groupby(["plan", "profile", "kind"], sort=True):
            L += [f"## {pname} / profile {prof} / {kind}", "",
                  "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
            blk = blk.sort_values(["variant"], key=lambda c: c.eq("ALL signals (unique)").map({True: 0, False: 1}))
            for r in blk.itertuples():
                L.append("| " + " | ".join("" if (isinstance(getattr(r, c), float) and np.isnan(getattr(r, c))) else (f"{getattr(r, c):.2f}" if isinstance(getattr(r, c), float) else str(getattr(r, c))) for c in cols) + " |")
            L.append("")
        L += ["The LITE rule (ribbon + momentum only, no squeeze condition) is in data/confirm5_summary.csv (level = lite)."]
    (reports_dir / "confirm5.md").write_text("\n".join(L) + "\n")
    return s


def run(trades_dir, bars5_dir, data_dir, reports_dir, now=None):
    df = compute(trades_dir, bars5_dir, now)
    if df.empty:
        print("confirm5: no signals with 5-minute data yet")
        return None
    s = write_reports(df, data_dir, reports_dir)
    print(f"confirm5: {len(df):,} simulated trades, summary rows {len(s)}")
    return s
