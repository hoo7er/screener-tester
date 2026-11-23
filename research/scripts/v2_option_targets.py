"""Contract targets for the option-price test of the user's checklist v2 top-5 picks (historical, 2024-03 .. 2026-11).
Picks: v2 >= 4 of 5 TOP5 (H13 rule, exact 5-min step 6), v2 with step 3 doubled TOP5 (H14), and the OLD live checklist TOP5 (reference).
Per pick and profile (A ~7 DTE: first Friday >= 4 days out; B ~21 DTE: first Friday >= 21 days out -- same rule as the earlier exports), two contracts:
ATM (listed strike nearest the spot) and delta 0.35 (Black-Scholes strike from the stock's 20-day realized vol, since the option's IV is unknown before download).
Usage: python -I v2_option_targets.py <ck2_picks.csv.gz> <ckw_picks.csv.gz> <bars_5min_dir> <delta_contracts.csv> <out_csv>"""
import sys, glob, numpy as np, pandas as pd
from scipy.stats import norm
P2, PW, B5, DC, OUT = sys.argv[1:6]
NY = 'America/New_York'
a = pd.read_csv(P2); w = pd.read_csv(PW)
sel = pd.concat([a[(a.variant == 'V2 >=4 of 5') & (a.sel == 'TOP5')].assign(rule='v2'),
                 w[(w.variant == 'double step 3') & (w.sel == 'TOP5')].assign(rule='v2_step3x2'),
                 a[(a.variant == 'OLD (live, >=5 of 6)') & (a.sel == 'TOP5')].assign(rule='old_live')])
sel['end'] = pd.to_datetime(sel.end, utc=True).dt.tz_convert(NY)
rules = sel.groupby(['ticker', 'end', 'side']).rule.apply(lambda s: '|'.join(sorted(set(s)))).reset_index()
print('unique picks', len(rules), rules.rule.str.contains('v2\\b|v2\\|', regex=True).sum())
st = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/stock5_*.csv.gz'))], ignore_index=True)
st['ts'] = pd.to_datetime(st.timestamp, utc=True).dt.tz_convert(NY); st = st.sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts'])
mm = st.ts.dt.hour * 60 + st.ts.dt.minute; st = st[(mm >= 570) & (mm < 960)].copy(); st['end'] = st.ts + pd.Timedelta(minutes=5); st['d'] = st.ts.dt.date
spot = st.set_index(['ticker', 'end']).close
dl = st.groupby(['ticker', 'd']).close.last().reset_index()
dl['rv20'] = dl.groupby('ticker').close.transform(lambda c: np.log(c).diff().rolling(20).std().shift(1) * np.sqrt(252))
RV = dl.set_index(['ticker', 'd']).rv20
dc = pd.read_csv(DC).drop_duplicates(['date', 'ticker', 'profile']).set_index(['date', 'ticker', 'profile']).expiry
def friday_ge(d, n):
    x = pd.Timestamp(d) + pd.Timedelta(days=n)
    return (x + pd.Timedelta(days=(4 - x.dayofweek) % 7)).date()
rows = []
for r in rules.itertuples():
    dte_ = r.end.date(); S0 = spot.get((r.ticker, r.end)); hv = RV.get((r.ticker, dte_))
    if S0 is None or not (hv == hv) or hv <= 0: continue
    for prof, n, cap in [('A', 4, 2), ('B', 21, 7)]:
        ex = dc.get((str(dte_), r.ticker, prof)); ex = str(ex) if isinstance(ex, str) else str(friday_ge(dte_, n))
        T = max((pd.Timestamp(ex) - pd.Timestamp(dte_)).days, 1) / 365; sg = 1 if r.side == 'CALL' else -1
        # strike for |delta| = 0.35: N(d1) = 0.35 (call) / N(d1) = 0.65 (put)
        d1 = norm.ppf(0.35 if sg > 0 else 0.65); K35 = S0 * np.exp(-(d1 * hv * np.sqrt(T)) + (0.045 + hv * hv / 2) * T)
        endd = (np.busday_offset(np.datetime64(dte_), cap, roll='forward') + np.timedelta64(2, 'D')).astype(str)
        for con, K in [('ATM', S0), ('d35', K35)]:
            rows.append(dict(date=str(dte_), ticker=r.ticker, side=r.side, decision_end=r.end.isoformat(), rules=r.rule, profile=prof, contract=con, expiry=ex,
                             spot=round(S0, 4), hv20=round(hv, 4), target_strike=round(K, 2),
                             start_et=(r.end - pd.Timedelta(minutes=15)).strftime('%Y-%m-%d %H:%M'), end_et=endd))
X = pd.DataFrame(rows); X.to_csv(OUT, index=False)
print('rows', len(X), 'picks', X.groupby(['ticker', 'decision_end', 'side']).ngroups, 'dates', X.date.nunique(), X.date.min(), X.date.max())
print(X.groupby('contract').apply(lambda z: ((z.target_strike / z.spot - 1) * np.where(z.side == 'CALL', 1, -1) * 100).median()))
