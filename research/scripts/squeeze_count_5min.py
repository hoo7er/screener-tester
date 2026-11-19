"""5-min squeeze reader (pre-registered 2026-11-19 21:20 PT): how many red/orange dots before the fire, and the drift after it.
Usage: python -I squeeze_count_5min.py <panel5.pkl> <bars_5min_dir> <out_dir>"""
import sys, glob, numpy as np, pandas as pd
PK, B5, OUT = sys.argv[1:4]; NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(2120)
P = pd.read_pickle(PK)[['ticker', 'end', 'sq', 'mcol']]
st = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/stock5_*.csv.gz'))], ignore_index=True)
st['ts'] = pd.to_datetime(st.timestamp, utc=True).dt.tz_convert(NY); st = st[~st.ticker.isin(['SPY', 'QQQ'])].sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts'])
m = st.ts.dt.hour * 60 + st.ts.dt.minute; st = st[(m >= 570) & (m < 960)].copy(); st['end'] = st.ts + pd.Timedelta(minutes=5); st['d'] = st.ts.dt.date
allrows = []
for tk, g in st.groupby('ticker'):
    g = g.merge(P[P.ticker == tk][['end', 'sq', 'mcol']], on='end', how='left')
    H, L, C = g.high.values, g.low.values, g.close.values; n = len(C)
    di = pd.factorize(g.d.values)[0]; nd = di.max() + 1
    last = pd.Series(np.arange(n)).groupby(di).max().values; lim2 = np.where(di + 1 < nd, last[np.minimum(di + 1, nd - 1)], -1); lday = last[di]
    out = {}
    for sgn in (1, -1):
        jf1 = np.full(n, 9999); ja1 = jf1.copy(); jf2 = jf1.copy(); ja2 = jf1.copy()
        for k in range(1, 200):
            idx = np.minimum(np.arange(n) + k, n - 1); ok = (np.arange(n) + k) < n
            same = ok & (di[idx] == di) & (k <= 48); in2 = ok & (idx <= lim2) & (lim2 >= 0)
            u1 = H[idx] >= C * 1.015; d1 = L[idx] <= C * 0.985; u2 = H[idx] >= C * 1.02; d2 = L[idx] <= C * 0.98
            f1, a1 = (u1, d1) if sgn > 0 else (d1, u1); f2, a2 = (u2, d2) if sgn > 0 else (d2, u2)
            jf1 = np.where(same & f1 & (jf1 == 9999), k, jf1); ja1 = np.where(same & a1 & (ja1 == 9999), k, ja1)
            jf2 = np.where(in2 & f2 & (jf2 == 9999), k, jf2); ja2 = np.where(in2 & a2 & (ja2 == 9999), k, ja2)
        out[sgn] = ((jf1 < ja1).astype(float) - (ja1 < jf1).astype(float), np.where(lim2 >= 0, (jf2 < ja2).astype(float) - (ja2 < jf2).astype(float), np.nan),
                    (jf1 < ja1).astype(float), (ja1 < jf1).astype(float))
    def fwd(k):
        idx = np.minimum(np.arange(n) + k, lday); return C[idx] / C - 1
    rets = {h: fwd(k) for h, k in [('r15', 3), ('r30', 6), ('r60', 12), ('r120', 24)]}; rets['rclose'] = C[lday] / C - 1
    sq = g.sq.values; green = sq == 'green'
    tight = np.zeros(n, int); oran = np.zeros(n, int); runl = np.zeros(n, int); c_t = c_o = c_r = 0
    for i in range(n):
        tight[i], oran[i], runl[i] = c_t, c_o, c_r
        if green[i] or sq[i] is None or (isinstance(sq[i], float)): c_t = c_o = c_r = 0
        else: c_t += sq[i] in ('orange', 'red'); c_o += sq[i] == 'orange'; c_r += 1
    fire = green & np.r_[False, ~green[:-1]] & np.r_[False, pd.notna(g.sq.values[:-1])]
    mom = np.where(np.isin(g.mcol.values, ['aqua', 'blue']), 1, np.where(np.isin(g.mcol.values, ['red', 'yellow']), -1, 0))
    em = g.end.dt.hour * 60 + g.end.dt.minute
    win = ((em >= 585) & (em <= 900)).values & (g.d.astype(str).values >= '2024-03-01')
    for i in np.where(win & (mom != 0))[0]:
        s = mom[i]; o = out[s]
        allrows.append((tk, str(g.d.iat[i]), 'CALL' if s > 0 else 'PUT', int(g.end.iat[i].hour), bool(fire[i]), tight[i], oran[i], runl[i],
                        o[0][i], o[1][i], o[2][i], o[3][i], *[s * rets[h][i] * 100 for h in ['r15', 'r30', 'r60', 'r120', 'rclose']]))
    print(tk, flush=True)
