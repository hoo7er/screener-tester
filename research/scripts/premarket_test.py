"""Pre-market test (pre-registered 2026-11-19 08:30 PT). Usage: python -I premarket_test.py <scratch_dir> <premarket_dir> <out_dir>"""
import sys, glob, pickle, numpy as np, pandas as pd
S, PM, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(830)
pm = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{PM}/premarket_bars_*.csv.gz'))], ignore_index=True)
pm['et'] = pd.to_datetime(pm.time, utc=True).dt.tz_convert(NY); pm['d'] = pm.et.dt.date.astype(str)
pmv = pm.groupby(['ticker', 'd']).agg(pm_vol=('Volume', 'sum'), pm_first=('Open', 'first'), pm_last=('Close', 'last')).reset_index()
ix = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{PM}/index_bars_*.csv.gz'))], ignore_index=True)
ix['et'] = pd.to_datetime(ix.time, utc=True).dt.tz_convert(NY); ix['d'] = ix.et.dt.date.astype(str)
ix = ix.sort_values(['ticker', 'et']).drop_duplicates(['ticker', 'time'])
spy = ix[ix.ticker == 'SPY'].groupby('d').agg(o=('Open', 'first'), c=('Close', 'last')).sort_index()
spy['gap'] = (spy.o / spy.c.shift(1) - 1) * 100
sb = pickle.load(open(f'{S}/big/stock.clean.pkl', 'rb'))['adj']
MAXK = 70; rows = []
for tk, s in sb.items():
    s = s.sort_index()[['Open', 'High', 'Low', 'Close']].copy(); s.index = s.index.tz_convert(NY)
    mins = s.index.hour * 60 + s.index.minute; s = s[(mins >= 570) & (mins < 960)]
    mins = (s.index.hour * 60 + s.index.minute).values; d = np.array(s.index.date, dtype='datetime64[D]')
    n = len(s); O, H, L, C = (s[c].values for c in ['Open', 'High', 'Low', 'Close'])
    day_idx = pd.factorize(d)[0]; nd = day_idx.max() + 1
    first = pd.Series(np.arange(n)).groupby(day_idx).min().values; last = pd.Series(np.arange(n)).groupby(day_idx).max().values
    days = np.array([str(x) for x in pd.unique(d)])
    dO = O[first]; dC = C[last]; dH = pd.Series(H).groupby(day_idx).max().values; dL = pd.Series(L).groupby(day_idx).min().values
    atr = pd.Series((dH - dL) / dC * 100).shift(1).rolling(14).mean().values
    v = pmv[pmv.ticker == tk].set_index('d').pm_vol.reindex(days)
    vratio = (v / v.shift(1).rolling(20, min_periods=10).mean()).values
    for di in range(15, nd):
        ds = days[di]
        if ds < '2024-03-06' or ds > '2026-11-16' or mins[first[di]] != 570: continue
        f = first[di]; p0 = dO[di]; gap = (p0 / dC[di - 1] - 1) * 100; a_ = atr[di]
        if not np.isfinite(a_) or a_ <= 0: continue
        nxt_last = last[di + 1] if di + 1 < nd else -1
        sg_spy = spy.gap.get(ds, np.nan)
        for sgn in (1, -1):
            out = []
            for x, lim in [(1.5, 'h'), (2.0, 'd')]:
                if lim == 'h': idx = np.arange(f, min(f + 16, last[di] + 1))
                else:
                    if nxt_last < 0: out += [np.nan, np.nan]; continue
                    idx = np.arange(f, nxt_last + 1)
                up = H[idx] >= p0 * (1 + x / 100); dn = L[idx] <= p0 * (1 - x / 100)
                fav, adv = (up, dn) if sgn > 0 else (dn, up)
                jf = np.argmax(fav) if fav.any() else 999; ja = np.argmax(adv) if adv.any() else 999
                out += [float(jf < ja), float(ja < jf)]
            gu = gap / a_
            rows.append((ds, tk, 'CALL' if sgn > 0 else 'PUT', gu * sgn, vratio[di], gap, sg_spy * sgn if np.isfinite(sg_spy) else np.nan, *out))
    print(tk, len(rows), flush=True)
D = pd.DataFrame(rows, columns=['date', 'ticker', 'side', 'gap_atr_with', 'pmv_ratio', 'gap_pct', 'spy_gap_with', 'P1_r', 'P1_w', 'P2_r', 'P2_w'])
D.to_pickle(f'{OUT}/pm_rows.pkl')
big = D.gap_atr_with.abs() >= 0.5
SEL = {'G1 gap-and-go, pre-market volume >= 2x': big & (D.gap_atr_with > 0) & (D.pmv_ratio >= 2),
       'G2 fade a quiet gap (pre-market volume < 1x)': big & (D.gap_atr_with < 0) & (D.pmv_ratio < 1),
       'M1 gap with SPY gap >= 0.25 %': big & (D.gap_atr_with > 0) & (D.spy_gap_with >= 0.25)}
