"""5-min entries / resting stops / +15 % target variation grid (pre-registered 2026-11-19 20:00 PT).
Usage: python -I grid_5min.py <scratch_dir> <bars_5min_dir> <repo_root> <out_dir>"""
import sys, os, glob, itertools, json, numpy as np, pandas as pd
from scipy.stats import norm
S, B5, REPO, OUT = sys.argv[1:5]
sys.path.insert(0, REPO)
import tester.core as core
def fast_wma(s, n):
    n = int(n); w = np.arange(1, n + 1, dtype=float); v = s.values.astype(float); out = np.full(len(v), np.nan)
    if len(v) >= n: out[n - 1:] = np.convolve(v, w[::-1], mode='valid') / w.sum()
    return pd.Series(out, index=s.index)
core.wma = fast_wma
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(2000); L_ = 700; SL = 2.5
K = ['date', 'ticker', 'side', 'decision_end']
t = pd.read_csv(f'{S}/big/cell37_scenario_trades.csv', usecols=K + ['profile', 'symbol', 'traded_pct'])
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv'); kk = list(map(tuple, t[K].values))
isS = np.array([x in set(map(tuple, e[~e.variant.str.contains('control|ctl')][K].values)) for x in kk])
isR = np.array([x in set(map(tuple, e[e.variant == 'control_random'][K].values)) for x in kk])
isT5 = np.array([x in set(map(tuple, e[e.variant == 'screener_top5'][K].values)) for x in kk])
t = t.merge(e.drop_duplicates(K)[K + ['atr_pct']], on=K, how='left')
de = pd.to_datetime(t.decision_end, utc=True).dt.tz_convert(NY); N = len(t); sg = np.where(t.side == 'CALL', 1, -1)
# ---------------- 5-min stock panel (screener indicators) ----------------
pk = f'{OUT}/panel5.pkl'
if os.path.exists(pk):
    P5 = pd.read_pickle(pk)
else:
    st = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/stock5_*.csv.gz'))], ignore_index=True)
    st['ts'] = pd.to_datetime(st.timestamp, utc=True).dt.tz_convert(NY)
    st = st[~st.ticker.isin(['SPY', 'QQQ'])].sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts'])
    FAR = pd.Timestamp('2030-01-01', tz=NY); fr = []
    for tk, g in st.groupby('ticker'):
        d5 = g.set_index('ts')[['open', 'high', 'low', 'close', 'volume']].rename(columns=str.capitalize)
        m = d5.index.hour * 60 + d5.index.minute; d5 = d5[(m >= 570) & (m < 960)]
        day, atr_s, sma_s = core.daily_from_15m(d5)
        h1 = core.build_tf(core.to_1h(d5), 60, FAR); a = core.build_tf(d5, 5, FAR)
        if h1 is None or a is None: continue
        h1 = h1[['end', 'rib', 'pxv', 'mom']].rename(columns={'rib': 'rib_1h', 'pxv': 'pxv_1h', 'mom': 'mom_1h'})
        x = pd.merge_asof(a.sort_values('end'), h1.sort_values('end'), on='end', direction='backward')
        x['ticker'] = tk; x['date'] = x['end'].dt.normalize(); x['atr'] = x['date'].map(atr_s); x['sma20'] = x['date'].map(sma_s)
        x['day_open'] = x.groupby('date')['open'].transform('first'); fr.append(x); print(tk, flush=True)
    P5 = pd.concat(fr, ignore_index=True); P5 = P5[P5.atr.notna() & P5.sma20.notna()].copy()
    P5 = core.score_panel(P5, P5.groupby('ticker').atr.mean().rank(pct=True))
    fw, mt = core.FIRE_WINDOW, core.MIN_TIGHT_BARS
    fresh = (P5.sq.isin(['orange', 'red']) | ((P5.fired <= fw) & (P5.tight >= mt))).astype(int)
    P5['c_call'] = ((P5.rib_1h == 'lime').astype(int) + (P5.pxv_1h == 'above').astype(int) + (P5.mom_1h > 0).astype(int) + (P5.rib == 'lime').astype(int) + (P5.mcol == 'aqua').astype(int) + fresh)
    P5['c_put'] = ((P5.rib_1h == 'red').astype(int) + (P5.pxv_1h == 'below').astype(int) + (P5.mom_1h < 0).astype(int) + (P5.rib == 'red').astype(int) + (P5.mcol == 'red').astype(int) + fresh)
    P5 = P5[['ticker', 'end', 'close', 'day_open', 'sq', 'mcol', 'rib', 'pxv', 'rib_1h', 'pxv_1h', 'mom_1h', 'fired', 'tight', 'opp', 'run_aqua', 'run_red', 'c_call', 'c_put']]
    P5.to_pickle(pk)
