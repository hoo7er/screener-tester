"""Real-spread tally from the user's Schwab Cell-48 logger (Drive screener_results/schwab_quotes/*.csv, read-only copies) plus data/quotes.
Usage: python -I schwab_spreads.py <schwab_dir> <main_data_dir> <out_csv>. All times PT. Descriptive only; never used for tuning."""
import sys, glob, numpy as np, pandas as pd
SD, D, OUT = sys.argv[1:4]
q = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{SD}/*.csv'))], ignore_index=True)
q['t'] = pd.to_datetime(q.logged_at_pt.astype(str).str[:19]); m = q.t.dt.hour * 60 + q.t.dt.minute
q['slot'] = pd.cut(m, [390, 450, 540, 660, 780], right=False, labels=['06:30-07:30', '07:30-09:00', '09:00-11:00', '11:00-13:00']).astype(str)
q['zero_bid'] = q.bid.fillna(0) <= 0
q['sp'] = np.where(q.zero_bid, np.nan, q.spread_pct)
rows = []
def agg(sec, key, x):
    s = x.sp.dropna()
    rows.append(dict(section=sec, key=key, n=len(x), days=x.date.nunique(), tickers=x.ticker.nunique(), med=s.median(), p75=s.quantile(.75), p90=s.quantile(.9),
                     share_le5=(s <= 5).mean() * 100 if len(s) else np.nan, share_le10=(s <= 10).mean() * 100 if len(s) else np.nan, zero_bid_pct=x.zero_bid.mean() * 100,
                     med_quote_age_s=x.quote_age_s.median(), med_oi=x.open_interest.median(), med_vol=x.volume.median()))
agg('schwab_all', 'all', q)
for (p, k), x in q.groupby(['profile', 'kind']): agg('schwab_profile_kind', f'{p}|{k}', x)
for (s, p, k), x in q.groupby(['slot', 'profile', 'kind']): agg('schwab_slot', f'{s}|{p}|{k}', x)
for s, x in q.groupby('slot'): agg('schwab_slot_all', s, x)
tk = q.groupby('ticker').sp.median().sort_values(ascending=False)
for t_ in tk.index: agg('schwab_ticker', t_, q[q.ticker == t_])
dq = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/quotes/*.csv'))], ignore_index=True)
dq['t'] = pd.to_datetime(dq.logged_at.astype(str).str[:19]) - pd.Timedelta(hours=3); m = dq.t.dt.hour * 60 + dq.t.dt.minute  # ET -> PT
dq['slot'] = pd.cut(m, [390, 450, 540, 660, 780], right=False, labels=['06:30-07:30', '07:30-09:00', '09:00-11:00', '11:00-13:00']).astype(str)
dq['zero_bid'] = dq.bid.fillna(0) <= 0; dq['sp'] = np.where(dq.zero_bid, np.nan, dq.spread_pct); dq['quote_age_s'] = np.nan; dq['open_interest'] = dq.open_interest
for (p, st), x in dq.groupby(['profile', 'stage']): agg('dataquotes_profile_stage', f'{p}|{st}', x)
for (s, p), x in dq.groupby(['slot', 'profile']): agg('dataquotes_slot', f'{s}|{p}', x)
R = pd.DataFrame(rows); R.to_csv(OUT, index=False)
pd.set_option('display.width', 220)
print(R.round(1).to_string())
