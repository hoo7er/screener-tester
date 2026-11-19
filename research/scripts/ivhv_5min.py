"""IV < HV rule on 5-min ATM option trades (pre-registered 2026-11-19 21:55 PT; derived from vwap_entry_5min.py). Usage: python -I ivhv_5min.py <scratch_dir> <bars_5min_dir> <out_dir>"""
import sys, glob, numpy as np, pandas as pd
S, B5, OUT = sys.argv[1:4]
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(2045); L_ = 700; SL = 2.5
K = ['date', 'ticker', 'side', 'decision_end']
t = pd.read_csv(f'{S}/big/cell37_scenario_trades.csv', usecols=K + ['profile', 'symbol'])
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv'); kk = list(map(tuple, t[K].values))
isS = np.array([x in set(map(tuple, e[~e.variant.str.contains('control|ctl')][K].values)) for x in kk])
isR = np.array([x in set(map(tuple, e[e.variant == 'control_random'][K].values)) for x in kk])
de = pd.to_datetime(t.decision_end, utc=True).dt.tz_convert(NY); N = len(t); sg = np.where(t.side == 'CALL', 1, -1)
iv = pd.read_csv(f'{S}/dl/multi_iv_features.csv', usecols=K + ['profile', 'iv', 'rv20'])
t = t.merge(iv, on=K + ['profile'], how='left'); ivlt = (t.iv < t.rv20).values; ivge = (t.iv >= t.rv20).values
print('IV<HV share', round(ivlt.mean() * 100, 1), '% ; IV>=HV', round(ivge.mean() * 100, 1), '%', flush=True)
ob = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/opt5_*.csv.gz'))], ignore_index=True)
ob['ts'] = pd.to_datetime(ob.timestamp, utc=True).dt.tz_convert(NY); ob = ob.sort_values(['symbol', 'ts']).drop_duplicates(['symbol', 'ts'])
by = {s_: g for s_, g in ob.groupby('symbol')}
O = np.full((N, L_), np.nan); H = O.copy(); Lo = O.copy(); C = O.copy(); TS = np.zeros((N, L_), 'datetime64[ns]'); TIME = np.zeros((N, L_), bool); SAME = TIME.copy()
for i in range(N):
    x = by.get(t.symbol.iat[i])
    if x is None: continue
    x = x[x.ts >= de.iat[i]]; mins = (x.ts.dt.hour * 60 + x.ts.dt.minute).values; x = x[(mins >= 570) & (mins < 960)]; mins = (x.ts.dt.hour * 60 + x.ts.dt.minute).values
    bd = np.busday_count(np.datetime64(de.iat[i].date()), x.ts.dt.date.values.astype('datetime64[D]')); cap = 2 if t.profile.iat[i] == 'A' else 7
    keep = (bd < cap) | ((bd == cap) & (mins <= 945)); x = x[keep]; bd = bd[keep]; mins = mins[keep]; n = min(len(x), L_)
    if n == 0: continue
    O[i, :n], H[i, :n], Lo[i, :n], C[i, :n] = x.open.values[:n], x.high.values[:n], x.low.values[:n], x.close.values[:n]
    TS[i, :n] = x.ts.dt.tz_convert('UTC').dt.tz_localize(None).values[:n]; TIME[i, :n] = (bd[:n] == cap) & (mins[:n] >= 945); SAME[i, :n] = (bd[:n] == 0) & (mins[:n] >= 945)
valid = ~np.isnan(O); nval = valid.sum(1); ar = np.arange(N)
def start_from(c, same_bar=False):
    s0 = np.full(N, -1)
    for i in range(N):
        if np.isnat(c[i]) or nval[i] == 0: continue
        k = 0 if same_bar else np.searchsorted(TS[i, :nval[i]], c[i])          # option bar starting at/after the confirming bar's close
        if k < nval[i]: s0[i] = k
    return s0
STARTS = {'E0': np.where(nval > 0, 0, -1)}
print({k: int((v >= 0).sum()) for k, v in STARTS.items()}, flush=True)
def sim5(start, T=None, S=None, act=None, tr=None, same_day=False):
    ok = start >= 0; s0 = np.where(ok, start, 0); e0 = O[ar, s0]
    acc = np.full(N, np.nan); done = ~ok | np.isnan(e0); peak = e0.copy(); ton = np.zeros(N, bool); last = nval - 1
    for j in range(L_):
        a = ~done & (j >= s0) & valid[:, j]
        if not a.any():
            if j > last.max(): break
            continue
        o, h, l, c = O[:, j], H[:, j], Lo[:, j], C[:, j]
        tx = a & (TIME[:, j] | (SAME[:, j] if same_day else False)) & (j > s0); acc[tx] = (o[tx] / e0[tx] - 1) * 100 - SL; done |= tx; a &= ~tx
        lvl = np.full(N, -np.inf)
        if S is not None: lvl = np.maximum(lvl, e0 * (1 - S / 100))
        if tr is not None: lvl = np.where(ton, np.maximum(lvl, peak * (1 - tr / 100)), lvl)
        sh = a & (l <= lvl); fill = np.minimum(np.where(j == s0, e0, o), lvl); acc[sh] = (fill[sh] / e0[sh] - 1) * 100 - SL; done |= sh; a &= ~sh
        if T is not None: th = a & (h >= e0 * (1 + (T + SL) / 100)); acc[th] = T; done |= th; a &= ~th
        peak = np.where(a, np.fmax(peak, h), peak)
        if act is not None: ton |= a & (h >= e0 * (1 + act / 100))
        eop = a & (j == last); acc[eop] = (c[eop] / e0[eop] - 1) * 100 - SL; done |= eop
    return acc
