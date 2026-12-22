"""Descriptive comparison of live-paper trades (paper-data trades.csv): winners vs losers and best vs worst rule sets,
on features known at entry. DESCRIPTIVE ONLY, in-sample on ~3 weeks; nothing here is a test or a rule change.
Usage: python -I paper_compare.py <trades.csv> <bars_dir with m1_YYYY-MM-DD.csv.gz> <out_dir>"""
import sys, os, glob, numpy as np, pandas as pd
T, B, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
p = pd.read_csv(T)
p['rs'] = p.variant.astype(str).str.split(' ').str[0]
f = p[p.ret_pct.notna()].copy()
f['sgn'] = np.where(f.side.str.upper().isin(['CALL', 'LONG']), 1, -1)
f['entry_t'] = pd.to_datetime(f.entry_pt.str.replace(' PT', ''))
f['dte'] = (pd.to_datetime(f.exp) - pd.to_datetime(f.day)).dt.days
f['ivhv'] = f.iv / f.hv20
f['spy_with'] = f.spy_gap * f.sgn
f['absdelta'] = f.delta.abs()
f['entry_min'] = (f.entry_t.dt.hour * 60 + f.entry_t.dt.minute) - (6 * 60 + 30)

# stock context from 1-minute bars (PT = UTC-8 in Nov/Dec)
ctx = []
for day, g in f.groupby('day'):
    fp = f'{B}/m1_{day}.csv.gz'
    if not os.path.exists(fp): continue
    b = pd.read_csv(fp)
    b['t'] = pd.to_datetime(b.bar_utc).dt.tz_convert('America/Los_Angeles').dt.tz_localize(None)
    b = b.sort_values(['ticker', 't'])
    b['tp'] = (b.high + b.low + b.close) / 3
    b['pv'] = b.tp * b.volume
    b['cpv'] = b.groupby('ticker').pv.cumsum(); b['cv'] = b.groupby('ticker').volume.cumsum()
    b['vwap'] = b.cpv / b.cv.replace(0, np.nan)
    by = {k: v.set_index('t') for k, v in b.groupby('ticker')}
    for (tk, et), _ in g.groupby(['ticker', 'entry_t']):
        x = by.get(tk)
        if x is None: continue
        before = x[x.index < et]          # bars completed before the entry minute
        if len(before) < 5: continue
        o = x.open.iloc[0]; px = before.close.iloc[-1]; vw = before.vwap.iloc[-1]
        h1 = before.close.iloc[-61] if len(before) > 60 else before.open.iloc[0]
        m15 = before.close.iloc[-16] if len(before) > 15 else before.open.iloc[0]
        after = x[x.index >= et]
        c1245 = x[x.index <= et.normalize() + pd.Timedelta(hours=12, minutes=45)].close.iloc[-1]
        ctx.append(dict(day=day, ticker=tk, entry_t=et, px=px, move_open=(px / o - 1) * 100, vwap_dist=(px / vw - 1) * 100,
                        mom_1h=(px / h1 - 1) * 100, mom_15=(px / m15 - 1) * 100, stock_to_1245=(c1245 / px - 1) * 100,
                        day_range_before=(before.high.max() / before.low.min() - 1) * 100))
C = pd.DataFrame(ctx)
f = f.merge(C, on=['day', 'ticker', 'entry_t'], how='left')
for c in ['move_open', 'vwap_dist', 'mom_1h', 'mom_15', 'stock_to_1245']: f[c] = f[c] * f.sgn   # signed in the trade's direction
f['sigma_day'] = f.hv20 / np.sqrt(252) * 100
f['move_open_sig'] = f.move_open / f.sigma_day
f['win'] = f.ret_pct > 0

# unique trades (the same contract/entry/exit is copied across twin rule sets)
U = f.drop_duplicates(['day', 'ticker', 'side', 'kind', 'entry_pt', 'exit_pt', 'exit_px']).copy()

FEATS = ['entry_min', 'spread_pct', 'ivhv', 'iv', 'dte', 'absdelta', 'spy_with', 'move_open', 'move_open_sig', 'vwap_dist',
         'mom_1h', 'mom_15', 'day_range_before']
