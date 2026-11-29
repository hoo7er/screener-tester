"""COMBINATION GRID C2 + single ideas I1 / I2 (pre-registered 2026-11-28 16:45 PT in research/IMPROVE_LEDGER.md).
C1 dimensions + profile {A ~7 DTE, B ~21 DTE} + day cap {all, top 2 by hv20} + stop rule {VWAP 1 close, 2 closes, off first 15 min} + timing value 'sell by 08:30 PT'.
Discovery on FIT only; the fit top 20 are opened on CHECK. I1 / I2 are reported with the full pass rule (family of 2).
Usage: python -I combo_grid2.py <v2_picks_5min_dir> <bars_5min_dir> <feat.pkl> <out_dir> <vix_daily.csv>"""
import sys, os, itertools, time, multiprocessing as mp, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); VIXF = sys.argv[5]; T0 = time.time()
src = open(f'{HERE}/vwap_smart_fw.py').read()
src = src.replace("MINM = np.zeros((N, L_), np.int16);", "MINM = np.zeros((N, L_), np.int16); TSM = np.zeros((N, L_), np.int64); STKC = np.full((N, L_), np.nan); ATRD = np.full(N, np.nan); P0I = np.full(N, -1);")
a = "; BDM[i, :n] = bd[:n]; MINM[i, :n] = mins[:n]"; assert a in src
src = src.replace(a, a + "; TSM[i, :n] = tsn; STKC[i, :n] = np.where(after, c[qq], np.nan); ATRD[i] = sb['atr10'][p0]; P0I[i] = p0")
sys.argv = sys.argv[:5]; exec(src)
OUT = sys.argv[4]; rng = np.random.default_rng(20261128)
log = lambda *x: print(f'[{time.time() - T0:6.0f}s]', *x, flush=True)
# ---------------- day / pick context (known at or before 07:00 PT) ----------------
spy = st[st.ticker == 'SPY'].sort_values('ts'); dd_ = spy.groupby('d').agg(o=('open', 'first'), c=('close', 'last')); gap = (dd_.o / dd_.c.shift(1) - 1) * 100
GAP = {str(k): v for k, v in gap.items()}; gapday = np.array([abs(GAP.get(d, 0)) >= 1.0 for d in dates])
mm_ = spy.ts.dt.hour * 60 + spy.ts.dt.minute; o930 = spy[mm_ == 570].set_index('d').open; c955 = spy[mm_ == 595].set_index('d').close
SPYMV = {str(k): v for k, v in ((c955 / o930 - 1) * 100).dropna().items()}; smv = np.array([SPYMV.get(d, np.nan) for d in dates])
vx = pd.read_csv(VIXF); vx.columns = ['date', 'vix', 'vix9d', 'vvix']; vx['date'] = vx.date.astype(str).str[:10]; vx = vx[vx.date < '2026-11-21'].sort_values('date').reset_index(drop=True)
vxd = vx.date.values; kk = np.searchsorted(vxd, dates, side='left') - 1
ratio = np.where(kk >= 0, (vx.vix9d / vx.vix).values[np.maximum(kk, 0)], np.nan); vvix = np.where(kk >= 0, vx.vvix.values[np.maximum(kk, 0)], np.nan)
fitd = dates < CUT; vv80 = np.nanpercentile(pd.Series(vvix[fitd]).groupby(dates[fitd]).first(), 80)
V2 = t.rules.str.contains(r'v2(?:\||$)', regex=True).values; A_ = t.profile.values == 'A'
hvmed = np.nanmedian(t.hv20.values[V2 & A_ & fitd])
# I1: per date, rank the day's v2 picks (unique ticker / side) by hv20 desc, ties by ticker
pk = t[V2][['date', 'ticker', 'side', 'hv20']].drop_duplicates(['date', 'ticker', 'side']).sort_values(['date', 'hv20', 'ticker'], ascending=[True, False, True])
pk['rk'] = pk.groupby('date').cumcount() + 1; RK = {(r.date, r.ticker, r.side): r.rk for r in pk.itertuples()}
rank = np.array([RK.get((d, tk, s), 99) for d, tk, s in zip(t.date.astype(str), t.ticker, t.side)])
DIMS = {'ivgate': {'IV<HV': ivlt, 'none': np.ones(N, bool)},
        'gapskip': {'on': ~gapday, 'off': np.ones(N, bool)},
        'vixf': {'none': np.ones(N, bool), 'skip VIX9D/VIX>=1': ~(ratio >= 1.0), 'skip VVIX>=p80': ~(vvix >= vv80)},
        'side': {'all': np.ones(N, bool), 'against SPY': np.sign(smv) == -sg, 'with SPY': np.sign(smv) == sg},
        'conv': {'all v2': np.ones(N, bool), '+v2 step3x2': t.rules.str.contains('v2_step3x2').values, '+old checklist': t.rules.str.contains('old_live').values},
        'vol': {'all': np.ones(N, bool), 'hv20>=fit median': t.hv20.values >= hvmed},
        'daycap': {'all': np.ones(N, bool), 'top2 hv20': rank <= 2}}
