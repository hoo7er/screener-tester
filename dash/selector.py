"""Nightly strategy selector for the paper trader (read-only on trades: it only writes its own report files; it places no orders and changes no rule set).

Question it answers every night: "which of our rule sets should the live paper trading follow tomorrow?" It learns only from the paper trader's REAL option results
(paper/trades.csv), never from hindsight, and it is honest about how much evidence there is.

How it works (all numbers are the average result per day of a rule set, % of premium, one contract = one unit):
  * Outage rows (a session that did not run at the close) and unfilled orders are left out, exactly as paper_bench does.
  * Rule sets with identical daily results are twins; they count once (the first name alphabetically stands for the group).
  * Score = the rule set's average day shrunk toward the average of all rule sets (K_SHRINK imaginary days), so 3 lucky days cannot beat 40 good ones.
  * PROVISIONAL (early weeks, always labelled so): at least PROV_MIN_DAYS days and PROV_MIN_TRADES trades. Best score first.
  * PROVEN: at least PROVEN_MIN_DAYS days and PROVEN_MIN_TRADES trades, a positive score, a better average day than the RANDOM CONTROL (RC; STC for the S&P 500 scan sets) with a
    Benjamini-Hochberg-adjusted one-sided p below PROVEN_P over the days they share (at least CTRL_MIN_DAYS), and a positive average in both halves of its history.
  * Up to TOP_K rule sets are chosen: proven ones first, then provisional ones.
  * SELF-GRADE: every night it replays itself walk-forward (choosing each day using only the days before it) and compares what it would have chosen with the average rule set that day.
    Until GRADE_MIN_DAYS graded days exist the verdict is "too early".
If none of the chosen rule sets is profitable the report says so plainly: they are then only the best of a losing field.

RETIRING CLEAR LOSERS (slowly, never early): a rule set is flagged for retirement only when it has at least RETIRE_MIN_DAYS days and RETIRE_MIN_TRADES trades, a negative average day,
AND is below the random control by a Benjamini-Hochberg-adjusted one-sided p under RETIRE_P over at least CTRL_MIN_DAYS shared days. Twins retire together. The two controls and the main
strategy P0 are never retired. The list is written to retired.json and is STICKY (a retired rule set stays retired until its entry is deleted by hand); the paper trader reads it at
start-up and stops opening NEW positions for those rule sets (open ones are still managed and closed). Their history stays in every report.

Usage: python3 selector.py <paper_dir (paper-data:paper)> <out_dir> [as_of YYYY-MM-DD]
Writes in <out_dir>: selector_chosen.json, selector_board.csv, selector_track.csv.
"""
import datetime as dt
import json
import math
import os
import re
import sys

import numpy as np
import pandas as pd

try:
    from scipy import stats as _st
except Exception:                                    # scipy missing: normal approximation (fine from about 20 days)
    _st = None

