"""Descriptive (2026-11-24 PT): win rate vs average vs MONTHLY net for the main exit candidates on the v2 picks, user cost model (entry mid + 1/4 spread, exits at the bid,
+15 % target fills at the limit), 6.5 % and 8 % spread. Not a new test; summarises exits already tested.
Usage: python -I monthly_sweetspot.py <v2_picks_5min_dir> <bars_5min_dir> <mtf_feat.pkl> <out_dir> <scripts_dir>"""
import sys, glob, numpy as np, pandas as pd
SCR = sys.argv[5]
src = open(f'{SCR}/checklist_v2_options.py').read().split('EX = {')[0]
sys.argv = sys.argv[:5]; exec(src)
OUT = sys.argv[4]
spy = st[st.ticker == 'SPY'].sort_values('ts'); dd_ = spy.groupby('d').agg(o=('open', 'first'), c=('close', 'last')); gap = (dd_.o / dd_.c.shift(1) - 1) * 100
GAP = {str(k): v for k, v in gap.items()}; gapday = np.array([abs(GAP.get(d, 0)) >= 1.0 for d in dates])
V2 = t.rules.str.contains(r'v2(?:\||$)', regex=True).values
CANDS = {'A ATM: T15 / S20 (original rule)': ('A', 'ATM', {}, False),
     'A ATM: VWAP stop + hold while 5m fires': ('A', 'ATM', dict(vwap=True, S_=40, hold5=True), False),
     'A ATM: VWAP + hold + flat 12:45 day 0 + skip SPY-gap days (paper trader)': ('A', 'ATM', dict(vwap=True, S_=40, hold5=True, flat0=True), True),
     'A ATM: 0.25 x ATR10 stock stop + hold': ('A', 'ATM', dict(atr=0, S_=40, hold5=True), False),
     'A ATM: 0.5 x ATR10 stock stop (high win rate)': ('A', 'ATM', dict(atr=1, S_=40), False),
     'A ATM: 1.0 x ATR10 stock stop (highest win rate)': ('A', 'ATM', dict(atr=2, S_=None), False),
     'B d35: trail 10 after +15, no stop (highest average)': ('B', 'd35', dict(trail=True, S_=None), False),
     'B ATM: VWAP + hold + flat 12:45 day 0': ('B', 'ATM', dict(vwap=True, S_=40, hold5=True, flat0=True), False)}
rows = []; monthly = {}
for nm, (prof, con, kw, skipgap) in CANDS.items():
    R = np.where((t.profile.values == prof) & (t.contract.values == con) & (nval > 0) & ivlt & V2 & (~gapday if skipgap else True))[0]
    acc = sim(R, **kw); raw = acc + SL; tgt = np.isclose(acc, 15.0) & ~kw.get('trail', False)
    for sp in [6.5, 8.0]:
        net = raw - 0.25 * sp - np.where(tgt, 0, 0.5 * sp); ok = ~np.isnan(net); x = net[ok]; dts = dates[R][ok]
        mo = pd.Series(x).groupby(pd.Series(dts).str[:7].values)
        m_sum = mo.sum(); m_n = mo.size()
        top1 = np.sort(x)[:-max(1, len(x) // 100)].mean()
        rows.append(dict(strategy=nm, spread=sp, trades=len(x), trades_per_month=m_n.mean(), win=100 * (x > 0).mean(), avg_win=x[x > 0].mean(), avg_loss=x[x <= 0].mean(),
                         avg_per_trade=x.mean(), avg_fit=x[dts < CUT].mean(), avg_chk=x[dts >= CUT].mean(), avg_wo_top1pct=top1,
                         months=len(m_sum), months_positive=int((m_sum > 0).sum()), median_month=m_sum.median(), best_month=m_sum.max(), worst_month=m_sum.min()))
        if sp == 6.5: monthly[nm] = m_sum
    print('done', nm, flush=True)
G = pd.DataFrame(rows); G.to_csv(f'{OUT}/monthly_sweetspot.csv', index=False); pd.DataFrame(monthly).to_csv(f'{OUT}/monthly_sweetspot_by_month.csv')
pd.set_option('display.width', 260); pd.set_option('display.max_colwidth', 75)
print(G.round(1).to_string(index=False))
