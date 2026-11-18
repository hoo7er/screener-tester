"""'Catch the drift early' trigger scan (pre-registered in LEDGER.md 2026-11-18 15:20 PT).
Usage: python -I early_triggers.py <scratch_dir> <repo_root> <out_dir>"""
import sys, pickle, numpy as np, pandas as pd
S, REPO, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, REPO)
from tester.core import squeeze_calc
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(1520)
sb = pickle.load(open(f'{S}/big/stock.clean.pkl', 'rb'))['adj']
MAXK = 70
rows = []
for tk, s in sb.items():
    s = s.sort_index()[['Open', 'High', 'Low', 'Close']].copy(); s.index = s.index.tz_convert(NY)
    mins = s.index.hour * 60 + s.index.minute
    s = s[(mins >= 570) & (mins < 960)]
    mins = (s.index.hour * 60 + s.index.minute).values; d = np.array(s.index.date, dtype='datetime64[D]')
    n = len(s); O, H, L, C = (s[c].values for c in ['Open', 'High', 'Low', 'Close'])
    st15, mom15 = squeeze_calc(s.reset_index(drop=True)); st15 = st15.values; mom15 = mom15.values
    # 1H session-aligned bars; state of the LAST COMPLETED hour for each 15m bar
    hb = (mins - 570) // 60
    hk = pd.DataFrame({'d': d, 'hb': hb, 'Open': O, 'High': H, 'Low': L, 'Close': C})
    hr = hk.groupby(['d', 'hb'], sort=True).agg(Open=('Open', 'first'), High=('High', 'max'), Low=('Low', 'min'), Close=('Close', 'last')).reset_index()
    st1, _ = squeeze_calc(hr[['Open', 'High', 'Low', 'Close']]); hr['st'] = st1.values
    hr['end_min'] = np.minimum(570 + 60 * (hr.hb + 1), 960)
    hr_key = hr.d.values.astype('datetime64[D]').astype('int64') * 10000 + hr.end_min.values
    bar_key = d.astype('int64') * 10000 + (mins + 15)
    pos = np.searchsorted(hr_key, bar_key, side='right') - 1     # last hour whose end <= this bar's end
    h1 = np.where(pos >= 0, hr.st.values[np.clip(pos, 0, None)], None)
    # coil run length before a fire (orange/red count in the run of non-green just before)
    green = st15 == 'green'; tight_run = np.zeros(n, int); cnt = 0
    for i in range(n):
        tight_run[i] = cnt
        cnt = 0 if green[i] else cnt + int(st15[i] in ('orange', 'red'))
    fire = green & np.r_[False, ~green[:-1]] & (tight_run >= 4)
    coiled15 = np.isin(st15, ['orange', 'red'])
    dm1 = np.r_[np.nan, np.diff(mom15)]; dm2 = np.r_[np.nan, dm1[:-1]]
    rise2 = (dm1 > 0) & (dm2 > 0); fall2 = (dm1 < 0) & (dm2 < 0)
    # first bar of a coil per direction for E3
    coil_id = np.cumsum(~coiled15)
    first_up = np.zeros(n, bool); first_dn = np.zeros(n, bool); seen = {}
    for i in np.where(coiled15 & (rise2 | fall2))[0]:
        key = (coil_id[i], 1 if rise2[i] else -1)
        if key not in seen: seen[key] = 1; (first_up if rise2[i] else first_dn)[i] = True
    # forward outcomes (both directions) for entry at close of bar j
    day_idx = pd.factorize(d)[0]
    nxt_day_last = {}  # index of the last bar of the next trading day per day index
    last_of_day = pd.Series(np.arange(n)).groupby(day_idx).max().values
    res = {}
    for sgn in (1, -1):
        r1 = np.full(n, np.nan); w1 = r1.copy(); r2 = r1.copy(); w2 = r1.copy()
        jf1 = np.full(n, 999); ja1 = jf1.copy(); jf2 = jf1.copy(); ja2 = jf1.copy()
        lim2 = np.where(day_idx + 1 < len(last_of_day), last_of_day[np.minimum(day_idx + 1, len(last_of_day) - 1)], -1)
        for k in range(1, MAXK + 1):
            idx = np.arange(n) + k; ok = idx < n; idx = np.minimum(idx, n - 1)
            same = ok & (day_idx[idx] == day_idx) & (k <= 16)
            in2 = ok & (idx <= lim2) & (lim2 >= 0)
            up1 = H[idx] >= C * 1.015; dn1 = L[idx] <= C * 0.985; up2 = H[idx] >= C * 1.02; dn2 = L[idx] <= C * 0.98
            fav1, adv1 = (up1, dn1) if sgn > 0 else (dn1, up1); fav2, adv2 = (up2, dn2) if sgn > 0 else (dn2, up2)
            jf1 = np.where(same & fav1 & (jf1 == 999), k, jf1); ja1 = np.where(same & adv1 & (ja1 == 999), k, ja1)
            jf2 = np.where(in2 & fav2 & (jf2 == 999), k, jf2); ja2 = np.where(in2 & adv2 & (ja2 == 999), k, ja2)
        r1 = (jf1 < ja1).astype(float); w1 = (ja1 < jf1).astype(float)
        r2 = np.where(lim2 >= 0, (jf2 < ja2), np.nan).astype(float); w2 = np.where(lim2 >= 0, (ja2 < jf2), np.nan).astype(float)
        res[sgn] = (r1, w1, r2, w2)
    endm = mins + 15
    keep = (endm >= 405 + 180) & (endm <= 600 + 180)  # 06:45-10:00 PT close = 09:45-13:00 ET
    keep &= (d >= np.datetime64('2024-03-06')) & (d <= np.datetime64('2026-11-16'))
    for i in np.where(keep)[0]:
        for sgn in (1, -1):
            r1, w1, r2, w2 = (a[i] for a in res[sgn])
            ev = []
            mom_dir = np.sign(mom15[i]); slope_dir = 1 if rise2[i] else (-1 if fall2[i] else 0)
            if mom_dir == sgn: ev.append('base_mom')
            if slope_dir == sgn: ev.append('base_slope')
            if fire[i] and mom_dir == sgn:
                if h1[i] in ('orange', 'red'): ev.append('E1')
                elif h1[i] == 'green': ev.append('E2')
            if (first_up[i] and sgn > 0) or (first_dn[i] and sgn < 0):
                ev.append('E3')
                if h1[i] in ('orange', 'red'): ev.append('E4')
            if not ev: continue
            rows.append((str(d[i]), tk, 'CALL' if sgn > 0 else 'PUT', int(endm[i] // 60), int(endm[i]), C[i], '|'.join(ev), r1, w1, r2, w2))
    print(tk, len(rows), flush=True)
D = pd.DataFrame(rows, columns=['date', 'ticker', 'side', 'hour', 'end_min', 'px', 'ev', 'P1_r', 'P1_w', 'P2_r', 'P2_w'])
for k in ['base_mom', 'base_slope', 'E1', 'E2', 'E3', 'E4']: D[k] = D.ev.str.contains(rf'(?:^|\|){k}(?:\||$)')
D.to_pickle(f'{OUT}/early_rows.pkl')

def cell_diff(sel, base, y):
    z = D.assign(y=y)
    a = z[sel & z.y.notna()].groupby(['date', 'side', 'hour']).y.agg(['sum', 'size'])
    b = z[base & z.y.notna()].groupby(['date', 'side', 'hour']).y.mean().rename('bm')
    g = a.join(b, how='inner')
    if len(g) == 0: return np.array([])
    g['w'] = g['sum'] - g['size'] * g['bm']; dd = g.groupby(level=0)[['w', 'size']].sum(); return (dd.w / dd['size']).values
def sflip(dd):
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(20000, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 20001
def wilson(k, n, z=1.96):
    if n == 0: return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return 100 * (c - h), 100 * (c + h)

out = []
TESTS = [('E1 15m fire inside 1H coil', 'E1', 'base_mom', True), ('E2 15m fire, 1H already green', 'E2', 'base_mom', True),
         ('E3 momentum turn while 15m still coiled', 'E3', 'base_slope', True), ('E4 E3 + 1H also coiled', 'E4', 'base_slope', True)]
for name, ev, base, prim in TESTS:
    for extra, em in [('', None), (' | CALL', 'CALL'), (' | PUT', 'PUT')]:
        for pk in ['P1', 'P2']:
            y = (D[f'{pk}_r'] - D[f'{pk}_w']) * 100
            sel0 = D[ev] & ((D.side == em) if em else True)
            r = dict(test=name + extra, score=pk, primary=prim and em is None)
            for part, pm in [('fit', D.date < CUT), ('chk', D.date >= CUT), ('2024', D.date.str[:4] == '2024'), ('2025', D.date.str[:4] == '2025'), ('2026', D.date.str[:4] == '2026')]:
                sel = sel0 & pm & y.notna(); dd = cell_diff(sel, D[base] & pm, y)
                r[f'vs_base_{part}'] = dd.mean() if len(dd) else np.nan
                if part in ('fit', 'chk'):
                    r[f'n_{part}'] = int(sel.sum()); r[f'days_{part}'] = D.date[sel].nunique()
                    r[f'right1st_{part}'] = 100 * D.loc[sel, f'{pk}_r'].mean(); r[f'wrong1st_{part}'] = 100 * D.loc[sel, f'{pk}_w'].mean()
                    bm = D[base] & pm & y.notna(); r[f'base_right1st_{part}'] = 100 * D.loc[bm, f'{pk}_r'].mean(); r[f'base_wrong1st_{part}'] = 100 * D.loc[bm, f'{pk}_w'].mean()
                    if part == 'chk':
                        r['p'] = sflip(dd); lo, hi = wilson(int(D.loc[sel, f'{pk}_r'].sum()), int(sel.sum())); r['right1st_chk_lo'], r['right1st_chk_hi'] = lo, hi
            out.append(r)
R = pd.DataFrame(out)
pm = R.primary.values; pp = R.loc[pm, 'p'].fillna(1).values; o = np.argsort(pp); q = np.empty(len(pp))
q[o] = np.minimum.accumulate((pp[o] * len(pp) / np.arange(1, len(pp) + 1))[::-1])[::-1]; R.loc[pm, 'q_bh8'] = np.minimum(q, 1)
R['passes'] = pm & (R.vs_base_fit > 0) & (R.vs_base_chk > 0) & (R.n_chk >= 100) & (R.days_chk >= 30) & (R.q_bh8 < 0.10)

# lead time vs the screener (180 entry days)
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv'); e = e[~e.variant.str.contains('control|ctl')].copy()
e['de'] = pd.to_datetime(e.decision_end, utc=True).dt.tz_convert(NY); e['end_min'] = e.de.dt.hour * 60 + e.de.dt.minute
first_sig = e.groupby(['date', 'ticker', 'side']).agg(sig_min=('end_min', 'min'), sig_px=('entry', 'first')).reset_index()
lead = []
for ev in ['E1', 'E2', 'E3', 'E4']:
    x = D[D[ev] & D.date.isin(set(e.date))].merge(first_sig, on=['date', 'ticker', 'side'], how='left')
    fol = x.sig_min > x.end_min
    sg = np.where(x.side == 'CALL', 1, -1)
    adv = sg * (x.sig_px / x.px - 1) * 100
    lead.append(dict(trigger=ev, n_on_entry_days=len(x), pct_followed_by_screener=100 * fol.mean(), pct_after_or_same_bar_as_screener=100 * ((x.sig_min <= x.end_min)).mean(),
                     median_lead_bars=((x.sig_min - x.end_min)[fol] / 15).median(), median_price_advantage_pct=adv[fol].median(), mean_price_advantage_pct=adv[fol].mean()))
LD = pd.DataFrame(lead)
R.to_csv(f'{OUT}/early_triggers.csv', index=False); LD.to_csv(f'{OUT}/early_lead.csv', index=False)
pd.set_option('display.width', 260); pd.set_option('display.max_colwidth', 50)
print('rows', len(D), {k: int(D[k].sum()) for k in ['base_mom', 'base_slope', 'E1', 'E2', 'E3', 'E4']})
c = ['test', 'score', 'n_fit', 'n_chk', 'days_chk', 'right1st_chk', 'wrong1st_chk', 'base_right1st_chk', 'base_wrong1st_chk', 'vs_base_fit', 'vs_base_chk', 'p', 'q_bh8', 'passes',
     'vs_base_2024', 'vs_base_2025', 'vs_base_2026']
print(R[c].round(2).to_string(index=False)); print(LD.round(2).to_string(index=False))