log('context ready; VVIX p80', round(vv80, 1), 'hv20 median', round(hvmed, 3), 'top2 rows', int((rank <= 2).sum()))
# ---------------- entries ----------------
DE = de.dt.tz_convert('UTC').dt.tz_localize(None).values.astype('datetime64[ns]').astype(np.int64)
VW0, VW1 = RF[0], RF[1]
NAMES = ['O', 'H', 'Lo', 'C', 'valid', 'STR5', 'VW0', 'VW1', 'BDM', 'MINM', 'STKC', 'TSM']
BASE = {nm: globals()[nm] for nm in NAMES}; BASE['S0'] = S0.copy()
def shifted():
    A = {nm: np.full_like(BASE[nm], np.nan if BASE[nm].dtype.kind == 'f' else (-1 if nm == 'BDM' else 0)) for nm in NAMES}; A['S0'] = np.full(N, np.nan)
    for i in range(N):
        if nval[i] == 0 or P0I[i] < 0: continue
        sb = SB.get(t.ticker.iat[i]); p0 = P0I[i]
        if p0 + 1 >= len(sb['c']) or sb['di'][p0 + 1] != sb['di'][p0] or not sg[i] * (sb['c'][p0 + 1] - sb['vw'][p0 + 1]) > 0: continue
        j = np.searchsorted(TSM[i, :nval[i]], DE[i] + 300 * 10 ** 9, side='left')
        if j >= nval[i]: continue
        m = L_ - j
        for nm in NAMES: A[nm][i, :m] = BASE[nm][i, j:]
        A['S0'][i] = sb['c'][p0 + 1]
    return A
ENTRIES = {'at signal': BASE, 'C1 confirm 07:05': shifted()}
for E in ENTRIES.values():   # stop rule R5: VWAP stop off for the first 15 min after the (possibly shifted) entry
    el_ = (E['TSM'] - E['TSM'][:, :1]).astype(np.float64); E['VW5'] = E['VW0'] & (el_ >= 15 * 60 * 1e9)
STOPS = {'VWAP 1 close': 'VW0', 'VWAP 2 closes': 'VW1', 'VWAP off first 15 min': 'VW5'}
TIMINGS = {'flat 12:45 day 0': (0, 945), 'hold to day 2 12:45': (2, 945), 'sell by 08:30 PT': (0, 690)}
log('entries ready')
# ---------------- exits ----------------
def run(i, E, vwk, mode, T=15.0, T2=30.0, k=0.5, D=0, M=945):
    O_, H_, L_a, C_ = E['O'][i], E['H'][i], E['Lo'][i], E['C'][i]; n = int(E['valid'][i].sum()); e0 = O_[0]
    if n == 0 or not np.isfinite(e0): return None
    S5, VWr, BD, MN, SK, s0 = E['STR5'][i], E[vwk][i], E['BDM'][i], E['MINM'][i], E['STKC'][i], E['S0'][i]
    stp = e0 * 0.6; tgt = e0 * (1 + T / 100); flo = e0 * (1 + (T + 1) / 100); tgt2 = e0 * (1 + T2 / 100); flo_s = e0 * 1.16
    act = False; peak = -1e9; legs = []; fr = 1.0; halfA = False; s = sg[i]; atr = ATRD[i]
    for j in range(n):
        o, h, l, c = O_[j], H_[j], L_a[j], C_[j]; later = j > 0
        if later and (BD[j] > D or (BD[j] == D and MN[j] >= M)): legs.append((fr, o, False)); return legs, e0
        if mode == 'hold' and act and later and not S5[j]: legs.append((fr, o, False)); return legs, e0
        if later and not act and not halfA and VWr[j]: legs.append((fr, o, False)); return legs, e0
        if mode == 'stock' and later and SK[j] == SK[j] and atr == atr and s * (SK[j] - s0) >= k * atr: legs.append((fr, o, False)); return legs, e0
        if mode == 'hold': lvl = max(stp, flo) if act else stp
        elif mode == 'trail': lvl = max(stp, e0 + (peak - e0) - e0 * 0.10) if act else stp
        elif mode == 'scale': lvl = max(stp, flo_s) if halfA else stp
        else: lvl = stp
        if l <= lvl: legs.append((fr, min(o if later else e0, lvl), False)); return legs, e0
        if mode == 'hold' and not act and h >= tgt:
            if not S5[j]: legs.append((fr, tgt, True)); return legs, e0
            act = True
        elif mode == 'limit' and h >= tgt: legs.append((fr, tgt, True)); return legs, e0
        elif mode == 'trail':
            if not act and h >= e0 * 1.15: act = True
            if act: peak = max(peak, h)
        elif mode == 'scale':
            if not halfA and h >= tgt: legs.append((0.5, tgt, True)); fr = 0.5; halfA = True
            if halfA and h >= tgt2: legs.append((fr, tgt2, True)); return legs, e0
        if j == n - 1: legs.append((fr, c, False)); return legs, e0
    return None
