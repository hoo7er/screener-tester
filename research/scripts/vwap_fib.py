"""VWAP and Fibonacci retest scan (pre-registered 2026-11-19 09:10 PT). Usage: python -I vwap_fib.py <scratch_dir> <out_dir>"""
import sys, pickle, numpy as np, pandas as pd
S, OUT = sys.argv[1], sys.argv[2]
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(910)
sb = pickle.load(open(f'{S}/big/stock.clean.pkl', 'rb'))['adj']
MAXK = 70; rows = []; rrows = []
for tk, s in sb.items():
    s = s.sort_index()[['Open', 'High', 'Low', 'Close', 'Volume']].copy(); s.index = s.index.tz_convert(NY)
    mins = s.index.hour * 60 + s.index.minute; s = s[(mins >= 570) & (mins < 960)]
    mins = (s.index.hour * 60 + s.index.minute).values; d = np.array(s.index.date, dtype='datetime64[D]')
    n = len(s); O, H, L, C, V = (s[c].values for c in ['Open', 'High', 'Low', 'Close', 'Volume'])
    day_idx = pd.factorize(d)[0]; nd = day_idx.max() + 1
    first = pd.Series(np.arange(n)).groupby(day_idx).min().values; last = pd.Series(np.arange(n)).groupby(day_idx).max().values
    days = np.array([str(x) for x in pd.unique(d)])
    dC = C[last]; dH = pd.Series(H).groupby(day_idx).max().values; dL = pd.Series(L).groupby(day_idx).min().values
    atr = pd.Series((dH - dL) / dC * 100).shift(1).rolling(14).mean().values
    tp = (H + L + C) / 3; vw = pd.Series(tp * V).groupby(day_idx).cumsum().values / np.maximum(pd.Series(V).groupby(day_idx).cumsum().values, 1)
    # forward P1/P2 for entry at close of bar j (both directions)
    res = {}; lim2 = np.where(day_idx + 1 < nd, last[np.minimum(day_idx + 1, nd - 1)], -1)
    for sgn in (1, -1):
        jf1 = np.full(n, 999); ja1 = jf1.copy(); jf2 = jf1.copy(); ja2 = jf1.copy()
        for k in range(1, MAXK + 1):
            idx = np.minimum(np.arange(n) + k, n - 1); ok = (np.arange(n) + k) < n
            same = ok & (day_idx[idx] == day_idx) & (k <= 16); in2 = ok & (idx <= lim2) & (lim2 >= 0)
            up1 = H[idx] >= C * 1.015; dn1 = L[idx] <= C * 0.985; up2 = H[idx] >= C * 1.02; dn2 = L[idx] <= C * 0.98
            f1, a1 = (up1, dn1) if sgn > 0 else (dn1, up1); f2, a2 = (up2, dn2) if sgn > 0 else (dn2, up2)
            jf1 = np.where(same & f1 & (jf1 == 999), k, jf1); ja1 = np.where(same & a1 & (ja1 == 999), k, ja1)
            jf2 = np.where(in2 & f2 & (jf2 == 999), k, jf2); ja2 = np.where(in2 & a2 & (ja2 == 999), k, ja2)
        res[sgn] = (np.where(jf1 < ja1, 1.0, 0.0), np.where(ja1 < jf1, 1.0, 0.0),
                    np.where(lim2 >= 0, (jf2 < ja2).astype(float), np.nan), np.where(lim2 >= 0, (ja2 < jf2).astype(float), np.nan))
    def rmult(j, sgn, entry, stop, target, di):
        """R multiple: target first -> +reward/risk, stop first -> -1, else 13:00 PT close (end of session)."""
        risk = abs(entry - stop); rew = abs(target - entry)
        if risk <= 0: return np.nan
        for k in range(j + 1, last[di] + 1):
            hit_t = (H[k] >= target) if sgn > 0 else (L[k] <= target); hit_s = (L[k] <= stop) if sgn > 0 else (H[k] >= stop)
            if hit_s: return -1.0                                  # same-bar ties count as a loss
            if hit_t: return rew / risk
        return sgn * (C[last[di]] - entry) / risk
    for di in range(15, nd):
        ds = days[di]
        if ds < '2024-03-06' or ds > '2026-11-16': continue
        f = first[di]; lt = last[di]; a_ = atr[di]
        if mins[f] != 570 or lt - f < 20 or not np.isfinite(a_): continue
        win = [j for j in range(f + 2, lt + 1) if 435 <= mins[j] + 15 - 180 <= 600]   # bar close 07:15-10:00 PT
        trig = {}
        # V1 reclaim
        for sgn in (1, -1):
            for j in win:
                if sgn * (C[j] - vw[j]) > 0 and sgn * (C[j - 1] - vw[j - 1]) < 0: trig[('V1', sgn)] = j; break
        # V2 pullback-retest of VWAP after being extended >= 0.5 ATR
        for sgn in (1, -1):
            ext = False
            for j in range(f, lt + 1):
                if j in win and ext and ((L[j] <= vw[j] * 1.001) if sgn > 0 else (H[j] >= vw[j] * 0.999)) and sgn * (C[j] - vw[j]) > 0:
                    trig[('V2', sgn)] = j; break
                if sgn * (C[j] / vw[j] - 1) * 100 >= 0.5 * a_: ext = True
        # VT: first VWAP touch that closes back on the side (no extension requirement)
        for sgn in (1, -1):
            for j in win:
                if ((L[j] <= vw[j] * 1.001) if sgn > 0 else (H[j] >= vw[j] * 0.999)) and sgn * (C[j] - vw[j]) > 0:
                    trig[('VT', sgn)] = j; break
        # O1 break and FR retest
        orh, orl = max(H[f], H[f + 1]), min(L[f], L[f + 1])
        for j in win:
            sgn = 1 if C[j] > orh else (-1 if C[j] < orl else 0)
            if sgn == 0: continue
            trig[('O1', sgn)] = j
            SL = L[f:j + 1].min() if sgn > 0 else H[f:j + 1].max()
            SH = H[j] if sgn > 0 else L[j]
            rng_ = abs(SH - SL); stop0 = SH - sgn * 0.786 * rng_; tgt0 = SH + sgn * 0.272 * rng_
            rrows.append((ds, tk, 'CALL' if sgn > 0 else 'PUT', 'O1', rmult(j, sgn, C[j], stop0, tgt0, di)))
            for k in range(j + 1, lt + 1):
                if not (435 <= mins[k] + 15 - 180 <= 600): break
                z382 = SH - sgn * 0.382 * rng_; z618 = SH - sgn * 0.618 * rng_; z786 = SH - sgn * 0.786 * rng_
                ext_ = L[k] if sgn > 0 else H[k]
                broke = (ext_ < z786) if sgn > 0 else (ext_ > z786)
                if broke: break
                in_zone = (ext_ <= z382 and ext_ >= z618) if sgn > 0 else (ext_ >= z382 and ext_ <= z618)
                if in_zone and sgn * (C[k] - O[k]) > 0:
                    trig[('FR', sgn)] = k
                    tgt = SH + sgn * 0.272 * rng_
                    rrows.append((ds, tk, 'CALL' if sgn > 0 else 'PUT', 'FR', rmult(k, sgn, C[k], z786, tgt, di)))
                    break
                SH = max(SH, H[k]) if sgn > 0 else min(SH, L[k]); rng_ = abs(SH - SL)
            break
        # baseline rows: every ticker both directions at every window bar (for cell matching), rule tags on triggered bars
        for j in win:
            for sgn in (1, -1):
                tags = [r for (r, sg_), jj in trig.items() if sg_ == sgn and jj == j]
                r1, w1, r2, w2 = (x[j] for x in res[sgn])
                rows.append((ds, tk, 'CALL' if sgn > 0 else 'PUT', int((mins[j] + 15) // 60), '|'.join(tags), r1, w1, r2, w2, int(mins[j] + 15), float(C[j])))
    print(tk, len(rows), flush=True)
D = pd.DataFrame(rows, columns=['date', 'ticker', 'side', 'hour', 'tags', 'P1_r', 'P1_w', 'P2_r', 'P2_w', 'end_min_et', 'px'])
RR = pd.DataFrame(rrows, columns=['date', 'ticker', 'side', 'rule', 'R'])
D.to_pickle(f'{OUT}/vwap_rows.pkl')
def has(t): return D.tags.str.contains(rf'(?:^|\|){t}(?:\||$)', regex=True)
def cell_diff(sel, y):
    z = D.assign(y=y)
    a = z[sel & z.y.notna()].groupby(['date', 'side', 'hour']).y.agg(['sum', 'size']); b = z[z.y.notna()].groupby(['date', 'side', 'hour']).y.mean().rename('bm')
    g = a.join(b, how='inner')
    if len(g) == 0: return np.array([])
    g['w'] = g['sum'] - g['size'] * g['bm']; dd = g.groupby(level=0)[['w', 'size']].sum(); return (dd.w / dd['size']).values
def sflip(dd):
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(20000, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 20001
out = []
for name, tag, prim in [('V1 VWAP reclaim', 'V1', True), ('V2 VWAP pullback-retest', 'V2', True), ('FR Fibonacci retest after breakout', 'FR', True), ('O1 breakout bar (fast entry, reference)', 'O1', False)]:
    for sidef in [None, 'CALL', 'PUT']:
        for pk in ['P1', 'P2']:
            y = (D[f'{pk}_r'] - D[f'{pk}_w']) * 100; sel0 = has(tag) & ((D.side == sidef) if sidef else True)
            r = dict(test=name + (f' | {sidef}' if sidef else ''), score=pk, primary=prim and sidef is None)
            for part, pm in [('fit', D.date < CUT), ('chk', D.date >= CUT), ('2024', D.date.str[:4] == '2024'), ('2025', D.date.str[:4] == '2025'), ('2026', D.date.str[:4] == '2026')]:
                sel = sel0 & pm & y.notna(); dd = cell_diff(sel, y); r[f'vs_base_{part}'] = dd.mean() if len(dd) else np.nan
                if part in ('fit', 'chk'):
                    r[f'n_{part}'] = int(sel.sum()); r[f'days_{part}'] = D.date[sel].nunique()
                    r[f'right1st_{part}'] = 100 * D.loc[sel, f'{pk}_r'].mean(); r[f'wrong1st_{part}'] = 100 * D.loc[sel, f'{pk}_w'].mean()
                    if part == 'chk': r['p'] = sflip(dd)
            out.append(r)
# FR-E expectancy in R (and O1 reference)
for rule, prim in [('FR', True), ('O1', False)]:
    for sidef in [None, 'CALL', 'PUT']:
        x = RR[(RR.rule == rule) & ((RR.side == sidef) if sidef else True)].dropna(subset=['R'])
        r = dict(test=f'{rule}-E fib trade expectancy (R)' + (f' | {sidef}' if sidef else ''), score='R', primary=prim and sidef is None)
        for part, pm in [('fit', x.date < CUT), ('chk', x.date >= CUT), ('2024', x.date.str[:4] == '2024'), ('2025', x.date.str[:4] == '2025'), ('2026', x.date.str[:4] == '2026')]:
            xx = x[pm]; dd = xx.groupby('date').R.mean().values
            r[f'vs_base_{part}'] = xx.R.mean()
            if part in ('fit', 'chk'):
                r[f'n_{part}'] = len(xx); r[f'days_{part}'] = xx.date.nunique(); r[f'right1st_{part}'] = 100 * (xx.R > 0).mean(); r[f'wrong1st_{part}'] = 100 * (xx.R == -1).mean()
                r[f'medianR_{part}'] = xx.R.median()
                if part == 'chk': r['p'] = sflip(dd)
        out.append(r)
R = pd.DataFrame(out)
pm = R.primary.values; pp = R.loc[pm, 'p'].fillna(1).values; o = np.argsort(pp); q = np.empty(len(pp))
q[o] = np.minimum.accumulate((pp[o] * len(pp) / np.arange(1, len(pp) + 1))[::-1])[::-1]; R.loc[pm, 'q_bh7'] = np.minimum(q, 1)
R['passes'] = pm & (R.vs_base_fit > 0) & (R.vs_base_chk > 0) & (R.n_chk >= 100) & (R.days_chk >= 30) & (R.q_bh7 < 0.10)
R.to_csv(f'{OUT}/vwap_fib.csv', index=False); RR.to_csv(f'{OUT}/fib_R.csv', index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 50)
c = ['test', 'score', 'n_fit', 'n_chk', 'days_chk', 'right1st_chk', 'wrong1st_chk', 'vs_base_fit', 'vs_base_chk', 'p', 'q_bh7', 'passes', 'vs_base_2024', 'vs_base_2025', 'vs_base_2026']
print('rows', len(D), 'R rows', RR.rule.value_counts().to_dict()); print(R[c].round(3).to_string(index=False))
print('median R chk', R[R.score == 'R'][['test', 'medianR_fit', 'medianR_chk']].round(2).to_string(index=False))
