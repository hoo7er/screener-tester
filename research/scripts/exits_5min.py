"""Test 1 (pre-registered 2026-11-19 19:15 PT): same screener trades, exits replayed on 5-min option bars vs the 15-min replay.
Usage: python -I exits_5min.py <scratch_dir> <bars_5min_dir> <out_dir>"""
import sys, os, glob, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run8_sim import P, sim
S, B5, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(1915); L_ = 700
K = ['date', 'ticker', 'side', 'decision_end']
t = pd.read_csv(f'{S}/big/cell37_scenario_trades.csv', usecols=K + ['profile', 'symbol'])
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv'); kk = list(map(tuple, t[K].values))
grp = {'all screener': set(map(tuple, e[~e.variant.str.contains('control|ctl')][K].values)),
       'top 5': set(map(tuple, e[e.variant == 'screener_top5'][K].values)), 'random control': set(map(tuple, e[e.variant == 'control_random'][K].values))}
G = {g: np.array([x in s for x in kk]) for g, s in grp.items()}
ob = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/opt5_*.csv.gz'))], ignore_index=True)
ob['ts'] = pd.to_datetime(ob.timestamp, utc=True).dt.tz_convert(NY)
ob = ob.sort_values(['symbol', 'ts']).drop_duplicates(['symbol', 'ts'])
by = {s: g for s, g in ob.groupby('symbol')}
N = len(t); O = np.full((N, L_), np.nan); H = O.copy(); Lo = O.copy(); C = O.copy(); SC = O.copy()
NXT = np.zeros((N, L_), bool); TIME = np.zeros((N, L_), bool); BD = np.full((N, L_), -1, np.int16); MIN = np.zeros((N, L_), np.int16)
de = pd.to_datetime(t.decision_end, utc=True).dt.tz_convert(NY)
for i in range(N):
    x = by.get(t.symbol.iat[i])
    if x is None: continue
    x = x[x.ts >= de.iat[i]]
    if not len(x): continue
    et = x.ts; mins = (et.dt.hour * 60 + et.dt.minute).values
    d0 = np.datetime64(de.iat[i].date()); bd = np.busday_count(d0, et.dt.date.values.astype('datetime64[D]'))
    cap = 2 if t.profile.iat[i] == 'A' else 7
    keep = (bd < cap) | ((bd == cap) & (mins <= 945)); x = x[keep]; bd = bd[keep]; mins = mins[keep]
    n = min(len(x), L_)
    if n == 0: continue
    O[i, :n] = x.open.values[:n]; H[i, :n] = x.high.values[:n]; Lo[i, :n] = x.low.values[:n]; C[i, :n] = x.close.values[:n]
    BD[i, :n] = bd[:n]; MIN[i, :n] = mins[:n]
    gap = np.diff(x.ts.values[:n]).astype('timedelta64[m]').astype(int)
    NXT[i, :n - 1] = (gap == 5) | ((mins[:n - 1] == 955) & (mins[1:n] == 570) & (np.diff(bd[:n]) >= 1))
    TIME[i, :n] = (bd[:n] == cap) & (mins[:n] >= 945)
p5 = P(dict(O=O, H=H, L=Lo, C=C, SC=SC, NXT=NXT, TIME=TIME, BD=BD, MIN=MIN), np.ones(N)); p5.sg = np.where(t.side == 'CALL', 1, -1)
z15 = np.load(f'{S}/work/paths.npz'); p15 = P(z15, np.ones(N)); p15.sg = p5.sg
print('5-min paths with an entry bar:', int((~np.isnan(O[:, 0])).sum()), 'of', N, '; 15-min:', int((~np.isnan(z15['O'][:, 0])).sum()))
EX = {'PLAN T13/S25': dict(T=13, S=25), 'T20/S18': dict(T=20, S=18), 'T20/S25': dict(T=20, S=25), 'same-day 12:45 PT': dict(tod=(0, 945)),
      'trail +15/15': dict(act=15, tr=15), 'trail +10/10': dict(act=10, tr=10)}
