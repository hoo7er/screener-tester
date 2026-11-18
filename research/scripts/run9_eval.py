"""Run 9 eval (derived from run8_eval.py). NEW this run: sector atoms (run9_build.py -> sector_feats.csv), VT vol-scaled trail exits
(exits9.pkl), and a stricter SIDE-MATCHED control (random-control entries of the same side on the same day) reported next to the
usual same-day control; a finding must beat both. Usage: python -I run9_eval.py <dl> <out> <prior_cum> <work> <big>
--- run 8 doc: Run 8 step 3 (derived from run7_eval.py): new exits (run8_exits.py) and new atoms from multi_iv_features / multi_early_features / multi_volume_features.\nOriginal run-7 doc: evaluate the real-path exit grid (run7_exits.py: 466 exits incl. the Colab's 35 scenarios) alone, with every
entry atom (run-1 atoms + NEW stock-bar atoms from multi_stock_bars: gap, intraday move, prior-day / 5-day / 20-day return,
position in 20-day range, day range, relative volume (bar and cumulative), equal-weight 49-ticker market move and breadth,
relative strength vs that market, and pre-entry option-bar count / volume over the prior 4 days = causal contract liquidity),
and -- pre-registered -- the 5 exits per profile with the best FIT all-entry average x every atom pair.
Fit = first 2/3 of distinct dates, CHECK = last 1/3.  traded_pct (in-hold liquidity) is never a filter.
Usage: python -I run7_eval.py <dl_dir> <out_dir> <prior_cum> <work_dir> <big_dir>"""
import sys, itertools, json, warnings
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
from scipy.stats import norm

DL, OUT, PRIOR, WK, BIG = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5]
rng = np.random.default_rng(20261118 + 9)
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

# ---- run 7 additions: real-path exits + stock-bar features
t7 = pd.read_csv(f'{BIG}/cell37_scenario_trades.csv', usecols=K + ['profile', 'traded_pct'])
t7['row'] = np.arange(len(t7))
X = pd.read_pickle(f'{WK}/exits.pkl').merge(pd.read_pickle(f'{WK}/exits8.pkl'), on='row').merge(pd.read_pickle(f'{WK}/exits9.pkl'), on='row')
NEW_EX = [c for c in pd.read_pickle(f'{WK}/exits9.pkl').columns if c != 'row']
SF = pd.read_csv(f'{WK}/stock_feats.csv'); SF['row'] = np.arange(len(SF))
SECF = pd.read_csv(f'{WK}/sector_feats.csv'); SECF['row'] = np.arange(len(SECF))
t7 = t7.merge(SF, on='row').merge(SECF, on='row').merge(X, on='row')
EXITS = [c for c in X.columns if c != 'row']
d = d.merge(t7, on=K + ['profile'], how='inner')
d['log_pre_vol'] = np.log1p(d.pre_vol)
# ---- run 8: new feature files (real BS IV / RV20, early-phase squeeze geometry, volume confirmation)
iv = pd.read_csv(f'{DL}/multi_iv_features.csv', usecols=K + ['profile', 'iv', 'rv20', 'ivrv']).rename(columns={'ivrv': 'ivrv_bs'})
ea = pd.read_csv(f'{DL}/multi_early_features.csv').drop_duplicates(K)
vo = pd.read_csv(f'{DL}/multi_volume_features.csv', usecols=K + ['adv_usd', 'rvol_fire', 'confirmed']).drop_duplicates(K)
d = d.merge(iv, on=K + ['profile'], how='left').merge(ea[K + ['phase', 'comp_bars', 'stretch_atr', 'ext_pct', 'sq_calc']], on=K, how='left').merge(vo, on=K, how='left')
d['iv_minus_rv'] = d.iv - d.rv20
d['log_adv'] = np.log10(d.adv_usd)
d['abs_stretch'] = d.stretch_atr.abs()
# causal ticker IV rank: share of the ticker's earlier-date signals (same profile) with lower IV
d = d.sort_values(['profile', 'ticker', 'date', 'tod']).reset_index(drop=True)
ivr = np.full(len(d), np.nan)
for (pf, tk), g in d.groupby(['profile', 'ticker']):
    ivs = g.iv.values; ds = g.date.values; idx = g.index.values
    for k in range(len(g)):
        prev = ivs[ds < ds[k]]
        if len(prev) >= 5:
            ivr[idx[k]] = (prev < ivs[k]).mean()
