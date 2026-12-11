"""Convert research/fo/out/fo_daily.csv (+ the two FO scripts) into fo_daily.json for the Forward Trade Ledger dashboard.
Usage: python3 fo_to_json.py <research-log checkout> <out.json>"""
import sys, json, math
import pandas as pd
rl, out = sys.argv[1], sys.argv[2]
d = pd.read_csv(f"{rl}/research/fo/out/fo_daily.csv")
cols = ["date","all_n","all_win_pct","all_avg_net_pct","fo_n","fo_win_pct","fo_avg_net_pct","fo_20d_win_pct","fo_20d_avg_net_pct"]
rows = []
for r in d[cols].to_dict("records"):
    rows.append({k: (None if (isinstance(v, float) and math.isnan(v)) else (int(v) if k.endswith("_n") else v)) for k, v in r.items()})
rd = lambda p: open(f"{rl}/research/fo/{p}", encoding="utf-8").read()
meta = [{"label": "fo_model.py", "value": rd("fo_model.py"), "type": "code", "lang": "python"},
        {"label": "fo_build.py", "value": rd("fo_build.py"), "type": "code", "lang": "python"},
        {"label": "Input", "value": "research/fo/fo_rows.csv.gz (hoo7er/screener-tester, branch research-log): every screener-lab tester entry replayed on Charles Schwab 5-min bars"},
        {"label": "Measure", "value": "Shares, entry at the 5-min open after the 15-min signal, 2-hour hold, net of 0.05 % round-trip cost. A win = net > 0."}]
json.dump({"rows": rows, "meta": meta}, open(out, "w"), ensure_ascii=False)
print(len(rows), rows[-1]["date"])
