"""Run 4 (2026-11-18 PT): NEW idea families on multi_real_results.csv (4 exits x 2 profiles), none repeated from runs 1-3:
  (a) causal ticker LIQUIDITY known at entry: mean bars_with_trades_pct of the ticker's earlier trades (same profile) whose exit is
      before this entry date, and their count.  Universe tiers U0 (all), U_liq (causal liq >= 40), U_liq30, U_hist (has history).
      Inside each non-trivial tier: every run-1 atom alone and every pair (so these are new 2- and 3-way conditions).
  (b) within-bar ranking: keep top-k signals (k=1,2,3) of the same decision bar ranked by opp / atr_pct / tight / fired (both directions).
  (c) portfolio rules: skip if the ticker already has an open position (same profile+exit); max N concurrent open positions (N=3,5,10,20).
  (d) pre-registered triples: per profile+exit the 25 run-1 atoms with best FIT avg (min 150 FIT trades) -> all triples.
  (e) cost realism: spread model fitted on the logged real bid/ask quotes (tradability_log.csv, Nov 2026) applied per trade by
      premium and DTE (exploratory cost check, reported separately; findings still require the flat 2.5%/5% rules).
Fit = first 2/3 of distinct dates, CHECK = last 1/3.  bars_with_trades_pct of the CURRENT trade is never used (measured over the hold).
Usage: python -I run4.py <dl_dir> <out_dir> <prior_cumulative_variations>"""
import sys, itertools, json
import numpy as np, pandas as pd
from scipy.stats import norm

DL, OUT, PRIOR = sys.argv[1], sys.argv[2], int(sys.argv[3])
rng = np.random.default_rng(20261118 + 4)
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
d = r.merge(feat, on=K, how='inner')
d['stock_px'] = d['entry']
d['prem_pct'] = d.entry_px / d.stock_px * 100
d['ivp'] = d.prem_pct / np.sqrt(d.dte.clip(lower=1) / 365)
d['mny'] = np.where(d.side == 'CALL', 1, -1) * (d.stock_px - d.strike) / d.stock_px * 100
d['year'] = d.date.str[:4]
d['dt'] = pd.to_datetime(d.date)
d['ent_ts'] = pd.to_datetime(d.decision_end.str[:19])
dates = np.sort(d.date.unique())
cut = dates[int(len(dates) * 2 / 3)]
d['part'] = np.where(d.date < cut, 'fit', 'chk')
print('days', len(dates), 'cut', cut, 'rows', len(d))
EXITS = {'T13S25': 'T13/S25_s__ret', 'MOM1': 'MOM1_s__ret', 'MOM2': 'MOM2_s__ret', 'TRAIL15_10': 'TRAIL15/10_s__ret'}
DAYS = {'T13S25': 'T13/S25_s__days', 'MOM1': 'MOM1_s__days', 'MOM2': 'MOM2_s__days', 'TRAIL15_10': 'TRAIL15/10_s__days'}

# ---------- (e) spread model from real logged quotes ----------
tl = pd.read_csv(f'{DL}/tradability_log.csv')
tl = tl[(tl.mid > 0) & tl.spread_pct.notna()]
X = np.column_stack([np.ones(len(tl)), np.log(tl.mid), np.log(tl.dte.clip(lower=1))])
beta = np.linalg.lstsq(X, np.log(tl.spread_pct), rcond=None)[0]
resid_sd = np.std(np.log(tl.spread_pct) - X @ beta)
print('spread model log(spread%%) = %.3f + %.3f log(mid) + %.3f log(dte); resid sd %.2f; n=%d tickers=%d' % (*beta, resid_sd, len(tl), tl.ticker.nunique()))
d['spread_est'] = np.exp(beta[0] + beta[1] * np.log(d.entry_px.clip(lower=0.05)) + beta[2] * np.log(d.dte.clip(lower=1))).clip(1, 60)


