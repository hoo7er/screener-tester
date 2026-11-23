"""SMARTER VWAP STOPS (pre-registered 2026-11-23 PT): 8 variations of the VWAP stop that try to avoid shake-outs, on the checklist v2 option data.
Usage: python -I vwap_smart.py <v2_picks_5min_dir> <bars_5min_dir> <mtf_feat.pkl> <out_dir>"""
import sys, glob, numpy as np, pandas as pd
from scipy.stats import norm
V5, B5, FTP, OUT = sys.argv[1:5]
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(1231); L_ = 700; SL = 2.5; R_ = 0.045
t = pd.read_csv(f'{V5}/v2_contracts.csv').dropna(subset=['symbol']).reset_index(drop=True)
de = pd.to_datetime(t.decision_end, utc=True).dt.tz_convert(NY); N = len(t); sg = np.where(t.side == 'CALL', 1, -1); dates = t.date.astype(str).values; fit = dates < CUT
ob = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{V5}/optv2_*.csv.gz'))], ignore_index=True)
ob['ts'] = pd.to_datetime(ob.timestamp, utc=True).dt.tz_convert(NY); ob = ob.sort_values(['symbol', 'ts']).drop_duplicates(['symbol', 'ts']); by = {s_: g for s_, g in ob.groupby('symbol')}
st = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/stock5_*.csv.gz'))], ignore_index=True)
st['ts'] = pd.to_datetime(st.timestamp, utc=True).dt.tz_convert(NY); st = st.sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts'])
mm = st.ts.dt.hour * 60 + st.ts.dt.minute; st = st[(mm >= 570) & (mm < 960)].copy(); st['d'] = st.ts.dt.date
FT = pd.read_pickle(FTP)[['ticker', 'end', 'mcol', 'mcol15']]
SB = {}
for tk, g in st.groupby('ticker'):
    g = g.copy().reset_index(drop=True); g['end'] = g.ts + pd.Timedelta(minutes=5)
    tp = (g.high + g.low + g.close) / 3; cv = g.volume.groupby(g.d).cumsum().clip(lower=1)
    g['vwap'] = (tp * g.volume).groupby(g.d).cumsum() / cv
    g['vsd'] = np.sqrt(np.maximum((tp * tp * g.volume).groupby(g.d).cumsum() / cv - g.vwap ** 2, 0))
    day = g.groupby('d').agg(h=('high', 'max'), l=('low', 'min'), c=('close', 'last')); pc = day.c.shift(1)
    tr = pd.concat([day.h - day.l, (day.h - pc).abs(), (day.l - pc).abs()], axis=1).max(axis=1); atr10 = tr.rolling(10).mean().shift(1)
    k_ = g.groupby('d').cumcount()
    orl = g.low.where(k_ < 6).groupby(g.d).transform('min'); orh = g.high.where(k_ < 6).groupby(g.d).transform('max')
    sl_ = g.low.groupby(g.d).cummin(); sh_ = g.high.groupby(g.d).cummax()
    g['orl'] = np.where(k_ >= 5, orl, sl_); g['orh'] = np.where(k_ >= 5, orh, sh_)       # opening range once complete, else session low/high so far
    g['vavg'] = g.volume.rolling(20).mean().shift(1)
    g = g.merge(FT[FT.ticker == tk][['end', 'mcol', 'mcol15']], on='end', how='left')
    SB[tk] = dict(end=g.end.dt.tz_convert('UTC').dt.tz_localize(None).values.astype('datetime64[ns]').astype(np.int64), c=g.close.values, vw=g.vwap.values,
                  sd=g.vsd.values, atr10=g.d.map(atr10).values.astype(float), di=pd.factorize(g.d.values)[0], mc=g.mcol.values, mc15=g.mcol15.values,
                  vol=g.volume.values, vavg=g.vavg.values, orl=g.orl.values, orh=g.orh.values)
print('stock ready', flush=True)
RN = ['R0 base VWAP', 'R1 2 closes', 'R2 buffer 0.1 ATR', 'R3 3 closes', 'R4 VWAP -1 sd band', 'R5 15-min grace', 'R6 15m momentum still with trade', 'R7 low-volume break ignored',
      'R8 above opening-range low']