d['iv_rank_tk'] = ivr
dmiv = d.groupby(['profile', 'date']).iv.mean()
d['iv_vs_day'] = d.iv / d.set_index(['profile', 'date']).index.map(dmiv).values
print('run8 features joined; iv nan', d.iv.isna().mean(), 'phase', d.phase.value_counts().to_dict(), flush=True)
print('joined rows', len(d), 'exits', len(EXITS), flush=True)
STK_CONT = ['gap', 'intraday', 'prev_ret', 'ret5', 'ret20', 'pos20', 'dayrange_atr', 'rvol_bar', 'rvol_day', 'mkt_intraday',
            'mkt_breadth_side', 'rel_strength', 'pre_bars', 'log_pre_vol']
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
        self.raw = dp[ex].values; self.ret = self.raw - 2.5
        self.ok = ~np.isnan(self.raw); self.r0 = np.nan_to_num(self.ret)
        ctrl = dp.in_control_random.values.astype(bool) & self.ok
        cs = np.bincount(self.di, weights=self.r0 * ctrl, minlength=self.nd)
        self.cn = np.bincount(self.di, weights=ctrl.astype(float), minlength=self.nd)
        self.cmean = np.where(self.cn > 0, cs / np.maximum(self.cn, 1), np.nan)
        self.day_chk = np.zeros(self.nd, bool); self.day_chk[self.di[~self.isfit]] = True
        self.liq = dp.traded_pct.values >= 40
        # side-matched control: per (day, side) control mean
        self.sd = self.di * 2 + (dp.side.values == 'CALL'); nsd = self.nd * 2
        cs2 = np.bincount(self.sd, weights=self.r0 * ctrl, minlength=nsd); self.cn2 = np.bincount(self.sd, weights=ctrl.astype(float), minlength=nsd)
        self.cmean2 = np.where(self.cn2 > 0, cs2 / np.maximum(self.cn2, 1), np.nan)
        self.sd_chk = np.repeat(self.day_chk, 2)

    def dd_side(self, m, chk=True):
        """per-day mean over (day, side) cells of (selected mean - same-side control mean), cells weighted by selected count."""
        part = ~self.isfit if chk else self.isfit
        mm = m & part & self.ok; nsd = self.nd * 2
        vs = np.bincount(self.sd, weights=self.r0 * mm, minlength=nsd); vn = np.bincount(self.sd, weights=mm.astype(float), minlength=nsd)
        okc = (vn > 0) & (self.cn2 > 0) & (self.sd_chk if chk else ~self.sd_chk)
        diff = np.zeros(nsd); diff[okc] = (vs[okc] / vn[okc] - self.cmean2[okc]) * vn[okc]
        dsum = diff.reshape(-1, 2).sum(1); dn = (vn * okc).reshape(-1, 2).sum(1)
        k = dn > 0
        return dsum[k] / dn[k]

    def dd(self, m, chk=True):
        part = ~self.isfit if chk else self.isfit
        mm = m & part & self.ok
        vs = np.bincount(self.di, weights=self.r0 * mm, minlength=self.nd); vn = np.bincount(self.di, weights=mm.astype(float), minlength=self.nd)
        dmask = self.day_chk if chk else ~self.day_chk
        ok = (vn > 0) & (self.cn > 0) & dmask
        return vs[ok] / vn[ok] - self.cmean[ok], int(((vn > 0) & dmask).sum())

    def row(self, prof, fam, name, m, minfit=30):
        m = m & self.ok
        mf, mc = m & self.isfit, m & ~self.isfit
        nf, nc = int(mf.sum()), int(mc.sum())
        if nf < minfit:
            return None
        dd, ndc = self.dd(m, True); ddf, _ = self.dd(m, False)
        p_norm = 1 - norm.cdf(dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd)) + 1e-12)) if len(dd) >= 10 else 1.0
        ml = mc & self.liq
        d2 = self.dd_side(m, True); d2f = self.dd_side(m, False)
        p2 = 1 - norm.cdf(d2.mean() / (d2.std(ddof=1) / np.sqrt(len(d2)) + 1e-12)) if len(d2) >= 10 else 1.0
        rw = dict(vs_side_fit=d2f.mean() if len(d2f) else np.nan, vs_side_chk=d2.mean() if len(d2) else np.nan, p_norm_side=p2,
                  win_fit=100 * (self.ret[mf] > 0).mean(),profile=prof, exit=self.ex, family=fam, filt=name, n_fit=nf, avg_fit=self.ret[mf].mean(), n_chk=nc, days_chk=ndc,
                  avg_chk=self.ret[mc].mean() if nc else np.nan, win_chk=100 * (self.ret[mc] > 0).mean() if nc else np.nan,
                  vs_ctrl_fit=ddf.mean() if len(ddf) else np.nan, vs_ctrl_chk=dd.mean() if len(dd) else np.nan, p_norm_chk=p_norm,
                  n_chk_liq40=int(ml.sum()), avg_chk_liq40=self.ret[ml].mean() if ml.any() else np.nan)
        rows.append(rw); store[(prof, self.ex, fam, name)] = (np.packbits(m), len(m), id(self.dp))
        return rw




