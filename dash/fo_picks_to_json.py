"""Every LIVE trade the forward model picked (taken = True, date from 2026-12-03), one row each, with its result. Usage: python3 -I fo_picks_to_json.py <fo_out_dir> <out.json>
Source: fo_trades.csv.gz of branch research-log (hoo7er/screener-tester). Each pick was chosen by a model trained only on EARLIER days.
Result = 2-hour share return from the 5-minute entry after the signal, net of a 0.05 % round-trip cost. win = result > 0.
Only live days are kept: each is added after the close and never rewritten; replay days before 2026-12-03 are left out."""
import sys, json, math
import pandas as pd

FO, OUT = sys.argv[1], sys.argv[2]
LIVE_START = "2026-12-03"
f = pd.read_csv(f"{FO}/fo_trades.csv.gz")
t = f[f.taken.astype(str).str.lower().isin(["true", "1"]) & (f.date >= LIVE_START)].copy()
t = t.sort_values(["date", "decision_end", "ticker"], kind="stable")
rows = []
for r in t.itertuples():
    nan = lambda v: None if (isinstance(v, float) and math.isnan(v)) else v
    rows.append(dict(date=r.date, time_pt=r.mins_pt, ticker=r.ticker, side=r.side, model_p_win=round(float(r.p_win), 3), n_testers=int(r.n_testers),
                     net_2h_pct=round(float(r.net_2h), 3), win=int(r.win), period="live"))
code = open(__file__, encoding="utf-8").read()
meta = [dict(label="fo_picks_to_json.py", value=code, type="code", lang="python"),
        dict(label="Input", value="research/fo/out/fo_trades.csv.gz (hoo7er/screener-tester, branch research-log): the live days (from 2026-12-03) with the model's score and whether it picked it"),
        dict(label="Measure", value="Shares, entry at the 5-min open after the 15-min signal, 2-hour hold, net of 0.05 % round-trip cost. A win = result > 0. Not options.")]
json.dump(dict(rows=rows, meta=meta), open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
print(len(rows), rows[0]["date"], rows[-1]["date"], sum(r["win"] for r in rows))
