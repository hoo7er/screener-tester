"""Earlier-squeeze test (pre-registered in LEDGER.md 2026-11-18 14:35 PT).
A: 1H squeeze state (screener's own squeeze_calc on session-aligned 1-hour bars, hour in progress included) on historical screener signals.
B: pre-open daily watchlist: daily squeeze orange/red at the prior close + daily momentum rising (CALL) / falling (PUT) 2 days in a row.
Frozen scoring P1 (+/-1.5 % within 16 bars, same session) and P2 (+/-2 % through next day's close), right-first minus wrong-first.
Usage: python -I squeeze_mtf.py <scratch_dir> <repo_root> <out_dir>"""
import sys, pickle, numpy as np, pandas as pd
S, REPO, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, REPO)
from tester.core import squeeze_calc
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(1435)
sb = pickle.load(open(f'{S}/big/stock.clean.pkl', 'rb'))['adj']

T = {}
for k, s in sb.items():
    s = s.sort_index()[['Open', 'High', 'Low', 'Close']].copy(); s.index = s.index.tz_convert(NY)
    mins = s.index.hour * 60 + s.index.minute
    s = s[(mins >= 570) & (mins < 960)]
    d = np.array(s.index.date, dtype='datetime64[D]'); mins = (s.index.hour * 60 + s.index.minute).values
    hb = (mins - 570) // 60
    # complete hourly bars keyed by (date, bucket); bucket end time
    hk = pd.DataFrame({'d': d, 'hb': hb, 'O': s.Open.values, 'H': s.High.values, 'L': s.Low.values, 'C': s.Close.values})
    hr = hk.groupby(['d', 'hb']).agg(Open=('O', 'first'), High=('H', 'max'), Low=('L', 'min'), Close=('C', 'last')).reset_index()
    hr['end'] = pd.to_datetime(hr.d) + pd.to_timedelta(np.minimum(570 + 60 * (hr.hb + 1), 960), unit='m')
    dy = hk.groupby('d').agg(Open=('O', 'first'), High=('H', 'max'), Low=('L', 'min'), Close=('C', 'last'))
    st, mom = squeeze_calc(dy)
    dy['sq'] = st.values; dy['mom'] = mom.values
    T[k] = dict(start=s.index.tz_localize(None).values.astype('datetime64[ns]'), d=d, mins=mins, hb=hb, O=s.Open.values, H=s.High.values,
                L=s.Low.values, C=s.Close.values, hr=hr, hr_end=hr.end.values.astype('datetime64[ns]'), dy=dy)

def outcome(k, j0, p0, sgn, d0, sameday_bars=16):
    """P1/P2 right-first, wrong-first, hit for a window starting at bar index j0 (inclusive)."""
    t = T[k]; out = []
    for x, mode in [(1.5, 'h'), (2.0, 'd')]:
        sl = slice(j0, j0 + 160); dd = t['d'][sl]; H = t['H'][sl]; L = t['L'][sl]
        if mode == 'h':
            m = dd == d0; m[sameday_bars:] = False
        else:
            nx = np.unique(dd[dd > d0])
            if len(nx) < 1: out += [np.nan] * 3; continue
            m = dd <= nx[0]
        H, L = H[m], L[m]
        if len(H) == 0: out += [0.0, 0.0, 0.0]; continue
        up = H >= p0 * (1 + x / 100); dn = L <= p0 * (1 - x / 100)
        fav, adv = (up, dn) if sgn > 0 else (dn, up)
        jf = np.argmax(fav) if fav.any() else 999; ja = np.argmax(adv) if adv.any() else 999
        out += [float(jf < ja), float(ja < jf), float(fav.any())]
    return out  # p1_r, p1_w, p1_hit, p2_r, p2_w, p2_hit

