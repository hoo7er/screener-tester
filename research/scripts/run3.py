"""Run 3 (2026-11-17 21:xx PT): NEW idea families on multi_real_results.csv (4 exits x 2 profiles):
  (a) causal history atoms: ticker's own past strategy results (only trades whose exit is before the entry date),
      days since last signal on the ticker, same-side repeat, global regime (mean of last 50 closed trades);
      tested alone and paired with every run-1 atom (pairs of old atoms were already tested; not repeated).
  (b) pre-registered ML selectors: Ridge / HistGradientBoosting trained on FIT only, thresholds from time-blocked
      out-of-fold FIT predictions; keep top 10/20/30/50 %; target = return or win.
  (c) meta-exit: per trade pick the exit with the highest predicted return (HGB, FIT only).
Fit = first 2/3 of distinct dates, CHECK = last 1/3. bars_with_trades_pct is NOT used as a feature (measured over the hold).
Usage: python -I run3.py <dl_dir> <out_dir> <prior_cumulative_variations>"""
import sys, itertools, json
import numpy as np, pandas as pd
from scipy.stats import norm
from sklearn.linear_model import Ridge, LogisticRegression
from sklearn.ensemble import HistGradientBoostingRegressor, HistGradientBoostingClassifier
from sklearn.preprocessing import StandardScaler

DL, OUT, PRIOR = sys.argv[1], sys.argv[2], int(sys.argv[3])
rng = np.random.default_rng(20261118 + 3)
K = ['date', 'ticker', 'side', 'decision_end']

e = pd.read_csv(f'{DL}/multi_entries_v2.csv')
r = pd.read_csv(f'{DL}/multi_real_results.csv')
r = r[r.status == 'ok'].copy()
mem = pd.crosstab([e[k] for k in K], e.variant).clip(upper=1).astype(bool)
mem.columns = ['in_' + c for c in mem.columns]
feat = e.drop_duplicates(K).set_index(K)[['entry', 'atr_pct', 'opp', 'setup', 'sq', 'fired', 'tight']].join(mem).reset_index()
t = pd.to_datetime(feat.decision_end.str[:19])
feat['tod'] = t.dt.hour * 60 + t.dt.minute
feat['wday'] = pd.to_datetime(feat.date).dt.weekday
feat = feat.sort_values(['date', 'tod']).reset_index(drop=True)
feat['is_call'] = (feat.side == 'CALL').astype(int)
g = feat.groupby('date')
feat['n_today'] = g.cumcount() + 1
feat['call_share'] = g.is_call.cumsum() / feat.n_today
feat['side_with_breadth'] = np.where(feat.is_call == 1, feat.call_share, 1 - feat.call_share)
feat['ticker_rep'] = feat.groupby(['date', 'ticker']).cumcount()
# days since previous signal on this ticker (any earlier date), same side as last earlier-date signal
fd = feat.drop_duplicates(['date', 'ticker'])[['date', 'ticker', 'side']].copy()
fd['dt'] = pd.to_datetime(fd.date)
fd = fd.sort_values('dt')
fd['prev_dt'] = fd.groupby('ticker').dt.shift(1)
fd['prev_side'] = fd.groupby('ticker').side.shift(1)
fd['days_since_sig'] = (fd.dt - fd.prev_dt).dt.days.fillna(9999)
fd['n_sig_90d'] = fd.groupby('ticker').dt.transform(lambda s: s.apply(lambda x: ((s < x) & (s >= x - pd.Timedelta(days=90))).sum()))
feat = feat.merge(fd[['date', 'ticker', 'days_since_sig', 'prev_side', 'n_sig_90d']], on=['date', 'ticker'], how='left')
feat['same_side_as_prev'] = (feat.side == feat.prev_side).astype(int)

d = r.merge(feat, on=K, how='inner')
d['stock_px'] = d['entry']
d['prem_pct'] = d.entry_px / d.stock_px * 100
d['ivp'] = d.prem_pct / np.sqrt(d.dte.clip(lower=1) / 365)
d['mny'] = np.where(d.side == 'CALL', 1, -1) * (d.stock_px - d.strike) / d.stock_px * 100
d['year'] = d.date.str[:4]
d['dt'] = pd.to_datetime(d.date)
dates = np.sort(d.date.unique())
cut = dates[int(len(dates) * 2 / 3)]
d['part'] = np.where(d.date < cut, 'fit', 'chk')
print('days', len(dates), 'cut', cut, 'rows', len(d))