D = pd.DataFrame(allrows, columns=['ticker', 'date', 'side', 'hour', 'fire', 'tight', 'orange', 'run', 'P1', 'P2', 'R1', 'W1', 'r15', 'r30', 'r60', 'r120', 'rclose'])
base = D.groupby(['date', 'side', 'hour'])[['P1', 'P2', 'r15', 'r30', 'r60', 'r120', 'rclose']].mean()
FI = D[D.fire].join(base, on=['date', 'side', 'hour'], rsuffix='_b')
def sflip(dd):
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(20000, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 20001
B = [(0, 0), (1, 3), (4, 6), (7, 10), (11, 15), (16, 25), (26, 9999)]
rows = []
for col in ['tight', 'orange', 'run']:
    for lo, hi in B:
        x = FI[(FI[col] >= lo) & (FI[col] <= hi)]
        r = dict(count=col, bucket=f'{lo}-{hi}' if hi < 9999 else f'{lo}+', primary=(col == 'tight' and lo > 0))
        for part, pm in [('all', np.ones(len(x), bool)), ('fit', (x.date < CUT).values), ('chk', (x.date >= CUT).values)]:
            xx = x[pm]; r[f'n_{part}'] = len(xx); r[f'days_{part}'] = xx.date.nunique()
            for pk in ['P1', 'P2']:
                dd = (xx[pk] - xx[f'{pk}_b']) * 100
                r[f'{pk}_edge_{part}'] = 100 * xx[pk].mean(); r[f'{pk}_vs_base_{part}'] = dd.mean()
                if part == 'chk' or part == 'all': r[f'{pk}_p_{part}'] = sflip(dd.groupby(xx.date.values).mean().dropna().values)
            if part == 'all':
                r['right1st'] = 100 * xx.R1.mean(); r['wrong1st'] = 100 * xx.W1.mean()
                for h in ['r15', 'r30', 'r60', 'r120', 'rclose']:
                    r[f'{h}_mean'] = xx[h].mean(); r[f'{h}_vs_base'] = (xx[h] - xx[f'{h}_b']).mean(); r[f'{h}_rightway'] = 100 * (xx[h] > 0).mean()
        for y in ['2024', '2025', '2026']:
            xx = x[x.date.str[:4] == y]; r[f'P1_vs_base_{y}'] = ((xx.P1 - xx.P1_b) * 100).mean(); r[f'r60_vs_base_{y}'] = (xx.r60 - xx.r60_b).mean()
        rows.append(r)
R = pd.DataFrame(rows)
pm = R.primary.values; pv = np.concatenate([R.loc[pm, 'P1_p_chk'].fillna(1).values, R.loc[pm, 'P2_p_chk'].fillna(1).values])
o = np.argsort(pv); q = np.empty(len(pv)); q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; q = np.minimum(q, 1)
R.loc[pm, 'P1_q'] = q[:pm.sum()]; R.loc[pm, 'P2_q'] = q[pm.sum():]
R['passes'] = pm & (((R.P1_vs_base_fit > 0) & (R.P1_vs_base_chk > 0) & (R.P1_q < 0.10)) | ((R.P2_vs_base_fit > 0) & (R.P2_vs_base_chk > 0) & (R.P2_q < 0.10))) & (R.n_chk >= 100) & (R.days_chk >= 30)
R.to_csv(f'{OUT}/squeeze_count_5min.csv', index=False)
pd.set_option('display.width', 260)
print('fires', int(D.fire.sum()), 'baseline bars', len(D))
c = ['count', 'bucket', 'n_all', 'right1st', 'wrong1st', 'P1_vs_base_all', 'P1_vs_base_fit', 'P1_vs_base_chk', 'P1_q', 'P2_vs_base_fit', 'P2_vs_base_chk', 'P2_q', 'passes',
     'r15_vs_base', 'r30_vs_base', 'r60_vs_base', 'r120_vs_base', 'rclose_vs_base', 'r60_rightway', 'P1_vs_base_2024', 'P1_vs_base_2025', 'P1_vs_base_2026']
print(R[c].round(2).to_string(index=False))