print('panel rows', len(P5), flush=True)
PB = {tk: g.set_index('end').sort_index() for tk, g in P5.groupby('ticker')}
# features at the signal bar + confirmation times (E1, E2) within 30 min
feat = []; conf1 = np.full(N, np.datetime64('NaT'), dtype='datetime64[ns]'); conf2 = conf1.copy()
for i in range(N):
    g = PB.get(t.ticker.iat[i]); s = sg[i]
    if g is None: feat.append(None); continue
    t0 = de.iat[i]; w = g.loc[t0: t0 + pd.Timedelta(minutes=30)]
    r0 = g.loc[:t0].iloc[-1] if len(g.loc[:t0]) else None
    feat.append(r0)
    if len(w):
        mc = (w.mcol == ('aqua' if s > 0 else 'red')) & (w.pxv == ('above' if s > 0 else 'below'))
        ck = (w.c_call if s > 0 else w.c_put) >= 5
        if mc.any(): conf1[i] = np.datetime64(mc.idxmax().tz_convert('UTC').tz_localize(None))
        if ck.any(): conf2[i] = np.datetime64(ck.idxmax().tz_convert('UTC').tz_localize(None))
F = pd.DataFrame([dict(r) if r is not None else {} for r in feat])
# with-side features
w = lambda col, cv, pv: np.where(sg > 0, F[col].values == cv, F[col].values == pv)
A = {}
for v in ['green', 'red', 'orange', 'black']: A[f'sq5={v}'] = (F.sq == v).values
A['mcol5_with'] = w('mcol', 'aqua', 'red'); A['mcol5_fading'] = w('mcol', 'blue', 'yellow'); A['mcol5_against'] = w('mcol', 'red', 'aqua')
A['rib5_with'] = w('rib', 'lime', 'red'); A['rib5_against'] = ~A['rib5_with']
A['pxv5_with'] = w('pxv', 'above', 'below'); A['pxv5_inside'] = (F.pxv == 'inside').values; A['pxv5_against'] = w('pxv', 'below', 'above')
A['rib1h_with'] = w('rib_1h', 'lime', 'red'); A['rib1h_against'] = ~A['rib1h_with']
A['pxv1h_with'] = w('pxv_1h', 'above', 'below'); A['mom1h_with'] = (sg * F.mom_1h.values) > 0
chk = np.where(sg > 0, F.c_call.values, F.c_put.values)
A['chk5=6'] = chk == 6; A['chk5=5'] = chk == 5; A['chk5<=4'] = chk <= 4
run = np.where(sg > 0, F.run_aqua.values, F.run_red.values)
for lo, hi in [(0, 0), (1, 2), (3, 6), (7, 999)]: A[f'run5 {lo}-{hi}'] = (run >= lo) & (run <= hi)
for lo, hi in [(0, 0), (1, 3), (4, 10), (11, 30), (31, 9999)]: A[f'fired5 {lo}-{hi}'] = (F.fired.values >= lo) & (F.fired.values <= hi)
late = sg * (F.close.values / F.day_open.values - 1) * 100
fit = (t.date < CUT).values
def qatoms(name, x):
    q = np.nanquantile(x[fit], [.2, .4, .6, .8])
    for a in np.unique(q): A[f'{name}<={a:.3g}'] = x <= a; A[f'{name}>{a:.3g}'] = x > a
