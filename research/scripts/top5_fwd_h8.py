"""[top5_fwd_h8.py = top5_fwd.py + H8 subset (1H squeeze orange/red at the signal bar, hour in progress included, screener squeeze_calc;
session-aligned hours from data/bars), pre-registered 2026-11-18 14:50 PT.] Usage: python -I top5_fwd_h8.py <main_data_dir> <repo_root> <out_csv>
Forward top-5 direction tally (frozen P1 / P2=H6 rules, plus H7 subset) at three entry times, 07:00 / 08:00 / 09:00 PT.
Same picks (screener_top5, chosen at the 07:00 PT bar); entry = close of the 15-min bar ending at the entry time; control_random
delayed the same way. Frozen scoring (pre-registered 2026-11-18 12:55 PT): P1 = +/-1.5 % within 16 bars (4 h, cut at the close),
P2 = +/-2 % through the next trading day's close; right-first vs wrong-first (same bar = neither). H7 = moved <= +0.5 % in the
signal direction from today's open to the SIGNAL bar close (07:00 PT), fixed at the signal, applied to every entry time.
Windows not complete yet are PENDING (excluded), not misses. Stock bars = data/bars on main. Read-only; never used for tuning.
Qualifying = signals dated strictly after 2026-11-18 (pre-registration). Earlier forward days are reported separately as 'pre-start'.
Usage: python -I top5_fwd.py <main_data_dir> <out_csv>"""
import sys, glob, numpy as np, pandas as pd
D, REPO, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, REPO)
from tester.core import squeeze_calc
NY = 'America/New_York'; rng = np.random.default_rng(78); START = '2026-11-18'
# NYSE early closes (13:00 ET; last 15-min bar 12:45 ET) -- calendar fact, added 2026-11-27 so 'cut at the close' works on half days; no rule change
EARLY_CLOSE = ['2026-11-27', '2026-12-24', '2027-11-26', '2027-12-24']
rb = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/bars/*.csv.gz'))])
rb['time'] = pd.to_datetime(rb.time, utc=True)
B = {}
for k, g in rb.groupby('ticker'):
    g = g.drop_duplicates('time').sort_values('time'); et = g.time.dt.tz_convert(NY)
    d = np.array(et.dt.date.values, dtype='datetime64[D]')
    B[k] = dict(ts=g.time.values.astype('datetime64[ns]'), H=g.High.values, L=g.Low.values, C=g.Close.values, d=d,
                last=((et.dt.hour * 60 + et.dt.minute).values == 15 * 60 + 45) | (np.isin(et.dt.strftime('%Y-%m-%d').values, EARLY_CLOSE) & ((et.dt.hour * 60 + et.dt.minute).values == 12 * 60 + 45)),
                O=g.Open.values, dopen=pd.Series(g.Open.values).groupby(d).transform('first').values)
t = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/trades/*.csv'))])
K = ['date', 'ticker', 'side', 'decision_end']
sig = t[(t.kind == 'forward') & t.variant.isin(['screener_top5', 'control_random'])].drop_duplicates(K + ['variant']).reset_index(drop=True)
sig = sig[sig.date.isin(sig[sig.variant == 'screener_top5'].date.unique())].reset_index(drop=True)  # days with top-5 picks
sig['qual'] = sig.date > START
B_O = None
sg = np.where(sig.side == 'CALL', 1.0, -1.0)

def h1_state(r):
    b = B.get(r.ticker)
    if b is None: return None
    de = pd.Timestamp(r.decision_end).tz_convert(NY)
    et = pd.to_datetime(b['ts']).tz_localize('UTC').tz_convert(NY)
    m = (et + pd.Timedelta(minutes=15) <= de)
    mins = et.hour * 60 + et.minute
    m &= (mins >= 570) & (mins < 960)
    x = pd.DataFrame({'d': et.date, 'hb': (mins - 570) // 60, 'O': b['O'], 'H': b['H'], 'L': b['L'], 'C': b['C']})[m]
    hh = x.groupby(['d', 'hb'], sort=True).agg(Open=('O', 'first'), High=('H', 'max'), Low=('L', 'min'), Close=('C', 'last')).reset_index(drop=True)
    st, _ = squeeze_calc(hh.tail(80).reset_index(drop=True))
    return st.iloc[-1]
sig['h1_sq'] = [h1_state(r) for r in sig.itertuples()]


def score(delay):
    R = np.full((len(sig), 8), np.nan)  # moved_at_entry, moved_at_signal, p1 hit,r,w, p2 hit,r,w
    for i, r in enumerate(sig.itertuples()):
        b = B.get(r.ticker)
        if b is None: continue
        st = np.datetime64((pd.Timestamp(r.decision_end).tz_convert('UTC') - pd.Timedelta(minutes=15)).tz_localize(None))
        j0 = np.searchsorted(b['ts'], st)
        if j0 >= len(b['ts']) or b['ts'][j0] != st: continue
        j = j0 + delay; d0 = b['d'][j0]
        if j >= len(b['ts']) or b['d'][j] != d0: continue
        s = sg[i]; p0 = b['C'][j]
        R[i, 0] = s * (p0 / b['dopen'][j] - 1) * 100; R[i, 1] = s * (b['C'][j0] / b['dopen'][j0] - 1) * 100
        for col, x, mode in [(2, 1.5, 'h'), (5, 2.0, 'd')]:
            sl = slice(j + 1, j + 140); dd = b['d'][sl]; H = b['H'][sl]; L = b['L'][sl]; last = b['last'][sl]
            if mode == 'h':
                m = dd == d0; m[16:] = False
                complete = m.sum() >= 16 or (last & (dd == d0)).any() or b['last'][j]
            else:
                nxt = np.unique(dd[dd > d0])
                if len(nxt) < 1: continue  # pending
                m = dd <= nxt[0]; complete = (last & (dd == nxt[0])).any()
            H, L = H[m], L[m]
            up = H >= p0 * (1 + x / 100); dn = L <= p0 * (1 - x / 100)
            fav, adv = (up, dn) if s > 0 else (dn, up)
            jf = np.argmax(fav) if fav.any() else 999; ja = np.argmax(adv) if adv.any() else 999
            if not complete and jf == 999 and ja == 999: continue  # pending, not a miss
            R[i, col] = fav.any(); R[i, col + 1] = jf < ja; R[i, col + 2] = ja < jf
    return R

def wilson(k, n, z=1.96):
    if n == 0: return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; hh = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return 100 * (c - hh), 100 * (c + hh)

def vs_random(y, mask):
    z = sig.assign(y=y)[mask]; z = z[z.y.notna()]
    a = z[z.variant == 'screener_top5'].groupby(['date', 'side']).y.agg(['sum', 'size'])
    c = z[z.variant == 'control_random'].groupby(['date', 'side']).y.mean().rename('cm')
    g = a.join(c, how='inner')
    if len(g) == 0: return np.nan, np.nan, 0
    g['w'] = g['sum'] - g['size'] * g['cm']; dd = g.groupby(level=0)[['w', 'size']].sum(); dd = (dd.w / dd['size']).values
    if len(dd) < 5: return dd.mean(), np.nan, len(dd)
    s = rng.choice([-1.0, 1.0], size=(10000, len(dd))); return dd.mean(), (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 10001, len(dd)

rows = []
for lab, delay in [('07:00 PT', 0), ('08:00 PT', 4), ('09:00 PT', 8)]:
    R = score(delay)
    tag = lab[:2]  # per-signal export for the winners catalog (additive; scoring unchanged)
    sig[f'p1_r_{tag}'] = R[:, 3]; sig[f'p1_w_{tag}'] = R[:, 4]; sig[f'p2_r_{tag}'] = R[:, 6]; sig[f'p2_w_{tag}'] = R[:, 7]
    if delay == 0: sig['moved_at_signal'] = R[:, 1]
    for part in ['qualifying (after 2026-11-18)', 'pre-start (2026-11-13..18)']:
        for subset in ['all', 'H7 (<= +0.5% open->signal)', 'H8 (1H orange/red)']:
            base = (sig.qual if part.startswith('qual') else ~sig.qual).values.copy()
            if subset.startswith('H7'): base &= (R[:, 1] <= 0.5)
            if subset.startswith('H8'): base &= sig.h1_sq.isin(['orange', 'red']).values
            t5 = base & (sig.variant == 'screener_top5').values; rc = base & (sig.variant == 'control_random').values
            out = dict(entry=lab, part=part, subset=subset, n_top5_signals=int(t5.sum()), days=sig.date[t5].nunique(),
                       move_open_to_entry=np.nanmean(R[t5, 0]) if t5.any() else np.nan,
                       random_move_open_to_entry=np.nanmean(R[rc, 0]) if rc.any() else np.nan)
            for nm, c0 in [('P1', 2), ('P2_H6', 5)]:
                ok = t5 & ~np.isnan(R[:, c0]); okc = rc & ~np.isnan(R[:, c0]); n = int(ok.sum())
                out[f'{nm}_scored'] = n; out[f'{nm}_pending'] = int((t5 & np.isnan(R[:, c0]) & ~np.isnan(R[:, 0])).sum())
                for k_, nm2 in [(0, 'hit'), (1, 'right1st'), (2, 'wrong1st')]:
                    kk = int(R[ok, c0 + k_].sum()) if n else 0
                    out[f'{nm}_{nm2}'] = 100 * kk / n if n else np.nan
                    out[f'{nm}_{nm2}_lo'], out[f'{nm}_{nm2}_hi'] = wilson(kk, n)
                    out[f'{nm}_random_{nm2}'] = 100 * R[okc, c0 + k_].mean() if okc.any() else np.nan
                out[f'{nm}_random_n'] = int(okc.sum())
                e_, p_, nd = vs_random((R[:, c0 + 1] - R[:, c0 + 2]) * 100, base)
                out[f'{nm}_edge_vs_random_pt'] = e_; out[f'{nm}_p'] = p_; out[f'{nm}_days_with_control'] = nd
            out['status'] = 'too early, no conclusion' if (out['n_top5_signals'] < 100 or out['days'] < 30) else 'evaluable'
            rows.append(out)
T = pd.DataFrame(rows); T.to_csv(OUT, index=False)
sig.to_csv(OUT.replace('.csv', '_signals.csv'), index=False)
print(sig[sig.variant == 'screener_top5'][['date', 'ticker', 'side', 'decision_end', 'h1_sq']].to_string())
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 80)
c = ['entry', 'part', 'subset', 'n_top5_signals', 'days', 'move_open_to_entry', 'random_move_open_to_entry',
     'P1_scored', 'P1_pending', 'P1_hit', 'P1_right1st', 'P1_right1st_lo', 'P1_right1st_hi', 'P1_wrong1st', 'P1_random_right1st', 'P1_random_wrong1st', 'P1_edge_vs_random_pt',
     'P2_H6_scored', 'P2_H6_pending', 'P2_H6_hit', 'P2_H6_right1st', 'P2_H6_right1st_lo', 'P2_H6_right1st_hi', 'P2_H6_wrong1st', 'P2_H6_random_right1st', 'P2_H6_random_wrong1st', 'P2_H6_edge_vs_random_pt']
print(T[c].round(1).T.to_string())
