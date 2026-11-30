import sys, glob, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
S = sys.argv[1]; NY = 'America/New_York'
d = pd.read_csv(f'{S}/g5data/schwab_daily.csv.gz')[['ticker', 'date', 'open', 'high', 'low', 'close']]
# append the repo's forward 15-min bars (Nov 26-30) as daily bars
b = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{S}/main/data/bars/*.csv.gz'))]); b['date'] = pd.to_datetime(b.time, utc=True).dt.tz_convert(NY).dt.date.astype(str)
b = b[b.date > d.date.max()].sort_values('time').groupby(['ticker', 'date']).agg(open=('Open', 'first'), high=('High', 'max'), low=('Low', 'min'), close=('Close', 'last')).reset_index()
d = pd.concat([d, b[b.ticker.isin(set(d.ticker))]]).drop_duplicates(['ticker', 'date'], keep='last').sort_values(['ticker', 'date'])
d = d[~d.ticker.isin(['SPY', 'QQQ'])]
g = d.groupby('ticker').close; mid = g.transform(lambda s: s.rolling(20).mean()); sd = g.transform(lambda s: s.rolling(20).std())
d['pb'] = (d.close - (mid - 2 * sd)) / (4 * sd)           # %B: 1 = upper band, 0 = lower band
for k in [1, 5, 10, 20]: d[f'r{k}'] = (d.groupby('ticker').close.shift(-k) / d.close - 1) * 100
# first touch within 20 days: -6.8 % (INTC 59 -> 55) vs +6.8 %, using daily highs / lows
X = 6.8; first = np.full(len(d), np.nan); arr = d[['ticker', 'close', 'high', 'low']].values; tk = d.ticker.values
for i in range(len(d)):
    c = arr[i, 1]; res = 0
    for j in range(i + 1, min(i + 21, len(d))):
        if tk[j] != tk[i]: res = np.nan; break
        dn = arr[j, 3] <= c * (1 - X / 100); up = arr[j, 2] >= c * (1 + X / 100)
        if dn and up: res = 0; break
        if dn: res = -1; break
        if up: res = 1; break
    else:
        if i + 20 >= len(d) or tk[min(i + 20, len(d) - 1)] != tk[i]: res = np.nan
    first[i] = res
d['first'] = first
it = d[d.ticker == 'INTC'].tail(3); print('INTC now:'); print(it[['date', 'close', 'pb']].round(2).to_string(index=False))
def row(lab, m):
    x = d[m]; f = x['first'].dropna()
    return dict(group=lab, n=len(x), r1=x.r1.mean(), r5=x.r5.mean(), r10=x.r10.mean(), r20=x.r20.mean(), down5_pct=100 * (x.r5 < 0).mean(),
                drop_first=100 * (f == -1).mean(), rise_first=100 * (f == 1).mean(), neither=100 * (f == 0).mean())
ok = d.pb.notna()
R = pd.DataFrame([row('all stock-days (149 stocks)', ok), row('closed at / above the upper band (%B >= 1)', ok & (d.pb >= 1)), row('%B >= 1.1 (well above)', ok & (d.pb >= 1.1)),
                  row('closed at / below the lower band', ok & (d.pb <= 0)),
                  row('INTC all days', ok & (d.ticker == 'INTC')), row('INTC at / above the upper band', ok & (d.ticker == 'INTC') & (d.pb >= 1))])
pd.set_option('display.width', 220); print(R.round(2).to_string(index=False))
print('period', d.date.min(), '..', d.date.max())
