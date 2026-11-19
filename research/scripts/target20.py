"""+20 % profit target on REAL option bars (run8_sim fills) for today's groups: all screener entries, top 5, top-5 H7 ('not yet moved'),
top-5 H8 (1H coiled), random control; entries at the signal (07:00 PT for the top 5), +4 and +8 option bars (~08:00 / ~09:00 PT).
Stops: 15/20/25/30/40 % or none; time stop as in the plan (A: day 2 12:45 PT, B: day 7). T13/S25 (current plan) for reference.
Costs: entry half-spread + exit half-spread. 5 % spread = raw - 2.5 (exit slippage already in run8_sim); 10 % spread (what the live quote log shows) = raw - 7.5.
Exploratory (exit grid re-tested on known entries). Usage: python -I target20.py <scratch_dir> <A_signals.csv> <out_csv>"""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run8_sim import P, sim
S, AS, OUT = sys.argv[1], sys.argv[2], sys.argv[3]; CUT = '2025-12-30'; rng = np.random.default_rng(2020)
K = ['date', 'ticker', 'side', 'decision_end']
t = pd.read_csv(f'{S}/big/cell37_scenario_trades.csv', usecols=K + ['profile', 'traded_pct'])
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv')
mem = lambda v: set(map(tuple, e[e.variant == v][K].values))
top, ctl = mem('screener_top5'), mem('control_random')
scr = set(map(tuple, e[~e.variant.str.contains('control|ctl')][K].values))
kk = list(map(tuple, t[K].values))
t['top5'] = [x in top for x in kk]; t['ctl'] = [x in ctl for x in kk]; t['scr'] = [x in scr for x in kk]
sf = pd.read_csv(f'{S}/work/stock_feats.csv'); t['moved'] = sf.intraday.values   # signed % from the open to the signal
a = pd.read_csv(AS)[K + ['h1_sq']].drop_duplicates(K); t = t.merge(a, on=K, how='left')
ee = e.drop_duplicates(K)[K + ['atr_pct']]; t = t.merge(ee, on=K, how='left')
z = np.load(f'{S}/work/paths.npz'); p = P(z, t.atr_pct.values); p.sg = np.where(t.side == 'CALL', 1, -1)
EX = {'T13/S25 (plan)': dict(T=13, S=25)}
for s_ in [15, 18, 20, 25, 30, 40, None]:
    EX[f'T20/S{s_}' if s_ else 'T20/no stop'] = dict(T=20, S=s_) if s_ else dict(T=20)
EX['T30/S25'] = dict(T=30, S=25)
GROUPS = {'all screener': t.scr, 'top 5': t.top5, 'top 5, not yet moved (H7)': t.top5 & (t.moved <= 0.5),
          'top 5, 1H coiled (H8)': t.top5 & t.h1_sq.isin(['orange', 'red']), 'random control': t.ctl}
def wilson(k, n, zz=1.96):
    if n == 0: return (np.nan, np.nan)
    q = k / n; den = 1 + zz * zz / n; c = (q + zz * zz / (2 * n)) / den; h = zz * np.sqrt(q * (1 - q) / n + zz * zz / (4 * n * n)) / den
    return 100 * (c - h), 100 * (c + h)
def vs_ctl(ret, sel, part):
    z_ = t.assign(y=ret)[part & ~np.isnan(ret)]
    a_ = z_[sel[z_.index]].groupby(['date', 'side']).y.agg(['sum', 'size']); b_ = z_[t.ctl[z_.index]].groupby(['date', 'side']).y.mean().rename('bm')
    g = a_.join(b_, how='inner')
    if len(g) < 5: return np.nan, np.nan
    g['w'] = g['sum'] - g['size'] * g['bm']; dd = g.groupby(level=0)[['w', 'size']].sum(); dd = (dd.w / dd['size']).values
    s = rng.choice([-1.0, 1.0], size=(10000, len(dd))); return dd.mean(), (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 10001
rows = []
for en, start in [('signal (07:00 PT for top 5)', 0), ('+4 bars (~08:00 PT)', 4), ('+8 bars (~09:00 PT)', 8)]:
    for exn, kw in EX.items():
        raw = sim(p, start=start, **kw)
        for prof in ['A', 'B']:
            pm = (t.profile == prof).values
            for gn, gm in GROUPS.items():
                for part, prt in [('all', np.ones(len(t), bool)), ('fit', (t.date < CUT).values), ('chk', (t.date >= CUT).values)]:
                    m = pm & gm.values & prt & ~np.isnan(raw)
                    if m.sum() < 20: continue
                    r5 = raw[m] - 2.5; r10 = raw[m] - 7.5
                    w = r5 > 0; aw = r5[w].mean() if w.any() else np.nan; al = r5[~w].mean() if (~w).any() else np.nan
                    lo, hi = wilson(int(w.sum()), int(m.sum()))
                    row = dict(entry=en, exit=exn, profile=prof, group=gn, part=part, n=int(m.sum()), days=t.date[m].nunique(),
                               win_pct=100 * w.mean(), win_lo=lo, win_hi=hi, avg_ret_5pct_spread=r5.mean(), avg_ret_10pct_spread=r10.mean(),
                               median_ret_5=np.median(r5), avg_win=aw, avg_loss=al, breakeven_win=100 * abs(al) / (aw + abs(al)) if np.isfinite(aw) and np.isfinite(al) else np.nan,
                               worst10=np.sort(r5)[:max(1, len(r5) // 10)].mean(), target_hit_pct=100 * np.mean(raw[m] >= kw['T'] - 1e-9),
                               liq_subset_avg5=(raw[m & (t.traded_pct.values >= 40)] - 2.5).mean())
                    if gn != 'random control' and part in ('all', 'chk'):
                        rr = np.full(len(t), np.nan); rr[pm & ~np.isnan(raw)] = raw[pm & ~np.isnan(raw)] - 2.5
                        d_, pv = vs_ctl(rr, gm.values & pm, pd.Series(prt & pm, index=t.index)); row['vs_random'] = d_; row['p'] = pv
                    rows.append(row)
R = pd.DataFrame(rows); R.to_csv(OUT, index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 400)
c = ['exit', 'group', 'n', 'win_pct', 'target_hit_pct', 'avg_win', 'avg_loss', 'breakeven_win', 'avg_ret_5pct_spread', 'avg_ret_10pct_spread', 'vs_random', 'p', 'liq_subset_avg5']
for prof in ['A', 'B']:
    print(f'=== profile {prof}, entry at signal, all dates')
    print(R[(R.profile == prof) & (R.part == 'all') & (R.entry.str.startswith('signal'))][c].round(1).to_string(index=False))
c2 = ['entry', 'exit', 'group', 'part', 'n', 'win_pct', 'avg_ret_5pct_spread', 'avg_ret_10pct_spread', 'vs_random', 'p']
sel = R.exit.isin(['T13/S25 (plan)', 'T20/S25']) & R.group.isin(['top 5', 'top 5, not yet moved (H7)', 'top 5, 1H coiled (H8)'])
for prof in ['A', 'B']:
    print(f'=== profile {prof}, entry times x top-5 groups')
    print(R[sel & (R.profile == prof) & R.part.isin(['all', 'chk'])][c2].round(1).to_string(index=False))