qatoms('opp5', F.opp.values.astype(float)); qatoms('tight5', F.tight.values.astype(float)); qatoms('late', late); qatoms('atr_pct', t.atr_pct.values)
tod = (de.dt.hour * 60 + de.dt.minute).values; qatoms('tod_et_min', tod.astype(float))
A['side=CALL'] = sg > 0; A['side=PUT'] = sg < 0; A['top5'] = isT5
AN = list(A); AM = np.column_stack([A[a] for a in AN]).astype(bool)
print('atoms', len(AN), flush=True)
# ---------------- 5-min option paths ----------------
ob = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/opt5_*.csv.gz'))], ignore_index=True)
ob['ts'] = pd.to_datetime(ob.timestamp, utc=True).dt.tz_convert(NY); ob = ob.sort_values(['symbol', 'ts']).drop_duplicates(['symbol', 'ts'])
by = {s: g for s, g in ob.groupby('symbol')}
O = np.full((N, L_), np.nan); H = O.copy(); Lo = O.copy(); C = O.copy(); TS = np.zeros((N, L_), 'datetime64[ns]')
TIME = np.zeros((N, L_), bool); SAME = np.zeros((N, L_), bool)
for i in range(N):
    x = by.get(t.symbol.iat[i])
    if x is None: continue
    x = x[x.ts >= de.iat[i]]
    et = x.ts; mins = (et.dt.hour * 60 + et.dt.minute).values
    x = x[(mins >= 570) & (mins < 960)]; et = x.ts; mins = (et.dt.hour * 60 + et.dt.minute).values
    d0 = np.datetime64(de.iat[i].date()); bd = np.busday_count(d0, et.dt.date.values.astype('datetime64[D]'))
    cap = 2 if t.profile.iat[i] == 'A' else 7
    keep = (bd < cap) | ((bd == cap) & (mins <= 945)); x = x[keep]; bd = bd[keep]; mins = mins[keep]
    n = min(len(x), L_)
    if n == 0: continue
    O[i, :n], H[i, :n], Lo[i, :n], C[i, :n] = x.open.values[:n], x.high.values[:n], x.low.values[:n], x.close.values[:n]
    TS[i, :n] = x.ts.dt.tz_convert('UTC').dt.tz_localize(None).values[:n]
    TIME[i, :n] = (bd[:n] == cap) & (mins[:n] >= 945); SAME[i, :n] = (bd[:n] == 0) & (mins[:n] >= 945)
valid = ~np.isnan(O); nval = valid.sum(1); ar = np.arange(N)
def start_from(conf):
    st = np.full(N, -1)
    for i in range(N):
        if np.isnat(conf[i]) or nval[i] == 0: continue
        k = np.searchsorted(TS[i, :nval[i]], conf[i] + np.timedelta64(5, 'm'))   # first option bar starting at/after the confirming bar's close
        if k < nval[i]: st[i] = k
    return st
STARTS = {'E0': np.where(nval > 0, 0, -1), 'E1': start_from(conf1), 'E2': start_from(conf2)}
print({k: int((v >= 0).sum()) for k, v in STARTS.items()}, flush=True)
def sim5(start, T=None, S=None, act=None, tr=None, same_day=False):
    ok = start >= 0; s0 = np.where(ok, start, 0); e0 = O[ar, s0]
    acc = np.full(N, np.nan); done = ~ok | np.isnan(e0); peak = e0.copy(); ton = np.zeros(N, bool); last = nval - 1
    for j in range(L_):
        a = ~done & (j >= s0) & valid[:, j]
        if not a.any():
            if j > last.max(): break
            continue
        o, h, l, c = O[:, j], H[:, j], Lo[:, j], C[:, j]
        tx = a & (TIME[:, j] | (SAME[:, j] if same_day else False)) & (j > s0)
        acc[tx] = (o[tx] / e0[tx] - 1) * 100 - SL; done |= tx; a &= ~tx
        lvl = np.full(N, -np.inf)
        if S is not None: lvl = np.maximum(lvl, e0 * (1 - S / 100))
        if tr is not None: lvl = np.where(ton, np.maximum(lvl, peak * (1 - tr / 100)), lvl)
        sh = a & (l <= lvl)
        fill = np.minimum(np.where(j == s0, e0, o), lvl)
        acc[sh] = (fill[sh] / e0[sh] - 1) * 100 - SL; done |= sh; a &= ~sh
        if T is not None:
            th = a & (h >= e0 * (1 + (T + SL) / 100)); acc[th] = T; done |= th; a &= ~th
        peak = np.where(a, np.fmax(peak, h), peak)
        if act is not None: ton |= a & (h >= e0 * (1 + act / 100))
        eop = a & (j == last); acc[eop] = (c[eop] / e0[eop] - 1) * 100 - SL; done |= eop
    return acc