EXITS = {'P0 T15+hold': dict(mode='hold', T=15), 'X1 T20+hold': dict(mode='hold', T=20), 'X2 T25+hold': dict(mode='hold', T=25), 'X3 T30+hold': dict(mode='hold', T=30),
         'X4 limit+25': dict(mode='limit', T=25), 'X5 limit+35': dict(mode='limit', T=35), 'X6 half15/half30': dict(mode='scale'), 'X7 trail10 after+15': dict(mode='trail'),
         'X8 stock+0.5ATR': dict(mode='stock')}
SPS = [5.0, 6.5, 8.0, 10.0]
BASESEL = {(pf, con): np.where((t.profile.values == pf) & V2 & (t.contract.values == con) & (nval > 0))[0] for pf in ['A', 'B'] for con in ['ATM', 'd35']}
KEYS = list(itertools.product(['A', 'B'], ['ATM', 'd35'], ENTRIES, STOPS, EXITS, TIMINGS))
def sim(key):
    pf, con, en, sp_, ex, tm = key; E = ENTRIES[en]; D, M = TIMINGS[tm]; out = np.full((len(SPS), N), np.nan, np.float32)
    for i in BASESEL[(pf, con)]:
        r = run(i, E, STOPS[sp_], D=D, M=M, **EXITS[ex])
        if r is None: continue
        legs, e0 = r
        for si, sp in enumerate(SPS):
            out[si, i] = sum(f * ((px / e0 - 1) * 100 - (10.0 if sp == 10 else 0.25 * sp + (0 if lim else 0.5 * sp))) for f, px, lim in legs)
    return out
with mp.get_context('fork').Pool(2) as pool:
    SIMS = dict(zip(KEYS, pool.map(sim, KEYS, chunksize=4)))
log('sims done', len(SIMS))
# ---------------- grid on FIT ----------------
mfit = dates < CUT; mchk = ~mfit; months = pd.Series(dates).str[:7].values; dcode = pd.factorize(dates)[0]; ND = dcode.max() + 1
dimkeys = list(DIMS); combos = list(itertools.product(*[list(DIMS[k].items()) for k in dimkeys]))
CM = np.array([np.logical_and.reduce([msk for _, msk in cb]) for cb in combos]); CN = [[v[0] for v in cb] for cb in combos]
rows = []
for key, NET in SIMS.items():
    x8 = NET[2]; ok = ~np.isnan(x8)
    for ci in range(len(combos)):
        m = ok & CM[ci]; f = m & mfit; c = m & mchk; nf = int(f.sum()); nc = int(c.sum())
        rows.append((*key, *CN[ci], nf, int((np.bincount(dcode[f], minlength=ND) > 0).sum()) if nf else 0, float(x8[f].mean()) if nf else np.nan,
                     nc, float(x8[c].mean()) if nc else np.nan))
G = pd.DataFrame(rows, columns=['profile', 'contract', 'entry', 'stop', 'exit', 'timing'] + dimkeys + ['n_fit', 'days_fit', 'avg_fit8', 'n_chk', 'avg_chk8']); log('grid rows', len(G))
G.to_csv(f'{OUT}/combo_grid2_all.csv.gz', index=False, float_format='%.3f')
el = G[(G.n_fit >= 150) & (G.days_fit >= 40)].sort_values('avg_fit8', ascending=False)
sel, cnt = [], {}
for r in el.itertuples():
    if cnt.get(r.exit, 0) >= 4: continue
    sel.append(r.Index); cnt[r.exit] = cnt.get(r.exit, 0) + 1
    if len(sel) == 20: break
