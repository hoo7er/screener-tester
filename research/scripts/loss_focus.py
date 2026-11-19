"""LOSS-FOCUS test (pre-registered 2026-11-20 01:20 PT): what makes the average loss big, and which loss rules shrink it.
Usage: python -I loss_focus.py <scratch_dir> <bars_5min_dir> <delta_5min_dir> <mtf_feat.pkl> <out_dir>"""
import sys, glob, numpy as np, pandas as pd
S, B5, D5, FTP, OUT = sys.argv[1:6]
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(120); L_ = 700; SL = 2.5
K = ['date', 'ticker', 'side', 'decision_end']
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv')
sS = set(map(tuple, e[~e.variant.str.contains('control|ctl')][K].values)); sR = set(map(tuple, e[e.variant == 'control_random'][K].values))
iv = pd.read_csv(f'{S}/dl/multi_iv_features.csv', usecols=K + ['profile', 'iv', 'rv20']).drop_duplicates(K + ['profile'])
a = pd.read_csv(f'{S}/big/cell37_scenario_trades.csv', usecols=K + ['profile', 'symbol']); a['con'] = 'ATM'
d = pd.read_csv(f'{D5}/delta_contracts.csv'); d['decision_end'] = pd.to_datetime(d.decision_end, utc=True).dt.tz_convert('UTC').dt.strftime('%Y-%m-%d %H:%M:%S+00:00')
a['decision_end'] = pd.to_datetime(a.decision_end, utc=True).dt.strftime('%Y-%m-%d %H:%M:%S+00:00')
iv['decision_end'] = pd.to_datetime(iv.decision_end, utc=True).dt.strftime('%Y-%m-%d %H:%M:%S+00:00')
for x in (e,): x['decision_end'] = pd.to_datetime(x.decision_end, utc=True).dt.strftime('%Y-%m-%d %H:%M:%S+00:00')
sS = set(map(tuple, e[~e.variant.str.contains('control|ctl')][K].values)); sR = set(map(tuple, e[e.variant == 'control_random'][K].values))
d['con'] = 'd' + (d.target_delta * 100).round().astype(int).astype(str)
t = pd.concat([a, d[K + ['profile', 'symbol', 'con']]], ignore_index=True).dropna(subset=['symbol'])
t['date'] = t.date.astype(str); kk = list(map(tuple, t[K].values)); t['isS'] = [x in sS for x in kk]; t['isR'] = [x in sR for x in kk]
t = t.merge(iv, on=K + ['profile'], how='left'); t = t[(t.iv < t.rv20) & (t.isS | t.isR)].reset_index(drop=True)
N = len(t); de = pd.to_datetime(t.decision_end, utc=True).dt.tz_convert(NY); sg = np.where(t.side == 'CALL', 1, -1)
isS, isR, dates = t.isS.values, t.isR.values, t.date.values; fit = dates < CUT; CON = t.con.values
print('trades (IV<HV)', N, t.groupby('con').size().to_dict(), 'screener', int(isS.sum()), flush=True)
ob = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/opt5_*.csv.gz')) + sorted(glob.glob(f'{D5}/optd_*.csv.gz'))], ignore_index=True)
ob = ob[ob.symbol.isin(set(t.symbol))]; ob['ts'] = pd.to_datetime(ob.timestamp, utc=True).dt.tz_convert(NY)
ob = ob.sort_values(['symbol', 'ts']).drop_duplicates(['symbol', 'ts']); by = {s_: g for s_, g in ob.groupby('symbol')}
FT = pd.read_pickle(FTP)[['ticker', 'end', 'close', 'vwap', 'mcol']].sort_values(['ticker', 'end'])
FB = {}
for tk, g in FT.groupby('ticker'):
    FB[tk] = (g.end.dt.tz_convert('UTC').dt.tz_localize(None).values.astype('datetime64[ns]').astype(np.int64), g.close.values, g.vwap.values,
              np.where(g.mcol.isin(['aqua', 'blue']), 1, -1))
