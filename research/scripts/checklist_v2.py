"""CHECKLIST v2 (pre-registered 2026-11-23 PT): user's edited direction checklist vs the live one, on stock direction (P1 / P2).
Usage: python -I checklist_v2.py <bars_5min_dir> <repo_root> <out_dir>"""
import sys, glob, numpy as np, pandas as pd
B5, REPO, OUT = sys.argv[1:4]
sys.path.insert(0, REPO)
import tester.core as core
def fast_wma(s, n):
    n = int(n); w = np.arange(1, n + 1, dtype=float); v = s.values.astype(float); out = np.full(len(v), np.nan)
    if len(v) >= n: out[n - 1:] = np.convolve(v, w[::-1], mode='valid') / w.sum()
    return pd.Series(out, index=s.index)
core.wma = fast_wma
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(2311); FAR = pd.Timestamp('2030-01-01', tz=NY)
SEC = pd.read_csv(f'{REPO}/data/sectors.csv').set_index('ticker').sector.to_dict()
st = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/stock5_*.csv.gz'))], ignore_index=True)
st['ts'] = pd.to_datetime(st.timestamp, utc=True).dt.tz_convert(NY)
_spy = st[st.ticker == 'SPY'].sort_values('ts').drop_duplicates('ts'); _spy = _spy[(_spy.ts.dt.hour * 60 + _spy.ts.dt.minute >= 570) & (_spy.ts.dt.hour * 60 + _spy.ts.dt.minute < 960)]
SPYR = pd.DataFrame({'end': _spy.ts + pd.Timedelta(minutes=5), 'spy_ret': (_spy.close / _spy.groupby(_spy.ts.dt.date).open.transform('first') - 1).values * 100}).sort_values('end')
st = st[~st.ticker.isin(['SPY', 'QQQ'])].sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts'])
m = st.ts.dt.hour * 60 + st.ts.dt.minute; st = st[(m >= 570) & (m < 960)].copy(); st['end'] = st.ts + pd.Timedelta(minutes=5); st['d'] = st.ts.dt.date
agg = {'Open': 'first', 'High': 'max', 'Low': 'min', 'Close': 'last', 'Volume': 'sum'}

