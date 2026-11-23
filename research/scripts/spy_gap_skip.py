"""Sit out SPY-gap days (pre-registered 2026-11-23 PT) on the v2 option replays with the VWAP + hold exit and the user's cost model.
Usage: python -I spy_gap_skip.py <v2_picks_5min_dir> <bars_5min_dir> <mtf_feat.pkl> <out_dir> <scripts_dir>"""
import sys, glob, numpy as np, pandas as pd
SCR = sys.argv[5]
src = open(f'{SCR}/vwap_smart.py').read().split('def comeback(')[0]
sys.argv = sys.argv[:5]; exec(src)
OUT = sys.argv[4]
spy = st[st.ticker == 'SPY'].sort_values('ts'); dd = spy.groupby('d').agg(o=('open', 'first'), c=('close', 'last')); gap = (dd.o / dd.c.shift(1) - 1) * 100
GAP = {str(k): v for k, v in gap.items()}; tg = np.array([GAP.get(d, np.nan) for d in dates])
V2 = t.rules.str.contains(r'v2(?:\||$)', regex=True).values
rows = []
for prof, con in [('A', 'ATM'), ('A', 'd35'), ('B', 'ATM')]:
    R = np.where((t.profile.values == prof) & (t.contract.values == con) & (nval > 0) & ivlt & V2)[0]
    acc, jx, why = sim(R, RF[0], hold5=True); raw = acc + SL; ok = ~np.isnan(raw)
    for sp in [5.0, 6.5, 8.0, 10.0]:
        net = raw - (sp / 2 if sp == 10 else 0.25 * sp) - np.where(why == 1, 0 if sp < 10 else sp / 2, sp / 2)
        for thr in [0.75, 1.0, 1.5]:
            isgap = np.abs(tg[R]) >= thr
            for grp, gm in [('all days', np.ones(len(R), bool)), ('gap days skipped', ~isgap), ('gap days only', isgap)]:
                d = dict(profile=prof, contract=con, spread=sp, gap_thr=thr, group=grp)
                for part, pm in [('all', np.ones(len(R), bool)), ('fit', fit[R]), ('chk', ~fit[R])]:
                    m = ok & gm & pm; x = net[m]
                    d[f'n_{part}'] = int(m.sum()); d[f'days_{part}'] = len(set(dates[R][m])); d[f'avg_{part}'] = x.mean() if len(x) else np.nan; d[f'win_{part}'] = 100 * (x > 0).mean() if len(x) else np.nan
                d['avgwin'] = net[ok & gm][net[ok & gm] > 0].mean(); d['avgloss'] = net[ok & gm][net[ok & gm] <= 0].mean()
                for y in ['2024', '2025', '2026']:
                    m = ok & gm & (pd.Series(dates[R]).str[:4].values == y); d[f'avg_{y}'] = net[m].mean() if m.any() else np.nan
                rows.append(d)
G = pd.DataFrame(rows); G.to_csv(f'{OUT}/spy_gap_skip.csv', index=False); pd.set_option('display.width', 250)
c = ['profile', 'contract', 'spread', 'group', 'n_all', 'days_all', 'win_all', 'avgwin', 'avgloss', 'avg_all', 'avg_fit', 'avg_chk', 'avg_2024', 'avg_2025', 'avg_2026']
print(G[(G.gap_thr == 1.0)][c].round(1).to_string(index=False))
print(G[(G.spread == 8.0) & (G.group != 'all days')][['profile', 'contract', 'gap_thr', 'group', 'n_all', 'avg_fit', 'avg_chk']].round(1).to_string(index=False))