rng = np.random.default_rng(0)

def day_boot_corr(d, c, nb=2000):
    d = d[[c, 'ret_pct', 'day']].dropna()
    if len(d) < 20 or d[c].nunique() < 3: return np.nan, np.nan, len(d)
    r = d[c].rank().corr(d.ret_pct.rank())
    days = d.day.unique(); grp = {k: v for k, v in d.groupby('day')}
    bs = []
    for _ in range(nb):
        s = pd.concat([grp[k] for k in rng.choice(days, len(days))])
        if s[c].nunique() > 2: bs.append(s[c].rank().corr(s.ret_pct.rank()))
    bs = np.array(bs)
    p = 2 * min((bs <= 0).mean(), (bs >= 0).mean())
    return r, p, len(d)

rows = []
for c in FEATS:
    r, pv, n = day_boot_corr(U, c)
    d = U[[c, 'ret_pct', 'win']].dropna()
    q = pd.qcut(d[c].rank(method='first'), 3, labels=['low', 'mid', 'high'])
    t = d.groupby(q, observed=True).agg(mean=('ret_pct', 'mean'), win=('win', 'mean'))
    lo_edges = d.groupby(q, observed=True)[c].agg(['min', 'max'])
    rows.append(dict(feature=c, n=n, spearman=r, p_dayboot=pv,
                     low_range=f"{lo_edges.loc['low','min']:.2f}..{lo_edges.loc['low','max']:.2f}", low_mean=t.loc['low', 'mean'], low_win=t.loc['low', 'win'] * 100,
                     mid_mean=t.loc['mid', 'mean'], high_range=f"{lo_edges.loc['high','min']:.2f}..{lo_edges.loc['high','max']:.2f}",
                     high_mean=t.loc['high', 'mean'], high_win=t.loc['high', 'win'] * 100))
R = pd.DataFrame(rows).sort_values('p_dayboot')
R.to_csv(f'{OUT}/feature_vs_return.csv', index=False)

# rule sets: best vs worst (n >= 20 filled), feature profile of their trades
g = f.groupby('rs').agg(n=('ret_pct', 'size'), days=('day', 'nunique'), mean=('ret_pct', 'mean'), win=('win', 'mean'))
g = g[g.n >= 20].sort_values('mean')
worst = g.index[:10]; best = g.index[-10:]
prof = pd.DataFrame({'worst10': f[f.rs.isin(worst)][FEATS + ['ret_pct']].median(), 'best10': f[f.rs.isin(best)][FEATS + ['ret_pct']].median(),
                     'all_unique': U[FEATS + ['ret_pct']].median()})
prof.to_csv(f'{OUT}/best_vs_worst_profile.csv')
g.to_csv(f'{OUT}/rulesets.csv')

# exit reasons
ex = U.assign(er=U.exit_reason.str.replace(r' \(.*\)', '', regex=True)).groupby('er').agg(n=('ret_pct', 'size'), mean=('ret_pct', 'mean'), win=('win', 'mean')).sort_values('n', ascending=False)
ex.to_csv(f'{OUT}/exit_reasons.csv')
# direction right at 12:45 vs option result
U['dir_right_1245'] = U.stock_to_1245 > 0
dr = U.groupby('dir_right_1245').agg(n=('ret_pct', 'size'), mean=('ret_pct', 'mean'), win=('win', 'mean'), stock_move=('stock_to_1245', 'mean'))
dr.to_csv(f'{OUT}/direction_vs_result.csv')
U.to_csv(f'{OUT}/unique_trades.csv.gz', index=False)

pd.set_option('display.width', 250)
print(f'filled rows {len(f)}, unique trades {len(U)}, days {U.day.nunique()}, with bar context {U.move_open.notna().sum()}')
print('unique-trade mean ret %.1f %%, win %.1f %%' % (U.ret_pct.mean(), U.win.mean() * 100))
print(R.round(3).to_string(index=False))
print(g.round(1).to_string())
print('worst10', list(worst)); print('best10', list(best))
print(prof.round(2).to_string())
print(ex.round(1).to_string())
print(dr.round(2).to_string())
