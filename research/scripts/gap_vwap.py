"""GV-A / GV-B: strong gapper with SPY, entered on a VWAP retest (pre-registered 2026-11-19 10:05 PT; historical run = exploratory lead).
Inputs: vwap_rows.pkl (vwap_fib.py), pm_rows.pkl (premarket_test.py). Usage: python -I gap_vwap.py <vwap_rows.pkl> <pm_rows.pkl> <out_csv>"""
import sys, numpy as np, pandas as pd
D = pd.read_pickle(sys.argv[1]); P = pd.read_pickle(sys.argv[2]); OUT = sys.argv[3]; CUT = '2025-12-30'; rng = np.random.default_rng(1005)
P['M1'] = (P.gap_atr_with >= 0.5) & (P.spy_gap_with >= 0.25)
D = D.merge(P[['date', 'ticker', 'side', 'M1', 'gap_atr_with']], on=['date', 'ticker', 'side'], how='left'); D['M1'] = D.M1.fillna(False).astype(bool)
has = lambda t: D.tags.fillna('').str.contains(rf'(?:^|\|){t}(?:\||$)', regex=True)
def cell_diff(sel, y):
    z = D.assign(y=y)
    a = z[sel & z.y.notna()].groupby(['date', 'side', 'hour']).y.agg(['sum', 'size']); b = z[z.y.notna()].groupby(['date', 'side', 'hour']).y.mean().rename('bm')
    g = a.join(b, how='inner')
    if len(g) == 0: return np.array([])
    g['w'] = g['sum'] - g['size'] * g['bm']; dd = g.groupby(level=0)[['w', 'size']].sum(); return (dd.w / dd['size']).values
def sflip(dd):
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(20000, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 20001
def wilson(k, n, z=1.96):
    if n == 0: return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return 100 * (c - h), 100 * (c + h)
out = []
for name, m, prim in [('GV-A M1 + V2 VWAP pullback-retest', D.M1 & has('V2'), True), ('GV-B M1 + first VWAP touch-and-hold', D.M1 & has('VT'), True),
                      ('ref: V2 on all stocks', has('V2'), False), ('ref: VT on all stocks', has('VT'), False), ('ref: VT on non-M1 stocks', ~D.M1 & has('VT'), False)]:
    for sidef in [None, 'CALL', 'PUT']:
        for pk in ['P1', 'P2']:
            y = (D[f'{pk}_r'] - D[f'{pk}_w']) * 100; sel0 = m & ((D.side == sidef) if sidef else True)
            r = dict(test=name + (f' | {sidef}' if sidef else ''), score=pk, primary=prim and sidef is None)
            for part, pm in [('all', pd.Series(True, index=D.index)), ('fit', D.date < CUT), ('chk', D.date >= CUT), ('2024', D.date.str[:4] == '2024'), ('2025', D.date.str[:4] == '2025'), ('2026', D.date.str[:4] == '2026')]:
                sel = sel0 & pm & y.notna(); dd = cell_diff(sel, y); r[f'vs_base_{part}'] = dd.mean() if len(dd) else np.nan
                if part in ('all', 'fit', 'chk'):
                    n = int(sel.sum()); r[f'n_{part}'] = n; r[f'days_{part}'] = D.date[sel].nunique()
                    k = int(D.loc[sel, f'{pk}_r'].sum()); r[f'right1st_{part}'] = 100 * k / n if n else np.nan; r[f'wrong1st_{part}'] = 100 * D.loc[sel, f'{pk}_w'].mean() if n else np.nan
                    lo, hi = wilson(k, n); r[f'right1st_{part}_lo'], r[f'right1st_{part}_hi'] = lo, hi
                    r[f'p_{part}'] = sflip(dd)
            out.append(r)
R = pd.DataFrame(out)
pm = R.primary.values; pp = R.loc[pm, 'p_chk'].fillna(1).values; o = np.argsort(pp); q = np.empty(len(pp))
q[o] = np.minimum.accumulate((pp[o] * len(pp) / np.arange(1, len(pp) + 1))[::-1])[::-1]; R.loc[pm, 'q_bh4_info'] = np.minimum(q, 1)
R.to_csv(OUT, index=False)
pd.set_option('display.width', 260); pd.set_option('display.max_colwidth', 45)
c = ['test', 'score', 'n_all', 'days_all', 'right1st_all', 'wrong1st_all', 'vs_base_all', 'p_all', 'n_fit', 'vs_base_fit', 'right1st_fit', 'wrong1st_fit', 'n_chk', 'days_chk',
     'right1st_chk', 'right1st_chk_lo', 'right1st_chk_hi', 'wrong1st_chk', 'vs_base_chk', 'p_chk', 'q_bh4_info', 'vs_base_2024', 'vs_base_2025', 'vs_base_2026']
print(R[c].round(2).to_string(index=False))
