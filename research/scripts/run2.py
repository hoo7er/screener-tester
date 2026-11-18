"""Research run: entry-filter x exit x profile grid on REAL option results (multi_real_results.csv).
Fit = first 2/3 of distinct dates, CHECK = last 1/3. Thresholds come from FIT only.
Usage: python -I run1.py <dl_dir> <out_dir>"""
import sys, itertools, json
import numpy as np, pandas as pd
from scipy.stats import norm

DL, OUT = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(20261118)
K = ['date', 'ticker', 'side', 'decision_end']

e = pd.read_csv(f'{DL}/multi_entries_v2.csv')
r = pd.read_csv(f'{DL}/multi_real_results.csv')
r = r[r.status == 'ok'].copy()
MINLIQ = float(sys.argv[3]); EXTRA_M = int(sys.argv[4])
r = r[r.bars_with_trades_pct >= MINLIQ].copy()

# ---- entry features (one row per unique entry) ----
mem = pd.crosstab([e[k] for k in K], e.variant).clip(upper=1).astype(bool)
mem.columns = ['in_' + c for c in mem.columns]
feat = e.drop_duplicates(K).set_index(K)[['entry', 'atr_pct', 'opp', 'setup', 'sq', 'fired', 'tight']].join(mem)
feat = feat.reset_index()
t = pd.to_datetime(feat.decision_end.str[:19])
feat['tod'] = t.dt.hour * 60 + t.dt.minute          # ET minutes, internal only (report converts to PT)
feat['wday'] = pd.to_datetime(feat.date).dt.weekday
feat = feat.sort_values(['date', 'tod']).reset_index(drop=True)
# breadth so far today: share of CALL among pool entries decided at or before this bar (no look-ahead)
feat['is_call'] = (feat.side == 'CALL').astype(int)
g = feat.groupby('date')
feat['n_today'] = g.cumcount() + 1
feat['call_share'] = g.is_call.cumsum() / feat.n_today
feat['side_with_breadth'] = np.where(feat.is_call == 1, feat.call_share, 1 - feat.call_share)
feat['ticker_rep'] = feat.groupby(['date', 'ticker']).cumcount()     # earlier entry on same ticker today

d = r.merge(feat, on=K, how='inner')
d['stock_px'] = d['entry']
d['prem_pct'] = d.entry_px / d.stock_px * 100
d['ivp'] = d.prem_pct / np.sqrt(d.dte.clip(lower=1) / 365)             # crude IV proxy (ATM premium / sqrt(T))
d['mny'] = np.where(d.side == 'CALL', 1, -1) * (d.stock_px - d.strike) / d.stock_px * 100   # + = ITM
d['year'] = d.date.str[:4]
dates = np.sort(d.date.unique())
cut = dates[int(len(dates) * 2 / 3)]
d['part'] = np.where(d.date < cut, 'fit', 'chk')
print('days', len(dates), 'cut', cut, 'rows', len(d))

EXITS = {'T13S25': 'T13/S25_s__ret', 'MOM1': 'MOM1_s__ret', 'MOM2': 'MOM2_s__ret', 'TRAIL15_10': 'TRAIL15/10_s__ret'}
EXITS_NS = {'T13S25': 'T13/S25__ret', 'MOM1': 'MOM1__ret', 'MOM2': 'MOM2__ret', 'TRAIL15_10': 'TRAIL15/10__ret'}

# ---- atoms (thresholds from FIT rows only, per profile) ----
CONT = ['atr_pct', 'opp', 'fired', 'tight', 'tod', 'entry_px', 'prem_pct', 'ivp', 'mny',
        'call_share', 'side_with_breadth', 'n_today', 'stock_px', 'dte']