SEC_CONT = ['sec_intraday', 'sec_prev', 'sec_ret5', 'rs_sec', 'rs_sec5', 'sec_breadth', 'sec_vs_mkt', 'sec_sig_same', 'sec_sig_opp']
def new_atoms(dp, isfit):
    """run 9: sector atoms"""
    A = q_atoms(dp, SEC_CONT, isfit)
    for v in dp.sector.dropna().unique():
        if (dp.sector == v).sum() >= 100: A[f'sector={v}'] = (dp.sector == v).values
    A['non_tech'] = (dp.sector != 'Technology').values
    A['sec_with'] = dp.sec_intraday.values > 0; A['sec_against'] = dp.sec_intraday.values < 0
    A['sec_with_rs_pos'] = (dp.sec_intraday.values > 0) & (dp.rs_sec.values > 0)
    A['sec_with_rs_neg'] = (dp.sec_intraday.values > 0) & (dp.rs_sec.values < 0)
    A['sec_against_rs_pos'] = (dp.sec_intraday.values < 0) & (dp.rs_sec.values > 0)
    A['sec_lead_mkt'] = dp.sec_vs_mkt.values > 0
    A['lone_in_sector'] = (dp.sec_sig_same.values == 0) & (dp.sec_sig_opp.values == 0)
    A['sector_cluster3'] = dp.sec_sig_same.values >= 3
    A['sector_conflict'] = dp.sec_sig_opp.values > dp.sec_sig_same.values
    A['sec_prev_with'] = dp.sec_prev.values > 0; A['sec5_with'] = dp.sec_ret5.values > 0
    return A


def stk_atoms(dp, isfit):
    A = q_atoms(dp, STK_CONT, isfit)
    A['gap_with'] = dp.gap.values > 0.5; A['gap_against'] = dp.gap.values < -0.5
    A['mkt_with'] = dp.mkt_intraday.values > 0; A['mkt_against'] = dp.mkt_intraday.values < 0
    A['rs_and_mkt_with'] = (dp.rel_strength.values > 0) & (dp.mkt_intraday.values > 0)
    A['no_pre_bars'] = dp.pre_bars.values == 0
    return A