MIRROR = {'G1 mirror: fade a heavy-volume gap': big & (D.gap_atr_with < 0) & (D.pmv_ratio >= 2),
          'G2 mirror: go with a quiet gap': big & (D.gap_atr_with > 0) & (D.pmv_ratio < 1),
          'M1 mirror: fade a gap with SPY': big & (D.gap_atr_with < 0) & (D.spy_gap_with <= -0.25),
          'gap-and-go, any volume': big & (D.gap_atr_with > 0), 'fade any gap': big & (D.gap_atr_with < 0),
          'gap against SPY, go with stock gap': big & (D.gap_atr_with > 0) & (D.spy_gap_with <= -0.25)}
base = pd.Series(True, index=D.index)
def cell_diff(sel, y):
    z = D.assign(y=y)
    a = z[sel & z.y.notna()].groupby(['date', 'side']).y.agg(['sum', 'size']); b = z[base & z.y.notna()].groupby(['date', 'side']).y.mean().rename('bm')
    g = a.join(b, how='inner')
    if len(g) == 0: return np.array([])
    g['w'] = g['sum'] - g['size'] * g['bm']; dd = g.groupby(level=0)[['w', 'size']].sum(); return (dd.w / dd['size']).values
def sflip(dd):
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(20000, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 20001
out = []
for prim, dct in [(True, SEL), (False, MIRROR)]:
    for name, m in dct.items():
        for sidef in [None, 'CALL', 'PUT']:
            for pk in ['P1', 'P2']:
                y = (D[f'{pk}_r'] - D[f'{pk}_w']) * 100; sel0 = m & ((D.side == sidef) if sidef else True)
                r = dict(test=name + (f' | {sidef}' if sidef else ''), score=pk, primary=prim and sidef is None)
                for part, pmk in [('fit', D.date < CUT), ('chk', D.date >= CUT), ('2024', D.date.str[:4] == '2024'), ('2025', D.date.str[:4] == '2025'), ('2026', D.date.str[:4] == '2026')]:
                    sel = sel0 & pmk & y.notna(); dd = cell_diff(sel, y)
                    r[f'vs_base_{part}'] = dd.mean() if len(dd) else np.nan
                    if part in ('fit', 'chk'):
                        r[f'n_{part}'] = int(sel.sum()); r[f'days_{part}'] = D.date[sel].nunique()
                        r[f'right1st_{part}'] = 100 * D.loc[sel, f'{pk}_r'].mean(); r[f'wrong1st_{part}'] = 100 * D.loc[sel, f'{pk}_w'].mean()
                        if part == 'chk': r['p'] = sflip(dd)
                out.append(r)
R = pd.DataFrame(out)
pmk = R.primary.values; pp = R.loc[pmk, 'p'].fillna(1).values; o = np.argsort(pp); q = np.empty(len(pp))
q[o] = np.minimum.accumulate((pp[o] * len(pp) / np.arange(1, len(pp) + 1))[::-1])[::-1]; R.loc[pmk, 'q_bh6'] = np.minimum(q, 1)
R['passes'] = pmk & (R.vs_base_fit > 0) & (R.vs_base_chk > 0) & (R.n_chk >= 100) & (R.days_chk >= 30) & (R.q_bh6 < 0.10)
# E3 early triggers by pre-market volume ratio (reported only)
try:
    E = pd.read_pickle(f'{S}/early/early_rows.pkl'); E = E[E.E3].merge(D[['date', 'ticker', 'pmv_ratio']].drop_duplicates(['date', 'ticker']), on=['date', 'ticker'], how='left')
    E['edge1'] = (E.P1_r - E.P1_w) * 100; E['edge2'] = (E.P2_r - E.P2_w) * 100
    E['bucket'] = pd.cut(E.pmv_ratio, [0, 0.75, 1.25, 2, 1e9], labels=['<0.75x', '0.75-1.25x', '1.25-2x', '>2x'])
    eb = E.groupby('bucket', observed=True).agg(n=('edge1', 'size'), edge_P1=('edge1', 'mean'), edge_P2=('edge2', 'mean')).reset_index()
except Exception as ex:
    eb = pd.DataFrame(); print('E3 skip', ex)
R.to_csv(f'{OUT}/premarket.csv', index=False); eb.to_csv(f'{OUT}/premarket_e3.csv', index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 50)
print('rows', len(D), 'days', D.date.nunique(), 'pmv coverage', round(D.pmv_ratio.notna().mean(), 3), 'spy coverage', round(D.spy_gap_with.notna().mean(), 3))
c = ['test', 'score', 'n_fit', 'n_chk', 'days_chk', 'right1st_chk', 'wrong1st_chk', 'vs_base_fit', 'vs_base_chk', 'p', 'q_bh6', 'passes', 'vs_base_2024', 'vs_base_2025', 'vs_base_2026']
print(R[c].round(2).to_string(index=False)); print(eb.round(2).to_string(index=False))