O = np.full((N, L_), np.nan); H = O.copy(); Lo = O.copy(); C = O.copy(); TIME = np.zeros((N, L_), bool); BD = np.zeros((N, L_), np.int8); MIN = np.zeros((N, L_), np.int16)
SRET = np.full((N, L_), np.nan); VWW = np.zeros((N, L_), bool); MFL = np.zeros((N, L_), bool)
for i in range(N):
    x = by.get(t.symbol.iat[i])
    if x is None: continue
    x = x[x.ts >= de.iat[i]]; mins = (x.ts.dt.hour * 60 + x.ts.dt.minute).values; x = x[(mins >= 570) & (mins < 960)]; mins = (x.ts.dt.hour * 60 + x.ts.dt.minute).values
    bd = np.busday_count(np.datetime64(de.iat[i].date()), x.ts.dt.date.values.astype('datetime64[D]')); cap = 2 if t.profile.iat[i] == 'A' else 7
    keep = (bd < cap) | ((bd == cap) & (mins <= 945)); x = x[keep]; bd = bd[keep]; mins = mins[keep]; n = min(len(x), L_)
    if n == 0: continue
    O[i, :n], H[i, :n], Lo[i, :n], C[i, :n] = x.open.values[:n], x.high.values[:n], x.low.values[:n], x.close.values[:n]
    TIME[i, :n] = (bd[:n] == cap) & (mins[:n] >= 945); BD[i, :n] = bd[:n]; MIN[i, :n] = mins[:n]
    fb = FB.get(t.ticker.iat[i])
    if fb is None: continue
    en, cl, vw, ms = fb; tsn = x.ts.dt.tz_convert('UTC').dt.tz_localize(None).values.astype('datetime64[ns]').astype(np.int64)[:n]
    d0 = np.datetime64(de.iat[i].tz_convert('UTC').tz_localize(None)).astype('datetime64[ns]').astype(np.int64); p0 = np.searchsorted(en, d0, side='right') - 1
    q = np.searchsorted(en, tsn, side='right') - 1
    if p0 < 0: continue
    s = sg[i]; SRET[i, :n] = s * (cl[q] / cl[p0] - 1) * 100; VWW[i, :n] = s * (cl[q] - vw[q]) < 0; MFL[i, :n] = ms[q] != s
valid = ~np.isnan(O); nval = valid.sum(1); ar = np.arange(N)
print('paths built', int((nval > 0).sum()), flush=True)

def sim(R, T=15, trail=False, S_=20, stock=None, vwap=False, mom=False, ftm=None, nolose_on=False, flat0=False, be=None):
    """returns net (raw - SL) return and exit reason: 1 target 2 option stop 3 stock/vwap/mom rule 4 failure-to-move 5 day-0 cut 6 time stop/end 7 trail/BE"""
    o_, h_, l_, c_ = O[R], H[R], Lo[R], C[R]; V = valid[R]; TI = TIME[R]; bd = BD[R]; mn = MIN[R]; sr = SRET[R]; vww = VWW[R]; mfl = MFL[R]
    n = len(R); ix = np.arange(n); last = nval[R] - 1; e0 = o_[:, 0]; acc = np.full(n, np.nan); why = np.zeros(n, np.int8)
    done = np.isnan(e0); peak = e0.copy(); act = np.zeros(n, bool); beon = np.zeros(n, bool); tgt = e0 * (1 + (T + SL) / 100)
    stp = e0 * (1 - S_ / 100) if S_ is not None else np.full(n, -np.inf)
    cutj = np.where((((bd > 0) | ((bd == 0) & (mn >= 945))) & V).any(1), np.argmax(((bd > 0) | ((bd == 0) & (mn >= 945))) & V, axis=1), -1)
    def close(mask, px, code):
        nonlocal done
        acc[mask] = (px[mask] / e0[mask] - 1) * 100 - SL; why[mask] = code; done |= mask
    for j in range(int(last.max()) + 1 if n else 0):
        a = ~done & V[:, j]
        if not a.any(): continue
        o, h, l, c = o_[:, j], h_[:, j], l_[:, j], c_[:, j]; later = j > 0
        m = a & TI[:, j] & later; close(m, o, 6); a &= ~m
        if flat0: m = a & later & (j >= cutj) & (cutj >= 0); close(m, o, 5); a &= ~m
        if nolose_on: m = a & later & (j == cutj) & ~act & (o < e0); close(m, o, 5); a &= ~m
        rule = np.zeros(n, bool)
        if stock is not None: rule |= sr[:, j] <= -stock
        if vwap: rule |= vww[:, j]
        if mom: rule |= mfl[:, j]
        m = a & later & ~act & rule; close(m, o, 3); a &= ~m
        if ftm is not None: m = a & (j == ftm) & ~act & (peak < e0 * (1 + (5 + SL) / 100)); close(m, o, 4); a &= ~m
        lvl = stp.copy()
        if trail: lvl = np.where(act, np.maximum(lvl, peak * 0.9), lvl)
        if be is not None: lvl = np.where(beon & ~act, np.maximum(lvl, e0 * (1 + SL / 100)), lvl)
        m = a & (l <= lvl); fill = np.minimum(np.where(j == 0, e0, o), lvl); code = np.where(act | (beon & (lvl > stp)), 7, 2)
        acc[m] = (fill[m] / e0[m] - 1) * 100 - SL; why[m] = code[m]; done |= m; a &= ~m
        th = a & ~act & (h >= tgt)
        if trail: act |= th
        else: acc[th] = T; why[th] = 1; done |= th; a &= ~th
        peak = np.where(a, np.fmax(peak, h), peak)
        if be is not None: beon |= a & (h >= e0 * (1 + (be + SL) / 100))
        m = a & (j == last); close(m, c, 6)
    return acc, why
