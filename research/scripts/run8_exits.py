"""Run 8 step 2: NEW exit families on the real 15-min option bars (same conventions as run7_exits.py / run7_sim.py):
NP  = no-progress time stop: at bar k, if the option's close at bar k-1 is below th %, sell at bar k open (-2.5); else keep the base exit.
BE  = breakeven stop: once a close reaches +X %, exit on the first later close <= entry (next-slot open fill), optional initial stop / target / trail.
SX  = stock cross-back stop: exit when the stock is back at/through the decision price (katr=0) or 0.25 ATR against, optional ATR target.
SCL = scaled entry: half at the signal bar, the other half at bar k only if the option is down dd % (add on dip) or up (add on strength)
      by the close of bar k-1; each leg replayed with the same exit rule; equal dollars -> trade return = mean of leg returns
      (single half-leg return when the add condition fails).
Usage: python -I run8_exits.py <scratch_dir>"""
import sys, itertools, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run8_sim import P, sim, SL
S = sys.argv[1]
z = np.load(f'{S}/work/paths.npz')
t = pd.read_csv(f'{S}/big/cell37_scenario_trades.csv', usecols=['date', 'ticker', 'side', 'decision_end', 'profile'])
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv').drop_duplicates(['date', 'ticker', 'side', 'decision_end'])
t = t.merge(e[['date', 'ticker', 'side', 'decision_end', 'atr_pct']], how='left', on=['date', 'ticker', 'side', 'decision_end'])
p = P(z, t.atr_pct.values); p.sg = np.where(t.side == 'CALL', 1, -1)
N = p.N; ar = np.arange(N)
BASES = {'time': dict(), 'S40': dict(S=40), 'a15t15': dict(act=15, tr=15), 'T13S25': dict(T=13, S=25), 'a30t25S40': dict(act=30, tr=25, S=40)}
X = {}
base = {k: sim(p, retj=True, **kw) for k, kw in BASES.items()}
# NP: no-progress time stop
for (bn, (bv, bj)), k, th in itertools.product(base.items(), [2, 4, 8, 13, 26], [-10, 0, 5]):
    if k >= p.Lmax:
        continue
    ck = p.C[:, k - 1]; ok = ~np.isnan(p.O[:, k]) & ~np.isnan(ck)
    fire = ok & ((ck / p.e - 1) * 100 < th) & ((bj >= k) | (bj < 0))
    v = np.where(fire, (p.O[:, k] / p.e - 1) * 100 - SL, bv)
    X[f'NP|{bn}_k{k}_th{th}'] = v
print('NP', len(X), flush=True)
# BE: breakeven stop after +X
for be, (bn, kw) in itertools.product([5, 10, 15, 20, 30], [('none', {}), ('S25', dict(S=25)), ('S40', dict(S=40)), ('T30', dict(T=30)), ('T50S40', dict(T=50, S=40)), ('a30t20', dict(act=30, tr=20))]):
    X[f'BE|be{be}_{bn}'] = sim(p, be=be, **kw)
print('BE', len(X), flush=True)
# SX: stock cross-back
for k, m, (bn, kw) in itertools.product([0.0, 0.25], [None, 1.0, 2.0], [('none', {}), ('a15t15', dict(act=15, tr=15)), ('T30', dict(T=30))]):
    X[f'SX|k{k}_m{m}_{bn}'] = sim(p, katr=k, matr=m, **kw)
print('SX', len(X), flush=True)
# SCL: scaled entries
for k, (bn, kw) in itertools.product([1, 2, 4, 8], [('time', {}), ('a15t15', dict(act=15, tr=15)), ('T13S25', dict(T=13, S=25)), ('S40', dict(S=40))]):
    leg1 = sim(p, **kw); leg2 = sim(p, start=k, **kw)
    ck = p.C[:, k - 1]; ok = ~np.isnan(p.O[:, k]) & ~np.isnan(ck) & ~np.isnan(leg2)
    rk = (ck / p.e - 1) * 100
    # leg1 must still be open at bar k for the add to be possible
    _, j1 = sim(p, retj=True, **kw); open_k = (j1 >= k)
    for nm, cond in [('dip10', rk <= -10), ('dip20', rk <= -20), ('up10', rk >= 10), ('up0', rk > 0)]:
        add = ok & cond & open_k
        X[f'SCL|k{k}_{nm}_{bn}'] = np.where(add, (leg1 + leg2) / 2, leg1)
print('SCL', len(X), flush=True)
out = pd.DataFrame(X); out.insert(0, 'row', np.arange(len(t)))
out.to_pickle(f'{S}/work/exits8.pkl')
print(out.shape)
print(out.drop(columns='row').groupby(t.profile.values).mean().T.describe())
