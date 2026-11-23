"""WIN-RATE grid with the VWAP stop kept, incl. debit spreads (pre-registered 2026-11-23 PT). Reuses the data build of vwap_smart.py.
Usage: python -I winrate_vwap.py <v2_picks_5min_dir> <bars_5min_dir> <mtf_feat.pkl> <out_dir> <scripts_dir>"""
import sys, numpy as np, pandas as pd
SCR = sys.argv[5]
src = open(f'{SCR}/vwap_smart.py').read().split('def sim(R, rf')[0]
src = src.replace("STR5 = np.zeros((N, L_), bool);", "STR5 = np.zeros((N, L_), bool); TSM = np.full((N, L_), np.iinfo(np.int64).max); DM = np.full((N, L_), np.nan); SAME = np.zeros((N, L_), bool); DIST0 = np.full(N, np.nan);")
src = src.replace("    STR5[i, :n] = sb['mc'][qq] == ('aqua' if s > 0 else 'red')",
"""    STR5[i, :n] = sb['mc'][qq] == ('aqua' if s > 0 else 'red'); TSM[i, :n] = tsn; SAME[i, :n] = bd[:n] == 0
    dm = s * (c - vw) / sb['atr10']; DM[i, :n] = np.where(q >= p0, dm[qq], np.nan); DIST0[i] = dm[p0]""")
sys.argv = sys.argv[:5]; exec(src)
OUT = sys.argv[4]; VW0 = RF[0]

# ---------- debit spreads: long ATM / short delta 0.35, same pick / profile / expiry ----------
key = list(zip(t.ticker, t.decision_end, t.side, t.profile))
ia = {k: i for i, k in enumerate(key) if t.contract.iat[i] == 'ATM'}; idd = {k: i for i, k in enumerate(key) if t.contract.iat[i] == 'd35'}
pairs = [(ia[k], idd[k]) for k in ia if k in idd and nval[ia[k]] > 0 and nval[idd[k]] > 0 and t.listed_expiry.iat[ia[k]] == t.listed_expiry.iat[idd[k]]]
M = len(pairs); SO = np.full((M, L_), np.nan); SC_ = SO.copy(); STI = np.zeros((M, L_), bool); SS5 = STI.copy(); SVW = STI.copy(); SDM = np.full((M, L_), np.nan); SSAME = STI.copy()
SCOST = np.full(M, np.nan); SIDX = np.array([a for a, _ in pairs])
for m_, (a, d) in enumerate(pairs):
    ta, td = TSM[a, :nval[a]], TSM[d, :nval[d]]; u = np.union1d(ta, td); u = u[u >= max(ta[0], td[0])][:L_]
    ka = np.searchsorted(ta, u, side='right') - 1; kd = np.searchsorted(td, u, side='right') - 1
    exa = ta[ka] == u; exd = td[kd] == u
    oa = np.where(exa, O[a, ka], C[a, ka]); od = np.where(exd, O[d, kd], C[d, kd]); n = len(u)
    SO[m_, :n] = oa - od; SC_[m_, :n] = C[a, ka] - C[d, kd]
    STI[m_, :n] = TIME[a, ka]; SS5[m_, :n] = STR5[a, ka]; SVW[m_, :n] = VW0[a, ka] & (ka > 0); SDM[m_, :n] = DM[a, ka]; SSAME[m_, :n] = SAME[a, ka]
    pa, pd_ = oa[0], od[0]; deb = pa - pd_
    if deb > 0.1 * pa and pd_ > 0: SCOST[m_] = 5 * (pa + pd_) / deb
    else: SO[m_] = np.nan
SH = np.fmax(SO, SC_); SL_ = np.fmin(SO, SC_)
print('debit spreads', M, 'usable', int(np.isfinite(SCOST).sum()), 'median round-trip cost at 5 %/leg', round(np.nanmedian(SCOST), 1), '% of debit', flush=True)
SING = dict(O=O, H=H, L=Lo, C=C, TI=TIME, S5=STR5, VW=VW0, DM=DM, SAME=SAME, cost=np.full(N, 5.0), idx=np.arange(N))
SPRD = dict(O=SO, H=SH, L=SL_, C=SC_, TI=STI, S5=SS5, VW=SVW, DM=SDM, SAME=SSAME, cost=SCOST, idx=SIDX)
for A_ in (SING, SPRD): A_['valid'] = ~np.isnan(A_['O']); A_['nval'] = A_['valid'].sum(1)

