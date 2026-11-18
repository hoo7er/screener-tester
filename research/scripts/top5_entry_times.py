"""Same top-5 picks (chosen at the 07:00 PT bar), entered at 07:00, 08:00 or 09:00 PT. Exploratory (asked after seeing results).
Entry price = close of the 15-min bar ending at the entry time. Frozen scoring: P1 = +/-1.5 % within 16 bars (4 h, cut at the close),
P2 = +/-2 % through the next day's close; right-first vs wrong-first; vs random control entries (same side, same day, same delay).
Also 'already moved' = signed move from the open to the entry, and the H7-style subset (moved <= +0.5 % by the entry).
Usage: python -I top5_entry_times.py <scratch_dir> <main_data_dir> <out_csv>"""
import sys, glob, pickle, numpy as np, pandas as pd
S, D, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
NY = 'America/New_York'; rng = np.random.default_rng(78); CUT = '2025-12-30'
sb = pickle.load(open(f'{S}/big/stock.clean.pkl', 'rb'))['adj']
bars = {}
for k, s in sb.items():
    s = s.sort_index()[['Open', 'High', 'Low', 'Close']].copy(); s.index = s.index.tz_convert('UTC'); bars[k] = s
rb = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/bars/*.csv.gz'))]).rename(columns={'time': 'Time'})
rb['Time'] = pd.to_datetime(rb.Time, utc=True)
for k, g in rb.groupby('ticker'):
    g = g.set_index('Time')[['Open', 'High', 'Low', 'Close']].sort_index()
    x = pd.concat([bars[k], g]) if k in bars else g
    bars[k] = x[~x.index.duplicated(keep='first')].sort_index()
B = {}
for k, s in bars.items():
    et = s.index.tz_convert(NY); d = np.array(et.date, dtype='datetime64[D]')
    B[k] = dict(ts=s.index.values.astype('datetime64[ns]'), O=s.Open.values, H=s.High.values, L=s.Low.values, C=s.Close.values, d=d,
                dopen=pd.Series(s.Open.values).groupby(d).transform('first').values)
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv'); K = ['date', 'ticker', 'side', 'decision_end']
h = e[e.variant.isin(['screener_top5', 'control_random'])].drop_duplicates(K + ['variant']).assign(src='hist')
t = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/trades/*.csv'))])
f = t[(t.kind == 'forward') & t.variant.isin(['screener_top5', 'control_random'])].drop_duplicates(K + ['variant']).assign(src='fwd')
sig = pd.concat([h, f], ignore_index=True)[['date', 'variant', 'ticker', 'side', 'decision_end', 'src']]
sig['part'] = np.where(sig.date < CUT, 'fit', 'chk'); sig['year'] = sig.date.str[:4]
sg = np.where(sig.side == 'CALL', 1.0, -1.0)

def score(delay_bars):
    n = len(sig); res = np.full((n, 7), np.nan)  # moved, p1_hit, p1_r, p1_w, p2_hit, p2_r, p2_w
    for i, r in enumerate(sig.itertuples()):
        b = B.get(r.ticker)
        if b is None: continue
        st = np.datetime64((pd.Timestamp(r.decision_end).tz_convert('UTC') - pd.Timedelta(minutes=15)).tz_localize(None))
        j = np.searchsorted(b['ts'], st)
        if j >= len(b['ts']) or b['ts'][j] != st: continue
        j += delay_bars; d0 = b['d'][j - delay_bars]
        if j >= len(b['ts']) or b['d'][j] != d0: continue
        p0 = b['C'][j]; s = sg[i]
        res[i, 0] = s * (p0 / b['dopen'][j] - 1) * 100
        for col, x, mode in [(1, 1.5, 'h'), (4, 2.0, 'd')]:
            sl = slice(j + 1, j + 140); dd = b['d'][sl]; H = b['H'][sl]; L = b['L'][sl]
            if mode == 'h':
                m = dd == d0; m[16:] = False
            else:
                nxt = np.unique(dd[dd > d0])
                if len(nxt) < 1: continue
                m = dd <= nxt[0]
            H, L = H[m], L[m]
            if len(H) == 0: res[i, col:col + 3] = 0; continue
            up = H >= p0 * (1 + x / 100); dn = L <= p0 * (1 - x / 100)
            fav, adv = (up, dn) if s > 0 else (dn, up)
            jf = np.argmax(fav) if fav.any() else 999; ja = np.argmax(adv) if adv.any() else 999
            res[i, col] = fav.any(); res[i, col + 1] = jf < ja; res[i, col + 2] = ja < jf
    return res

def wilson(k, n, z=1.96):
    if n == 0: return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; hh = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return 100 * (c - hh), 100 * (c + hh)

def vs_random(y, mask):
    z = sig.assign(y=y)[mask]; z = z[z.y.notna()]
    a = z[z.variant == 'screener_top5'].groupby(['date', 'side']).y.agg(['sum', 'size'])
    c = z[z.variant == 'control_random'].groupby(['date', 'side']).y.mean().rename('cm')
    g = a.join(c, how='inner')
    if len(g) < 5: return np.nan, np.nan
    g['w'] = g['sum'] - g['size'] * g['cm']; dd = g.groupby(level=0)[['w', 'size']].sum(); dd = (dd.w / dd['size']).values
    s = rng.choice([-1.0, 1.0], size=(10000, len(dd))); return dd.mean(), (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 10001

rows = []
for lab, delay in [('07:00 PT', 0), ('08:00 PT', 4), ('09:00 PT', 8)]:
    R = score(delay)
    for subset in ['all', 'not yet moved (<= +0.5% since open)']:
        for part in ['all dates', 'fit', 'chk', '2024', '2025', '2026', 'forward']:
            base = (sig.src == 'hist') if part != 'forward' else (sig.src == 'fwd')
            if part in ('fit', 'chk'): base &= sig.part == part
            if part in ('2024', '2025', '2026'): base &= sig.year == part
            if subset != 'all': base &= pd.Series(R[:, 0] <= 0.5)
            base = base.values
            t5 = base & (sig.variant == 'screener_top5').values; rc = base & (sig.variant == 'control_random').values
            out = dict(entry=lab, subset=subset, part=part, n_top5=int((t5 & ~np.isnan(R[:, 1])).sum()), days=sig.date[t5].nunique(),
                       moved_before_entry=np.nanmean(R[t5, 0]), pct_already_moved_gt0p5=100 * np.nanmean(R[t5, 0] > 0.5))
            for nm, c0 in [('P1_1.5%_4h', 1), ('P2_2%_nextday', 4)]:
                ok = t5 & ~np.isnan(R[:, c0]); okc = rc & ~np.isnan(R[:, c0])
                out[f'{nm}_hit'] = 100 * R[ok, c0].mean() if ok.any() else np.nan
                out[f'{nm}_right1st'] = 100 * R[ok, c0 + 1].mean() if ok.any() else np.nan
                out[f'{nm}_wrong1st'] = 100 * R[ok, c0 + 2].mean() if ok.any() else np.nan
                lo, hi = wilson(int(R[ok, c0 + 1].sum()), int(ok.sum())); out[f'{nm}_right1st_lo'], out[f'{nm}_right1st_hi'] = lo, hi
                out[f'{nm}_random_right1st'] = 100 * R[okc, c0 + 1].mean() if okc.any() else np.nan
                out[f'{nm}_random_wrong1st'] = 100 * R[okc, c0 + 2].mean() if okc.any() else np.nan
                d_, p_ = vs_random((R[:, c0 + 1] - R[:, c0 + 2]) * 100, base)
                out[f'{nm}_edge_vs_random'] = d_; out[f'{nm}_p'] = p_
            rows.append(out)
T = pd.DataFrame(rows); T.to_csv(OUT, index=False)
pd.set_option('display.width', 250)
c = ['entry', 'subset', 'part', 'n_top5', 'days', 'moved_before_entry', 'pct_already_moved_gt0p5',
     'P1_1.5%_4h_hit', 'P1_1.5%_4h_right1st', 'P1_1.5%_4h_wrong1st', 'P1_1.5%_4h_random_right1st', 'P1_1.5%_4h_random_wrong1st', 'P1_1.5%_4h_edge_vs_random', 'P1_1.5%_4h_p',
     'P2_2%_nextday_hit', 'P2_2%_nextday_right1st', 'P2_2%_nextday_wrong1st', 'P2_2%_nextday_random_right1st', 'P2_2%_nextday_random_wrong1st', 'P2_2%_nextday_edge_vs_random', 'P2_2%_nextday_p']
for part in ['all dates', 'chk', 'forward']:
    print(T[T.part == part][c].round(2).to_string(index=False))
print(T[T.part.isin(['2024', '2025', '2026'])][['entry', 'subset', 'part', 'n_top5', 'P1_1.5%_4h_edge_vs_random', 'P2_2%_nextday_edge_vs_random']].round(1).to_string(index=False))