def atoms_for(dp):
    fit = dp[dp.part == 'fit']
    A = {}
    for c in CONT:
        qs = fit[c].quantile([.2, .4, .6, .8]).values
        if len(np.unique(qs)) < 4:
            qs = np.unique(qs)
        x = dp[c].values
        for i, q in enumerate(qs):
            A[f'{c}<={q:.4g}'] = x <= q
            A[f'{c}>{q:.4g}'] = x > q
        edges = np.r_[-np.inf, qs, np.inf]
        for i in range(len(edges) - 1):
            A[f'{c}_bin{i + 1}of{len(edges) - 1}'] = (x > edges[i]) & (x <= edges[i + 1])
    for v in ['CALL', 'PUT']:
        A[f'side={v}'] = (dp.side == v).values
    A['setup'] = dp.setup.values.astype(bool)
    A['no_setup'] = ~A['setup']
    for s in ['green', 'red', 'orange', 'black']:
        A[f'sq={s}'] = (dp.sq == s).values
    A['sq_compressing'] = dp.sq.isin(['red', 'orange']).values
    for w in range(4):
        A[f'wday={w}'] = (dp.wday == w).values
    A['first_ticker_entry'] = (dp.ticker_rep == 0).values
    A['repeat_ticker_entry'] = (dp.ticker_rep > 0).values
    for c in [c for c in dp.columns if c.startswith('in_')]:
        A[c] = dp[c].values.astype(bool)
        A['not_' + c] = ~dp[c].values.astype(bool)
    A['ALL'] = np.ones(len(dp), bool)
    return A


def day_index(dp):
    return pd.factorize(dp.date)[0]


def wilson(k, n, z=1.96):
    if n == 0:
        return (np.nan, np.nan)
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (100 * (c - h), 100 * (c + h))


rows = []
store = {}
for prof in ['A', 'B']:
    dp = d[d.profile == prof].reset_index(drop=True)
    A = atoms_for(dp)
    names = list(A)
    M = np.column_stack([A[n] for n in names])
    combos = [(i,) for i in range(len(names))] + list(itertools.combinations(range(len(names)), 2))
    di = day_index(dp)
    nd = di.max() + 1
    isfit = (dp.part == 'fit').values
    ctrl = dp.in_control_random.values.astype(bool)
    day_is_chk = np.zeros(nd, bool); day_is_chk[di[~isfit]] = True
    for ex, col in EXITS.items():
        ret = dp[col].values - 2.5          # after cost, 5% spread (half on entry), strict fills
        # control per-day mean (same exit)
        cs = np.bincount(di, weights=ret * ctrl, minlength=nd); cn = np.bincount(di, weights=ctrl.astype(float), minlength=nd)
        cmean = np.where(cn > 0, cs / np.maximum(cn, 1), np.nan)
        for cb in combos:
            m = M[:, cb[0]] if len(cb) == 1 else (M[:, cb[0]] & M[:, cb[1]])
            if len(cb) == 2 and (m.sum() == M[:, cb[0]].sum() or m.sum() == M[:, cb[1]].sum()):
                continue   # redundant pair
            mf, mc = m & isfit, m & ~isfit
            nf, nc = mf.sum(), mc.sum()
            if nf < 30:
                continue
            avg_f = ret[mf].mean()
            avg_c = ret[mc].mean() if nc else np.nan
            # day-clustered difference vs control in CHECK
            vs = np.bincount(di, weights=ret * mc, minlength=nd); vn = np.bincount(di, weights=mc.astype(float), minlength=nd)
            ok = (vn > 0) & (cn > 0) & day_is_chk
            dd = vs[ok] / vn[ok] - cmean[ok]
            ndc = int(((vn > 0) & day_is_chk).sum())
            if len(dd) >= 10:
                z = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd)) + 1e-12)
                p_norm = 1 - norm.cdf(z)
            else:
                p_norm = 1.0
            vsf = np.bincount(di, weights=ret * mf, minlength=nd); vnf = np.bincount(di, weights=mf.astype(float), minlength=nd)
            okf = (vnf > 0) & (cn > 0) & ~day_is_chk
            ddf = vsf[okf] / vnf[okf] - cmean[okf]
            rows.append(dict(profile=prof, exit=ex, filt=' & '.join(names[i] for i in cb), k=len(cb),
                             n_fit=int(nf), avg_fit=avg_f, n_chk=int(nc), days_chk=ndc, avg_chk=avg_c,
                             win_chk=100 * (ret[mc] > 0).mean() if nc else np.nan,
                             vs_ctrl_fit=ddf.mean() if len(ddf) else np.nan, vs_ctrl_chk=dd.mean() if len(dd) else np.nan,
                             p_norm_chk=p_norm))
            store[(prof, ex, rows[-1]['filt'])] = (m, len(dd))
    print(prof, 'done', len(rows))

