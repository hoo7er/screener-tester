import sys, glob, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
S = sys.argv[1]; NY = 'America/New_York'; rng = np.random.default_rng(3)
core = sorted(set(pd.read_pickle(f'{S}/g5work/features.pkl').query('core').ticker)) + ['SPY', 'QQQ']
s5 = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{S}/g5data/s5/schwab5_*.csv.gz'))]); s5 = s5[s5.ticker.isin(core)]
s5['ts'] = pd.to_datetime(s5.timestamp, utc=True).dt.tz_convert(NY); s5['d'] = s5.ts.dt.date.astype(str); s5['m'] = s5.ts.dt.hour * 60 + s5.ts.dt.minute
s5 = s5[(s5.m >= 570) & (s5.m < 960) & (s5.d >= '2026-03-10') & (s5.d <= '2026-11-20')]
C = s5.pivot_table(index=['ticker', 'd'], columns='m', values='close'); O = s5.pivot_table(index=['ticker', 'd'], columns='m', values='open')[570]
dl = pd.read_csv(f'{S}/g5data/schwab_daily.csv.gz').sort_values(['ticker', 'date']); dl['pc'] = dl.groupby('ticker').close.shift(1)
pc = dl.set_index(['ticker', 'date']).pc.reindex(C.index).values
cl = C[955]; days = sorted(set(C.index.get_level_values(1)))
def pt(m): return f'{(m - 180) // 60}:{(m - 180) % 60:02d}'
# 1) when is the day decided? share of the open->close move done by time t, and does open->t predict t->close (continuation)?
print('=== 1. How much of the day is decided early? (49 stocks, ~175 days; PT times) ===')
for t in [575, 600, 630, 660, 720]:
    a = (C[t - 5] / O - 1) * 100; b = (cl / C[t - 5] - 1) * 100; full = (cl / O - 1) * 100
    ok = a.notna() & b.notna(); same = (np.sign(a[ok]) == np.sign(full[ok])).mean()
    cont = (np.sign(a[ok]) == np.sign(b[ok])).mean(); rho = np.corrcoef(a[ok], b[ok])[0, 1]
    print(f'  open -> {pt(t)}: sign matches the full day {100*same:.0f} % | rest of day continues the early sign {100*cont:.1f} % (50 = coin flip), corr {rho:+.3f}')
# 2) how much of a stock's day is the market?
print('\n=== 2. How much of a stock\'s move is just the market (SPY)? ===')
spy = C.xs('SPY'); stk = C.drop(['SPY', 'QQQ'], level=0)
r5 = stk.diff(axis=1) / stk.shift(axis=1); s5r = spy.diff(axis=1) / spy.shift(axis=1)
X = r5.stack(); Y = s5r.reindex(r5.index.get_level_values(1)).set_index(r5.index).stack()
ok = X.notna() & Y.reindex(X.index).notna(); r2 = np.corrcoef(X[ok], Y.reindex(X.index)[ok])[0, 1] ** 2
dayr = (cl.drop(['SPY', 'QQQ'], level=0) / O.drop(['SPY', 'QQQ'], level=0) - 1); spyd = (cl.xs('SPY') / O.xs('SPY') - 1)
sd = spyd.reindex(dayr.index.get_level_values(1)).values; okd = ~np.isnan(sd) & dayr.notna().values
print(f'  5-min returns: SPY explains {100*r2:.0f} % of the variance; open->close: {100*np.corrcoef(dayr.values[okd], sd[okd])[0,1]**2:.0f} %')
print(f'  stock\'s open->close sign = SPY\'s sign on {100*(np.sign(dayr.values[okd]) == np.sign(sd[okd])).mean():.0f} % of stock-days')
# 3) market timing: SPY first 30 min vs rest; overnight gap vs day; last 30 min (published intraday-momentum effect)
print('\n=== 3. Is the MARKET predictable intraday? (SPY, ~175 days) ===')
sp = C.xs('SPY'); so = O.xs('SPY'); gap = (so / pd.Series(pc, index=C.index).xs('SPY') - 1) * 100
f30 = (sp[595] / so - 1) * 100; rest = (sp[955] / sp[595] - 1) * 100; last30 = (sp[955] / sp[925] - 1) * 100; mid = (sp[925] / sp[595] - 1) * 100
for lab, a, b in [('overnight gap -> open..close', gap, (sp[955] / so - 1) * 100), ('first 30 min -> rest of day', f30, rest), ('first 30 min -> last 30 min', f30, last30),
                  ('07:00..12:30 -> last 30 min', mid, last30)]:
    ok = a.notna() & b.notna(); print(f'  {lab:32s}: same sign {100*(np.sign(a[ok]) == np.sign(b[ok])).mean():.0f} % of {ok.sum()} days, corr {np.corrcoef(a[ok], b[ok])[0,1]:+.2f}')
# 4) relative strength: does a stock's early move vs SPY persist (stock minus SPY) ?
print('\n=== 4. Relative strength vs SPY: does early out-performance persist? ===')
rel_e = ((C[595] / O) - 1).drop(['SPY', 'QQQ'], level=0); rel_r = ((cl / C[595]) - 1).drop(['SPY', 'QQQ'], level=0)
se = (C.xs('SPY')[595] / O.xs('SPY') - 1); sr = (cl.xs('SPY') / C.xs('SPY')[595] - 1)
ee = rel_e.values - se.reindex(rel_e.index.get_level_values(1)).values; rr = rel_r.values - sr.reindex(rel_r.index.get_level_values(1)).values
ok = ~np.isnan(ee) & ~np.isnan(rr)
print(f'  stock-minus-SPY, open->07:00 vs 07:00->close: same sign {100*(np.sign(ee[ok])==np.sign(rr[ok])).mean():.1f} %, corr {np.corrcoef(ee[ok], rr[ok])[0,1]:+.3f}')
q = pd.qcut(ee[ok], 5, labels=False); print('  by early relative-move quintile (1 = weakest), avg rest-of-day relative %:', [round(100 * rr[ok][q == k].mean(), 3) for k in range(5)])
# 5) 15-min return persistence by time of day (all 49 stocks)
print('\n=== 5. Does a 15-min move continue into the next 15 min? (by PT time) ===')
r15 = {}
for t in range(585, 955, 15):
    if t + 15 > 955: break
    a = (C[t] / C[t - 15] - 1).drop(['SPY', 'QQQ'], level=0); b = (C[t + 15] / C[t] - 1).drop(['SPY', 'QQQ'], level=0); ok = a.notna() & b.notna()
    r15[pt(t + 5)] = round(np.corrcoef(a[ok], b[ok])[0, 1], 3)
print('  autocorrelation (+ = trends, - = reverses):', r15)