def starts(A_, R, mode):
    s0 = np.zeros(len(R), int); ok = np.ones(len(R), bool); src_i = A_['idx'][R]
    if mode == 'cushion': ok = DIST0[src_i] >= 0.1
    elif mode == 'not_extended': ok = (DIST0[src_i] >= 0) & (DIST0[src_i] <= 0.5)
    elif mode == 'pullback':
        dm = A_['DM'][R][:, :24]; same = A_['SAME'][R][:, :24] & A_['valid'][R][:, :24]; hit = same & (dm >= 0) & (dm <= 0.1)
        ok = hit.any(1); s0 = np.where(ok, hit.argmax(1), 0)
    return s0, ok
def sim(A_, R, s0, T=15, hold5=False, be=False):
    """raw % return (no costs) of a long position; VWAP stop + -40 % catastrophe always on; target / floors defined net of the exit half-cost"""
    o_, h_, l_, c_ = A_['O'][R], A_['H'][R], A_['L'][R], A_['C'][R]; V = A_['valid'][R]; TI = A_['TI'][R]; s5 = A_['S5'][R]; vw = A_['VW'][R]
    n = len(R); last = A_['nval'][R] - 1; half = A_['cost'][R] / 2; ar = np.arange(n)
    e0 = o_[ar, s0]; acc = np.full(n, np.nan); done = np.isnan(e0) | ~np.isfinite(half) | (e0 <= 0); act = np.zeros(n, bool); beon = np.zeros(n, bool)
    tgt = e0 * (1 + (T + half) / 100); flo = e0 * (1 + (T + 1 + half) / 100); stp = e0 * 0.6; bel = e0 * (1 + half / 100); bet = e0 * (1 + (5 + half) / 100)
    def close(m, px):
        nonlocal done
        acc[m] = (px[m] / e0[m] - 1) * 100; done |= m
    for j in range(int(last.max()) + 1 if n else 0):
        a = ~done & V[:, j] & (j >= s0)
        if not a.any(): continue
        o, h, l, c = o_[:, j], h_[:, j], l_[:, j], c_[:, j]; later = j > s0
        m = a & TI[:, j] & later; close(m, o); a &= ~m
        if hold5: m = a & act & ~s5[:, j] & later; close(m, o); a &= ~m
        m = a & later & ~act & vw[:, j]; close(m, o); a &= ~m
        lvl = stp.copy()
        if be: lvl = np.where(beon & ~act, np.maximum(lvl, bel), lvl)
        if hold5: lvl = np.where(act, np.maximum(lvl, flo), lvl)
        m = a & (l <= lvl); fill = np.minimum(np.where(j == s0, e0, o), lvl); acc[m] = (fill[m] / e0[m] - 1) * 100; done |= m; a &= ~m
        th = a & ~act & (h >= tgt)
        if hold5: sell = th & ~s5[:, j]; acc[sell] = (tgt[sell] / e0[sell] - 1) * 100; done |= sell; a &= ~sell; act |= th & s5[:, j]
        else: acc[th] = (tgt[th] / e0[th] - 1) * 100; done |= th; a &= ~th
        if be: beon |= a & (h >= bet)
        m = a & (j == last); close(m, c)
    return acc
