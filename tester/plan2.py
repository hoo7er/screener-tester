"""Plan v2: the 6% spread rule and the mid-limit entry, scored on REAL option quotes.

Your rules that the earlier scoreboards could not model:
  * buy only when the option's bid/ask spread is 6% or less (of the mid)
  * entry is a limit order at the MID; it can fail to fill
  * exits are limit-only

How each signal is scored (plan15 = +15% target, -25% stop, 1-day maximum, 5-minute bars):
  1. SPREAD RULE   the signal is matched to the entry quote the quote logger saved for the same day / ticker / side / profile / signal time.
                   spread_pct above 6 -> not traded. No quote -> not scored (it is counted, never guessed).
  2. MID LIMIT     the buy limit sits at the mid and rests PATIENCE 5-minute bars (3, as in the Colab replay). A resting buy at the mid is paid only
                   when the ASK comes down to it, i.e. when the option's mid has dropped by half the spread: option return <= -spread/2.
                   The option return is the plan model (leverage x stock move - theta). Never reached -> no trade (counts 0 and is reported).
  3. EXITS         the cost basis is the limit price (the entry mid); the position starts half a spread under water, then
                   target  +15%: the sell limit fills when the BID gets there (mid >= +15% + half the real spread), booked at +15% on the entry mid
                   stop    -25% at a bar close: a sell limit 5 points lower (-30%) rests 3 bars (fills when bid >= -30%, at the better of the limit and the
                           bar's open); not filled -> market at the next open less half the real spread (limit-only exits, as in the Colab replay)
                   time    the 12:45 PT bar of the final day, sold at the open less half the real spread
  Same exits and same real half-spread everywhere, so three entry versions can be compared on the very same signals:
      v2    mid limit (this file's question)             base   an instant fill at the mid (the old assumption)        ask   paying the ask at once
  Arms: immediate (enter at the 15-minute signal), confirm (the 5-minute rule of confirm5.py, entry at the first confirming bar) and not_confirmed
  (the matched control entered at T+10). Only FORWARD days are scored.
Primary result = Schwab (real-time) quotes. Yahoo quotes are delayed about 15 minutes and wide, so 'all quotes' is shown too and is the pessimistic one.

Outputs: data/plan2.csv.gz, data/plan2_summary.csv, reports/plan2.md
"""
import glob
from pathlib import Path

import numpy as np
import pandas as pd

from . import confirm5, core, plan
from .variants import TIME_STOP_BAR_ET

BAR_MIN = 5
MAX_SPREAD = 6.0
PATIENCE = 3               # 5-minute bars the entry limit rests
STOP_OFF = 5.0             # the stop becomes a sell limit this many points lower ...
STOP_REST = 3              # ... resting this many bars, then market
PLAN15 = confirm5.PLANS["plan15"]
THIN_FILLED, THIN_DAYS = 30, 8


def load_quotes(quotes_dir):
    """data/quotes/*.csv -> one row per (date, ticker, side, profile, signal_end): spread_pct and where it came from."""
    fr = []
    for f in sorted(glob.glob(str(Path(quotes_dir) / "*.csv"))):
        if Path(f).stat().st_size < 50:
            continue
        d = pd.read_csv(f)
        if "source" not in d:
            d["source"] = "yahoo"
        d["source"] = d["source"].fillna("yahoo")
        fr.append(d[d["stage"] == "entry"][["date", "ticker", "side", "profile", "signal_end", "spread_pct", "source"]])
    if not fr:
        return {}
    q = pd.concat(fr, ignore_index=True).dropna(subset=["spread_pct"])
    q["sig"] = pd.to_datetime(q["signal_end"], utc=True)
    q = q.sort_values("source", key=lambda s: s.eq("schwab").map({True: 0, False: 1})).drop_duplicates(["date", "ticker", "side", "profile", "sig"])
    return {(r.date, r.ticker, r.side, r.profile, r.sig): (float(r.spread_pct), r.source) for r in q.itertuples()}