DPS = {}
for prof in ['A', 'B']:
    dp = d[d.profile == prof].sort_values(['date', 'tod']).reset_index(drop=True); DPS[id(dp)] = dp
    isfit = (dp.part == 'fit').values
    OA = old_atoms(dp, isfit); OA.update(stk_atoms(dp, isfit)); NA = new_atoms(dp, isfit)
    on, nn = list(OA), list(NA)
    OM = np.column_stack([OA[n] for n in on]); NM = np.column_stack([NA[n] for n in nn])
    print(prof, 'old atoms', len(on), 'new atoms', len(nn), flush=True)
    fitavg = {}
    # (1) new exits alone and (2) x every old/stock atom and every new atom
    for ex in EXITS:
        ev = Ev(dp, ex)
        if ex in NEW_EX:
            rw = ev.row(prof, 'newexit_all', 'all', np.ones(len(dp), bool))
            fitavg[ex] = rw['avg_fit'] if rw and np.isfinite(rw['avg_fit']) else -1e9
            for i, a in enumerate(on):
                ev.row(prof, 'newexit_x_oldatom', a, OM[:, i])
        else:
            rw = ev.row(prof, 'oldexit_all_sidectrl', 'all', np.ones(len(dp), bool))
            fitavg[ex] = rw['avg_fit'] if rw and np.isfinite(rw['avg_fit']) else -1e9
        # every exit (old + new) x every sector atom
        for i, a in enumerate(nn):
            ev.row(prof, 'exit_x_sectoratom', a, NM[:, i])
    print(prof, 'singles done', len(rows), flush=True)
    # (4) pre-registered by FIT only: PLAN + Colab TRAIL15/10 + top-3 FIT old exits + top-3 FIT new exits -> new atom x (old|new atom) pairs
    old_ex = [x for x in EXITS if x not in NEW_EX]
    sel = ['C37|PLAN T13/S25', 'C37|TRAIL15/10'] + sorted(old_ex, key=lambda x: -fitavg[x])[:2] + sorted(NEW_EX, key=lambda x: -fitavg[x])[:2]
    sel = list(dict.fromkeys(sel))
    print(prof, 'pair exits', sel, flush=True)
    for ex in sel:
        ev = Ev(dp, ex)
        for i in range(len(nn)):
            for j in range(len(on)):
                m = NM[:, i] & OM[:, j]
                if m.sum() >= 30:
                    ev.row(prof, 'sel_exit_x_sector_old_pair', f'{nn[i]} & {on[j]}', m)
            for j in range(i + 1, len(nn)):
                m = NM[:, i] & NM[:, j]
                if m.sum() >= 30:
                    ev.row(prof, 'sel_exit_x_sector_sector_pair', f'{nn[i]} & {nn[j]}', m)
        print(prof, ex, 'pairs done', len(rows), flush=True)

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


res['mtf'] = False
res['eligible'] = (res.n_chk >= 100) & (res.days_chk >= 30)
res['p_flip'] = res.p_norm_chk
EVC = {}
for i in res[(res.p_norm_chk < 0.05) & ((res.n_chk >= 100) | res.mtf)].index:
    rw = res.loc[i]; pm, ln, did = store[(rw.profile, rw.exit, rw.family, rw.filt)]; m = np.unpackbits(pm)[:ln].astype(bool)
    key = (did, rw.exit)
    if key not in EVC:
        EVC[key] = Ev(DPS[did], rw.exit)
    dd, _ = EVC[key].dd(m, True)
    res.at[i, 'p_flip'] = signflip_p(dd)
pe = res.p_flip.where(res.eligible, 1.0).fillna(1.0).values
res['q_bh_cum'] = bh(pe, m_bh); res['q_bh_run'] = bh(pe, m_run)
st = (res.family == 'newexit_all').values
res['q_bh_exitonly'] = np.nan
if st.any():
    res.loc[st, 'q_bh_exitonly'] = bh(pe[st], st.sum())
res['q_bh_mtf'] = np.nan


