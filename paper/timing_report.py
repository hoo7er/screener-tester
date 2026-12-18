"""Where does the time go between a 15-min bar closing and our first bid? Reads one day of the trader's stage-timing logs (st_timing_<day>.csv per round, st_entry_timing_<day>.csv per entry) and the Alpaca order log (alpaca_exec_<day>.csv).
Measurement only. Usage: python paper/timing_report.py <paper dir> <YYYY-MM-DD>"""
import sys, os
import pandas as pd


def secs(t):                                         # 'HH:MM:SS(.fff)' -> seconds since midnight
    if not isinstance(t, str) or not t: return None
    p = t.split(":"); return int(p[0]) * 3600 + int(p[1]) * 60 + float(p[2])


def main(d, day):
    f1, f2, f3 = (os.path.join(d, n) for n in (f"st_timing_{day}.csv", f"st_entry_timing_{day}.csv", f"alpaca_exec_{day}.csv"))
    if os.path.exists(f1):
        r = pd.read_csv(f1)
        print(f"ROUNDS ({len(r)}): seconds after the bar closed")
        for c, lab in (("waited_s", "round started (wait for last minute)"), ("score_s", "scoring took"), ("bar_close_to_scored_s", "scored at"), ("prefetch_s", "prefetch took"), ("bar_close_to_round_end_s", "round finished at")):
            x = pd.to_numeric(r[c], errors="coerce").dropna()
            if len(x): print(f"  {lab:40s} median {x.median():6.1f}  p90 {x.quantile(.9):6.1f}  max {x.max():6.1f}")
        if "minute_bars_have" in r:
            q = (pd.to_numeric(r.minute_bars_have, errors="coerce") / pd.to_numeric(r.minute_bars_of, errors="coerce")).dropna()
            if len(q): print(f"  stocks with the last minute in when the round started: median {q.median():.0%}, lowest {q.min():.0%}")
    else:
        print("no st_timing file for", day)
    if not os.path.exists(f2):
        print("no entries logged for", day); return
    e = pd.read_csv(f2); a = pd.read_csv(f3) if os.path.exists(f3) else pd.DataFrame()
    key = lambda s: str(s).replace(" ", "")
    rows = []
    for x in e.itertuples():
        row = dict(strategy=x.strategy, ticker=x.ticker, bar=x.bar, scored_s=None, paper_entry_s=x.bar_close_to_paper_entry_s)
        row["scored_s"] = (secs(x.scored) - secs(x.bar_close)) if secs(x.scored) is not None else None
        if len(a):
            m = a[(a.occ_symbol.map(key) == key(x.symbol)) & (a.action == "BUY")]
            sent, filled = m[m.status == "sent"], m[m.status == "filled"]
            if len(sent): row["order_sent_s"] = secs(sent.time_pt.iloc[0]) - secs(x.bar_close); row["sender_delay_s"] = secs(sent.time_pt.iloc[0]) - secs(x.paper_entry)
            if len(filled): row["filled_s"] = secs(filled.time_pt.iloc[0]) - secs(x.bar_close)
        rows.append(row)
    t = pd.DataFrame(rows); print(f"\nENTRIES ({len(t)}): seconds after the bar closed"); print(t.round(1).to_string(index=False))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
