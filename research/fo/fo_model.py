"""FORWARD OPTIMIZATION (FO), step 2: learn from the testers' winners and losers, walk-forward, and keep a DAILY ledger.

Honesty rule (the one thing that never changes): the model that decides day d is trained ONLY on days before d. Every win rate / profit
reported for day d is out-of-sample for that model. The model, its features and its threshold may change every day ("forward optimization").

Input: fo_build.py rows (every tester's entries on Schwab bars + the 5-min chart read at entry + 5-min-entry outcomes).
Trade = one unique (date, ticker, side, signal time); several testers often pick the same trade -> 'n_testers' and the testers become features.
Target: win = net_2h > 0 (2-hour share return from the 5-min entry, after 0.05 % cost). The model ranks by P(win); the threshold is chosen on
the most recent 25 % of the TRAINING days (maximise mean net with >= 1 trade a day on average), then applied to day d.
Refit every REFIT trading days (expanding window, first prediction after WARM days).

Outputs (out_dir):
  fo_daily.csv         per day: all unique tester trades (n, win %, avg net %) vs the FO-selected trades (n, win %, avg net %), + running totals
  fo_trades.csv        every out-of-sample trade with p(win), taken flag, outcome
  fo_testers.csv       per tester, out-of-sample period: raw n / win % / avg net / 95 % CI, after the FO filter, and the KEEP / WATCH / RETIRE flag
  fo_insights.csv      winners vs losers: win % and avg net by bins of each feature, first half vs second half (stability check)
  fo_timeslots.csv     win % / avg net by PT entry time slot, first half vs second half ('can it be done again at the same time?')
Retire rule (pre-set here, applied to out-of-sample raw trades): >= 60 trades AND the upper 95 % bound of avg net < 0  -> RETIRE candidate;
avg net < 0 but not yet significant -> WATCH; else KEEP. Removing a tester from the live scan is the user's decision (a PR to main).
LIVE LEDGER (from LIVE_START = 2026-12-03): the model is refit EVERY day on all earlier days, and each day's decisions and results are APPENDED to
<out_dir>/fo_live_ledger.csv with the model version; rows already there are never rewritten, so later model changes cannot improve the past.
Usage: python -I fo_model.py <fo_rows.csv.gz> <out_dir> [model_version]"""
import sys, os, numpy as np, pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

ROWS, OUT = sys.argv[1], sys.argv[2]
WARM, REFIT, SEED = 40, 5, 7
LIVE_START = '2026-12-03'
VERSION = sys.argv[3] if len(sys.argv) > 3 else 'fo-v1 (HGB depth 3, 5-min + 15-min + 1H + SPY/QQQ features, 2h shares target)'
CAT = ['side', 'sq', 'mcol', 'rib_1h', 'sq5', 'mcol5', 'rib5', 'pxv5']
NUM = ['atr_pct', 'opp', 'fired', 'tight', 'run_dir', 'fired5', 'tight5', 'preblack5', 'run5', 'mom5_side', 'vwap_atr', 'from_open_atr',
       'last30_atr', 'rvol', 'spy_gap', 'spy_from_open', 'qqq_gap', 'qqq_from_open', 'tmin', 'weekday', 'n_testers']


def load():
    d = pd.read_csv(ROWS)
    d['tmin'] = d.mins_pt.str[:2].astype(int) * 60 + d.mins_pt.str[3:].astype(int)
    key = ['date', 'ticker', 'side', 'decision_end']
    tv = d.pivot_table(index=key, columns='variant', values='entry', aggfunc='size', fill_value=0).clip(upper=1)
    tv.columns = ['t_' + c for c in tv.columns]
    u = d.drop_duplicates(key).set_index(key).join(tv)
    u['n_testers'] = tv.sum(axis=1)
    u = u.reset_index()
    u['win'] = (u.net_2h > 0).astype(int)
    return d, u, list(tv.columns)


def design(u, tcols):
    X = u[NUM + tcols].astype(float).copy()
    for c in CAT:
        X = X.join(pd.get_dummies(u[c].astype(str), prefix=c, dtype=float))
    return X


def model():
    return HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, max_iter=200, min_samples_leaf=60, l2_regularization=1.0, random_state=SEED)


