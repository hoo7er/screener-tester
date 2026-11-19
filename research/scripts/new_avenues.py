"""Fade / opening-range breakout / daily-trend universe scan (pre-registered 2026-11-19 07:30 PT).
Usage: python -I new_avenues.py <scratch_dir> <out_dir>"""
import sys, pickle, numpy as np, pandas as pd
S, OUT = sys.argv[1], sys.argv[2]
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(730)
sb = pickle.load(open(f'{S}/big/stock.clean.pkl', 'rb'))['adj']
MAXK = 70; rows = []
for tk, s in sb.items():
    s = s.sort_index()[['Open', 'High', 'Low', 'Close']].copy(); s.index = s.index.tz_convert(NY)
    mins = s.index.hour * 60 + s.index.minute; s = s[(mins >= 570) & (mins < 960)]
    mins = (s.index.hour * 60 + s.index.minute).values; d = np.array(s.index.date, dtype='datetime64[D]')
    n = len(s); O, H, L, C = (s[c].values for c in ['Open', 'High', 'Low', 'Close'])
    day_idx = pd.factorize(d)[0]; nd = day_idx.max() + 1
    first = pd.Series(np.arange(n)).groupby(day_idx).min().values; last = pd.Series(np.arange(n)).groupby(day_idx).max().values
    dO = O[first]; dC = C[last]; dH = pd.Series(H).groupby(day_idx).max().values; dL = pd.Series(L).groupby(day_idx).min().values
    atr = pd.Series((dH - dL) / dC * 100).shift(1).rolling(14).mean().values            # prior 14 days, % of price
    sma = pd.Series(dC).rolling(20).mean().values                                        # through day i (use i-1)
    days = np.array(sorted(set(d)))
    # forward outcomes for entry at close of bar j, both directions
    res = {}
    lim2 = np.where(day_idx + 1 < nd, last[np.minimum(day_idx + 1, nd - 1)], -1)
    for sgn in (1, -1):
        jf1 = np.full(n, 999); ja1 = jf1.copy(); jf2 = jf1.copy(); ja2 = jf1.copy()
        for k in range(1, MAXK + 1):
            idx = np.minimum(np.arange(n) + k, n - 1); ok = (np.arange(n) + k) < n
            same = ok & (day_idx[idx] == day_idx) & (k <= 16); in2 = ok & (idx <= lim2) & (lim2 >= 0)
            up1 = H[idx] >= C * 1.015; dn1 = L[idx] <= C * 0.985; up2 = H[idx] >= C * 1.02; dn2 = L[idx] <= C * 0.98
            f1, a1 = (up1, dn1) if sgn > 0 else (dn1, up1); f2, a2 = (up2, dn2) if sgn > 0 else (dn2, up2)
            jf1 = np.where(same & f1 & (jf1 == 999), k, jf1); ja1 = np.where(same & a1 & (ja1 == 999), k, ja1)
            jf2 = np.where(in2 & f2 & (jf2 == 999), k, jf2); ja2 = np.where(in2 & a2 & (ja2 == 999), k, ja2)
        r1 = np.where(jf1 < ja1, 1.0, 0.0); w1 = np.where(ja1 < jf1, 1.0, 0.0)
        r2 = np.where(lim2 >= 0, (jf2 < ja2).astype(float), np.nan); w2 = np.where(lim2 >= 0, (ja2 < jf2).astype(float), np.nan)
        c4 = np.where((np.arange(n) + 4 < n) & (day_idx[np.minimum(np.arange(n) + 4, n - 1)] == day_idx), C[np.minimum(np.arange(n) + 4, n - 1)], np.nan)
        res[sgn] = (r1, w1, r2, w2, sgn * (c4 / C - 1) * 100)
    for di in range(21, nd):
        ds = str(days[di])
        if ds < '2024-03-06' or ds > '2026-11-16': continue
        f = first[di]
        if mins[f] != 570 or last[di] - f < 20: continue
        j7 = f + 1                                                     # bar 06:45-07:00 PT -> close at 07:00 PT
        mv = (C[j7] / dO[di] - 1) * 100; a_ = atr[di]
        trend = 1 if (dC[di - 1] > sma[di - 1] and sma[di - 1] > sma[di - 6]) else (-1 if (dC[di - 1] < sma[di - 1] and sma[di - 1] < sma[di - 6]) else 0)
        for sgn in (1, -1):
            r1, w1, r2, w2, ret4 = (x[j7] for x in res[sgn])
            tags = ['base7']
            if np.isfinite(a_):
                for th in (0.3, 0.5, 1.0):
                    if -sgn * mv >= th * a_: tags.append(f'F1_{th}')       # fade: stock moved against this side's direction
                    if sgn * mv >= th * a_: tags.append(f'C1_{th}')        # continuation (mirror)
            if trend == sgn: tags.append('T1')
            rows.append((ds, tk, 'CALL' if sgn > 0 else 'PUT', 7, '|'.join(tags), r1, w1, r2, w2, ret4))
        # O1: opening-range breakout
        orh, orl = max(H[f], H[f + 1]), min(L[f], L[f + 1])
        for jj in range(f + 2, last[di] + 1):
            if mins[jj] + 15 > 780: break                                 # close by 10:00 PT (13:00 ET)
            sg_ = 1 if C[jj] > orh else (-1 if C[jj] < orl else 0)
            if sg_ == 0: continue
            hr = int((mins[jj] + 15) // 60)
            for sgn in (1, -1):
                r1, w1, r2, w2, ret4 = (x[jj] for x in res[sgn])
                rows.append((ds, tk, 'CALL' if sgn > 0 else 'PUT', hr, 'baseO' + ('|O1' if sgn == sg_ else ''), r1, w1, r2, w2, ret4))
            break
    print(tk, len(rows), flush=True)
D = pd.DataFrame(rows, columns=['date', 'ticker', 'side', 'hour', 'tags', 'P1_r', 'P1_w', 'P2_r', 'P2_w', 'ret1h'])
def has(tag): return D.tags.str.contains(rf'(?:^|\|){tag}(?:\||$)', regex=True)
def cell_diff(sel, base, y):
    z = D.assign(y=y)
    a = z[sel & z.y.notna()].groupby(['date', 'side', 'hour']).y.agg(['sum', 'size'])
    b = z[base & z.y.notna()].groupby(['date', 'side', 'hour']).y.mean().rename('bm')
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
TESTS = [('F1 fade morning move >= 0.5 ATR', 'F1_0.5', 'base7', True), ('O1 opening-range breakout', 'O1', 'baseO', True), ('T1 daily trend', 'T1', 'base7', True),
         ('F1 fade >= 0.3 ATR', 'F1_0.3', 'base7', False), ('F1 fade >= 1.0 ATR', 'F1_1.0', 'base7', False),
         ('C1 continuation >= 0.5 ATR (mirror)', 'C1_0.5', 'base7', False), ('C1 continuation >= 1.0 ATR', 'C1_1.0', 'base7', False)]
out = []
for name, tag, base, prim in TESTS:
    for sidef in [None, 'CALL', 'PUT']:
        for pk in ['P1', 'P2', 'R1H']:
            y = D.ret1h if pk == 'R1H' else (D[f'{pk}_r'] - D[f'{pk}_w']) * 100
            sel0 = has(tag) & ((D.side == sidef) if sidef else True)
            r = dict(test=name + (f' | {sidef}' if sidef else ''), score=pk, primary=prim and sidef is None and pk != 'R1H')
            for part, pm in [('fit', D.date < CUT), ('chk', D.date >= CUT), ('2024', D.date.str[:4] == '2024'), ('2025', D.date.str[:4] == '2025'), ('2026', D.date.str[:4] == '2026')]:
                sel = sel0 & pm & y.notna(); dd = cell_diff(sel, has(base) & pm, y)
                r[f'vs_base_{part}'] = dd.mean() if len(dd) else np.nan
                if part in ('fit', 'chk'):
                    r[f'n_{part}'] = int(sel.sum()); r[f'days_{part}'] = D.date[sel].nunique()
                    if pk != 'R1H':
                        r[f'right1st_{part}'] = 100 * D.loc[sel, f'{pk}_r'].mean(); r[f'wrong1st_{part}'] = 100 * D.loc[sel, f'{pk}_w'].mean()
                    else:
                        r[f'right1st_{part}'] = 100 * (D.loc[sel, 'ret1h'] > 0).mean(); r[f'wrong1st_{part}'] = 100 * (D.loc[sel, 'ret1h'] < 0).mean()
                    if part == 'chk': r['p'] = sflip(dd)
            out.append(r)
R = pd.DataFrame(out)
pm = R.primary.values; pp = R.loc[pm, 'p'].fillna(1).values; o = np.argsort(pp); q = np.empty(len(pp))
q[o] = np.minimum.accumulate((pp[o] * len(pp) / np.arange(1, len(pp) + 1))[::-1])[::-1]; R.loc[pm, 'q_bh6'] = np.minimum(q, 1)
R['passes'] = pm & (R.vs_base_fit > 0) & (R.vs_base_chk > 0) & (R.n_chk >= 100) & (R.days_chk >= 30) & (R.q_bh6 < 0.10)
R.to_csv(f'{OUT}/new_avenues.csv', index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 45)
c = ['test', 'score', 'n_fit', 'n_chk', 'days_chk', 'right1st_chk', 'wrong1st_chk', 'vs_base_fit', 'vs_base_chk', 'p', 'q_bh6', 'passes', 'vs_base_2024', 'vs_base_2025', 'vs_base_2026']
print('rows', len(D)); print(R[c].round(2).to_string(index=False))