EXITS = {'T13S25': 'T13/S25_s__ret', 'MOM1': 'MOM1_s__ret', 'MOM2': 'MOM2_s__ret', 'TRAIL15_10': 'TRAIL15/10_s__ret'}
EXITS_NS = {'T13S25': 'T13/S25__ret', 'MOM1': 'MOM1__ret', 'MOM2': 'MOM2__ret', 'TRAIL15_10': 'TRAIL15/10__ret'}
DAYS = {'T13S25': 'T13/S25_s__days', 'MOM1': 'MOM1_s__days', 'MOM2': 'MOM2_s__days', 'TRAIL15_10': 'TRAIL15/10_s__days'}


def causal_hist(dp, ex):
    """For each row: stats of earlier trades (same profile & exit) whose exit (date + ceil(days)+1 cal days) < this date."""
    ret = dp[EXITS[ex]].values - 2.5
    exit_dt = dp.dt.values + pd.to_timedelta(np.ceil(dp[DAYS[ex]].fillna(0).values) + 1, unit='D').values
    order = np.argsort(exit_dt)
    ex_sorted = exit_dt[order]
    out = {k: np.full(len(dp), np.nan) for k in ['tk_n', 'tk_mean', 'tk_win', 'tks_mean', 'glob50']}
    tick = dp.ticker.values; side = dp.side.values; ent = dp.dt.values
    # process by entry date
    for dte in np.unique(ent):
        idx = np.where(ent == dte)[0]
        k = np.searchsorted(ex_sorted, dte, side='left')     # exits strictly before entry date
        past = order[:k]
        if k:
            last = past[np.argsort(exit_dt[past])][-50:]
            out['glob50'][idx] = ret[last].mean()
        pt = tick[past]; pr = ret[past]; ps = side[past]
        for i in idx:
            mk = pt == tick[i]
            n = mk.sum()
            out['tk_n'][i] = n
            if n:
                out['tk_mean'][i] = pr[mk].mean(); out['tk_win'][i] = (pr[mk] > 0).mean()
                ms = mk & (ps == side[i])
                if ms.any():
                    out['tks_mean'][i] = pr[ms].mean()
    return out


def wilson(k, n, z=1.96):
    if n == 0:
        return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (100 * (c - h), 100 * (c + h))


OLD_CONT = ['atr_pct', 'opp', 'fired', 'tight', 'tod', 'entry_px', 'prem_pct', 'ivp', 'mny', 'call_share',
            'side_with_breadth', 'n_today', 'stock_px', 'dte']


def q_atoms(dp, cols, isfit, prefix=''):
    A = {}
    for c in cols:
        x = dp[c].values.astype(float)
        f = x[isfit & ~np.isnan(x)]
        if len(f) < 50:
            continue
        qs = np.unique(np.quantile(f, [.2, .4, .6, .8]))
        for q in qs:
            A[f'{c}<={q:.4g}'] = x <= q
            A[f'{c}>{q:.4g}'] = x > q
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


def new_atoms(dp, H, isfit):
    tmp = pd.DataFrame(H)
    tmp['days_since_sig'] = dp.days_since_sig.clip(upper=400).values
    tmp['n_sig_90d'] = dp.n_sig_90d.values
    A = q_atoms(tmp, ['tk_mean', 'tk_win', 'tks_mean', 'glob50', 'days_since_sig', 'n_sig_90d'], isfit)
    A['tk_new(no history)'] = (tmp.tk_n.values == 0)
    A['tk_has_history'] = (tmp.tk_n.values > 0)
    A['tk_mean>0'] = tmp.tk_mean.values > 0
    A['tk_mean<=0'] = tmp.tk_mean.values <= 0
    A['tks_mean>0'] = tmp.tks_mean.values > 0
    A['glob50>0'] = tmp.glob50.values > 0
    A['glob50<=-10'] = tmp.glob50.values <= -10
    A['same_side_as_prev_sig'] = (dp.same_side_as_prev.values == 1) & (dp.days_since_sig.values < 9999)
    A['flip_side_vs_prev_sig'] = (dp.same_side_as_prev.values == 0) & (dp.days_since_sig.values < 9999)
    A['first_ever_sig'] = dp.days_since_sig.values >= 9999
    return A


rows = []
store = {}


