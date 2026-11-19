"""B. Indicator audit (pre-registered 2026-11-19 20:45 PT): each screener indicator alone (and VWAP) as a direction call on 5-min bars.
Usage: python -I indicator_audit.py <panel5.pkl> <bars_5min_dir> <out_csv>"""
import sys, glob, numpy as np, pandas as pd
PK, B5, OUT = sys.argv[1:4]; NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(2046)
P = pd.read_pickle(PK)
st = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/stock5_*.csv.gz'))], ignore_index=True)
st['ts'] = pd.to_datetime(st.timestamp, utc=True).dt.tz_convert(NY); st = st[~st.ticker.isin(['SPY', 'QQQ'])].sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts'])
m = st.ts.dt.hour * 60 + st.ts.dt.minute; st = st[(m >= 570) & (m < 960)].copy(); st['d'] = st.ts.dt.date
tp = (st.high + st.low + st.close) / 3
st['vwap'] = (tp * st.volume).groupby([st.ticker, st.d]).cumsum() / st.volume.groupby([st.ticker, st.d]).cumsum().clip(lower=1)
rows = []
for tk, g in st.groupby('ticker'):
    H, L, C = g.high.values, g.low.values, g.close.values; ends = (g.ts + pd.Timedelta(minutes=5)).values
    di = pd.factorize(g.d.values)[0]; nd = di.max() + 1; n = len(C)
    last = pd.Series(np.arange(n)).groupby(di).max().values; lim2 = np.where(di + 1 < nd, last[np.minimum(di + 1, nd - 1)], -1)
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
    em = pd.DatetimeIndex(ends).tz_localize('UTC').tz_convert(NY); mm = em.hour * 60 + em.minute
    keep = (mm >= 585) & (mm <= 780) & (mm % 15 == 0)
    rows.append(pd.DataFrame({'ticker': tk, 'end': em[keep], 'close': C[keep], 'vwap': g.vwap.values[keep],
                              'P1c': out[1][0][keep], 'P2c': out[1][1][keep], 'P1p': out[-1][0][keep], 'P2p': out[-1][1][keep],
                              'R1c': out[1][2][keep], 'W1c': out[1][3][keep], 'R1p': out[-1][2][keep], 'W1p': out[-1][3][keep]}))
    print(tk, flush=True)
X = pd.concat(rows, ignore_index=True).merge(P, on=['ticker', 'end'], how='inner', suffixes=('', '_p'))
X['date'] = X.end.dt.date.astype(str); X = X[X.date >= '2024-03-01']
fresh = (X.fired <= 4) & (X.tight >= 4)
IND = {'5m ribbon': np.where(X.rib == 'lime', 1, -1), '5m price vs ribbon': np.where(X.pxv == 'above', 1, np.where(X.pxv == 'below', -1, 0)),
       '5m momentum sign': np.where(X.mcol.isin(['aqua', 'blue']), 1, -1), '5m momentum colour': np.where(X.mcol == 'aqua', 1, np.where(X.mcol == 'red', -1, 0)),
       '1H ribbon': np.where(X.rib_1h == 'lime', 1, -1), '1H price vs ribbon': np.where(X.pxv_1h == 'above', 1, np.where(X.pxv_1h == 'below', -1, 0)),
       '1H momentum sign': np.sign(X.mom_1h), 'squeeze fire (fresh) x momentum': np.where(fresh, np.where(X.mcol.isin(['aqua', 'blue']), 1, -1), 0),
       'price vs session VWAP': np.sign(X.close - X.vwap), '5m checklist >= 5 of 6': np.where(X.c_call >= 5, 1, np.where(X.c_put >= 5, -1, 0))}
def sflip(dd):
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(20000, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 20001
res = []
for name, dvec in IND.items():
    dvec = np.asarray(dvec)
    for pk in ['P1', 'P2']:
        y = np.where(dvec > 0, X[f'{pk}c'], np.where(dvec < 0, X[f'{pk}p'], np.nan)) * 100
        r = dict(indicator=name, score=pk)
        for part, pm in [('all', np.ones(len(X), bool)), ('fit', (X.date < CUT).values), ('chk', (X.date >= CUT).values),
                         ('2024', (X.date.str[:4] == '2024').values), ('2025', (X.date.str[:4] == '2025').values), ('2026', (X.date.str[:4] == '2026').values)]:
            ok = pm & ~np.isnan(y); r[f'n_{part}'] = int(ok.sum()); r[f'edge_{part}'] = y[ok].mean()
            if part in ('all', 'fit', 'chk'):
                r[f'p_{part}'] = sflip(pd.Series(y[ok]).groupby(X.date.values[ok]).mean().values)
                if pk == 'P1':
                    rr = np.where(dvec > 0, X.R1c, X.R1p); ww = np.where(dvec > 0, X.W1c, X.W1p)
                    r[f'right_{part}'] = 100 * rr[ok].mean(); r[f'wrong_{part}'] = 100 * ww[ok].mean()
        r['share_with_call'] = 100 * np.mean(dvec != 0)
        res.append(r)
R = pd.DataFrame(res)
pv = R.p_chk.fillna(1).values; o = np.argsort(pv); q = np.empty(len(pv)); q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]
R['q_bh20'] = np.minimum(q, 1); R['passes'] = (R.edge_fit > 0) & (R.edge_chk > 0) & (R.q_bh20 < 0.10)
R.to_csv(OUT, index=False); pd.set_option('display.width', 250)
print('rows', len(X), 'days', X.date.nunique())
print(R[['indicator', 'score', 'share_with_call', 'n_all', 'right_all', 'wrong_all', 'edge_all', 'edge_fit', 'edge_chk', 'p_chk', 'q_bh20', 'passes', 'edge_2024', 'edge_2025', 'edge_2026']].round(2).to_string(index=False))
