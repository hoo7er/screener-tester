import sys, glob, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
S = sys.argv[1]; NY = 'America/New_York'
core = sorted(set(pd.read_pickle(f'{S}/g5work/features.pkl').query('core').ticker))
s5 = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{S}/g5data/s5/schwab5_*.csv.gz'))]); s5 = s5[s5.ticker.isin(core)]
s5['ts'] = pd.to_datetime(s5.timestamp, utc=True).dt.tz_convert(NY); s5['d'] = s5.ts.dt.date.astype(str); s5['m'] = s5.ts.dt.hour * 60 + s5.ts.dt.minute
s5 = s5[(s5.m >= 570) & (s5.m < 960) & (s5.d >= '2026-03-10') & (s5.d <= '2026-11-20')].sort_values(['ticker', 'ts']).reset_index(drop=True)
days = sorted(s5.d.unique()); fit = set(days[:2 * len(days) // 3])
out = []
for tf in [5, 15]:
    if tf == 5: b = s5.copy()
    else:
        b = s5.assign(g=(s5.m - 570) // 15).groupby(['ticker', 'd', 'g']).agg(open=('open', 'first'), high=('high', 'max'), low=('low', 'min'), close=('close', 'last'), m=('m', 'first')).reset_index()
    b = b.sort_values(['ticker', 'd', 'm']).reset_index(drop=True)
    hc = (b.open + b.high + b.low + b.close) / 4; ho = np.empty(len(b)); tk = b.ticker.values
    for i in range(len(b)):     # HA open continues across days (as charts do)
        ho[i] = (b.open.iat[i] + b.close.iat[i]) / 2 if i == 0 or tk[i] != tk[i - 1] else (ho[i - 1] + hc.iat[i - 1]) / 2
    b['hc'] = hc; b['ho'] = ho; b['col'] = np.sign(b.hc - b.ho)
    b['nowick'] = np.where(b.col > 0, np.minimum(b.ho, b.hc) <= b.low + 1e-9, np.maximum(b.ho, b.hc) >= b.high - 1e-9)   # strong HA candle: no wick on the "wrong" side
    g = b.groupby(['ticker', 'd'])
    b['prevcol'] = g.col.shift(1)
    for k, lab in [(1, 'next bar'), (3, f'next {3 * tf} min'), (6, f'next {6 * tf} min')]:
        b[f'f{k}'] = (g.close.shift(-k) / b.close - 1) * 100
    win = (b.m >= 600) & (b.m <= 900)          # signals 07:00-12:00 PT
    for name, sig in [('HA colour flip', (b.col != b.prevcol) & (b.col != 0) & b.prevcol.notna()), ('HA flip + no opposite wick (strong)', (b.col != b.prevcol) & (b.col != 0) & b.nowick & b.prevcol.notna()),
                      ('HA strong candle (any)', b.nowick & (b.col != 0))]:
        x = b[sig & win]
        for k, lab in [(1, 'next bar'), (3, f'next {3 * tf} min'), (6, f'next {6 * tf} min')]:
            r = x.col * x[f'f{k}']; base = (b[win].f1 * 0).mean()
            out.append(dict(tf=f'{tf}-min', signal=name, horizon=lab, n=int(r.notna().sum()), avg_bp=round(100 * r.mean(), 2), right_pct=round(100 * (r > 0).mean(), 1),
                            fit_bp=round(100 * r[x.d.isin(fit)].mean(), 2), chk_bp=round(100 * r[~x.d.isin(fit)].mean(), 2)))
R = pd.DataFrame(out); pd.set_option('display.width', 200); print(R.to_string(index=False)); R.to_csv(f'{S}/qa/ha.csv', index=False)
