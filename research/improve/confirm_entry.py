"""CONFIRM-THEN-ENTER on P0 (pre-registered 2026-11-25 16:58 PT in research/IMPROVE_LEDGER.md).
Usage: python -I confirm_entry.py <v2_picks_5min_dir> <bars_5min_dir> <feat.pkl> <out_dir>"""
import sys, os, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(f'{HERE}/vwap_smart_fw.py').read()
src = src.replace("MINM = np.zeros((N, L_), np.int16);", "MINM = np.zeros((N, L_), np.int16); TSM = np.full((N, L_), np.iinfo(np.int64).max);")
src = src.replace("; BDM[i, :n] = bd[:n]; MINM[i, :n] = mins[:n]", "; BDM[i, :n] = bd[:n]; MINM[i, :n] = mins[:n]; TSM[i, :n] = tsn")
assert 'TSM[i, :n] = tsn' in src
sys.argv = sys.argv[:5]; exec(src)
OUT = sys.argv[4]; rng = np.random.default_rng(20261126)
sf = open(f'{HERE}/stress_filters.py').read(); exec('def sim(' + sf.split('def sim(')[1].split('# ---- day context')[0])
spy = st[st.ticker == 'SPY'].sort_values('ts'); dd_ = spy.groupby('d').agg(o=('open', 'first'), c=('close', 'last')); gap = (dd_.o / dd_.c.shift(1) - 1) * 100
GAP = {str(k): v for k, v in gap.items()}; gapday = np.array([abs(GAP.get(d, 0)) >= 1.0 for d in dates])
V2 = t.rules.str.contains(r'v2(?:\||$)', regex=True).values
DE = de.dt.tz_convert('UTC').dt.tz_localize(None).values.astype('datetime64[ns]').astype(np.int64)
BASE = dict(O=O, H=H, Lo=Lo, C=C, valid=valid, TIME=TIME, STR5=STR5, VW=RF[0], BDM=BDM, MINM=MINM, nval=nval)
def shifted(k):
    """(fixed 2026-11-25 17:3x PT: v1 wrongly dropped trades whose first option bar is already after the confirmation time) rows entered k bars (5 min each) after the signal if every stock bar closed since the signal is on the trade's side; else row emptied"""
    sh = np.full(N, -1)
    for i in range(N):
        if nval[i] == 0: continue
        sb = SB.get(t.ticker.iat[i])
        if sb is None: continue
        p0 = np.searchsorted(sb['end'], DE[i], side='right') - 1
        if p0 < 0 or p0 + k >= len(sb['c']): continue
        okc = all(sb['di'][p0 + m] == sb['di'][p0] and sg[i] * (sb['c'][p0 + m] - sb['vw'][p0 + m]) > 0 for m in range(1, k + 1))
        if not okc: continue                       # a confirmation stock bar closed on the wrong side of VWAP (or not the same session)
        j = np.searchsorted(TSM[i, :nval[i]], DE[i] + k * 300 * 10 ** 9, side='left')
        if j >= nval[i]: continue                  # no option bar after the confirmation time
        sh[i] = j
    A = {}
    for nm in ['O', 'H', 'Lo', 'C']: A[nm] = np.full((N, L_), np.nan)
    for nm, fill, dt in [('valid', False, bool), ('TIME', False, bool), ('STR5', False, bool), ('VW', False, bool), ('BDM', -1, np.int16), ('MINM', 0, np.int16)]: A[nm] = np.full((N, L_), fill, dt)
    for i in np.where(sh >= 0)[0]:
        j = sh[i]; m = L_ - j
        for nm in ['O', 'H', 'Lo', 'C', 'valid', 'TIME', 'STR5', 'VW', 'BDM', 'MINM']: A[nm][i, :m] = BASE[nm][i, j:]
    A['nval'] = A['valid'].sum(1); return A, sh
