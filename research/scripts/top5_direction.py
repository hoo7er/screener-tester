"""Top-5 direction truth test (pre-registered in LEDGER.md 2026-11-18 12:55 PT) + robustness grid.
Usage: python -I top5_direction.py <scratch_dir> <main_data_dir> <out_dir>
Stock prices only. P0 = close of the signal bar (bar ending at decision_end). Touches use bar high/low.
Primary (4 tests): fixed 1.5 % / 4 h and 2 % / through next day's close; secondary: 0.4 / 0.5 x ATR%.
Robustness grid (reported, BH within the grid; never changes the verdict): thresholds x windows x subsets."""
import sys, glob, pickle, itertools, json, numpy as np, pandas as pd
S, D, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
NY = 'America/New_York'
rng = np.random.default_rng(1855)
CUT = '2025-12-30'

# ---- bars: history (pickle parts, bar START index) + repo bars (forward; Time = bar start UTC)
sb = pickle.load(open(f'{S}/big/stock.clean.pkl', 'rb'))['adj']
bars = {}
for k, s in sb.items():
    s = s.sort_index()[['Open', 'High', 'Low', 'Close']].copy(); s.index = s.index.tz_convert('UTC'); bars[k] = s
rb = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/bars/*.csv.gz'))])
rb = rb.rename(columns={'time': 'Time'}); rb['Time'] = pd.to_datetime(rb.Time, utc=True)
for k, g in rb.groupby('ticker'):
    g = g.set_index('Time')[['Open', 'High', 'Low', 'Close']].sort_index()
    bars[k] = pd.concat([bars[k], g]) if k in bars else g
    bars[k] = bars[k][~bars[k].index.duplicated(keep='first')].sort_index()
B = {}
for k, s in bars.items():
    et = s.index.tz_convert(NY)
    B[k] = dict(ts=s.index.values, H=s.High.values, L=s.Low.values, C=s.Close.values,
                d=np.array(et.date, dtype='datetime64[D]'), m=(et.hour * 60 + et.minute).values)

# ---- signals
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv')
hist = e[e.variant.isin(['screener_top5', 'control_random'])][['date', 'variant', 'ticker', 'side', 'decision_end', 'atr_pct']].assign(src='hist')
fw = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/trades/*.csv'))])
fw = fw[(fw.kind == 'forward') & fw.variant.isin(['screener_top5', 'control_random'])][['date', 'variant', 'ticker', 'side', 'decision_end', 'atr_pct']].assign(src='fwd')
sig = pd.concat([hist, fw], ignore_index=True)
sig['de'] = pd.to_datetime(sig.decision_end, utc=True)

MAXB = 110  # enough 15-min bars for 3 more sessions
def path(r):
    b = B.get(r.ticker)
    if b is None: return None
    start = np.datetime64((r.de - pd.Timedelta(minutes=15)).tz_convert('UTC').tz_localize(None))
    j = np.searchsorted(b['ts'].astype('datetime64[ns]'), start)
    if j >= len(b['ts']) or b['ts'][j].astype('datetime64[ns]') != start: return None
    d0 = b['d'][j]
    k = slice(j + 1, j + 1 + MAXB)
    return dict(p0=b['C'][j], H=b['H'][k], L=b['L'][k], C=b['C'][k], d=b['d'][k], d0=d0)

P = [path(r) for r in sig.itertuples()]
sig['ok'] = [p is not None for p in P]
print('signals', len(sig), 'with bars', sig.ok.sum(), sig.groupby(['src', 'variant']).ok.agg(['size', 'sum']).to_dict())

def outcome(p, sg, x, win):
    """win: ('h', nbars) same-session bars, or ('d', ndays) through close of the n-th next trading day. returns (hit, right_first, wrong_first, same_bar, complete)"""
    if p is None: return (np.nan,) * 5
    H, L, d = p['H'], p['L'], p['d']
    if win[0] == 'h':
        m = (d == p['d0']); m[win[1]:] = False
        complete = True  # cut at close by design
    else:
        days = np.unique(d[d > p['d0']])
        if len(days) < win[1]: return (np.nan,) * 5
        m = d <= days[win[1] - 1]; complete = True
    H, L = H[m], L[m]
    if len(H) == 0: return (0.0, 0.0, 0.0, 0.0, complete)
    up = H >= p['p0'] * (1 + x / 100); dn = L <= p['p0'] * (1 - x / 100)
    fav, adv = (up, dn) if sg > 0 else (dn, up)
    jf = np.argmax(fav) if fav.any() else 10 ** 6; ja = np.argmax(adv) if adv.any() else 10 ** 6
    return (float(fav.any()), float(jf < ja), float(ja < jf), float(jf == ja and jf < 10 ** 6), complete)

sg = np.where(sig.side == 'CALL', 1, -1); atr = sig.atr_pct.values
def evaluate(xspec, win):
    """xspec: ('pct', v) or ('atr', k)"""
    R = np.full((len(sig), 4), np.nan)
    for i, p in enumerate(P):
        x = xspec[1] if xspec[0] == 'pct' else xspec[1] * atr[i]
        o = outcome(p, sg[i], x, win)
        R[i] = o[:4]
    return R

sig['part'] = np.where(sig.date < CUT, 'fit', 'chk'); sig['year'] = sig.date.str[:4]
def wilson(k, n, z=1.96):
    if n == 0: return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (100 * (c - h), 100 * (c + h))

def matched_diff(y, mask):
    """per-day, top5 minus same-day same-side control of metric y, cells weighted by top-5 count. returns per-day diffs"""
    s = sig[mask].assign(y=y[mask]).dropna(subset=['y'])
    t5 = s[s.variant == 'screener_top5'].groupby(['date', 'side']).y.agg(['sum', 'size'])
    ct = s[s.variant == 'control_random'].groupby(['date', 'side']).y.mean().rename('cm')
    j = t5.join(ct, how='inner')
    j['w'] = j['sum'] - j['size'] * j['cm']
    g = j.groupby(level=0)[['w', 'size']].sum()
    return (g.w / g['size']).values

def flip_p(dd, F=20000):
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(F, len(dd)))
    return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / (F + 1)

def bh(p):
    p = np.asarray(p, float); n = len(p); o = np.argsort(p); q = np.empty(n)
    q[o] = np.minimum.accumulate((p[o] * n / np.arange(1, n + 1))[::-1])[::-1]
    return np.minimum(q, 1)

rows = []
def score(name, xspec, win, R, sub_name='all', sub=None, grid=True):
    base = (sig.src == 'hist') & sig.ok
    if sub is not None: base &= sub
    edge = R[:, 1] - R[:, 2]
    out = dict(test=name, x=f'{xspec[0]}:{xspec[1]}', window=f'{win[0]}:{win[1]}', subset=sub_name, grid=grid)
    for part in ['fit', 'chk']:
        m = base & (sig.part == part)
        t = m & (sig.variant == 'screener_top5') & ~np.isnan(R[:, 0]); c = m & (sig.variant == 'control_random') & ~np.isnan(R[:, 0])
        n = int(t.sum()); out[f'n_{part}'] = n; out[f'days_{part}'] = sig.date[t].nunique()
        for j, nm in enumerate(['hit', 'right1st', 'wrong1st']):
            out[f'{nm}_{part}'] = 100 * R[t, j].mean() if n else np.nan
            out[f'ctl_{nm}_{part}'] = 100 * R[c, j].mean() if c.any() else np.nan
        out[f'edge_{part}'] = out[f'right1st_{part}'] - out[f'wrong1st_{part}']
        out[f'ctl_edge_{part}'] = out[f'ctl_right1st_{part}'] - out[f'ctl_wrong1st_{part}']
        dd = matched_diff(edge * 100, m)
        out[f'vs_ctl_edge_{part}'] = dd.mean() if len(dd) else np.nan
        if part == 'chk':
            out['p_flip'] = flip_p(dd)
            lo, hi = wilson(int(R[t, 1].sum()), n); out['right1st_chk_lo'], out['right1st_chk_hi'] = lo, hi
            lo, hi = wilson(int(R[t, 0].sum()), n); out['hit_chk_lo'], out['hit_chk_hi'] = lo, hi
    for y in ['2024', '2025', '2026']:
        m = base & (sig.year == y)
        dd = matched_diff(edge * 100, m); out[f'vs_ctl_edge_{y}'] = dd.mean() if len(dd) else np.nan
        t = m & (sig.variant == 'screener_top5') & ~np.isnan(R[:, 0])
        out[f'edge_{y}'] = 100 * (R[t, 1] - R[t, 2]).mean() if t.any() else np.nan
    rows.append(out)

# ---- primary + secondary (pre-registered)
PRIM = [('P1 fixed 1.5% / 4h', ('pct', 1.5), ('h', 16)), ('P2 fixed 2% / next-day close', ('pct', 2.0), ('d', 1)),
        ('S1 0.4 ATR / 4h', ('atr', 0.4), ('h', 16)), ('S2 0.5 ATR / next-day close', ('atr', 0.5), ('d', 1))]
cache = {}
for nm, xs, w in PRIM:
    cache[(xs, w)] = R = evaluate(xs, w); score(nm, xs, w, R, grid=False)
prim = pd.DataFrame(rows); prim['q_bh4'] = bh(prim.p_flip.fillna(1).values)
prim['passes'] = (prim.vs_ctl_edge_fit > 0) & (prim.vs_ctl_edge_chk > 0) & (prim.n_chk >= 100) & (prim.days_chk >= 30) & (prim.q_bh4 < 0.10)

# ---- robustness grid
X = [('pct', v) for v in [0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0]] + [('atr', k) for k in [0.2, 0.3, 0.4, 0.5, 0.75, 1.0]]
W = [('h', 4), ('h', 8), ('h', 12), ('h', 16), ('h', 26), ('d', 1), ('d', 2), ('d', 3)]
atr_q = sig.loc[(sig.src == 'hist') & (sig.part == 'fit'), 'atr_pct'].quantile([1 / 3, 2 / 3]).values
SUBS = {'all': None, 'CALL': (sig.side == 'CALL').values, 'PUT': (sig.side == 'PUT').values,
        'atr_low': (sig.atr_pct <= atr_q[0]).values, 'atr_mid': ((sig.atr_pct > atr_q[0]) & (sig.atr_pct <= atr_q[1])).values,
        'atr_high': (sig.atr_pct > atr_q[1]).values}
r0 = len(rows)
for xs, w in itertools.product(X, W):
    R = cache.get((xs, w))
    if R is None: R = evaluate(xs, w)
    for sn, sm in SUBS.items():
        score(f'grid', xs, w, R, sn, sm)
grid = pd.DataFrame(rows[r0:]); grid['q_bh_grid'] = bh(grid.p_flip.fillna(1).values)
print('grid tests', len(grid))

# ---- forward (separate; never used for the verdict)
fwr = []
for nm, xs, w in PRIM:
    R = cache[(xs, w)]
    for v in ['screener_top5', 'control_random']:
        m = (sig.src == 'fwd') & (sig.variant == v) & sig.ok & ~np.isnan(R[:, 0])
        fwr.append(dict(test=nm, variant=v, n=int(m.sum()), days=sig.date[m].nunique(), hit=100 * R[m, 0].mean() if m.any() else np.nan,
                        right1st=100 * R[m, 1].mean() if m.any() else np.nan, wrong1st=100 * R[m, 2].mean() if m.any() else np.nan))
fwd = pd.DataFrame(fwr)
prim.to_csv(f'{OUT}/primary.csv', index=False); grid.to_csv(f'{OUT}/grid.csv', index=False); fwd.to_csv(f'{OUT}/forward.csv', index=False)
pd.set_option('display.width', 250)
c = ['test', 'n_fit', 'n_chk', 'days_chk', 'hit_chk', 'ctl_hit_chk', 'right1st_chk', 'wrong1st_chk', 'edge_fit', 'edge_chk', 'ctl_edge_chk',
     'vs_ctl_edge_fit', 'vs_ctl_edge_chk', 'p_flip', 'q_bh4', 'passes', 'vs_ctl_edge_2024', 'vs_ctl_edge_2025', 'vs_ctl_edge_2026']
print(prim[c].round(3).to_string())
print(fwd.round(1).to_string())
g = grid
print('grid: vs_ctl_edge >0 in fit', (g.vs_ctl_edge_fit > 0).mean().round(3), 'in chk', (g.vs_ctl_edge_chk > 0).mean().round(3),
      'both', ((g.vs_ctl_edge_fit > 0) & (g.vs_ctl_edge_chk > 0)).mean().round(3), 'min q', g.q_bh_grid.min().round(3),
      'n q<0.10', int((g.q_bh_grid < 0.10).sum()))
print(g.groupby('subset')[['vs_ctl_edge_fit', 'vs_ctl_edge_chk', 'edge_fit', 'edge_chk']].median().round(2).to_string())
print(g[g.subset == 'all'].pivot_table(index='x', columns='window', values='vs_ctl_edge_chk').round(1).to_string())
print(g[g.subset == 'all'].pivot_table(index='x', columns='window', values='vs_ctl_edge_fit').round(1).to_string())
