"""Forward test of the user's checklist v2 (H13) and v2 with step 3 doubled (H14), from the repo's live 15-min bars (data/bars).
Frozen 2026-11-23 PT. Qualifying days: 2026-11-23 onward. Step 6 uses the 15-MIN squeeze here (data/bars has no 5-min bars); the exact v2 (5-min squeeze)
is scored separately when new 5-min stock bars exist (pass a bars_5min dir as the 4th argument).
Usage: python -I checklist_v2_fwd.py <repo_root> <data_dir with bars/> <out_csv> [bars_5min_dir]"""
import sys, glob, numpy as np, pandas as pd
REPO, D, OUT = sys.argv[1:4]; B5 = sys.argv[4] if len(sys.argv) > 4 else None
sys.path.insert(0, REPO)
import tester.core as core
NY = 'America/New_York'; START = '2026-11-23'; FAR = pd.Timestamp('2030-01-01', tz=NY); rng = np.random.default_rng(1124)
SEC = pd.read_csv(f'{REPO}/data/sectors.csv').set_index('ticker').sector.to_dict()
rb = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/bars/*.csv.gz'))], ignore_index=True)
rb['ts'] = pd.to_datetime(rb.time, utc=True).dt.tz_convert(NY); rb = rb.sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts'])
five = {}
if B5:
    s5 = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/stock5_*.csv.gz'))], ignore_index=True)
    s5['ts'] = pd.to_datetime(s5.timestamp, utc=True).dt.tz_convert(NY); s5 = s5.sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts'])
    five = {tk: g.set_index('ts')[['open', 'high', 'low', 'close', 'volume']].rename(columns=str.capitalize) for tk, g in s5.groupby('ticker')}
fr_, PB = [], []
for tk, g in rb.groupby('ticker'):
    d = g.set_index('ts')[['Open', 'High', 'Low', 'Close', 'Volume']]; d = d[(d.index.hour * 60 + d.index.minute >= 570) & (d.index.hour * 60 + d.index.minute < 960)]
    day, atr_s, sma_s = core.daily_from_15m(d)
    a = core.build_tf(d, 15, FAR); b = core.build_tf(core.to_1h(d), 60, FAR)
    if a is None or b is None: continue
    b = b[['end', 'rib', 'pxv', 'mom', 'mcol']].rename(columns={'rib': 'rib_1h', 'pxv': 'pxv_1h', 'mom': 'mom_1h', 'mcol': 'mcol_1h'})
    x = pd.merge_asof(a.sort_values('end'), b.sort_values('end'), on='end', direction='backward')
    if tk in five:
        a5 = core.build_tf(five[tk], 5, FAR)
        if a5 is not None:
            x = pd.merge_asof(x, a5[['end', 'sq', 'fired', 'tight']].rename(columns={'sq': 'sq5', 'fired': 'fired5', 'tight': 'tight5'}), on='end', direction='backward', tolerance=pd.Timedelta(minutes=10))  # 2026-11-27: no stale 5-min state from an earlier day (export gaps -> H13b pending)
    x['ticker'] = tk; x['date'] = x.end.dt.normalize(); gg = x.groupby('date')
    x['prev_close'] = x.date.map(gg.close.last().shift(1)); x['atr'] = x.date.map(atr_s); x['sma20'] = x.date.map(sma_s)
    x['gap_atr'] = ((gg.open.transform('first') / x.prev_close - 1) * 100).abs() / x.atr; x['mins'] = x.end.dt.hour * 60 + x.end.dt.minute
    fr_.append(x)
    # frozen P1 (+/-1.5 % within 16 fifteen-min bars, same session) and P2 (+/-2 % through the next day's close), from the signal bar's close
    H, L, C = d.High.values, d.Low.values, d.Close.values; n = len(C); di = pd.factorize(d.index.date)[0]; nd = di.max() + 1
    last = pd.Series(np.arange(n)).groupby(di).max().values; lim2 = np.where(di + 1 < nd, last[np.minimum(di + 1, nd - 1)], -1)
    ends = d.index + pd.Timedelta(minutes=15)
    for sgn, nm in [(1, 'CALL'), (-1, 'PUT')]:
        jf1 = np.full(n, 9999); ja1 = jf1.copy(); jf2 = jf1.copy(); ja2 = jf1.copy()
        for k in range(1, 60):
            idx = np.minimum(np.arange(n) + k, n - 1); ok = (np.arange(n) + k) < n
            same = ok & (di[idx] == di) & (k <= 16); in2 = ok & (idx <= lim2) & (lim2 >= 0)
            u1 = H[idx] >= C * 1.015; d1 = L[idx] <= C * 0.985; u2 = H[idx] >= C * 1.02; d2 = L[idx] <= C * 0.98
            f1, a1 = (u1, d1) if sgn > 0 else (d1, u1); f2, a2 = (u2, d2) if sgn > 0 else (d2, u2)
            jf1 = np.where(same & f1 & (jf1 == 9999), k, jf1); ja1 = np.where(same & a1 & (ja1 == 9999), k, ja1)
            jf2 = np.where(in2 & f2 & (jf2 == 9999), k, jf2); ja2 = np.where(in2 & a2 & (ja2 == 9999), k, ja2)
        done1 = (jf1 < 9999) | (ja1 < 9999) | (last[di] - np.arange(n) >= 16)       # P1 window complete (or session over)
        PB.append(pd.DataFrame({'ticker': tk, 'end': ends, 'side': nm, 'R1': (jf1 < ja1).astype(float), 'W1': (ja1 < jf1).astype(float),
                                'P1': (jf1 < ja1).astype(float) - (ja1 < jf1).astype(float),
                                'P2': np.where(lim2 >= 0, (jf2 < ja2).astype(float) - (ja2 < jf2).astype(float), np.nan)}))
X = pd.concat(fr_, ignore_index=True); X = X[X.atr.notna() & X.sma20.notna()].copy()
PB = pd.concat(PB, ignore_index=True); PB['date'] = PB.end.dt.date.astype(str); PB['hour'] = PB.end.dt.hour
em = PB.end.dt.hour * 60 + PB.end.dt.minute; BASE = PB[(em >= 585) & (em <= 900)].groupby(['date', 'side', 'hour'])[['P1', 'P2']].mean()
fire = lambda sq, fired, tight: (sq.isin(['orange', 'red']) | ((fired <= 4) & (tight >= 4))).astype(int)
FR = {'15m': fire(X.sq, X.fired, X.tight)}
if 'sq5' in X: FR['5m'] = fire(X.sq5, X.fired5, X.tight5).where(X.sq5.notna())
k = {'c2': X.pxv_1h.isin(['above', 'inside']), 'p2': X.pxv_1h.isin(['below', 'inside']), 'c3': X.mcol_1h == 'yellow', 'p3': X.mcol_1h == 'blue',
     'c4': X.rib == 'lime', 'p4': X.rib == 'red', 'c5': X.mcol == 'aqua', 'p5': X.mcol == 'red'}
k = {a: b.astype(int) for a, b in k.items()}
RULES = {'H13 v2 (15m squeeze), >=4 of 5': ({'2': 1, '3': 1, '4': 1, '5': 1}, '15m', 4, 5),
         'H14 v2 step 3 x2 (15m squeeze), >=5 of 6': ({'2': 1, '3': 2, '4': 1, '5': 1}, '15m', 5, 6)}
if '5m' in FR: RULES['H13b v2 exact (5m squeeze), >=4 of 5'] = ({'2': 1, '3': 1, '4': 1, '5': 1}, '5m', 4, 5)
comp = X.sq.map({'orange': 25, 'red': 20, 'black': 10}).fillna(0).values; real = X.fired.notna() & (X.tight >= 4)
firep = np.where(~real, 0, np.where(X.fired <= 2, 25, np.where(X.fired <= 4, 20, np.where(X.fired <= 8, 10, 0))))
atr_rank = X.groupby('ticker').atr.median().rank(pct=True)
picks = []
for rn, (w, frk, thr, nck) in RULES.items():
    fr = FR[frk].fillna(0); c = sum(w[q] * k['c' + q] for q in w) + fr; p = sum(w[q] * k['p' + q] for q in w) + fr
    call, put = (c >= thr) & (c > p), (p >= thr) & (p > c)
    Y = X.assign(side=np.where(call, 'CALL', np.where(put, 'PUT', None)), chk=np.where(call, c, p)); dirn = np.where(call, 1, -1)
    e = dirn * (X.close / X.sma20 - 1) * 100; ext = np.where(e.isna(), 0, np.where(e <= X.atr, 15, np.where(e <= 2 * X.atr, 8, 0)))
    mv = X.mcol.values == np.where(dirn == 1, 'aqua', 'red')
    Y['opp'] = np.column_stack([Y.chk / nck, np.maximum(comp, firep) / 25, mv.astype(float), ext / 15, X.ticker.map(atr_rank).fillna(0.5).values]) @ core.CUR_W
    Y = Y[Y.side.notna() & (Y.gap_atr <= 1.0) & (Y.mins == 600) & (Y.end.dt.date.astype(str) >= START)]
    if frk == '5m': Y = Y[FR['5m'].loc[Y.index].notna()]
    for dte, gd in Y.sort_values(['chk', 'opp', 'ticker'], ascending=[False, False, True]).groupby('date'):
        cnt, n_ = {}, 0
        for idx, tk in zip(gd.index, gd.ticker):
            s_ = SEC.get(tk, tk); s_ = tk if (not isinstance(s_, str) or s_ in ('', 'Unknown')) else s_
            if cnt.get(s_, 0) >= 2: continue
            cnt[s_] = cnt.get(s_, 0) + 1; n_ += 1; picks.append(dict(rule=rn, ticker=tk, end=gd.end[idx], side=gd.side[idx], chk=gd.chk[idx]))
            if n_ == 5: break
P = pd.DataFrame(picks, columns=['rule', 'ticker', 'end', 'side', 'chk'])
if len(P):
    P = P.merge(PB, on=['ticker', 'end', 'side'], how='left').join(BASE, on=['date', 'side', 'hour'], rsuffix='_b')
    P['end_pt'] = P.end.dt.tz_convert('America/Los_Angeles').dt.strftime('%Y-%m-%d %H:%M PT')
P.drop(columns=['end'], errors='ignore').to_csv(OUT, index=False)
def wilson(k_, n_):
    if n_ == 0: return (np.nan, np.nan)
    z = 1.96; ph = k_ / n_; den = 1 + z * z / n_; c_ = (ph + z * z / (2 * n_)) / den; h = z * np.sqrt(ph * (1 - ph) / n_ + z * z / (4 * n_ * n_)) / den
    return (100 * (c_ - h), 100 * (c_ + h))
print('forward days', P.date.nunique() if len(P) else 0, 'since', START)
for rn in RULES:
    z = P[P.rule == rn] if len(P) else P
    if not len(z): print(rn, ': no picks yet'); continue
    n1 = int(z.R1.notna().sum()); r1 = z.R1.sum(); w1 = z.W1.sum(); lo, hi = wilson(r1, n1)
    e1 = ((z.P1 - z.P1_b) * 100).mean(); e2 = ((z.P2 - z.P2_b) * 100).mean(); n2 = int(z.P2.notna().sum())
    dd = ((z.P1 - z.P1_b) * 100).groupby(z.date).mean().dropna().values
    pv = np.nan if len(dd) < 5 else (1 + ((rng.choice([-1., 1.], size=(20000, len(dd))) * dd).mean(1) >= dd.mean()).sum()) / 20001
    print(f'{rn}: {z.date.nunique()} days, {len(z)} picks; P1 right {100 * r1 / max(n1, 1):.1f}% [{lo:.0f}-{hi:.0f}] / wrong {100 * w1 / max(n1, 1):.1f}%, '
          f'edge vs baseline {e1:+.1f} (p {pv:.2f}); P2 edge {e2:+.1f} (n {n2})')
