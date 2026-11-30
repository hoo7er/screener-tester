import sys, glob, numpy as np, pandas as pd
S, REPO = sys.argv[1], sys.argv[2]; sys.path.insert(0, REPO); import tester.core as core
NY = 'America/New_York'; rng = np.random.default_rng(1130)
X = pd.read_pickle(f'{S}/g5work/features.pkl'); X = X[X.core].copy()
X['atr_rank'] = X.groupby(['date', 'slot']).atr.rank(pct=True).fillna(0.5)
X['oppc'] = X.opp_c + core.CUR_W[4] * X.atr_rank; X['oppp'] = X.opp_p + core.CUR_W[4] * X.atr_rank
e = X[(X.slot == 6) & (X.gap_atr <= 1.0)].copy()
# picks: checklist v2 >= 4 of 5 on 5-min (f5_chk = +1 CALL / -1 PUT), top 5 by opp in that direction
p = e[e.f5_chk != 0].copy(); p['side'] = p.f5_chk.astype(int); p['oppd'] = np.where(p.side > 0, p.oppc, p.oppp)
p = p.sort_values(['date', 'oppd'], ascending=[True, False]).groupby('date').head(5); p['grp'] = 'top5'
# control: per pick, one random other ticker same day, same side, gap filter ok
ctl = []
for (d, sd), g in p.groupby(['date', 'side']):
    pool = e[(e.date == d) & ~e.ticker.isin(g.ticker)]
    if len(pool) == 0: continue
    c = pool.sample(n=len(g), replace=len(pool) < len(g), random_state=int(rng.integers(1e9))).copy(); c['side'] = sd; ctl.append(c)
c = pd.concat(ctl); c['grp'] = 'random'
P = pd.concat([p, c], ignore_index=True)[['grp', 'date', 'ticker', 'side', 'close', 'atr', 'gap_atr', 'mom5', 'f5_sqfire', 'f5_coiled', 'f15_mom', 'f60_mom', 'f5_vwap', 'f5_rs', 'f5_v2', 'f5_momturn', 'f60_coiled']]
# 5-min paths
s5 = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{S}/g5data/s5/schwab5_*.csv.gz'))])
s5 = s5[s5.ticker.isin(set(P.ticker))]; s5['ts'] = pd.to_datetime(s5.timestamp, utc=True).dt.tz_convert(NY)
s5['d'] = s5.ts.dt.date.astype(str); s5['m'] = s5.ts.dt.hour * 60 + s5.ts.dt.minute; s5 = s5[(s5.m >= 570) & (s5.m < 960)].sort_values(['ticker', 'ts'])
tp = (s5.high + s5.low + s5.close) / 3; s5['pv'] = tp * s5.volume
s5['vwap'] = s5.groupby(['ticker', 'd']).pv.cumsum() / s5.groupby(['ticker', 'd']).volume.cumsum().clip(lower=1)
s5['open_d'] = s5.groupby(['ticker', 'd']).open.transform('first')
# path bars: starts 10:00 ET (600) .. 15:40 ET (bar ending 12:45 PT) = 69 bars; plus pre-entry bars 09:30..09:55 (6)
K = 69; idx = {k: g for k, g in s5.groupby(['ticker', 'd'])}
H = np.full((len(P), K), np.nan); L = H.copy(); C = H.copy(); VW = H.copy(); pre = np.full(len(P), np.nan); ok = np.zeros(len(P), bool)
for i, r in enumerate(P.itertuples()):
    g = idx.get((r.ticker, r.date))
    if g is None: continue
    a = g[(g.m >= 600) & (g.m < 945)]; j = ((a.m.values - 600) // 5).astype(int)
    H[i, j] = a.high.values; L[i, j] = a.low.values; C[i, j] = a.close.values; VW[i, j] = a.vwap.values
    pre[i] = (r.close / g.open_d.iat[0] - 1) * 100 * r.side; ok[i] = len(a) >= 60
P['pre_move'] = pre; P['ok'] = ok
np.savez(f'{S}/qa/paths.npz', H=H, L=L, C=C, VW=VW); P.to_pickle(f'{S}/qa/picks.pkl')
print(P.groupby('grp').agg(n=('ok', 'size'), ok=('ok', 'sum'), days=('date', 'nunique')), '\ncalls share', (P[P.grp == 'top5'].side > 0).mean().round(2))
