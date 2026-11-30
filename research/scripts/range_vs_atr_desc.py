import sys, glob, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
S = sys.argv[1]; NY = 'America/New_York'
core = sorted(set(pd.read_pickle(f'{S}/g5work/features.pkl').query('core').ticker)); DD = pd.read_pickle(f'{S}/g5work/daily.pkl')
s5 = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{S}/g5data/s5/schwab5_*.csv.gz'))]); s5 = s5[s5.ticker.isin(core)]
s5['ts'] = pd.to_datetime(s5.timestamp, utc=True).dt.tz_convert(NY); s5['d'] = s5.ts.dt.date.astype(str); s5['m'] = s5.ts.dt.hour * 60 + s5.ts.dt.minute
s5 = s5[(s5.m >= 570) & (s5.m < 960) & (s5.d >= '2026-03-10') & (s5.d <= '2026-11-20')]
C = s5.pivot_table(index=['ticker', 'd'], columns='m', values='close'); O = s5.pivot_table(index=['ticker', 'd'], columns='m', values='open')[570]
H = s5.pivot_table(index=['ticker', 'd'], columns='m', values='high'); L = s5.pivot_table(index=['ticker', 'd'], columns='m', values='low')
F = pd.DataFrame({'erng': (H.loc[:, 570:595].max(1) / L.loc[:, 570:595].min(1) - 1) * 100, 'rrng': (H.loc[:, 600:955].max(1) / L.loc[:, 600:955].min(1) - 1) * 100,
                  'rmove': ((C[955] / C[595] - 1) * 100).abs()})
F['atr'] = [DD[t].atr.get(d, np.nan) if t in DD else np.nan for t, d in F.index]   # 14-day avg (H-L)/C %, known before the open
F['pgap'] = [abs(O.get((t, d), np.nan) / DD[t].prev_close.get(d, np.nan) - 1) * 100 if t in DD else np.nan for t, d in F.index]
F = F.dropna(); F = F[F.atr > 0]
lr = np.log(F[['erng', 'rrng', 'rmove', 'atr', 'pgap']].clip(lower=1e-3))
def r2(cols, y='rrng'):
    X = np.c_[np.ones(len(lr)), lr[cols].values]; b, *_ = np.linalg.lstsq(X, lr[y].values, rcond=None); e = lr[y].values - X @ b
    return 1 - e.var() / lr[y].var()
print(f'n {len(F)} stock-days. Explained share of rest-of-day RANGE (log scale): ATR only {r2(["atr"]):.2f} | + gap {r2(["atr","pgap"]):.2f} | + 06:30-07:00 range {r2(["atr","pgap","erng"]):.2f}')
print(f'Explained share of rest-of-day |close move|: ATR only {r2(["atr"], "rmove"):.2f} | + 06:30-07:00 range {r2(["atr","pgap","erng"], "rmove"):.2f}')
F['ratio'] = F.erng / F.atr; q = pd.qcut(F.ratio, 5, labels=False)
print('early range / ATR quintile -> rest-of-day range as a multiple of ATR:', [round((F.rrng / F.atr)[q == k].mean(), 2) for k in range(5)])
