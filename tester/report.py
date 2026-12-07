"""Reads every settled trade file and writes data/summary.csv and reports/summary.md."""
import glob
import math
from pathlib import Path

import json
import numpy as np
import pandas as pd

COST_PCT = 0.0         # round-trip cost in % of price, subtracted from each trade here (not stored in the files)
THIN = 30              # fewer trades than this = too thin to judge
FLIP_ITER = 4000


CONTROLS = ("control_random", "control_random_hiatr", "control_random_liquid_volatile")


def control_for(variant):
    """The random control a tester is compared with: random picks in the same pool of stocks."""
    v = str(variant)
    if v.endswith("_hiatr"):
        return "control_random_hiatr"
    if v.endswith("_liquid_volatile"):
        return "control_random_liquid_volatile"
    return "control_random"


def load_trades(trades_dir):
    files = sorted(glob.glob(str(Path(trades_dir) / "*.csv")))
    frames = [pd.read_csv(f) for f in files if Path(f).stat().st_size > 20]
    frames = [f for f in frames if len(f)]
    if not frames:
        return pd.DataFrame()
    df = pd.concat(frames, ignore_index=True)
    df["ret_pct"] = df["ret_pct"] - COST_PCT
    df["ret_atr"] = df["ret_pct"] / df["atr_pct"]
    return df


def wilson(wins, n, z=1.96):
    if n == 0:
        return (np.nan, np.nan)
    p = wins / n
    den = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (mid - half, mid + half)


def flip_p(x, seed=1):
    x = np.asarray(x, float)
    if len(x) < 8:
        return np.nan
    s = np.random.default_rng(seed).choice([-1.0, 1.0], size=(FLIP_ITER, len(x)))
    return float(((s * np.abs(x)).mean(axis=1) >= x.mean()).mean())


def summarize(df):
    rows = []
    for (kind, variant), g in df.groupby(["kind", "variant"]):
        n = len(g)
        w = g[g.ret_atr > 0]
        l = g[g.ret_atr <= 0]
        lo, hi = wilson(len(w), n)
        daily = g.groupby("date").ret_atr.mean()
        aw, al = (w.ret_atr.mean() if len(w) else np.nan), (l.ret_atr.mean() if len(l) else np.nan)
        rows.append(dict(kind=kind, variant=variant, group=g["group"].iloc[0], n=n, days=g.date.nunique(),
                         win_pct=100 * len(w) / n, win_lo=100 * lo, win_hi=100 * hi,
                         avg_ret_pct=g.ret_pct.mean(), avg_atr=g.ret_atr.mean(),
                         avg_win=aw, avg_loss=al, payoff=(aw / abs(al)) if al and not np.isnan(al) else np.nan,
                         mfe=g.mfe_atr.mean(), mae=g.mae_atr.mean(), bars_held=g.bars_held.mean(),
                         p_luck=flip_p(daily)))
    s = pd.DataFrame(rows)
    ctrls = {n: s[s.variant == n].set_index("kind").avg_atr for n in CONTROLS}      # one control per pool of stocks
    s["vs_control"] = s.apply(lambda r: r.avg_atr - ctrls[control_for(r.variant)].get(r.kind, np.nan), axis=1)
    return s


def md(df, floatfmt=2):
    cols = list(df.columns)
    out = ["| " + " | ".join(cols) + " |", "|" + "|".join(["---"] * len(cols)) + "|"]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            cells.append("" if (isinstance(v, float) and np.isnan(v)) else
                         f"{v:.{floatfmt}f}" if isinstance(v, (float, np.floating)) else str(v))
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)


def verdict(r):
    if r.variant in CONTROLS:
        return "control"
    if r.n < THIN or r.days < 8:
        return "too thin"
    if r.vs_control > 0 and r.avg_atr > 0 and r.p_luck < 0.10:
        return "edge? (beats control, p<0.10)"
    if r.vs_control > 0 and r.avg_atr > 0:
        return "beats control, could be luck"
    return "no edge"


def hold_curve(df, variant="score_setup_70"):
    pc = [c for c in df.columns if c.startswith("p") and c[1:].isdigit()]
    rows = []
    for kind, g in df[df.variant == variant].groupby("kind"):
        rows.append(dict(kind=kind, n=len(g), **{f"+{c[1:]}": g[c].mean() for c in pc}))
        rows.append(dict(kind=kind + " % up", n=len(g), **{f"+{c[1:]}": 100 * (g[c] > 0).sum() / max(g[c].notna().sum(), 1) for c in pc}))
    return pd.DataFrame(rows)


