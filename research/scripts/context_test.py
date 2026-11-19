"""CONTEXT test (pre-registered 2026-11-19 22:30 PT): earnings, macro days, news, market regime.
Usage: python -I context_test.py <scratch_dir> <bars_5min_dir> <ctx_dir> <macro_dates.csv> <out_dir>
Metrics per tag: (1) P1/P2 of the screener's 15-min signals (non-control entries) vs all tickers same side/day/hour, (2) secondary: 5-min squeeze fires x momentum,
(3) real ATM option returns (5-min, E0, resting stops) after 10 % / 5 % spread, all trades and IV<HV, vs control trades with the same tag."""
import sys, glob, numpy as np, pandas as pd
S, B5, CX, MAC, OUT = sys.argv[1:6]
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(2230); L_ = 700; SL = 2.5
K = ['date', 'ticker', 'side', 'decision_end']

# ---------- 5-min stock bars, sessions ----------
st = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/stock5_*.csv.gz'))], ignore_index=True)
st['ts'] = pd.to_datetime(st.timestamp, utc=True).dt.tz_convert(NY); st = st.sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts'])
m = st.ts.dt.hour * 60 + st.ts.dt.minute; st = st[(m >= 570) & (m < 960)].copy(); st['end'] = st.ts + pd.Timedelta(minutes=5); st['d'] = st.ts.dt.date.astype(str)
spy = st[st.ticker == 'SPY'].copy(); DAYS = sorted(spy.d.unique()); DI = {d: i for i, d in enumerate(DAYS)}
nxt = lambda d: DAYS[np.searchsorted(DAYS, d, side='right')] if np.searchsorted(DAYS, d, side='right') < len(DAYS) else None
def onday(d):  # first session on/after d
    k = np.searchsorted(DAYS, d); return DAYS[k] if k < len(DAYS) else None

# ---------- P1/P2 for every bar end (all tickers) ----------
PB = []
for tk, g in st[~st.ticker.isin(['SPY', 'QQQ'])].groupby('ticker'):
    H, L, C = g.high.values, g.low.values, g.close.values; n = len(C); di = pd.factorize(g.d.values)[0]; nd = di.max() + 1
    last = pd.Series(np.arange(n)).groupby(di).max().values; lim2 = np.where(di + 1 < nd, last[np.minimum(di + 1, nd - 1)], -1)
    res = {}
    for sgn in (1, -1):
        jf1 = np.full(n, 9999); ja1 = jf1.copy(); jf2 = jf1.copy(); ja2 = jf1.copy()
        for k in range(1, 200):
            idx = np.minimum(np.arange(n) + k, n - 1); ok = (np.arange(n) + k) < n
            same = ok & (di[idx] == di) & (k <= 48); in2 = ok & (idx <= lim2) & (lim2 >= 0)
            u1 = H[idx] >= C * 1.015; d1 = L[idx] <= C * 0.985; u2 = H[idx] >= C * 1.02; d2 = L[idx] <= C * 0.98
            f1, a1 = (u1, d1) if sgn > 0 else (d1, u1); f2, a2 = (u2, d2) if sgn > 0 else (d2, u2)
            jf1 = np.where(same & f1 & (jf1 == 9999), k, jf1); ja1 = np.where(same & a1 & (ja1 == 9999), k, ja1)
            jf2 = np.where(in2 & f2 & (jf2 == 9999), k, jf2); ja2 = np.where(in2 & a2 & (ja2 == 9999), k, ja2)
        res[sgn] = ((jf1 < ja1).astype(float) - (ja1 < jf1).astype(float), np.where(lim2 >= 0, (jf2 < ja2).astype(float) - (ja2 < jf2).astype(float), np.nan))
    for sgn, nm in [(1, 'CALL'), (-1, 'PUT')]:
        PB.append(pd.DataFrame({'ticker': tk, 'end': g.end.values, 'side': nm, 'P1': res[sgn][0], 'P2': res[sgn][1]}))
PB = pd.concat(PB, ignore_index=True); PB['end'] = pd.to_datetime(PB.end, utc=True).dt.tz_convert(NY)
PB['date'] = PB.end.dt.date.astype(str); PB['hour'] = PB.end.dt.hour
em = PB.end.dt.hour * 60 + PB.end.dt.minute; PBw = PB[(em >= 585) & (em <= 900)]
BASE = PBw.groupby(['date', 'side', 'hour'])[['P1', 'P2']].mean()
print('P1 panel done', len(PB), flush=True)