def pick_threshold(p, net, days):
    best, bt = -1e9, 1.0
    nd = max(len(np.unique(days)), 1)
    for t in np.quantile(p, np.linspace(0.5, 0.97, 25)):
        m = p >= t
        if m.sum() < nd:            # at least ~1 trade a day
            continue
        v = net[m].mean()
        if v > best:
            best, bt = v, t
    return bt


def walk_forward(u, X):
    days = sorted(u.date.unique()); out = []
    clf, thr = None, None
    for i, d in enumerate(days):
        if i < WARM:
            continue
        if clf is None or (i - WARM) % REFIT == 0 or d >= LIVE_START:
            tr = u.date < d; dtr = np.array(sorted(u.date[tr].unique())); cut = dtr[int(len(dtr) * 0.75)]
            fit, val = tr & (u.date < cut), tr & (u.date >= cut)
            m1 = model().fit(X[fit], u.win[fit]); thr = pick_threshold(m1.predict_proba(X[val])[:, 1], u.net_2h[val].values, u.date[val].values)
            clf = model().fit(X[tr], u.win[tr]); model_day = d
        te = (u.date == d).values
        p = clf.predict_proba(X[te])[:, 1]
        z = u.loc[te, ['date', 'ticker', 'side', 'decision_end', 'mins_pt', 'n_testers', 'net_2h', 'win', 'first', 'drift60']].copy()
        z['p_win'], z['taken'], z['model_from'] = p, p >= thr, model_day
        out.append(z)
    return pd.concat(out, ignore_index=True)


def daily(W):
    g = W.groupby('date')
    D = pd.DataFrame({'all_n': g.size(), 'all_win_pct': g.win.mean() * 100, 'all_avg_net_pct': g.net_2h.mean()})
    t = W[W.taken].groupby('date')
    D['fo_n'] = t.size(); D['fo_win_pct'] = t.win.mean() * 100; D['fo_avg_net_pct'] = t.net_2h.mean()
    D['fo_n'] = D.fo_n.fillna(0).astype(int)
    tk = W[W.taken]
    D['fo_cum_win_pct'] = (tk.groupby('date').win.sum().reindex(D.index).fillna(0).cumsum() / D.fo_n.cumsum().replace(0, np.nan)) * 100
    D['fo_cum_avg_net_pct'] = tk.groupby('date').net_2h.sum().reindex(D.index).fillna(0).cumsum() / D.fo_n.cumsum().replace(0, np.nan)
    D['all_cum_win_pct'] = W.groupby('date').win.sum().cumsum() / D.all_n.cumsum() * 100
    D['all_cum_avg_net_pct'] = W.groupby('date').net_2h.sum().cumsum() / D.all_n.cumsum()
    D['fo_20d_win_pct'] = tk.groupby('date').win.sum().reindex(D.index).fillna(0).rolling(20, min_periods=1).sum() / D.fo_n.rolling(20, min_periods=1).sum() * 100
    D['fo_20d_avg_net_pct'] = tk.groupby('date').net_2h.sum().reindex(D.index).fillna(0).rolling(20, min_periods=1).sum() / D.fo_n.rolling(20, min_periods=1).sum()
    return D.round(3).reset_index()


def ci(x):
    x = np.asarray(x, float); n = len(x)
    if n < 2: return (np.nan, np.nan)
    se = x.std(ddof=1) / np.sqrt(n); return (x.mean() - 1.96 * se, x.mean() + 1.96 * se)


def testers(d, W):
    key = ['date', 'ticker', 'side', 'decision_end']
    x = d.merge(W[key + ['taken']], on=key)          # out-of-sample days only
    rows = []
    for v, g in x.groupby('variant'):
        lo, hi = ci(g.net_2h); f = g[g.taken]
        flag = 'RETIRE' if (len(g) >= 60 and hi < 0) else ('WATCH' if g.net_2h.mean() < 0 else 'KEEP')
        rows.append(dict(tester=v, n=len(g), days=g.date.nunique(), win_pct=(g.net_2h > 0).mean() * 100, avg_net_pct=g.net_2h.mean(), ci_lo=lo, ci_hi=hi,
                         right_first_pct=(g['first'] == 1).mean() * 100, wrong_first_pct=(g['first'] == -1).mean() * 100,
                         fo_n=len(f), fo_win_pct=(f.net_2h > 0).mean() * 100 if len(f) else np.nan, fo_avg_net_pct=f.net_2h.mean() if len(f) else np.nan, flag=flag))
    return pd.DataFrame(rows).sort_values('avg_net_pct', ascending=False).round(3)


