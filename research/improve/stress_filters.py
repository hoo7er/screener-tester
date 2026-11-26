"""PRE-OPEN STRESS DAY FILTERS and SPY ALIGNMENT on P0 (pre-registered 2026-11-25 16:45 PT in research/IMPROVE_LEDGER.md).
Usage: python -I stress_filters.py <v2_picks_5min_dir> <bars_5min_dir> <feat.pkl> <out_dir> <vix_daily.csv>"""
import sys, os, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); VIXF = sys.argv[5]
src = open(f'{HERE}/vwap_smart_fw.py').read()
sys.argv = sys.argv[:5]; exec(src)
OUT = sys.argv[4]; VW = RF[0]; rng = np.random.default_rng(20261125)
def sim(R, T=15):
    """P0 exits. why: 1 target, 2 catastrophe, 3 VWAP, 4 hold exit/floor, 5 flat 12:45, 6 time/end. Returns raw %, exit bar, why."""
    o_, h_, l_, c_ = O[R], H[R], Lo[R], C[R]; V = valid[R]; TI = TIME[R]; s5 = STR5[R]; vw = VW[R]; bd = BDM[R]; mn = MINM[R]; n = len(R); last = nval[R] - 1
    e0 = o_[:, 0]; raw = np.full(n, np.nan); jx = np.full(n, -1); why = np.zeros(n, np.int8); done = np.isnan(e0); act = np.zeros(n, bool)
    tgt = e0 * 1.15; flo = e0 * 1.16; stp = e0 * 0.6
    def close(m, px, j, code):
        nonlocal done
        raw[m] = (px[m] / e0[m] - 1) * 100; jx[m] = j; why[m] = code; done |= m
    for j in range(int(last.max()) + 1):
        a = ~done & V[:, j]
        if not a.any(): continue
        o, h, l, c = o_[:, j], h_[:, j], l_[:, j], c_[:, j]; later = j > 0
        m = a & TI[:, j] & later; close(m, o, j, 6); a &= ~m
        m = a & later & ((bd[:, j] > 0) | (mn[:, j] >= 945)); close(m, o, j, 5); a &= ~m
        m = a & act & ~s5[:, j] & later; close(m, o, j, 4); a &= ~m
        m = a & later & ~act & vw[:, j]; close(m, o, j, 3); a &= ~m
        lvl = np.where(act, np.maximum(stp, flo), stp)
        m = a & (l <= lvl); fill = np.minimum(np.where(j == 0, e0, o), lvl); raw[m] = (fill[m] / e0[m] - 1) * 100; jx[m] = j; why[m] = np.where(act[m], 4, 2); done |= m; a &= ~m
        th = a & ~act & (h >= tgt); sell = th & ~s5[:, j]; raw[sell] = 15.0; jx[sell] = j; why[sell] = 1; done |= sell; a &= ~sell; act |= th & s5[:, j]
        m = a & (j == last); close(m, c, j, 6)
    return raw, jx, why
def netc(raw, why, sp):
    tg = why == 1
    if sp == 10: return raw - 5.0 - 5.0
    return raw - 0.25 * sp - np.where(tg, 0, 0.5 * sp)
# ---- day context known before / at the open ----
spy = st[st.ticker == 'SPY'].sort_values('ts'); dd_ = spy.groupby('d').agg(o=('open', 'first'), c=('close', 'last')); gap = (dd_.o / dd_.c.shift(1) - 1) * 100
GAP = {str(k): v for k, v in gap.items()}; gapday = np.array([abs(GAP.get(d, 0)) >= 1.0 for d in dates])
mm_ = spy.ts.dt.hour * 60 + spy.ts.dt.minute
o930 = spy[mm_ == 570].set_index('d').open; c955 = spy[mm_ == 595].set_index('d').close
SPYMV = {str(k): v for k, v in ((c955 / o930 - 1) * 100).dropna().items()}
vx = pd.read_csv(VIXF); vx.columns = ['date', 'vix', 'vix9d', 'vvix']; vx['date'] = vx.date.astype(str).str[:10]; vx = vx[vx.date < '2026-11-21'].sort_values('date').reset_index(drop=True)
vx['ratio'] = vx.vix9d / vx.vix; vx['vchg'] = vx.vix / vx.vix.shift(1)
vxd = vx.date.values
def prior(dstr):
    k = np.searchsorted(vxd, dstr, side='left') - 1
    return vx.iloc[k] if k >= 0 else None