def detail(rw):
    pm, ln, did = store[(rw.profile, rw.exit, rw.family, rw.filt)]; m = np.unpackbits(pm)[:ln].astype(bool)
    dp = DPS[did]
    raw = dp[rw.exit].values
    mc = m & (dp.part == 'chk').values & ~np.isnan(raw)
    out = {'avg_chk_s2.5': (raw - 1.25)[mc].mean(), 'avg_chk_s5': (raw - 2.5)[mc].mean(), 'avg_chk_stress': (raw - 5)[mc].mean()}
    rr = (raw - 2.5)[mc]; w = rr > 0; k = int(w.sum()); n = len(rr)
    lo, hi = wilson(k, n)
    aw = rr[w].mean() if k else np.nan; al = rr[~w].mean() if n - k else np.nan
    out.update(win_lo=lo, win_hi=hi, avg_win=aw, avg_loss=al, be_win=100 * abs(al) / (aw + abs(al)) if k and n - k else np.nan,
               worst10_mean=np.sort(rr)[:max(1, n // 10)].mean() if n else np.nan,
               liq_med=np.nanmedian(dp.traded_pct.values[mc & ~np.isnan(raw)]) if n else np.nan)
    for y in ['2024', '2025', '2026']:
        my = m & (dp.year == y).values & ~np.isnan(raw)
        out[f'avg_{y}'] = (raw - 2.5)[my].mean() if my.any() else np.nan; out[f'n_{y}'] = int(my.sum())
    return out


res['finding'] = (res.eligible & ~res.mtf & (res.avg_fit > 0) & (res.avg_chk > 0) & (res.vs_ctrl_chk > 0) & (res.vs_side_chk > 0) & (res.q_bh_cum < 0.10))
ok = [i for i in res[res.finding].index if (lambda t: t['avg_chk_s2.5'] > 0 and t['avg_chk_s5'] > 0)(detail(res.loc[i]))]
res['finding'] = res.index.isin(ok)
el = res[res.eligible & ~res.mtf]
both = el[(el.avg_fit > 0) & (el.avg_chk > 0)]
both_side = both[(both.vs_side_fit > 0) & (both.vs_side_chk > 0) & (both.vs_ctrl_chk > 0)]
mtr = res[res.mtf & (res.n_chk >= 60)]
mboth = mtr[(mtr.avg_fit > 0) & (mtr.avg_chk > 0)]
top = pd.concat([el.sort_values('avg_chk', ascending=False).groupby(['profile', 'family']).head(3),
                 res[res.family.isin(['newexit_all', 'oldexit_all_sidectrl'])], both_side.sort_values('p_norm_side').head(40),
                 el.sort_values('p_flip').head(15), both.sort_values('p_flip').head(40),
                 mboth.sort_values('p_flip').head(30), res[res.finding]]).drop_duplicates(['profile', 'exit', 'family', 'filt'])
top = top.join(pd.DataFrame([detail(rw) for _, rw in top.iterrows()], index=top.index))
top.to_csv(f'{OUT}/top.csv', index=False, float_format='%.4g')
meta = dict(m_run=int(m_run), m_bh_cum=int(m_bh), cut=str(cut), n_eligible=int(len(el)), n_pos_fit_and_chk=int(len(both)),
            n_pos_fit_chk_beats_ctrl=int((both.vs_ctrl_chk > 0).sum()), n_pos_beats_both_ctrls_fit_chk=int(len(both_side)), min_p_side_bothside=float(both_side.p_norm_side.min()) if len(both_side) else None, min_p_flip=float(el.p_flip.min()),
            min_q_cum=float(res.q_bh_cum.min()), min_q_run=float(res.q_bh_run.min()), min_q_exitonly=float(res.q_bh_exitonly.min()) if st.any() else None, n_exitonly=int(st.sum()),
            n_mtf=int(res.mtf.sum()), n_mtf_chk60=int(len(mtr)), n_mtf_pos_both=int(len(mboth)),
            min_p_mtf=float(mtr.p_flip.min()) if len(mtr) else None,
            n_findings=int(res.finding.sum()), by_family=res.family.value_counts().to_dict(),
            pos_both_by_family=both.family.value_counts().to_dict(), elig_by_family=el.family.value_counts().to_dict())
json.dump(meta, open(f'{OUT}/meta.json', 'w'), indent=1)
res.to_csv(f'{OUT}/all_variations.csv.gz', index=False, float_format='%.4g')
print(json.dumps(meta, indent=1))
pd.set_option('display.width', 300); pd.set_option('display.max_colwidth', 70)
cols = ['profile', 'exit', 'family', 'filt', 'n_fit', 'avg_fit', 'n_chk', 'days_chk', 'avg_chk', 'win_chk', 'vs_ctrl_chk', 'vs_side_chk', 'p_flip',
        'q_bh_run', 'avg_chk_liq40', 'n_chk_liq40', 'avg_2024', 'avg_2025', 'avg_2026', 'worst10_mean']
print(top[cols].to_string())