def causal_liq(dp, ex):
    """mean in-hold bars_with_trades_pct of the ticker's EARLIER trades whose exit (date+ceil(days)+1 cal days) < entry date."""
    liq = dp.bars_with_trades_pct.values
    exit_dt = dp.dt.values + pd.to_timedelta(np.ceil(dp[DAYS[ex]].fillna(0).values) + 1, unit='D').values
    order = np.argsort(exit_dt); exs = exit_dt[order]
    tick = dp.ticker.values; ent = dp.dt.values
    n = np.zeros(len(dp)); mu = np.full(len(dp), np.nan)
    for dte in np.unique(ent):
        idx = np.where(ent == dte)[0]
        k = np.searchsorted(exs, dte, side='left'); past = order[:k]
        if not k:
            continue
        s = pd.Series(liq[past]).groupby(tick[past]).agg(['mean', 'size'])
        for i in idx:
            if tick[i] in s.index:
                mu[i] = s.at[tick[i], 'mean']; n[i] = s.at[tick[i], 'size']
    return mu, n


def wilson(k, n, z=1.96):
    if n == 0:
        return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (100 * (c - h), 100 * (c + h))


OLD_CONT = ['atr_pct', 'opp', 'fired', 'tight', 'tod', 'entry_px', 'prem_pct', 'ivp', 'mny', 'call_share',
            'side_with_breadth', 'n_today', 'stock_px', 'dte']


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
        self.real_cost = dp.spread_est.values / 2

    def dd(self, m, chk=True):
        part = ~self.isfit if chk else self.isfit
        mm = m & part
        vs = np.bincount(self.di, weights=self.ret * mm, minlength=self.nd); vn = np.bincount(self.di, weights=mm.astype(float), minlength=self.nd)
        dmask = self.day_chk if chk else ~self.day_chk
        ok = (vn > 0) & (self.cn > 0) & dmask
        return vs[ok] / vn[ok] - self.cmean[ok], int(((vn > 0) & dmask).sum())

    def row(self, prof, fam, name, m):
        mf, mc = m & self.isfit, m & ~self.isfit
        nf, nc = int(mf.sum()), int(mc.sum())
        if nf < 30:
            return None
        dd, ndc = self.dd(m, True); ddf, _ = self.dd(m, False)
        p_norm = 1 - norm.cdf(dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd)) + 1e-12)) if len(dd) >= 10 else 1.0
        ml = mc & self.liq
        rw = dict(profile=prof, exit=self.ex, family=fam, filt=name, n_fit=nf, avg_fit=self.ret[mf].mean(), n_chk=nc, days_chk=ndc,
                  avg_chk=self.ret[mc].mean() if nc else np.nan, win_chk=100 * (self.ret[mc] > 0).mean() if nc else np.nan,
                  vs_ctrl_fit=ddf.mean() if len(ddf) else np.nan, vs_ctrl_chk=dd.mean() if len(dd) else np.nan, p_norm_chk=p_norm,
                  avg_chk_realspread=(self.raw - self.real_cost)[mc].mean() if nc else np.nan,
                  n_chk_liq40=int(ml.sum()), avg_chk_liq40=self.ret[ml].mean() if ml.any() else np.nan)
        rows.append(rw); store[(prof, self.ex, fam, name)] = m
        return rw


def open_positions_rule(dp, ex, maxpos=None, no_dup_ticker=False):
    """Walk signals in time order; a position is open from entry until entry + days (trading-day units approximated as
    calendar days * 7/5).  Causal: uses only positions taken earlier."""
    order = np.argsort(dp.ent_ts.values, kind='stable')
    days = dp[DAYS[ex]].fillna(0).values
    ent = dp.ent_ts.values
    close = ent + pd.to_timedelta(days * 7 / 5, unit='D').values
    keep = np.zeros(len(dp), bool); openl = []
    tick = dp.ticker.values
    for i in order:
        openl = [j for j in openl if close[j] > ent[i]]
        if maxpos is not None and len(openl) >= maxpos:
            continue
        if no_dup_ticker and any(tick[j] == tick[i] for j in openl):
            continue
        keep[i] = True; openl.append(i)
    return keep