def summarize_plan(P):
    rows = []
    for (kind, variant, prof), g in P.groupby(["kind", "variant", "profile"]):
        done = g[g.reason != "pending"]
        n = len(done)
        if n == 0:
            rows.append(dict(kind=kind, variant=variant, group=g["group"].iloc[0], profile=prof, n=0, pending=len(g)))
            continue
        w = done[done.ret_pct > 0]
        lo, hi = wilson(len(w), n)
        rows.append(dict(kind=kind, variant=variant, group=g["group"].iloc[0], profile=prof, n=n, pending=len(g) - n,
                         days=done.date.nunique(), win_pct=100 * len(w) / n, win_lo=100 * lo, win_hi=100 * hi,
                         avg_ret=done.ret_pct.mean(), be_win=(100 * abs(done[done.ret_pct <= 0].ret_pct.mean()) /
                                                              (w.ret_pct.mean() + abs(done[done.ret_pct <= 0].ret_pct.mean()))
                                                              if len(w) and (done.ret_pct <= 0).any() else np.nan), target_pct=100 * (done.reason == "target").mean(),
                         stop_pct=100 * (done.reason == "stop").mean(), time_pct=100 * (done.reason == "time").mean(),
                         avg_days=done.days_held.mean()))
    s = pd.DataFrame(rows)
    # compare with the random control on the same days (paired by day), same profile and period
    done_all = P[P.reason != "pending"]
    daily = done_all.groupby(["kind", "variant", "profile", "date"]).ret_pct.mean()
    vs, pl = [], []
    for r in s.itertuples():
        ctrl = control_for(r.variant)
        if r.n == 0:
            vs.append(np.nan); pl.append(np.nan); continue
        try:
            mine = daily.loc[(r.kind, r.variant, r.profile)]
            ref = daily.loc[(r.kind, ctrl, r.profile)]
        except KeyError:
            vs.append(np.nan); pl.append(np.nan); continue
        both = mine.index.intersection(ref.index)
        diff = (mine.loc[both] - ref.loc[both]).values
        vs.append(float(done_all[(done_all.kind == r.kind) & (done_all.variant == r.variant) & (done_all.profile == r.profile)].ret_pct.mean()
                        - done_all[(done_all.kind == r.kind) & (done_all.variant == ctrl) & (done_all.profile == r.profile)].ret_pct.mean()))
        pl.append(flip_p(diff) if r.variant not in CONTROLS else np.nan)
    s["vs_control"], s["p_luck"] = vs, pl
    return s


def schwab_days(data_dir):
    """Dates (ET) on which at least 90% of the 15-minute bar fetches in live/settle runs came from Schwab (data/sources.csv).
    A day the token was dead (Yahoo fallback) is not a real-time Schwab day, even after the era has started."""
    try:
        s = pd.read_csv(Path(data_dir) / "sources.csv")
    except Exception:
        return None
    s = s[(s.interval == "15m") & (s.stage.isin(["live", "settle"]))].copy()
    if s.empty:
        return None
    s["d"] = s.logged_at.astype(str).str[:10]
    g = s.groupby("d").agg(t=("tickers", "sum"), k=("schwab", "sum"))
    return set(g.index[g.k >= 0.9 * g.t])


def add_era(P, schwab_start, days_ok=None):
    """Adds a copy of every forward trade from the first real-time Schwab day on as kind 'forward_schwab' (the primary result). 'forward' keeps ALL forward days,
    which before that day were scored on delayed Yahoo data. With days_ok (see schwab_days) only days that really ran on Schwab bars are copied."""
    if not schwab_start or P is None or P.empty:
        return P
    e = P[(P.kind == "forward") & (P.date.astype(str) >= str(schwab_start))].copy()
    if days_ok is not None:
        e = e[e.date.astype(str).isin(days_ok)]
    if e.empty:
        return P
    e["kind"] = "forward_schwab"
    return pd.concat([P, e], ignore_index=True)


def plan_verdict(r):
    if r.variant in CONTROLS:
        return "control"
    if r.n < THIN or r.days < 8:
        return "too thin"
    if r.vs_control > 0 and r.avg_ret > 0 and r.p_luck < 0.10:
        return "edge? (beats control, p<0.10)"
    if r.vs_control > 0 and r.avg_ret > 0:
        return "beats control, could be luck"
    return "no edge"