class Ev:
    def __init__(self, dp, ex):
        self.dp = dp; self.ex = ex
        self.di = pd.factorize(dp.date)[0]; self.nd = self.di.max() + 1
        self.isfit = (dp.part == 'fit').values
        self.raw = dp[EXITS[ex]].values
        self.ret = self.raw - 2.5
        ctrl = dp.in_control_random.values.astype(bool)
        cs = np.bincount(self.di, weights=self.ret * ctrl, minlength=self.nd)
        self.cn = np.bincount(self.di, weights=ctrl.astype(float), minlength=self.nd)
        self.cmean = np.where(self.cn > 0, cs / np.maximum(self.cn, 1), np.nan)
        self.day_chk = np.zeros(self.nd, bool); self.day_chk[self.di[~self.isfit]] = True
        self.liq = dp.bars_with_trades_pct.values >= 40

    def dd(self, m, chk=True, ret=None):
        ret = self.ret if ret is None else ret
        part = ~self.isfit if chk else self.isfit
        mm = m & part
        vs = np.bincount(self.di, weights=ret * mm, minlength=self.nd); vn = np.bincount(self.di, weights=mm.astype(float), minlength=self.nd)
        ok = (vn > 0) & (self.cn > 0) & (self.day_chk if chk else ~self.day_chk)
        return vs[ok] / vn[ok] - self.cmean[ok], int(((vn > 0) & (self.day_chk if chk else ~self.day_chk)).sum())

    def row(self, prof, fam, name, m, ret=None):
        ret = self.ret if ret is None else ret
        mf, mc = m & self.isfit, m & ~self.isfit
        nf, nc = int(mf.sum()), int(mc.sum())
        if nf < 30:
            return None
        dd, ndc = self.dd(m, True, ret)
        ddf, _ = self.dd(m, False, ret)
        if len(dd) >= 10:
            z = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd)) + 1e-12); p_norm = 1 - norm.cdf(z)
        else:
            p_norm = 1.0
        ml = mc & self.liq
        rw = dict(profile=prof, exit=self.ex, family=fam, filt=name, n_fit=nf, avg_fit=ret[mf].mean(), n_chk=nc, days_chk=ndc,
                  avg_chk=ret[mc].mean() if nc else np.nan, win_chk=100 * (ret[mc] > 0).mean() if nc else np.nan,
                  vs_ctrl_fit=ddf.mean() if len(ddf) else np.nan, vs_ctrl_chk=dd.mean() if len(dd) else np.nan,
                  p_norm_chk=p_norm, n_chk_liq40=int(ml.sum()), avg_chk_liq40=ret[ml].mean() if ml.any() else np.nan)
        rows.append(rw)
        store[(prof, self.ex, fam, name)] = (m, ret)
        return rw


MODEL_FEATS = ['atr_pct', 'opp', 'fired', 'tight', 'tod', 'wday', 'entry_px', 'prem_pct', 'ivp', 'mny', 'dte', 'is_call',
               'call_share', 'side_with_breadth', 'n_today', 'ticker_rep', 'setup_i', 'sq_green', 'sq_red', 'sq_orange', 'sq_black',
               'days_since_sig', 'n_sig_90d', 'same_side_as_prev']


def model_matrix(dp, H):
    X = pd.DataFrame({c: dp[c].values for c in MODEL_FEATS if c in dp})
    X['setup_i'] = dp.setup.astype(int).values
    for s in ['green', 'red', 'orange', 'black']:
        X[f'sq_{s}'] = (dp.sq == s).astype(int).values
    X['is_call'] = dp.is_call.values
    X['days_since_sig'] = dp.days_since_sig.clip(upper=400).values
    for k in ['tk_n', 'tk_mean', 'tk_win', 'tks_mean', 'glob50']:
        X[k] = H[k]
    for c in [c for c in dp.columns if c.startswith('in_') and 'control' not in c and 'ctl' not in c]:
        X[c] = dp[c].astype(int).values
    return X.astype(float)


def oof_fit(model_fn, X, y, dates_fit, nfold=5):
    """time-blocked OOF predictions on FIT rows (blocks of consecutive dates)."""
    ud = np.unique(dates_fit); blocks = np.array_split(ud, nfold)
    oof = np.full(len(y), np.nan)
    for b in blocks:
        te = np.isin(dates_fit, b)
        m = model_fn(); m.fit(X[~te], y[~te]); oof[te] = predict(m, X[te])
    return oof


def predict(m, X):
    return m.predict_proba(X)[:, 1] if hasattr(m, 'predict_proba') else m.predict(X)


def mk_ridge():
    from sklearn.pipeline import make_pipeline
    from sklearn.impute import SimpleImputer
    return make_pipeline(SimpleImputer(strategy='median'), StandardScaler(), Ridge(alpha=50.0))


def mk_logit():
    from sklearn.pipeline import make_pipeline
    from sklearn.impute import SimpleImputer
    return make_pipeline(SimpleImputer(strategy='median'), StandardScaler(), LogisticRegression(C=0.05, max_iter=500))


