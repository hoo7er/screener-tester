"""Research labels: do the volume / squeeze-phase / stretch hints from the multi-year replay hold up on FORWARD entries?

Every hypothetical entry carries these labels (computed from data available at the signal bar; they are NOT used in any score or filter):
    rvol_bar, rvol_cum, rvol_fire   relative volume of the signal bar / the day so far / the bar where the squeeze fired
    confirmed                       1 = the signal bar closed in the trade direction on >= 1.5x normal volume
    adv_usd                         20-day average daily dollar volume (liquidity)
    phase                           COMPRESSING (15m squeeze orange/red) | FIRED (fresh fire after >= 4 orange/red bars) | other
    comp_bars                       bars in a row the 15m squeeze has been orange/red
    stretch_atr                     distance from the 20-day average in the trade direction, in daily ATRs (negative = trading against the recent move)
    rv20                            realized volatility of the previous 20 days (compare with the option's implied vol in data/quotes)
The comparisons below were FIXED in advance (Cells 38-40 of the research notebook): the first group of each pair is the one the multi-year replay leaned towards.
Nothing there passed its significance test, so treat every row here as a test of a hunch, not a rule. A verdict needs >= 30 trades in BOTH groups on >= 8 days.
Returns are the repo's modelled option returns under your plan (forward entries only; the replay days overlap the notebook's own data).
"""
from pathlib import Path

import numpy as np
import pandas as pd

from .report import flip_p, md

MIN_N, MIN_DAYS = 30, 8
KEYS = ["date", "ticker", "side", "decision_end", "profile"]

# (name, label, first group, second group, restrict to)
SPLITS = [
    ("rvol_bar", "signal-bar volume >= 1.5x minus < 1.0x", lambda g: g.rvol_bar >= 1.5, lambda g: g.rvol_bar < 1.0, None),
    ("rvol_cum", "day's volume so far >= 1.5x minus < 1.0x", lambda g: g.rvol_cum >= 1.5, lambda g: g.rvol_cum < 1.0, None),
    ("rvol_fire", "squeeze-fire bar volume >= 1.5x minus < 1.0x", lambda g: g.rvol_fire >= 1.5, lambda g: g.rvol_fire < 1.0, None),
    ("confirmed", "volume-confirmed bar minus the rest", lambda g: g.confirmed == 1, lambda g: g.confirmed == 0, None),
    ("liquidity", "most liquid quarter (dollar volume) minus least liquid", lambda g: g.adv_usd >= g.attrs["adv_q3"], lambda g: g.adv_usd <= g.attrs["adv_q1"], None),
    ("phase", "FIRED minus COMPRESSING", lambda g: g.phase == "FIRED", lambda g: g.phase == "COMPRESSING", None),
    ("compression_age", "SHORT (3-12 bars) minus LONG (26+ bars) compression", lambda g: g.comp_bars.between(3, 12), lambda g: g.comp_bars >= 26, "COMPRESSING"),
    ("stretch", "not trading against the move minus AGAINST (stretch <= -1 ATR)", lambda g: g.stretch_atr > -1.0, lambda g: g.stretch_atr <= -1.0, None),
]


def _bh(p):
    p = np.asarray(p, float)
    ok = ~np.isnan(p)
    q = np.full(len(p), np.nan)
    if ok.any():
        pv = p[ok]
        n = len(pv)
        o = np.argsort(pv)
        qq = np.minimum.accumulate((pv[o] * n / (np.arange(n) + 1))[::-1])[::-1]
        out = np.empty(n)
        out[o] = np.minimum(qq, 1.0)
        q[ok] = out
    return q


