"""Deep look at M1 ('stock gaps >= 0.5 ATR in the same direction as a SPY gap >= 0.25 %, go with it'), exploratory (post-hoc splits of a tested rule).
Signed stock path from the 06:30 PT open (gap direction): +1 h, +2 h, +4 h, 13:00 PT close, next close; by SPY gap size, stock gap size, pre-market volume, side, year;
vs the same stocks/days traded the OTHER way and vs all stocks traded in the SPY-gap direction. Also: did the stock fill its gap? Usage: python -I m1_dive.py <scratch_dir> <out_csv>"""
import sys, pickle, numpy as np, pandas as pd
S, OUT = sys.argv[1], sys.argv[2]; NY = 'America/New_York'; CUT = '2025-12-30'
D = pd.read_pickle(f'{S}/pmo/pm_rows.pkl')
sb = pickle.load(open(f'{S}/big/stock.clean.pkl', 'rb'))['adj']
paths = {}
for tk, s in sb.items():
    s = s.sort_index(); s.index = s.index.tz_convert(NY); m = s.index.hour * 60 + s.index.minute; s = s[(m >= 570) & (m < 960)]
    dd = np.array([str(x) for x in s.index.date]); C = s.Close.values; O = s.Open.values; L = s.Low.values; H = s.High.values
    ud, fi = np.unique(dd, return_index=True); order = np.argsort(fi); ud, fi = ud[order], fi[order]
    li = np.r_[fi[1:] - 1, len(dd) - 1]
    for k, day in enumerate(ud):
        f, l = fi[k], li[k]
        if l - f < 25: continue
        nxt_close = C[li[k + 1]] if k + 1 < len(ud) else np.nan
        prev_close = C[li[k - 1]] if k > 0 else np.nan
        paths[(tk, day)] = (O[f], C[f + 3], C[f + 7], C[f + 15], C[l], nxt_close, prev_close, L[f:l + 1].min(), H[f:l + 1].max())
rows = []
for r in D[D.side == 'CALL'].itertuples():          # one row per ticker-day; direction set below
    p = paths.get((r.ticker, r.date))
    if p is None or not np.isfinite(r.spy_gap_with): continue
    o, c1, c2, c4, cc, nc, pc, lo, hi = p
    spy_dir = np.sign(r.spy_gap_with) if abs(r.spy_gap_with) >= 0.25 else 0
    gap_dir = np.sign(r.gap_atr_with)
    sg = gap_dir if gap_dir != 0 else 1
    ret = lambda x: sg * (x / o - 1) * 100
    filled = (lo <= pc) if sg > 0 else (hi >= pc)
    rows.append(dict(date=r.date, ticker=r.ticker, gap_atr=abs(r.gap_atr_with), gap_pct=abs(r.gap_pct), pmv=r.pmv_ratio, spy_gap=abs(r.spy_gap_with),
                     same_as_spy=(spy_dir != 0) and (gap_dir == spy_dir), opp_to_spy=(spy_dir != 0) and (gap_dir == -spy_dir), spy_day=spy_dir != 0,
                     side='CALL' if sg > 0 else 'PUT', r1h=ret(c1), r2h=ret(c2), r4h=ret(c4), rclose=ret(cc), rnext=ret(nc), filled_gap=filled))
X = pd.DataFrame(rows)
X['part'] = np.where(X.date < CUT, 'fit', 'chk'); X['year'] = X.date.str[:4]
M1 = (X.gap_atr >= 0.5) & X.same_as_spy
def summ(m, label):
    x = X[m]
    out = dict(group=label, n=len(x), days=x.date.nunique())
    for c in ['r1h', 'r2h', 'r4h', 'rclose', 'rnext']:
        out[f'{c}_mean'] = x[c].mean(); out[f'{c}_right_pct'] = 100 * (x[c] > 0).mean()
    out['gap_filled_pct'] = 100 * x.filled_gap.mean()
    return out
res = []
for part in ['all', 'fit', 'chk']:
    pm = (X.part == part) if part != 'all' else pd.Series(True, index=X.index)
    res.append({**summ(M1 & pm, 'M1: big gap with SPY'), 'part': part})
    res.append({**summ((X.gap_atr < 0.5) & X.spy_day & pm, 'small/no gap on SPY-gap days (direction = own gap)'), 'part': part})
    res.append({**summ((X.gap_atr >= 0.5) & X.opp_to_spy & pm, 'big gap AGAINST SPY'), 'part': part})
    res.append({**summ((X.gap_atr >= 0.5) & ~X.spy_day & pm, 'big gap, SPY flat'), 'part': part})
for nm, m in [('M1 & SPY gap 0.25-0.5 %', M1 & (X.spy_gap < 0.5)), ('M1 & SPY gap 0.5-1 %', M1 & (X.spy_gap >= 0.5) & (X.spy_gap < 1)), ('M1 & SPY gap >= 1 %', M1 & (X.spy_gap >= 1)),
              ('M1 & stock gap 0.5-1 ATR', M1 & (X.gap_atr < 1)), ('M1 & stock gap 1-2 ATR', M1 & (X.gap_atr >= 1) & (X.gap_atr < 2)), ('M1 & stock gap >= 2 ATR', M1 & (X.gap_atr >= 2)),
              ('M1 & pre-mkt volume < 1x', M1 & (X.pmv < 1)), ('M1 & pre-mkt volume 1-2x', M1 & (X.pmv >= 1) & (X.pmv < 2)), ('M1 & pre-mkt volume >= 2x', M1 & (X.pmv >= 2)),
              ('M1 CALL (gap up with SPY up)', M1 & (X.side == 'CALL')), ('M1 PUT (gap down with SPY down)', M1 & (X.side == 'PUT')),
              ('M1 2024', M1 & (X.year == '2024')), ('M1 2025', M1 & (X.year == '2025')), ('M1 2026', M1 & (X.year == '2026'))]:
    res.append({**summ(m, nm), 'part': 'all'})
R = pd.DataFrame(res); R.to_csv(OUT, index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 55)
print(R[['group', 'part', 'n', 'days', 'r1h_mean', 'r1h_right_pct', 'r4h_mean', 'r4h_right_pct', 'rclose_mean', 'rclose_right_pct', 'rnext_mean', 'rnext_right_pct', 'gap_filled_pct']].round(2).to_string(index=False))