res = pd.DataFrame(rows)
m_total = len(res)
print('variations tested', m_total)

# ---- permutation (day-clustered sign-flip) for anything plausible, BH over ALL variations ----
F = 20000


def signflip_p(dd):
    s = rng.choice([-1.0, 1.0], size=(F, len(dd)))
    stat = (s * dd).mean(1)
    return (1 + (stat >= dd.mean()).sum()) / (F + 1)


res['p_flip'] = res.p_norm_chk
res['eligible'] = (res.n_chk >= 100) & (res.days_chk >= 30)
cand = res[(res.p_norm_chk < 0.05) & res.eligible].index


def dd_for(prof, ex, filt):
    dp = d[d.profile == prof].reset_index(drop=True)
    m, _ = store[(prof, ex, filt)]
    di = day_index(dp); nd = di.max() + 1
    ret = dp[EXITS[ex]].values - 2.5
    isfit = (dp.part == 'fit').values
    ctrl = dp.in_control_random.values.astype(bool)
    mc = m & ~isfit
    cs = np.bincount(di, weights=ret * ctrl, minlength=nd); cn = np.bincount(di, weights=ctrl.astype(float), minlength=nd)
    vs = np.bincount(di, weights=ret * mc, minlength=nd); vn = np.bincount(di, weights=mc.astype(float), minlength=nd)
    ok = (vn > 0) & (cn > 0)
    return vs[ok] / vn[ok] - cs[ok] / cn[ok]


for i in cand:
    rw = res.loc[i]
    res.at[i, 'p_flip'] = signflip_p(dd_for(rw.profile, rw.exit, rw.filt))
p = res.p_flip.where(res.eligible, 1.0).values
order = np.argsort(p)
q = np.empty(m_total)
mB = m_total + EXTRA_M
q[order] = np.minimum.accumulate((p[order] * mB / np.arange(1, m_total + 1))[::-1])[::-1]
res['q_bh_all'] = np.minimum(q, 1)

# holdout protocol (secondary): pre-register top 25 per profile by FIT avg (n_fit>=150), BH over those only
pre = (res[res.n_fit >= 150].sort_values('avg_fit', ascending=False).groupby('profile').head(25)).index
res['preregistered'] = res.index.isin(pre)
pp = res.loc[pre, 'p_flip'].where(res.loc[pre, 'eligible'], 1.0)
for i in pre:
    if res.at[i, 'eligible'] and res.at[i, 'p_flip'] == res.at[i, 'p_norm_chk']:
        rw = res.loc[i]; res.at[i, 'p_flip'] = signflip_p(dd_for(rw.profile, rw.exit, rw.filt))
pp = res.loc[pre, 'p_flip'].where(res.loc[pre, 'eligible'], 1.0).values
o = np.argsort(pp); qq = np.empty(len(pp))
qq[o] = np.minimum.accumulate((pp[o] * len(pp) / np.arange(1, len(pp) + 1))[::-1])[::-1]
res['q_bh_prereg'] = np.nan
res.loc[pre, 'q_bh_prereg'] = np.minimum(qq, 1)


