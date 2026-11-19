"""Multi-timeframe drift grid (pre-registered 2026-11-19 23:55 PT, user spec).
2H bias / 1H move / 15-min range (buy the low end) / 5-min trigger; exits from option price + 5-min / 15-min charts only; IV < HV mandatory.
Usage: python -I mtf_drift_grid.py <scratch_dir> <bars_5min_dir> <repo_root> <out_dir>"""
import sys, os, glob, itertools, time, numpy as np, pandas as pd
S, B5, REPO, OUT = sys.argv[1:5]
sys.path.insert(0, REPO)
import tester.core as core
def fast_wma(s, n):
    n = int(n); w = np.arange(1, n + 1, dtype=float); v = s.values.astype(float); out = np.full(len(v), np.nan)
    if len(v) >= n: out[n - 1:] = np.convolve(v, w[::-1], mode='valid') / w.sum()
    return pd.Series(out, index=s.index)
core.wma = fast_wma
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(2355); L_ = 700; SL = 2.5; W = 24; FAR = pd.Timestamp('2030-01-01', tz=NY)
K = ['date', 'ticker', 'side', 'decision_end']; T0 = time.time()
log = lambda *a: print(f'[{time.time() - T0:7.0f}s]', *a, flush=True)

# ---------------- features on a 5-min grid ----------------
FEAT = ['h2_rib', 'h2_pxv', 'h2_msign', 'h2_mrise', 'h2_sqfire', 'h1_rib', 'h1_pxv', 'h1_msign', 'h1_mrise', 'h1_sqfire',
        'r_low3_4', 'r_low2_8', 'e_maqua', 'e_fire', 'e_vwx', 'e_ribm', 'e_vspike', 'v_side', 'v_near', 'vol15']
XF = ['x_strong5', 'x_sign5', 'x_strong15', 'x_flip5']
fp = f'{OUT}/mtf_feat.pkl'
if os.path.exists(fp):
    FT = pd.read_pickle(fp)
else:
    st = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/stock5_*.csv.gz'))], ignore_index=True)
    st['ts'] = pd.to_datetime(st.timestamp, utc=True).dt.tz_convert(NY)
    st = st[~st.ticker.isin(['SPY', 'QQQ'])].sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts'])
    agg = {'Open': 'first', 'High': 'max', 'Low': 'min', 'Close': 'last', 'Volume': 'sum'}
    fr = []
    for tk, g in st.groupby('ticker'):
        d5 = g.set_index('ts')[['open', 'high', 'low', 'close', 'volume']].rename(columns=str.capitalize)
        m = d5.index.hour * 60 + d5.index.minute; d5 = d5[(m >= 570) & (m < 960)]
        d15 = d5.resample('15min').agg(agg).dropna(subset=['Close']); d15 = d15[(d15.index.hour * 60 + d15.index.minute >= 570)]
        a5 = core.build_tf(d5, 5, FAR); a15 = core.build_tf(d15, 15, FAR)
        h1 = core.build_tf(core.to_1h(d15), 60, FAR); h2 = core.build_tf(d5.resample('120min', offset='30min').agg(agg).dropna(subset=['Close']), 120, FAR)
        if any(x is None for x in (a5, a15, h1, h2)): continue
        a5['volume'] = d5.Volume.values[core.WARMUP_BARS:]; a15['volume'] = d15.Volume.values[core.WARMUP_BARS:]
        a5['vavg'] = a5.volume.rolling(20).mean().shift(1)
        dd = a5.end.dt.date; tp = (a5.high + a5.low + a5.close) / 3
        a5['vwap'] = (tp * a5.volume).groupby(dd).cumsum() / a5.volume.groupby(dd).cumsum().clip(lower=1)
        a15['hi4'] = a15.high.rolling(4).max(); a15['lo4'] = a15.low.rolling(4).min(); a15['hi8'] = a15.high.rolling(8).max(); a15['lo8'] = a15.low.rolling(8).min()
        a15['v15ok'] = a15.volume >= a15.volume.rolling(20).mean().shift(1)
        x = a5[['end', 'open', 'close', 'sq', 'mom', 'mcol', 'rib', 'pxv', 'volume', 'vavg', 'vwap']].copy()
        x = pd.merge_asof(x, a15[['end', 'mcol', 'hi4', 'lo4', 'hi8', 'lo8', 'v15ok']].rename(columns={'mcol': 'mcol15'}), on='end', direction='backward')
        for nm, hh in [('h1', h1), ('h2', h2)]:
            x = pd.merge_asof(x, hh[['end', 'rib', 'pxv', 'mom', 'mcol', 'sq', 'fired']].add_prefix(nm + '_').rename(columns={nm + '_end': 'end'}), on='end', direction='backward')
        x['ticker'] = tk; fr.append(x); log('features', tk)
    FT = pd.concat(fr, ignore_index=True); FT.to_pickle(fp)
