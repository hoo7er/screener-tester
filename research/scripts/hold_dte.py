"""Hold longer / longer DTE? (real option bars, exploratory, 2026-11-19)
(1) Cost of time: per profile (A ~7 DTE, B ~21 DTE) and hold length (exit at 12:45 PT on day 0..7), regress the option return on the signed stock move
    over the same window: intercept = what the option loses when the stock ends flat (theta + IV change; no spread), slope = leverage.
(2) Hold-to-time returns for top 5 / all screener / random: exit at 12:45 PT day k, no stop or 40 % stop; after 5 % and 10 % spread.
Usage: python -I hold_dte.py <scratch_dir> <out_csv>"""
import sys, numpy as np, pandas as pd
S, OUT = sys.argv[1], sys.argv[2]
K = ['date', 'ticker', 'side', 'decision_end']
t = pd.read_csv(f'{S}/big/cell37_scenario_trades.csv', usecols=K + ['profile', 'traded_pct'])
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv'); kk = list(map(tuple, t[K].values))
grp = {'top 5': set(map(tuple, e[e.variant == 'screener_top5'][K].values)), 'random': set(map(tuple, e[e.variant == 'control_random'][K].values)),
       'all screener': set(map(tuple, e[~e.variant.str.contains('control|ctl')][K].values))}
for g, s_ in grp.items(): t[g] = [x in s_ for x in kk]
X = pd.read_pickle(f'{S}/work/exits.pkl')
z = np.load(f'{S}/work/paths.npz'); O, SC, BD, MIN = z['O'], z['SC'], z['BD'], z['MIN']
sg = np.where(t.side == 'CALL', 1, -1); N = len(t); ar = np.arange(N)
rows = []
for k in range(0, 8):
    hit = (BD >= k) & (MIN >= 945); has = hit.any(1); j = np.where(has, hit.argmax(1), -1)
    ok = has & (BD[ar, np.maximum(j, 0)] == k)          # exit really on day k (not a later day)
    opt = np.where(ok, (O[ar, np.maximum(j, 0)] / O[:, 0] - 1) * 100, np.nan)
    stk = np.where(ok, sg * (SC[ar, np.maximum(j, 0)] / SC[:, 0] - 1) * 100, np.nan)
    for prof in ['A', 'B']:
        m = (t.profile.values == prof) & ~np.isnan(opt) & ~np.isnan(stk) & (np.abs(opt) < 500)
        if m.sum() < 100: continue
        A_ = np.column_stack([np.ones(m.sum()), stk[m], stk[m] ** 2])
        coef = np.linalg.lstsq(A_, opt[m], rcond=None)[0]
        flat = m & (np.abs(stk) < 0.25)
        rows.append(dict(table='time_cost', profile=prof, exit_day=k, n=int(m.sum()), flat_stock_option_ret_fit=coef[0], leverage_per_1pct=coef[1],
                         flat_stock_option_ret_obs=np.mean(opt[flat]) if flat.sum() >= 20 else np.nan, n_flat=int(flat.sum()),
                         avg_stock_move=np.mean(stk[m]), avg_option_ret_raw=np.mean(opt[m])))
    for stop in ['SNone', 'S40']:
        col = f'TOD|d{k}_1545ET_{stop}'
        if col not in X: continue
        raw = X[col].values
        for prof in ['A', 'B']:
            for g in grp:
                m = (t.profile.values == prof) & t[g].values & ~np.isnan(raw) & ok
                if m.sum() < 50: continue
                r5 = raw[m] - 2.5
                for part, pm in [('all', np.ones(N, bool)), ('fit', (t.date < '2025-12-30').values), ('chk', (t.date >= '2025-12-30').values)]:
                    mm = m & pm; r = raw[mm] - 2.5
                    rows.append(dict(table='hold', profile=prof, exit_day=k, stop=stop, group=g, part=part, n=int(mm.sum()), win_pct=100 * (r > 0).mean(),
                                     avg_5pct=r.mean(), avg_10pct=(raw[mm] - 7.5).mean(), median_5pct=np.median(r),
                                     avg_liquid_5pct=(raw[mm & (t.traded_pct.values >= 40)] - 2.5).mean(),
                                     calls_5pct=(raw[mm & (sg > 0)] - 2.5).mean(), puts_5pct=(raw[mm & (sg < 0)] - 2.5).mean()))
R = pd.DataFrame(rows); R.to_csv(OUT, index=False)
pd.set_option('display.width', 220)
print(R[R.table == 'time_cost'][['profile', 'exit_day', 'n', 'flat_stock_option_ret_fit', 'flat_stock_option_ret_obs', 'n_flat', 'leverage_per_1pct', 'avg_stock_move', 'avg_option_ret_raw']].round(2).to_string(index=False))
h = R[(R.table == 'hold') & (R.part == 'all') & (R.stop == 'SNone')]
print(h.pivot_table(index=['profile', 'exit_day'], columns='group', values=['avg_5pct', 'win_pct', 'avg_liquid_5pct']).round(1).to_string())
h2 = R[(R.table == 'hold') & (R.group == 'top 5') & (R.stop == 'SNone')]
print(h2.pivot_table(index=['profile', 'exit_day'], columns='part', values='avg_5pct').round(1).to_string())
print(h2[h2.part == 'all'][['profile', 'exit_day', 'calls_5pct', 'puts_5pct', 'avg_10pct', 'median_5pct']].round(1).to_string(index=False))
