"""COMBINATION GRID C1 (pre-registered 2026-11-26 in research/IMPROVE_LEDGER.md): every combination of entry / filters / contract / exit / timing on the v2 option data.
Discovery on FIT only; the top 20 are opened on CHECK. Usage: python -I combo_grid.py <v2_picks_5min_dir> <bars_5min_dir> <feat.pkl> <out_dir> <vix_daily.csv>"""
import sys, os, itertools, time, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); VIXF = sys.argv[5]; T0 = time.time()
src = open(f'{HERE}/vwap_smart_fw.py').read()
src = src.replace("MINM = np.zeros((N, L_), np.int16);", "MINM = np.zeros((N, L_), np.int16); TSM = np.full((N, L_), np.iinfo(np.int64).max); STKC = np.full((N, L_), np.nan); ATRD = np.full(N, np.nan); P0I = np.full(N, -1);")
a = "; BDM[i, :n] = bd[:n]; MINM[i, :n] = mins[:n]"; assert a in src
src = src.replace(a, a + "; TSM[i, :n] = tsn; STKC[i, :n] = np.where(after, c[qq], np.nan); ATRD[i] = sb['atr10'][p0]; P0I[i] = p0")
sys.argv = sys.argv[:5]; exec(src)
OUT = sys.argv[4]; rng = np.random.default_rng(20261127); VW = RF[0]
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
DIMS = {'ivgate': {'IV<HV': ivlt, 'none': np.ones(N, bool)},
        'gapskip': {'on': ~gapday, 'off': np.ones(N, bool)},
        'vixf': {'none': np.ones(N, bool), 'skip VIX9D/VIX>=1': ~(ratio >= 1.0), 'skip VVIX>=p80': ~(vvix >= vv80)},
        'side': {'all': np.ones(N, bool), 'against SPY': np.sign(smv) == -sg, 'with SPY': np.sign(smv) == sg},
        'conv': {'all v2': np.ones(N, bool), '+v2 step3x2': t.rules.str.contains('v2_step3x2').values, '+old checklist': t.rules.str.contains('old_live').values},
        'vol': {'all': np.ones(N, bool), 'hv20>=fit median': t.hv20.values >= hvmed}}
log('context ready; VVIX p80', round(vv80, 1), 'hv20 median', round(hvmed, 3))
# ---------------- entries ----------------
DE = de.dt.tz_convert('UTC').dt.tz_localize(None).values.astype('datetime64[ns]').astype(np.int64)
NAMES = ['O', 'H', 'Lo', 'C', 'valid', 'TIME', 'STR5', 'VW', 'BDM', 'MINM', 'STKC']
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
log('entries ready')
# ---------------- exits ----------------
def run(i, E, mode, T=15.0, T2=30.0, k=0.5, flat=True):
    O_, H_, L_a, C_ = E['O'][i], E['H'][i], E['Lo'][i], E['C'][i]; n = int(E['valid'][i].sum()); e0 = O_[0]
    if n == 0 or not np.isfinite(e0): return None
    TI, S5, VWr, BD, MN, SK, s0 = E['TIME'][i], E['STR5'][i], E['VW'][i], E['BDM'][i], E['MINM'][i], E['STKC'][i], E['S0'][i]
    stp = e0 * 0.6; tgt = e0 * (1 + T / 100); flo = e0 * (1 + (T + 1) / 100); tgt2 = e0 * (1 + T2 / 100); flo_s = e0 * 1.16
    act = False; peak = -1e9; legs = []; fr = 1.0; halfA = False; s = sg[i]; atr = ATRD[i]
    for j in range(n):
        o, h, l, c = O_[j], H_[j], L_a[j], C_[j]; later = j > 0
        if later and TI[j]: legs.append((fr, o, False)); return legs, e0
        if flat and later and (BD[j] > 0 or MN[j] >= 945): legs.append((fr, o, False)); return legs, e0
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
def nets(res):
    out = np.full((len(SPS), N), np.nan)
    for i, r in res.items():
        if r is None: continue
        legs, e0 = r
        for si, sp in enumerate(SPS):
            out[si, i] = sum(f * ((px / e0 - 1) * 100 - (10.0 if sp == 10 else 0.25 * sp + (0 if lim else 0.5 * sp))) for f, px, lim in legs)
    return out
BASESEL = {con: np.where(A_ & V2 & (t.contract.values == con) & (nval > 0))[0] for con in ['ATM', 'd35']}
SIMS = {}
for con, (en, E), (ex, kw), tm in itertools.product(['ATM', 'd35'], ENTRIES.items(), EXITS.items(), ['flat 12:45 day 0', 'hold to day 2 12:45']):
    SIMS[(con, en, ex, tm)] = nets({i: run(i, E, flat=(tm.startswith('flat')), **kw) for i in BASESEL[con]})
log('sims done', len(SIMS))
# ---------------- grid on FIT ----------------
mfit = dates < CUT; mchk = ~mfit; months = pd.Series(dates).str[:7].values
rows = []
dimkeys = list(DIMS); combos = list(itertools.product(*[list(DIMS[k].items()) for k in dimkeys]))
for key, NET in SIMS.items():
    x8 = NET[2]; ok = ~np.isnan(x8)
    for cb in combos:
        m = ok.copy()
        for _, msk in cb: m &= msk
        f = m & mfit; c = m & mchk; nf = int(f.sum())
        d = dict(contract=key[0], entry=key[1], exit=key[2], timing=key[3], **{k: v[0] for k, v in zip(dimkeys, cb)},
                 n_fit=nf, days_fit=len(np.unique(dates[f])) if nf else 0, avg_fit8=x8[f].mean() if nf else np.nan,
                 n_chk=int(c.sum()), avg_chk8=x8[c].mean() if c.any() else np.nan)
        rows.append(d)