def sflip(dd, nf=3000):
    dd = np.asarray(dd, float); dd = dd[~np.isnan(dd)]
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(nf, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / (nf + 1)
OLD = t.rules.str.contains('old_live').values
RM = {'v2': t.rules.str.contains(r'v2(?:\||$)', regex=True).values, 'v2_step3x2': t.rules.str.contains('v2_step3x2').values, 'old_live': OLD}
TG = {'T5': dict(T=5), 'T8': dict(T=8), 'T10': dict(T=10), 'T12': dict(T=12), 'T15': dict(T=15), 'T15 + hold while 5m fires': dict(T=15, hold5=True), 'PARTIAL half +8 / half T15+hold': None}
rows = []
for struct, A_ in [('single ATM', SING), ('debit spread ATM/0.35', SPRD)]:
    for prof in ['A', 'B']:
        src_i = A_['idx']; base = (t.profile.values[src_i] == prof) & ivlt[src_i] & (A_['nval'] > 0)
        if struct == 'single ATM': base &= t.contract.values[src_i] == 'ATM'
        for entry in ['at signal', 'cushion', 'not_extended', 'pullback']:
            R0 = np.where(base)[0]; s0, okk = starts(A_, R0, entry); R = R0[okk]; s0 = s0[okk]
            cost5 = A_['cost'][R]; dts = dates[src_i[R]]; fitR = dts < CUT
            for be in [False, True]:
                for tn, kw in TG.items():
                    raw = 0.5 * sim(A_, R, s0, T=8, be=be) + 0.5 * sim(A_, R, s0, T=15, hold5=True, be=be) if kw is None else sim(A_, R, s0, be=be, **kw)
                    r5 = raw - cost5; r10 = raw - 2 * cost5; ok = ~np.isnan(raw)
                    for rule, rm in RM.items():
                        inr = rm[src_i[R]] & ok
                        d = dict(rule=rule, structure=struct, profile=prof, entry=entry, target=tn, be_after_5=be, primary=rule != 'old_live', med_cost5=np.median(cost5[inr]) if inr.any() else np.nan)
                        for part, pm in [('all', np.ones(len(R), bool)), ('fit', fitR), ('chk', ~fitR)]:
                            m = inr & pm; x = r5[m]
                            d[f'n_{part}'] = int(m.sum()); d[f'days_{part}'] = len(set(dts[m])); d[f'avg5_{part}'] = x.mean() if len(x) else np.nan
                            d[f'avg10_{part}'] = r10[m].mean() if m.any() else np.nan; d[f'win_{part}'] = 100 * (x > 0).mean() if len(x) else np.nan
                            if part == 'all':
                                d['avgwin'] = x[x > 0].mean() if (x > 0).any() else np.nan; d['avgloss'] = x[x <= 0].mean() if (x <= 0).any() else np.nan
                            if part == 'chk' and m.any():
                                d['p_profit_chk'] = sflip(pd.Series(x).groupby(dts[m]).mean().values)
                                if rule != 'old_live':
                                    mo = OLD[src_i[R]] & ok & pm; dd = (pd.Series(x).groupby(dts[m]).mean() - pd.Series(r5[mo]).groupby(dts[mo]).mean()).dropna()
                                    d['vs_old_chk'] = dd.mean(); d['p_vs_old_chk'] = sflip(dd.values)
                        for y in ['2024', '2025', '2026']:
                            m = inr & (pd.Series(dts).str[:4].values == y); d[f'avg5_{y}'] = r5[m].mean() if m.any() else np.nan
                        rows.append(d)
            print('done', struct, prof, entry, flush=True)
G = pd.DataFrame(rows); pm = G.primary.values
pv = np.maximum(G.loc[pm, 'p_profit_chk'].fillna(1).values, G.loc[pm, 'p_vs_old_chk'].fillna(1).values); o = np.argsort(pv); q = np.empty(len(pv))
q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; G.loc[pm, 'q_bh'] = np.minimum(q, 1)
G['passes'] = pm & (G.avg5_fit > 0) & (G.avg5_chk > 0) & (G.avg10_fit > 0) & (G.avg10_chk > 0) & (G.n_chk >= 100) & (G.days_chk >= 30) & (G.vs_old_chk > 0) & (G.q_bh < 0.10)
G['win60_and_positive'] = pm & (G.win_all >= 60) & (G.avg5_fit > 0) & (G.avg5_chk > 0)
G.to_csv(f'{OUT}/winrate_vwap.csv', index=False)
pd.set_option('display.width', 300); pd.set_option('display.max_rows', 300)
c = ['structure', 'profile', 'entry', 'target', 'be_after_5', 'n_all', 'med_cost5', 'win_all', 'avgwin', 'avgloss', 'avg5_all', 'avg5_fit', 'avg5_chk', 'avg10_all', 'vs_old_chk', 'q_bh']
print('variants', len(G), 'primary', int(pm.sum()), 'passes', int(G.passes.sum()), 'win>=60 & positive both', int(G.win60_and_positive.sum()), 'win>=60 any', int((pm & (G.win_all >= 60)).sum()))
print(G[(G.rule == 'v2') & (G.profile == 'A') & (G.entry == 'at signal') & ~G.be_after_5][c].round(1).to_string(index=False))
print(G[pm].sort_values('avg5_chk', ascending=False)[c + ['rule']].head(15).round(1).to_string(index=False))
