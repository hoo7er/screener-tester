"""Run 5 (2026-11-18 03:xx PT): NEW idea families, none repeated from runs 1-4.
  (a) volatility-pricing atoms (full 2024-2026 history, standard fit/CHECK split):
      ivrv   = option premium per sqrt-year / daily ATR%  (an implied-vs-realised vol proxy: is the option cheap vs the stock's range?)
      be_atr = premium% / (ATR% * sqrt(DTE))            (breakeven move in units of the expected move over the option's life)
      atr_rel = ATR% / ticker's mean ATR% on EARLIER signal dates (vol expansion, causal)
      mkt_atr5 = mean ATR% of all signals on the 5 previous signal dates (market-vol regime, causal); atr_vs_mkt = ATR%/mkt_atr5
      ivrv_rank_day = rank of ivrv among signals so far that day (causal).
      Singles, pairs among them, and each paired with every run-1 atom.
  (b) split-position exits (scale-out proxy): 50/50 between two stored exits (6 combos of T13/S25, MOM1, MOM2, TRAIL15/10),
      alone, with every run-1 atom and with every new (a) atom.
  (c) multi-timeframe alignment from bt_cell29_bars.csv.gz (stock-bar features per 15-min bar, 49 tickers, 2025-12-16..2026-11-12):
      2H/1H/15m chart agreement, 15m squeeze state, 1H squeeze state, fresh vs stretched, opening gap.  Only 62 days overlap the option
      results, so this family uses its OWN date split (first 2/3 of overlap days fit, last 1/3 check) and is exploratory BY CONSTRUCTION
      (< 30 check days).  Counted in the BH total anyway.
Fit = first 2/3 of distinct dates, CHECK = last 1/3.  bars_with_trades_pct of the CURRENT trade is never used as a filter.
Usage: python -I run5.py <dl_dir> <out_dir> <prior_cumulative_variations>"""
import sys, itertools, json
import numpy as np, pandas as pd
from scipy.stats import norm

DL, OUT, PRIOR = sys.argv[1], sys.argv[2], int(sys.argv[3])
rng = np.random.default_rng(20261118 + 5)
K = ['date', 'ticker', 'side', 'decision_end']
e = pd.read_csv(f'{DL}/multi_entries_v2.csv')
r = pd.read_csv(f'{DL}/multi_real_results.csv')
r = r[r.status == 'ok'].copy()
mem = pd.crosstab([e[k] for k in K], e.variant).clip(upper=1).astype(bool)
mem.columns = ['in_' + c for c in mem.columns]
feat = e.drop_duplicates(K).set_index(K)[['entry', 'atr_pct', 'opp', 'setup', 'sq', 'fired', 'tight']].join(mem).reset_index()
t = pd.to_datetime(feat.decision_end.str[:19])
feat['tod'] = t.dt.hour * 60 + t.dt.minute
feat = feat.sort_values(['date', 'tod']).reset_index(drop=True)
feat['is_call'] = (feat.side == 'CALL').astype(int)
g = feat.groupby('date')
feat['n_today'] = g.cumcount() + 1
feat['call_share'] = g.is_call.cumsum() / feat.n_today
feat['side_with_breadth'] = np.where(feat.is_call == 1, feat.call_share, 1 - feat.call_share)
feat['ticker_rep'] = feat.groupby(['date', 'ticker']).cumcount()
# causal vol features on the entry table (one row per unique entry)
ud = np.sort(feat.date.unique()); dpos = {x: i for i, x in enumerate(ud)}
day_atr = feat.groupby('date').atr_pct.mean()
feat['mkt_atr5'] = feat.date.map({x: day_atr.loc[ud[max(0, i - 5):i]].mean() if i >= 5 else np.nan for i, x in enumerate(ud)})
feat['atr_vs_mkt'] = feat.atr_pct / feat.mkt_atr5
tk_day = feat.groupby(['ticker', 'date']).atr_pct.mean().reset_index().sort_values(['ticker', 'date'])
tk_day['past_mean'] = tk_day.groupby('ticker').atr_pct.transform(lambda s: s.shift(1).expanding().mean())
tk_day['past_n'] = tk_day.groupby('ticker').cumcount()
feat = feat.merge(tk_day[['ticker', 'date', 'past_mean', 'past_n']], on=['ticker', 'date'], how='left')
feat['atr_rel'] = np.where(feat.past_n >= 2, feat.atr_pct / feat.past_mean, np.nan)