G = pd.DataFrame(rows); log('grid rows', len(G))
G.to_csv(f'{OUT}/combo_grid_all.csv.gz', index=False)
el = G[(G.n_fit >= 150) & (G.days_fit >= 40)].sort_values('avg_fit8', ascending=False)
sel, cnt = [], {}
for r in el.itertuples():
    if cnt.get(r.exit, 0) >= 4: continue
    sel.append(r.Index); cnt[r.exit] = cnt.get(r.exit, 0) + 1
    if len(sel) == 20: break
TOP = G.loc[sel]
# ---------------- open the 20 on CHECK ----------------
def mask_of(r):
    m = ~np.isnan(SIMS[(r.contract, r.entry, r.exit, r.timing)][2])
    for k in dimkeys: m &= DIMS[k][getattr(r, k)]
    return m
P0r = G[(G.contract == 'ATM') & (G.entry == 'at signal') & (G.exit == 'P0 T15+hold') & (G.timing == 'flat 12:45 day 0') & (G.ivgate == 'IV<HV') & (G.gapskip == 'on') & (G.vixf == 'none')
        & (G.side == 'all') & (G.conv == 'all v2') & (G.vol == 'all')].iloc[0]
P0m = mask_of(P0r); P0net = SIMS[('ATM', 'at signal', 'P0 T15+hold', 'flat 12:45 day 0')]
p0day = pd.Series(P0net[2][P0m]).groupby(dates[P0m]).mean()
rep = []
for r in list(TOP.itertuples()) + [P0r]:
    NET = SIMS[(r.contract, r.entry, r.exit, r.timing)]; m = mask_of(r); d = {k: getattr(r, k) for k in ['contract', 'entry', 'exit', 'timing'] + dimkeys}
    d['is_P0'] = r is P0r
    for si, sp in enumerate(SPS):
        x = NET[si]
        for part, pm in [('fit', mfit), ('chk', mchk)]:
            mm = m & pm; xx = x[mm]; mo = pd.Series(xx).groupby(months[mm]).sum()
            d[f'n_{part}'] = int(mm.sum()); d[f'days_{part}'] = len(np.unique(dates[mm])); d[f'avg_{part}_{sp}'] = xx.mean(); d[f'msum_{part}_{sp}'] = mo.sum()
    x = NET[1][m]; mo = pd.Series(x).groupby(months[m]).sum()
    d.update(win65=100 * (x > 0).mean(), avgwin65=x[x > 0].mean(), avgloss65=x[x <= 0].mean(), months_pos65=int((mo > 0).sum()), months65=len(mo),
             median_month65=mo.median(), worst_month65=mo.min())
    x8 = NET[2][m]; d['avg_wo_top1pct_8'] = np.sort(x8)[:-max(1, len(x8) // 100)].mean()
    for y in ['2024', '2025', '2026']:
        ym = m & (pd.Series(dates).str[:4].values == y); d[f'avg_{y}_8'] = NET[2][ym].mean() if ym.any() else np.nan
    vd = pd.Series(NET[2][m]).groupby(dates[m]).mean(); both = vd.index.intersection(p0day.index); diff = (vd[both] - p0day[both]).values
    if len(diff) > 5 and not d['is_P0']:
        s = rng.choice([-1.0, 1.0], size=(4000, len(diff))); d['paired_day_diff8'] = diff.mean(); d['p'] = (1 + ((s * diff).mean(1) >= diff.mean()).sum()) / 4001
    rep.append(d)
R = pd.DataFrame(rep); fam = ~R.is_P0
p = R.loc[fam, 'p'].values; o = np.argsort(p); q = np.empty(len(p)); q[o] = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
R.loc[fam, 'q'] = np.minimum(q, 1)
R['PASS'] = fam & np.all([(R[f'avg_{pt}_{sp}'] > 0) & (R[f'msum_{pt}_{sp}'] > 0) for pt in ['fit', 'chk'] for sp in [5.0, 6.5, 8.0]], axis=0) & (R.n_chk >= 100) & (R.days_chk >= 30) \
          & (R.avg_wo_top1pct_8 > 0) & (R.q < 0.10)
R.to_csv(f'{OUT}/combo_grid_top20.csv', index=False)
from scipy.stats import spearmanr
eli = el.dropna(subset=['avg_chk8']); rho = spearmanr(eli.avg_fit8, eli.avg_chk8).correlation
summ = dict(variants=len(G), eligible=len(el), rho_fit_chk=rho, share_chk_pos_all=float((G.avg_chk8 > 0).mean()), share_chk_pos_eligible=float((el.avg_chk8 > 0).mean()),
            share_fit_pos_eligible=float((el.avg_fit8 > 0).mean()), passes=int(R.PASS.sum()))
pd.Series(summ).to_csv(f'{OUT}/combo_grid_summary.csv'); log(summ)
pd.set_option('display.width', 330); pd.set_option('display.max_columns', 80)
print(R[['contract', 'entry', 'exit', 'timing'] + dimkeys + ['n_fit', 'n_chk', 'days_chk', 'avg_fit_8.0', 'avg_chk_8.0', 'avg_fit_6.5', 'avg_chk_6.5', 'win65', 'avgwin65', 'avgloss65',
         'months_pos65', 'months65', 'avg_wo_top1pct_8', 'p', 'q', 'PASS']].round(2).to_string(index=False))