di = pd.factorize(dates)[0]; ND = di.max() + 1; SD = di * 2 + (sg > 0)
def sflip(dd, nf=4000):
    dd = np.asarray(dd, float); dd = dd[~np.isnan(dd)]
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(nf, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / (nf + 1)
def stats(R, acc, tag):
    r = dict(tag); v = np.full(N, np.nan); v[R] = acc; r5 = v - 2.5; ok = ~np.isnan(v)
    for part, pm in [('all', np.ones(N, bool)), ('fit', fit), ('chk', ~fit)]:
        mS = ok & isS & pm; mR = ok & isR & pm; x = r5[mS]
        r[f'n_{part}'] = int(mS.sum()); r[f'days_{part}'] = len(set(dates[mS])); r[f'avg_{part}'] = x.mean() if len(x) else np.nan
        r[f'win_{part}'] = 100 * (x > 0).mean() if len(x) else np.nan; r[f'avgwin_{part}'] = x[x > 0].mean() if (x > 0).any() else np.nan
        r[f'avgloss_{part}'] = x[x <= 0].mean() if (x <= 0).any() else np.nan; r[f'ctrl_{part}'] = r5[mR].mean() if mR.any() else np.nan
        if part == 'chk' and len(x):
            r0 = np.nan_to_num(r5)
            cs = np.bincount(SD, weights=r0 * mR, minlength=ND * 2); cn = np.bincount(SD, weights=mR.astype(float), minlength=ND * 2)
            vs = np.bincount(SD, weights=r0 * mS, minlength=ND * 2); vn = np.bincount(SD, weights=mS.astype(float), minlength=ND * 2)
            okc = (vn > 0) & (cn > 0); diff = np.zeros(ND * 2); diff[okc] = (vs[okc] / vn[okc] - cs[okc] / cn[okc]) * vn[okc]
            dsum = diff.reshape(-1, 2).sum(1); dn = (vn * okc).reshape(-1, 2).sum(1); dd = dsum[dn > 0] / dn[dn > 0]
            r['vs_ctrl_chk'] = dd.mean() if len(dd) else np.nan; r['p_ctrl_chk'] = sflip(dd)
            r['p_profit_chk'] = sflip(pd.Series(x).groupby(dates[mS]).mean().values)
    return r

# ---------- 1) loss anatomy, baseline T15/S20 ----------
an = []
for con in ['ATM', 'd35', 'd27', 'd20']:
    R = np.where((CON == con) & (nval > 0))[0]; acc, why = sim(R); x = acc - 2.5; s_ = isS[R] & ~np.isnan(x); xx = x[s_]; ww = why[s_]
    loss = xx <= 0; tot = -xx[loss].sum()
    j_exit = np.full(len(R), -1)
    for code, nm in [(1, 'target'), (2, 'option stop'), (6, 'time stop / end'), (3, 'rule'), (5, 'day-0 cut'), (7, 'trail/BE')]:
        mm = ww == code
        if mm.any(): an.append(dict(contract=con, exit=nm, share_trades=100 * mm.mean(), avg=xx[mm].mean(), share_of_total_loss=100 * -xx[mm & loss].sum() / tot if tot else np.nan))
    st = (ww == 2); an.append(dict(contract=con, exit='option stop: avg fill (stop at -20, cost incl.)', share_trades=100 * st.mean(), avg=xx[st].mean(), share_of_total_loss=np.nan))
    an.append(dict(contract=con, exit='ALL screener trades', share_trades=100.0, avg=xx.mean(), share_of_total_loss=100.0))
AN = pd.DataFrame(an)
# overnight vs intraday stop-outs (ATM + all deltas)
gap = []
for con in ['ATM', 'd35', 'd27', 'd20']:
    R = np.where((CON == con) & (nval > 0))[0]; acc, why = sim(R)
    # find the exit bar: first bar where cumulative low hits the stop level (recompute)
    e0 = O[R, 0]; lv = e0 * 0.8; hit = (Lo[R] <= lv[:, None]) & valid[R]; jb = np.where(hit.any(1), hit.argmax(1), -1)
    st = (why == 2) & (jb > 0) & isS[R]
    newday = np.array([BD[R[k], jb[k]] > BD[R[k], jb[k] - 1] for k in range(len(R))]) & st
    gap.append(dict(contract=con, stopouts=int(st.sum()), at_first_bar_of_new_day=100 * newday.sum() / max(st.sum(), 1),
                    avg_overnight=(acc[newday] - 2.5).mean(), avg_intraday=(acc[st & ~newday] - 2.5).mean()))
GP = pd.DataFrame(gap)
print(AN.round(1).to_string(index=False)); print(GP.round(1).to_string(index=False), flush=True)

# ---------- 2) loss-control grid ----------
LR = {'S20 (baseline)': {}, 'S10': dict(S_=10), 'S15': dict(S_=15), 'S25': dict(S_=25), 'S30': dict(S_=30), 'S40': dict(S_=40), 'no stop': dict(S_=None),
      'stock 0.5%': dict(stock=0.5, S_=40), 'stock 0.75%': dict(stock=0.75, S_=40), 'stock 1.0%': dict(stock=1.0, S_=40), 'stock 1.5%': dict(stock=1.5, S_=40),
      'VWAP stop': dict(vwap=True, S_=40), 'momentum flip': dict(mom=True, S_=40), 'fail-to-move 30m': dict(ftm=6), 'fail-to-move 1h': dict(ftm=12), 'fail-to-move 2h': dict(ftm=24),
      'no losing overnight': dict(nolose_on=True), 'flat 12:45 PT day 0': dict(flat0=True), 'break-even after +8': dict(be=8),
      'S20 + fail-to-move 1h': dict(ftm=12), 'stock 1.0% + fail-to-move 1h': dict(stock=1.0, S_=40, ftm=12)}
rows = []
for con in ['ATM', 'd35', 'd27', 'd20']:
    R = np.where((CON == con) & (nval > 0))[0]
    for tr in [False, True]:
        for nm, kw in LR.items():
            acc, why = sim(R, trail=tr, **kw); rows.append(stats(R, acc, dict(contract=con, target='T15 + trail10' if tr else 'T15', loss_rule=nm)))
    print('grid', con, flush=True)
G = pd.DataFrame(rows)
pv = np.maximum(G.p_profit_chk.fillna(1).values, G.p_ctrl_chk.fillna(1).values); o = np.argsort(pv); q = np.empty(len(pv))
q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; G['q_bh'] = np.minimum(q, 1)
G['passes'] = (G.avg_fit > 0) & (G.avg_chk > 0) & (G.n_chk >= 100) & (G.days_chk >= 30) & (G.vs_ctrl_chk > 0) & (G.q_bh < 0.10)
b = G[G.loss_rule == 'S20 (baseline)'].set_index(['contract', 'target'])
for p in ['fit', 'chk']:
    G[f'dloss_{p}'] = G[f'avgloss_{p}'] - [b.loc[(c, tt), f'avgloss_{p}'] for c, tt in zip(G.contract, G.target)]
    G[f'davg_{p}'] = G[f'avg_{p}'] - [b.loc[(c, tt), f'avg_{p}'] for c, tt in zip(G.contract, G.target)]
G['improves'] = (G.dloss_fit > 0) & (G.dloss_chk > 0) & (G.davg_fit > 0) & (G.davg_chk > 0)
AN.to_csv(f'{OUT}/loss_anatomy.csv', index=False); GP.to_csv(f'{OUT}/loss_gaps.csv', index=False); G.to_csv(f'{OUT}/loss_grid.csv', index=False)
pd.set_option('display.width', 270); pd.set_option('display.max_rows', 300)
c = ['contract', 'target', 'loss_rule', 'n_all', 'win_all', 'avgwin_all', 'avgloss_all', 'avg_all', 'ctrl_all', 'avg_fit', 'avg_chk', 'dloss_fit', 'dloss_chk', 'davg_fit', 'davg_chk', 'improves', 'vs_ctrl_chk', 'q_bh', 'passes']
print('variants', len(G), 'passes', int(G.passes.sum()), 'improves loss+avg both periods', int(G.improves.sum()))
print(G[c].round(1).to_string(index=False))