O = np.full((N, L_), np.nan); H = O.copy(); Lo = O.copy(); C = O.copy(); TIME = np.zeros((N, L_), bool)
STR5 = np.zeros((N, L_), bool); RF = np.zeros((len(RN), N, L_), bool); S0 = np.full(N, np.nan)
for i in range(N):
    x = by.get(t.symbol.iat[i]); sb = SB.get(t.ticker.iat[i])
    if x is None or sb is None: continue
    x = x[x.ts >= de.iat[i]]; mins = (x.ts.dt.hour * 60 + x.ts.dt.minute).values; x = x[(mins >= 570) & (mins < 960)]; mins = (x.ts.dt.hour * 60 + x.ts.dt.minute).values
    bd = np.busday_count(np.datetime64(de.iat[i].date()), x.ts.dt.date.values.astype('datetime64[D]')); cap = 2 if t.profile.iat[i] == 'A' else 7
    keep = (bd < cap) | ((bd == cap) & (mins <= 945)); x = x[keep]; bd = bd[keep]; mins = mins[keep]; n = min(len(x), L_)
    if n == 0: continue
    O[i, :n], H[i, :n], Lo[i, :n], C[i, :n] = x.open.values[:n], x.high.values[:n], x.low.values[:n], x.close.values[:n]
    TIME[i, :n] = (bd[:n] == cap) & (mins[:n] >= 945)
    tsn = x.ts.dt.tz_convert('UTC').dt.tz_localize(None).values.astype('datetime64[ns]').astype(np.int64)[:n]
    en = sb['end']; d0 = np.datetime64(de.iat[i].tz_convert('UTC').tz_localize(None)).astype('datetime64[ns]').astype(np.int64); p0 = np.searchsorted(en, d0, side='right') - 1
    if p0 < 1: continue
    s = sg[i]; q = np.searchsorted(en, tsn, side='right') - 1; S0[i] = sb['c'][p0]
    c, vw, sd = sb['c'], sb['vw'], sb['sd']; di = sb['di']
    w0 = s * (c - vw) < 0                                            # wrong side of VWAP, per stock bar
    w1 = w0 & np.r_[False, w0[:-1]] & (di == np.r_[-1, di[:-1]])
    w3 = w1 & np.r_[False, w1[:-1]] & (di == np.r_[-1, di[:-1]])
    w2 = s * (c - vw) < -0.1 * sb['atr10']; w4 = s * (c - (vw - s * sd)) < 0
    mc15 = sb['mc15']; with15 = np.isin(mc15, ['aqua', 'blue']) if s > 0 else np.isin(mc15, ['red', 'yellow'])
    lowv = sb['vol'] < sb['vavg']; above_or = (c > sb['orl']) if s > 0 else (c < sb['orh'])
    qq = np.maximum(q, 0); after = q > p0                              # only bars closed after the entry signal
    grace = tsn - tsn[0] >= 15 * 60 * 10 ** 9
    flags = [w0, w1, w2, w3, w4, w0, w0 & ~with15, w0 & ~lowv, w0 & ~above_or]
    for r, f in enumerate(flags):
        RF[r, i, :n] = f[qq] & after & (grace if r == 5 else True)
    STR5[i, :n] = sb['mc'][qq] == ('aqua' if s > 0 else 'red')
valid = ~np.isnan(O); nval = valid.sum(1)
K = t.strike.values.astype(float); Tm = np.maximum((pd.to_datetime(t.listed_expiry.fillna(t.expiry)) - pd.to_datetime(t.date)).dt.days.values, 1) / 365 + 0.25 / 365
def bs(sig):
    d1 = (np.log(S0 / K) + (R_ + sig * sig / 2) * Tm) / (sig * np.sqrt(Tm)); d2 = d1 - sig * np.sqrt(Tm)
    return np.where(sg > 0, S0 * norm.cdf(d1) - K * np.exp(-R_ * Tm) * norm.cdf(d2), K * np.exp(-R_ * Tm) * norm.cdf(-d2) - S0 * norm.cdf(-d1))
e0 = O[:, 0]; lo_, hi_ = np.full(N, 0.01), np.full(N, 5.0)
for _ in range(60):
    mid = (lo_ + hi_) / 2; up = bs(mid) < e0; lo_ = np.where(up, mid, lo_); hi_ = np.where(up, hi_, mid)
IV = np.where(np.isfinite(e0) & np.isfinite(S0), (lo_ + hi_) / 2, np.nan); IV[(IV < 0.02) | (IV > 4.9)] = np.nan; ivlt = IV < t.hv20.values
print('paths', int((nval > 0).sum()), 'IV<HV', round(100 * np.nanmean(ivlt[nval > 0]), 1), flush=True)

