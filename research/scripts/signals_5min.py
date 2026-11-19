"""Test 2 (pre-registered 2026-11-19 19:15 PT): the screener's own indicators (tester/core build_tf + to_1h + score_panel) on 5-min bars vs 15-min bars
built from the same 5-min data. Signals = first setup per ticker-day-direction, bar close 06:45-10:00 PT; variants S (all setups), F (fresh fire), H (opp >= 85).
Scored with frozen P1 / P2 (on 5-min paths) vs all tickers same direction same day same hour; lateness = signed move from the open to the signal.
Usage: python -I signals_5min.py <bars_5min_dir> <repo_root> <out_dir>"""
import sys, glob, numpy as np, pandas as pd
B5, REPO, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, REPO)
import tester.core as core
def fast_wma(s, n):                                   # same math as core.wma, vectorised
    n = int(n); w = np.arange(1, n + 1, dtype=float)
    v = s.values.astype(float); out = np.full(len(v), np.nan)
    if len(v) >= n:
        c = np.convolve(v, w[::-1], mode='valid') / w.sum(); out[n - 1:] = c
    return pd.Series(out, index=s.index)
core.wma = fast_wma
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(1916)
st = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/stock5_*.csv.gz'))], ignore_index=True)
st['ts'] = pd.to_datetime(st.timestamp, utc=True).dt.tz_convert(NY)
st = st[~st.ticker.isin(['SPY', 'QQQ'])].sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts'])
FAR = pd.Timestamp('2030-01-01', tz=NY)
panels = {'5m': [], '15m': []}; paths = {}
for tk, g in st.groupby('ticker'):
    d5 = g.set_index('ts')[['open', 'high', 'low', 'close', 'volume']].rename(columns=str.capitalize)
    m = d5.index.hour * 60 + d5.index.minute; d5 = d5[(m >= 570) & (m < 960)]
    d15 = d5.resample('15min').agg({'Open': 'first', 'High': 'max', 'Low': 'min', 'Close': 'last', 'Volume': 'sum'}).dropna(subset=['Close'])
    day, atr_s, sma_s = core.daily_from_15m(d5)
    h1 = core.build_tf(core.to_1h(d5), 60, FAR)
    if h1 is None: continue
    h1 = h1[['end', 'rib', 'pxv', 'mom']].rename(columns={'rib': 'rib_1h', 'pxv': 'pxv_1h', 'mom': 'mom_1h'})
    for tf, d, mins_ in [('5m', d5, 5), ('15m', d15, 15)]:
        a = core.build_tf(d, mins_, FAR)
        if a is None: continue
        x = pd.merge_asof(a.sort_values('end'), h1.sort_values('end'), on='end', direction='backward')
        x['ticker'] = tk; x['date'] = x['end'].dt.normalize()
        x['atr'] = x['date'].map(atr_s); x['sma20'] = x['date'].map(sma_s)
        x['day_open'] = x.groupby('date')['open'].transform('first')
        panels[tf].append(x)
    paths[tk] = d5
    print(tk, flush=True)
# ATR rank across tickers (mean ATR over the period), as in build_panel's cross-sectional rank
allp = {tf: pd.concat(v, ignore_index=True) for tf, v in panels.items()}
atr_rank = allp['5m'].groupby('ticker').atr.mean().rank(pct=True)
for tf in allp:
    df = allp[tf]; df = df[df.atr.notna() & df.sma20.notna()].copy()
    allp[tf] = core.score_panel(df, atr_rank)
# outcomes on 5-min paths for entry at the close of the bar ending at `end`
outc = {}
for tk, d in paths.items():
    H, L, C = d.High.values, d.Low.values, d.Close.values; ends = d.index + pd.Timedelta(minutes=5)
    dd = np.array(d.index.date); di = pd.factorize(dd)[0]; nd = di.max() + 1
    last = pd.Series(np.arange(len(dd))).groupby(di).max().values; lim2 = np.where(di + 1 < nd, last[np.minimum(di + 1, nd - 1)], -1)
    n = len(C); res = {}
    for sgn in (1, -1):
        jf1 = np.full(n, 9999); ja1 = jf1.copy(); jf2 = jf1.copy(); ja2 = jf1.copy()
        for k in range(1, 200):
            idx = np.minimum(np.arange(n) + k, n - 1); ok = (np.arange(n) + k) < n
            same = ok & (di[idx] == di) & (k <= 48); in2 = ok & (idx <= lim2) & (lim2 >= 0)
            u1 = H[idx] >= C * 1.015; d1 = L[idx] <= C * 0.985; u2 = H[idx] >= C * 1.02; d2_ = L[idx] <= C * 0.98
            f1, a1 = (u1, d1) if sgn > 0 else (d1, u1); f2, a2 = (u2, d2_) if sgn > 0 else (d2_, u2)
            jf1 = np.where(same & f1 & (jf1 == 9999), k, jf1); ja1 = np.where(same & a1 & (ja1 == 9999), k, ja1)
            jf2 = np.where(in2 & f2 & (jf2 == 9999), k, jf2); ja2 = np.where(in2 & a2 & (ja2 == 9999), k, ja2)
        res[sgn] = pd.DataFrame({'P1': (jf1 < ja1).astype(float) - (ja1 < jf1).astype(float),
                                 'P2': np.where(lim2 >= 0, (jf2 < ja2).astype(float) - (ja2 < jf2).astype(float), np.nan),
                                 'P1r': (jf1 < ja1).astype(float), 'P1w': (ja1 < jf1).astype(float)}, index=ends)
    outc[tk] = res