def mk_hgb():
    return HistGradientBoostingRegressor(max_depth=3, learning_rate=0.05, max_iter=150, min_samples_leaf=80, l2_regularization=1.0, random_state=0)


def mk_hgbc():
    return HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, max_iter=150, min_samples_leaf=80, l2_regularization=1.0, random_state=0)


for prof in ['A', 'B']:
    dp = d[d.profile == prof].reset_index(drop=True)
    isfit = (dp.part == 'fit').values
    OA = old_atoms(dp, isfit)
    on = list(OA); OM = np.column_stack([OA[n] for n in on])
    preds_ret = {}
    for ex in EXITS:
        ev = Ev(dp, ex)
        H = causal_hist(dp, ex)
        NA = new_atoms(dp, H, isfit)
        nn = list(NA); NM = np.column_stack([NA[n] for n in nn])
        for i, a in enumerate(nn):
            ev.row(prof, 'hist1', a, NM[:, i])
        for i, a in enumerate(nn):
            for j in range(i + 1, len(nn)):
                m = NM[:, i] & NM[:, j]
                if m.sum() in (NM[:, i].sum(), NM[:, j].sum()):
                    continue
                ev.row(prof, 'hist2', f'{a} & {nn[j]}', m)
            for j, b in enumerate(on):
                m = NM[:, i] & OM[:, j]
                if m.sum() in (NM[:, i].sum(), OM[:, j].sum()):
                    continue
                ev.row(prof, 'hist_x_old', f'{a} & {b}', m)
        # ---- ML selectors ----
        X = model_matrix(dp, H).values
        y = ev.ret; yw = (ev.ret > 0).astype(int)
        df_ = dp.date.values
        for mname, fn, target in [('ridge', mk_ridge, 'ret'), ('hgb', mk_hgb, 'ret'), ('logit', mk_logit, 'win'), ('hgbc', mk_hgbc, 'win')]:
            yy = y if target == 'ret' else yw
            yy_c = np.clip(yy, -100, 150) if target == 'ret' else yy
            oof = oof_fit(fn, X[isfit], yy_c[isfit], df_[isfit])
            m = fn(); m.fit(X[isfit], yy_c[isfit])
            pr = np.full(len(dp), np.nan); pr[isfit] = oof; pr[~isfit] = predict(m, X[~isfit])
            if mname == 'hgb':
                preds_ret[ex] = pr
            for top in [10, 20, 30, 50]:
                thr = np.quantile(oof, 1 - top / 100)
                ev.row(prof, 'ml', f'{mname}:{target}:top{top}%', pr >= thr)
        print(prof, ex, 'rows so far', len(rows), flush=True)
    # ---- meta-exit: per trade choose exit with max predicted (HGB) return; keep if max pred >= fit-OOF quantile ----
    P = np.column_stack([preds_ret[ex] for ex in EXITS])
    R = np.column_stack([dp[EXITS[ex]].values - 2.5 for ex in EXITS])
    best = np.nanargmax(P, 1); pmax = P[np.arange(len(dp)), best]; rbest = R[np.arange(len(dp)), best]
    ev = Ev(dp, 'TRAIL15_10')   # control uses TRAIL (best average baseline exit) - conservative choice stated in ledger
    for top in [10, 20, 30, 50, 100]:
        thr = np.quantile(pmax[isfit], 1 - top / 100)
        rw = ev.row(prof, 'meta_exit', f'hgb_best_exit:top{top}%', pmax >= thr, ret=rbest)
    store[('meta_raw', prof)] = (best, R)

res = pd.DataFrame(rows)
m_run = len(res)
m_bh = m_run + PRIOR
print('variations this run', m_run, 'cumulative for BH', m_bh)
F = 20000


def signflip_p(dd):
    s = rng.choice([-1.0, 1.0], size=(F, len(dd)))
    return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / (F + 1)


res['eligible'] = (res.n_chk >= 100) & (res.days_chk >= 30)
res['p_flip'] = res.p_norm_chk
evs = {}
for i in res[(res.p_norm_chk < 0.05) & res.eligible].index:
    rw = res.loc[i]
    dp = d[d.profile == rw.profile].reset_index(drop=True)
    key = (rw.profile, rw.exit)
    if key not in evs:
        evs[key] = Ev(dp, rw.exit)
    m, ret = store[(rw.profile, rw.exit, rw.family, rw.filt)]
    dd, _ = evs[key].dd(m, True, ret)
    res.at[i, 'p_flip'] = signflip_p(dd)


