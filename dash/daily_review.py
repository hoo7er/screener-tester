"""Daily review for Live Paper (added 2026-12-15, owner: 'every day the system learns from itself and its mistakes, especially the losses').

Reads the paper trader's own results (paper/trades.csv, paper/quotes_<day>.csv) and the Alpaca live trades, and writes three small JSON files for the Live Paper page:
  lp_loss.json    where the losses come from: the reference rule set's trades cut by exit reason, side, days to expiry, entry time, option spread and time held
  lp_review.json  one row per live trade: how it ended, best/worst point on the 5-minute checks, live fill against the paper trader, and a plain takeaway
  lp_hypo.json    the written hypotheses register (dash/hypotheses.json, kept by hand with the owner): every new rule set must point at a loss it is meant to fix

Nothing here changes a trade or a rule. Patterns on a few days are only CANDIDATES: the page says so, and a hypothesis moves toward live trading only by being tested as a paper-trader rule set
and ranked by the selector."""
import os
import json
import datetime as dt
import numpy as np
import pandas as pd

REF = "P0f"                       # same entries and contracts as the live P2f / P0f; the live P2f differs from it only in its fixed +15 % target
MIN_N = 15                        # fewer trades than this in a cut: "too few trades"
BIG = 3.0                         # points of average result away from the overall average that count as worth a look


def _num(v, d=2):
    try:
        return None if v is None or v != v else round(float(v), d)
    except Exception:
        return None


def _t(s):
    return pd.to_datetime(str(s).replace(" PT", ""), errors="coerce")


def prep(paper):
    p = paper[paper.rs == REF].copy()
    if p.empty:
        return p
    p["entry_t"] = p.entry_pt.map(_t); p["exit_t"] = p.exit_pt.map(_t)
    p["held_min"] = (p.exit_t - p.entry_t).dt.total_seconds() / 60
    p["dte"] = (pd.to_datetime(p.exp) - pd.to_datetime(p.day)).dt.days
    p["hr"] = p.entry_t.dt.hour + p.entry_t.dt.minute // 30 * 0.5
    return p


def cuts(p):
    """Rows for the Loss review table."""
    if p.empty:
        return []
    avg = p.ret_pct.mean()
    rows = []

    def add(group, label, g):
        n = len(g)
        if n == 0:
            return
        a = g.ret_pct.mean(); w = (g.ret_pct > 0).mean() * 100; days = g.day.nunique(); diff = a - avg
        if group == "How the trade ended":
            rd = "the outcome itself, not a cause" if n >= MIN_N else "too few trades to read"
        elif n < MIN_N:
            rd = "too few trades to read"
        elif abs(diff) < BIG:
            rd = "about average"
        else:
            rd = ("better" if diff > 0 else "worse") + f" than average by {abs(diff):.1f} points" + (" (few days: could be one market mood)" if days < 5 else " (a candidate, not a conclusion)")
        rows.append(dict(key=f"{group}: {label}", group=group, cut=label, trades=n, days=int(days), win_pct=round(w, 1), avg_pct=round(a, 2), total_pct=round(g.ret_pct.sum(), 1), reading=rd))

    for r, g in p.groupby(p.exit_reason.fillna("still open")):
        add("How the trade ended", str(r), g)
    for s, g in p.groupby("side"):
        add("Side", "calls" if s == "CALL" else "puts", g)
    for lab, lo, hi in (("up to 5 days", -1, 5), ("6 to 8 days", 5, 8), ("9 days or more", 8, 99)):
        add("Days to expiry", lab, p[(p.dte > lo) & (p.dte <= hi)])
    for lab, lo, hi in (("before 7:00 AM", 0, 7), ("7:00 to 7:30 AM", 7, 7.5), ("7:30 to 8:00 AM", 7.5, 8), ("8:00 to 10:00 AM", 8, 10.5)):
        add("Entry time (PT)", lab, p[(p.hr >= lo) & (p.hr < hi)] if lo else p[p.hr < hi])
    for lab, lo, hi in (("2 % or less", -1, 2), ("2 to 4 %", 2, 4), ("4 to 6 %", 4, 6), ("6 to 8 %", 6, 9)):
        add("Option spread", lab, p[(p.spread_pct > lo) & (p.spread_pct <= hi)])
    for lab, lo, hi in (("10 minutes or less", -1, 10), ("10 to 60 minutes", 10, 60), ("1 to 2 hours", 60, 120), ("over 2 hours", 120, 9999)):
        add("Time held", lab, p[(p.held_min > lo) & (p.held_min <= hi)])
    return rows


def _quotes(paper_dir, day, cache={}):
    k = (paper_dir, day)
    if k not in cache:
        f = os.path.join(paper_dir, f"quotes_{day}.csv")
        try:
            q = pd.read_csv(f); q["sym"] = q.symbol.astype(str).str.replace(" ", ""); cache[k] = q
        except Exception:
            cache[k] = None
    return cache[k]