d = r.merge(feat, on=K, how='inner')
d['stock_px'] = d['entry']
d['prem_pct'] = d.entry_px / d.stock_px * 100
d['ivp'] = d.prem_pct / np.sqrt(d.dte.clip(lower=1) / 365)
d['mny'] = np.where(d.side == 'CALL', 1, -1) * (d.stock_px - d.strike) / d.stock_px * 100
d['ivrv'] = d.ivp / d.atr_pct
d['be_atr'] = d.prem_pct / (d.atr_pct * np.sqrt(d.dte.clip(lower=1)))
d['year'] = d.date.str[:4]
dates = np.sort(d.date.unique())
cut = dates[int(len(dates) * 2 / 3)]
d['part'] = np.where(d.date < cut, 'fit', 'chk')
d = d.sort_values(['profile', 'date', 'tod']).reset_index(drop=True)
d['ivrv_rank_day'] = d.groupby(['profile', 'date']).ivrv.transform(lambda s: s.expanding().apply(lambda x: (x <= x[-1]).mean(), raw=True))
print('days', len(dates), 'cut', cut, 'rows', len(d))
EXITS = {'T13S25': 'T13/S25_s__ret', 'MOM1': 'MOM1_s__ret', 'MOM2': 'MOM2_s__ret', 'TRAIL15_10': 'TRAIL15/10_s__ret'}
for a, b in itertools.combinations(list(EXITS), 2):
    d[f'SPLIT_{a}+{b}'] = (d[EXITS[a]] + d[EXITS[b]]) / 2
    EXITS[f'SPLIT_{a}+{b}'] = f'SPLIT_{a}+{b}'
BASE_EXITS = ['T13S25', 'MOM1', 'MOM2', 'TRAIL15_10']

# (c) multi-timeframe features
bb = pd.read_csv(f'{DL}/bt_cell29_bars.csv.gz')
bb['side'] = np.where(bb.dir == 1, 'CALL', 'PUT')
bb['end_utc'] = pd.to_datetime(bb.end).dt.strftime('%Y-%m-%d %H:%M')
d['end_utc'] = pd.to_datetime(d.decision_end, utc=True).dt.strftime('%Y-%m-%d %H:%M')
bb = bb.drop_duplicates(['ticker', 'side', 'end_utc'])
d = d.merge(bb[['ticker', 'side', 'end_utc', 'gap', 'f2H', 'f1H', 'f15m', 'q15m', 'q1H', 'xt']], on=['ticker', 'side', 'end_utc'], how='left')
print('MTF matched rows', d.f1H.notna().sum(), 'days', d[d.f1H.notna()].date.nunique())


def wilson(k, n, z=1.96):
    if n == 0:
        return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (100 * (c - h), 100 * (c + h))


OLD_CONT = ['atr_pct', 'opp', 'fired', 'tight', 'tod', 'entry_px', 'prem_pct', 'ivp', 'mny', 'call_share',
            'side_with_breadth', 'n_today', 'stock_px', 'dte']
NEW_CONT = ['ivrv', 'be_atr', 'atr_rel', 'mkt_atr5', 'atr_vs_mkt', 'ivrv_rank_day']


def q_atoms(dp, cols, isfit):
    A = {}
    for c in cols:
        x = dp[c].values.astype(float); f = x[isfit & ~np.isnan(x)]
        if len(f) < 50:
            continue
        for q in np.unique(np.quantile(f, [.2, .4, .6, .8])):
            A[f'{c}<={q:.4g}'] = x <= q; A[f'{c}>{q:.4g}'] = x > q
    return A


def old_atoms(dp, isfit):
    A = q_atoms(dp, OLD_CONT, isfit)
    for v in ['CALL', 'PUT']:
        A[f'side={v}'] = (dp.side == v).values
    A['setup'] = dp.setup.values.astype(bool); A['no_setup'] = ~A['setup']
    for s in ['green', 'red', 'orange', 'black']:
        A[f'sq={s}'] = (dp.sq == s).values
    A['sq_compressing'] = dp.sq.isin(['red', 'orange']).values
    A['first_ticker_entry'] = (dp.ticker_rep == 0).values
    for c in [c for c in dp.columns if c.startswith('in_')]:
        A[c] = dp[c].values.astype(bool)
    return A