rows, keep_tr = [], {}
for con in ['ATM', 'd35']:
    sel = (t.profile.values == 'A') & (t.contract.values == con) & ivlt & V2 & ~gapday
    res = {}
    for nm, k in [('P0 (base)', 0), ('C1 confirm 1 bar, enter 07:05 PT', 1), ('C2 confirm 2 bars, enter 07:10 PT', 2)]:
        A, sh = (BASE, None) if k == 0 else shifted(k)
        globals().update(A)
        R = np.where(sel & (nval > 0))[0]; raw, jx, why = sim(R); ok = ~np.isnan(raw) & (jx >= 0)
        res[nm] = (R[ok], raw[ok], why[ok], jx[ok])
    globals().update(BASE)
    b_R = res['P0 (base)'][0]
    for sp in [5.0, 6.5, 8.0, 10.0]:
        bR, braw, bwhy, _ = res['P0 (base)']; bnet = netc(braw, bwhy, sp); bdts = dates[bR]; base_day = pd.Series(bnet).groupby(bdts).sum()
        for nm, (R, raw, why, jx) in res.items():
            net = netc(raw, why, sp); dx = dates[R]; d = dict(contract=con, spread=sp, variant=nm)
            for part, pm in [('all', np.ones(len(R), bool)), ('fit', dx < CUT), ('chk', dx >= CUT)]:
                xx = net[pm]; mo = pd.Series(xx).groupby(pd.Series(dx[pm]).str[:7].values).sum()
                d[f'n_{part}'] = len(xx); d[f'days_{part}'] = len(set(dx[pm])); d[f'avg_{part}'] = xx.mean() if len(xx) else np.nan
                d[f'monthly_sum_{part}'] = mo.sum(); d[f'months_pos_{part}'] = int((mo > 0).sum()); d[f'months_{part}'] = len(mo)
            x = net; d['win'] = 100 * (x > 0).mean(); d['avg_win'] = x[x > 0].mean(); d['avg_loss'] = x[x <= 0].mean()
            mo = pd.Series(x).groupby(pd.Series(dx).str[:7].values).sum(); d['median_month'] = mo.median(); d['worst_month'] = mo.min()
            d['avg_wo_top1pct'] = np.sort(x)[:-max(1, len(x) // 100)].mean(); d['avg_gross'] = (raw).mean()
            for y in ['2024', '2025', '2026']:
                ym = pd.Series(dx).str[:4].values == y; d[f'avg_{y}'] = x[ym].mean() if ym.any() else np.nan
            if nm != 'P0 (base)':
                vday = pd.Series(x).groupby(dx).sum().reindex(base_day.index).fillna(0.0); diff = (vday - base_day).values
                for part, dm in [('all', np.ones(len(diff), bool)), ('fit', base_day.index.values < CUT), ('chk', base_day.index.values >= CUT)]:
                    dd = diff[dm]; s = rng.choice([-1.0, 1.0], size=(4000, len(dd)))
                    d[f'daydiff_{part}'] = dd.mean(); d[f'p_{part}'] = (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 4001
                if sp == 8.0:   # null: drop the same number of random P0 trades, per period
                    for part in ['fit', 'chk']:
                        bm = (bdts < CUT) if part == 'fit' else (bdts >= CUT); bx = bnet[bm]; kk = int(((dx < CUT) if part == 'fit' else (dx >= CUT)).sum())
                        sims = np.array([rng.choice(bx, kk, replace=False).mean() for _ in range(2000)]) if 0 < kk <= len(bx) else np.array([np.nan])
                        d[f'null95_avg_{part}'] = np.nanpercentile(sims, 95)
            rows.append(d)
    if con == 'ATM':
        R, raw, why, jx = res['C1 confirm 1 bar, enter 07:05 PT']; net = netc(raw, why, 6.5)
        print('C1 exit mix (6.5 %):', pd.Series(net).groupby(np.where((why == 3) & (jx == 1), 'VWAP bar1', why.astype(str))).agg(['size', 'mean']).round(2).to_dict(), flush=True)
    print('done', con, flush=True)
G = pd.DataFrame(rows)
fam = G[(G.contract == 'ATM') & (G.spread == 8.0) & (G.variant != 'P0 (base)')].copy()
p = fam.p_all.values; o = np.argsort(p); q = np.empty(len(p)); q[o] = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
fam['q'] = q; G = G.merge(fam[['variant', 'q']], on='variant', how='left')
def passes(v):
    g = G[(G.contract == 'ATM') & (G.variant == v)]
    prof = all((r.avg_fit > 0) and (r.avg_chk > 0) and (r.monthly_sum_fit > 0) and (r.monthly_sum_chk > 0) for r in g[g.spread < 10].itertuples())
    r8 = g[g.spread == 8.0].iloc[0]; return prof and r8.n_chk >= 100 and r8.days_chk >= 30 and r8.q < 0.10
G['PASS'] = G.variant.map(lambda v: passes(v) if v != 'P0 (base)' else False)
G.to_csv(f'{OUT}/confirm_entry.csv', index=False)
pd.set_option('display.width', 320); pd.set_option('display.max_columns', 70)
print(G.round(2).to_string(index=False))