def reviews(paper, paper_dir, trades):
    """One row per live trade that was bought: facts first, then a plain takeaway."""
    rows = []
    for t in trades:
        if t.get("state") not in ("closed", "open", "selling"):
            continue
        day, occ, rs = t["day"], t.get("occ_symbol"), t.get("rule_set")
        pr = paper[(paper.day.astype(str) == str(day)) & (paper.symbol.astype(str).str.replace(" ", "") == str(occ)) & (paper.rs == rs)]
        pr = pr.iloc[0] if len(pr) else None
        ent = _t(pr.entry_pt) if pr is not None else pd.NaT
        ext = _t(pr.exit_pt) if (pr is not None and pr.exit_pt == pr.exit_pt) else pd.NaT
        held = round((ext - ent).total_seconds() / 60) if ent == ent and ext == ext else None
        best = worst = after = after_pt = None
        q = _quotes(paper_dir, day)
        if q is not None and pr is not None and ent == ent:
            g = q[q.sym == str(occ)]
            hh = lambda s: int(str(s)[:2]) * 60 + int(str(s)[3:5])
            lo = ent.hour * 60 + ent.minute; hi = (ext.hour * 60 + ext.minute) if ext == ext else 9999
            g = g[g.pt.map(hh).between(lo, hi)]
            if len(g) and pr.entry_px:
                best, worst = round((g.bid.max() / pr.entry_px - 1) * 100, 1), round((g.bid.min() / pr.entry_px - 1) * 100, 1)
            if ext == ext and pr.entry_px:  # what the contract did AFTER we sold (other rule sets keep it quoted); read-only hindsight
                ga = q[q.sym == str(occ)]
                ga = ga[ga.pt.map(hh) > ext.hour * 60 + ext.minute]
                if len(ga):
                    k = ga.bid.idxmax(); after, after_pt = round((ga.bid.max() / pr.entry_px - 1) * 100, 1), str(ga.loc[k, "pt"])[:5]
        res, pres = t.get("result_pct"), t.get("paper_result_pct")
        reason = str(pr.exit_reason) if pr is not None and pr.exit_reason == pr.exit_reason else ("still open" if t["state"] != "closed" else "")
        bits = []
        if t["state"] == "closed" and res is not None:
            if res <= 0 and held is not None and held <= 10 and "VWAP" in reason:
                bits.append(f"Stopped out {held} minutes after entry at the first VWAP check" + (", and the contract never traded above our entry price" if best is not None and best <= 0 else ""))
            elif res <= 0 and best is not None and best <= 0:
                bits.append("Never traded above the entry price on the 5-minute checks")
            elif res <= 0 and best is not None and best >= 8:
                bits.append(f"Was up to {best:+.0f} % on the 5-minute checks and gave it back before the +15 % lock")
            elif res <= 0:
                bits.append("Never got near the +15 % lock")
            else:
                bits.append("Reached the profit target" if "profit" in reason else "Closed with a gain")
            if after is not None and after >= 15 and res <= 0:
                bits.append(f"after we sold, the contract's bid rose to {after:+.0f} % of our entry price by {after_pt} PT (hindsight only: this stop cut a trade that later reached the +15 % target)")
            elif after is not None and after >= 5 and res <= 0:
                bits.append(f"after we sold, the bid recovered to {after:+.0f} % by {after_pt} PT")
            if pres is not None and res - pres <= -3:
                bits.append(f"the live fill was {pres - res:.1f} points worse than the paper trader")
            elif pres is not None and res - pres >= 3:
                bits.append(f"the live fill was {res - pres:.1f} points better than the paper trader")
        else:
            bits.append("Still open: reviewed after the close")
        rows.append(dict(id=len(rows) + 1, day=day, contract=t.get("contract"), rule_set=rs, result_pct=res, result_usd=t.get("result_usd"), exit_reason=reason, held_min=held,
                         best_pct=best, worst_pct=worst, after_exit_best_pct=after, after_exit_best_pt=after_pt, paper_result_pct=pres, takeaway="; ".join(bits) + "."))
    rows.sort(key=lambda r: (r["day"], r["id"]), reverse=True)
    for i, r in enumerate(rows):
        r["id"] = i + 1
    return rows


def hypotheses(here):
    f = os.path.join(here, "hypotheses.json")
    try:
        return json.load(open(f))
    except Exception:
        return []


def build(paper, paper_dir, trades, out_dir, here=None):
    here = here or os.path.dirname(os.path.abspath(__file__))
    p = prep(paper)
    loss = cuts(p)
    rev = reviews(paper, paper_dir, trades)
    hyp = hypotheses(here)
    for name, rows in (("lp_loss", loss), ("lp_review", rev), ("lp_hypo", hyp)):
        json.dump(rows, open(os.path.join(out_dir, name + ".json"), "w"), indent=1)
    return loss, rev, hyp


def post_mortem(rev, loss, day):
    """Two or three plain sentences for the evening message."""
    today = [r for r in rev if r["day"] == day and r["result_pct"] is not None]
    if not today:
        s = "No live trade closed today."
    else:
        w = sum(1 for r in today if r["result_pct"] > 0)
        s = f"{len(today)} live trades closed today: {w} won, {len(today) - w} lost, {sum(r['result_usd'] or 0 for r in today):+.0f} dollars. " + " ".join(f"{r['contract']} ({r['rule_set']}): {r['takeaway']}" for r in today if r["result_pct"] <= 0)
    worst = [r for r in loss if r["trades"] >= MIN_N and "worse" in r["reading"] and r["group"] != "How the trade ended"]
    if worst:
        w0 = min(worst, key=lambda r: r["avg_pct"])
        s += f" Weakest group over all days: {w0['group'].lower()} = {w0['cut']} ({w0['trades']} trades, {w0['avg_pct']:+.1f} % average)."
    return s