FT = FT.sort_values(['ticker', 'end']).reset_index(drop=True)
ENDNS = FT.end.dt.tz_convert('UTC').dt.tz_localize(None).values.astype('datetime64[ns]').astype(np.int64)
DAY = FT.end.dt.tz_convert(NY).dt.date.values.astype('datetime64[D]').astype(np.int64); EM = (FT.end.dt.hour * 60 + FT.end.dt.minute).values
BLK = {tk: (g.index[0], g.index[-1] + 1) for tk, g in FT.groupby('ticker')}
def sidebits(s):
    c = FT; up = s > 0
    sgn = lambda v: (v > 0) if up else (v < 0)
    mc_strong, mc_sign = ('aqua', ('aqua', 'blue')) if up else ('red', ('red', 'yellow'))
    prev_mc = c.mcol.shift(1); prev_sq = c.sq.shift(1); prev_ab = (c.close.shift(1) - c.vwap.shift(1)) * s
    pos4 = (c.close - c.lo4) / (c.hi4 - c.lo4).replace(0, np.nan); pos8 = (c.close - c.lo8) / (c.hi8 - c.lo8).replace(0, np.nan)
    B = {}
    for nm in ['h2', 'h1']:
        B[f'{nm}_rib'] = c[f'{nm}_rib'] == ('lime' if up else 'red'); B[f'{nm}_pxv'] = c[f'{nm}_pxv'] == ('above' if up else 'below')
        B[f'{nm}_msign'] = sgn(c[f'{nm}_mom']); B[f'{nm}_mrise'] = c[f'{nm}_mcol'] == mc_strong
        B[f'{nm}_sqfire'] = (c[f'{nm}_sq'] == 'green') & (c[f'{nm}_fired'] <= 4) & sgn(c[f'{nm}_mom'])
    B['r_low3_4'] = (pos4 <= 1 / 3) if up else (pos4 >= 2 / 3); B['r_low2_8'] = (pos8 <= 0.5) if up else (pos8 >= 0.5)
    B['e_maqua'] = (c.mcol == mc_strong) & (prev_mc != mc_strong); B['e_fire'] = (c.sq == 'green') & (prev_sq != 'green') & prev_sq.notna() & sgn(c.mom)
    B['e_vwx'] = ((c.close - c.vwap) * s > 0) & (prev_ab <= 0); B['e_ribm'] = c.mcol.isin(mc_sign) & (c.pxv == ('above' if up else 'below'))
    B['e_vspike'] = (c.volume >= 1.5 * c.vavg) & ((c.close - c.open) * s > 0)
    B['v_side'] = (c.close - c.vwap) * s > 0; B['v_near'] = (c.close / c.vwap - 1).abs() <= 0.005; B['vol15'] = c.v15ok.fillna(False).astype(bool)
    B['x_strong5'] = c.mcol == mc_strong; B['x_sign5'] = c.mcol.isin(mc_sign); B['x_strong15'] = c.mcol15 == mc_strong; B['x_flip5'] = ~c.mcol.isin(mc_sign)
    return np.column_stack([np.asarray(B[k], bool) for k in FEAT + XF])
BITS = {1: sidebits(1), -1: sidebits(-1)}
log('feature rows', len(FT))