def sim(R, rf, hold5=False, T=15, S_=40):
    """returns net (raw - SL), exit bar, reason (1 target, 2 option stop, 3 VWAP rule, 4 hold exit / floor, 6 time / end)"""
    o_, h_, l_, c_ = O[R], H[R], Lo[R], C[R]; V = valid[R]; TI = TIME[R]; n = len(R); last = nval[R] - 1; RFm = rf[R]; s5 = STR5[R]
    e0 = o_[:, 0]; acc = np.full(n, np.nan); jx = np.full(n, -1); why = np.zeros(n, np.int8); done = np.isnan(e0); act = np.zeros(n, bool)
    tgt = e0 * (1 + (T + SL) / 100); flo = e0 * (1 + (T + 1 + SL) / 100); stp = e0 * (1 - S_ / 100)
    def close(m, px, j, code):
        nonlocal done
        acc[m] = (px[m] / e0[m] - 1) * 100 - SL; jx[m] = j; why[m] = code; done |= m
    for j in range(int(last.max()) + 1 if n else 0):
        a = ~done & V[:, j]
        if not a.any(): continue
        o, h, l, c = o_[:, j], h_[:, j], l_[:, j], c_[:, j]; later = j > 0
        m = a & TI[:, j] & later; close(m, o, j, 6); a &= ~m
        if hold5: m = a & act & ~s5[:, j] & later; close(m, o, j, 4); a &= ~m
        m = a & later & ~act & RFm[:, j]; close(m, o, j, 3); a &= ~m
        lvl = np.where(act, np.maximum(stp, flo), stp) if hold5 else stp
        m = a & (l <= lvl); fill = np.minimum(np.where(j == 0, e0, o), lvl); acc[m] = (fill[m] / e0[m] - 1) * 100 - SL; jx[m] = j; why[m] = np.where(act[m], 4, 2); done |= m; a &= ~m
        th = a & ~act & (h >= tgt)
        if hold5: sell = th & ~s5[:, j]; acc[sell] = T; jx[sell] = j; why[sell] = 1; done |= sell; a &= ~sell; act |= th & s5[:, j]
        else: acc[th] = T; jx[th] = j; why[th] = 1; done |= th; a &= ~th
        m = a & (j == last); close(m, c, j, 6)
    return acc, jx, why
def comeback(R, jx, e0):
    """after the exit bar, does the option still reach +15 % (net) before the time stop?"""
    out = np.zeros(len(R), bool)
    for k, i in enumerate(R):
        if jx[k] < 0: continue
        hh = H[i, jx[k]:nval[i]]; out[k] = np.nanmax(hh) >= e0[k] * (1 + (15 + SL) / 100) if len(hh) else False
    return out