def mtf_atoms(dp, isfit):
    A = {}
    for c in ['f2H', 'f1H', 'f15m', 'q15m', 'q1H', 'xt']:
        for v in dp[c].dropna().unique():
            A[f'{c}={v}'] = (dp[c] == v).values
    A['all3_agree'] = ((dp.f2H == 'agree') & (dp.f1H == 'agree') & (dp.f15m == 'agree')).values
    A['any_against'] = ((dp.f2H == 'against') | (dp.f15m == 'against')).values
    A.update(q_atoms(dp, ['gap'], isfit))
    return A


rows = []; store = {}


class Ev:
    def __init__(self, dp, ex):
        self.dp = dp; self.ex = ex
        self.di = pd.factorize(dp.date)[0]; self.nd = self.di.max() + 1
        self.isfit = (dp.part == 'fit').values
        self.raw = dp[EXITS[ex]].values; self.ret = self.raw - 2.5
        ctrl = dp.in_control_random.values.astype(bool)
        cs = np.bincount(self.di, weights=self.ret * ctrl, minlength=self.nd)
        self.cn = np.bincount(self.di, weights=ctrl.astype(float), minlength=self.nd)
        self.cmean = np.where(self.cn > 0, cs / np.maximum(self.cn, 1), np.nan)
        self.day_chk = np.zeros(self.nd, bool); self.day_chk[self.di[~self.isfit]] = True
        self.liq = dp.bars_with_trades_pct.values >= 40

    def dd(self, m, chk=True):
        part = ~self.isfit if chk else self.isfit
        mm = m & part
        vs = np.bincount(self.di, weights=self.ret * mm, minlength=self.nd); vn = np.bincount(self.di, weights=mm.astype(float), minlength=self.nd)
        dmask = self.day_chk if chk else ~self.day_chk
        ok = (vn > 0) & (self.cn > 0) & dmask
        return vs[ok] / vn[ok] - self.cmean[ok], int(((vn > 0) & dmask).sum())

    def row(self, prof, fam, name, m, minfit=30):
        mf, mc = m & self.isfit, m & ~self.isfit
        nf, nc = int(mf.sum()), int(mc.sum())
        if nf < minfit:
            return None
        dd, ndc = self.dd(m, True); ddf, _ = self.dd(m, False)
        p_norm = 1 - norm.cdf(dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd)) + 1e-12)) if len(dd) >= 10 else 1.0
        ml = mc & self.liq
        rw = dict(profile=prof, exit=self.ex, family=fam, filt=name, n_fit=nf, avg_fit=self.ret[mf].mean(), n_chk=nc, days_chk=ndc,
                  avg_chk=self.ret[mc].mean() if nc else np.nan, win_chk=100 * (self.ret[mc] > 0).mean() if nc else np.nan,
                  vs_ctrl_fit=ddf.mean() if len(ddf) else np.nan, vs_ctrl_chk=dd.mean() if len(dd) else np.nan, p_norm_chk=p_norm,
                  n_chk_liq40=int(ml.sum()), avg_chk_liq40=self.ret[ml].mean() if ml.any() else np.nan)
        rows.append(rw); store[(prof, self.ex, fam, name)] = (m, id(self.dp))
        return rw