# ---------------- trades, option paths ----------------
t = pd.read_csv(f'{S}/big/cell37_scenario_trades.csv', usecols=K + ['profile', 'symbol'])
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv'); kk = list(map(tuple, t[K].values))
sS = set(map(tuple, e[~e.variant.str.contains('control|ctl')][K].values)); sR = set(map(tuple, e[e.variant == 'control_random'][K].values))
t['isS'] = [x in sS for x in kk]; t['isR'] = [x in sR for x in kk]
iv = pd.read_csv(f'{S}/dl/multi_iv_features.csv', usecols=K + ['profile', 'iv', 'rv20']).drop_duplicates(K + ['profile'])
t = t.merge(iv, on=K + ['profile'], how='left'); t = t[(t.iv < t.rv20) & (t.isS | t.isR)].reset_index(drop=True)   # IV < HV mandatory
N = len(t); de = pd.to_datetime(t.decision_end, utc=True).dt.tz_convert(NY); sg = np.where(t.side == 'CALL', 1, -1)
isS, isR = t.isS.values, t.isR.values; dates = t.date.astype(str).values; fit = dates < CUT
log('IV<HV trades', N, 'screener', int(isS.sum()), 'control', int(isR.sum()))
ob = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/opt5_*.csv.gz'))], ignore_index=True)
ob = ob[ob.symbol.isin(set(t.symbol))]
ob['ts'] = pd.to_datetime(ob.timestamp, utc=True).dt.tz_convert(NY); ob = ob.sort_values(['symbol', 'ts']).drop_duplicates(['symbol', 'ts'])
by = {s_: g for s_, g in ob.groupby('symbol')}
O = np.full((N, L_), np.nan); H = O.copy(); Lo = O.copy(); C = O.copy(); TS = np.full((N, L_), np.iinfo(np.int64).max); TIME = np.zeros((N, L_), bool)
XB = {k: np.zeros((N, L_), bool) for k in XF}
ENT = np.zeros((N, W, len(FEAT)), bool); KID = np.full((N, W), -1)
for i in range(N):
    x = by.get(t.symbol.iat[i]); tk = t.ticker.iat[i]
    if x is None or tk not in BLK: continue
    x = x[x.ts >= de.iat[i]]; mins = (x.ts.dt.hour * 60 + x.ts.dt.minute).values; x = x[(mins >= 570) & (mins < 960)]; mins = (x.ts.dt.hour * 60 + x.ts.dt.minute).values
    bd = np.busday_count(np.datetime64(de.iat[i].date()), x.ts.dt.date.values.astype('datetime64[D]')); cap = 2 if t.profile.iat[i] == 'A' else 7
    keep = (bd < cap) | ((bd == cap) & (mins <= 945)); x = x[keep]; bd = bd[keep]; mins = mins[keep]; n = min(len(x), L_)
    if n == 0: continue
    O[i, :n], H[i, :n], Lo[i, :n], C[i, :n] = x.open.values[:n], x.high.values[:n], x.low.values[:n], x.close.values[:n]
    tsn = x.ts.dt.tz_convert('UTC').dt.tz_localize(None).values.astype('datetime64[ns]').astype(np.int64)[:n]; TS[i, :n] = tsn
    TIME[i, :n] = (bd[:n] == cap) & (mins[:n] >= 945); sameday = bd[:n] == 0
    a0, a1 = BLK[tk]; en = ENDNS[a0:a1]; bits = BITS[sg[i]][a0:a1]
    q = np.searchsorted(en, tsn, side='right') - 1; okq = q >= 0
    for kx, nm in enumerate(XF): XB[nm][i, :n] = np.where(okq, bits[np.maximum(q, 0), len(FEAT) + kx], False)
    d0 = np.datetime64(de.iat[i].tz_convert('UTC').tz_localize(None)).astype('datetime64[ns]').astype(np.int64)
    p0 = np.searchsorted(en, d0)
    if p0 >= len(en) or en[p0] != d0: continue
    for j in range(W):
        p = p0 + j
        if p >= len(en) or DAY[a0 + p] != DAY[a0 + p0] or EM[a0 + p] > 930: break
        k = np.searchsorted(tsn, en[p])
        if k >= n or not sameday[k]: break
        ENT[i, j] = bits[p, :len(FEAT)]; KID[i, j] = k
valid = ~np.isnan(O); nval = valid.sum(1)
log('paths built; with entry at decision', int((KID[:, 0] >= 0).sum()))