# ---------- 15-min panels with 1H context (as tester/core.build_panel, plus the 1H momentum colour) ----------
fr_ = []; PB = []
for tk, g in st.groupby('ticker'):
    d5 = g.set_index('ts')[['open', 'high', 'low', 'close', 'volume']].rename(columns=str.capitalize)
    d15 = d5.resample('15min').agg(agg).dropna(subset=['Close']); d15 = d15[d15.index.hour * 60 + d15.index.minute >= 570]
    day, atr_s, sma_s = core.daily_from_15m(d15)
    a = core.build_tf(d15, 15, FAR); b = core.build_tf(core.to_1h(d15), 60, FAR)
    if a is None or b is None: continue
    b = b[['end', 'rib', 'pxv', 'mom', 'mcol']].rename(columns={'rib': 'rib_1h', 'pxv': 'pxv_1h', 'mom': 'mom_1h', 'mcol': 'mcol_1h'})
    x = pd.merge_asof(a.sort_values('end'), b.sort_values('end'), on='end', direction='backward')
    a5 = core.build_tf(d5, 5, FAR)
    if a5 is None: continue
    tp5 = (d5.High + d5.Low + d5.Close) / 3; dd5 = d5.index.date
    vw5 = pd.DataFrame({'end': d5.index + pd.Timedelta(minutes=5), 'vwap5': ((tp5 * d5.Volume).groupby(dd5).cumsum() / d5.Volume.groupby(dd5).cumsum().clip(lower=1)).values})
    x = pd.merge_asof(x.sort_values('end'), vw5.sort_values('end'), on='end', direction='backward')
    x = pd.merge_asof(x, a5[['end', 'sq', 'fired', 'tight', 'rib']].rename(columns={'sq': 'sq5', 'fired': 'fired5', 'tight': 'tight5', 'rib': 'rib5'}).sort_values('end'), on='end', direction='backward')
    x = pd.merge_asof(x.sort_values('end'), SPYR, on='end', direction='backward')
    x['ticker'] = tk; x['date'] = x.end.dt.normalize(); gg = x.groupby('date')
    x['ret_open'] = (x.close / gg.open.transform('first') - 1) * 100
    x['prev_close'] = x.date.map(gg.close.last().shift(1)); x['atr'] = x.date.map(atr_s); x['sma20'] = x.date.map(sma_s)
    x['gap_atr'] = ((gg.open.transform('first') / x.prev_close - 1) * 100).abs() / x.atr; x['mins'] = x.end.dt.hour * 60 + x.end.dt.minute
    fr_.append(x)
    # P1 / P2 on 5-min bars (same frozen definition as context_test.py)
    H, L, C = g.high.values, g.low.values, g.close.values; n = len(C); di = pd.factorize(g.d.values)[0]; nd = di.max() + 1
    last = pd.Series(np.arange(n)).groupby(di).max().values; lim2 = np.where(di + 1 < nd, last[np.minimum(di + 1, nd - 1)], -1)
    for sgn, nm in [(1, 'CALL'), (-1, 'PUT')]:
        jf1 = np.full(n, 9999); ja1 = jf1.copy(); jf2 = jf1.copy(); ja2 = jf1.copy()
        for k in range(1, 200):
            idx = np.minimum(np.arange(n) + k, n - 1); ok = (np.arange(n) + k) < n
            same = ok & (di[idx] == di) & (k <= 48); in2 = ok & (idx <= lim2) & (lim2 >= 0)
            u1 = H[idx] >= C * 1.015; d1 = L[idx] <= C * 0.985; u2 = H[idx] >= C * 1.02; d2 = L[idx] <= C * 0.98
            f1, a1 = (u1, d1) if sgn > 0 else (d1, u1); f2, a2 = (u2, d2) if sgn > 0 else (d2, u2)
            jf1 = np.where(same & f1 & (jf1 == 9999), k, jf1); ja1 = np.where(same & a1 & (ja1 == 9999), k, ja1)
            jf2 = np.where(in2 & f2 & (jf2 == 9999), k, jf2); ja2 = np.where(in2 & a2 & (ja2 == 9999), k, ja2)
        PB.append(pd.DataFrame({'ticker': tk, 'end': g.end.values, 'side': nm, 'P1': (jf1 < ja1).astype(float) - (ja1 < jf1).astype(float),
                                'R1': (jf1 < ja1).astype(float), 'W1': (ja1 < jf1).astype(float),
                                'P2': np.where(lim2 >= 0, (jf2 < ja2).astype(float) - (ja2 < jf2).astype(float), np.nan)}))
    print(tk, flush=True)
X = pd.concat(fr_, ignore_index=True); X = X[X.atr.notna() & X.sma20.notna() & (X.end.dt.date.astype(str) >= '2024-03-01')].copy()
PB = pd.concat(PB, ignore_index=True); PB['end'] = pd.to_datetime(PB.end, utc=True).dt.tz_convert(NY)
PB['date'] = PB.end.dt.date.astype(str); PB['hour'] = PB.end.dt.hour; em = PB.end.dt.hour * 60 + PB.end.dt.minute
BASE = PB[(em >= 585) & (em <= 900)].groupby(['date', 'side', 'hour'])[['P1', 'P2']].mean()

# ---------- checklists ----------
FR = {'15m': (X.sq.isin(['orange', 'red']) | ((X.fired <= core.FIRE_WINDOW) & (X.tight >= core.MIN_TIGHT_BARS))).astype(int),
      '5m': (X.sq5.isin(['orange', 'red']) | ((X.fired5 <= 4) & (X.tight5 >= 4))).astype(int),          # same bar counts on 5-min bars (20 min)
      '5m-1h': (X.sq5.isin(['orange', 'red']) | ((X.fired5 <= 12) & (X.tight5 >= 12))).astype(int)}    # same clock time as the 15-min rule (1 h)
