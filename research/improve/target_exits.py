"""PROFIT-TARGET EXITS X1-X8 on P0 (pre-registered 2026-11-26 15:40 PT in research/IMPROVE_LEDGER.md).
Usage: python -I target_exits.py <v2_picks_5min_dir> <bars_5min_dir> <feat.pkl> <out_dir>"""
import sys, os, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(f'{HERE}/vwap_smart_fw.py').read()
src = src.replace("MINM = np.zeros((N, L_), np.int16);", "MINM = np.zeros((N, L_), np.int16); STKC = np.full((N, L_), np.nan); ATRD = np.full(N, np.nan);")
a = "; BDM[i, :n] = bd[:n]; MINM[i, :n] = mins[:n]"
assert a in src
src = src.replace(a, a + "; STKC[i, :n] = np.where(after, c[qq], np.nan); ATRD[i] = sb['atr10'][p0]")
sys.argv = sys.argv[:5]; exec(src)
OUT = sys.argv[4]; rng = np.random.default_rng(20261126); VW = RF[0]
spy = st[st.ticker == 'SPY'].sort_values('ts'); dd_ = spy.groupby('d').agg(o=('open', 'first'), c=('close', 'last')); gap = (dd_.o / dd_.c.shift(1) - 1) * 100
GAP = {str(k): v for k, v in gap.items()}; gapday = np.array([abs(GAP.get(d, 0)) >= 1.0 for d in dates])
V2 = t.rules.str.contains(r'v2(?:\||$)', regex=True).values

def run(i, mode, T=15.0, T2=30.0, k=0.5):
    """one trade -> list of legs (fraction, raw %, limit_fill, reason)"""
    n = nval[i]; e0 = O[i, 0]
    if not np.isfinite(e0) or n == 0: return None
    pc = lambda px: (px / e0 - 1) * 100
    stp = e0 * 0.6; tgt = e0 * (1 + T / 100); flo = e0 * (1 + (T + 1) / 100); tgt2 = e0 * (1 + T2 / 100); flo_s = e0 * 1.16
    act = False; peak = -1e9; legs = []; open_frac = 1.0; halfA = False
    for j in range(n):
        o, h, l, c = O[i, j], H[i, j], Lo[i, j], C[i, j]
        if not np.isfinite(o): continue
        later = j > 0
        def out(px, lim, why): legs.append((open_frac, pc(px), lim, why))
        if later and TIME[i, j]: out(o, False, 'time'); return legs
        if later and (BDM[i, j] > 0 or MINM[i, j] >= 945): out(o, False, 'flat 12:45'); return legs
        if mode == 'hold' and act and later and not STR5[i, j]: out(o, False, 'hold exit'); return legs
        if later and not act and not halfA and VW[i, j]: out(o, False, 'VWAP stop'); return legs
        if mode == 'stock' and later and np.isfinite(STKC[i, j]) and np.isfinite(ATRD[i]) and sg[i] * (STKC[i, j] - S0[i]) >= k * ATRD[i]: out(o, False, 'stock target'); return legs
        # stops / floors (checked before targets in the same bar)
        if mode == 'hold': lvl = max(stp, flo) if act else stp
        elif mode == 'trail': lvl = max(stp, e0 * (1 + (pc(peak) - 10) / 100)) if act else stp
        elif mode == 'scale': lvl = max(stp, flo_s) if halfA else stp
        else: lvl = stp
        if l <= lvl:
            out(min(o if later else e0, lvl), False, 'floor' if (act or halfA) else 'catastrophe'); return legs
        if mode == 'hold' and not act and h >= tgt:
            if not STR5[i, j]: out(tgt, True, 'target'); return legs
            act = True
        elif mode == 'limit' and h >= tgt: out(tgt, True, 'target'); return legs
        elif mode == 'trail':
            if not act and h >= e0 * 1.15: act = True
            if act: peak = max(peak, h)
        elif mode == 'scale':
            if not halfA and h >= tgt:
                legs.append((0.5, 15.0, True, 'target 1')); open_frac = 0.5; halfA = True
            if halfA and h >= tgt2: out(tgt2, True, 'target 2'); return legs
        if j == n - 1: out(c, False, 'end'); return legs
    return legs or None
VARS = {'P0 (base: T15 + hold)': dict(mode='hold', T=15), 'X1 T20 + hold': dict(mode='hold', T=20), 'X2 T25 + hold': dict(mode='hold', T=25), 'X3 T30 + hold': dict(mode='hold', T=30),
        'X4 limit +25': dict(mode='limit', T=25), 'X5 limit +35': dict(mode='limit', T=35), 'X6 half +15 / half +30': dict(mode='scale', T=15, T2=30),
        'X7 trail 10 after +15': dict(mode='trail'), 'X8 stock +0.5 ATR10': dict(mode='stock', k=0.5)}