# ---------------- simulator ----------------
def sim(R, s0, T=15, S_=20, hold='x_strong5', flip=False):
    o_, h_, l_, c_, V, TI = O[R], H[R], Lo[R], C[R], valid[R], TIME[R]; n = len(R); ar = np.arange(n); last = nval[R] - 1
    e0 = o_[ar, s0]; acc = np.full(n, np.nan); done = np.isnan(e0); peak = e0.copy(); act = np.zeros(n, bool)
    hf = XB[hold][R] if hold.startswith('x_') else None; ff = XB['x_flip5'][R] if flip else None
    tgt = e0 * (1 + (T + SL) / 100); stp = e0 * (1 - S_ / 100); flo = e0 * (1 + (T + 1 + SL) / 100)
    for j in range(int(last.max()) + 1 if n else 0):
        a = ~done & (j >= s0) & V[:, j]
        if not a.any(): continue
        o, h, l, c = o_[:, j], h_[:, j], l_[:, j], c_[:, j]; later = j > s0
        tx = a & TI[:, j] & later; acc[tx] = (o[tx] / e0[tx] - 1) * 100 - SL; done |= tx; a &= ~tx
        if hf is not None:
            w = a & act & ~hf[:, j] & later; acc[w] = (o[w] / e0[w] - 1) * 100 - SL; done |= w; a &= ~w
        if ff is not None:
            w = a & ~act & ff[:, j] & later; acc[w] = (o[w] / e0[w] - 1) * 100 - SL; done |= w; a &= ~w
        lvl = stp
        if hold == 'trail10': lvl = np.where(act, np.maximum(stp, peak * 0.9), stp)
        elif hf is not None: lvl = np.where(act, np.maximum(stp, flo), stp)
        sh = a & (l <= lvl); fill = np.minimum(np.where(j == s0, e0, o), lvl); acc[sh] = (fill[sh] / e0[sh] - 1) * 100 - SL; done |= sh; a &= ~sh
        th = a & ~act & (h >= tgt)
        if hold == 'plain': acc[th] = T; done |= th; a &= ~th
        elif hold == 'trail10': act |= th
        else:
            sell = th & ~hf[:, j]; acc[sell] = T; done |= sell; a &= ~sell; act |= th & hf[:, j]
        peak = np.where(a, np.fmax(peak, h), peak)
        eop = a & (j == last); acc[eop] = (c[eop] / e0[eop] - 1) * 100 - SL; done |= eop
    return acc