EX = {}
for T_, S_ in itertools.product([10, 13, 15, 20, 25, None], [10, 15, 18, 20, 25, 30]): EX[f'T{T_}/S{S_}'] = dict(T=T_, S=S_)
for ac, tr_, S_ in itertools.product([10, 15, 20], [10, 15, 20], [15, 25]): EX[f'trail a{ac}/t{tr_}/S{S_}'] = dict(act=ac, tr=tr_, S=S_)
for S_ in [None, 15, 20]: EX[f'sameday/S{S_}'] = dict(S=S_, same_day=True)
EX['sameday/T15/S18'] = dict(T=15, S=18, same_day=True); EX['sameday/T15/S15'] = dict(T=15, S=15, same_day=True)
RET = {}
for en, st_ in STARTS.items():
    for exn, kw in EX.items(): RET[(en, exn)] = sim5(st_, **kw)
print('return vectors', len(RET), flush=True)
# ---------------- evaluation ----------------
dates = t.date.values; di = pd.factorize(dates)[0]; nd = di.max() + 1; sd = di * 2 + (sg > 0); isfit = fit
day_chk = np.zeros(nd, bool); day_chk[di[~isfit]] = True; sd_chk = np.repeat(day_chk, 2)
rows = []; store = {}
def ev(prof, en, exn, fam, name, m, raw):
    pm = (t.profile.values == prof); ok = ~np.isnan(raw) & pm; r10 = raw - 7.5; r0 = np.nan_to_num(r10)
    m = m & ok & isS; mf, mc = m & isfit, m & ~isfit
    if mf.sum() < 30 or mc.sum() < 10: return
    ctrl = isR & ok
    cs = np.bincount(sd, weights=r0 * ctrl, minlength=nd * 2); cn = np.bincount(sd, weights=ctrl.astype(float), minlength=nd * 2)
    vs = np.bincount(sd, weights=r0 * mc, minlength=nd * 2); vn = np.bincount(sd, weights=mc.astype(float), minlength=nd * 2)
    okc = (vn > 0) & (cn > 0)
    diff = np.zeros(nd * 2); diff[okc] = (vs[okc] / vn[okc] - cs[okc] / cn[okc]) * vn[okc]
    dsum = diff.reshape(-1, 2).sum(1); dn = (vn * okc).reshape(-1, 2).sum(1); kd = dn > 0; dd = dsum[kd] / dn[kd]
    p = 1 - norm.cdf(dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd)) + 1e-12)) if len(dd) >= 10 else 1.0
    rows.append(dict(profile=prof, entry=en, exit=exn, family=fam, filt=name, n_fit=int(mf.sum()), avg10_fit=r10[mf].mean(), n_chk=int(mc.sum()),
                     days_chk=len(set(dates[mc])), avg10_chk=r10[mc].mean(), avg5_chk=(raw[mc] - 2.5).mean(), win_chk=100 * ((raw[mc] - 2.5) > 0).mean(),
                     vs_ctrl_side_chk=dd.mean() if len(dd) else np.nan, p_norm=p))
    store[len(rows) - 1] = (prof, en, exn, np.packbits(m))
for prof in ['A', 'B']:
    fitavg = {}
    for (en, exn), raw in RET.items():
        ev(prof, en, exn, 'exit_alone', 'all', np.ones(N, bool), raw)
        pm = (t.profile.values == prof) & ~np.isnan(raw) & isS & isfit
        fitavg[(en, exn)] = (raw[pm] - 7.5).mean() if pm.sum() >= 30 else -1e9
        for i_, a in enumerate(AN): ev(prof, en, exn, 'single', a, AM[:, i_], raw)
    sel = sorted(fitavg, key=lambda k: -fitavg[k])[:6] + [('E0', 'sameday/T15/S18'), ('E0', 'T15/S18')]
    sel = list(dict.fromkeys(sel)); print(prof, 'pair combos', sel, flush=True)
    for en, exn in sel:
        raw = RET[(en, exn)]
        for i_ in range(len(AN)):
            for j_ in range(i_ + 1, len(AN)):
                m = AM[:, i_] & AM[:, j_]
                if m.sum() >= 60: ev(prof, en, exn, 'pair', f'{AN[i_]} & {AN[j_]}', m, raw)
    print(prof, 'rows', len(rows), flush=True)
