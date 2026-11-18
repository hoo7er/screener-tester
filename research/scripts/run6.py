"""Run 6 (2026-11-18 06:xx PT): NEW idea families, none repeated from runs 1-5.
  (a) calendar atoms: monthly-opex week, calendar days to the 3rd-Friday opex, day-of-month bucket, first/last 3 days of month,
      quarter, contract expiry weekday, A/B hold would cross a weekend within 2 days (entry weekday >= Thu).
  (b) decision-bar breadth (known at bar close): signals in the same 15-min bar, same-side signals in that bar, side share in the bar,
      bar ATR dispersion; prior signal-day breadth (count, call share) and whether the side agrees with the prior-day majority (causal).
  (c) each new atom x every run-1 atom, and pairs of new atoms.
  (d) pre-registered stability selection: atoms/pairs (old+new) that beat control in EACH of 3 fit sub-blocks and have fit avg > 0;
      BH also computed within that small selected set.
Fit = first 2/3 of distinct dates, CHECK = last 1/3.  Exits: the 4 stored strict-fill exits.
Usage: python -I run6.py <dl_dir> <out_dir> <prior_cumulative_variations>"""
import sys, itertools, json
import numpy as np, pandas as pd
from scipy.stats import norm

DL, OUT, PRIOR = sys.argv[1], sys.argv[2], int(sys.argv[3])
rng = np.random.default_rng(20261118 + 6)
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
BASE_EXITS = ['T13S25', 'MOM1', 'MOM2', 'TRAIL15_10']


# (a) calendar
dt = pd.to_datetime(d.date)
def third_friday(y, m):
    x = pd.Timestamp(year=y, month=m, day=1); off = (4 - x.weekday()) % 7
    return x + pd.Timedelta(days=off + 14)
tf = np.array([third_friday(a.year, a.month) for a in dt])
tf_next = np.array([third_friday((a + pd.offsets.MonthBegin(1)).year, (a + pd.offsets.MonthBegin(1)).month) for a in dt])
tfd = pd.to_datetime(pd.Series(tf)); tfn = pd.to_datetime(pd.Series(tf_next))
days_to = (tfd.values - dt.values) / np.timedelta64(1, 'D')
days_to = np.where(days_to < 0, (tfn.values - dt.values) / np.timedelta64(1, 'D'), days_to)
d['days_to_opex'] = days_to
d['opex_week'] = (days_to <= 4).astype(int)
d['dom'] = dt.dt.day.values
d['month_start3'] = (d.dom <= 3).astype(int)
d['month_end3'] = (dt.dt.days_in_month.values - d.dom <= 2).astype(int)
d['quarter'] = dt.dt.quarter.values
d['exp_wd'] = pd.to_datetime(d.expiry).dt.weekday.values
d['wd'] = dt.dt.weekday.values
d['wkend_soon'] = (d.wd >= 3).astype(int)
# (b) bar breadth
bk = ['profile', 'date', 'decision_end']
d['bar_n'] = d.groupby(bk).ticker.transform('size')
d['bar_same'] = d.groupby(bk + ['side']).ticker.transform('size')
d['bar_side_share'] = d.bar_same / d.bar_n
d['bar_atr_sd'] = d.groupby(bk).atr_pct.transform('std').fillna(0)
dayb = feat.groupby('date').agg(n=('is_call', 'size'), cs=('is_call', 'mean'))
dayb['prev_n'] = dayb.n.shift(1); dayb['prev_cs'] = dayb.cs.shift(1)
d['prev_day_n'] = d.date.map(dayb.prev_n); d['prev_day_cs'] = d.date.map(dayb.prev_cs)
d['with_prev_major'] = np.where(d.prev_day_cs.isna(), np.nan, np.where(d.side == 'CALL', d.prev_day_cs > 0.5, d.prev_day_cs < 0.5)).astype(float)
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



NEW_CONT = ['days_to_opex', 'dom', 'bar_n', 'bar_same', 'bar_side_share', 'bar_atr_sd', 'prev_day_n', 'prev_day_cs']
def new_atoms(dp, isfit):
    A = q_atoms(dp, NEW_CONT, isfit)
    for c in ['opex_week', 'month_start3', 'month_end3', 'wkend_soon']:
        A[c] = dp[c].values == 1; A['not_' + c] = dp[c].values == 0
    for v in [1, 2, 3, 4]:
        A[f'quarter={v}'] = dp.quarter.values == v
    for v in sorted(dp.exp_wd.unique()):
        A[f'exp_wd={v}'] = dp.exp_wd.values == v
    A['with_prev_major'] = dp.with_prev_major.values == 1; A['against_prev_major'] = dp.with_prev_major.values == 0
    A['bar_alone'] = dp.bar_n.values == 1; A['bar_all_same_side'] = dp.bar_side_share.values == 1
    return A