def sflip(dd):
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(20000, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 20001

def wilson(k, n, z=1.96):
    if n == 0: return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return 100 * (c - h), 100 * (c + h)

def cell_diff(df, sel, base, ycol):
    """per day: sum over (day, side) cells of (sel - baseline-mean) / n_sel. df has date, side, ycol."""
    a = df[sel & df[ycol].notna()].groupby(['date', 'side'])[ycol].agg(['sum', 'size'])
    b = df[base & df[ycol].notna()].groupby(['date', 'side'])[ycol].mean().rename('bm')
    g = a.join(b, how='inner')
    if len(g) == 0: return np.array([])
    g['w'] = g['sum'] - g['size'] * g['bm']; dd = g.groupby(level=0)[['w', 'size']].sum()
    return (dd.w / dd['size']).values

rows = []
def report(test, df, sel, base, primary):
    for pk in ['P1', 'P2']:
        df['edge'] = (df[f'{pk}_r'] - df[f'{pk}_w']) * 100
        r = dict(test=test, score=pk, primary=primary)
        for part, pm in [('fit', df.date < CUT), ('chk', df.date >= CUT), ('2024', df.date.str[:4] == '2024'), ('2025', df.date.str[:4] == '2025'), ('2026', df.date.str[:4] == '2026')]:
            s_ = sel & pm & df[f'{pk}_r'].notna(); b_ = base & pm & df[f'{pk}_r'].notna()
            dd = cell_diff(df, s_, b_, 'edge')
            r[f'vs_base_{part}'] = dd.mean() if len(dd) else np.nan
            if part in ('fit', 'chk'):
                n = int(s_.sum()); r[f'n_{part}'] = n; r[f'days_{part}'] = df.date[s_].nunique()
                r[f'right1st_{part}'] = 100 * df.loc[s_, f'{pk}_r'].mean(); r[f'wrong1st_{part}'] = 100 * df.loc[s_, f'{pk}_w'].mean()
                r[f'hit_{part}'] = 100 * df.loc[s_, f'{pk}_hit'].mean()
                r[f'base_right1st_{part}'] = 100 * df.loc[b_, f'{pk}_r'].mean(); r[f'base_wrong1st_{part}'] = 100 * df.loc[b_, f'{pk}_w'].mean()
                if part == 'chk':
                    r['p'] = sflip(dd); lo, hi = wilson(int(df.loc[s_, f'{pk}_r'].sum()), n); r['right1st_chk_lo'], r['right1st_chk_hi'] = lo, hi
        rows.append(r)

# ---------------- A: 1H state on screener signals ----------------
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv'); K = ['date', 'ticker', 'side', 'decision_end']
top = set(map(tuple, e[e.variant == 'screener_top5'][K].values))
scr = e[~e.variant.str.contains('control|ctl')].drop_duplicates(K).assign(grp='screener')
ctl = e[e.variant == 'control_random'].drop_duplicates(K).assign(grp='random')
A = pd.concat([scr, ctl], ignore_index=True)
A['top5'] = [tuple(x) in top for x in A[K].values]
recs = []
for r in A.itertuples():
    t = T.get(r.ticker)
    if t is None: recs.append([np.nan] * 7 + [None]); continue
    de = pd.Timestamp(r.decision_end).tz_convert(NY).tz_localize(None); st_ = np.datetime64(de - pd.Timedelta(minutes=15))
    j = np.searchsorted(t['start'], st_)
    if j >= len(t['start']) or t['start'][j] != st_: recs.append([np.nan] * 7 + [None]); continue
    d0 = t['d'][j]; hb0 = t['hb'][j]
    hr = t['hr']; ncomp = np.searchsorted(t['hr_end'], np.datetime64(de), side='right')
    hh = hr.iloc[max(0, ncomp - 80):ncomp][['Open', 'High', 'Low', 'Close']]
    # hour in progress (bars of the current bucket up to the signal bar), unless it just completed
    cur_end = pd.Timestamp(str(d0)) + pd.Timedelta(minutes=min(570 + 60 * (hb0 + 1), 960))
    if cur_end > de:
        m = (t['d'] == d0) & (t['hb'] == hb0) & (np.arange(len(t['d'])) <= j)
        part = pd.DataFrame({'Open': [t['O'][m][0]], 'High': [t['H'][m].max()], 'Low': [t['L'][m].min()], 'Close': [t['C'][j]]})
        hh = pd.concat([hh, part], ignore_index=True)
    hh = hh.reset_index(drop=True)
    stt, mm = squeeze_calc(hh)
    sgn = 1 if r.side == 'CALL' else -1
    o = outcome(r.ticker, j + 1, t['C'][j], sgn, d0)
    mom_with = float(np.sign(mm.iloc[-1] - mm.iloc[-2]) == sgn) if len(mm) > 2 and np.isfinite(mm.iloc[-2]) else np.nan
    recs.append(o + [mom_with, stt.iloc[-1]])
R = pd.DataFrame(recs, columns=['P1_r', 'P1_w', 'P1_hit', 'P2_r', 'P2_w', 'P2_hit', 'h1_mom_with', 'h1_sq'])
A = pd.concat([A.reset_index(drop=True), R], axis=1)
print('A signals', len(A), 'h1 state', A.groupby('grp').h1_sq.value_counts(normalize=True).round(3).to_dict())
isS = (A.grp == 'screener'); isR = (A.grp == 'random')
report('A1 screener, 1H coiled (orange/red)', A, isS & A.h1_sq.isin(['orange', 'red']), isR, True)
report('A2 screener, 1H green (fired)', A, isS & (A.h1_sq == 'green'), isR, True)
report('A  screener, 1H black', A, isS & (A.h1_sq == 'black'), isR, False)
report('A  screener, all', A, isS, isR, False)
report('A  top5, 1H coiled', A, isS & A.top5 & A.h1_sq.isin(['orange', 'red']), isR, False)
report('A  top5, 1H green', A, isS & A.top5 & (A.h1_sq == 'green'), isR, False)
report('A  screener, 1H coiled & 1H momentum turning with side', A, isS & A.h1_sq.isin(['orange', 'red']) & (A.h1_mom_with == 1), isR, False)
A.to_csv(f'{OUT}/A_signals.csv', index=False)  # per-signal 1H state + outcomes (for follow-up splits)

# ---------------- B: pre-open daily watchlist ----------------
recs = []
for k, t in T.items():
    dy = t['dy']; days = dy.index.values
    first = {}  # first bar index per day
    _, fi = np.unique(t['d'], return_index=True); first = dict(zip(t['d'][fi], fi))
    for i in range(3, len(days)):
        D = days[i]; ds = str(D)
        if ds < '2024-03-06' or ds > '2026-11-16': continue
        if D not in first: continue
        j0 = first[D]
        if t['mins'][j0] != 570: continue
        prev_sq = dy.sq.iloc[i - 1]; m1, m2, m3 = dy.mom.iloc[i - 1], dy.mom.iloc[i - 2], dy.mom.iloc[i - 3]
        cand = 0
        if prev_sq in ('orange', 'red') and np.isfinite(m3):
            if m1 > m2 > m3: cand = 1
            elif m1 < m2 < m3: cand = -1
        fb_dir = np.sign(t['C'][j0] - t['O'][j0])
        for sgn in (1, -1):
            o1 = outcome(k, j0, t['O'][j0], sgn, D)                 # B1: enter at the open, window includes bar 0
            o2 = outcome(k, j0 + 1, t['C'][j0], sgn, D)             # B2: enter at the first bar's close
            recs.append([ds, k, 'CALL' if sgn > 0 else 'PUT', cand == sgn, fb_dir == sgn, prev_sq] + o1 + o2)
Bd = pd.DataFrame(recs, columns=['date', 'ticker', 'side', 'cand', 'fb_with', 'prev_sq'] +
                  [f'{a}' for a in ['P1_r', 'P1_w', 'P1_hit', 'P2_r', 'P2_w', 'P2_hit']] + [f'b2_{a}' for a in ['P1_r', 'P1_w', 'P1_hit', 'P2_r', 'P2_w', 'P2_hit']])
print('B ticker-days x sides', len(Bd), 'candidates', int(Bd.cand.sum()), 'days', Bd.date.nunique())
allt = pd.Series(True, index=Bd.index)
report('B1 daily coil + 2-day momentum, enter at 6:30 open', Bd, Bd.cand, allt, True)
B2 = Bd.copy()
for a in ['P1_r', 'P1_w', 'P1_hit', 'P2_r', 'P2_w', 'P2_hit']: B2[a] = B2[f'b2_{a}']
report('B2 same + first 15-min bar closes with side, enter 6:45', B2, B2.cand & B2.fb_with, B2.fb_with, True)
for side in ['CALL', 'PUT']:
    report(f'B1 {side} only', Bd, Bd.cand & (Bd.side == side), allt, False)
    report(f'B2 {side} only', B2, B2.cand & B2.fb_with & (B2.side == side), B2.fb_with, False)
report('B  first 15-min bar direction alone (no daily filter), enter 6:45', B2, B2.fb_with, allt, False)

out = pd.DataFrame(rows)
pm = out.primary.values
pp = out.loc[pm, 'p'].fillna(1).values; o = np.argsort(pp); q = np.empty(len(pp))
q[o] = np.minimum.accumulate((pp[o] * len(pp) / np.arange(1, len(pp) + 1))[::-1])[::-1]
out.loc[pm, 'q_bh8'] = np.minimum(q, 1)
out['passes'] = pm & (out.vs_base_fit > 0) & (out.vs_base_chk > 0) & (out.n_chk >= 100) & (out.days_chk >= 30) & (out.q_bh8 < 0.10)
out.to_csv(f'{OUT}/squeeze_mtf.csv', index=False)
pd.set_option('display.width', 260); pd.set_option('display.max_colwidth', 60)
c = ['test', 'score', 'n_fit', 'n_chk', 'days_chk', 'hit_chk', 'right1st_chk', 'wrong1st_chk', 'base_right1st_chk', 'base_wrong1st_chk',
     'vs_base_fit', 'vs_base_chk', 'p', 'q_bh8', 'passes', 'vs_base_2024', 'vs_base_2025', 'vs_base_2026']
print(out[c].round(2).to_string(index=False))