VERSION = "selector v5 (2026-12-22)"
K_SHRINK = 5
PROV_MIN_DAYS, PROV_MIN_TRADES = 5, 20
EARLY_WIN_DAYS, EARLY_WIN_TRADES = 2, 15                # owner, 2026-12-17 ('option 2'): any same-day rule set with a POSITIVE average day, 2+ days and 15+ trades also trades on Live Paper, labelled EARLY (thin evidence)
PROVEN_MIN_DAYS, PROVEN_MIN_TRADES = 20, 100
CTRL_MIN_DAYS = 15
PROVEN_P = 0.05
TOP_K = 3
GRADE_MIN_DAYS = 20
CONTROLS = ("RC", "STC")
NEVER_LIVE = ("RC", "STC")                             # the random controls exist only to be compared against: never chosen for live orders
SP500_SETS_ONLY = True      # FOUNDATIONAL RULE (owner, 2026-12-17, re-confirmed 2026-12-21: "when it comes to live paper trading on alpaca, we use the whole s&p"): only S&P 500 sets trade on Alpaca; the 49-stock sets are paper training only and trade live through their STP* S&P 500 twins: everything on Live Paper scans the whole S&P 500; 49-stock sets are paper research only and need an S&P twin first (see dash/PROTOCOL.md)                                 # Live Paper (Alpaca) trades only rule sets that scan the WHOLE S&P 500: ST1, ST2 and the ST_* ledger sets. The 49-stock P sets stay on the board for research only (owner, 2026-12-16)
TRIAL_SETS = ("ST1", "ST2", "ST_t0945", "ST_t1030", "ST_t1130", "ST_dfb", "ST_dch", "ST_dcb", "ST_mom1", "ST_mom2", "ST_s70", "ST_s85", "ST_s92", "ST_su70", "ST_hiatr")   # all the S&P 500 scan sets get a trial slot until the track record ranks them (owner, 2026-12-16)
RETIRE_MIN_DAYS, RETIRE_MIN_TRADES, RETIRE_P = 20, 100, 0.10
WINNERS_ONLY = True                                    # owner, 2026-12-17: 'we only use winning strategies and revamp the loser ones'. Live Paper trades only rule sets with a POSITIVE average day over at least PROV_MIN_DAYS days / PROV_MIN_TRADES trades (5 / 20);
                                                       # no trial slots, nothing is chosen when nobody qualifies (the sender then sends no orders). Every rule set keeps running on PAPER, which is where records are built.
FOUNDATION_UNTIL_WINNER = True                         # owner, 2026-12-17: 'lets trade our foundational rule for now': while NO strategy has a winning record, Live Paper trades all the S&P 500 sets under the foundation rules (the old trial
                                                       # slots, labelled FOUNDATION); the day one strategy qualifies, only the winners trade. Set False for 'nothing trades until somebody wins'.
RECORD_SINCE = "2026-12-17"                            # owner, 2026-12-17: the S&P 500 sets (ST*) count only days from today, the first day of the revamped entry rules (1.6% VWAP gate; the 5-min confirm, run cap, 5% spread and more tries follow) - older days are not their record; owner: "no we start today"
TWIN_SETS = ("STP0", "STP1", "STP2", "STP3", "STP7", "STP8", "STP9", "STP10", "STP1m", "STP2m", "STP3m", "STP7m", "STP0g", "STP2g", "STP3g", "STP7g", "STP8g", "STP9g", "STP10g", "STP2mg", "STP3mg", "STP7mg", "STP12a", "STP12b", "STP12c", "STP11")   # owner, 2026-12-21: the S&P 500 twins of the same-day 49-stock sets (entry of ST_su70, exits/execution of the original); they trade live on Alpaca through trial slots while nobody qualifies
RESEARCH_TRIAL = True
OVERNIGHT_TWINS = ("STP4", "STP4m", "STP4g", "STP4mg", "STP5", "STP5m")   # owner, 2026-12-22: "i think we should allow overnight positions, force a 2-3 day sell": S&P 500 twins of the P4 / P5 sets; the sender holds at most 3 of their contracts overnight and sells them at 12:45 PM PT on day 2 (never on a Friday or before a holiday)
SAME_DAY_ONLY = False                                 # was True until 2026-12-22: the sender now holds overnight sets (STP4 / STP5 twins) up to 3 contracts at a time, so they may fill live slots; the 49-stock P4 / P5 sets are still kept off Alpaca by SP500_SETS_ONLY. Old note:                                   # the Alpaca sender does not hold overnight (P4/P5 families sell the next day), so only same-day sets can fill the live slots (owner, 2026-12-16); they stay on the board
PROTECTED = ("P0",) + CONTROLS                       # never retired


def control_for(rs):
    return "STC" if rs.startswith("ST") else "RC"


