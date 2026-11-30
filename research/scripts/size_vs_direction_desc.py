import sys, glob, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
S = sys.argv[1]; NY = 'America/New_York'
core = sorted(set(pd.read_pickle(f'{S}/g5work/features.pkl').query('core').ticker))
s5 = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{S}/g5data/s5/schwab5_*.csv.gz'))]); s5 = s5[s5.ticker.isin(core)]
s5['ts'] = pd.to_datetime(s5.timestamp, utc=True).dt.tz_convert(NY); s5['d'] = s5.ts.dt.date.astype(str); s5['m'] = s5.ts.dt.hour * 60 + s5.ts.dt.minute
s5 = s5[(s5.m >= 570) & (s5.m < 960) & (s5.d >= '2026-03-10') & (s5.d <= '2026-11-20')]
C = s5.pivot_table(index=['ticker', 'd'], columns='m', values='close'); O = s5.pivot_table(index=['ticker', 'd'], columns='m', values='open')[570]
H = s5.pivot_table(index=['ticker', 'd'], columns='m', values='high'); L = s5.pivot_table(index=['ticker', 'd'], columns='m', values='low')
early = (C[595] / O - 1) * 100; rest = (C[955] / C[595] - 1) * 100
erng = (H.loc[:, 570:595].max(1) / L.loc[:, 570:595].min(1) - 1) * 100; rrng = (H.loc[:, 600:955].max(1) / L.loc[:, 600:955].min(1) - 1) * 100
ok = early.notna() & rest.notna() & erng.notna() & rrng.notna()
print('open -> 07:00 PT vs 07:00 -> close, 49 stocks x ~175 days')
print(f'  DIRECTION: corr of signed moves {np.corrcoef(early[ok], rest[ok])[0,1]:+.3f}')
print(f'  SIZE:      corr of |moves| {np.corrcoef(early[ok].abs(), rest[ok].abs())[0,1]:+.3f};  corr of high-low ranges {np.corrcoef(erng[ok], rrng[ok])[0,1]:+.3f}')
q = pd.qcut(erng[ok], 5, labels=False)
print('  by 06:30-07:00 range quintile: rest-of-day range %', [round(rrng[ok][q == k].mean(), 2) for k in range(5)], '| rest-of-day continues early sign %', [round(100 * (np.sign(early[ok][q == k]) == np.sign(rest[ok][q == k])).mean(), 1) for k in range(5)])