def simulate2(b, entry_i, side, cfg, spread_pct, mode):
    """mode 'limit' (mid limit, may not fill), 'mid' (instant fill at the mid) or 'ask' (instant fill, pays half the spread more).
    Returns dict(filled, reason, ret_pct (return on the money paid, in option %), days)."""
    lev, theta, cap = cfg["lev"], cfg["theta"], cfg["days"]
    target, stop = cfg["target"], 25.0
    half = spread_pct / 2.0
    n = len(b["close"])
    entry = b["open"][entry_i]
    t0, d0 = b["start"][entry_i], b["dcode"][entry_i]
    final = d0 + cap
    bar_d = BAR_MIN / 1440
    day = lambda i: (b["start"][i] - t0) / np.timedelta64(1, "D")
    opt = lambda px, days: lev * side * (px / entry - 1) * 100 - theta * days
    first = entry_i
    if mode == "limit":
        first = None
        for k in range(entry_i, min(entry_i + PATIENCE, n)):
            if b["dcode"][k] != d0 or b["mins"][k] >= TIME_STOP_BAR_ET:
                break
            worst = b["low"][k] if side == 1 else b["high"][k]
            if opt(worst, day(k)) <= -half:
                first = k
                break
        if first is None:
            return dict(filled=False, reason="nofill", ret_pct=0.0, days=0.0)
    # cost basis is the entry mid in every mode (the limit price). In 'limit' the fill happens once the mid is half a spread BELOW it, so that
    # half spread is a real loss inside the position, and every sale pays the bid. 'ask' pays half a spread over the mid up front (approximation: points off the result).
    off = lambda r: r - (half if mode == "ask" else 0.0)

    def stop_limit(j):
        lx = -(stop + STOP_OFF)
        for m in range(j + 1, min(j + STOP_REST, n - 1) + 1):
            if b["dcode"][m] == final and b["mins"][m] >= TIME_STOP_BAR_ET:
                break
            fav = b["high"][m] if side == 1 else b["low"][m]
            if opt(fav, day(m) + bar_d) - half >= lx:
                return dict(filled=True, reason="stop", ret_pct=off(max(lx, opt(b["open"][m], day(m)) - half)), days=day(m))
        m = min(j + STOP_REST + 1, n - 1)
        return dict(filled=True, reason="stop", ret_pct=off(opt(b["open"][m], day(m)) - half), days=day(m))

    for j in range(first, n):
        if b["dcode"][j] == final and b["mins"][j] >= TIME_STOP_BAR_ET:
            return dict(filled=True, reason="time", ret_pct=off(opt(b["open"][j], day(j)) - half), days=day(j))
        fresh = j > first or mode != "limit"                      # on the bar where the limit filled we do not know the order of the dip and the high
        t_end = day(j) + bar_d
        fav = b["high"][j] if side == 1 else b["low"][j]
        if fresh and opt(fav, t_end) - half >= target:
            return dict(filled=True, reason="target", ret_pct=off(target), days=t_end)
        if opt(b["close"][j], t_end) <= -stop:
            if j + 1 >= n:
                break
            return stop_limit(j)
    return dict(filled=True, reason="pending", ret_pct=np.nan, days=np.nan)


def compute(trades_dir, bars5_dir, quotes_dir, now=None, feats=None, bars=None, quotes=None):
    now = core.now_et() if now is None else now
    tr = confirm5.load_signals(trades_dir)
    if tr.empty:
        return pd.DataFrame()
    tr = tr[tr["kind"] == "forward"]
    bars = plan.load_bars(bars5_dir) if bars is None else bars
    quotes = load_quotes(quotes_dir) if quotes is None else quotes
    if feats is None:
        feats = confirm5.features(confirm5.load_frames(bars5_dir, set(tr["ticker"])), now)
    cache, rows = {}, []
    last = confirm5.WAIT_OFFSETS[-1]
    for r in tr.itertuples():
        if r.ticker not in bars or r.ticker not in feats:
            continue
        t_utc = pd.Timestamp(r.decision_end).tz_convert("UTC")
        side = 1 if r.side == "CALL" else -1
        flags = confirm5.bar_flags(feats, r.ticker, t_utc, side)
        if all(f[0] is None for f in flags):
            continue
        o = confirm5.first_confirm(flags, "full")
        arms = [("immediate", 0), ("confirm", o) if o is not None else ("not_confirmed", last)]
        for prof, cfg in PLAN15.items():
            q = quotes.get((r.date, r.ticker, r.side, prof, t_utc))
            if q is None:
                continue
            spread, src = q
            for arm, off in arms:
                start = t_utc + pd.Timedelta(minutes=BAR_MIN * off)
                i = bars[r.ticker]["index"].get(start)
                if i is None:
                    continue
                row = dict(date=r.date, variant=r.variant, group=r.group, ticker=r.ticker, side=r.side, signal_end=r.decision_end, profile=prof,
                           arm=arm, source=src, spread_pct=spread, eligible=spread <= MAX_SPREAD)
                if row["eligible"]:
                    for mode in ("limit", "mid", "ask"):
                        key = (r.ticker, start, side, prof, round(spread, 2), mode)
                        if key not in cache:
                            cache[key] = simulate2(bars[r.ticker], i, side, cfg, spread, mode)
                        s = cache[key]
                        row[f"ret_{mode}"], row[f"reason_{mode}"] = s["ret_pct"], s["reason"]
                    row["filled"] = row["reason_limit"] != "nofill"
                rows.append(row)
    return pd.DataFrame(rows)


# ---------------- statistics ----------------
def _daily_p(g, col):
    dd = g.groupby("date")[col].mean().dropna()
    return len(dd), confirm5.flip_p(dd.values)