DPS = {}
for prof in ['A', 'B']:
    dp = d[d.profile == prof].reset_index(drop=True); DPS[id(dp)] = dp
    isfit = (dp.part == 'fit').values
    OA = old_atoms(dp, isfit); on = list(OA); OM = np.column_stack([OA[n] for n in on])
    NA = q_atoms(dp, NEW_CONT, isfit); nn = list(NA); NM = np.column_stack([NA[n] for n in nn])
    print(prof, 'old atoms', len(on), 'new atoms', len(nn), flush=True)
    for ex in EXITS:
        ev = Ev(dp, ex)
        split = ex.startswith('SPLIT')
        ev.row(prof, 'split0' if split else 'all', 'all', np.ones(len(dp), bool))
        for i, a in enumerate(nn):
            ev.row(prof, 'split_vol1' if split else 'vol1', a, NM[:, i])
        if not split:
            for i, j in itertools.combinations(range(len(nn)), 2):
                m = NM[:, i] & NM[:, j]
                if m.sum() >= 30:
                    ev.row(prof, 'vol2', f'{nn[i]} & {nn[j]}', m)
        for i in range(len(nn)):
            for j in range(len(on)):
                m = NM[:, i] & OM[:, j]
                if m.sum() >= 30:
                    ev.row(prof, 'split_volxold' if split else 'volxold', f'{nn[i]} & {on[j]}', m)
        if split:
            for j, a in enumerate(on):
                ev.row(prof, 'split_old1', a, OM[:, j])
        print(prof, ex, 'rows so far', len(rows), flush=True)
    # (c) MTF family on the overlap with its own split
    dq = dp[dp.f1H.notna()].reset_index(drop=True)
    qd = np.sort(dq.date.unique()); qcut = qd[int(len(qd) * 2 / 3)]
    dq['part'] = np.where(dq.date < qcut, 'fit', 'chk'); DPS[id(dq)] = dq
    qf = (dq.part == 'fit').values
    MA = mtf_atoms(dq, qf); mn = list(MA); MM = np.column_stack([MA[n] for n in mn])
    OQ = old_atoms(dq, qf); oqn = list(OQ); OQM = np.column_stack([OQ[n] for n in oqn])
    print(prof, 'MTF rows', len(dq), 'days', len(qd), 'qcut', qcut, 'atoms', len(mn), flush=True)
    for ex in BASE_EXITS:
        ev = Ev(dq, ex)
        ev.row(prof, 'mtf_all', 'all_overlap', np.ones(len(dq), bool), minfit=20)
        for i, a in enumerate(mn):
            ev.row(prof, 'mtf1', a, MM[:, i], minfit=20)
        for i, j in itertools.combinations(range(len(mn)), 2):
            m = MM[:, i] & MM[:, j]
            if m.sum() >= 30:
                ev.row(prof, 'mtf2', f'{mn[i]} & {mn[j]}', m, minfit=20)
        for i in range(len(mn)):
            for j in range(len(oqn)):
                m = MM[:, i] & OQM[:, j]
                if m.sum() >= 30:
                    ev.row(prof, 'mtfxold', f'{mn[i]} & {oqn[j]}', m, minfit=20)
        print(prof, ex, 'MTF rows so far', len(rows), flush=True)

res = pd.DataFrame(rows)
m_run = len(res); m_bh = m_run + PRIOR
print('variations this run', m_run, 'cumulative for BH', m_bh)
F = 20000


def signflip_p(dd):
    s = rng.choice([-1.0, 1.0], size=(F, len(dd)))
    return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / (F + 1)


def bh(p, M):
    o = np.argsort(p); q = np.empty(len(p))
    q[o] = np.minimum.accumulate((p[o] * M / np.arange(1, len(p) + 1))[::-1])[::-1]
    return np.minimum(q, 1)


res['mtf'] = res.family.str.startswith('mtf')
res['eligible'] = (res.n_chk >= 100) & (res.days_chk >= 30)
res['p_flip'] = res.p_norm_chk
EVC = {}
for i in res[(res.p_norm_chk < 0.05) & ((res.n_chk >= 100) | res.mtf)].index:
    rw = res.loc[i]; m, did = store[(rw.profile, rw.exit, rw.family, rw.filt)]
    key = (did, rw.exit)
    if key not in EVC:
        EVC[key] = Ev(DPS[did], rw.exit)
    dd, _ = EVC[key].dd(m, True)
    res.at[i, 'p_flip'] = signflip_p(dd)
pe = res.p_flip.where(res.eligible, 1.0).values
res['q_bh_cum'] = bh(pe, m_bh); res['q_bh_run'] = bh(pe, m_run)
# MTF family alone (exploratory: own split, ignore the 30-day rule, require n_chk >= 60)
mt = res.mtf.values
pm = res.p_flip.where(res.mtf & (res.n_chk >= 60), 1.0).values
res['q_bh_mtf'] = np.nan
res.loc[mt, 'q_bh_mtf'] = bh(pm[mt], mt.sum())


