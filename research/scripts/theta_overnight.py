"""Theta / overnight anatomy (descriptive, 2026-11-23 PT): how much holding past day 0 costs on the v2 picks with the VWAP stop (+ hold) exit.
Usage: python -I theta_overnight.py <v2_picks_5min_dir> <bars_5min_dir> <mtf_feat.pkl> <out_dir> <scripts_dir>"""
import sys, numpy as np, pandas as pd
SCR = sys.argv[5]
src = open(f'{SCR}/vwap_smart.py').read().split('def sim(R, rf')[0]
src = src.replace("STR5 = np.zeros((N, L_), bool);", "STR5 = np.zeros((N, L_), bool); BDM = np.full((N, L_), -1, np.int16); MINM = np.zeros((N, L_), np.int16); SPX = np.full((N, L_), np.nan);")
src = src.replace("    STR5[i, :n] = sb['mc'][qq] == ('aqua' if s > 0 else 'red')",
"    STR5[i, :n] = sb['mc'][qq] == ('aqua' if s > 0 else 'red'); BDM[i, :n] = bd[:n]; MINM[i, :n] = mins[:n]; SPX[i, :n] = sb['c'][qq]")
sys.argv = sys.argv[:5]; exec(src)
OUT = sys.argv[4]; VW = RF[0]
def sim(R, hold5, flat0=False, T=15):
    o_, h_, l_, c_ = O[R], H[R], Lo[R], C[R]; V = valid[R]; TI = TIME[R]; s5 = STR5[R]; vw = VW[R]; bd = BDM[R]; mn = MINM[R]; n = len(R); last = nval[R] - 1
    e0 = o_[:, 0]; acc = np.full(n, np.nan); jx = np.full(n, -1); done = np.isnan(e0); act = np.zeros(n, bool)
    tgt = e0 * (1 + (T + SL) / 100); flo = e0 * (1 + (T + 1 + SL) / 100); stp = e0 * 0.6
    def close(m, px, j):
        nonlocal done
        acc[m] = (px[m] / e0[m] - 1) * 100 - SL; jx[m] = j; done |= m
    for j in range(int(last.max()) + 1):
        a = ~done & V[:, j]
        if not a.any(): continue
        o, h, l, c = o_[:, j], h_[:, j], l_[:, j], c_[:, j]; later = j > 0
        m = a & TI[:, j] & later; close(m, o, j); a &= ~m
        if flat0: m = a & later & ((bd[:, j] > 0) | (mn[:, j] >= 945)); close(m, o, j); a &= ~m
        if hold5: m = a & act & ~s5[:, j] & later; close(m, o, j); a &= ~m
        m = a & later & ~act & vw[:, j]; close(m, o, j); a &= ~m
        lvl = np.where(act, np.maximum(stp, flo), stp) if hold5 else stp
        m = a & (l <= lvl); fill = np.minimum(np.where(j == 0, e0, o), lvl); acc[m] = (fill[m] / e0[m] - 1) * 100 - SL; jx[m] = j; done |= m; a &= ~m
        th = a & ~act & (h >= tgt)
        if hold5: sell = th & ~s5[:, j]; acc[sell] = T; jx[sell] = j; done |= sell; a &= ~sell; act |= th & s5[:, j]
        else: acc[th] = T; jx[th] = j; done |= th; a &= ~th
        m = a & (j == last); close(m, c, j)
    return acc - 2.5, jx
V2 = t.rules.str.contains(r'v2(?:\||$)', regex=True).values
out = []
for prof in ['A', 'B']:
    R = np.where((t.profile.values == prof) & (t.contract.values == 'ATM') & (nval > 0) & ivlt & V2)[0]
    for nm, kw in [('VWAP stop + hold', dict(hold5=True)), ('VWAP stop, T15', dict(hold5=False)), ('VWAP stop + hold, flat 12:45 PT day 0', dict(hold5=True, flat0=True)),
                   ('VWAP stop, T15, flat 12:45 PT day 0', dict(hold5=False, flat0=True))]:
        r5, jx = sim(R, **kw); ok = ~np.isnan(r5); exday = np.where(jx >= 0, BDM[R, np.maximum(jx, 0)], -1)
        d = dict(profile=prof, exit=nm, n=int(ok.sum()), win=100 * (r5[ok] > 0).mean(), avg5=r5[ok].mean(), avg5_fit=r5[ok & fit[R]].mean(), avg5_chk=r5[ok & ~fit[R]].mean())
        for k in [0, 1, 2]:
            m = ok & (exday == k) if k < 2 else ok & (exday >= 2)
            d[f'exit_day{k}_pct'] = 100 * m.sum() / ok.sum(); d[f'exit_day{k}_avg'] = r5[m].mean() if m.any() else np.nan
        out.append(d)
        if nm == 'VWAP stop + hold':
            # trades still open at the day-0 close: mark-to-market at the last day-0 bar vs final result, split by in-profit or not
            rows = []
            for k, i in enumerate(R):
                if not ok[k] or exday[k] == 0: continue
                d0 = np.where((BDM[i, :nval[i]] == 0))[0]
                if not len(d0): continue
                j0 = d0[-1]; m2m = (C[i, j0] / O[i, 0] - 1) * 100 - 5.0
                d1 = np.where(BDM[i, :nval[i]] == 1)[0]
                on = (O[i, d1[0]] / C[i, j0] - 1) * 100 if len(d1) else np.nan
                sm = sg[i] * (SPX[i, d1[0]] / SPX[i, j0] - 1) * 100 if len(d1) else np.nan
                rows.append(dict(i=i, m2m_day0_close=m2m, final=r5[k], overnight_opt=on, overnight_stock=sm))
            Z = pd.DataFrame(rows); Z['up_at_close'] = Z.m2m_day0_close > 0
            print(prof, 'held overnight:', len(Z), 'of', int(ok.sum()), f'({100 * len(Z) / ok.sum():.0f} %)')
            print(Z.groupby('up_at_close')[['m2m_day0_close', 'final', 'overnight_opt', 'overnight_stock']].agg(['mean', 'count']).round(1).to_string())
            flat = Z[Z.overnight_stock.abs() < 0.25]
            print(prof, 'overnight option change when the stock moved < 0.25 % overnight (pure decay + IV):', round(flat.overnight_opt.median(), 1), '% median,',
                  round(flat.overnight_opt.mean(), 1), '% mean, n', len(flat))
            Z.to_csv(f'{OUT}/overnight_{prof}.csv', index=False)
G = pd.DataFrame(out); G.to_csv(f'{OUT}/theta_overnight.csv', index=False); pd.set_option('display.width', 250); print(G.round(1).to_string(index=False))