def load(paper_dir):
    """Closed, filled trades without outage rows. Overnight sets (P4 / P5 families) may legitimately close on a later day; every other set closing later is an outage."""
    t = pd.read_csv(os.path.join(paper_dir, "trades.csv"))
    t = t[t.ret_pct.notna() & t.exit_px.notna()].copy()
    t["rs"] = t.variant.astype(str).str.split(" ").str[0]
    fam = t.rs.str.extract(r"^(?:ST)?P(\d+)")[0]
    later = t.exit_pt.astype(str).str[:10] > t.day.astype(str)
    outage = t.exit_reason.astype(str).str.contains("left open overnight") | (later & ~fam.isin(["4", "5"]))
    return t[~outage].copy()


def tables(t):
    """D = days x rule sets, average ret_pct of that rule set's trades that day; N = same shape, trade counts."""
    if t.empty:
        return pd.DataFrame(), pd.DataFrame()
    g = t.groupby(["day", "rs"]).ret_pct.agg(["mean", "size"]).reset_index()
    D = g.pivot(index="day", columns="rs", values="mean").sort_index()
    N = g.pivot(index="day", columns="rs", values="size").reindex_like(D).fillna(0)
    return D, N


def clusters(D):
    """Group rule sets whose daily series are identical (twins). Returns {representative: [members]}; the representative is the first name alphabetically."""
    groups = {}
    for c in sorted(D.columns):
        s = D[c]
        if s.notna().sum() == 0:
            continue
        key = tuple(None if v != v else round(float(v), 6) for v in s.values)
        groups.setdefault(key, []).append(c)
    return {m[0]: m for m in groups.values()}


def _p_greater(x):
    x = np.asarray(x, float)
    n = len(x)
    if n < 3:
        return 1.0
    sd = x.std(ddof=1)
    if sd == 0:
        return 0.0 if x.mean() > 0 else 1.0
    t = x.mean() / (sd / math.sqrt(n))
    return float(_st.t.sf(t, n - 1)) if _st is not None else 0.5 * math.erfc(t / math.sqrt(2))


def _bh(p):
    """Benjamini-Hochberg adjusted p-values."""
    p = np.asarray(p, float)
    m = len(p)
    if m == 0:
        return p
    o = np.argsort(p)
    adj = np.empty(m)
    run = 1.0
    for rank, i in zip(range(m, 0, -1), o[::-1]):
        run = min(run, p[i] * m / rank)
        adj[i] = run
    return adj