EX = {'T15/S18': dict(T=15, S=18), 'T13/S25': dict(T=13, S=25), 'T20/S18': dict(T=20, S=18), 'T10/S10': dict(T=10, S=10), 'trail a10/t15/S15': dict(act=10, tr=15, S=15),
      'noT/S25': dict(S=25), 'sameday/S15': dict(S=15, same_day=True)}
dates = t.date.values; di = pd.factorize(dates)[0]; nd = di.max() + 1; sd = di * 2 + (sg > 0); fit = dates < CUT
def sflip(dd):
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(20000, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 20001
rows = []
for en, s0 in STARTS.items():
  for exn, kw in EX.items():
    raw0 = sim5(s0, **kw)
    for grp, gm in [('all', np.ones(N, bool)), ('IV<HV', ivlt), ('IV>=HV', ivge)]:
        raw = np.where(gm, raw0, np.nan)
        for prof in ['A', 'B']:
            ok = ~np.isnan(raw) & (t.profile.values == prof); r10 = raw - 7.5
            r = dict(group=grp, exit=exn, profile=prof, primary=grp == 'IV<HV')
            for part, pm in [('all', np.ones(N, bool)), ('fit', fit), ('chk', ~fit), ('2024', pd.Series(dates).str[:4].values == '2024'),
                             ('2025', pd.Series(dates).str[:4].values == '2025'), ('2026', pd.Series(dates).str[:4].values == '2026')]:
                mS = ok & isS & pm; mR = ok & isR & pm
                r[f'n_{part}'] = int(mS.sum()); r[f'avg10_{part}'] = r10[mS].mean(); r[f'avg5_{part}'] = (raw[mS] - 2.5).mean(); r[f'ctrl10_{part}'] = r10[mR].mean()
                if part in ('all', 'fit', 'chk'):
                    r[f'days_{part}'] = len(set(dates[mS])); r[f'win_{part}'] = 100 * ((raw[mS] - 2.5) > 0).mean()
                    l5 = raw[mS] - 2.5; r[f'avgloss5_{part}'] = l5[l5 <= 0].mean(); r[f'avgwin5_{part}'] = l5[l5 > 0].mean()
                    r0 = np.nan_to_num(r10)
                    cs = np.bincount(sd, weights=r0 * mR, minlength=nd * 2); cn = np.bincount(sd, weights=mR.astype(float), minlength=nd * 2)
                    vs = np.bincount(sd, weights=r0 * mS, minlength=nd * 2); vn = np.bincount(sd, weights=mS.astype(float), minlength=nd * 2)
                    okc = (vn > 0) & (cn > 0); diff = np.zeros(nd * 2); diff[okc] = (vs[okc] / vn[okc] - cs[okc] / cn[okc]) * vn[okc]
                    dsum = diff.reshape(-1, 2).sum(1); dn = (vn * okc).reshape(-1, 2).sum(1); dd = dsum[dn > 0] / dn[dn > 0]
                    r[f'vs_ctrl_{part}'] = dd.mean() if len(dd) else np.nan; r[f'p_ctrl_{part}'] = sflip(dd)
                    r[f'p_profit_{part}'] = sflip(pd.Series(r10[mS]).groupby(dates[mS]).mean().values)
            rows.append(r)
R = pd.DataFrame(rows)
pm = R.primary.values; pv = np.maximum(R.loc[pm, 'p_profit_chk'].fillna(1).values, R.loc[pm, 'p_ctrl_chk'].fillna(1).values); o = np.argsort(pv); q = np.empty(len(pv))
q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; R.loc[pm, 'q_bh14'] = np.minimum(q, 1)
R['passes'] = pm & (R.avg10_fit > 0) & (R.avg10_chk > 0) & (R.n_chk >= 100) & (R.days_chk >= 30) & (R.vs_ctrl_chk > 0) & (R.q_bh14 < 0.10)
R.to_csv(f'{OUT}/ivhv_5min.csv', index=False)
pd.set_option('display.width', 250)
c = ['group', 'exit', 'profile', 'n_all', 'win_all', 'avgwin5_all', 'avgloss5_all', 'avg5_all', 'avg10_all', 'ctrl10_all', 'avg10_fit', 'avg10_chk', 'n_chk', 'vs_ctrl_chk', 'q_bh14', 'passes', 'avg10_2024', 'avg10_2025', 'avg10_2026']
print(R[c].round(1).to_string(index=False))
