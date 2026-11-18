"""1H orange vs 1H red (follow-up asked 2026-11-18 after seeing squeeze_mtf results -> EXPLORATORY).
Input: A_signals.csv from squeeze_mtf.py. Groups: all screener signals and top-5 signals, split by 1H state orange / red (plus black, green for reference).
Frozen P1 / P2 scoring, right-first minus wrong-first, vs random control same side same day; also orange minus red directly (day-clustered).
Usage: python -I squeeze_orange_red.py <A_signals.csv> <out_csv>"""
import sys, numpy as np, pandas as pd
A = pd.read_csv(sys.argv[1]); OUT = sys.argv[2]; CUT = '2025-12-30'; rng = np.random.default_rng(1500)

def wilson(k, n, z=1.96):
    if n == 0: return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return 100 * (c - h), 100 * (c + h)

def sflip(dd, two=False):
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(20000, len(dd))); m = (s * dd).mean(1)
    return (1 + ((np.abs(m) >= abs(dd.mean())) if two else (m >= dd.mean())).sum()) / 20001

def cell_diff(sel, base, y):
    z = A.assign(y=y)
    a = z[sel & z.y.notna()].groupby(['date', 'side']).y.agg(['sum', 'size'])
    b = z[base & z.y.notna()].groupby(['date', 'side']).y.mean().rename('bm')
    g = a.join(b, how='inner')
    if len(g) == 0: return np.array([])
    g['w'] = g['sum'] - g['size'] * g['bm']; dd = g.groupby(level=0)[['w', 'size']].sum(); return (dd.w / dd['size']).values

rows = []
isR = (A.grp == 'random')
for gname, gm in [('screener', A.grp == 'screener'), ('top5', (A.grp == 'screener') & A.top5)]:
    for st in ['orange', 'red', 'black', 'green']:
        for pk in ['P1', 'P2']:
            y = (A[f'{pk}_r'] - A[f'{pk}_w']) * 100
            r = dict(group=gname, h1=st, score=pk)
            for part, pm in [('all', pd.Series(True, index=A.index)), ('fit', A.date < CUT), ('chk', A.date >= CUT),
                             ('2024', A.date.str[:4] == '2024'), ('2025', A.date.str[:4] == '2025'), ('2026', A.date.str[:4] == '2026')]:
                sel = gm & (A.h1_sq == st) & pm & y.notna()
                dd = cell_diff(sel, isR & pm, y)
                r[f'n_{part}'] = int(sel.sum()); r[f'vs_random_{part}'] = dd.mean() if len(dd) else np.nan
                if part in ('all', 'chk'):
                    r[f'hit_{part}'] = 100 * A.loc[sel, f'{pk}_hit'].mean(); r[f'right1st_{part}'] = 100 * A.loc[sel, f'{pk}_r'].mean()
                    r[f'wrong1st_{part}'] = 100 * A.loc[sel, f'{pk}_w'].mean(); r[f'days_{part}'] = A.date[sel].nunique()
                    r[f'p_{part}'] = sflip(dd)
                    lo, hi = wilson(int(A.loc[sel, f'{pk}_r'].sum()), int(sel.sum())); r[f'right1st_{part}_lo'], r[f'right1st_{part}_hi'] = lo, hi
            rows.append(r)
    # orange minus red, direct (per day where both exist; two-sided)
    for pk in ['P1', 'P2']:
        y = (A[f'{pk}_r'] - A[f'{pk}_w']) * 100
        for part, pm in [('all', pd.Series(True, index=A.index)), ('fit', A.date < CUT), ('chk', A.date >= CUT)]:
            o = A[gm & (A.h1_sq == 'orange') & pm].assign(y=y).groupby('date').y.mean()
            rd = A[gm & (A.h1_sq == 'red') & pm].assign(y=y).groupby('date').y.mean()
            j = pd.concat([o, rd], axis=1, keys=['o', 'r']).dropna()
            rows.append(dict(group=gname, h1='orange minus red', score=pk, **{f'n_{part}': len(j), f'vs_random_{part}': (j.o - j.r).mean(), f'p_{part}': sflip((j.o - j.r).values, two=True)}))
R = pd.DataFrame(rows)
R = R.groupby(['group', 'h1', 'score'], sort=False).first().reset_index()
R.to_csv(OUT, index=False)
pd.set_option('display.width', 260)
c = ['group', 'h1', 'score', 'n_all', 'days_all', 'hit_all', 'right1st_all', 'wrong1st_all', 'vs_random_all', 'p_all', 'n_fit', 'vs_random_fit', 'n_chk', 'vs_random_chk', 'p_chk',
     'vs_random_2024', 'vs_random_2025', 'vs_random_2026']
print(R[[x for x in c if x in R.columns]].round(2).to_string(index=False))
