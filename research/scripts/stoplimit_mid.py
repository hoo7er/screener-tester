"""EARLY STOP-LIMIT exits at the mid (pre-registered 2026-11-19 19:05 PT, container clock). Real 5-min ATM option bars; bar prints treated as the mid.
Usage: python -I stoplimit_mid.py <scratch_dir (dl/multi_entries_v2.csv, big/cell37_scenario_trades.csv.gz)> <opt5_dir> <out_csv>"""
import sys, glob, itertools, numpy as np, pandas as pd
S, B5, OUT = sys.argv[1:4]
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(1905); L_ = 700; TGT = 15.0
K = ['date', 'ticker', 'side', 'decision_end']
t = pd.read_csv(f'{S}/big/cell37_scenario_trades.csv.gz', usecols=K + ['profile', 'symbol']).dropna(subset=['symbol']).reset_index(drop=True)
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv')
kk = list(map(tuple, t[K].values))
sS = set(map(tuple, e[~e.variant.str.contains('control|ctl')][K].values)); sR = set(map(tuple, e[e.variant == 'control_random'][K].values))
t['isS'] = [x in sS for x in kk]; t['isR'] = [x in sR for x in kk]
t = t[t.isS | t.isR].reset_index(drop=True)
N = len(t); de = pd.to_datetime(t.decision_end, utc=True).dt.tz_convert(NY); dates = t.date.astype(str).values; fit = dates < CUT
isS, isR, PROF = t.isS.values, t.isR.values, t.profile.values; sg = np.where(t.side == 'CALL', 1, -1)
print('trades', N, 'screener', int(isS.sum()), 'control', int(isR.sum()), flush=True)
ob = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/opt5_*.csv.gz'))], ignore_index=True)
ob = ob[ob.symbol.isin(set(t.symbol))]; ob['ts'] = pd.to_datetime(ob.timestamp, utc=True).dt.tz_convert(NY)
ob = ob.sort_values(['symbol', 'ts']).drop_duplicates(['symbol', 'ts']); by = {s_: g for s_, g in ob.groupby('symbol')}
O = np.full((N, L_), np.nan); H = O.copy(); Lo = O.copy(); C = O.copy(); TIME = np.zeros((N, L_), bool)
for i in range(N):
    x = by.get(t.symbol.iat[i])
    if x is None: continue
    x = x[x.ts >= de.iat[i]]; mins = (x.ts.dt.hour * 60 + x.ts.dt.minute).values; x = x[(mins >= 570) & (mins < 960)]; mins = (x.ts.dt.hour * 60 + x.ts.dt.minute).values
    bd = np.busday_count(np.datetime64(de.iat[i].date()), x.ts.dt.date.values.astype('datetime64[D]')); cap = 2 if PROF[i] == 'A' else 7
    keep = (bd < cap) | ((bd == cap) & (mins <= 945)); x = x[keep]; bd = bd[keep]; mins = mins[keep]; n = min(len(x), L_)
    if n == 0: continue
    O[i, :n], H[i, :n], Lo[i, :n], C[i, :n] = x.open.values[:n], x.high.values[:n], x.low.values[:n], x.close.values[:n]
    TIME[i, :n] = (bd[:n] == cap) & (mins[:n] >= 945)
valid = ~np.isnan(O); nval = valid.sum(1); has = nval > 0
print('paths', int(has.sum()), flush=True)
e0 = O[:, 0]

def sim(T=None, F='NONE', fill='OPT', rest=None):
    """returns (mid return %, market flag, triggered, filled_at_limit). T = stop-limit trigger (% below entry); rest = resting MARKET stop % (reference)."""
    ret = np.full(N, np.nan); mk = np.zeros(N, bool); trig = np.zeros(N, bool); lfill = np.zeros(N, bool); done = ~has.copy()
    tj = np.full(N, -1); tgt = e0 * (1 + TGT / 100)
    lim = e0 * (1 - T / 100) if T is not None else None
    fb = {'F20': 0.8, 'F30': 0.7}.get(F)
    def close(m, px, market, lim_fill=False):
        ret[m] = (px[m] / e0[m] - 1) * 100; mk[m] = market; lfill[m] = lim_fill; done[m] = True
    last = nval - 1
    for j in range(int(last.max()) + 1):
        a = ~done & valid[:, j]
        if not a.any(): continue
        o, h, l, c = O[:, j], H[:, j], Lo[:, j], C[:, j]; op = e0 if j == 0 else o
        m = a & TIME[:, j] & (j > 0); close(m, o, True); a &= ~m
        if rest is not None:
            lv = e0 * (1 - rest / 100); m = a & (l <= lv); close(m, np.minimum(op, lv), True); a &= ~m
            m = a & (h > tgt); close(m, tgt, False); a &= ~m
        else:
            # live limit from an earlier trigger bar
            old = a & trig & (tj < j)
            if F == 'C1':
                m = old & (j == tj + 1) & (o >= lim); close(m, o, False, True); a &= ~m
                m = old & (j == tj + 1) & ~done; close(m, o, True); a &= ~m; old &= ~m
            m = old & a & (h >= lim); close(m, np.maximum(o, lim), False, True); a &= ~m
            if fb is not None:
                lv = e0 * fb; m = old & a & (l <= lv); close(m, np.minimum(o, lv), True); a &= ~m
            # new trigger on this bar
            new = a & ~trig & (l <= lim)
            trig |= new; tj[new] = j
            if fill == 'OPT':
                m = new & (op > lim); close(m, lim, False, True)
                m = new & ~done & (h >= lim); close(m, lim, False, True)
            a &= ~done
            if fb is not None:
                lv = e0 * fb; m = new & a & (l <= lv); close(m, np.minimum(op, lv), True); a &= ~m
            m = a & ~trig & (h > tgt); close(m, tgt, False); a &= ~m
        m = a & ~done & (j == last); close(m, c, True)
    return ret, mk, trig, lfill