# ---- full detail for survivors / top rows ----
def detail(prof, ex, filt):
    dp = d[d.profile == prof].reset_index(drop=True)
    m, _ = store[(prof, ex, filt)]
    out = {}
    raw = dp[EXITS[ex]].values; rawns = dp[EXITS_NS[ex]].values
    mc = m & (dp.part == 'chk').values
    for lab, rr in [('s5', raw - 2.5), ('s2.5', raw - 1.25), ('ns5', rawns - 2.5), ('stress_both_sides5', raw - 5.0)]:
        out[f'avg_chk_{lab}'] = rr[mc].mean()
    rr = raw[mc] - 2.5
    w = rr > 0; k = w.sum(); n = len(rr)
    lo, hi = wilson(k, n)
    aw = rr[w].mean() if k else np.nan; al = rr[~w].mean() if n - k else np.nan
    out.update(win_chk_s5=100 * k / n if n else np.nan, win_lo=lo, win_hi=hi, avg_win=aw, avg_loss=al,
               be_win=100 * abs(al) / (aw + abs(al)) if k and n - k else np.nan,
               p10_chk=np.percentile(rr, 10) if n else np.nan,
               liq_bars_with_trades_pct_med=np.median(dp.bars_with_trades_pct.values[mc]) if n else np.nan)
    for y in ['2024', '2025', '2026']:
        my = m & (dp.year == y).values
        out[f'avg_{y}'] = (raw[my] - 2.5).mean() if my.any() else np.nan
        out[f'n_{y}'] = int(my.sum())
    return out


res['finding'] = (res.eligible & (np.sign(res.avg_fit) == np.sign(res.avg_chk)) & (res.avg_chk > 0)
                  & (res.vs_ctrl_chk > 0) & (res.q_bh_all < 0.10))
fin = res[res.finding]
extra = []
for i, rw in fin.iterrows():
    dt = detail(rw.profile, rw.exit, rw.filt)
    if dt['avg_chk_s2.5'] > 0 and dt['avg_chk_s5'] > 0:
        extra.append(i)
res['finding'] = res.index.isin(extra)

top = pd.concat([res[res.eligible].sort_values('avg_chk', ascending=False).groupby('profile').head(10),
                 res[res.preregistered], res[res.finding],
                 res[res.eligible].sort_values('p_flip').head(10)]).drop_duplicates(['profile', 'exit', 'filt'])
det = pd.DataFrame([detail(r_.profile, r_.exit, r_.filt) for r_ in top.itertuples()], index=top.index)
top = top.join(det)

# baselines: ALL entries & control per exit
base = res[res.filt.isin(['ALL', 'in_control_random'])]
res.to_csv(f'{OUT}/all_variations.csv.gz', index=False, float_format='%.4g')
top.to_csv(f'{OUT}/top.csv', index=False, float_format='%.4g')
json.dump(dict(m_total=int(m_total), m_for_bh=int(m_total+EXTRA_M), minliq=MINLIQ, n_eligible=int(res.eligible.sum()), cut=str(cut), days=int(len(dates)),
               n_findings=int(res.finding.sum()), n_pos_chk_and_fit=int(((res.avg_fit > 0) & (res.avg_chk > 0) & res.eligible).sum()),
               min_q_all=float(res.q_bh_all.min()), min_q_prereg=float(res.q_bh_prereg.min())),
          open(f'{OUT}/meta.json', 'w'), indent=1)
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 60)
print(base[['profile', 'exit', 'filt', 'n_fit', 'avg_fit', 'n_chk', 'avg_chk', 'win_chk']].to_string())
print(open(f'{OUT}/meta.json').read())
print(top[['profile', 'exit', 'filt', 'n_fit', 'avg_fit', 'n_chk', 'days_chk', 'avg_chk', 'win_chk', 'vs_ctrl_chk', 'p_flip', 'q_bh_all', 'q_bh_prereg', 'avg_chk_s2.5', 'avg_2024', 'avg_2025', 'avg_2026']].to_string())
