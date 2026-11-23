"""STOCK-LEVEL STOPS (pre-registered 2026-11-23 PT): ATR-based and support/resistance stops on the underlying; reuses loss_focus.py data + simulator.
Usage: python -I atr_stops.py <scratch_dir> <bars_5min_dir> <delta_5min_dir> <mtf_feat.pkl> <out_dir> <repo_scripts_dir>"""
import sys, glob, numpy as np, pandas as pd
SCR = sys.argv[6]
src = open(f'{SCR}/loss_focus.py').read().split('# ---------- 1) loss anatomy')[0]
src = src.replace("MIN = np.zeros((N, L_), np.int16)", "MIN = np.zeros((N, L_), np.int16); TSM = np.full((N, L_), np.iinfo(np.int64).max)")
src = src.replace("MFL[i, :n] = ms[q] != s", "MFL[i, :n] = ms[q] != s; TSM[i, :n] = tsn")
src = src.replace("flat0=False, be=None):", "flat0=False, be=None, xt=None):")
src = src.replace("        if mom: rule |= mfl[:, j]", "        if mom: rule |= mfl[:, j]\n        if xt is not None: rule |= xt[:, j]")
sys.argv = sys.argv[:6]; exec(src)
OUT = sys.argv[5]

# ---------- stock 5-min bars, daily ATR ----------
st = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/stock5_*.csv.gz'))], ignore_index=True)
st['ts'] = pd.to_datetime(st.timestamp, utc=True).dt.tz_convert(NY); st = st[~st.ticker.isin(['SPY', 'QQQ'])].sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts'])
mm = st.ts.dt.hour * 60 + st.ts.dt.minute; st = st[(mm >= 570) & (mm < 960)].copy(); st['d'] = st.ts.dt.date
SB = {}
for tk, g in st.groupby('ticker'):
    day = g.groupby('d').agg(h=('high', 'max'), l=('low', 'min'), c=('close', 'last'))
    pc = day.c.shift(1); tr = pd.concat([day.h - day.l, (day.h - pc).abs(), (day.l - pc).abs()], axis=1).max(axis=1)
    atr = tr.rolling(14).mean().shift(1); ph, pl = day.h.shift(1), day.l.shift(1)
    di_ = pd.factorize(g.d.values)[0]
    pc5 = g.close.shift(1); tr5 = pd.concat([g.high - g.low, (g.high - pc5).abs(), (g.low - pc5).abs()], axis=1).max(axis=1); atr5 = tr5.rolling(14).mean()
    first = g.groupby('d').cumcount().values
    SB[tk] = dict(end=(g.ts + pd.Timedelta(minutes=5)).dt.tz_convert('UTC').dt.tz_localize(None).values.astype('datetime64[ns]').astype(np.int64),
                  h=g.high.values, l=g.low.values, c=g.close.values, di=di_, first=first, mins=(g.ts.dt.hour * 60 + g.ts.dt.minute).values,
                  atr=g.d.map(atr).values.astype(float), ph=g.d.map(ph).values.astype(float), pl=g.d.map(pl).values.astype(float), atr5=atr5.values)
print('stock bars ready', flush=True)

RULES = [f'ATR {k}' for k in [0.25, 0.5, 0.75, 1.0, 1.5]] + ['chandelier 0.5 ATR', 'chandelier 1.0 ATR'] + [f'5m-ATR x{m}' for m in [2, 3, 4]] + \
        ['session low', 'opening-range low', 'prior-day low', '1h swing low', '2h swing low']
NR = len(RULES); TRIG = {md: np.full((N, NR), np.iinfo(np.int64).max) for md in ['touch', 'close']}; DIST = np.full((N, NR), np.nan)
for i in range(N):
    sb = SB.get(t.ticker.iat[i])
    if sb is None or nval[i] == 0: continue
    d0 = np.datetime64(de.iat[i].tz_convert('UTC').tz_localize(None)).astype('datetime64[ns]').astype(np.int64); p0 = np.searchsorted(sb['end'], d0, side='right') - 1
    if p0 < 0: continue
    endlim = TSM[i, nval[i] - 1]; p1 = np.searchsorted(sb['end'], endlim, side='right')
    s = sg[i]
    # signed series: for a put, negate prices and swap high/low so 'adverse' is always a low below a level
    if s > 0: hh, ll, cc = sb['h'], sb['l'], sb['c']
    else: hh, ll, cc = -sb['l'], -sb['h'], -sb['c']
    P = cc[p0]; A = sb['atr'][p0]; A5 = sb['atr5'][p0]
    if not (A > 0): continue
    day0 = sb['di'][p0]; f0 = p0 - sb['first'][p0]
    sess = ll[f0:p0 + 1].min(); orl = ll[f0:f0 + 6].min() if (p0 - f0 >= 5) else sess
    prior = sb['pl'][p0] if s > 0 else -sb['ph'][p0]
    sw12 = ll[max(0, p0 - 11):p0 + 1].min(); sw24 = ll[max(0, p0 - 23):p0 + 1].min()
    fixed = [P - k * A for k in [0.25, 0.5, 0.75, 1.0, 1.5]] + [None, None] + [P - m * A5 for m in [2, 3, 4]] + \
            [sess - 0.1 * A, orl - 0.1 * A, prior, sw12 - 0.1 * A, sw24 - 0.1 * A]
    seg = slice(p0 + 1, p1)
    if p1 <= p0 + 1: continue
    lo, cl, hi, en = ll[seg], cc[seg], hh[seg], sb['end'][seg]
    runmax = np.maximum.accumulate(np.r_[P, hi])[:-1]   # best price through the previous bar
    for r, L in enumerate(fixed):
        for md, x in [('touch', lo), ('close', cl)]:
            if L is None:
                k = 0.5 if r == 5 else 1.0; hit = x <= runmax - k * A
            else:
                if not np.isfinite(L) or L >= P: continue      # level not below entry -> no stop
                hit = x <= L
            if hit.any(): TRIG[md][i, r] = en[hit.argmax()]
        if L is not None and np.isfinite(L): DIST[i, r] = (P - L) / abs(P) * 100