# ---------- context tags per (ticker, date) and per date ----------
mac = pd.read_csv(MAC); mac['date'] = mac.date.astype(str)
MD = {ev: set(mac[mac.event == ev].date) for ev in ['FOMC', 'CPI', 'JOBS']}; anyM = MD['FOMC'] | MD['CPI'] | MD['JOBS']
eve = {DAYS[DI[d] - 1] for d in anyM if d in DI and DI[d] > 0}
ea = pd.read_csv(f'{CX}/earnings.csv'); ea['t'] = pd.to_datetime(ea['Earnings Date'], utc=True).dt.tz_convert(NY)
ea = ea[ea['Reported EPS'].notna() & (ea.t < pd.Timestamp('2026-11-20', tz=NY))].copy()
mm_ = ea.t.dt.hour * 60 + ea.t.dt.minute; ed = ea.t.dt.date.astype(str)
ea['react'] = [onday(d) if mn < 570 else nxt(d) if mn >= 960 else onday(d) for d, mn in zip(ed, mm_)]
sur = ea['Surprise(%)'].where(ea['Surprise(%)'].notna(), ea['Reported EPS'] - ea['EPS Estimate']); ea['ssign'] = np.sign(sur.fillna(0))
EAR = {}  # (ticker, date) -> tag dict
for r in ea.dropna(subset=['react']).itertuples():
    ri = DI.get(r.react)
    if ri is None: continue
    for off in range(-5, 6):
        j = ri + off
        if 0 <= j < len(DAYS): EAR.setdefault((r.ticker, DAYS[j]), []).append((off, r.ssign))
vx = pd.read_csv(f'{CX}/vix_daily.csv'); vx['Date'] = vx.Date.astype(str); vx = vx.set_index('Date')['^VIX'].dropna()
vprev = {d: vx[vx.index < d].iloc[-1] if (vx.index < d).any() else np.nan for d in DAYS}
vprev2 = {d: vx[vx.index < d].iloc[-2] if (vx.index < d).sum() >= 2 else np.nan for d in DAYS}
vfit = pd.Series([vprev[d] for d in DAYS if d < CUT]).dropna(); q1, q2 = vfit.quantile([1 / 3, 2 / 3]).values
spyd = spy.groupby('d').agg(o=('open', 'first'), c=('close', 'last')); sma = spyd.c.rolling(20).mean()
spyreg = {}
for k, d in enumerate(DAYS):
    if k < 26: spyreg[d] = 0; continue
    c0, s0, s5 = spyd.c.iat[k - 1], sma.iat[k - 1], sma.iat[k - 6]
    spyreg[d] = 1 if (c0 > s0 and s0 > s5) else -1 if (c0 < s0 and s0 < s5) else 0
SPYB = spy.set_index('end')[['open', 'close']]; SPYB['d'] = spy.set_index('end').d
from functools import lru_cache
SPYG = {d: g for d, g in SPYB.groupby('d')}
@lru_cache(maxsize=None)
def spy_at(t0):
    g = SPYG.get(t0.strftime('%Y-%m-%d'))
    if g is None: return np.nan, np.nan
    x = g[g.index <= t0]
    if len(x) < 2: return np.nan, np.nan
    path = np.r_[x.open.iat[0], x.close.values]; er = abs(path[-1] - path[0]) / max(np.abs(np.diff(path)).sum(), 1e-9)
    return er, np.sign(path[-1] - path[0])
news = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{CX}/news_*.csv.gz'))], ignore_index=True)
news['t'] = pd.to_datetime(news.created_at, utc=True).dt.tz_convert(NY); NEWS = {tk: g.t.sort_values().values for tk, g in news.groupby('ticker')}
NEWS0 = news.t.min().strftime('%Y-%m-%d'); print('news from', NEWS0, 'rows', len(news), flush=True)
def news_tags(tk, d, t0):
    if d < NEWS0: return {}
    arr = NEWS.get(tk, np.array([], 'datetime64[ns]')); i = DI[d]
    if i == 0: return {}
    pc = pd.Timestamp(f'{DAYS[i - 1]} 16:00', tz=NY); op = pd.Timestamp(f'{d} 09:30', tz=NY); dz = pd.Timestamp(f'{d} 00:00', tz=NY)
    a64 = lambda x: np.datetime64(x.tz_convert('UTC').tz_localize(None))
    cnt = lambda a, b: int(np.searchsorted(arr, a64(b)) - np.searchsorted(arr, a64(a))) if len(arr) else 0
    out = {'news_preopen': cnt(pc, op) >= 1, 'news_none': cnt(pc, t0) == 0}
    if i >= 20 and DAYS[i - 20] >= NEWS0:
        avg = davg(tk, i) if False else np.mean([cnt(pd.Timestamp(f'{DAYS[j]} 00:00', tz=NY), pd.Timestamp(f'{DAYS[j]} 23:59', tz=NY)) for j in range(i - 20, i)])
        out['news_heavy'] = cnt(dz, t0) >= max(2 * avg, 1)
    return out
TAGS = ['earn_react', 'earn_pre1_3', 'drift_with', 'drift_against', 'earn_none', 'fomc', 'cpi', 'jobs', 'macro_eve', 'macro_quiet',
        'news_preopen', 'news_heavy', 'news_none', 'vix_lo', 'vix_mid', 'vix_hi', 'vix_up5', 'vix_dn5', 'spy_uptrend', 'spy_downtrend',
        'trend_day', 'chop', 'with_spy', 'against_spy']
def tag_row(tk, d, side, t0):
    s = 1 if side == 'CALL' else -1; ev = EAR.get((tk, d), []); offs = [o for o, _ in ev]
    r = {k: False for k in TAGS}
    r['earn_react'] = 0 in offs; r['earn_pre1_3'] = any(-3 <= o <= -1 for o in offs); r['earn_none'] = len(ev) == 0
    dr = [ss for o, ss in ev if 1 <= o <= 5]
    if dr and 0 not in offs: r['drift_with'] = dr[0] * s > 0; r['drift_against'] = dr[0] * s < 0
    r['fomc'], r['cpi'], r['jobs'] = d in MD['FOMC'], d in MD['CPI'], d in MD['JOBS']; r['macro_eve'] = d in eve; r['macro_quiet'] = d not in anyM and d not in eve
    v, v2 = vprev.get(d, np.nan), vprev2.get(d, np.nan)
    r['vix_lo'], r['vix_mid'], r['vix_hi'] = v <= q1, q1 < v <= q2, v > q2
    if v2 == v2: r['vix_up5'], r['vix_dn5'] = v / v2 - 1 > 0.05, v / v2 - 1 < -0.05
    r['spy_uptrend'], r['spy_downtrend'] = spyreg.get(d) == 1, spyreg.get(d) == -1
    er, sd_ = spy_at(t0); r['trend_day'], r['chop'] = er >= 0.5, er < 0.3; r['with_spy'], r['against_spy'] = sd_ * s > 0, sd_ * s < 0
    r.update(news_tags(tk, d, t0)); return r
