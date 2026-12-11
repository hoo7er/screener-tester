"""Nightly learning check. Usage: python3 learn_nightly.py FO_ROWS.csv.gz OUTDIR
Scores every tester vs the random control (day-paired), controls false positives (Benjamini-Hochberg),
checks whether SPY direction is forecastable, and tests the walk-forward model out of sample.
Never changes trading rules. It only writes CSVs."""
import sys, warnings, math
import numpy as np, pandas as pd
warnings.filterwarnings('ignore')
from math import erf, sqrt
src, out = sys.argv[1], sys.argv[2]
import os; os.makedirs(out, exist_ok=True)
r = pd.read_csv(src)
def p_two(t): return 2*(1-0.5*(1+erf(abs(t)/sqrt(2))))
fo = r[r.kind == 'fo'].copy()
fo['win'] = fo.net_2h > 0
ndays = fo.date.nunique()
ctrl = fo[fo.variant == 'control_random'].groupby('date').net_2h.mean()
sd_trade = fo.net_2h.std()
rows = []
for v, d in fo.groupby('variant'):
    x = d.groupby('date').net_2h.mean()
    j = pd.concat([x, ctrl], axis=1, keys=['v', 'c']).dropna()
    dif = j.v - j.c
    t = dif.mean()/dif.std()*np.sqrt(len(dif)) if len(dif) > 2 and dif.std() > 0 else np.nan
    half = len(j)//2
    h1, h2 = dif.iloc[:half].mean(), dif.iloc[half:].mean()
    rows.append(dict(variant=v, group=d.group.iloc[0], trades=len(d), days=len(j), win_pct=round(d.win.mean()*100, 1),
                     avg_2h=round(d.net_2h.mean(), 3), vs_control=round(dif.mean(), 3), t=round(t, 2) if t == t else np.nan,
                     p_luck=round(p_two(t), 3) if t == t else np.nan, first_half=round(h1, 3), second_half=round(h2, 3)))
c = pd.DataFrame(rows)
c = c[c.variant != 'control_random'].copy()
# Benjamini-Hochberg over every tester (the many-tests correction)
c = c.sort_values('p_luck').reset_index(drop=True); m = len(c)
q = (c.p_luck*m/(np.arange(m)+1)).iloc[::-1].cummin().iloc[::-1].clip(upper=1)
c['q_adj'] = q.round(3)
# days needed to prove the current edge (80% power, one-sided 5%) if it is real
def need(row):
    sd_day = ctrl.std()*np.sqrt(2)
    return int(((1.64+.84)*sd_day/abs(row.vs_control))**2) if abs(row.vs_control) > 1e-6 else 99999
c['days_to_prove'] = c.apply(need, axis=1)
def verdict(row):
    if row.days < 60: return 'too early (<60 days)'
    if row.q_adj < 0.10 and row.vs_control > 0.05 and row.first_half > 0 and row.second_half > 0: return 'PROMOTE: beats random after the many-tests check, positive in both halves'
    if row.q_adj < 0.10 and row.vs_control < 0: return 'worse than random'
    return 'no proven edge'
c['verdict'] = c.apply(verdict, axis=1)
import json
def dump(df,name):
    json.dump({'rows':json.loads(df.to_json(orient='records'))},open(f'{out}/{name}.json','w'))
dump(c,'learn_testers')

# --- market direction: can SPY's next 2h be forecast, and how exposed is the pool to it?
sg = np.where(r.side == 'CALL', 1, -1)
r['spy_raw'] = r.spy_from_open*sg; r['gap_raw'] = r.spy_gap*sg
r['t'] = pd.to_datetime(r.decision_end, utc=True).dt.tz_convert('America/Los_Angeles')
r['min'] = r.t.dt.hour*60 + r.t.dt.minute - 390
key = ['date', 'ticker', 'side', 'decision_end']
u = r.sort_values(key).drop_duplicates(key).copy(); u['sg'] = np.where(u.side == 'CALL', 1, -1)
path = u.groupby(['date', 'min']).agg(spy=('spy_raw', 'median'), gap=('gap_raw', 'median')).reset_index()
cache = {d: (np.r_[0, g.sort_values('min')['min'].values], np.r_[0, g.sort_values('min').spy.values]) for d, g in path.groupby('date')}
def fwd(d, m):
    x, s = cache[d]
    return np.interp(m+120, x, s)-np.interp(m, x, s) if m+120 <= x.max() else np.nan
def back(d, m, k):
    x, s = cache[d]; return np.interp(m, x, s)-np.interp(max(m-k, 0), x, s)
pts = path.copy(); pts['fwd'] = [fwd(a, b) for a, b in zip(pts.date, pts['min'])]
pts['tr60'] = [back(a, b, 60) for a, b in zip(pts.date, pts['min'])]; pts['now'] = pts.spy
pts = pts.dropna(subset=['fwd'])
u['fwd'] = [fwd(a, b) for a, b in zip(u.date, u['min'])]; e = u.dropna(subset=['fwd'])
beta = np.polyfit(e.fwd*e.sg, e.net_2h, 1)[0]
mk = dict(spy_points=len(pts), corr_gap_vs_next2h=round(pts.gap.corr(pts.fwd), 3), corr_fromopen_vs_next2h=round(pts.now.corr(pts.fwd), 3),
          corr_1h_trend_vs_next2h=round(pts.tr60.corr(pts.fwd), 3), pool_beta_to_spy=round(beta, 2))
