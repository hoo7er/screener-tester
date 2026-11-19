"""V2 (VWAP pullback-retest) on real option prices (pre-registered 2026-11-19 18:00 PT).
Usage: python -I v2_options.py <v2_options_dir> <scratch_dir> <out_dir>"""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run8_sim import P, sim
V2, S, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(1800); L_ = 240
con = pd.read_csv(f'{V2}/v2_contracts.csv'); con = con[con.note == 'ok']
EXITS = {'PLAN T13/S25': dict(T=13, S=25), 'T20/S18': dict(T=20, S=18), 'same-day 12:45 PT, no stop': dict(tod=(0, 945)), 'trail act15/tr15': dict(act=15, tr=15)}

def build(prof):
    b = pd.read_csv(f'{V2}/v2_option_bars_{prof}.csv.gz'); b['ts'] = pd.to_datetime(b.timestamp, utc=True).dt.tz_convert(NY)
    keys = con[con.profile == prof].key.tolist(); g = dict(tuple(b.groupby('key')))
    N = len(keys); O = np.full((N, L_), np.nan); H = O.copy(); Lo = O.copy(); C = O.copy(); SC = np.full((N, L_), np.nan)
    NXT = np.zeros((N, L_), bool); TIME = np.zeros((N, L_), bool); BD = np.full((N, L_), -1, np.int16); MIN = np.zeros((N, L_), np.int16)
    liq = np.full(N, np.nan); cap = 2 if prof == 'A' else 7
    for i, k in enumerate(keys):
        x = g.get(k)
        if x is None: continue
        t0 = pd.Timestamp(k.split('|')[3], tz=NY)                      # trigger bar close (ET)
        x = x[(x.ts >= t0)].sort_values('ts')
        et = x.ts; mins = (et.dt.hour * 60 + et.dt.minute).values
        x = x[(mins >= 570) & (mins < 960)]; et = x.ts; mins = (et.dt.hour * 60 + et.dt.minute).values
        if not len(x): continue
        d0 = np.datetime64(t0.date()); bd = np.busday_count(d0, et.dt.date.values.astype('datetime64[D]'))
        keep = (bd < cap) | ((bd == cap) & (mins <= 945)); x = x[keep]; bd = bd[keep]; mins = mins[keep]
        n = min(len(x), L_)
        if n == 0: continue
        O[i, :n] = x.open.values[:n]; H[i, :n] = x.high.values[:n]; Lo[i, :n] = x.low.values[:n]; C[i, :n] = x.close.values[:n]
        BD[i, :n] = bd[:n]; MIN[i, :n] = mins[:n]
        ts = x.ts.values[:n]; gap = np.diff(ts).astype('timedelta64[m]').astype(int)
        NXT[i, :n - 1] = (gap == 15) | ((mins[:n - 1] == 945) & (mins[1:n] == 570) & (np.diff(bd[:n]) >= 1))
        TIME[i, :n] = (bd[:n] == cap) & (mins[:n] >= 945)
        slots = ((cap * 26) + 1) - (mins[0] - 570) // 15
        liq[i] = 100 * n / max(slots, 1)
    z = dict(O=O, H=H, L=Lo, C=C, SC=SC, NXT=NXT, TIME=TIME, BD=BD, MIN=MIN)
    meta = pd.DataFrame({'key': keys}); meta[['date', 'ticker', 'side', 'trig']] = meta.key.str.split('|', expand=True); meta['liq'] = liq
    return z, meta