def _stats(g, nsig_all):
    e = g[g["eligible"] & (g["reason_limit"] != "pending") & (g["reason_mid"] != "pending")]
    e = e.assign(filled=e["filled"].astype(bool))
    f = e[e["filled"]]
    unf = e[~e["filled"]]
    days, p = _daily_p(e, "ret_limit") if len(e) else (0, np.nan)
    avg = e["ret_limit"].mean() if len(e) else np.nan
    if len(f) < THIN_FILLED or days < THIN_DAYS:
        verdict = "too thin"
    elif avg > 0 and p < 0.05:
        verdict = "positive"
    else:
        verdict = "not positive"
    return dict(quoted=nsig_all, eligible=len(e), share_6pct=100 * len(e) / nsig_all if nsig_all else np.nan, filled=len(f),
                fill_rate=100 * len(f) / len(e) if len(e) else np.nan, days=days,
                avg_filled=f["ret_limit"].mean() if len(f) else np.nan, win_filled=100 * (f["ret_limit"] > 0).mean() if len(f) else np.nan,
                avg_per_eligible=avg, avg_mid_instant=e["ret_mid"].mean() if len(e) else np.nan, avg_ask_instant=e["ret_ask"].mean() if len(e) else np.nan,
                missed_winners=100 * (unf["ret_mid"] > 0).mean() if len(unf) else np.nan, p_luck=p, verdict=verdict)


def summarize(df):
    if df.empty:
        return pd.DataFrame()
    df = df.copy()
    df["sig"] = df["date"] + "|" + df["ticker"] + "|" + df["signal_end"] + "|" + df["side"]
    pooled = df.drop_duplicates(["sig", "profile", "arm"]).assign(variant="ALL signals (unique)")
    out = []
    for srcset in ("schwab", "all"):
        base = pd.concat([df, pooled])
        if srcset == "schwab":
            base = base[base["source"] == "schwab"]
        for (prof, arm, variant), g in base.groupby(["profile", "arm", "variant"]):
            out.append(dict(source_set=srcset, profile=prof, arm=arm, variant=variant, **_stats(g, len(g))))
    return pd.DataFrame(out)


def write_reports(df, data_dir, reports_dir):
    data_dir, reports_dir = Path(data_dir), Path(reports_dir)
    data_dir.mkdir(parents=True, exist_ok=True)
    reports_dir.mkdir(parents=True, exist_ok=True)
    df.assign(signal_end=df.signal_end.astype(str)).round(4).to_csv(data_dir / "plan2.csv.gz", index=False)
    s = summarize(df)
    s.round(3).to_csv(data_dir / "plan2_summary.csv", index=False)
    L = ["# Plan v2: 6% spread rule + mid-limit entry, on real option quotes", "",
         "Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. "
         "The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). "
         "Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.", "",
         "`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. "
         "`avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. "
         "Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. "
         "**Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).", ""]
    if s.empty:
        L.append("No forward signals with a matching quote yet.")
    else:
        cols = ["arm", "quoted", "eligible", "share_6pct", "filled", "fill_rate", "days", "avg_filled", "win_filled", "avg_per_eligible", "avg_mid_instant",
                "avg_ask_instant", "missed_winners", "p_luck", "verdict"]

        def table(blk):
            T = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
            for r in blk.itertuples():
                T.append("| " + " | ".join("" if (isinstance(getattr(r, c), float) and np.isnan(getattr(r, c))) else (f"{getattr(r, c):.1f}" if isinstance(getattr(r, c), float) else str(getattr(r, c))) for c in cols) + " |")
            return T + [""]
        pooled = s[s.variant == "ALL signals (unique)"]
        for srcset, title in (("schwab", "Schwab real-time quotes (primary)"), ("all", "All quotes (Schwab + delayed Yahoo)")):
            for prof in ("A", "B"):
                blk = pooled[(pooled.source_set == srcset) & (pooled.profile == prof)]
                if len(blk):
                    L += [f"## {title} / profile {prof} / all testers pooled (each signal once)", ""] + table(blk)
        L += ["## By tester (all quotes, immediate arm)", ""]
        for prof in ("A", "B"):
            blk = s[(s.source_set == "all") & (s.profile == prof) & (s.arm == "immediate") & (s.variant != "ALL signals (unique)")]
            if len(blk):
                cols2 = ["variant"] + cols[1:]
                L += [f"### profile {prof}", "", "| " + " | ".join(cols2) + " |", "|" + "---|" * len(cols2)]
                for r in blk.sort_values("avg_per_eligible", ascending=False).itertuples():
                    L.append("| " + " | ".join("" if (isinstance(getattr(r, c), float) and np.isnan(getattr(r, c))) else (f"{getattr(r, c):.1f}" if isinstance(getattr(r, c), float) else str(getattr(r, c))) for c in cols2) + " |")
                L.append("")
    (reports_dir / "plan2.md").write_text("\n".join(L) + "\n")
    return s


def run(trades_dir, bars5_dir, quotes_dir, data_dir, reports_dir, now=None):
    df = compute(trades_dir, bars5_dir, quotes_dir, now)
    if df.empty:
        print("plan2: no forward signals with a matching quote yet")
        return None
    s = write_reports(df, data_dir, reports_dir)
    print(f"plan2: {len(df):,} scored signal-arms ({int(df.eligible.sum()):,} within 6%), summary rows {len(s)}")
    return s