def choose(D, N):
    """Score every (twin-grouped) rule set from the days in D only. Returns a DataFrame sorted best first with a `tier` column."""
    cols = [c for c in D.columns if c not in CONTROLS]
    reps = clusters(D[cols]) if cols else {}
    if not reps:
        return pd.DataFrame(columns=["rule_set", "members", "tier", "days", "trades", "avg_day_ret", "score", "profitable", "diff_vs_control", "control_days", "p_adj", "p_below_adj", "retire", "why"])
    means = {c: D[c].mean() for c in reps}
    field = float(np.nanmean(list(means.values())))
    rows = []
    for c, mem in reps.items():
        s = D[c].dropna()
        n = len(s)
        trades = int(N[c].sum())
        m = float(s.mean())
        score = (n * m + K_SHRINK * field) / (n + K_SHRINK)
        ctl = D[control_for(c)] if control_for(c) in D.columns else pd.Series(dtype=float)
        both = pd.concat([D[c], ctl], axis=1, keys=["a", "b"]).dropna() if len(ctl) else pd.DataFrame(columns=["a", "b"])
        diff = (both.a - both.b).values
        half = n // 2
        pos_halves = bool(n >= 4 and s.iloc[:half].mean() > 0 and s.iloc[half:].mean() > 0)
        rows.append(dict(rule_set=c, members=",".join(mem), days=n, trades=trades, avg_day_ret=round(m, 3), score=round(score, 3), profitable=bool(m > 0),
                         diff_vs_control=round(float(diff.mean()), 3) if len(diff) else np.nan, control_days=len(diff),
                         _p=_p_greater(diff) if len(diff) >= 3 else 1.0, _pb=_p_greater(-diff) if len(diff) >= 3 else 1.0, _pos_halves=pos_halves))
    df = pd.DataFrame(rows)
    elig = (df.days >= PROVEN_MIN_DAYS) & (df.trades >= PROVEN_MIN_TRADES) & (df.control_days >= CTRL_MIN_DAYS)
    df["p_adj"] = np.nan
    df["p_below_adj"] = np.nan
    if elig.any():
        df.loc[elig, "p_adj"] = _bh(df.loc[elig, "_p"].values)
        df.loc[elig, "p_below_adj"] = _bh(df.loc[elig, "_pb"].values)
    df["retire"] = ((df.days >= RETIRE_MIN_DAYS) & (df.trades >= RETIRE_MIN_TRADES) & (df.control_days >= CTRL_MIN_DAYS) & (df.avg_day_ret < 0) & (df.diff_vs_control < 0)
                    & (df.p_below_adj < RETIRE_P) & ~df.rule_set.isin(PROTECTED))
    proven = elig & (df.score > 0) & (df.p_adj < PROVEN_P) & (df.diff_vs_control > 0) & df._pos_halves
    prov = (df.days >= PROV_MIN_DAYS) & (df.trades >= PROV_MIN_TRADES)
    df["tier"] = np.where(proven, "PROVEN", np.where(prov, "PROVISIONAL", "NONE"))
    why = []
    for r in df.itertuples():
        if r.tier == "PROVEN":
            why.append(f"beats the random control by {r.diff_vs_control:+.2f}%/day over {r.control_days} shared days (adjusted p {r.p_adj:.3f})")
        elif r.tier == "PROVISIONAL":
            why.append(f"early evidence only: {r.days} days, {r.trades} trades" + ("" if r.profitable else "; NOT profitable yet, best of a losing field"))
        else:
            why.append(f"not enough data yet ({r.days} days, {r.trades} trades; needs {PROV_MIN_DAYS} days and {PROV_MIN_TRADES} trades)")
    df["why"] = why
    df = df.drop(columns=["_p", "_pb", "_pos_halves"]).sort_values(["score", "rule_set"], ascending=[False, True]).reset_index(drop=True)
    return df


def overnight(rs):
    """P4 and P5 families hold to 12:45 PM PT of the next trading day (same rule as paper/alpaca_exec.overnight; suffix letters w/f/g/m and cN twins ignored)."""
    rs = str(rs)
    rs = "P" + rs[3:] if rs.startswith("STP") else rs
    b = rs[:-2] if (rs[-2:-1] == "c" and rs[-1:].isdigit()) else rs
    while b and b[-1] in "wfgm" and b != "P":
        b = b[:-1]
    return b in ("P4", "P5")


def pick(df):
    """Up to TOP_K: proven first, then provisional, best score first. The random controls are scored on the board but never chosen. The Forward Ledger's ST1 / ST2 compete like any
    other rule set here; run() adds them as extra TRIAL slots while they have no track record (owner, 2026-12-15)."""
    if df.empty:
        return df
    df = df[~df.rule_set.astype(str).str.startswith(NEVER_LIVE)]
    if SAME_DAY_ONLY:
        df = df[~df.rule_set.map(overnight)]
    if SP500_SETS_ONLY:
        df = df[df.rule_set.astype(str).str.startswith("ST")]
    if df.empty:
        return df
    if WINNERS_ONLY:
        df = df[df.profitable & (df.avg_day_ret > 0) & (df.days >= PROV_MIN_DAYS) & (df.trades >= PROV_MIN_TRADES)]
        if df.empty:
            return df
    a = df[df.tier == "PROVEN"].sort_values(["score", "rule_set"], ascending=[False, True])
    b = df[df.tier == "PROVISIONAL"].sort_values(["score", "rule_set"], ascending=[False, True])
    return pd.concat([a, b]).head(TOP_K)