def netof(legs, sp):
    return sum(f * (r - (5.0 + 5.0 if sp == 10 else 0.25 * sp + (0 if lim else 0.5 * sp))) for f, r, lim, _ in legs)
rows, mix = [], []
for con in ['ATM', 'd35']:
    R = np.where((t.profile.values == 'A') & (t.contract.values == con) & (nval > 0) & ivlt & V2 & ~gapday)[0]
    L = {nm: [run(i, **kw) for i in R] for nm, kw in VARS.items()}
    ok = np.array([all(L[nm][q] is not None for nm in VARS) for q in range(len(R))]); Rk = R[ok]; dts = dates[Rk]
    for nm in VARS: L[nm] = [x for x, g in zip(L[nm], ok) if g]
    if con == 'ATM':
        for nm in VARS:
            rs = pd.Series([lg[-1][3] for lg in L[nm]]); nt = np.array([netof(lg, 6.5) for lg in L[nm]])
            for why, g in pd.Series(nt).groupby(rs.values): mix.append(dict(variant=nm, exit=why, n=len(g), share=100 * len(g) / len(nt), avg_net_65=g.mean()))
    for sp in [5.0, 6.5, 8.0, 10.0]:
        NET = {nm: np.array([netof(lg, sp) for lg in L[nm]]) for nm in VARS}; b = NET['P0 (base: T15 + hold)']
        for nm, x in NET.items():
            d = dict(contract=con, spread=sp, variant=nm)
            for part, pm in [('all', np.ones(len(x), bool)), ('fit', dts < CUT), ('chk', dts >= CUT)]:
                xx = x[pm]; mo = pd.Series(xx).groupby(pd.Series(dts[pm]).str[:7].values).sum()
                d[f'n_{part}'] = len(xx); d[f'days_{part}'] = len(set(dts[pm])); d[f'avg_{part}'] = xx.mean(); d[f'monthly_sum_{part}'] = mo.sum(); d[f'months_pos_{part}'] = int((mo > 0).sum()); d[f'months_{part}'] = len(mo)
            d['win'] = 100 * (x > 0).mean(); d['avg_win'] = x[x > 0].mean(); d['avg_loss'] = x[x <= 0].mean()
            mo = pd.Series(x).groupby(pd.Series(dts).str[:7].values).sum(); d['median_month'] = mo.median(); d['worst_month'] = mo.min()
            d['avg_wo_top1pct'] = np.sort(x)[:-max(1, len(x) // 100)].mean()
            for y in ['2024', '2025', '2026']:
                ym = pd.Series(dts).str[:4].values == y; d[f'avg_{y}'] = x[ym].mean()
            if not nm.startswith('P0'):
                df = pd.Series(x - b).groupby(dts).mean()
                for part, dm in [('all', np.ones(len(df), bool)), ('fit', df.index.values < CUT), ('chk', df.index.values >= CUT)]:
                    dd = df.values[dm]; s = rng.choice([-1.0, 1.0], size=(4000, len(dd)))
                    d[f'paired_{part}'] = (x - b)[(dts < CUT) if part == 'fit' else (dts >= CUT) if part == 'chk' else np.ones(len(x), bool)].mean()
                    d[f'p_{part}'] = (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 4001
            rows.append(d)
    print('done', con, len(Rk), flush=True)
G = pd.DataFrame(rows)
fam = G[(G.contract == 'ATM') & (G.spread == 8.0) & ~G.variant.str.startswith('P0')].copy()
p = fam.p_all.values; o = np.argsort(p); q = np.empty(len(p)); q[o] = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
fam['q'] = np.minimum(q, 1); G = G.merge(fam[['variant', 'q']], on='variant', how='left')
def passes(v):
    g = G[(G.contract == 'ATM') & (G.variant == v)]
    prof = all((r.avg_fit > 0) and (r.avg_chk > 0) and (r.monthly_sum_fit > 0) and (r.monthly_sum_chk > 0) for r in g[g.spread < 10].itertuples())
    r8 = g[g.spread == 8.0].iloc[0]; return bool(prof and r8.n_chk >= 100 and r8.days_chk >= 30 and r8.q < 0.10)
G['PASS'] = G.variant.map(lambda v: False if v.startswith('P0') else passes(v))
G.to_csv(f'{OUT}/target_exits.csv', index=False); pd.DataFrame(mix).to_csv(f'{OUT}/target_exits_mix.csv', index=False)
print(G.round(2).to_string(index=False))