def sflip(dd):
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(20000, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 20001
rows = []; dates = t.date.values
for exn, kw in EX.items():
    r5, j5 = sim(p5, retj=True, **kw); r15, j15 = sim(p15, retj=True, **kw)
    ar = np.arange(N)
    trig5 = (C[ar, np.clip(j5, 0, L_ - 1)] / p5.e - 1) * 100; trig15 = (z15['C'][ar, np.clip(j15, 0, z15['C'].shape[1] - 1)] / p15.e - 1) * 100
    stop5 = ('S' in kw) & (trig5 <= -kw.get('S', 999)) if 'S' in kw else np.zeros(N, bool)
    stop15 = (trig15 <= -kw.get('S', 999)) if 'S' in kw else np.zeros(N, bool)
    for prof in ['A', 'B']:
        for gname, gm in G.items():
            base = gm & (t.profile.values == prof) & ~np.isnan(r5) & ~np.isnan(r15)
            r = dict(exit=exn, profile=prof, group=gname)
            for part, pm in [('all', np.ones(N, bool)), ('fit', dates < CUT), ('chk', dates >= CUT),
                             ('2024', pd.Series(dates).str[:4].values == '2024'), ('2025', pd.Series(dates).str[:4].values == '2025'), ('2026', pd.Series(dates).str[:4].values == '2026')]:
                m = base & pm
                r[f'n_{part}'] = int(m.sum())
                r[f'avg5m_10_{part}'] = (r5[m] - 7.5).mean(); r[f'avg15m_10_{part}'] = (r15[m] - 7.5).mean()
                r[f'avg5m_5_{part}'] = (r5[m] - 2.5).mean(); r[f'avg15m_5_{part}'] = (r15[m] - 2.5).mean()
                if part in ('all', 'fit', 'chk'):
                    r[f'days_{part}'] = len(set(dates[m])); r[f'win5m_{part}'] = 100 * ((r5[m] - 2.5) > 0).mean(); r[f'win15m_{part}'] = 100 * ((r15[m] - 2.5) > 0).mean()
                    l5 = r5[m] - 2.5; l15 = r15[m] - 2.5
                    r[f'avgloss5m_{part}'] = l5[l5 <= 0].mean(); r[f'avgloss15m_{part}'] = l15[l15 <= 0].mean()
                    r[f'avgwin5m_{part}'] = l5[l5 > 0].mean(); r[f'avgwin15m_{part}'] = l15[l15 > 0].mean()
                    r[f'p_profit10_{part}'] = sflip(pd.Series(r5[m] - 7.5).groupby(dates[m]).mean().values)
                    r[f'p_improve_{part}'] = sflip(pd.Series(r5[m] - r15[m]).groupby(dates[m]).mean().values)
                    if 'S' in kw:
                        r[f'stop_trigger5m_{part}'] = trig5[m & stop5].mean(); r[f'stop_trigger15m_{part}'] = trig15[m & stop15].mean()
            rows.append(r)
R = pd.DataFrame(rows)
prim = (R.group == 'all screener').values
pv = R.loc[prim, 'p_profit10_chk'].fillna(1).values; o = np.argsort(pv); q = np.empty(len(pv))
q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; R.loc[prim, 'q_bh12'] = np.minimum(q, 1)
R['passes_profit'] = prim & (R.avg5m_10_fit > 0) & (R.avg5m_10_chk > 0) & (R.n_chk >= 100) & (R.days_chk >= 30) & (R.q_bh12 < 0.10)
R.to_csv(f'{OUT}/exits_5min.csv', index=False)
pd.set_option('display.width', 260)
c = ['exit', 'profile', 'group', 'n_all', 'win15m_all', 'win5m_all', 'avgloss15m_all', 'avgloss5m_all', 'avgwin15m_all', 'avgwin5m_all',
     'avg15m_5_all', 'avg5m_5_all', 'avg15m_10_all', 'avg5m_10_all', 'stop_trigger15m_all', 'stop_trigger5m_all']
print(R[c].round(1).to_string(index=False))
c2 = ['exit', 'profile', 'group', 'avg5m_10_fit', 'avg5m_10_chk', 'p_profit10_chk', 'q_bh12', 'passes_profit', 'avg15m_10_chk', 'p_improve_fit', 'p_improve_chk',
      'avg5m_10_2024', 'avg5m_10_2025', 'avg5m_10_2026']
print(R[R.group == 'all screener'][c2].round(3).to_string(index=False))