def write_reports(trades_dir, data_dir, reports_dir, quality=None, plan=None):
    df = load_trades(trades_dir)
    Path(reports_dir).mkdir(parents=True, exist_ok=True)
    if df.empty:
        Path(reports_dir, "summary.md").write_text("# Strategy tester\n\nNo settled trades yet.\n")
        return
    s = summarize(df)
    s["verdict"] = s.apply(verdict, axis=1)
    n_tested = s.variant[~s.variant.str.startswith("control_")].nunique()
    s.round(4).to_csv(Path(data_dir) / ("summary_legacy.csv" if plan is not None and len(plan) else "summary.csv"), index=False)
    if plan is not None and len(plan):
        try:
            start = json.loads(Path(data_dir, "meta.json").read_text()).get("schwab_start")
        except Exception:
            start = None
        write_plan_report(add_era(plan, start, schwab_days(data_dir)), df, reports_dir, data_dir, quality)
        return
    kinds = ["forward", "replay"]
    lines = ["# Strategy tester summary", "",
             f"Updated through **{df.date.max()}** | {df.date.nunique()} trading days | {len(df):,} hypothetical trades "
             f"| {s.variant.nunique()} variants", "",
             "`avg_atr` is the average move in your direction, measured in daily-ATR units (the stock's move, not option P&L). "
             "`vs_control` subtracts the random 1H-ribbon control. `p_luck` is the chance noise alone matches the result, "
             "counted over days. Win-rate range = 95% interval.", "",
             f"With {n_tested} variants compared, a few will look good by chance. "
             "Trust a variant only if it also holds in `forward` data (real-time, never tuned on).", ""]
    cols = ["variant", "n", "days", "win_pct", "win_lo", "win_hi", "avg_atr", "vs_control", "payoff",
            "bars_held", "p_luck", "verdict"]
    for kind in kinds:
        k = s[s.kind == kind]
        if k.empty:
            continue
        title = {"forward": "Forward test (real time, after the strategy was frozen)",
                 "replay": "Replay (history re-run through the same rules)"}[kind]
        lines += [f"## {title}", ""]
        for grp, gg in k.groupby("group", sort=False):
            lines += [f"### {grp}", "", md(gg.sort_values("avg_atr", ascending=False)[cols]), ""]
    hc = hold_curve(df)
    if len(hc):
        lines += ["## Where does the move peak? (entries with opp >= 70 and a setup)", "",
                  "Average move in ATR units at +N bars after entry (15m bars) and the percent of trades that are up.", "",
                  md(hc, 2), ""]
    if quality is not None and len(quality):
        lines += ["## Live vs recomputed (data quality)", "", md(quality.tail(10), 0), ""]
    Path(reports_dir, "summary.md").write_text("\n".join(lines))


def write_plan_report(P, df, reports_dir, data_dir, quality=None):
    from .variants import EXIT_SPREAD_PCT, PLAN, STOP_PCT, TARGET_PCT
    s = summarize_plan(P)
    s["verdict"] = s.apply(plan_verdict, axis=1)
    n_tested = s.variant[~s.variant.str.startswith("control_")].nunique()
    P.assign(exit_time=P.exit_time.astype(str)).round(4).to_csv(Path(data_dir) / "plan.csv.gz", index=False)     # every trade, both profiles
    s.round(4).to_csv(Path(data_dir) / "summary.csv", index=False)
    cols = ["variant", "n", "pending", "days", "win_pct", "win_lo", "win_hi", "be_win", "avg_ret", "vs_control", "target_pct", "stop_pct",
            "time_pct", "avg_days", "p_luck", "verdict"]
    lines = ["# Strategy tester summary - scored with YOUR exit plan", "",
             f"Updated through **{df.date.max()}** | {P.date.nunique()} entry days (Mon-Thu only) | {P.variant.nunique()} variants", "",
             f"Every hypothetical entry is followed with your plan: take profit at **+{TARGET_PCT:g}%** on the option (resting limit), stop at "
             f"**-{STOP_PCT:g}%** (alert, sold at the next open, less {EXIT_SPREAD_PCT:g}% half-spread), otherwise a time stop at the open of the "
             "12:45 PT bar on the last day. No fixed 2-hour hold.", "",
             "Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` "
             "(constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat "
             "it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive "
             "return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the "
             "random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).", "",
             f"With {n_tested} variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.", "",
             "Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, "
             "so `avg_ret` above zero is the bar, not a win rate above 50%.", ""]
    for prof, cfg in PLAN.items():
        k_p = s[s.profile == prof]
        lines += [f"## Profile {prof}: {cfg['label']} (leverage {cfg['lev']:g}x, theta {cfg['theta']:g}%/day)", ""]
        for kind, title in [("forward_schwab", "Forward test, real-time Schwab data only (primary)"),
                            ("forward", "Forward test, all forward days (before the Schwab era the data was delayed Yahoo)"),
                            ("replay", "Replay (history re-run through the same rules)")]:
            k = k_p[k_p.kind == kind]
            if k.empty:
                continue
            lines += [f"### {title}", ""]
            for grp, gg in k.groupby("group", sort=False):
                lines += [f"#### {grp}", "", md(gg.sort_values("avg_ret", ascending=False, na_position="last")[cols]), ""]
    if quality is not None and len(quality):
        lines += ["## Live vs recomputed (data quality)", "", md(quality.tail(10), 0), ""]
    Path(reports_dir, "summary.md").write_text("\n".join(lines))