k = {}
k['c1'], k['p1'] = (X.rib_1h == 'lime').astype(int), (X.rib_1h == 'red').astype(int)
k['c2'], k['p2'] = (X.pxv_1h == 'above').astype(int), (X.pxv_1h == 'below').astype(int)
k['c3'], k['p3'] = (X.mom_1h > 0).astype(int), (X.mom_1h < 0).astype(int)
k['c2n'], k['p2n'] = X.pxv_1h.isin(['above', 'inside']).astype(int), X.pxv_1h.isin(['below', 'inside']).astype(int)
k['c3n'], k['p3n'] = (X.mcol_1h == 'yellow').astype(int), (X.mcol_1h == 'blue').astype(int)
k['c4f'], k['p4f'] = (X.rib5 == 'lime').astype(int), (X.rib5 == 'red').astype(int)
k['c4v'], k['p4v'] = (X.close > X.vwap5).astype(int), (X.close < X.vwap5).astype(int)
k['c4r'], k['p4r'] = (X.ret_open > X.spy_ret).astype(int), (X.ret_open < X.spy_ret).astype(int)
k['c4x'], k['p4x'] = (X.ret_open < 0.5 * X.atr).astype(int), (X.ret_open > -0.5 * X.atr).astype(int)
k['c4'], k['p4'] = (X.rib == 'lime').astype(int), (X.rib == 'red').astype(int)
k['c5'], k['p5'] = (X.mcol == 'aqua').astype(int), (X.mcol == 'red').astype(int)
V2 = ['2n', '3n', '4', '5']; V3 = ['2n', '3n', '4f', '5']; OLDK = ['1', '2', '3', '4', '5']
MODE = sys.argv[4] if len(sys.argv) > 4 else 'v2'
VAR = {'OLD (live, >=5 of 6)': (OLDK, 5, 6, '15m'), 'V2 >=4 of 5': (V2, 4, 5, '5m'), 'V2 =5 of 5': (V2, 5, 5, '5m'),
       'V2 >=4 of 5, 5m squeeze 1h counts': (V2, 4, 5, '5m-1h'), 'V2 >=4 of 5, 15m squeeze': (V2, 4, 5, '15m'),
       'only remove (1), >=4 of 5': (['2', '3', '4', '5'], 4, 5, '15m'), 'only replace (2), >=5 of 6': (['1', '2n', '3', '4', '5'], 5, 6, '15m'),
       'only replace (3), >=5 of 6': (['1', '2', '3n', '4', '5'], 5, 6, '15m'), 'only step 6 on 5m, >=5 of 6': (OLDK, 5, 6, '5m')}
PRIM = {'V2 >=4 of 5', 'V2 =5 of 5'}
GAPT = {}
if MODE == 'gap':
    VAR = {f'V2 gap <= {g}': (V2, 4, 5, '5m') for g in ['1.0 (current)', '1.5', '2.0', '3.0', 'none']}
    GAPT = {k: (9e9 if 'none' in k else float(k.split('<= ')[1].split(' ')[0])) for k in VAR}
    PRIM = {k for k in VAR if 'current' not in k}
if MODE == 'v3':
    VAR = {'OLD (live, >=5 of 6)': (OLDK, 5, 6, '15m'), 'V2 >=4 of 5 (ref)': (V2, 4, 5, '5m'), 'V3 >=4 of 5': (V3, 4, 5, '5m'), 'V3 =5 of 5': (V3, 5, 5, '5m')}
    PRIM = {'V3 >=4 of 5', 'V3 =5 of 5'}
if MODE == 'v4':
    V4 = ['2n', '3n', '4v', '5']
    VAR = {'OLD (live, >=5 of 6)': (OLDK, 5, 6, '15m'), 'V2 >=4 of 5 (ref)': (V2, 4, 5, '5m'), 'V4 >=4 of 5': (V4, 4, 5, '5m'), 'V4 =5 of 5': (V4, 5, 5, '5m'),
           'V4 step 3 x2 (>=5 of 6)': (['2n', '3n*2', '4v', '5'], 5, 6, '5m')}
    PRIM = {'V4 >=4 of 5', 'V4 =5 of 5'}
if MODE == 'v56':
    V5 = ['2n', '3n', '4r', '5']; V6 = ['2n', '3n', '4x', '5']
    VAR = {'OLD (live, >=5 of 6)': (OLDK, 5, 6, '15m'), 'V2 >=4 of 5 (ref)': (V2, 4, 5, '5m'),
           'V5 rel. strength >=4 of 5': (V5, 4, 5, '5m'), 'V5 rel. strength =5 of 5': (V5, 5, 5, '5m'),
           'V6 not extended >=4 of 5': (V6, 4, 5, '5m'), 'V6 not extended =5 of 5': (V6, 5, 5, '5m')}
    PRIM = {'V5 rel. strength >=4 of 5', 'V5 rel. strength =5 of 5', 'V6 not extended >=4 of 5', 'V6 not extended =5 of 5'}