def insights(u):
    days = sorted(u.date.unique()); half = days[len(days) // 2]; rows = []
    for c in NUM + CAT:
        s = u[c]
        if s.dtype.kind in 'fi' and s.nunique() > 6:
            b = pd.qcut(s.rank(method='first'), 5, labels=False); lab = pd.qcut(s, 5, duplicates='drop').astype(str) if s.nunique() > 5 else s.astype(str)
            grp = b
        else:
            grp = s.astype(str); lab = grp
        for k in pd.unique(grp.dropna()):
            m = grp == k
            if m.sum() < 100: continue
            a, bb = m & (u.date < half), m & (u.date >= half)
            rows.append(dict(feature=c, bin=str(lab[m].iloc[0]), n=int(m.sum()), win_pct=u.win[m].mean() * 100, avg_net_pct=u.net_2h[m].mean(),
                             right_first_pct=(u['first'][m] == 1).mean() * 100, wrong_first_pct=(u['first'][m] == -1).mean() * 100,
                             h1_avg=u.net_2h[a].mean(), h2_avg=u.net_2h[bb].mean(),
                             stable=bool(np.sign(u.net_2h[a].mean() - u.net_2h.mean()) == np.sign(u.net_2h[bb].mean() - u.net_2h.mean()))))
    I = pd.DataFrame(rows); I['vs_all_pt'] = I.avg_net_pct - u.net_2h.mean()
    return I.round(3)


def slots(u):
    days = sorted(u.date.unique()); half = days[len(days) // 2]
    u = u.assign(slot=(u.tmin // 30 * 30).map(lambda m: f'{m // 60:02d}:{m % 60:02d}'))
    g = u.groupby('slot')
    S = pd.DataFrame({'n': g.size(), 'win_pct': g.win.mean() * 100, 'avg_net_pct': g.net_2h.mean(),
                      'h1_avg': u[u.date < half].groupby('slot').net_2h.mean(), 'h2_avg': u[u.date >= half].groupby('slot').net_2h.mean(),
                      'right_first_pct': g['first'].apply(lambda s: (s == 1).mean() * 100), 'wrong_first_pct': g['first'].apply(lambda s: (s == -1).mean() * 100)})
    return S.round(3).reset_index()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    d, u, tcols = load(); X = design(u, tcols)
    W = walk_forward(u, X); D = daily(W)
    W.to_csv(f'{OUT}/fo_trades.csv', index=False); D.to_csv(f'{OUT}/fo_daily.csv', index=False)
    T = testers(d, W); T.to_csv(f'{OUT}/fo_testers.csv', index=False)
    L = f'{OUT}/fo_live_ledger.csv'; done = set(pd.read_csv(L).date.astype(str)) if os.path.exists(L) else set()
    new = W[(W.date >= LIVE_START) & ~W.date.astype(str).isin(done)]
    if len(new):
        g = new.groupby('date'); t = new[new.taken].groupby('date')
        rows = pd.DataFrame({'all_n': g.size(), 'all_win_pct': g.win.mean() * 100, 'all_avg_net_pct': g.net_2h.mean(),
                             'fo_n': t.size(), 'fo_win_pct': t.win.mean() * 100, 'fo_avg_net_pct': t.net_2h.mean(),
                             'fo_trades': t.apply(lambda z: ' '.join(z.ticker + '-' + z.side.str[0] + '@' + z.mins_pt))}).reset_index()
        rows['fo_n'] = rows.fo_n.fillna(0).astype(int); rows['model'] = VERSION
        rows.round(3).to_csv(L, mode='a', header=not os.path.exists(L), index=False); print('live ledger +', list(rows.date))
    insights(u).to_csv(f'{OUT}/fo_insights.csv', index=False); slots(u).to_csv(f'{OUT}/fo_timeslots.csv', index=False)
    tk = W[W.taken]
    print(f"out-of-sample days {W.date.nunique()} ({W.date.min()}..{W.date.max()}); all unique tester trades {len(W)}: win {W.win.mean()*100:.1f} %, avg {W.net_2h.mean():+.3f} %")
    print(f"FO-selected {len(tk)}: win {tk.win.mean()*100:.1f} %, avg {tk.net_2h.mean():+.3f} %, days with trades {tk.date.nunique()}")
    print(T.to_string())