def evaluate(P, trades):
    """P = plan-scored trades (one row per trade and profile), trades = settled trade rows with the label columns. Returns a DataFrame of comparisons."""
    need = ["rvol_bar", "phase"]
    if P is None or not len(P) or trades is None or not len(trades) or any(c not in trades.columns for c in need):
        return pd.DataFrame()
    lab = trades[~trades.variant.astype(str).str.startswith("control_")]
    lab = lab.drop_duplicates(["date", "ticker", "side", "decision_end"])
    from .core import LABEL_COLS
    lab = lab[["date", "ticker", "side", "decision_end"] + [c for c in LABEL_COLS if c in lab.columns]].copy()
    lab["date"] = lab["date"].astype(str)
    X = P[(P.reason != "pending") & (~P.variant.astype(str).str.startswith("control_"))].copy()
    X["date"] = X["date"].astype(str)
    X = X.drop_duplicates(KEYS)
    X = X.merge(lab, on=["date", "ticker", "side", "decision_end"], how="inner")
    rows = []
    for kind in ["forward"]:
        for prof, G0 in X[X.kind == kind].groupby("profile"):
            if not len(G0):
                continue
            G0 = G0.copy()
            q = G0["adv_usd"].dropna().quantile([0.25, 0.75]) if G0["adv_usd"].notna().any() else None
            G0.attrs["adv_q1"], G0.attrs["adv_q3"] = (q.iloc[0], q.iloc[1]) if q is not None else (np.nan, np.nan)
            for name, label, hi, lo, restrict in SPLITS:
                G = G0 if restrict is None else G0[G0.phase == restrict].copy()
                G.attrs.update(G0.attrs)
                a, b = G[hi(G)], G[lo(G)]
                da, db = a.groupby("date").ret_pct.mean(), b.groupby("date").ret_pct.mean()
                both = da.index.intersection(db.index)
                thin = len(a) < MIN_N or len(b) < MIN_N or G.date.nunique() < MIN_DAYS or len(both) < MIN_DAYS
                rows.append(dict(kind=kind, profile=prof, comparison=name, n_first=len(a), n_second=len(b), days=int(G.date.nunique()),
                                 avg_first=a.ret_pct.mean() if len(a) else np.nan, avg_second=b.ret_pct.mean() if len(b) else np.nan,
                                 win_first=100 * (a.ret_pct > 0).mean() if len(a) else np.nan, win_second=100 * (b.ret_pct > 0).mean() if len(b) else np.nan,
                                 diff=(a.ret_pct.mean() - b.ret_pct.mean()) if len(a) and len(b) else np.nan,
                                 p_luck=flip_p((da.loc[both] - db.loc[both]).values) if not thin else np.nan, thin=thin, what=label))
    C = pd.DataFrame(rows)
    if len(C):
        C["q"] = _bh(C["p_luck"].values)
        C["verdict"] = np.where(C.thin, "too thin", np.where((C["diff"] > 0) & (C["q"] <= 0.10), "holds (q<=0.10)", np.where(C["diff"] > 0, "right direction, could be luck", "wrong direction")))
    return C


def write_label_report(P, trades, reports_dir, data_dir):
    C = evaluate(P, trades)
    reports_dir = Path(reports_dir)
    lines = ["# Research labels on forward entries", "",
             "Do the hints from the multi-year replay (relative volume, liquidity, squeeze phase, compression length, stretch) hold up on entries nobody has tuned on? "
             "The first group of each pair is the one the replay leaned towards (none was statistically proven). `diff` = first minus second, in modelled option % per trade "
             "under your plan; positive means the hint is working. A verdict needs at least 30 trades in each group on at least 8 days. With 16 comparisons, expect 1-2 to look "
             "good by luck: `q` corrects for that.", ""]
    if C.empty:
        lines += ["No forward entries with labels have settled yet.", ""]
    else:
        C.round(4).to_csv(Path(data_dir) / "labels.csv", index=False)
        cols = ["profile", "comparison", "n_first", "n_second", "days", "avg_first", "avg_second", "diff", "win_first", "win_second", "p_luck", "q", "verdict"]
        for prof, g in C.groupby("profile"):
            lines += [f"## Profile {prof}", "", md(g[cols]), ""]
        lines += ["What each comparison is: " + "; ".join(f"`{n}` = {lab}" for n, lab, *_ in SPLITS), ""]
    (reports_dir / "labels.md").write_text("\n".join(lines))
    return C