TOP = G.loc[sel]
SIMK = ['profile', 'contract', 'entry', 'stop', 'exit', 'timing']
def mask_of(r):
    m = ~np.isnan(SIMS[tuple(getattr(r, k) for k in SIMK)][2])
    for k in dimkeys: m &= DIMS[k][getattr(r, k)]
    return m
def pick(**kw):
    base = dict(profile='A', contract='ATM', entry='at signal', stop='VWAP 1 close', exit='P0 T15+hold', timing='flat 12:45 day 0', ivgate='IV<HV', gapskip='on', vixf='none',
                side='all', conv='all v2', vol='all', daycap='all'); base.update(kw)
    q = np.logical_and.reduce([G[k].values == v for k, v in base.items()]); return G[q].iloc[0]
P0r = pick(); P0m = mask_of(P0r); P0net = SIMS[tuple(P0r[k] for k in SIMK)]
p0day = pd.Series(P0net[2][P0m]).groupby(dates[P0m]).mean()
def report(r, label):
    NET = SIMS[tuple(getattr(r, k) for k in SIMK)]; m = mask_of(r); d = dict(label=label, **{k: getattr(r, k) for k in SIMK + dimkeys})
    for si, sp in enumerate(SPS):
        for part, pm in [('fit', mfit), ('chk', mchk)]:
            mm = m & pm; xx = NET[si][mm].astype(float); mo = pd.Series(xx).groupby(months[mm]).sum()
            d[f'n_{part}'] = int(mm.sum()); d[f'days_{part}'] = len(np.unique(dates[mm])); d[f'avg_{part}_{sp}'] = xx.mean(); d[f'msum_{part}_{sp}'] = mo.sum()
    for si, sp in [(1, '65'), (2, '8')]:
        x = NET[si][m].astype(float); mo = pd.Series(x).groupby(months[m]).sum()
        d.update({f'win{sp}': 100 * (x > 0).mean(), f'avgwin{sp}': x[x > 0].mean(), f'avgloss{sp}': x[x <= 0].mean(), f'avg{sp}': x.mean(), f'months_pos{sp}': int((mo > 0).sum()),
                  f'months{sp}': len(mo), f'median_month{sp}': mo.median(), f'worst_month{sp}': mo.min()})
    d['avg10_all'] = NET[3][m].mean(); x8 = np.sort(NET[2][m].astype(float)); d['avg_wo_top1pct_8'] = x8[:-max(1, len(x8) // 100)].mean()
    for y in ['2024', '2025', '2026']:
        ym = m & (pd.Series(dates).str[:4].values == y); d[f'avg_{y}_8'] = NET[2][ym].mean() if ym.any() else np.nan
    vd = pd.Series(NET[2][m]).groupby(dates[m]).mean(); both = vd.index.intersection(p0day.index); diff = (vd[both] - p0day[both]).values.astype(float)
    if len(diff) > 5 and label != 'P0':
        s = rng.choice([-1.0, 1.0], size=(4000, len(diff))); d['paired_day_diff8'] = diff.mean(); d['p'] = (1 + ((s * diff).mean(1) >= diff.mean()).sum()) / 4001
    return d
def bh(R, fam):
    p = R.loc[fam, 'p'].values; o = np.argsort(p); q = np.empty(len(p)); q[o] = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]; R.loc[fam, 'q'] = np.minimum(q, 1)
def passed(R):
    return np.all([(R[f'avg_{pt}_{sp}'] > 0) & (R[f'msum_{pt}_{sp}'] > 0) for pt in ['fit', 'chk'] for sp in [5.0, 6.5, 8.0]], axis=0) & (R.n_chk >= 100) & (R.days_chk >= 30) \
           & (R.avg_wo_top1pct_8 > 0) & (R.q < 0.10)
# ---------------- single ideas I1 / I2 ----------------
I1r, I2r = pick(daycap='top2 hv20'), pick(timing='sell by 08:30 PT')
S = pd.DataFrame([report(P0r, 'P0'), report(I1r, 'I1 top2 hv20'), report(I2r, 'I2 sell by 08:30 PT'),
                  report(pick(contract='d35'), 'P0 d35 (ref)'), report(pick(contract='d35', daycap='top2 hv20'), 'I1 d35 (ref)'),
                  report(pick(contract='d35', timing='sell by 08:30 PT'), 'I2 d35 (ref)')])
fam = S.label.isin(['I1 top2 hv20', 'I2 sell by 08:30 PT']); bh(S, fam); S['PASS'] = fam & passed(S)
# I1 null: drop the same number of random P0 picks per day (keep min(2, n) random picks), change in avg per trade at 8 %
x = P0net[2]; idx = np.where(P0m)[0]; I1m = mask_of(I1r)
real = {pt: x[I1m & pm].mean() - x[P0m & pm].mean() for pt, pm in [('fit', mfit), ('chk', mchk)]}
grp = pd.Series(idx).groupby(dates[idx]).apply(list).values; nk = {dd: int((I1m & (dates == dd)).sum()) for dd in np.unique(dates[P0m])}
nulls = {'fit': [], 'chk': []}
for _ in range(2000):
    keep = np.concatenate([rng.choice(g, size=min(nk[dates[g[0]]], len(g)), replace=False) for g in grp if nk[dates[g[0]]] > 0])
    for pt, pm in [('fit', mfit), ('chk', mchk)]:
        kk_ = keep[pm[keep]]; nulls[pt].append(x[kk_].mean() - x[P0m & pm].mean())
for pt in ['fit', 'chk']:
    S.loc[S.label == 'I1 top2 hv20', f'null_{pt}_delta'] = real[pt]; S.loc[S.label == 'I1 top2 hv20', f'null_{pt}_p95'] = np.percentile(nulls[pt], 95)
    S.loc[S.label == 'I1 top2 hv20', f'null_{pt}_p'] = (1 + (np.array(nulls[pt]) >= real[pt]).sum()) / 2001
nlate = int(((MINM[:, 0] >= 690) | (BDM[:, 0] > 0))[mask_of(I2r)].sum()); S['I2_entries_after_0830'] = np.where(S.label == 'I2 sell by 08:30 PT', nlate, np.nan)
S.to_csv(f'{OUT}/single_I1_I2.csv', index=False)
# ---------------- open the 20 on CHECK ----------------
R = pd.DataFrame([report(r, f'top{k + 1}') for k, r in enumerate(TOP.itertuples())] + [report(P0r, 'P0')]); fam = R.label != 'P0'; bh(R, fam); R['PASS'] = fam & passed(R)
R.to_csv(f'{OUT}/combo_grid2_top20.csv', index=False)
from scipy.stats import spearmanr
eli = el.dropna(subset=['avg_chk8']); rho = spearmanr(eli.avg_fit8, eli.avg_chk8).correlation
summ = dict(variants=len(G), eligible=len(el), rho_fit_chk=rho, share_chk_pos_all=float((G.avg_chk8 > 0).mean()), share_chk_pos_eligible=float((eli.avg_chk8 > 0).mean()),
            share_fit_pos_eligible=float((el.avg_fit8 > 0).mean()), passes=int(R.PASS.sum()), single_passes=int(S.PASS.sum()))
# per-dimension-value means over eligible variants (fit vs CHECK), descriptive
dv = pd.concat([eli.groupby(k)[['avg_fit8', 'avg_chk8']].mean().assign(dim=k) for k in SIMK + dimkeys]).reset_index().rename(columns={'index': 'value'})
dv.to_csv(f'{OUT}/combo_grid2_dimvalues.csv', index=False)
pd.Series(summ).to_csv(f'{OUT}/combo_grid2_summary.csv'); log(summ)
pd.set_option('display.width', 400); pd.set_option('display.max_columns', 90)
cols = ['label'] + SIMK + dimkeys + ['n_fit', 'n_chk', 'days_chk', 'avg_fit_8.0', 'avg_chk_8.0', 'avg_fit_6.5', 'avg_chk_6.5', 'avg_fit_5.0', 'avg_chk_5.0', 'win65', 'avgwin65', 'avgloss65',
                   'months_pos65', 'months_pos8', 'months65', 'median_month65', 'worst_month65', 'avg10_all', 'avg_wo_top1pct_8', 'avg_2024_8', 'avg_2025_8', 'avg_2026_8', 'paired_day_diff8', 'p', 'q', 'PASS']
print(S[cols + [c for c in S.columns if c.startswith('null_') or c.startswith('I2_')]].round(2).T.to_string())
print(R[cols].round(2).to_string(index=False))
print(dv.round(2).to_string(index=False))
