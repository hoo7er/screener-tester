import sys, glob, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
S = sys.argv[1]; NY = 'America/New_York'; rng = np.random.default_rng(11)
P = pd.read_pickle(f'{S}/qa/picks.pkl'); T5 = P[P.grp == 'top5']
core = sorted(set(pd.read_pickle(f'{S}/g5work/features.pkl').query('core').ticker))
DD = pd.read_pickle(f'{S}/g5work/daily.pkl')
s5 = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{S}/g5data/s5/schwab5_*.csv.gz'))]); s5 = s5[s5.ticker.isin(core)]
s5['ts'] = pd.to_datetime(s5.timestamp, utc=True).dt.tz_convert(NY); s5['d'] = s5.ts.dt.date.astype(str); s5['m'] = s5.ts.dt.hour * 60 + s5.ts.dt.minute
s5 = s5[(s5.m >= 570) & (s5.m < 960)]
days = sorted(T5.date.unique()); dset = set(days); fitd = set(days[:2 * len(days) // 3])
s5 = s5[s5.d.isin(dset)]
piv = {k: s5.pivot_table(index=['ticker', 'd'], columns='m', values=k) for k in ['open', 'high', 'low', 'close', 'volume']}
O, Hh, Ll, Cc, V = (piv[k] for k in ['open', 'high', 'low', 'close', 'volume'])
idx = Cc.index; tk = idx.get_level_values(0); dd_ = idx.get_level_values(1)
atr = np.array([DD[t].atr.get(d, np.nan) if t in DD else np.nan for t, d in idx]); pc = np.array([DD[t].prev_close.get(d, np.nan) if t in DD else np.nan for t, d in idx])
# prior-day high / low from 5-min bars (previous trading day in the set; fine for most days)
dh = Hh.max(1).groupby(level=0).shift(1).values; dl = Ll.min(1).groupby(level=0).shift(1).values
op = O[570].values
vol1 = V[[570, 575, 580]].sum(1); rv = (vol1 / vol1.groupby(level=0).transform(lambda s: s.shift(1).rolling(20, min_periods=10).mean())).values
F = pd.DataFrame({'ticker': tk, 'date': dd_, 'atr': atr, 'gap': (op / pc - 1) * 100, 'rv': rv, 'open': op,
                  'c0635': Cc[570].values, 'c0645': Cc[580].values, 'c0700': Cc[595].values, 'c1245': Cc[940].values,
                  'hi0645': Hh[[570, 575, 580]].max(1).values, 'lo0645': Ll[[570, 575, 580]].min(1).values, 'pdh': dh, 'pdl': dl})
F['early'] = (F.c0645 / F.open - 1) * 100; F['first'] = (F.c0635 / F.open - 1) * 100
F = F.dropna(subset=['atr', 'c0645', 'c0700', 'c1245', 'open'])
def evaluate(name, sel, entry_col):
    out = []
    for hz, col in [('-> 07:00', 'c0700'), ('-> 12:45', 'c1245')]:
        if entry_col == 'c0700' and col == 'c0700': continue
        r = sel.side * (sel[col] / sel[entry_col] - 1) * 100
        ctl = []
        for x in sel.itertuples():
            pool = F[(F.date == x.date) & (F.ticker != x.ticker)]
            y = pool.iloc[rng.integers(len(pool))]; ctl.append(x.side * (y[col] / y[entry_col] - 1) * 100)
        z = sel.assign(r=r.values, c=ctl); d = z.groupby('date').apply(lambda g: (g.r - g.c).mean())
        bs = [rng.choice(d.values, len(d)).mean() for _ in range(2000)]
        out.append(dict(rule=name, horizon=hz, n=len(z), days=len(d), avg=z.r.mean(), random=np.mean(ctl), diff=d.mean(), ci_lo=np.percentile(bs, 2.5), ci_hi=np.percentile(bs, 97.5),
                        fit=d[d.index.isin(fitd)].mean(), chk=d[~d.index.isin(fitd)].mean(), win=(z.r > 0).mean() * 100))
    return out
rows = []
def top(df, score, n=5): return df.sort_values(['date', score], ascending=[True, False]).groupby('date').head(n)
G = F[F.gap.abs() / F.atr <= 1.0].copy()
a = G.copy(); a['side'] = np.sign(a.early); a['s'] = a.early.abs() / a.atr; rows += evaluate('06:45 momentum: top 5 by |open->06:45| / ATR, same direction', top(a, 's'), 'c0645')
b = a[a.rv >= 1.5].copy(); rows += evaluate('  same + first-15-min volume >= 1.5x usual', top(b, 's'), 'c0645')
c = G.copy(); c['side'] = np.where(c.hi0645 > c.pdh, 1, np.where(c.lo0645 < c.pdl, -1, 0)); c = c[c.side != 0]; c['s'] = c.rv
rows += evaluate('06:45 prior-day high / low broken, top 5 by volume', top(c, 's'), 'c0645')
f = G.copy(); f['side'] = -np.sign(f.early); f['s'] = f.early.abs() / f.atr; rows += evaluate('06:45 FADE: top 5 by |open->06:45| / ATR, opposite', top(f, 's'), 'c0645')
g1 = G.copy(); g1['side'] = np.sign(g1['first']); g1['s'] = g1['first'].abs() / g1.atr; rows += evaluate('06:35 first-bar direction, top 5 by size / ATR', top(g1, 's'), 'c0635')
R = pd.DataFrame(rows); pd.set_option('display.width', 250); print(R.round(3).to_string(index=False)); R.to_csv(f'{S}/qa/early2.csv', index=False)
# overlap: did the 06:45 momentum top 5 catch the eventual 07:00 v2 top 5?
m = top(a, 's')[['date', 'ticker', 'side']].merge(T5[['date', 'ticker', 'side']], on=['date', 'ticker'], how='inner')
print('\n06:45 momentum picks that were also in the 07:00 v2 top 5:', len(m), 'of', len(T5), f'({100*len(m)/len(T5):.0f} %), same direction {100*(m.side_x==m.side_y).mean():.0f} %')