def replay(D, N):
    """Walk-forward self-grade: for each day, choose using only the days before it, then score the choice on that day against the average rule set."""
    days = list(D.index)
    cand = [c for c in D.columns if c not in CONTROLS]
    rows = []
    for i in range(1, len(days)):
        ch = pick(choose(D.iloc[:i], N.iloc[:i]))
        if ch.empty:
            continue
        d = days[i]
        vals = [D.loc[d, c] for c in ch.rule_set if D.loc[d, c] == D.loc[d, c]]
        field = D.loc[d, cand].mean()
        if not vals or field != field:
            continue
        rows.append(dict(day=d, chosen=",".join(ch.rule_set), chosen_avg=round(float(np.mean(vals)), 3), field_avg=round(float(field), 3), diff=round(float(np.mean(vals) - field), 3)))
    return pd.DataFrame(rows, columns=["day", "chosen", "chosen_avg", "field_avg", "diff"])


def grade(track):
    n = len(track)
    if n == 0:
        return dict(graded_days=0, mean_diff=None, t=None, verdict="too early: the selector has not been graded on any day yet")
    m = float(track["diff"].mean())
    sd = float(track["diff"].std(ddof=1)) if n > 1 else float("nan")
    t = m / (sd / math.sqrt(n)) if n > 1 and sd and sd == sd else float("nan")
    if n < GRADE_MIN_DAYS:
        v = f"too early: {n} graded days of {GRADE_MIN_DAYS} needed (running average: chosen {m:+.2f}%/day vs the average rule set)"
    elif t == t and t > 2:
        v = "the selector beats the average rule set"
    elif t == t and t < 0.5:
        v = "no better than the average rule set: the choices are fitting noise"
    else:
        v = "inconclusive"
    return dict(graded_days=n, mean_diff=round(m, 3), t=None if t != t else round(t, 2), verdict=v)


def next_weekday(d):
    d = pd.Timestamp(d).date() + dt.timedelta(days=1)
    while d.weekday() >= 5:
        d += dt.timedelta(days=1)
    return str(d)


def update_retired(board, out_dir, as_of):
    """Sticky retire list: keeps old entries, adds newly flagged rule sets (with their twins). Returns the whole dict {rule_set: {...}}."""
    f = os.path.join(out_dir, "retired.json")
    try:
        cur = json.load(open(f)).get("retired", {})
    except Exception:
        cur = {}
    for r in board[board.retire].itertuples() if not board.empty else []:
        for m in r.members.split(","):
            if m not in cur and m not in PROTECTED:
                cur[m] = dict(since=str(as_of), days=int(r.days), trades=int(r.trades), avg_day_ret=float(r.avg_day_ret), diff_vs_control=float(r.diff_vs_control),
                              reason=f"{r.days} days, {r.trades} trades, average {r.avg_day_ret:+.2f}%/day, {r.diff_vs_control:+.2f}%/day vs the random control (adjusted p {r.p_below_adj:.3f})")
    json.dump(dict(version=VERSION, as_of=str(as_of), retired=cur), open(f, "w"), indent=1)
    return cur


