"""DAILY LOSS LIMIT on the P0 strategy (pre-registered 2026-11-24 PT).
Usage: python -I daily_loss_limit.py <v2_picks_5min_dir> <bars_5min_dir> <mtf_feat.pkl> <out_dir> <scripts_dir>"""
import sys, numpy as np, pandas as pd
SCR = sys.argv[5]
src = open(f'{SCR}/vwap_smart.py').read().split('def sim(R, rf')[0]
src = src.replace("STR5 = np.zeros((N, L_), bool);", "STR5 = np.zeros((N, L_), bool); BDM = np.full((N, L_), -1, np.int16); MINM = np.zeros((N, L_), np.int16); TSM = np.full((N, L_), np.iinfo(np.int64).max);")
src = src.replace("    STR5[i, :n] = sb['mc'][qq] == ('aqua' if s > 0 else 'red')",
                  "    STR5[i, :n] = sb['mc'][qq] == ('aqua' if s > 0 else 'red'); BDM[i, :n] = bd[:n]; MINM[i, :n] = mins[:n]; TSM[i, :n] = tsn")
sys.argv = sys.argv[:5]; exec(src)
OUT = sys.argv[4]; VW = RF[0]
def sim(R, T=15):
    """P0 exits: VWAP stop, -40 % catastrophe, +15 % -> hold while 5-min strong (floor +16), sell by 12:45 PT day 0. Returns raw % (no costs), exit bar, target flag."""
    o_, h_, l_, c_ = O[R], H[R], Lo[R], C[R]; V = valid[R]; TI = TIME[R]; s5 = STR5[R]; vw = VW[R]; bd = BDM[R]; mn = MINM[R]; n = len(R); last = nval[R] - 1
    e0 = o_[:, 0]; raw = np.full(n, np.nan); jx = np.full(n, -1); tg = np.zeros(n, bool); done = np.isnan(e0); act = np.zeros(n, bool)
    tgt = e0 * 1.15; flo = e0 * 1.16; stp = e0 * 0.6
    def close(m, px, j):
        nonlocal done
        raw[m] = (px[m] / e0[m] - 1) * 100; jx[m] = j; done |= m
    for j in range(int(last.max()) + 1):
        a = ~done & V[:, j]
        if not a.any(): continue
        o, h, l, c = o_[:, j], h_[:, j], l_[:, j], c_[:, j]; later = j > 0
        m = a & TI[:, j] & later; close(m, o, j); a &= ~m
        m = a & later & ((bd[:, j] > 0) | (mn[:, j] >= 945)); close(m, o, j); a &= ~m
        m = a & act & ~s5[:, j] & later; close(m, o, j); a &= ~m
        m = a & later & ~act & vw[:, j]; close(m, o, j); a &= ~m
        lvl = np.where(act, np.maximum(stp, flo), stp)
        m = a & (l <= lvl); fill = np.minimum(np.where(j == 0, e0, o), lvl); raw[m] = (fill[m] / e0[m] - 1) * 100; jx[m] = j; done |= m; a &= ~m
        th = a & ~act & (h >= tgt); sell = th & ~s5[:, j]; raw[sell] = 15.0; jx[sell] = j; tg[sell] = True; done |= sell; a &= ~sell; act |= th & s5[:, j]
        m = a & (j == last); close(m, c, j)
    return raw, jx, tg
spy = st[st.ticker == 'SPY'].sort_values('ts'); dd_ = spy.groupby('d').agg(o=('open', 'first'), c=('close', 'last')); gap = (dd_.o / dd_.c.shift(1) - 1) * 100
GAP = {str(k): v for k, v in gap.items()}; gapday = np.array([abs(GAP.get(d, 0)) >= 1.0 for d in dates])
V2 = t.rules.str.contains(r'v2(?:\||$)', regex=True).values
rows, trig_rows = [], []
for con in ['ATM', 'd35']:
    R = np.where((t.profile.values == 'A') & (t.contract.values == con) & (nval > 0) & ivlt & V2 & ~gapday)[0]
    raw, jx, tg = sim(R); ok = ~np.isnan(raw) & (jx >= 0); R, raw, jx, tg = R[ok], raw[ok], jx[ok], tg[ok]
    dts = dates[R]; ext = TSM[R, jx]
    for sp in [6.5, 8.0]:
        base = raw - 0.25 * sp - np.where(tg, 0, 0.5 * sp)
        for L in [None, 20, 30, 40]:
            net = base.copy(); trig_days = 0
            if L is not None:
                for d in np.unique(dts):
                    ks = np.where(dts == d)[0]
                    grid = np.unique(np.concatenate([TSM[R[k], :jx[k] + 1] for k in ks]))
                    for tt in grid:
                        vals = []; open_k = []
                        for k in ks:
                            i = R[k]
                            if tt >= ext[k]: vals.append(base[k]); continue
                            jj = np.searchsorted(TSM[i, :jx[k] + 1], tt, side='right') - 1
                            mk = ((C[i, jj] / O[i, 0] - 1) * 100 if jj >= 0 else 0.0) - 0.75 * sp
                            vals.append(mk); open_k.append((k, mk))
                        if open_k and np.mean(vals) <= -L:
                            trig_days += 1
                            for k, mk in open_k:
                                net[k] = mk
                                if sp == 8.0: trig_rows.append(dict(contract=con, L=L, date=d, ticker=t.ticker.iat[R[k]], limit_exit=mk, without_limit=base[k]))
                            break
            mo = pd.Series(net).groupby(pd.Series(dts).str[:7].values).sum(); dayavg = pd.Series(net).groupby(dts).mean()
            rows.append(dict(contract=con, spread=sp, limit='none' if L is None else f'-{L}% of day premium', trades=len(net), win=100 * (net > 0).mean(),
                             avg=net.mean(), avg_fit=net[dts < CUT].mean(), avg_chk=net[dts >= CUT].mean(), months_pos=int((mo > 0).sum()), months=len(mo),
                             median_month=mo.median(), worst_month=mo.min(), worst_day_avg=dayavg.min(), days_triggered=trig_days))
        print('done', con, sp, flush=True)
G = pd.DataFrame(rows); G.to_csv(f'{OUT}/daily_loss_limit.csv', index=False); T_ = pd.DataFrame(trig_rows); T_.to_csv(f'{OUT}/daily_loss_limit_triggers.csv', index=False)
pd.set_option('display.width', 250); print(G.round(1).to_string(index=False))
if len(T_):
    print(T_.groupby(['contract', 'L']).apply(lambda z: pd.Series({'closed_by_limit': len(z), 'avg_at_limit': z.limit_exit.mean(), 'avg_without_limit': z.without_limit.mean(),
          'would_have_recovered_pct': 100 * (z.without_limit > z.limit_exit).mean()})).round(1).to_string())