def sflip(dd, nf=4000):
    dd = np.asarray(dd, float); dd = dd[~np.isnan(dd)]
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(nf, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / (nf + 1)
OLD = t.rules.str.contains('old_live').values
RULEMASK = {'v2': t.rules.str.contains(r'v2(?:\||$)', regex=True).values, 'v2_step3x2': t.rules.str.contains('v2_step3x2').values, 'old_live': OLD}
rows, shake = [], []
for prof in ['A', 'B']:
    for con in ['ATM', 'd35']:
        R = np.where((t.profile.values == prof) & (t.contract.values == con) & (nval > 0) & ivlt)[0]; e0R = O[R, 0]
        base = {}
        for hold5 in [False, True]:
            tg = 'T15 + hold while 5m fires' if hold5 else 'T15'
            res = {}
            for r, rn in enumerate(RN):
                acc, jx, why = sim(R, RF[r], hold5); res[rn] = (acc, jx, why)
            a0, j0, w0_ = res[RN[0]]; stopped0 = w0_ == 3; cb0 = comeback(R, j0, e0R) & stopped0
            for r, rn in enumerate(RN):
                acc, jx, why = res[rn]; v = np.full(N, np.nan); v[R] = acc; r5 = v - 2.5; r10 = v - 7.5; ok = ~np.isnan(v)
                kept = stopped0 & ~((why == 3) & (jx == j0))                     # R0 stop-outs this rule did NOT exit at the same bar
                for rule, inr_ in RULEMASK.items():
                    inr = inr_[R]; d = dict(rule=rule, profile=prof, contract=con, target=tg, stop=rn, primary=rule != 'old_live')
                    for part, pm in [('all', np.ones(N, bool)), ('fit', fit), ('chk', ~fit)]:
                        m = ok & inr_ & pm; x5 = r5[m]
                        d[f'n_{part}'] = int(m.sum()); d[f'days_{part}'] = len(set(dates[m])); d[f'avg5_{part}'] = x5.mean() if len(x5) else np.nan; d[f'avg10_{part}'] = r10[m].mean() if m.any() else np.nan
                        if part != 'fit':
                            d[f'win_{part}'] = 100 * (x5 > 0).mean(); d[f'avgwin_{part}'] = x5[x5 > 0].mean(); d[f'avgloss_{part}'] = x5[x5 <= 0].mean()
                        if part == 'chk' and m.any():
                            d['p_profit_chk'] = sflip(pd.Series(x5).groupby(dates[m]).mean().values)
                            if rule != 'old_live':
                                mo = ok & OLD & pm; dd = (pd.Series(r5[m]).groupby(dates[m]).mean() - pd.Series(r5[mo]).groupby(dates[mo]).mean()).dropna()
                                d['vs_old_chk'] = dd.mean(); d['p_vs_old_chk'] = sflip(dd.values)
                    xs = r5[R][inr & ~np.isnan(acc)]; d['loss_p10'] = np.percentile(xs[xs <= 0], 10) if (xs <= 0).any() else np.nan
                    d['loss_median'] = np.median(xs[xs <= 0]) if (xs <= 0).any() else np.nan
                    d['vwap_exits_pct'] = 100 * ((why == 3) & inr).sum() / max(inr.sum(), 1)
                    for y in ['2024', '2025', '2026']:
                        m = ok & inr_ & (pd.Series(dates).str[:4].values == y); d[f'avg5_{y}'] = r5[m].mean() if m.any() else np.nan
                    # shake-out accounting vs R0
                    s0 = stopped0 & inr; kp = kept & inr
                    d['R0_stopouts'] = int(s0.sum()); d['R0_comeback_pct'] = 100 * (cb0 & inr).sum() / max(s0.sum(), 1)
                    d['kept_of_R0_stopouts'] = int(kp.sum()); d['kept_ended_winner_pct'] = 100 * ((acc[kp] - 2.5) > 0).mean() if kp.any() else np.nan
                    d['kept_ended_worse_pct'] = 100 * (acc[kp] < a0[kp]).mean() if kp.any() else np.nan
                    d['kept_avg_change'] = (acc[kp] - a0[kp]).mean() if kp.any() else np.nan
                    rows.append(d)
        print('done', prof, con, flush=True)
G = pd.DataFrame(rows); pm = G.primary.values
pv = np.maximum(G.loc[pm, 'p_profit_chk'].fillna(1).values, G.loc[pm, 'p_vs_old_chk'].fillna(1).values); o = np.argsort(pv); q = np.empty(len(pv))
q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; G.loc[pm, 'q_bh'] = np.minimum(q, 1)
G['passes'] = pm & (G.avg5_fit > 0) & (G.avg5_chk > 0) & (G.avg10_fit > 0) & (G.avg10_chk > 0) & (G.n_chk >= 100) & (G.days_chk >= 30) & (G.vs_old_chk > 0) & (G.q_bh < 0.10)
b = G[G.stop == RN[0]].set_index(['rule', 'profile', 'contract', 'target'])
key = list(zip(G.rule, G.profile, G.contract, G.target))
for p in ['fit', 'chk']: G[f'davg_{p}'] = G[f'avg5_{p}'].values - np.array([b.loc[k, f'avg5_{p}'] for k in key])
G['dloss'] = G.avgloss_all.values - np.array([b.loc[k, 'avgloss_all'] for k in key])
G['improves'] = (G.stop != RN[0]) & (G.dloss > -3) & (G.davg_fit > 0) & (G.davg_chk > 0)
G.to_csv(f'{OUT}/vwap_smart.csv', index=False)
pd.set_option('display.width', 300); pd.set_option('display.max_rows', 300)
c = ['target', 'stop', 'n_all', 'win_all', 'avgwin_all', 'avgloss_all', 'loss_median', 'avg5_all', 'avg5_fit', 'avg5_chk', 'avg10_all', 'vs_old_chk', 'vwap_exits_pct', 'R0_comeback_pct',
     'kept_of_R0_stopouts', 'kept_ended_winner_pct', 'kept_ended_worse_pct', 'kept_avg_change', 'improves', 'q_bh', 'passes']
print('variants', len(G), 'primary', int(pm.sum()), 'passes', int(G.passes.sum()), 'improves', int(G.improves.sum()))
print(G[(G.rule == 'v2') & (G.profile == 'A') & (G.contract == 'ATM')][c].round(1).to_string(index=False))