def run(paper_dir, out_dir, as_of=None):
    os.makedirs(out_dir, exist_ok=True)
    t = load(paper_dir)
    D, N = tables(t)
    if as_of:
        D, N = D[D.index <= as_of], N[N.index <= as_of]
    if RECORD_SINCE and not D.empty:                        # fresh record for the revamped S&P 500 sets: earlier days do not count (they ran under the old rules)
        old = D.index < RECORD_SINCE
        for c in [c for c in D.columns if str(c).startswith("ST")]:
            D.loc[old, c] = np.nan; N.loc[old, c] = 0
    empty = D.empty
    board = choose(D, N) if not empty else choose(pd.DataFrame(), pd.DataFrame())
    ch = pick(board)
    track = replay(D, N) if not empty else pd.DataFrame(columns=["day", "chosen", "chosen_avg", "field_avg", "diff"])
    g = grade(track)
    last = (as_of or (D.index.max() if not empty else dt.date.today().isoformat()))
    detail = {r.rule_set: dict(tier=r.tier, days=int(r.days), trades=int(r.trades), avg_day_ret=float(r.avg_day_ret), score=float(r.score), profitable=bool(r.profitable), why=r.why,
                               twins=[m for m in r.members.split(",") if m != r.rule_set]) for r in ch.itertuples()}
    note = []
    if ch.empty:
        note.append(("No strategy has a winning record yet (needs a positive average day over " if WINNERS_ONLY else "No rule set has enough evidence yet (needs ") + f"{PROV_MIN_DAYS} days and {PROV_MIN_TRADES} trades"
                    + (f", counted from {RECORD_SINCE}" if WINNERS_ONLY and RECORD_SINCE else "") + "); " + ("nothing qualifies: Live Paper trades the foundation rules on all the S&P 500 sets for now." if FOUNDATION_UNTIL_WINNER else "nothing is chosen, Live Paper sits out.") + " Every strategy keeps running on paper to build its record.")
    else:
        if (ch.tier == "PROVISIONAL").any():
            note.append("PROVISIONAL picks are early evidence only: do not treat them as proven.")
        if not ch.profitable.any():
            note.append("None of the chosen rule sets is profitable yet: they are the best of a losing field.")
    out = dict(version=VERSION, as_of=str(last), valid_for=next_weekday(last), chosen=list(ch.rule_set), trial=[], proven=list(ch[ch.tier == "PROVEN"].rule_set) if not ch.empty else [],
               provisional=list(ch[ch.tier == "PROVISIONAL"].rule_set) if not ch.empty else [], members={r.rule_set: r.members.split(",") for r in ch.itertuples()}, detail=detail,
               days_of_data=int(len(D)), strategies_scored=int(len(board)), self_grade=g, note=" ".join(note))
    out["retired"] = update_retired(board, out_dir, last)
    for ts in (TRIAL_SETS if (not WINNERS_ONLY or (FOUNDATION_UNTIL_WINNER and ch.empty)) else ()):          # trial slots: Forward Ledger strategies without a ranking yet, unless retired or already chosen on merit
        if ts in out["chosen"] or ts in out["retired"]:
            continue
        row = board[board.rule_set == ts] if not board.empty else board
        r = row.iloc[0] if len(row) else None
        out["chosen"].append(ts); out["trial"].append(ts)
        out["detail"][ts] = dict(tier="TRIAL", days=int(r.days) if r is not None else 0, trades=int(r.trades) if r is not None else 0,
                                 avg_day_ret=float(r.avg_day_ret) if r is not None else 0.0, score=float(r.score) if r is not None else 0.0, profitable=bool(r.profitable) if r is not None else False,
                                 why="trial slot: Forward Ledger strategy, track record too short to rank", twins=[])
        out["members"][ts] = [ts]
    if RESEARCH_TRIAL and (not WINNERS_ONLY or (FOUNDATION_UNTIL_WINNER and ch.empty)):                    # the S&P 500 twins of the research sets: trial slots after the 15 ST sets
        for ts in OVERNIGHT_TWINS + TWIN_SETS:
            if ts in out["chosen"] or ts in out["retired"]:
                continue
            row = board[board.rule_set == ts] if not board.empty else board
            r = row.iloc[0] if len(row) else None
            out["chosen"].append(ts); out["trial"].append(ts)
            out["detail"][ts] = dict(tier="TRIAL", days=int(r.days) if r is not None else 0, trades=int(r.trades) if r is not None else 0,
                                     avg_day_ret=float(r.avg_day_ret) if r is not None else 0.0, score=float(r.score) if r is not None else 0.0, profitable=bool(r.profitable) if r is not None else False,
                                     why="trial slot: S&P 500 twin of a research rule set (owner 2026-12-21)", twins=[])
            out["members"][ts] = [ts]
    if not board.empty:                                                                                    # early winners: positive average, 2+ days, 15+ trades; any family, same-day only, never the controls or retired sets
        e = board[(board.avg_day_ret > 0) & (board.days >= EARLY_WIN_DAYS) & (board.trades >= EARLY_WIN_TRADES) & ~board.rule_set.astype(str).str.startswith(NEVER_LIVE)]
        if SP500_SETS_ONLY:
            e = e[e.rule_set.astype(str).str.startswith("ST")]                                              # owner, 2026-12-16/17: Live Paper trades only sets that scan the WHOLE S&P 500
        for r in e.sort_values(["score", "rule_set"], ascending=[False, True]).itertuples():
            if r.rule_set in out["chosen"] or r.rule_set in out["retired"] or (SAME_DAY_ONLY and overnight(r.rule_set)):
                continue
            out["chosen"].append(r.rule_set); out.setdefault("early", []).append(r.rule_set)
            out["detail"][r.rule_set] = dict(tier="EARLY", days=int(r.days), trades=int(r.trades), avg_day_ret=float(r.avg_day_ret), score=float(r.score), profitable=True,
                                             why=f"early winner: positive average ({r.avg_day_ret:+.2f}%/day) over {r.days} days, {r.trades} trades; thin evidence", twins=[])
            out["members"][r.rule_set] = [r.rule_set]
        if out.get("early"):
            out["note"] = (out["note"] + " EARLY winners (" + ", ".join(out["early"]) + f"): positive average over {EARLY_WIN_DAYS}+ days and {EARLY_WIN_TRADES}+ trades; thin evidence, traded on paper money.").strip()
    if out["trial"]:
        out["note"] = (out["note"] + " TRIAL slots (" + ", ".join(out["trial"]) + "): Forward Ledger strategies traded on Alpaca paper while their track record builds; they are not ranked evidence.").strip()
    if out["retired"]:
        out["note"] = (out["note"] + f" {len(out['retired'])} rule set(s) retired (no new entries): " + ", ".join(sorted(out["retired"])) + ".").strip()
    with open(os.path.join(out_dir, "selector_chosen.json"), "w") as f:
        json.dump(out, f, indent=1, default=str)
    board.to_csv(os.path.join(out_dir, "selector_board.csv"), index=False)
    track.to_csv(os.path.join(out_dir, "selector_track.csv"), index=False)
    return out