def sflip(dd):
    dd = np.asarray(dd); dd = dd[~np.isnan(dd)]
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(20000, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 20001

# ---------- (1) P1 on the 15-min screener signals ----------
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv'); sig = e[~e.variant.str.contains('control|ctl')].drop_duplicates(K).copy()
sig['end'] = pd.to_datetime(sig.decision_end, utc=True).dt.tz_convert(NY); sig['date'] = sig.date.astype(str)
sig = sig.merge(PB[['ticker', 'end', 'side', 'P1', 'P2']], on=['ticker', 'end', 'side'], how='inner'); sig['hour'] = sig.end.dt.hour
sig = sig.join(BASE, on=['date', 'side', 'hour'], rsuffix='_b'); sig = sig[sig.date.isin(DI)]
TG = pd.DataFrame([tag_row(a, b, c, d) for a, b, c, d in zip(sig.ticker, sig.date, sig.side, sig.end)], index=sig.index); sig = pd.concat([sig, TG], axis=1)
print('screener signals', len(sig), flush=True)
# secondary: 5-min squeeze fires x momentum
P5 = pd.read_pickle(f'{S}/g5/panel5.pkl')[['ticker', 'end', 'sq', 'mcol']].sort_values(['ticker', 'end'])
prev = P5.groupby('ticker').sq.shift(1); P5['fire'] = (P5.sq == 'green') & prev.notna() & (prev != 'green')
f5 = P5[P5.fire & P5.mcol.isin(['aqua', 'blue', 'red', 'yellow'])].copy(); f5['side'] = np.where(f5.mcol.isin(['aqua', 'blue']), 'CALL', 'PUT')
f5['end'] = pd.to_datetime(f5.end); f5['end'] = f5.end.dt.tz_convert(NY) if f5.end.dt.tz is not None else f5.end.dt.tz_localize(NY)
emf = f5.end.dt.hour * 60 + f5.end.dt.minute; f5 = f5[(emf >= 585) & (emf <= 900)]
f5 = f5.merge(PB[['ticker', 'end', 'side', 'P1', 'P2']], on=['ticker', 'end', 'side'], how='inner'); f5['date'] = f5.end.dt.date.astype(str); f5['hour'] = f5.end.dt.hour
f5 = f5[(f5.date >= '2024-03-01') & f5.date.isin(DI)].join(BASE, on=['date', 'side', 'hour'], rsuffix='_b')
TG5 = pd.DataFrame([tag_row(a, b, c, d) for a, b, c, d in zip(f5.ticker, f5.date, f5.side, f5.end)], index=f5.index); f5 = pd.concat([f5, TG5], axis=1)
print('5-min fires', len(f5), flush=True)
rows = []
for src, X in [('15m screener', sig), ('5m squeeze fire', f5)]:
    for tg in ['ALL'] + TAGS:
        x = X if tg == 'ALL' else X[X[tg].astype(bool)]
        for pk in ['P1', 'P2']:
            r = dict(metric=f'{pk} {src}', tag=tg, primary=(src == '15m screener' and pk == 'P1' and tg != 'ALL'))
            for part, pm in [('all', np.ones(len(x), bool)), ('fit', (x.date < CUT).values), ('chk', (x.date >= CUT).values)]:
                xx = x[pm]; dd = (xx[pk] - xx[f'{pk}_b']) * 100
                r[f'n_{part}'] = len(xx); r[f'days_{part}'] = xx.date.nunique(); r[f'abs_{part}'] = 100 * xx[pk].mean(); r[f'edge_{part}'] = dd.mean()
                r[f'p_{part}'] = sflip(dd.groupby(xx.date.values).mean().values) if part != 'fit' else np.nan
            for y in ['2024', '2025', '2026']:
                xx = x[x.date.str[:4] == y]; r[f'edge_{y}'] = ((xx[pk] - xx[f'{pk}_b']) * 100).mean()
            rows.append(r)
RD = pd.DataFrame(rows)

# ---------- (3) real option returns ----------
t = pd.read_csv(f'{S}/big/cell37_scenario_trades.csv', usecols=K + ['profile', 'symbol']); kk = list(map(tuple, t[K].values))
isS = np.array([x in set(map(tuple, e[~e.variant.str.contains('control|ctl')][K].values)) for x in kk])
isR = np.array([x in set(map(tuple, e[e.variant == 'control_random'][K].values)) for x in kk])
iv = pd.read_csv(f'{S}/dl/multi_iv_features.csv', usecols=K + ['profile', 'iv', 'rv20']).drop_duplicates(K + ['profile'])
t = t.merge(iv, on=K + ['profile'], how='left'); ivlt = (t.iv < t.rv20).values; t['date'] = t.date.astype(str)
de = pd.to_datetime(t.decision_end, utc=True).dt.tz_convert(NY); N = len(t); sg = np.where(t.side == 'CALL', 1, -1)
okd = t.date.isin(DI).values
TT = pd.DataFrame([tag_row(a, b, c, d) if o else {k: False for k in TAGS} for a, b, c, d, o in zip(t.ticker, t.date, t.side, de, okd)])
# IV-jump proxy (reported only): entry IV vs the ticker's median entry IV over its previous 20 trades
t['ivj'] = t.iv / t.sort_values('decision_end').groupby('ticker').iv.transform(lambda s: s.shift(1).rolling(20, min_periods=5).median())
TT['ivjump_hi(report)'] = (t.ivj > 1.15).values; TT['ivjump_lo(report)'] = (t.ivj < 0.90).values
ob = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/opt5_*.csv.gz'))], ignore_index=True)
ob['ts'] = pd.to_datetime(ob.timestamp, utc=True).dt.tz_convert(NY); ob = ob.sort_values(['symbol', 'ts']).drop_duplicates(['symbol', 'ts'])
by = {s_: g for s_, g in ob.groupby('symbol')}
O = np.full((N, L_), np.nan); H = O.copy(); Lo = O.copy(); C = O.copy(); TIME = np.zeros((N, L_), bool); SAME = TIME.copy()
for i in range(N):
    x = by.get(t.symbol.iat[i])
    if x is None: continue
    x = x[x.ts >= de.iat[i]]; mins = (x.ts.dt.hour * 60 + x.ts.dt.minute).values; x = x[(mins >= 570) & (mins < 960)]; mins = (x.ts.dt.hour * 60 + x.ts.dt.minute).values
    bd = np.busday_count(np.datetime64(de.iat[i].date()), x.ts.dt.date.values.astype('datetime64[D]')); cap = 2 if t.profile.iat[i] == 'A' else 7
    keep = (bd < cap) | ((bd == cap) & (mins <= 945)); x = x[keep]; bd = bd[keep]; mins = mins[keep]; n = min(len(x), L_)
    if n == 0: continue
    O[i, :n], H[i, :n], Lo[i, :n], C[i, :n] = x.open.values[:n], x.high.values[:n], x.low.values[:n], x.close.values[:n]
    TIME[i, :n] = (bd[:n] == cap) & (mins[:n] >= 945); SAME[i, :n] = (bd[:n] == 0) & (mins[:n] >= 945)
valid = ~np.isnan(O); nval = valid.sum(1); ar = np.arange(N); s0all = np.where(nval > 0, 0, -1)
def sim5(start, T=None, S_=None, act=None, tr=None, same_day=False):
    ok = start >= 0; s0 = np.where(ok, start, 0); e0 = O[ar, s0]
    acc = np.full(N, np.nan); done = ~ok | np.isnan(e0); peak = e0.copy(); ton = np.zeros(N, bool); last = nval - 1
    for j in range(L_):
        a = ~done & (j >= s0) & valid[:, j]
        if not a.any():
            if j > last.max(): break
            continue
        o, h, l, c = O[:, j], H[:, j], Lo[:, j], C[:, j]
        tx = a & (TIME[:, j] | (SAME[:, j] if same_day else False)) & (j > s0); acc[tx] = (o[tx] / e0[tx] - 1) * 100 - SL; done |= tx; a &= ~tx
        lvl = np.full(N, -np.inf)
        if S_ is not None: lvl = np.maximum(lvl, e0 * (1 - S_ / 100))
        if tr is not None: lvl = np.where(ton, np.maximum(lvl, peak * (1 - tr / 100)), lvl)
        sh = a & (l <= lvl); fill = np.minimum(np.where(j == s0, e0, o), lvl); acc[sh] = (fill[sh] / e0[sh] - 1) * 100 - SL; done |= sh; a &= ~sh
        if T is not None: th = a & (h >= e0 * (1 + (T + SL) / 100)); acc[th] = T; done |= th; a &= ~th
        peak = np.where(a, np.fmax(peak, h), peak)
        if act is not None: ton |= a & (h >= e0 * (1 + act / 100))
        eop = a & (j == last); acc[eop] = (c[eop] / e0[eop] - 1) * 100 - SL; done |= eop
    return acc
EX = {'T15/S18': dict(T=15, S_=18), 'trail a10/t15/S15': dict(act=10, tr=15, S_=15), 'noT/S25': dict(S_=25), 'sameday/S15': dict(S_=15, same_day=True)}
dates = t.date.values; di = pd.factorize(dates)[0]; nd = di.max() + 1; sdk = di * 2 + (sg > 0); fit = dates < CUT
orow = []
for exn, kw in EX.items():
    raw = sim5(s0all, **kw); r10 = raw - 7.5; r5 = raw - 2.5
    for grp, gm in [('all', np.ones(N, bool)), ('IV<HV', ivlt)]:
        for tg in ['ALL'] + list(TT.columns):
            tm = np.ones(N, bool) if tg == 'ALL' else TT[tg].values.astype(bool)
            ok = ~np.isnan(raw) & gm & tm & okd
            r = dict(metric=f'option {exn} {grp}', tag=tg, primary=(exn == 'T15/S18' and grp == 'IV<HV' and tg != 'ALL' and 'report' not in tg))
            for part, pm in [('all', np.ones(N, bool)), ('fit', fit), ('chk', ~fit)]:
                mS = ok & isS & pm; mR = ok & isR & pm
                r[f'n_{part}'] = int(mS.sum()); r[f'days_{part}'] = len(set(dates[mS])); r[f'avg10_{part}'] = r10[mS].mean(); r[f'avg5_{part}'] = r5[mS].mean()
                r[f'ctrl10_{part}'] = r10[mR].mean(); r[f'win5_{part}'] = 100 * (r5[mS] > 0).mean() if mS.any() else np.nan
                if part != 'fit':
                    r0 = np.nan_to_num(r10)
                    cs = np.bincount(sdk, weights=r0 * mR, minlength=nd * 2); cn = np.bincount(sdk, weights=mR.astype(float), minlength=nd * 2)
                    vs = np.bincount(sdk, weights=r0 * mS, minlength=nd * 2); vn = np.bincount(sdk, weights=mS.astype(float), minlength=nd * 2)
                    okc = (vn > 0) & (cn > 0); diff = np.zeros(nd * 2); diff[okc] = (vs[okc] / vn[okc] - cs[okc] / cn[okc]) * vn[okc]
                    dsum = diff.reshape(-1, 2).sum(1); dn = (vn * okc).reshape(-1, 2).sum(1); dd = dsum[dn > 0] / dn[dn > 0]
                    r[f'vs_ctrl_{part}'] = dd.mean() if len(dd) else np.nan; r[f'p_ctrl_{part}'] = sflip(dd)
                    r[f'p_profit_{part}'] = sflip(pd.Series(r10[mS]).groupby(dates[mS]).mean().values) if mS.any() else np.nan
                    r[f'p_profit5_{part}'] = sflip(pd.Series(r5[mS]).groupby(dates[mS]).mean().values) if mS.any() else np.nan
            orow.append(r)
    print('exit', exn, flush=True)
RO = pd.DataFrame(orow)

# ---------- BH over the whole primary family ----------
pd_ = RD[RD.primary]; po = RO[RO.primary]
pv = np.concatenate([pd_.p_chk.fillna(1).values, np.maximum(po.p_profit_chk.fillna(1).values, po.p_ctrl_chk.fillna(1).values)])
o = np.argsort(pv); q = np.empty(len(pv)); q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; q = np.minimum(q, 1)
RD.loc[RD.primary, 'q_bh'] = q[:len(pd_)]; RO.loc[RO.primary, 'q_bh'] = q[len(pd_):]
RD['passes'] = RD.primary & (RD.edge_fit > 0) & (RD.edge_chk > 0) & (RD.n_chk >= 100) & (RD.days_chk >= 30) & (RD.q_bh < 0.10)
RO['passes'] = RO.primary & (RO.avg10_fit > 0) & (RO.avg10_chk > 0) & (RO.avg5_fit > 0) & (RO.avg5_chk > 0) & (RO.n_chk >= 100) & (RO.days_chk >= 30) & (RO.vs_ctrl_chk > 0) & (RO.q_bh < 0.10)
RD.to_csv(f'{OUT}/context_direction.csv', index=False); RO.to_csv(f'{OUT}/context_options.csv', index=False)
pd.set_option('display.width', 260); pd.set_option('display.max_rows', 500)
print('family size', len(pv), 'passes', int(RD.passes.sum() + RO.passes.sum()))
print(RD[['metric', 'tag', 'n_all', 'abs_all', 'edge_all', 'edge_fit', 'edge_chk', 'n_chk', 'days_chk', 'p_chk', 'q_bh', 'passes', 'edge_2024', 'edge_2025', 'edge_2026']].round(2).to_string(index=False))
print(RO[['metric', 'tag', 'n_all', 'win5_all', 'avg5_all', 'avg10_all', 'ctrl10_all', 'avg10_fit', 'avg10_chk', 'n_chk', 'days_chk', 'vs_ctrl_chk', 'q_bh', 'passes']].round(2).to_string(index=False))
