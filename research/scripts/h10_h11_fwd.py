"""Forward tally for H10 (V2 VWAP pullback-retest, all tickers) and H11 (GV-A = M1 + V2, GV-B = M1 + first VWAP touch-and-hold).
Rules frozen exactly as vwap_fib.py / gap_vwap.py (pre-registered 2026-11-19 09:40 / 10:05 PT); forward-only, dates strictly after 2026-11-19.
Stock bars = data/bars on main (15-min, regular session, 49 tickers). ATR = mean of prior 14 daily (H-L)/C %. Session VWAP from 06:30 PT.
Window: bar close 07:15-10:00 PT. P1 = +/-1.5 % within 16 bars same session; P2 = +/-2 % through next day's close; right-first vs wrong-first.
Baseline: all tickers, both directions, every window bar, same date / side / clock hour. P2 rows without a next-day close are PENDING.
M1 (H11) needs SPY's opening gap (>= 0.25 % in the stock's gap direction) from the user's index export; if SPY is missing for a day, H11 is pending.
Read-only; never used for tuning. Usage: python -I h10_h11_fwd.py <main_data_dir> <index_bars_dir> <out_csv>"""
import sys, glob, numpy as np, pandas as pd
D, IX, OUT = sys.argv[1:4]
NY = 'America/New_York'; START = '2026-11-19'; rng = np.random.default_rng(1120)
EARLY_CLOSE = ['2026-11-27', '2026-12-24', '2027-11-26', '2027-12-24']  # NYSE early closes
rb = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/bars/*.csv.gz'))], ignore_index=True)
rb['time'] = pd.to_datetime(rb.time, utc=True)
spy = pd.Series(dtype=float)
try:
    ix = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{IX}/index_bars_*.csv.gz'))], ignore_index=True)
    ix['et'] = pd.to_datetime(ix.time, utc=True).dt.tz_convert(NY); ix['d'] = ix.et.dt.date.astype(str)
    ix = ix[ix.ticker == 'SPY'].sort_values('et').drop_duplicates('time')
    mm = ix.et.dt.hour * 60 + ix.et.dt.minute; ix = ix[(mm >= 570) & (mm < 960)]
    g = ix.groupby('d').agg(o=('Open', 'first'), c=('Close', 'last'), first_min=('et', lambda x: x.iloc[0].hour * 60 + x.iloc[0].minute)).sort_index()
    spy = ((g.o / g.c.shift(1) - 1) * 100).where(g.first_min == 570)
except Exception as ex:
    print('no SPY', ex)
rows = []
for tk, s in rb.groupby('ticker'):
    s = s.drop_duplicates('time').sort_values('time').set_index('time')[['Open', 'High', 'Low', 'Close', 'Volume']]; s.index = s.index.tz_convert(NY)
    mins = s.index.hour * 60 + s.index.minute; s = s[(mins >= 570) & (mins < 960)]
    mins = (s.index.hour * 60 + s.index.minute).values; d = np.array(s.index.date, dtype='datetime64[D]')
    n = len(s); O, H, L, C, V = (s[c].values for c in ['Open', 'High', 'Low', 'Close', 'Volume'])
    day_idx = pd.factorize(d)[0]; nd = day_idx.max() + 1
    first = pd.Series(np.arange(n)).groupby(day_idx).min().values; last = pd.Series(np.arange(n)).groupby(day_idx).max().values
    days = np.array([str(x) for x in pd.unique(d)])
    dO = O[first]; dC = C[last]; dH = pd.Series(H).groupby(day_idx).max().values; dL = pd.Series(L).groupby(day_idx).min().values
    atr = pd.Series((dH - dL) / dC * 100).shift(1).rolling(14).mean().values
    tp = (H + L + C) / 3; vw = pd.Series(tp * V).groupby(day_idx).cumsum().values / np.maximum(pd.Series(V).groupby(day_idx).cumsum().values, 1)
    complete_day = (mins[last] == 945) | (np.isin(days, EARLY_CLOSE) & (mins[last] == 765))  # half days close 13:00 ET (added 2026-11-27, calendar fact)
    for di in range(15, nd):
        ds = days[di]
        if ds <= START: continue
        f = first[di]; lt = last[di]; a_ = atr[di]
        if mins[f] != 570 or not complete_day[di] or not np.isfinite(a_): continue
        has_next = di + 1 < nd and complete_day[di + 1]
        gap = (dO[di] / dC[di - 1] - 1) * 100
        win = [j for j in range(f + 2, lt + 1) if 435 <= mins[j] + 15 - 180 <= 600]
        trig = {}
        for sgn in (1, -1):
            ext = False
            for j in range(f, lt + 1):
                if j in win and ext and ((L[j] <= vw[j] * 1.001) if sgn > 0 else (H[j] >= vw[j] * 0.999)) and sgn * (C[j] - vw[j]) > 0:
                    trig[('V2', sgn)] = j; break
                if sgn * (C[j] / vw[j] - 1) * 100 >= 0.5 * a_: ext = True
            for j in win:
                if ((L[j] <= vw[j] * 1.001) if sgn > 0 else (H[j] >= vw[j] * 0.999)) and sgn * (C[j] - vw[j]) > 0:
                    trig[('VT', sgn)] = j; break
        for j in win:
            for sgn in (1, -1):
                p0 = C[j]; out = []
                for x, lim in [(1.5, min(lt, j + 16)), (2.0, last[di + 1] if has_next else None)]:
                    if lim is None: out += [np.nan, np.nan]; continue
                    jf = ja = 999
                    for k in range(j + 1, lim + 1):
                        up = H[k] >= p0 * (1 + x / 100); dn = L[k] <= p0 * (1 - x / 100)
                        fav, adv = (up, dn) if sgn > 0 else (dn, up)
                        if fav and jf == 999: jf = k
                        if adv and ja == 999: ja = k
                    out += [float(jf < ja), float(ja < jf)]
                tags = '|'.join(r for (r, sg_), jj in trig.items() if sg_ == sgn and jj == j)
                sg_spy = spy.get(ds, np.nan)
                rows.append((ds, tk, 'CALL' if sgn > 0 else 'PUT', int((mins[j] + 15) // 60), tags, *out, int(mins[j] + 15), sgn * gap / a_,
                             sgn * sg_spy if np.isfinite(sg_spy) else np.nan))
X = pd.DataFrame(rows, columns=['date', 'ticker', 'side', 'hour', 'tags', 'P1_r', 'P1_w', 'P2_r', 'P2_w', 'end_min_et', 'gap_atr_with', 'spy_gap_with'])
has = lambda t: X.tags.str.contains(rf'(?:^|\|){t}(?:\||$)', regex=True)
X['M1'] = (X.gap_atr_with >= 0.5) & (X.spy_gap_with >= 0.25)
X['M1_cand'] = (X.gap_atr_with >= 0.5)  # stock side of M1; SPY side unknown when spy_gap_with is NaN
def wilson(k, n, z=1.96):
    if n == 0: return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return 100 * (c - h), 100 * (c + h)
def cell_diff(sel, y):
    z = X.assign(y=y)
    a = z[sel & z.y.notna()].groupby(['date', 'side', 'hour']).y.agg(['sum', 'size']); b = z[z.y.notna()].groupby(['date', 'side', 'hour']).y.mean().rename('bm')
    g = a.join(b, how='inner')
    if len(g) == 0: return np.array([])
    g['w'] = g['sum'] - g['size'] * g['bm']; dd = g.groupby(level=0)[['w', 'size']].sum(); return (dd.w / dd['size']).values
out = []
spy_days = sorted(set(X.date) & set(spy.dropna().index))
for name, m, need_n in [('H10 V2 all tickers', has('V2'), 100), ('H11 GV-A M1 + V2', X.M1 & has('V2'), 60), ('H11 GV-B M1 + VT', X.M1 & has('VT'), 60),
                        ('H11 candidates awaiting SPY: gap>=0.5ATR + V2', X.M1_cand & X.spy_gap_with.isna() & has('V2'), 0),
                        ('H11 candidates awaiting SPY: gap>=0.5ATR + VT', X.M1_cand & X.spy_gap_with.isna() & has('VT'), 0)]:
    r = dict(test=name, triggers=int(m.sum()), days=X.date[m].nunique(), calls=int((m & (X.side == 'CALL')).sum()))
    for pk in ['P1', 'P2']:
        ok = m & X[f'{pk}_r'].notna(); n = int(ok.sum()); k = int(X.loc[ok, f'{pk}_r'].sum())
        r[f'{pk}_scored'] = n; r[f'{pk}_pending'] = int(m.sum()) - n
        r[f'{pk}_right1st'] = 100 * k / n if n else np.nan; r[f'{pk}_wrong1st'] = 100 * X.loc[ok, f'{pk}_w'].mean() if n else np.nan
        r[f'{pk}_right_lo'], r[f'{pk}_right_hi'] = wilson(k, n)
        dd = cell_diff(m, (X[f'{pk}_r'] - X[f'{pk}_w']) * 100); r[f'{pk}_vs_base_pt'] = dd.mean() if len(dd) else np.nan
        yb = X[X[f'{pk}_r'].notna()]; r[f'{pk}_base_right1st'] = 100 * yb[f'{pk}_r'].mean() if len(yb) else np.nan; r[f'{pk}_base_wrong1st'] = 100 * yb[f'{pk}_w'].mean() if len(yb) else np.nan
    r['status'] = 'too early, no conclusion' if (need_n and (r['triggers'] < need_n or r['days'] < 30)) else ('pending SPY' if need_n == 0 else 'evaluable')
    out.append(r)
R = pd.DataFrame(out); R['days_in_bars'] = X.date.nunique(); R['days_with_spy'] = len(spy_days)
R.to_csv(OUT, index=False)
X[X.tags != ''].to_csv(OUT.replace('.csv', '_triggers.csv'), index=False)
pd.set_option('display.width', 250); print(R.round(1).T.to_string())
print(X[X.tags.str.contains('V2')][['date', 'ticker', 'side', 'end_min_et', 'tags', 'P1_r', 'P1_w', 'P2_r', 'P2_w', 'gap_atr_with']].to_string())