if MODE == 'w':
    VAR = {'V2 >=4 of 5 (ref)': (V2, 4, 5, '5m')}
    for st_, q in [(2, '2n'), (3, '3n'), (4, '4'), (5, '5')]:
        VAR[f'double step {st_}'] = ([x + '*2' if x == q else x for x in V2], 5, 6, '5m')
    VAR['double step 6'] = (V2, 5, 6, '5m*2')
    for st_, q in [(2, '2n'), (3, '3n'), (4, '4'), (5, '5')]:
        VAR[f'without step {st_} (>=3 of 4)'] = ([x for x in V2 if x != q], 3, 4, '5m')
    VAR['without step 6 (>=3 of 4)'] = (V2, 3, 4, None)
    PRIM = {f'double step {i}' for i in range(2, 7)}
comp = X.sq.map({'orange': 25, 'red': 20, 'black': 10}).fillna(0).values
real = X.fired.notna() & (X.tight >= core.MIN_TIGHT_BARS); fw = core.FIRE_WINDOW
fire = np.where(~real, 0, np.where(X.fired <= fw // 2, 25, np.where(X.fired <= fw, 20, np.where(X.fired <= 2 * fw, 10, 0))))
atr_rank = X.groupby('ticker').atr.median().rank(pct=True)
def sflip(dd):
    dd = np.asarray(dd, float); dd = dd[~np.isnan(dd)]
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(20000, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 20001

if MODE == 'entries':
    EARN = sys.argv[5]
    fr5 = FR['5m']; c2 = sum(k['c' + q] for q in V2) + fr5; p2 = sum(k['p' + q] for q in V2) + fr5
    dirn_ = np.where(c2 > p2, 1, -1); e_ = dirn_ * (X.close / X.sma20 - 1) * 100
    ext_ = np.where(e_.isna(), 0, np.where(e_ <= X.atr, 15, np.where(e_ <= 2 * X.atr, 8, 0))); mv_ = X.mcol.values == np.where(dirn_ == 1, 'aqua', 'red')
    Z0 = X[['ticker', 'end', 'date', 'mins', 'gap_atr', 'ret_open', 'atr', 'sq']].copy()
    Z0['c2'], Z0['p2'] = c2.values, p2.values
    Z0['setup_side'] = np.where((c2 >= 4) & (c2 > p2), 'CALL', np.where((p2 >= 4) & (p2 > c2), 'PUT', None))
    Z0['chk'] = np.maximum(c2, p2).values
    Z0['opp'] = np.column_stack([Z0.chk / 5, np.maximum(comp, fire) / 25, mv_.astype(float), ext_ / 15, X.ticker.map(atr_rank).fillna(0.5).values]) @ core.CUR_W
    Z0['dstr'] = Z0.date.dt.strftime('%Y-%m-%d') if hasattr(Z0.date, 'dt') else Z0.date.astype(str)
    def top5(cand, sortcols, asc):
        keep = []
        for dte, gd in cand.sort_values(sortcols, ascending=asc).groupby('dstr'):
            cnt, n_ = {}, 0
            for idx, tk in zip(gd.index, gd.ticker):
                s_ = SEC.get(tk, tk); s_ = tk if (not isinstance(s_, str) or s_ in ('', 'Unknown')) else s_
                if cnt.get(s_, 0) >= 2: continue
                cnt[s_] = cnt.get(s_, 0) + 1; n_ += 1; keep.append(idx)
                if n_ == 5: break
        return cand.loc[keep]
    base = Z0[(Z0.gap_atr <= 1.0)]
    S = {}
    s7 = base[(base.mins == 600) & base.setup_side.notna()]
    S['REF v2 07:00 top 5'] = top5(s7, ['chk', 'opp'], [False, False]).assign(side=lambda d: d.setup_side)
    s645 = base[(base.mins == 585) & base.setup_side.notna()]
    S['E1 06:45 scan'] = top5(s645, ['chk', 'opp'], [False, False]).assign(side=lambda d: d.setup_side)
    # E2: previous session's last bar -> today's first 5-min bar
    days = np.array(sorted(Z0.dstr.unique())); nxt = dict(zip(days[:-1], days[1:]))
    sl = Z0[(Z0.mins == 960) & Z0.setup_side.notna()].copy(); sl = top5(sl, ['chk', 'opp'], [False, False])
    sl['dnext'] = sl.dstr.map(nxt); sl = sl.dropna(subset=['dnext'])
    e2 = pd.DataFrame({'ticker': sl.ticker.values, 'side': sl.setup_side.values,
                       'end': pd.to_datetime(sl.dnext + ' 09:35').dt.tz_localize(NY), 'ret_open': 0.0})
    S['E2 overnight scan'] = e2
    q7 = base[(base.mins == 600) & base.setup_side.notna()]
    S['E3 coiled and quiet'] = top5(q7[(q7.ret_open.abs() < 0.25 * q7.atr) & q7.sq.isin(['orange', 'red'])], ['chk', 'opp'], [False, False]).assign(side=lambda d: d.setup_side)
    S['E4 not moved'] = top5(q7[q7.ret_open.abs() < 0.5 * q7.atr], ['chk', 'opp'], [False, False]).assign(side=lambda d: d.setup_side)
    # E5 earnings drift
    ea = pd.read_csv(EARN); ea['t'] = pd.to_datetime(ea['Earnings Date'], utc=True).dt.tz_convert(NY); ea = ea[ea['Reported EPS'].notna()].copy()
    mn = ea.t.dt.hour * 60 + ea.t.dt.minute; ed = ea.t.dt.date.astype(str); DI_ = {d: i for i, d in enumerate(days)}
    def onday(d):
        k_ = np.searchsorted(days, d); return days[k_] if k_ < len(days) else None
    def nextd(d):
        k_ = np.searchsorted(days, d, side='right'); return days[k_] if k_ < len(days) else None
    ea['react'] = [nextd(d) if m_ >= 960 else onday(d) for d, m_ in zip(ed, mn)]
    sur = ea['Surprise(%)'].where(ea['Surprise(%)'].notna(), ea['Reported EPS'] - ea['EPS Estimate']); ea['ss'] = np.sign(sur.fillna(0))
    drift = []
    for r in ea.dropna(subset=['react']).itertuples():
        ri = DI_.get(r.react)
        if ri is None or r.ss == 0: continue
        for off in range(1, 6):
            if ri + off < len(days): drift.append((r.ticker, days[ri + off], 'CALL' if r.ss > 0 else 'PUT'))
    D5 = pd.DataFrame(drift, columns=['ticker', 'dstr', 'side']).drop_duplicates(['ticker', 'dstr'])
    a7 = base[base.mins == 600][['ticker', 'dstr', 'end', 'c2', 'p2', 'ret_open']]
    e5 = D5.merge(a7, on=['ticker', 'dstr'], how='inner'); S['E5 earnings drift'] = e5
    S['E5b earnings drift + v2 >= 3'] = e5[np.where(e5.side == 'CALL', e5.c2, e5.p2) >= 3]
    # E6 sector relative strength
    a6 = base[base.mins == 600].copy(); a6['sec'] = a6.ticker.map(SEC).fillna('?')
    g6 = a6.groupby(['dstr', 'sec']).ret_open; a6['sec_n'] = g6.transform('count'); a6['sec_sum'] = g6.transform('sum')
    a6['bench'] = np.where(a6.sec_n >= 3, (a6.sec_sum - a6.ret_open) / (a6.sec_n - 1).clip(lower=1), X.loc[a6.index, 'spy_ret'].values)
    a6['rs'] = a6.ret_open - a6.bench; a6['side'] = np.where(a6.rs > 0, 'CALL', 'PUT'); a6['absrs'] = a6.rs.abs()
    a6 = a6[np.where(a6.side == 'CALL', a6.c2, a6.p2) >= 3]
    S['E6 sector relative strength'] = top5(a6, ['absrs'], [False])
    rowsE = []
    for nm, Z in S.items():
        Z = Z[['ticker', 'end', 'side', 'ret_open']].copy(); Z['late'] = np.where(Z.side == 'CALL', 1, -1) * Z.ret_open
        Z = Z.merge(PB, on=['ticker', 'end', 'side'], how='inner').join(BASE, on=['date', 'side', 'hour'], rsuffix='_b')
        for pk in ['P1', 'P2']:
            r = dict(entry=nm, score=pk, primary=not nm.startswith('REF'), lateness_med=Z.late.median(), calls_pct=100 * (Z.side == 'CALL').mean())
            for part, pm_ in [('all', np.ones(len(Z), bool)), ('fit', (Z.date < CUT).values), ('chk', (Z.date >= CUT).values)]:
                zz = Z[pm_ & Z[pk].notna().values]; dd = (zz[pk] - zz[f'{pk}_b']) * 100
                r[f'n_{part}'] = len(zz); r[f'days_{part}'] = zz.date.nunique(); r[f'edge_{part}'] = dd.mean()
                if pk == 'P1': r[f'right_{part}'] = 100 * zz.R1.mean(); r[f'wrong_{part}'] = 100 * zz.W1.mean()
                if part != 'fit': r[f'p_{part}'] = sflip(dd.groupby(zz.date.values).mean().values)
            for y in ['2024', '2025', '2026']:
                zz = Z[(Z.date.str[:4] == y) & Z[pk].notna()]; r[f'edge_{y}'] = ((zz[pk] - zz[f'{pk}_b']) * 100).mean()
            rowsE.append(r)
        print('entry', nm, len(Z), flush=True)
    R = pd.DataFrame(rowsE); pm = R.primary.values; pv = R.loc[pm, 'p_chk'].fillna(1).values; o = np.argsort(pv); q = np.empty(len(pv))
    q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; R.loc[pm, 'q_bh'] = np.minimum(q, 1)
    R['passes'] = pm & (R.edge_fit > 0) & (R.edge_chk > 0) & (R.n_chk >= 100) & (R.days_chk >= 30) & (R.q_bh < 0.10)
    R.to_csv(f'{OUT}/checklist_entries.csv', index=False); pd.set_option('display.width', 260)
    print(R[['entry', 'score', 'n_all', 'days_all', 'lateness_med', 'right_all', 'wrong_all', 'edge_all', 'edge_fit', 'edge_chk', 'n_chk', 'days_chk', 'p_chk', 'q_bh', 'passes', 'edge_2024', 'edge_2025', 'edge_2026']].round(2).to_string(index=False))
    sys.exit(0)
rows = []; picks_all = []
for vn, (ks, thr, nck, frk) in VAR.items():
    wq = lambda q: (q.split('*')[0], int(q.split('*')[1]) if '*' in q else 1)
    if frk is None: fr = 0 * FR['5m']
    else: fk, fw6 = wq(frk); fr = FR[fk] * fw6
    c = sum(wq(q)[1] * k['c' + wq(q)[0]] for q in ks) + fr; p = sum(wq(q)[1] * k['p' + wq(q)[0]] for q in ks) + fr
    call, put = (c >= thr) & (c > p), (p >= thr) & (p > c)
    Y = X.assign(side=np.where(call, 'CALL', np.where(put, 'PUT', None)), chk=np.where(call, c, p))
    dirn = np.where(call, 1, -1); e = dirn * (X.close / X.sma20 - 1) * 100
    ext = np.where(e.isna(), 0, np.where(e <= X.atr, 15, np.where(e <= 2 * X.atr, 8, 0))); mv = X.mcol.values == np.where(dirn == 1, 'aqua', 'red')
    Y['opp'] = np.column_stack([Y.chk / nck, np.maximum(comp, fire) / 25, mv.astype(float), ext / 15, X.ticker.map(atr_rank).fillna(0.5).values]) @ core.CUR_W
    Y = Y[Y.side.notna() & (Y.gap_atr <= GAPT.get(vn, 1.0))]
    # TOP5 at the 07:00 PT bar (end 10:00 ET)
    t5 = Y[Y.mins == 600].sort_values(['date', 'chk', 'opp', 'ticker'], ascending=[True, False, False, True]); keep = []
    for dte, gd in t5.groupby('date'):
        cnt = {}
        for idx, tk in zip(gd.index, gd.ticker):
            s_ = SEC.get(tk, tk); s_ = tk if (not isinstance(s_, str) or s_ in ('', 'Unknown')) else s_
            if cnt.get(s_, 0) >= 2: continue
            cnt[s_] = cnt.get(s_, 0) + 1; keep.append(idx)
            if len(keep) and sum(cnt.values()) == 5: break
    T5 = Y.loc[keep]
    if MODE == 'w' and vn.startswith('V2'):
        cs = T5.side.values == 'CALL'; miss = {}
        for st_, q in [(2, '2n'), (3, '3n'), (4, '4'), (5, '5')]: miss[st_] = np.where(cs, k['c' + q].loc[T5.index], k['p' + q].loc[T5.index]) == 0
        miss[6] = FR['5m'].loc[T5.index].values == 0
        MS = T5[['ticker', 'end', 'side']].copy(); MS['missing'] = 'none (5 of 5)'
        for st_, mm_ in miss.items(): MS.loc[mm_, 'missing'] = f'step {st_}'
    AL = Y[(Y.mins >= 600) & (Y.mins <= 780)].sort_values('end').drop_duplicates(['ticker', 'date', 'side'])
    for sel, Z in [('TOP5', T5), ('ALL', AL)]:
        Z = Z[['ticker', 'end', 'side']].merge(PB, on=['ticker', 'end', 'side'], how='inner').join(BASE, on=['date', 'side', 'hour'], rsuffix='_b')
        picks_all.append(Z.assign(variant=vn, sel=sel))
        for pk in ['P1', 'P2']:
            r = dict(variant=vn, selection=sel, score=pk, primary=vn in PRIM, calls_pct=100 * (Z.side == 'CALL').mean())
            for part, pm in [('all', np.ones(len(Z), bool)), ('fit', (Z.date < CUT).values), ('chk', (Z.date >= CUT).values)]:
                zz = Z[pm & Z[pk].notna().values]; dd = (zz[pk] - zz[f'{pk}_b']) * 100
                r[f'n_{part}'] = len(zz); r[f'days_{part}'] = zz.date.nunique(); r[f'edge_{part}'] = dd.mean()
                if pk == 'P1': r[f'right_{part}'] = 100 * zz.R1.mean(); r[f'wrong_{part}'] = 100 * zz.W1.mean()
                if part != 'fit': r[f'p_{part}'] = sflip(dd.groupby(zz.date.values).mean().values)
            for y in ['2024', '2025', '2026']:
                zz = Z[(Z.date.str[:4] == y) & Z[pk].notna()]; r[f'edge_{y}'] = ((zz[pk] - zz[f'{pk}_b']) * 100).mean()
            rows.append(r)
    print('variant', vn, 'top5', len(T5), 'all', len(AL), flush=True)
R = pd.DataFrame(rows); pm = R.primary.values; pv = R.loc[pm, 'p_chk'].fillna(1).values; o = np.argsort(pv); q = np.empty(len(pv))
q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; R.loc[pm, 'q_bh'] = np.minimum(q, 1)
R['passes'] = pm & (R.edge_fit > 0) & (R.edge_chk > 0) & (R.n_chk >= 100) & (R.days_chk >= 30) & (R.q_bh < 0.10)
if MODE == 'w':
    Z = MS.merge(PB, on=['ticker', 'end', 'side'], how='inner').join(BASE, on=['date', 'side', 'hour'], rsuffix='_b')
    MT = Z.groupby('missing').apply(lambda z: pd.Series({'n': len(z), 'right1': 100 * z.R1.mean(), 'wrong1': 100 * z.W1.mean(), 'P1_edge': ((z.P1 - z.P1_b) * 100).mean(),
        'P1_edge_fit': ((z.P1 - z.P1_b) * 100)[z.date < CUT].mean(), 'P1_edge_chk': ((z.P1 - z.P1_b) * 100)[z.date >= CUT].mean(), 'P2_edge': ((z.P2 - z.P2_b) * 100).mean()}))
    MT.to_csv(f'{OUT}/checklist_w_missing.csv'); print(MT.round(2).to_string())
R.to_csv(f'{OUT}/checklist_{MODE}.csv', index=False); pd.concat(picks_all).to_csv(f'{OUT}/checklist_{MODE}_picks.csv.gz', index=False)
pd.set_option('display.width', 260)
print(R[['variant', 'selection', 'score', 'calls_pct', 'n_all', 'days_all', 'right_all', 'wrong_all', 'edge_all', 'edge_fit', 'edge_chk', 'n_chk', 'days_chk', 'p_chk', 'q_bh', 'passes',
         'edge_2024', 'edge_2025', 'edge_2026']].round(2).to_string(index=False))
