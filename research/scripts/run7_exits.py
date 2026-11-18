"""Run 7 step 2: replay a pre-specified grid of NEW exits on the real 15-min option bars (cell37_option_bars), per trade.
Conventions (calibrated: our T13/S25 replay matches the Colab 'PLAN T13/S25' strict column on 99.7 % of trades, mean -7.53 vs -7.55):
entry = open of the first option bar at/after decision_end; target = resting limit, fills at +T only if the bar high clears +T+2.5 %;
stops / trails trigger on a bar CLOSE and fill at the next 15-min slot's open if that bar exists (else that close), minus 2.5 %;
time stop = open of the 12:45 PT bar on trading day 2 (A) / 7 (B) after entry, minus 2.5 %; else last close of the path minus 2.5 %.
Entry cost (half of the spread) is subtracted later (-2.5 at 5 % spread, -1.25 at 2.5 %).
Usage: python -I run7_exits.py <scratch_dir>"""
import sys, itertools, numpy as np, pandas as pd
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run7_sim import P, sim
S = sys.argv[1]
z = np.load(f'{S}/work/paths.npz')
t = pd.read_csv(f'{S}/big/cell37_scenario_trades.csv')
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv').drop_duplicates(['date', 'ticker', 'side', 'decision_end'])
t = t.merge(e[['date', 'ticker', 'side', 'decision_end', 'atr_pct']], how='left', on=['date', 'ticker', 'side', 'decision_end'])
p = P(z, t.atr_pct.values); p.sg = np.where(t.side == 'CALL', 1, -1)
X = {}
isA = (t.profile == 'A').values
# E0: the Colab's own 35 scenarios (strict column)
for c in [c for c in t.columns if c.endswith('__ret_s')]:
    X['C37|' + c[:-7]] = t[c].values
# E1: trailing grid
for act, tr, Sx in itertools.product([0, 10, 15, 20, 30, 50], [10, 15, 20, 25, 30, 40], [None, 25, 40, 60]):
    X[f'TR|act{act}_tr{tr}_S{Sx}'] = sim(p, act=act, tr=tr, S=Sx)
print('E1', len(X), flush=True)
# E2: partial take-profit then trail the rest
for pf, pT, tr, Sx in itertools.product([1 / 3, 1 / 2, 2 / 3], [10, 13, 20, 30], [10, 15, 20, 30], [25, 40, None]):
    X[f'PT|f{pf:.2f}_T{pT}_tr{tr}_S{Sx}'] = sim(p, pf=pf, pT=pT, tr=tr, S=Sx)
print('E2', len(X), flush=True)
# E3: time-of-day / fixed-hold exits (with optional stop); only valid days per profile (bd > cap -> no-op = time stop)
for bd, mn, Sx in itertools.product(range(0, 8), [600, 720, 900, 945], [None, 25, 40]):
    v = sim(p, tod=(bd, mn), S=Sx)
    if bd > 2:
        v = np.where(isA, np.nan, v)
    X[f'TOD|d{bd}_{mn // 60:02d}{mn % 60:02d}ET_S{Sx}'] = v
print('E3', len(X), flush=True)
# E4: stock-based ATR stop / target (option sold at next-slot open)
for k, m in itertools.product([0.5, 0.75, 1.0, 1.5, None], [0.5, 1.0, 1.5, 2.0, 3.0, None]):
    if k is None and m is None:
        continue
    X[f'ATR|k{k}_m{m}'] = sim(p, katr=k, matr=m)
print('E4', len(X), flush=True)
# E5: delayed entry with confirmation (entry at bar `start` open only if the option's close at start-1 is above / below the signal-bar open)
for st in [1, 2, 4]:
    up = p.C[:, st - 1] > p.e; dn = p.C[:, st - 1] < p.e
    ok = ~np.isnan(p.O[:, st])
    for nm, kw in [('T13S25', dict(T=13, S=25)), ('act15tr15', dict(act=15, tr=15)), ('time', dict())]:
        v = sim(p, start=st, **kw)
        X[f'DLY|s{st}_up_{nm}'] = np.where(up & ok, v, np.nan)
        X[f'DLY|s{st}_dn_{nm}'] = np.where(dn & ok, v, np.nan)
print('E5', len(X), flush=True)
out = pd.DataFrame(X); out.insert(0, 'row', np.arange(len(t)))
out.to_pickle(f'{S}/work/exits.pkl')
print(out.shape)