def sflip(dd):
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(20000, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 20001
def wilson(k, n, z=1.96):
    if n == 0: return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return 100 * (c - h), 100 * (c + h)
rows = []
def summarize(src, prof, exn, raw, meta, subset_name='all', subset=None):
    base = ~np.isnan(raw) if subset is None else (~np.isnan(raw) & subset)
    r = dict(source=src, profile=prof, exit=exn, subset=subset_name)
    for part, pm in [('all', np.ones(len(raw), bool)), ('fit', (meta.date < CUT).values), ('chk', (meta.date >= CUT).values),
                     ('2024', (meta.date.str[:4] == '2024').values), ('2025', (meta.date.str[:4] == '2025').values), ('2026', (meta.date.str[:4] == '2026').values)]:
        m = base & pm; x5 = raw[m] - 2.5; x10 = raw[m] - 7.5
        r[f'n_{part}'] = int(m.sum()); r[f'avg10_{part}'] = x10.mean() if m.any() else np.nan; r[f'avg5_{part}'] = x5.mean() if m.any() else np.nan
        if part in ('all', 'fit', 'chk'):
            w = x5 > 0; r[f'win_{part}'] = 100 * w.mean() if m.any() else np.nan; r[f'days_{part}'] = meta.date[m].nunique()
            lo, hi = wilson(int(w.sum()), int(m.sum())); r[f'win_{part}_lo'], r[f'win_{part}_hi'] = lo, hi
            aw = x5[w].mean() if w.any() else np.nan; al = x5[~w].mean() if (~w).any() else np.nan
            r[f'avgwin_{part}'] = aw; r[f'avgloss_{part}'] = al; r[f'be_win_{part}'] = 100 * abs(al) / (aw + abs(al)) if np.isfinite(aw) and np.isfinite(al) else np.nan
            dd = pd.Series(x10, index=meta.date[m].values).groupby(level=0).mean().values
            r[f'p10_{part}'] = sflip(dd); r[f'median5_{part}'] = np.median(x5) if m.any() else np.nan
    rows.append(r)
for prof in ['A', 'B']:
    z, meta = build(prof); p = P(z, np.ones(len(meta))); p.sg = np.where(meta.side == 'CALL', 1, -1)
    print(prof, 'contracts', len(meta), 'with bars', int((~np.isnan(z['O'][:, 0])).sum()), 'median liq', np.nanmedian(meta.liq))
    for exn, kw in EXITS.items():
        raw = sim(p, **kw)
        summarize('V2 triggers', prof, exn, raw, meta)
        summarize('V2 triggers', prof, exn, raw, meta, 'CALL', (meta.side == 'CALL').values)
        summarize('V2 triggers', prof, exn, raw, meta, 'PUT', (meta.side == 'PUT').values)
        summarize('V2 triggers', prof, exn, raw, meta, 'liquid (>= 40 % bars)', (meta.liq >= 40).values)
# comparison: all historical screener entries, same exits
K = ['date', 'ticker', 'side', 'decision_end']
t = pd.read_csv(f'{S}/big/cell37_scenario_trades.csv', usecols=K + ['profile'])
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv'); scr = set(map(tuple, e[~e.variant.str.contains('control|ctl')][K].values))
zz = np.load(f'{S}/work/paths.npz'); pp = P(zz, np.ones(len(t))); pp.sg = np.where(t.side == 'CALL', 1, -1)
isscr = np.array([tuple(x) in scr for x in t[K].values])
for exn, kw in EXITS.items():
    raw = sim(pp, **kw)
    for prof in ['A', 'B']:
        m = isscr & (t.profile.values == prof)
        summarize('screener entries', prof, exn, raw[m], t[m].reset_index(drop=True))
R = pd.DataFrame(rows)
prim = (R.source == 'V2 triggers') & (R.subset == 'all')
pv = R.loc[prim, 'p10_chk'].fillna(1).values; o = np.argsort(pv); q = np.empty(len(pv))
q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; R.loc[prim, 'q_bh8'] = np.minimum(q, 1)
R['passes'] = prim & (R.avg10_fit > 0) & (R.avg10_chk > 0) & (R.n_chk >= 100) & (R.days_chk >= 30) & (R.q_bh8 < 0.10)
R.to_csv(f'{OUT}/v2_options.csv', index=False)
pd.set_option('display.width', 260)
c = ['source', 'profile', 'exit', 'subset', 'n_all', 'win_all', 'avgwin_all', 'avgloss_all', 'be_win_all', 'avg5_all', 'avg10_all', 'median5_all',
     'n_fit', 'avg10_fit', 'n_chk', 'days_chk', 'win_chk', 'avg10_chk', 'p10_chk', 'q_bh8', 'passes', 'avg10_2024', 'avg10_2025', 'avg10_2026']
print(R[c].round(1).to_string(index=False))