di_all = pd.factorize(dates)[0]; ND = di_all.max() + 1; SD = di_all * 2 + (sg > 0)
def sflip(dd, nf=2000):
    dd = np.asarray(dd, float); dd = dd[~np.isnan(dd)]
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(nf, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / (nf + 1)
def stats(R, acc, tag):
    r = dict(tag); v = np.full(N, np.nan); v[R] = acc; r5 = v - 2.5; ok = ~np.isnan(v)
    for part, pm in [('all', np.ones(N, bool)), ('fit', fit), ('chk', ~fit)]:
        mS = ok & isS & pm; mR = ok & isR & pm; x = r5[mS]
        r[f'n_{part}'] = int(mS.sum()); r[f'days_{part}'] = len(set(dates[mS])); r[f'avg5_{part}'] = x.mean() if len(x) else np.nan
        r[f'avg10_{part}'] = r[f'avg5_{part}'] - 5; r[f'ctrl5_{part}'] = r5[mR].mean() if mR.any() else np.nan
        if part != 'fit':
            r[f'win_{part}'] = 100 * (x > 0).mean() if len(x) else np.nan; r[f'avgwin_{part}'] = x[x > 0].mean() if (x > 0).any() else np.nan
            r[f'avgloss_{part}'] = x[x <= 0].mean() if (x <= 0).any() else np.nan
        if part == 'chk' and len(x):
            r0 = np.nan_to_num(r5)
            cs = np.bincount(SD, weights=r0 * mR, minlength=ND * 2); cn = np.bincount(SD, weights=mR.astype(float), minlength=ND * 2)
            vs = np.bincount(SD, weights=r0 * mS, minlength=ND * 2); vn = np.bincount(SD, weights=mS.astype(float), minlength=ND * 2)
            okc = (vn > 0) & (cn > 0); diff = np.zeros(ND * 2); diff[okc] = (vs[okc] / vn[okc] - cs[okc] / cn[okc]) * vn[okc]
            dsum = diff.reshape(-1, 2).sum(1); dn = (vn * okc).reshape(-1, 2).sum(1); dd = dsum[dn > 0] / dn[dn > 0]
            r['vs_ctrl_chk'] = dd.mean() if len(dd) else np.nan
            r['_dd_ctrl'] = dd; r['_dd_prof'] = pd.Series(x).groupby(dates[mS]).mean().values
            r['_dd_prof10'] = r['_dd_prof'] - 5
    return r

# ---------------- stage 1: entry grid with the user exit ----------------
LV = {'h2': [None, 'h2_rib', 'h2_pxv', 'h2_msign', 'h2_mrise', 'h2_sqfire'], 'h1': [None, 'h1_rib', 'h1_pxv', 'h1_msign', 'h1_mrise', 'h1_sqfire'],
      'r15': [None, 'r_low3_4', 'r_low2_8'], 'e5': [None, 'e_maqua', 'e_fire', 'e_vwx', 'e_ribm', 'e_vspike'], 'vw': [None, 'v_side', 'v_near'], 'vol': [None, 'vol15']}
FI = {k: i for i, k in enumerate(FEAT)}
def entry(combo):
    m = KID >= 0
    for f in combo:
        if f is not None: m = m & ENT[:, :, FI[f]]
    has = m.any(1); j = m.argmax(1); R = np.where(has)[0]; return R, KID[R, j[R]]
MODE = sys.argv[5] if len(sys.argv) > 5 else 'stage12'
rows = []; cache = {}
for combo in (itertools.product(*LV.values()) if MODE == 'stage12' else []):
    R, s0 = entry(combo)
    if len(R) == 0: continue
    acc = sim(R, s0); nm = dict(zip(LV.keys(), [c or '-' for c in combo]))
    rows.append(stats(R, acc, dict(stage=1, **nm, exit='T15/S20 hold5strong floor16'))); cache[combo] = (R, s0)
    if len(rows) % 200 == 0: log('stage1', len(rows))
S1 = pd.DataFrame(rows); log('stage1 done', len(S1))
if MODE == 'stage3':
    import pickle
    combos = [c for c in itertools.product(*LV.values()) if sum(x is not None for x in c) <= 2]
    rows3 = []
    for ci, combo in enumerate(combos):
        R, s0 = entry(combo); nm = dict(zip(LV.keys(), [c or '-' for c in combo]))
        if len(R) == 0: continue
        for T, S_, hd, fl in [(T, S_, hd, fl) for T in [8, 10, 12, 15, 20, 25, 30] for S_ in [10, 15, 20, 25, 30, 40] for hd in ['plain', 'x_strong5', 'x_sign5', 'x_strong15', 'trail10'] for fl in [False, True]]:
            rows3.append(stats(R, sim(R, s0, T, S_, hd, fl), dict(stage=3, **nm, exit=f'T{T}/S{S_} {hd}{" flip" if fl else ""}', T=T, S=S_, hold=hd, flip=fl)))
        log('stage3 rule', ci + 1, 'of', len(combos))
    S3 = pd.DataFrame(rows3); pp = []; pc = []
    for _, r in S3.iterrows():
        a = sflip(r['_dd_prof']) if isinstance(r.get('_dd_prof'), np.ndarray) else np.nan; b = sflip(r['_dd_ctrl']) if isinstance(r.get('_dd_ctrl'), np.ndarray) else np.nan
        if a == a and a < 0.02: a = sflip(r['_dd_prof'], 20000)
        if b == b and b < 0.02: b = sflip(r['_dd_ctrl'], 20000)
        pp.append(a); pc.append(b)
    S3['p_profit_chk'] = pp; S3['p_ctrl_chk'] = pc; S3 = S3.drop(columns=[c for c in S3.columns if c.startswith('_')])
    P12 = pd.read_csv(f'{OUT}/mtf_drift_grid.csv'); ALL = pd.concat([P12.drop(columns=['q_bh', 'passes']), S3], ignore_index=True)
    pv = np.maximum(ALL.p_profit_chk.fillna(1).values, ALL.p_ctrl_chk.fillna(1).values); o = np.argsort(pv); q = np.empty(len(pv))
    q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; ALL['q_bh'] = np.minimum(q, 1)
    ALL['passes'] = (ALL.avg5_fit > 0) & (ALL.avg5_chk > 0) & (ALL.n_chk >= 100) & (ALL.days_chk >= 30) & (ALL.vs_ctrl_chk > 0) & (ALL.q_bh < 0.10)
    ALL.to_csv(f'{OUT}/mtf_drift_grid_all.csv', index=False)
    log('ALL variants', len(ALL), 'passes', int(ALL.passes.sum()), 'stage3 both-positive', int(((S3.avg5_fit > 0) & (S3.avg5_chk > 0)).sum()))
    sys.exit(0)

# ---------------- stage 2: exit grid on the best-FIT rules ----------------
sel = S1[S1.n_fit >= 100].sort_values('avg5_fit', ascending=False).head(25)
keys = [tuple(None if r[k] == '-' else r[k] for k in LV) for _, r in sel.iterrows()] + [tuple([None] * 6)]
EX = [(T, S_, hd, fl) for T in [8, 10, 12, 15, 20, 25, 30] for S_ in [10, 15, 20, 25, 30, 40] for hd in ['plain', 'x_strong5', 'x_sign5', 'x_strong15', 'trail10'] for fl in [False, True]]
rows2 = []
for ci, combo in enumerate(dict.fromkeys(keys)):
    R, s0 = cache.get(combo) or entry(combo); nm = dict(zip(LV.keys(), [c or '-' for c in combo]))
    for T, S_, hd, fl in EX:
        acc = sim(R, s0, T, S_, hd, fl); rows2.append(stats(R, acc, dict(stage=2, **nm, exit=f'T{T}/S{S_} {hd}{" flip" if fl else ""}', T=T, S=S_, hold=hd, flip=fl)))
    log('stage2 rule', ci + 1, 'of', len(dict.fromkeys(keys)))
ALL = pd.concat([S1, pd.DataFrame(rows2)], ignore_index=True)

# ---------------- p-values, BH, pass ----------------
pp = []; pc = []
for _, r in ALL.iterrows():
    a = sflip(r.get('_dd_prof')) if isinstance(r.get('_dd_prof'), np.ndarray) else np.nan
    b = sflip(r.get('_dd_ctrl')) if isinstance(r.get('_dd_ctrl'), np.ndarray) else np.nan
    if a == a and a < 0.02: a = sflip(r['_dd_prof'], 20000)
    if b == b and b < 0.02: b = sflip(r['_dd_ctrl'], 20000)
    pp.append(a); pc.append(b)
ALL['p_profit_chk'] = pp; ALL['p_ctrl_chk'] = pc
pv = np.maximum(ALL.p_profit_chk.fillna(1).values, ALL.p_ctrl_chk.fillna(1).values); o = np.argsort(pv); q = np.empty(len(pv))
q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; ALL['q_bh'] = np.minimum(q, 1)
ALL['passes'] = (ALL.avg5_fit > 0) & (ALL.avg5_chk > 0) & (ALL.n_chk >= 100) & (ALL.days_chk >= 30) & (ALL.vs_ctrl_chk > 0) & (ALL.q_bh < 0.10)
ALL = ALL.drop(columns=[c for c in ALL.columns if c.startswith('_')]); ALL.to_csv(f'{OUT}/mtf_drift_grid.csv', index=False)
# ablation (stage 1): average effect of each factor level over all other factors
ab = []
for k in LV:
    for lv in S1[k].unique():
        x = S1[S1[k] == lv]; ab.append(dict(factor=k, level=lv, rules=len(x), avg5_fit=x.avg5_fit.mean(), avg5_chk=x.avg5_chk.mean(), win_all=x.win_all.mean(), n_all=x.n_all.median()))
AB = pd.DataFrame(ab); AB.to_csv(f'{OUT}/mtf_ablation.csv', index=False)
pd.set_option('display.width', 260); pd.set_option('display.max_rows', 200)
log('variants', len(ALL), 'passes', int(ALL.passes.sum()), 'both-periods-positive', int(((ALL.avg5_fit > 0) & (ALL.avg5_chk > 0)).sum()))
print(AB.round(2).to_string(index=False))
c = ['stage', 'h2', 'h1', 'r15', 'e5', 'vw', 'vol', 'exit', 'n_all', 'win_all', 'avgwin_all', 'avgloss_all', 'avg5_all', 'ctrl5_all', 'avg5_fit', 'avg5_chk', 'n_chk', 'days_chk', 'vs_ctrl_chk', 'q_bh', 'passes']
print(ALL[ALL.stage == 1].sort_values('avg5_fit', ascending=False)[c].head(15).round(2).to_string(index=False))
print(ALL[(ALL.n_chk >= 100)].sort_values('avg5_chk', ascending=False)[c].head(15).round(2).to_string(index=False))
print(ALL[(ALL.stage == 1) & (ALL.h2 == '-') & (ALL.h1 == '-') & (ALL.r15 == '-') & (ALL.e5 == '-') & (ALL.vw == '-') & (ALL.vol == '-')][c].round(2).to_string(index=False))