V2 = t.rules.str.contains(r'v2(?:\||$)', regex=True).values
ud = sorted(set(dates)); PR = {d: prior(d) for d in ud}
fitdays = [d for d in ud if d < CUT and PR[d] is not None]
vv80 = np.nanpercentile([PR[d].vvix for d in fitdays], 80)
F1 = {d: PR[d] is not None and PR[d].ratio >= 1.0 for d in ud}; F2 = {d: PR[d] is not None and PR[d].vchg >= 1.10 for d in ud}; F3 = {d: PR[d] is not None and PR[d].vvix >= vv80 for d in ud}
print('VVIX fit 80th pct', round(vv80, 2), flush=True)
rows, cmp_rows, inst = [], [], []
for con in ['ATM', 'd35']:
    R = np.where((t.profile.values == 'A') & (t.contract.values == con) & (nval > 0) & ivlt & V2 & ~gapday)[0]
    raw, jx, why = sim(R); ok = ~np.isnan(raw) & (jx >= 0); R, raw, jx, why = R[ok], raw[ok], jx[ok], why[ok]
    dts = dates[R]; side = sg[R]; smv = np.array([SPYMV.get(d, np.nan) for d in dts])
    pd.DataFrame(dict(date=dts, ticker=t.ticker.values[R], side=side, spy_move=smv, why=why, jx=jx, net65=netc(raw, why, 6.5), net8=netc(raw, why, 8.0),
                      F1=[F1[d] for d in dts], F2=[F2[d] for d in dts], F3=[F3[d] for d in dts])).to_csv(f'{OUT}/stress_trades_{con}.csv', index=False)
    masks = {'P0 (base)': np.ones(len(R), bool),
             'F1 skip VIX9D/VIX >= 1.00': ~np.array([F1[d] for d in dts]),
             'F2 skip VIX up >= 10 %': ~np.array([F2[d] for d in dts]),
             'F3 skip VVIX >= fit p80': ~np.array([F3[d] for d in dts]),
             'S1 against SPY 06:30-07:00 PT move': np.sign(smv) == -side,
             'S2 with SPY 06:30-07:00 PT move': np.sign(smv) == side}
    for sp in [5.0, 6.5, 8.0, 10.0]:
        net = netc(raw, why, sp)
        base_day = pd.Series(net).groupby(dts).sum()
        for nm, mk in masks.items():
            x = net[mk]; dx = dts[mk]; d = dict(contract=con, spread=sp, variant=nm)
            for part, pm in [('all', np.ones(mk.sum(), bool)), ('fit', dx < CUT), ('chk', dx >= CUT)]:
                xx = x[pm]; mo = pd.Series(xx).groupby(pd.Series(dx[pm]).str[:7].values).sum()
                d[f'n_{part}'] = len(xx); d[f'days_{part}'] = len(set(dx[pm])); d[f'avg_{part}'] = xx.mean() if len(xx) else np.nan
                d[f'monthly_sum_{part}'] = mo.sum(); d[f'months_pos_{part}'] = int((mo > 0).sum()); d[f'months_{part}'] = len(mo)
            d['win'] = 100 * (x > 0).mean(); d['avg_win'] = x[x > 0].mean(); d['avg_loss'] = x[x <= 0].mean()
            mo = pd.Series(x).groupby(pd.Series(dx).str[:7].values).sum(); d['median_month'] = mo.median(); d['worst_month'] = mo.min()
            d['avg_wo_top1pct'] = np.sort(x)[:-max(1, len(x) // 100)].mean()
            for y in ['2024', '2025', '2026']:
                ym = pd.Series(dx).str[:4].values == y; d[f'avg_{y}'] = x[ym].mean() if ym.any() else np.nan
            if nm != 'P0 (base)':
                vday = pd.Series(x).groupby(dx).sum().reindex(base_day.index).fillna(0.0); diff = (vday - base_day).values
                for part, dm in [('all', np.ones(len(diff), bool)), ('fit', base_day.index.values < CUT), ('chk', base_day.index.values >= CUT)]:
                    dd = diff[dm]; s = rng.choice([-1.0, 1.0], size=(4000, len(dd)))
                    d[f'daydiff_{part}'] = dd.mean(); d[f'p_{part}'] = (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 4001
            rows.append(d)
        if sp == 6.5 and con == 'ATM':
            for k in [0, 1]:
                m = (why == 3) & (jx == k + 1) if k else (why == 3) & (jx <= 1)
                inst.append(dict(what=f'VWAP exit on option bar <= {k + 1} after entry' if k == 0 else 'VWAP exit exactly on bar 2', n=int(m.sum()), share=100 * m.mean(), avg_net=net[m].mean()))
            m = why == 3; inst.append(dict(what='all VWAP exits', n=int(m.sum()), share=100 * m.mean(), avg_net=net[m].mean()))
            for code, nmw in [(1, 'target +15'), (2, 'catastrophe -40'), (4, 'hold exit / floor'), (5, 'flat 12:45 PT'), (6, 'end / time')]:
                m = why == code; inst.append(dict(what=nmw, n=int(m.sum()), share=100 * m.mean(), avg_net=net[m].mean() if m.any() else np.nan))
    print('done', con, flush=True)
G = pd.DataFrame(rows)
fam = G[(G.contract == 'ATM') & (G.spread == 8.0) & (G.variant != 'P0 (base)')].copy()
p = fam.p_all.values; o = np.argsort(p); q = np.empty(len(p)); q[o] = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
fam['q'] = q; G = G.merge(fam[['variant', 'q']], on='variant', how='left')
def passes(v):
    g = G[(G.contract == 'ATM') & (G.variant == v)]
    prof = all((r.avg_fit > 0) and (r.avg_chk > 0) and (r.monthly_sum_fit > 0) and (r.monthly_sum_chk > 0) for r in g[g.spread < 10].itertuples())
    r8 = g[g.spread == 8.0].iloc[0]
    return prof and r8.n_chk >= 100 and r8.days_chk >= 30 and r8.q < 0.10
G['PASS'] = G.variant.map(lambda v: passes(v) if v != 'P0 (base)' else False)
G.to_csv(f'{OUT}/stress_filters.csv', index=False); pd.DataFrame(inst).to_csv(f'{OUT}/stress_filters_exit_reasons.csv', index=False)
pd.set_option('display.width', 300); pd.set_option('display.max_columns', 60)
c = ['contract', 'spread', 'variant', 'n_all', 'days_all', 'win', 'avg_win', 'avg_loss', 'avg_all', 'avg_fit', 'avg_chk', 'n_chk', 'days_chk', 'monthly_sum_fit', 'monthly_sum_chk',
     'months_pos_all', 'months_all', 'median_month', 'worst_month', 'avg_wo_top1pct', 'avg_2024', 'avg_2025', 'avg_2026', 'daydiff_fit', 'daydiff_chk', 'p_all', 'q', 'PASS']
print(G[c].round(2).to_string(index=False)); print(pd.DataFrame(inst).round(2).to_string(index=False))