di = pd.factorize(dates)[0]; ND = di.max() + 1; SD = di * 2 + (sg > 0)
def sflip(dd, nf=4000):
    dd = np.asarray(dd, float); dd = dd[~np.isnan(dd)]
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(nf, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / (nf + 1)
def vs_ctrl(r, mS, mR):
    r0 = np.nan_to_num(r)
    cs = np.bincount(SD, weights=r0 * mR, minlength=ND * 2); cn = np.bincount(SD, weights=mR.astype(float), minlength=ND * 2)
    vs = np.bincount(SD, weights=r0 * mS, minlength=ND * 2); vn = np.bincount(SD, weights=mS.astype(float), minlength=ND * 2)
    ok = (vn > 0) & (cn > 0); diff = np.zeros(ND * 2); diff[ok] = (vs[ok] / vn[ok] - cs[ok] / cn[ok]) * vn[ok]
    dsum = diff.reshape(-1, 2).sum(1); dn = (vn * ok).reshape(-1, 2).sum(1); dd = dsum[dn > 0] / dn[dn > 0]
    return (dd.mean() if len(dd) else np.nan), sflip(dd)

rows = []
def stats(tag, prof, ret, mk, trig, lfill):
    P = PROF == prof; ok = ~np.isnan(ret)
    costs = {'M5': ret - 2.5 * mk, 'M10': ret - 5.0 * mk, 'X5': ret - 2.5 * mk - 2.5}
    r = dict(tag, profile=prof)
    for cn_, rr in costs.items():
        for part, pm in [('all', np.ones(N, bool)), ('fit', fit), ('chk', ~fit)]:
            mS = ok & isS & P & pm; mR = ok & isR & P & pm; x = rr[mS]
            r[f'{cn_}_avg_{part}'] = x.mean() if len(x) else np.nan; r[f'{cn_}_ctrl_{part}'] = rr[mR].mean() if mR.any() else np.nan
            if cn_ == 'M5':
                r[f'n_{part}'] = int(mS.sum()); r[f'days_{part}'] = len(set(dates[mS]))
                r[f'win_{part}'] = 100 * (x > 0).mean() if len(x) else np.nan
                r[f'avgwin_{part}'] = x[x > 0].mean() if (x > 0).any() else np.nan; r[f'avgloss_{part}'] = x[x <= 0].mean() if (x <= 0).any() else np.nan
            if part == 'chk':
                r[f'{cn_}_vs_ctrl_chk'], r[f'{cn_}_p_ctrl_chk'] = vs_ctrl(rr, mS, mR)
                r[f'{cn_}_p_profit_chk'] = sflip(pd.Series(x).groupby(dates[mS]).mean().values) if len(x) else np.nan
        if cn_ == 'M5':
            for y in ['2024', '2025', '2026']:
                mS = ok & isS & P & (pd.Series(dates).str[:4].values == y); r[f'M5_avg_{y}'] = rr[mS].mean() if mS.any() else np.nan
    mS = ok & isS & P
    r['trig_pct'] = 100 * trig[mS].mean(); r['limit_filled_pct_of_trig'] = 100 * lfill[mS & trig].mean() if (mS & trig).any() else np.nan
    nf = mS & trig & ~lfill; r['unfilled_pct_of_trig'] = 100 * nf.sum() / max((mS & trig).sum(), 1)
    r['unfilled_avg_M5'] = costs['M5'][nf].mean() if nf.any() else np.nan
    r['limitfill_avg_M5'] = costs['M5'][mS & lfill].mean() if (mS & lfill).any() else np.nan
    rows.append(r)

for rest in [20, 12]:
    out = sim(rest=rest)
    for p in ['A', 'B']: stats(dict(kind='reference', rule=f'resting market stop S{rest}', T=np.nan, F='', fill=''), p, *out)
for T, F, fl in itertools.product([8, 10, 12, 15], ['F20', 'F30', 'C1', 'NONE'], ['OPT', 'CONS']):
    out = sim(T=T, F=F, fill=fl)
    for p in ['A', 'B']: stats(dict(kind='primary', rule=f'stop-limit T{T} {F} {fl}', T=T, F=F, fill=fl), p, *out)
    print(T, F, fl, flush=True)
R = pd.DataFrame(rows)
pr = R.kind == 'primary'
p = R.loc[pr, ['M5_p_ctrl_chk']].values.ravel(); m = len(p); o = np.argsort(p); q = np.empty(m)
q[o] = np.minimum.accumulate((p[o] * m / np.arange(1, m + 1))[::-1])[::-1]; R.loc[pr, 'bh_q'] = np.minimum(q, 1)
R['pass'] = pr & (R.M5_avg_fit > 0) & (R.M5_avg_chk > 0) & (R.M10_avg_fit > 0) & (R.M10_avg_chk > 0) & (R.n_chk >= 100) & (R.days_chk >= 30) & (R.M5_vs_ctrl_chk > 0) & (R.bh_q < 0.10)
R.to_csv(OUT, index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 200)
print(R[['rule', 'profile', 'n_chk', 'win_all', 'avgwin_all', 'avgloss_all', 'M5_avg_all', 'M5_avg_fit', 'M5_avg_chk', 'M10_avg_chk', 'X5_avg_chk', 'M5_ctrl_chk', 'M5_vs_ctrl_chk', 'bh_q',
         'trig_pct', 'limit_filled_pct_of_trig', 'unfilled_avg_M5', 'limitfill_avg_M5', 'M5_avg_2024', 'M5_avg_2025', 'M5_avg_2026', 'pass']].round(1).to_string())
