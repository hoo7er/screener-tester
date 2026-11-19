"""V2 as a stock trade (pre-registered 2026-11-19 18:35 PT). Usage: python -I v2_stock.py <scratch_dir> <v2_triggers.csv> <out_dir>"""
import sys, pickle, numpy as np, pandas as pd
S, TRG, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(1835)
sb = pickle.load(open(f'{S}/big/stock.clean.pkl', 'rb'))['adj']
T = {}
for tk, s in sb.items():
    s = s.sort_index()[['Open', 'High', 'Low', 'Close', 'Volume']].copy(); s.index = s.index.tz_convert(NY)
    m = s.index.hour * 60 + s.index.minute; s = s[(m >= 570) & (m < 960)]
    d = np.array([str(x) for x in s.index.date]); mins = (s.index.hour * 60 + s.index.minute).values
    di = pd.factorize(d)[0]; H, L, C, V = s.High.values, s.Low.values, s.Close.values, s.Volume.values
    vw = pd.Series((H + L + C) / 3 * V).groupby(di).cumsum().values / np.maximum(pd.Series(V).groupby(di).cumsum().values, 1)
    last = pd.Series(np.arange(len(d))).groupby(di).transform('max').values
    dH = pd.Series(H).groupby(di).max(); dL = pd.Series(L).groupby(di).min(); dC = pd.Series(C).groupby(di).last()
    atr = ((dH - dL) / dC * 100).shift(1).rolling(14).mean().values
    endkey = {(d[i], mins[i] + 15): i for i in range(len(d))}
    T[tk] = dict(H=H, L=L, C=C, vw=vw, last=last, atr=atr[di], mins=mins, endkey=endkey)

def trade(t, j, sgn, mode):
    """signed % return from the close of bar j."""
    H, L, C = t['H'], t['L'], t['C']; e = C[j]; lt = t['last'][j]
    if mode == 'X1':
        up, dn, hz = e * 1.015, e * 0.985, min(j + 16, lt)
    elif mode == 'X2':
        a = t['atr'][j]
        if not np.isfinite(a): return np.nan
        up, dn = (e * (1 + a / 100), e * (1 - 0.5 * a / 100)) if sgn > 0 else (e * (1 + 0.5 * a / 100), e * (1 - a / 100)); hz = lt
    for k in range(j + 1, (hz if mode != 'X3' else lt) + 1):
        if mode == 'X3':
            if sgn * (C[k] - t['vw'][k]) < 0: return sgn * (C[k] / e - 1) * 100
            continue
        hit_stop = (L[k] <= dn) if sgn > 0 else (H[k] >= up)
        hit_tgt = (H[k] >= up) if sgn > 0 else (L[k] <= dn)
        if hit_stop: return sgn * (((dn if sgn > 0 else up)) / e - 1) * 100
        if hit_tgt: return sgn * (((up if sgn > 0 else dn)) / e - 1) * 100
    k = hz if mode == 'X1' else lt
    return sgn * (C[k] / e - 1) * 100

trg = pd.read_csv(TRG)
rows = []
for r in trg.itertuples():
    tm = pd.Timestamp(r.trigger_time_et); endm = tm.hour * 60 + tm.minute
    sgn = 1 if r.side == 'CALL' else -1
    for tk, t in T.items():                                              # trigger stock + baseline (all tickers same bar, same direction)
        j = t['endkey'].get((r.date, endm))
        if j is None: continue
        out = dict(date=r.date, trig_key=f'{r.date}|{r.ticker}|{r.side}|{endm}', ticker=tk, side=r.side, is_trigger=(tk == r.ticker))
        for mode in ['X1', 'X2', 'X3']: out[mode] = trade(t, j, sgn, mode)
        rows.append(out)
D = pd.DataFrame(rows)
def sflip(dd):
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(20000, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 20001
res = []
for mode in ['X1', 'X2', 'X3']:
    for sidef in [None, 'CALL', 'PUT']:
        tr = D[D.is_trigger & ((D.side == sidef) if sidef else True)]
        base = D[~D.is_trigger].groupby('trig_key')[mode].mean().rename('base')
        tr = tr.join(base, on='trig_key')
        r = dict(exit=mode, subset=sidef or 'all', primary=sidef is None)
        for part, pm in [('all', np.ones(len(tr), bool)), ('fit', (tr.date < CUT).values), ('chk', (tr.date >= CUT).values),
                         ('2024', (tr.date.str[:4] == '2024').values), ('2025', (tr.date.str[:4] == '2025').values), ('2026', (tr.date.str[:4] == '2026').values)]:
            x = tr[pm].dropna(subset=[mode])
            r[f'n_{part}'] = len(x); r[f'avg_gross_{part}'] = x[mode].mean(); r[f'avg_net10_{part}'] = (x[mode] - 0.10).mean(); r[f'avg_net05_{part}'] = (x[mode] - 0.05).mean()
            r[f'vs_base_{part}'] = (x[mode] - x.base).mean()
            if part in ('all', 'fit', 'chk'):
                r[f'days_{part}'] = x.date.nunique(); r[f'win_{part}'] = 100 * ((x[mode] - 0.10) > 0).mean()
                w = x[mode][(x[mode] - 0.10) > 0] - 0.10; l = x[mode][(x[mode] - 0.10) <= 0] - 0.10
                r[f'avgwin_{part}'] = w.mean(); r[f'avgloss_{part}'] = l.mean()
                r[f'p_{part}'] = sflip((x[mode] - 0.10).groupby(x.date).mean().values)
                r[f'p_vsbase_{part}'] = sflip((x[mode] - x.base).groupby(x.date).mean().dropna().values)
        res.append(r)
R = pd.DataFrame(res)
pm = R.primary.values; pv = R.loc[pm, 'p_chk'].fillna(1).values; o = np.argsort(pv); q = np.empty(len(pv))
q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; R.loc[pm, 'q_bh3'] = np.minimum(q, 1)
R['passes'] = pm & (R.avg_net10_fit > 0) & (R.avg_net10_chk > 0) & (R.n_chk >= 100) & (R.days_chk >= 30) & (R.q_bh3 < 0.10)
R.to_csv(f'{OUT}/v2_stock.csv', index=False)
pd.set_option('display.width', 260)
c = ['exit', 'subset', 'n_all', 'win_all', 'avgwin_all', 'avgloss_all', 'avg_gross_all', 'avg_net10_all', 'vs_base_all', 'p_vsbase_all',
     'n_fit', 'avg_net10_fit', 'n_chk', 'days_chk', 'avg_net10_chk', 'p_chk', 'q_bh3', 'passes', 'vs_base_chk', 'avg_net10_2024', 'avg_net10_2025', 'avg_net10_2026']
print(R[c].round(3).to_string(index=False))