def bh(p, M):
    o = np.argsort(p); q = np.empty(len(p))
    q[o] = np.minimum.accumulate((p[o] * M / np.arange(1, len(p) + 1))[::-1])[::-1]
    return np.minimum(q, 1)


pe = res.p_flip.where(res.eligible, 1.0).values
res['q_bh_cum'] = bh(pe, m_bh)
res['q_bh_run'] = bh(pe, m_run)
# ML / meta families are pre-registered (few, fixed before looking at CHECK): BH within that family too
fam = res.family.isin(['ml', 'meta_exit'])
res['q_bh_mlfam'] = np.nan
res.loc[fam, 'q_bh_mlfam'] = bh(pe[fam.values], fam.sum())


def detail(rw):
    dp = d[d.profile == rw.profile].reset_index(drop=True)
    m, ret = store[(rw.profile, rw.exit, rw.family, rw.filt)]
    raw = ret + 2.5
    mc = m & (dp.part == 'chk').values
    out = {f'avg_chk_s2.5': (raw - 1.25)[mc].mean(), 'avg_chk_s5': (raw - 2.5)[mc].mean(), 'avg_chk_stress': (raw - 5)[mc].mean()}
    rr = (raw - 2.5)[mc]; w = rr > 0; k = int(w.sum()); n = len(rr)
    lo, hi = wilson(k, n)
    aw = rr[w].mean() if k else np.nan; al = rr[~w].mean() if n - k else np.nan
    out.update(win_lo=lo, win_hi=hi, avg_win=aw, avg_loss=al,
               be_win=100 * abs(al) / (aw + abs(al)) if k and n - k else np.nan,
               worst10_mean=np.sort(rr)[:max(1, n // 10)].mean() if n else np.nan,
               liq_med=np.median(dp.bars_with_trades_pct.values[mc]) if n else np.nan)
    for y in ['2024', '2025', '2026']:
        my = m & (dp.year == y).values
        out[f'avg_{y}'] = (raw - 2.5)[my].mean() if my.any() else np.nan; out[f'n_{y}'] = int(my.sum())
    return out


res['finding'] = (res.eligible & (res.avg_fit > 0) & (res.avg_chk > 0) & (res.vs_ctrl_chk > 0) & (res.q_bh_cum < 0.10))
ok = []
for i in res[res.finding].index:
    dt = detail(res.loc[i])
    if dt['avg_chk_s2.5'] > 0 and dt['avg_chk_s5'] > 0:
        ok.append(i)
res['finding'] = res.index.isin(ok)

top = pd.concat([res[res.eligible].sort_values('avg_chk', ascending=False).groupby('profile').head(10),
                 res[res.family.isin(['ml', 'meta_exit'])],
                 res[res.eligible].sort_values('p_flip').head(15), res[res.finding]]).drop_duplicates(['profile', 'exit', 'family', 'filt'])
top = top.join(pd.DataFrame([detail(rw) for _, rw in top.iterrows()], index=top.index))
res.to_csv(f'{OUT}/all_variations.csv.gz', index=False, float_format='%.4g')
top.to_csv(f'{OUT}/top.csv', index=False, float_format='%.4g')
el = res[res.eligible]
meta = dict(m_run=int(m_run), m_bh_cum=int(m_bh), cut=str(cut), n_eligible=int(len(el)),
            n_pos_fit_and_chk=int(((el.avg_fit > 0) & (el.avg_chk > 0)).sum()),
            n_pos_fit_chk_beats_ctrl=int(((el.avg_fit > 0) & (el.avg_chk > 0) & (el.vs_ctrl_chk > 0)).sum()),
            min_p_flip=float(el.p_flip.min()), min_q_cum=float(res.q_bh_cum.min()), min_q_run=float(res.q_bh_run.min()),
            min_q_mlfam=float(res.q_bh_mlfam.min()), n_findings=int(res.finding.sum()),
            by_family=res.family.value_counts().to_dict())
json.dump(meta, open(f'{OUT}/meta.json', 'w'), indent=1)
print(json.dumps(meta, indent=1))
pd.set_option('display.width', 260); pd.set_option('display.max_colwidth', 70)
cols = ['profile', 'exit', 'family', 'filt', 'n_fit', 'avg_fit', 'n_chk', 'days_chk', 'avg_chk', 'win_chk', 'vs_ctrl_chk', 'p_flip',
        'q_bh_run', 'q_bh_mlfam', 'avg_chk_liq40', 'n_chk_liq40', 'avg_chk_s2.5', 'avg_2024', 'avg_2025', 'avg_2026']
print(top[cols].to_string())