# baseline: every ticker x 5-min bar end in the window x both directions
base = []
for tk, res in outc.items():
    for sgn, r in res.items():
        e = r.index; m = (e.hour * 60 + e.minute >= 585) & (e.hour * 60 + e.minute <= 780) & (e.year >= 2024)
        b = r[m].copy(); b['date'] = b.index.normalize(); b['hour'] = b.index.hour; b['side'] = 'CALL' if sgn > 0 else 'PUT'
        base.append(b.reset_index(drop=True))
BASE = pd.concat(base, ignore_index=True); BASE['date'] = BASE.date.astype(str).str[:10]
bm = BASE.groupby(['date', 'side', 'hour'])[['P1', 'P2']].mean()
def sflip(dd):
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(20000, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 20001
rows = []; SIG = {}
for tf, df in allp.items():
    mins = df['end'].dt.hour * 60 + df['end'].dt.minute
    df = df[(mins >= 585) & (mins <= 780) & df.setup].copy()
    df['side'] = np.where(df['dir'] == 1, 'CALL', 'PUT')
    df['F'] = (df.fired <= 4) & (df.tight >= 4); df['H'] = df.opp >= 85
    for var, cond in [('S all setups', np.ones(len(df), bool)), ('F fresh fire', df.F.values), ('H opp >= 85', df.H.values)]:
        x = df[cond].sort_values('end').drop_duplicates(['ticker', 'date', 'side'])
        # outcomes from 5-min paths at the signal close
        o = []
        for r in x.itertuples():
            res = outc[r.ticker][1 if r.side == 'CALL' else -1]
            o.append(res.loc[r.end].values if r.end in res.index else [np.nan] * 4)
        o = np.array(o, dtype=float)
        x = x.assign(P1=o[:, 0], P2=o[:, 1], P1r=o[:, 2], P1w=o[:, 3])
        x['dstr'] = x.date.astype(str).str[:10]; x['hour'] = x['end'].dt.hour
        x['late'] = np.where(x.side == 'CALL', 1, -1) * (x.close / x.day_open - 1) * 100
        x['tod_pt'] = (x['end'].dt.hour - 3) + x['end'].dt.minute / 60
        x = x.join(bm, on=['dstr', 'side', 'hour'], rsuffix='_b')
        SIG[(tf, var)] = x
        for pk in ['P1', 'P2']:
            r = dict(timeframe=tf, variant=var, score=pk, primary=(tf == '5m'))
            for part, pm in [('all', np.ones(len(x), bool)), ('fit', (x.dstr < CUT).values), ('chk', (x.dstr >= CUT).values),
                             ('2024', (x.dstr.str[:4] == '2024').values), ('2025', (x.dstr.str[:4] == '2025').values), ('2026', (x.dstr.str[:4] == '2026').values)]:
                xx = x[pm & x[pk].notna().values & x[f'{pk}_b'].notna().values]
                diff = (xx[pk] - xx[f'{pk}_b']) * 100
                r[f'n_{part}'] = len(xx); r[f'vs_base_{part}'] = diff.mean()
                if part in ('all', 'fit', 'chk'):
                    r[f'days_{part}'] = xx.dstr.nunique(); r[f'edge_{part}'] = 100 * xx[pk].mean()
                    r[f'p_{part}'] = sflip(diff.groupby(xx.dstr.values).mean().values)
                    r[f'late_{part}'] = xx.late.mean(); r[f'late_gt05_{part}'] = 100 * (xx.late > 0.5).mean(); r[f'tod_pt_median_{part}'] = xx.tod_pt.median()
                    if pk == 'P1': r[f'right1st_{part}'] = 100 * xx.P1r.mean(); r[f'wrong1st_{part}'] = 100 * xx.P1w.mean()
            rows.append(r)
R = pd.DataFrame(rows)
pm = R.primary.values; pv = R.loc[pm, 'p_chk'].fillna(1).values; o = np.argsort(pv); q = np.empty(len(pv))
q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; R.loc[pm, 'q_bh6'] = np.minimum(q, 1)
R['passes'] = pm & (R.vs_base_fit > 0) & (R.vs_base_chk > 0) & (R.n_chk >= 100) & (R.days_chk >= 30) & (R.q_bh6 < 0.10)
R.to_csv(f'{OUT}/signals_5min.csv', index=False)
pd.set_option('display.width', 260)
c = ['timeframe', 'variant', 'score', 'n_all', 'days_all', 'tod_pt_median_all', 'late_all', 'late_gt05_all', 'right1st_all', 'wrong1st_all', 'edge_all', 'vs_base_all',
     'vs_base_fit', 'vs_base_chk', 'p_chk', 'q_bh6', 'passes', 'vs_base_2024', 'vs_base_2025', 'vs_base_2026']
print(R[c].round(2).to_string(index=False))
