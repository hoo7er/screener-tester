"""Why is the average loss ~-30 % with an 18 % stop? Decompose T20/S18 losers (real option bars, run8_sim fills).
For each stopped trade: return at the trigger close, at the fill (next 15-min bar open), whether the fill crossed a night, cost.
Also: size of single 15-min option moves, and a 'resting stop order' model (fills at -18 % or the bar open if it gapped through).
Usage: python -I loss_breakdown.py <scratch_dir> <out_csv>"""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run8_sim import P, sim, SL
S, OUT = sys.argv[1], sys.argv[2]
K = ['date', 'ticker', 'side', 'decision_end']
t = pd.read_csv(f'{S}/big/cell37_scenario_trades.csv', usecols=K + ['profile', 'traded_pct'])
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv')
scr = set(map(tuple, e[~e.variant.str.contains('control|ctl')][K].values)); top = set(map(tuple, e[e.variant == 'screener_top5'][K].values))
kk = list(map(tuple, t[K].values)); t['scr'] = [x in scr for x in kk]; t['top5'] = [x in top for x in kk]
t = t.merge(e.drop_duplicates(K)[K + ['atr_pct']], on=K, how='left')
z = np.load(f'{S}/work/paths.npz'); p = P(z, t.atr_pct.values); p.sg = np.where(t.side == 'CALL', 1, -1)
raw, j = sim(p, T=20, S=18, retj=True)
N = p.N; ar = np.arange(N); e0 = p.e
jj = np.clip(j, 0, p.Lmax - 1)
trig = (p.C[ar, jj] / e0 - 1) * 100
nxt = p.NXT[ar, jj] & (jj + 1 < p.Lmax)
fillpx = np.where(nxt, p.O[ar, np.minimum(jj + 1, p.Lmax - 1)], p.C[ar, jj]); fillpx = np.where(np.isnan(fillpx), p.C[ar, jj], fillpx)
fill = (fillpx / e0 - 1) * 100
overnight = nxt & (p.BD[ar, np.minimum(jj + 1, p.Lmax - 1)] > p.BD[ar, jj])
is_target = np.isclose(raw, 20)
is_time = p.TIME[ar, jj] & ~is_target
is_stop = ~is_target & ~is_time & (trig <= -18) & (j >= 0)
is_eop = ~is_target & ~is_time & ~is_stop & (j >= 0)
# minutes between the trigger bar and the fill bar (stale/sparse option bars)
bd_gap = p.BD[ar, np.minimum(jj + 1, p.Lmax - 1)] - p.BD[ar, jj]
min_gap = (p.MIN[ar, np.minimum(jj + 1, p.Lmax - 1)] - p.MIN[ar, jj]) + 390 * bd_gap
# single-bar option moves (close to close) over the first 26 bars
cc = p.C[:, :27]; mv = np.abs(np.diff(cc, axis=1) / cc[:, :-1]) * 100
# resting stop order model: first bar whose LOW <= -18 % -> fill at min(open, -18 % level) - 2.5 slippage; target/time unchanged order of checks kept simple
lvl = e0 * 0.82; rest = np.full(N, np.nan)
done = np.zeros(N, bool); acc = np.full(N, np.nan)
for k in range(p.Lmax):
    a = ~done & p.valid[:, k]
    if not a.any() and k > p.n.max(): break
    o, h, l, c = p.O[:, k], p.H[:, k], p.L[:, k], p.C[:, k]
    tx = a & p.TIME[:, k]; acc[tx] = (o[tx] / e0[tx] - 1) * 100 - SL; done |= tx; a &= ~tx
    st = a & (l <= lvl); fp = np.minimum(o, lvl); acc[st] = (fp[st] / e0[st] - 1) * 100 - SL; done |= st; a &= ~st
    tg = a & (h >= e0 * (1 + (20 + SL) / 100)); acc[tg] = 20; done |= tg; a &= ~tg
    last = a & (k == p.n - 1); acc[last] = (c[last] / e0[last] - 1) * 100 - SL; done |= last
rows = []
for prof in ['A', 'B']:
    for gname, gm in [('all screener', t.scr.values), ('top 5', t.top5.values)]:
        m = (t.profile.values == prof) & gm & ~np.isnan(raw)
        r5 = raw - 2.5
        L_ = m & (r5 <= 0)
        st = m & is_stop
        rows.append(dict(profile=prof, group=gname, n=int(m.sum()), win_pct=100 * (r5[m] > 0).mean(), avg_all=r5[m].mean(), avg_loss=r5[L_].mean(),
                         pct_of_losers_stopped=100 * (L_ & is_stop).sum() / L_.sum(), pct_of_losers_time=100 * (L_ & is_time).sum() / L_.sum(),
                         pct_of_losers_other=100 * (L_ & is_eop).sum() / L_.sum(),
                         stop_avg_at_trigger_close=trig[st].mean(), stop_avg_at_fill=fill[st].mean(), stop_avg_after_costs=r5[st].mean(),
                         stop_pct_trigger_beyond_25=100 * (trig[st] <= -25).mean(), stop_pct_trigger_beyond_35=100 * (trig[st] <= -35).mean(),
                         stop_pct_fill_overnight=100 * overnight[st].mean(), stop_avg_fill_overnight=fill[st & overnight].mean(), stop_avg_fill_intraday=fill[st & ~overnight].mean(),
                         stop_pct_fill_gap_gt15min=100 * (min_gap[st] > 15).mean(), stop_avg_liquid=r5[st & (t.traded_pct.values >= 40)].mean(), stop_avg_illiquid=r5[st & (t.traded_pct.values < 40)].mean(),
                         time_avg=r5[m & is_time].mean(), time_losers_avg=r5[L_ & is_time].mean(),
                         median_15min_option_move=np.nanmedian(mv[m]), p90_15min_option_move=np.nanpercentile(mv[m][~np.isnan(mv[m])], 90),
                         pct_bars_move_gt18=100 * np.nanmean(mv[m] > 18),
                         resting_stop_avg_all=(acc[m] - 2.5).mean(), resting_stop_win_pct=100 * ((acc[m] - 2.5) > 0).mean(),
                         resting_stop_avg_loss=(acc[m] - 2.5)[(acc[m] - 2.5) <= 0].mean(),
                         cost_per_round_trip=5.0))
R = pd.DataFrame(rows); R.to_csv(OUT, index=False)
pd.set_option('display.width', 200)
print(R.T.round(1).to_string())
