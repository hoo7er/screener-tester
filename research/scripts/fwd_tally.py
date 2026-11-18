"""Forward tally (read-only; never used for tuning or selection; not counted in BH).
Usage: python -I fwd_tally.py <main_data_dir> <dl_dir> <out_csv>
main_data_dir = extracted origin/main data/ (trades, quotes, live, meta.json); dl_dir has multi_entries_v2.csv,
tradability_log.csv, tradability_delta_log.csv. All times reported in PT."""
import sys, glob, json, numpy as np, pandas as pd
D, DL, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
PT = 'America/Los_Angeles'
rows = []
def add(section, key, **kw): rows.append({'section': section, 'key': key, **kw})

meta = json.load(open(f'{D}/meta.json')); fs = meta['forward_start']
t = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/trades/*.csv'))], ignore_index=True)
t['dec'] = pd.to_datetime(t['decision_end'], utc=True)
f = t[(t.kind == 'forward') & (t.date >= fs)].copy()
rp = t[t.kind == 'replay'].copy()
print(f'forward_start {fs}; forward days {f.date.nunique()} ({f.date.min()}..{f.date.max()}), rows {len(f)}')
add('a', 'overall', days=f.date.nunique(), n=len(f), first=f.date.min(), last=f.date.max())

# (a) per variant, stock-move units
g = f.groupby('variant').agg(n=('ret_atr', 'size'), days=('date', 'nunique'), win=('ret_atr', lambda x: (x > 0).mean() * 100),
                             avg_atr=('ret_atr', 'mean'))
ctl = g.loc['control_random', 'avg_atr'] if 'control_random' in g.index else np.nan
g['vs_control'] = g['avg_atr'] - ctl
for v, r in g.iterrows(): add('a_variant', v, **r.to_dict())
print(g.round(3).sort_values('avg_atr').to_string())

# (b) live vs replay on overlapping days
ov = sorted(set(f.date) & set(rp.date)); K = ['date', 'ticker', 'side', 'decision_end']
if ov:
    ff = f[f.date.isin(ov)].drop_duplicates(K).copy(); rr = rp[rp.date.isin(ov)].drop_duplicates(K).copy()
    for a in (ff, rr): a['decision_end'] = pd.to_datetime(a['decision_end'], utc=True).astype(str)
    add('b_live_vs_replay', 'variants', fwd=';'.join(sorted(f[f.date.isin(ov)].variant.unique())), rep=';'.join(sorted(rp[rp.date.isin(ov)].variant.unique())))
    m = ff.merge(rr, on=K, how='outer', suffixes=('_f', '_r'), indicator=True)
    both = m[m._merge == 'both']
    d = (both.ret_atr_f - both.ret_atr_r)
    add('b_live_vs_replay', 'overlap', days=len(ov), fwd=len(ff), rep=len(rr), matched=len(both),
        only_fwd=(m._merge == 'left_only').sum(), only_rep=(m._merge == 'right_only').sum(),
        match_rate_fwd=len(both) / max(len(ff), 1) * 100, mean_diff_ret_atr=d.mean(), abs_diff_gt_0p05=(d.abs() > 0.05).sum(),
        entry_px_diff_mean=(both.entry_f - both.entry_r).abs().mean())
    print('live vs replay', rows[-1])
else:
    add('b_live_vs_replay', 'overlap', days=0)

# (c) feature drift vs historical multi_entries_v2
h = pd.read_csv(f'{DL}/multi_entries_v2.csv').drop_duplicates(['date', 'ticker', 'side', 'decision_end'])
fu = f.drop_duplicates(['date', 'ticker', 'side', 'decision_end'])
def tod(s): return pd.to_datetime(s, utc=True).dt.tz_convert(PT).dt.hour + pd.to_datetime(s, utc=True).dt.tz_convert(PT).dt.minute / 60
h['tod_pt'] = tod(h['decision_end']); fu = fu.assign(tod_pt=tod(fu['decision_end']))
for c in ['atr_pct', 'opp', 'fired', 'tight', 'tod_pt']:
    for q in [0.1, 0.25, 0.5, 0.75, 0.9]:
        add('c_drift_num', f'{c}_q{int(q*100)}', hist=h[c].quantile(q), fwd=fu[c].quantile(q))
for c in ['side', 'sq', 'setup']:
    hs = h[c].astype(str).value_counts(normalize=True); fs_ = fu[c].astype(str).value_counts(normalize=True)
    for k in sorted(set(hs.index) | set(fs_.index)): add('c_drift_cat', f'{c}={k}', hist=hs.get(k, 0) * 100, fwd=fs_.get(k, 0) * 100)
ht = h.ticker.value_counts(normalize=True); ft = fu.ticker.value_counts(normalize=True)
add('c_drift_cat', 'ticker_overlap_share', hist=np.nan, fwd=ft[ft.index.isin(ht.index)].sum() * 100)
for k in ft.head(10).index: add('c_drift_cat', f'ticker={k}', hist=ht.get(k, 0) * 100, fwd=ft[k] * 100)

# (d) real spreads: forward entries joined to logged quotes (entry stage) on date+ticker+side+signal_end
qs = [pd.read_csv(x) for x in sorted(glob.glob(f'{D}/quotes/*.csv'))]
q = pd.concat(qs, ignore_index=True) if qs else pd.DataFrame()
if len(q):
    q = q[q.stage == 'entry'].copy(); q['decision_end'] = pd.to_datetime(q.signal_end, utc=True).astype(str)
    fe = fu.assign(decision_end=pd.to_datetime(fu.decision_end, utc=True).astype(str))
    j = fe.merge(q, on=['date', 'ticker', 'side', 'decision_end'])
    for p in ['A', 'B']:
        jj = j[j.profile == p]
        add('d_spread_joined', f'profile_{p}', n=len(jj), med_spread=jj.spread_pct.median() if len(jj) else np.nan)
    for p in ['A', 'B']:
        qq = q[q.profile == p]
        add('d_spread_quotes', f'profile_{p}', n=len(qq), med_spread=qq.spread_pct.median(), q75=qq.spread_pct.quantile(.75),
            share_le5=(qq.spread_pct <= 5).mean() * 100)
    for (tk, p), qq in q.groupby(['ticker', 'profile']):
        if len(qq) >= 3: add('d_spread_ticker', f'{tk}_{p}', n=len(qq), med_spread=qq.spread_pct.median())
for nm in ['tradability_log', 'tradability_delta_log']:
    try:
        L = pd.read_csv(f'{DL}/{nm}.csv')
        for p, qq in L.groupby('profile'):
            add('d_spread_drive', f'{nm}|{p}', n=len(qq), med_spread=qq.spread_pct.median(), q75=qq.spread_pct.quantile(.75),
                share_le5=(qq.spread_pct <= 5).mean() * 100, days=pd.to_datetime(qq.logged_at_PT).dt.date.nunique())
    except Exception as ex: print('skip', nm, ex)

# (e) pre-registered hypotheses: trades strictly after 2026-11-18 only
post = f[f.date > '2026-11-18']
add('e_hypotheses', 'H1/H2/H4', n_trades_after_2026_11_18=len(post), days=post.date.nunique(),
    with_option_prices=0, status='not yet testable')
pd.DataFrame(rows).to_csv(OUT, index=False)
for r in rows:
    if r['section'] in ('b_live_vs_replay', 'd_spread_joined', 'd_spread_quotes', 'd_spread_drive', 'e_hypotheses'): print(r)
