import sys, numpy as np, pandas as pd
from scipy.stats import spearmanr
S = sys.argv[1]; P = pd.read_pickle(f'{S}/qa/picks.pkl'); z = np.load(f'{S}/qa/paths.npz'); H, L, C, VW = z['H'], z['L'], z['C'], z['VW']
sd = P.side.values[:, None]; e = P.close.values[:, None]; atr = P.atr.values[:, None]
fav = np.where(sd > 0, H, L); adv = np.where(sd > 0, L, H)
rc = sd * (C / e - 1) * 100; rf = sd * (fav / e - 1) * 100; ra = sd * (adv / e - 1) * 100   # % signed
K = C.shape[1]; G = P.grp.values; days = sorted(P.date.unique()); fitd = set(days[:2 * len(days) // 3]); P['half'] = np.where(P.date.isin(fitd), 'fit', 'chk')
def pct(x): return f'{100 * np.nanmean(x):.1f}%'
out = []
def first_touch(up, dn):
    """per row: +1 right first, -1 wrong first, 0 neither / same bar"""
    hu = np.where((rf >= up[:, None]).any(1), (rf >= up[:, None]).argmax(1), 999); hd = np.where((ra <= -dn[:, None]).any(1), (ra <= -dn[:, None]).argmax(1), 999)
    return np.where((hu < hd), 1, np.where(hd < hu, -1, 0)), hu, hd
print('=== Q4  initially right? (entry = close of the 5-min bar ending 07:00 PT; Mar 10 - Nov 20 2026, 49 tickers) ===')
for g in ['top5', 'random']:
    m = G == g; fb = np.sign(rc[m, 0])
    r1 = []
    for lab, u in [('+/-0.25 %', np.full(len(P), .25)), ('+/-0.5 %', np.full(len(P), .5)), ('+/-0.25 ATR', .25 * P.atr.values), ('+/-1.5 % (P1)', np.full(len(P), 1.5))]:
        ft, _, _ = first_touch(u, u); r1.append(f'{lab}: right {pct(ft[m] == 1)} / wrong {pct(ft[m] == -1)}')
    print(f'{g:6s} n {m.sum()}  first 5-min bar closes right {pct(fb > 0)} / wrong {pct(fb < 0)} |', ' | '.join(r1))
print('\n=== Q1  where does the move turn? (close-based peak in the trade direction, 07:00 -> 12:45 PT) ===')
pk = np.nanargmax(np.nan_to_num(rc, nan=-1e9), 1); mfe = np.nanmax(rf, 1); mae = np.nanmin(ra, 1); end = rc[:, -1]
for g in ['top5', 'random']:
    m = G == g; t = 7 * 60 + 5 * (pk[m] + 1)
    q = np.percentile(t, [25, 50, 75]).astype(int)
    print(f'{g:6s} peak time PT median {q[1]//60}:{q[1]%60:02d} (IQR {q[0]//60}:{q[0]%60:02d}-{q[2]//60}:{q[2]%60:02d}); peak within 30 min {pct(pk[m] < 6)}; at the 12:45 end {pct(pk[m] >= K - 3)}'
          f' | max favorable median {np.median(mfe[m]):.2f} % ({np.median(mfe[m] / P.atr.values[m]):.2f} ATR), max adverse median {np.median(mae[m]):.2f} %, end {np.mean(end[m]):+.3f} % avg')
# continuation: having reached +x, chance of reaching +2x before falling back to the entry price
print('  continuation: once +x reached, chance of +2x before back to entry (top5 / random):')
for x in [0.25, 0.5, 1.0]:
    row = []
    for g in ['top5', 'random']:
        m = G == g; n = 0; win = 0
        for i in np.where(m)[0]:
            a = np.where(rf[i] >= x)[0]
            if not len(a): continue
            j = a[0]; n += 1
            up = np.where(rf[i, j + 1:] >= 2 * x)[0]; dn = np.where(ra[i, j + 1:] <= 0)[0]
            u = up[0] if len(up) else 999; d_ = dn[0] if len(dn) else 999
            win += u < d_
        row.append(f'{100 * win / max(n, 1):.0f}% of {n}')
    print(f'   +{x}% -> +{2*x}%: ' + ' / '.join(row))
# turn vs VWAP: share of peaks followed (within 6 bars) by a close on the wrong side of VWAP
vwx = (sd * (C - VW)) < 0
after = np.array([vwx[i, pk[i] + 1:pk[i] + 7].any() if pk[i] < K - 1 else False for i in range(len(P))])
for g in ['top5', 'random']:
    m = G == g; first_vw = np.where(vwx[m].any(1), vwx[m].argmax(1), 999)
    print(f'{g:6s} price already on the wrong side of VWAP at entry {pct(vwx[m, 0])}; peak followed by a wrong-side VWAP close within 30 min {pct(after[m])}')
print('\n=== Q2  does anything at 07:00 predict how far / how long the move runs? (Spearman, fit = first 2/3 of days, chk = last 1/3; top5 only) ===')
T = P[G == 'top5'].copy(); T['mfe_atr'] = mfe[G == 'top5'] / T.atr; T['peak_min'] = 5 * (pk[G == 'top5'] + 1); T['end'] = end[G == 'top5']
for c in ['f15_mom', 'f60_mom', 'f5_vwap', 'f5_rs', 'f5_v2', 'f5_momturn']: T[c + '_agree'] = (T[c] * T.side > 0).astype(int)
feats = ['pre_move', 'atr', 'gap_atr', 'f5_sqfire', 'f5_coiled', 'f60_coiled', 'f15_mom_agree', 'f60_mom_agree', 'f5_vwap_agree', 'f5_rs_agree', 'f5_momturn_agree']
rows = []
for f in feats:
    r = {'feature': f}
    for y in ['mfe_atr', 'peak_min', 'end']:
        for h in ['fit', 'chk']:
            s = T[T.half == h]; rho, pv = spearmanr(s[f], s[y]); r[f'{y}_{h}'] = round(rho, 3); r[f'{y}_{h}_p'] = round(pv, 3)
    rows.append(r)
R = pd.DataFrame(rows); print(R[['feature'] + [c for c in R.columns if not c.endswith('_p') and c != 'feature']].to_string(index=False))
print('  (|rho| < 0.1 = no useful relation; p values in the saved csv)'); R.to_csv(f'{S}/qa/q2_spearman.csv', index=False)
print('\n=== Q3  stops on the stock, held to 12:45 PT otherwise (avg signed stock return %, before costs) ===')
def sim(kind, lvl=None):
    res = np.copy(end); hit = np.zeros(len(P), bool); shake = np.zeros(len(P), bool); when = np.full(len(P), np.nan)
    for i in range(len(P)):
        if kind == 'none': continue
        if kind == 'hard': s = np.where(ra[i] <= -lvl[i])[0]
        elif kind == 'vwap5': s = np.where(vwx[i])[0]
        elif kind == 'vwap15': s = np.array([j for j in np.where(vwx[i])[0] if (j + 1) % 3 == 0])
        if len(s):
            j = s[0]; hit[i] = True; when[i] = 5 * (j + 1)
            res[i] = -lvl[i] if kind == 'hard' else rc[i, j]
            shake[i] = end[i] > 0
    return res, hit, shake, when
cfg = [('no stop', 'none', None), ('hard -0.5 % (touch)', 'hard', np.full(len(P), .5)), ('hard -1 % (touch)', 'hard', np.full(len(P), 1.0)),
       ('hard -0.25 ATR (touch)', 'hard', .25 * P.atr.values), ('hard -0.5 ATR (touch)', 'hard', .5 * P.atr.values), ('VWAP, 5-min close', 'vwap5', None), ('VWAP, 15-min close', 'vwap15', None)]
rows = []
for lab, k, lv in cfg:
    res, hit, sh, wh = sim(k, lv)
    for g in ['top5', 'random']:
        m = G == g
        rows.append(dict(stop=lab, grp=g, avg=np.mean(res[m]), win=np.mean(res[m] > 0) * 100, stopped=hit[m].mean() * 100, shakeout_of_stopped=(sh[m & hit].mean() * 100 if hit[m].any() else np.nan),
                         median_min_to_stop=np.nanmedian(wh[m]), avg_fit=np.mean(res[m & (P.half.values == 'fit')]), avg_chk=np.mean(res[m & (P.half.values == 'chk')])))
Q3 = pd.DataFrame(rows); print(Q3.round(3).to_string(index=False)); Q3.to_csv(f'{S}/qa/q3_stops.csv', index=False)
# paired top5 - random per day for the no-stop and best stop