def detail(rw):
    m, did = store[(rw.profile, rw.exit, rw.family, rw.filt)]
    dp = DPS[did]
    raw = dp[EXITS[rw.exit]].values
    mc = m & (dp.part == 'chk').values
    out = {'avg_chk_s2.5': (raw - 1.25)[mc].mean(), 'avg_chk_s5': (raw - 2.5)[mc].mean(), 'avg_chk_stress': (raw - 5)[mc].mean()}
    rr = (raw - 2.5)[mc]; w = rr > 0; k = int(w.sum()); n = len(rr)
    lo, hi = wilson(k, n)
    aw = rr[w].mean() if k else np.nan; al = rr[~w].mean() if n - k else np.nan
    out.update(win_lo=lo, win_hi=hi, avg_win=aw, avg_loss=al, be_win=100 * abs(al) / (aw + abs(al)) if k and n - k else np.nan,
               worst10_mean=np.sort(rr)[:max(1, n // 10)].mean() if n else np.nan,
               liq_med=np.median(dp.bars_with_trades_pct.values[mc]) if n else np.nan)
    for y in ['2024', '2025', '2026']:
        my = m & (dp.year == y).values
        out[f'avg_{y}'] = (raw - 2.5)[my].mean() if my.any() else np.nan; out[f'n_{y}'] = int(my.sum())
    return out


res['finding'] = (res.eligible & ~res.mtf & (res.avg_fit > 0) & (res.avg_chk > 0) & (res.vs_ctrl_chk > 0) & (res.q_bh_cum < 0.10))
ok = [i for i in res[res.finding].index if (lambda t: t['avg_chk_s2.5'] > 0 and t['avg_chk_s5'] > 0)(detail(res.loc[i]))]
res['finding'] = res.index.isin(ok)
el = res[res.eligible & ~res.mtf]
both = el[(el.avg_fit > 0) & (el.avg_chk > 0)]
mtr = res[res.mtf & (res.n_chk >= 60)]
mboth = mtr[(mtr.avg_fit > 0) & (mtr.avg_chk > 0)]
top = pd.concat([el.sort_values('avg_chk', ascending=False).groupby(['profile', 'family']).head(3),
                 res[res.family.isin(['all', 'split0', 'mtf_all', 'mtf1'])],
                 el.sort_values('p_flip').head(15), both.sort_values('p_flip').head(40),
                 mboth.sort_values('p_flip').head(30), res[res.finding]]).drop_duplicates(['profile', 'exit', 'family', 'filt'])
top = top.join(pd.DataFrame([detail(rw) for _, rw in top.iterrows()], index=top.index))
top.to_csv(f'{OUT}/top.csv', index=False, float_format='%.4g')
meta = dict(m_run=int(m_run), m_bh_cum=int(m_bh), cut=str(cut), n_eligible=int(len(el)), n_pos_fit_and_chk=int(len(both)),
            n_pos_fit_chk_beats_ctrl=int((both.vs_ctrl_chk > 0).sum()), min_p_flip=float(el.p_flip.min()),
            min_q_cum=float(res.q_bh_cum.min()), min_q_run=float(res.q_bh_run.min()), min_q_mtf=float(res.q_bh_mtf.min()),
            n_mtf=int(res.mtf.sum()), n_mtf_chk60=int(len(mtr)), n_mtf_pos_both=int(len(mboth)),
            min_p_mtf=float(mtr.p_flip.min()) if len(mtr) else None,
            n_findings=int(res.finding.sum()), by_family=res.family.value_counts().to_dict(),
            pos_both_by_family=both.family.value_counts().to_dict(), elig_by_family=el.family.value_counts().to_dict())
json.dump(meta, open(f'{OUT}/meta.json', 'w'), indent=1)
res.to_csv(f'{OUT}/all_variations.csv.gz', index=False, float_format='%.4g')
print(json.dumps(meta, indent=1))
pd.set_option('display.width', 300); pd.set_option('display.max_colwidth', 70)
cols = ['profile', 'exit', 'family', 'filt', 'n_fit', 'avg_fit', 'n_chk', 'days_chk', 'avg_chk', 'win_chk', 'vs_ctrl_chk', 'p_flip',
        'q_bh_run', 'avg_chk_liq40', 'n_chk_liq40', 'avg_2024', 'avg_2025', 'avg_2026', 'worst10_mean']
print(top[cols].to_string())
