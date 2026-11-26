"""Copy of research/scripts/vwap_smart.py (loader part only) with the improvement-agent firewall: all data dated >= 2026-11-21 dropped. Exec-ed by stress_filters.py."""
"""SMARTER VWAP STOPS (pre-registered 2026-11-23 PT): 8 variations of the VWAP stop that try to avoid shake-outs, on the checklist v2 option data.
Usage: python -I vwap_smart.py <v2_picks_5min_dir> <bars_5min_dir> <mtf_feat.pkl> <out_dir>"""
import sys, glob, numpy as np, pandas as pd
from scipy.stats import norm
V5, B5, FTP, OUT = sys.argv[1:5]
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(1231); L_ = 700; SL = 2.5; R_ = 0.045
t = pd.read_csv(f'{V5}/v2_contracts.csv').dropna(subset=['symbol']); t = t[t.date.astype(str) < '2026-11-21'].reset_index(drop=True)  # firewall
de = pd.to_datetime(t.decision_end, utc=True).dt.tz_convert(NY); N = len(t); sg = np.where(t.side == 'CALL', 1, -1); dates = t.date.astype(str).values; fit = dates < CUT
ob = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{V5}/optv2_*.csv.gz'))], ignore_index=True)
ob['ts'] = pd.to_datetime(ob.timestamp, utc=True).dt.tz_convert(NY); ob = ob[ob.ts.dt.strftime('%Y-%m-%d') < '2026-11-21']; ob = ob.sort_values(['symbol', 'ts']).drop_duplicates(['symbol', 'ts']); by = {s_: g for s_, g in ob.groupby('symbol')}
st = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/stock5_*.csv.gz'))], ignore_index=True)
st['ts'] = pd.to_datetime(st.timestamp, utc=True).dt.tz_convert(NY); st = st.sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts'])
st = st[st.ts.dt.strftime('%Y-%m-%d') < '2026-11-21']  # firewall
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
STR5 = np.zeros((N, L_), bool); BDM = np.full((N, L_), -1, np.int16); MINM = np.zeros((N, L_), np.int16); RF = np.zeros((len(RN), N, L_), bool); S0 = np.full(N, np.nan)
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
    STR5[i, :n] = sb['mc'][qq] == ('aqua' if s > 0 else 'red'); BDM[i, :n] = bd[:n]; MINM[i, :n] = mins[:n]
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