print('triggers ready', flush=True)

rows = []
for con in ['ATM', 'd35']:
    R = np.where((CON == con) & (nval > 0))[0]
    base = []
    for tr in [False, True]:
        for cat in [None, 40]:
            for ov in [False, True]:
                tg = dict(contract=con, target='T15 + trail10' if tr else 'T15', catastrophe='S40' if cat else 'none', overnight='no losing overnight' if ov else 'hold')
                for nm, kw in [('ref S20', dict(S_=20)), ('ref VWAP stop', dict(vwap=True, S_=cat))]:
                    acc, why = sim(R, trail=tr, nolose_on=ov, **kw); rows.append(stats(R, acc, dict(tg, stop=nm, mode='-', hit_rate=np.nan, dist_med=np.nan)))
                for r, nm in enumerate(RULES):
                    for md in ['touch', 'close']:
                        xt = TSM[R] >= TRIG[md][R, r][:, None]
                        acc, why = sim(R, trail=tr, nolose_on=ov, S_=cat, xt=xt)
                        hit = (why == 3)[isS[R] & ~np.isnan(acc)].mean() * 100
                        rows.append(stats(R, acc, dict(tg, stop=nm, mode=md, hit_rate=hit, dist_med=np.nanmedian(DIST[R, r]))))
        print('done', con, 'trail' if tr else 'T15', flush=True)
G = pd.DataFrame(rows)
pv = np.maximum(G.p_profit_chk.fillna(1).values, G.p_ctrl_chk.fillna(1).values); o = np.argsort(pv); q = np.empty(len(pv))
q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; G['q_bh'] = np.minimum(q, 1)
G['passes'] = (G.avg_fit > 0) & (G.avg_chk > 0) & (G.n_chk >= 100) & (G.days_chk >= 30) & (G.vs_ctrl_chk > 0) & (G.q_bh < 0.10)
b = G[(G.stop == 'ref S20') & (G.catastrophe == 'none') & (G.overnight == 'hold')].set_index(['contract', 'target'])
for p in ['fit', 'chk']:
    G[f'dloss_{p}'] = G[f'avgloss_{p}'] - [b.loc[(c, tt), f'avgloss_{p}'] for c, tt in zip(G.contract, G.target)]
    G[f'davg_{p}'] = G[f'avg_{p}'] - [b.loc[(c, tt), f'avg_{p}'] for c, tt in zip(G.contract, G.target)]
G['improves'] = (G.dloss_fit > 0) & (G.dloss_chk > 0) & (G.davg_fit > 0) & (G.davg_chk > 0)
G.to_csv(f'{OUT}/atr_stops.csv', index=False)
pd.set_option('display.width', 280); pd.set_option('display.max_rows', 400)
c = ['contract', 'target', 'catastrophe', 'overnight', 'stop', 'mode', 'dist_med', 'hit_rate', 'win_all', 'avgwin_all', 'avgloss_all', 'avg_all', 'avg_fit', 'avg_chk', 'dloss_chk', 'davg_fit', 'davg_chk', 'improves', 'vs_ctrl_chk', 'q_bh', 'passes']
print('variants', len(G), 'passes', int(G.passes.sum()), 'improves', int(G.improves.sum()))
x = G[(G.contract == 'ATM') & (G.target == 'T15') & (G.catastrophe == 'none') & (G.overnight == 'hold')]
print(x[c].round(1).to_string(index=False))
print(G.sort_values('avg_all', ascending=False)[c].head(20).round(1).to_string(index=False))
print(G[G.improves].sort_values('avgloss_all', ascending=False)[c].head(20).round(1).to_string(index=False))
