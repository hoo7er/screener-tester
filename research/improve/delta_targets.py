"""Contract targets for delta 0.20 / 0.27 (slightly OTM, user preference 2026-11-23) for the same v2 / v2-step-3x2 / OLD top-5 picks as v2_picks_5min (ATM + delta 0.35 exist there).
Same method as research/scripts/v2_option_targets.py: Black-Scholes strike from the stock's 20-day realized vol (hv20) and the same expiry per pick / profile (A ~7 DTE, B ~21 DTE).
Usage: python -I delta_targets.py <v2_contracts.csv> <out_csv>"""
import sys, numpy as np, pandas as pd
from scipy.stats import norm
x = pd.read_csv(sys.argv[1]); x = x[x.contract == 'ATM'].drop(columns=['symbol', 'strike', 'listed_expiry'])
rows = []
for dl in (0.20, 0.27):
    y = x.copy(); sg = np.where(y.side == 'CALL', 1, -1); T = np.maximum((pd.to_datetime(y.expiry) - pd.to_datetime(y.date)).dt.days, 1) / 365
    d1 = norm.ppf(np.where(sg > 0, dl, 1 - dl)); y['target_strike'] = (y.spot * np.exp(-(d1 * y.hv20 * np.sqrt(T)) + (0.045 + y.hv20 ** 2 / 2) * T)).round(2)
    y['contract'] = f'd{int(round(dl * 100))}'; rows.append(y)
X = pd.concat(rows, ignore_index=True); X.to_csv(sys.argv[2], index=False)
print('rows', len(X), X.groupby(['profile', 'contract']).size().to_dict())
print(X.groupby(['profile', 'contract']).apply(lambda z: ((z.target_strike / z.spot - 1) * np.where(z.side == 'CALL', 1, -1) * 100).median()).round(2).to_dict())