for prof in ['A', 'B']:
    dp = d[d.profile == prof].reset_index(drop=True)
    isfit = (dp.part == 'fit').values
    OA = old_atoms(dp, isfit); on = list(OA); OM = np.column_stack([OA[n] for n in on])
    for ex in EXITS:
        ev = Ev(dp, ex)
        mu, nh = causal_liq(dp, ex)
        cur = dp.bars_with_trades_pct.values
        ok = ~np.isnan(mu)
        print(prof, ex, 'corr(causal ticker liq, in-hold liq)=%.2f n=%d' % (np.corrcoef(mu[ok], cur[ok])[0, 1], ok.sum()), flush=True)
        # (a) liquidity atoms and tiers
        LA = {}
        for thr in [20, 30, 40, 50, 60]:
            LA[f'cliq>={thr}'] = np.nan_to_num(mu, nan=-1) >= thr
            LA[f'cliq<{thr}'] = (np.nan_to_num(mu, nan=999) < thr)
        LA['c_hist>=3'] = nh >= 3; LA['c_hist>=10'] = nh >= 10
        for a, m in LA.items():
            ev.row(prof, 'liq1', a, m)
        for tier in ['cliq>=40', 'cliq>=30', 'c_hist>=3']:
            U = LA[tier]
            for i, a in enumerate(on):
                ev.row(prof, 'liqtier1', f'[{tier}] {a}', U & OM[:, i])
            for i, j in itertools.combinations(range(len(on)), 2):
                m = U & OM[:, i] & OM[:, j]
                if m.sum() < 30:
                    continue
                ev.row(prof, 'liqtier2', f'[{tier}] {on[i]} & {on[j]}', m)
        # (b) within-bar ranking
        grp = dp.groupby('decision_end')
        for col in ['opp', 'atr_pct', 'tight', 'fired', 'prem_pct']:
            for asc in [False, True]:
                rk = grp[col].rank(ascending=asc, method='first').values
                for k in [1, 2, 3]:
                    ev.row(prof, 'barrank', f'top{k}_by_{col}_{"low" if asc else "high"}', rk <= k)
        # (c) portfolio rules
        ev.row(prof, 'portfolio', 'no_dup_open_ticker', open_positions_rule(dp, ex, None, True))
        for N in [3, 5, 10, 20]:
            ev.row(prof, 'portfolio', f'max_open={N}', open_positions_rule(dp, ex, N, False))
            ev.row(prof, 'portfolio', f'max_open={N}&no_dup', open_positions_rule(dp, ex, N, True))
        # (d) pre-registered triples on top-25 FIT atoms
        fa = [(ev.ret[OM[:, i] & isfit].mean(), i) for i in range(len(on)) if (OM[:, i] & isfit).sum() >= 150]
        top25 = [i for _, i in sorted(fa, reverse=True)[:25]]
        for i, j, k in itertools.combinations(top25, 3):
            m = OM[:, i] & OM[:, j] & OM[:, k]
            if m.sum() < 30:
                continue
            ev.row(prof, 'triple_pre', f'{on[i]} & {on[j]} & {on[k]}', m)
        print(prof, ex, 'rows so far', len(rows), flush=True)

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


res['eligible'] = (res.n_chk >= 100) & (res.days_chk >= 30)
res['p_flip'] = res.p_norm_chk
evs = {}
for i in res[(res.p_norm_chk < 0.05) & res.eligible].index:
    rw = res.loc[i]; key = (rw.profile, rw.exit)
    if key not in evs:
        evs[key] = Ev(d[d.profile == rw.profile].reset_index(drop=True), rw.exit)
    dd, _ = evs[key].dd(store[(rw.profile, rw.exit, rw.family, rw.filt)], True)
    res.at[i, 'p_flip'] = signflip_p(dd)
