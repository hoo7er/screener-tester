"""Descriptive null for the day filters (not part of the pre-registered pass): skip the same NUMBER of random P0 days 2000 times and compare the change in average per trade.
Usage: python -I null_dayskip.py <stress_trades_ATM.csv> <out.csv>"""
import sys, numpy as np, pandas as pd
T = pd.read_csv(sys.argv[1]); rng = np.random.default_rng(7); CUT = '2025-12-30'; rows = []
for f in ['F1', 'F2', 'F3']:
    for part in ['fit', 'chk']:
        x = T[(T.date < CUT) if part == 'fit' else (T.date >= CUT)]; days = x.date.unique(); sk = x[x[f]].date.unique(); k = len(sk)
        obs = x[~x[f]].net8.mean() - x.net8.mean(); sims = []
        for _ in range(2000):
            r = rng.choice(days, k, replace=False); sims.append(x[~x.date.isin(r)].net8.mean() - x.net8.mean())
        sims = np.array(sims); rows.append(dict(filter=f, period=part, days_skipped=k, trades_skipped=int(x[f].sum()), obs_change_per_trade_8pct=obs,
                                                null_p95=np.percentile(sims, 95), p_one_sided=(1 + (sims >= obs).sum()) / 2001))
R = pd.DataFrame(rows); R.to_csv(sys.argv[2], index=False); print(R.round(3).to_string(index=False))