mk['verdict'] = 'SPY direction not forecastable from gap or trend: do not filter on it' if max(abs(mk['corr_gap_vs_next2h']), abs(mk['corr_fromopen_vs_next2h']), abs(mk['corr_1h_trend_vs_next2h'])) < 0.15 else 'some forecast power: test a filter'

# --- walk-forward model, out of sample
from sklearn.ensemble import HistGradientBoostingClassifier as HGB
from sklearn.metrics import roc_auc_score
u['y'] = (u.net_2h > 0).astype(int); u['side_i'] = (u.side == 'CALL').astype(int); u['setup'] = u.setup.astype(int)
cat = ['sq', 'rib_1h', 'mcol', 'sq5', 'mcol5', 'rib5', 'pxv5']
for k in cat: u[k] = u[k].astype('category').cat.codes
F = ['atr_pct', 'opp', 'fired', 'tight', 'run_dir', 'fired5', 'tight5', 'preblack5', 'run5', 'vwap_atr', 'from_open_atr', 'last30_atr', 'rvol',
     'spy_gap', 'spy_from_open', 'qqq_gap', 'qqq_from_open', 'min', 'weekday', 'side_i', 'setup']+cat
u['month'] = u.date.str[:7]; months = sorted(u.month.unique()); res = []
for mth in months[3:]:
    tr = u[u.month < mth]; te = u[u.month == mth].copy()
    if len(tr) < 1500 or te.y.nunique() < 2: continue
    clf = HGB(max_iter=150, learning_rate=.05, max_depth=3, min_samples_leaf=60, l2_regularization=5, random_state=0).fit(tr[F], tr.y)
    te['p'] = clf.predict_proba(te[F])[:, 1]; res.append(te)
    pass
R = pd.concat(res); R['q'] = R.groupby('date').p.rank(pct=True); top = R[R.q >= .8]; dd = top.groupby('date').net_2h.mean()
mk.update(model_oos_rows=len(R), model_oos_days=R.date.nunique(), model_auc=round(roc_auc_score(R.y, R.p), 3),
          model_top20_avg_2h=round(top.net_2h.mean(), 3), model_all_avg_2h=round(R.net_2h.mean(), 3),
          model_top20_t=round(dd.mean()/dd.std()*np.sqrt(len(dd)), 2))
mk['model_verdict'] = 'model adds no out-of-sample skill (AUC near 0.5)' if mk['model_auc'] < 0.54 else 'model shows skill: check lift'
mk.update(days_of_history=ndays, last_day=str(fo.date.max()), per_trade_sd_pct=round(sd_trade, 2),
          trades_needed_for_0p1pct_edge=int(((1.64+.84)*sd_trade/0.1)**2))
nprom=int(c.verdict.str.startswith('PROMOTE').sum()); best=c.sort_values('t',ascending=False).iloc[0]
checks=[
 dict(check='Can the market direction be forecast?', result='SPY next 2 hours vs gap %.2f, move since open %.2f, 1-hour trend %.2f (correlation, 0 = none)'%(mk['corr_gap_vs_next2h'],mk['corr_fromopen_vs_next2h'],mk['corr_1h_trend_vs_next2h']), reading=mk['verdict']),
 dict(check='How much do the trades follow the market?', result='Each 1%% SPY moves in the trade direction moves the average trade about %.1f%%'%mk['pool_beta_to_spy'], reading='Results on any one day are mostly the market direction, so a single day says little'),
 dict(check='Does the model have skill on days it has not seen?', result='%d trades over %d days: AUC %.3f (0.5 = coin flip); top fifth averages %+.3f%% against %+.3f%% for all'%(mk['model_oos_rows'],mk['model_oos_days'],mk['model_auc'],mk['model_top20_avg_2h'],mk['model_all_avg_2h']), reading=mk['model_verdict']),
 dict(check='Testers that beat random after the many-tests correction', result='%d of %d. Best: %s, %+.2f%% vs random (t %.2f, adjusted p %.2f)'%(nprom,len(c),best.variant,best.vs_control,best.t,best.q_adj), reading='PROMOTE needs: adjusted p under 0.10, 60+ days, +0.05% or more vs random, positive in both halves'),
 dict(check='How much data proves a small edge?', result='About %d independent trades to confirm +0.1%% per trade (80%% power)'%mk['trades_needed_for_0p1pct_edge'], reading='History: %d days through %s'%(mk['days_of_history'],mk['last_day'])),
]
dump(pd.DataFrame(checks),'learn_checks')
print(c.sort_values('t', ascending=False).head(6)[['variant', 'days', 'vs_control', 't', 'p_luck', 'q_adj', 'verdict']].to_string())
print(pd.DataFrame(checks).to_string())