R = pd.DataFrame(rows); M = len(R); PRIOR = 2608307
R['eligible'] = (R.n_chk >= 100) & (R.days_chk >= 30)
F2 = 20000
idx = R[(R.p_norm < 0.05) & R.eligible].index
R['p_flip'] = R.p_norm
for i_ in idx:
    prof, en, exn, pkb = store[i_]; m = np.unpackbits(pkb)[:N].astype(bool); raw = RET[(en, exn)]
    ok = ~np.isnan(raw) & (t.profile.values == prof); r0 = np.nan_to_num(raw - 7.5); mc = m & ~isfit; ctrl = isR & ok
    cs = np.bincount(sd, weights=r0 * ctrl, minlength=nd * 2); cn = np.bincount(sd, weights=ctrl.astype(float), minlength=nd * 2)
    vs = np.bincount(sd, weights=r0 * mc, minlength=nd * 2); vn = np.bincount(sd, weights=mc.astype(float), minlength=nd * 2)
    okc = (vn > 0) & (cn > 0); diff = np.zeros(nd * 2); diff[okc] = (vs[okc] / vn[okc] - cs[okc] / cn[okc]) * vn[okc]
    dsum = diff.reshape(-1, 2).sum(1); dn = (vn * okc).reshape(-1, 2).sum(1); dd = dsum[dn > 0] / dn[dn > 0]
    s = rng.choice([-1.0, 1.0], size=(F2, len(dd))); R.at[i_, 'p_flip'] = (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / (F2 + 1)
def bh(p, Mt):
    o = np.argsort(p); q = np.empty(len(p)); q[o] = np.minimum.accumulate((p[o] * Mt / np.arange(1, len(p) + 1))[::-1])[::-1]; return np.minimum(q, 1)
pe = R.p_flip.where(R.eligible, 1.0).fillna(1.0).values
R['q_batch'] = bh(pe, M); R['q_cum'] = bh(pe, M + PRIOR)
R['finding'] = R.eligible & (R.avg10_fit > 0) & (R.avg10_chk > 0) & (R.avg5_chk > 0) & (R.vs_ctrl_side_chk > 0) & (R.q_batch < 0.10)
R.to_csv(f'{OUT}/grid_5min.csv.gz', index=False, float_format='%.4g')
el = R[R.eligible]; both = el[(el.avg10_fit > 0) & (el.avg10_chk > 0)]
meta = dict(variations=int(M), eligible=int(len(el)), pos_fit_and_chk_after10=int(len(both)), pos_both_beats_ctrl=int((both.vs_ctrl_side_chk > 0).sum()),
            min_q_batch=float(R.q_batch.min()), min_q_cum=float(R.q_cum.min()), findings=int(R.finding.sum()), by_family=R.family.value_counts().to_dict())
json.dump(meta, open(f'{OUT}/grid_5min_meta.json', 'w'), indent=1); print(json.dumps(meta, indent=1))
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 60)
c = ['profile', 'entry', 'exit', 'filt', 'n_fit', 'avg10_fit', 'n_chk', 'days_chk', 'avg10_chk', 'avg5_chk', 'win_chk', 'vs_ctrl_side_chk', 'p_flip', 'q_batch']
ea = R[R.family == 'exit_alone']
print('best exits alone (CHECK, after 10 %):'); print(ea.sort_values('avg10_chk', ascending=False).groupby('profile').head(8)[c].round(2).to_string(index=False))
print('user rule E0 T15/S18:'); print(ea[(ea.exit == 'T15/S18')][c].round(2).to_string(index=False))
print('top positive FIT and CHECK by p:'); print(both.sort_values('p_flip').head(15)[c].round(3).to_string(index=False))