def ensure_choice(paper_dir, today):
    """Safety net for the morning start: make sure selector_chosen.json holds a choice valid for `today`. If the nightly step did not run (or the file is stale), choose from the days
    BEFORE today only and stamp the result valid_for today. Returns a short text for the log. Never touches a file that is already valid for today."""
    today = str(today); p = os.path.join(paper_dir, "selector_chosen.json")
    try:
        with open(p) as f:
            j = json.load(f)
            if str(j.get("valid_for")) == today and j.get("version") == VERSION:
                return f"selector choice for {today} already present"
    except Exception:
        pass
    t = load(paper_dir)
    days = sorted(d for d in t.day.astype(str).unique() if d < today)
    if not days:
        return "no earlier trading days: nothing chosen"
    o = run(paper_dir, paper_dir, days[-1])
    if str(o.get("valid_for")) != today:                       # a market holiday sits between the last traded day and today
        o["valid_for"] = today
        o["note"] = (o.get("note", "") + " (made at the morning start from days up to " + days[-1] + ")").strip()
        with open(p, "w") as f:
            json.dump(o, f, indent=1, default=str)
    return f"selector choice made at the start for {today} from days up to {days[-1]}: {o['chosen']}"


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    o = run(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    print(f"{o['version']} | as of {o['as_of']}, chosen for {o['valid_for']}: {o['chosen']} (proven {o['proven']}, provisional {o['provisional']})")
    print("self-grade:", o["self_grade"]["verdict"])
    if o["note"]:
        print(o["note"])
    print("retired:", sorted(o["retired"]) or "none")