DPS = {}
stab_keys = []
for prof in ['A', 'B']:
    dp = d[d.profile == prof].reset_index(drop=True); DPS[id(dp)] = dp
    isfit = (dp.part == 'fit').values
    OA = old_atoms(dp, isfit); on = list(OA); OM = np.column_stack([OA[n] for n in on])
    NA = new_atoms(dp, isfit); nn = list(NA); NM = np.column_stack([NA[n] for n in nn])
    fd = np.sort(dp.date[isfit].unique()); b1, b2 = fd[len(fd) // 3], fd[2 * len(fd) // 3]
    blk = np.where(dp.date < b1, 0, np.where(dp.date < b2, 1, 2)); blk[~isfit] = -1
    print(prof, 'old atoms', len(on), 'new atoms', len(nn), flush=True)
    for ex in BASE_EXITS:
        ev = Ev(dp, ex)
        ev.row(prof, 'all', 'all', np.ones(len(dp), bool))
        for i, a in enumerate(nn):
            ev.row(prof, 'cal1', a, NM[:, i])
        for i, j in itertools.combinations(range(len(nn)), 2):
            m = NM[:, i] & NM[:, j]
            if m.sum() >= 30:
                ev.row(prof, 'cal2', f'{nn[i]} & {nn[j]}', m)
        for i in range(len(nn)):
            for j in range(len(on)):
                m = NM[:, i] & OM[:, j]
                if m.sum() >= 30:
                    ev.row(prof, 'calxold', f'{nn[i]} & {on[j]}', m)
        # (d) stability selection on fit sub-blocks: single atoms (old+new) and old-old pairs
        ret = ev.ret; ctrl = dp.in_control_random.values.astype(bool)
        cand = [(a, OA[a]) for a in on] + [(a, NA[a]) for a in nn]
        sel = []
        for nm, m in cand:
            okb = True
            for b in range(3):
                mb = m & (blk == b); cb = ctrl & (blk == b)
                if mb.sum() < 30 or ret[mb].mean() <= ret[cb].mean():
                    okb = False; break
            if okb and ret[m & isfit].mean() > 0:
                sel.append(nm)
        AM = dict(cand)
        for a, b in itertools.combinations(sel, 2):
            pass
        for nm in sel:
            ev.row(prof, 'stab1', nm, AM[nm]); stab_keys.append((prof, ex, 'stab1', nm))
        for a, b in itertools.combinations(sel, 2):
            m = AM[a] & AM[b]
            okb = all((m & (blk == k)).sum() >= 30 and ret[m & (blk == k)].mean() > ret[ctrl & (blk == k)].mean() for k in range(3))
            if okb and ret[m & isfit].mean() > 0:
                ev.row(prof, 'stab2', f'{a} & {b}', m); stab_keys.append((prof, ex, 'stab2', f'{a} & {b}'))
        print(prof, ex, 'rows so far', len(rows), 'stab sel', len(sel), flush=True)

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
    rw = res.loc[i]; m, did = store[(rw.profile, rw.exit, rw.family, rw.filt)]
    key = (did, rw.exit)
    if key not in EVC:
        EVC[key] = Ev(DPS[did], rw.exit)
    dd, _ = EVC[key].dd(m, True)
    res.at[i, 'p_flip'] = signflip_p(dd)
pe = res.p_flip.where(res.eligible, 1.0).values
res['q_bh_cum'] = bh(pe, m_bh); res['q_bh_run'] = bh(pe, m_run)
st = res.family.str.startswith('stab').values
res['q_bh_stab'] = np.nan
if st.any():
    res.loc[st, 'q_bh_stab'] = bh(pe[st], st.sum())
res['q_bh_mtf'] = np.nan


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
                 res[res.family.isin(['all', 'cal1', 'stab1', 'stab2'])],
                 el.sort_values('p_flip').head(15), both.sort_values('p_flip').head(40),
                 mboth.sort_values('p_flip').head(30), res[res.finding]]).drop_duplicates(['profile', 'exit', 'family', 'filt'])
top = top.join(pd.DataFrame([detail(rw) for _, rw in top.iterrows()], index=top.index))
top.to_csv(f'{OUT}/top.csv', index=False, float_format='%.4g')
meta = dict(m_run=int(m_run), m_bh_cum=int(m_bh), cut=str(cut), n_eligible=int(len(el)), n_pos_fit_and_chk=int(len(both)),
            n_pos_fit_chk_beats_ctrl=int((both.vs_ctrl_chk > 0).sum()), min_p_flip=float(el.p_flip.min()),
            min_q_cum=float(res.q_bh_cum.min()), min_q_run=float(res.q_bh_run.min()), min_q_stab=float(res.q_bh_stab.min()) if st.any() else None, n_stab=int(st.sum()),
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