pe = res.p_flip.where(res.eligible, 1.0).values
res['q_bh_cum'] = bh(pe, m_bh); res['q_bh_run'] = bh(pe, m_run)
pre = res.family.isin(['barrank', 'portfolio', 'liq1'])
res['q_bh_prefam'] = np.nan
res.loc[pre, 'q_bh_prefam'] = bh(pe[pre.values], pre.sum())


def detail(rw):
    dp = d[d.profile == rw.profile].reset_index(drop=True)
    m = store[(rw.profile, rw.exit, rw.family, rw.filt)]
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


res['finding'] = (res.eligible & (res.avg_fit > 0) & (res.avg_chk > 0) & (res.vs_ctrl_chk > 0) & (res.q_bh_cum < 0.10))
ok = [i for i in res[res.finding].index if (lambda t: t['avg_chk_s2.5'] > 0 and t['avg_chk_s5'] > 0)(detail(res.loc[i]))]
res['finding'] = res.index.isin(ok)
el = res[res.eligible]
both = el[(el.avg_fit > 0) & (el.avg_chk > 0)]
top = pd.concat([el.sort_values('avg_chk', ascending=False).groupby(['profile', 'family']).head(3),
                 res[res.family.isin(['liq1', 'barrank', 'portfolio'])],
                 el.sort_values('p_flip').head(15), both.sort_values('p_flip').head(40), res[res.finding]]).drop_duplicates(['profile', 'exit', 'family', 'filt'])
top = top.join(pd.DataFrame([detail(rw) for _, rw in top.iterrows()], index=top.index))
top.to_csv(f'{OUT}/top.csv', index=False, float_format='%.4g')
# baselines with the real-quote spread model
bl = []
for prof in ['A', 'B']:
    dp = d[d.profile == prof]
    for ex in EXITS:
        for part in ['fit', 'chk']:
            q = dp[dp.part == part]; raw = q[EXITS[ex]]
            bl.append(dict(profile=prof, exit=ex, part=part, n=len(q), avg_s5=(raw - 2.5).mean(), avg_realspread=(raw - q.spread_est / 2).mean(),
                           med_spread_est=q.spread_est.median(), win_s5=100 * ((raw - 2.5) > 0).mean()))
bl = pd.DataFrame(bl); bl.to_csv(f'{OUT}/baselines_realspread.csv', index=False, float_format='%.4g')
meta = dict(m_run=int(m_run), m_bh_cum=int(m_bh), cut=str(cut), n_eligible=int(len(el)), n_pos_fit_and_chk=int(len(both)),
            n_pos_fit_chk_beats_ctrl=int((both.vs_ctrl_chk > 0).sum()), min_p_flip=float(el.p_flip.min()),
            min_q_cum=float(res.q_bh_cum.min()), min_q_run=float(res.q_bh_run.min()), min_q_prefam=float(res.q_bh_prefam.min()),
            n_findings=int(res.finding.sum()), by_family=res.family.value_counts().to_dict(),
            spread_model=dict(b0=float(beta[0]), b_logmid=float(beta[1]), b_logdte=float(beta[2]), resid_sd=float(resid_sd), n=int(len(tl))),
            pos_both_by_family=both.family.value_counts().to_dict(), elig_by_family=el.family.value_counts().to_dict())
json.dump(meta, open(f'{OUT}/meta.json', 'w'), indent=1)
res.to_csv(f'{OUT}/all_variations.csv.gz', index=False, float_format='%.4g')
print(json.dumps(meta, indent=1))
pd.set_option('display.width', 280); pd.set_option('display.max_colwidth', 70)
print(bl.to_string())
cols = ['profile', 'exit', 'family', 'filt', 'n_fit', 'avg_fit', 'n_chk', 'days_chk', 'avg_chk', 'win_chk', 'vs_ctrl_chk', 'p_flip',
        'q_bh_run', 'avg_chk_realspread', 'avg_chk_liq40', 'n_chk_liq40', 'avg_2024', 'avg_2025', 'avg_2026']
print(top[cols].to_string())
