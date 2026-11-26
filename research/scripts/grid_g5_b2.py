"""Stage B2 (pre-registered 2026-11-25 PT, Amendment 2): vendor cross-check, Schwab 5-min bars vs the older Alpaca/SIP stock5 bars on overlapping days.
Data check only (not a strategy test). On each data set separately: v2 checklist (>= 4 of 5, 5-min step 6) top 5 at the 07:00 PT bar (15m / 1H built from the 5-min bars,
closed bars only, gap_atr <= 1, opp ranking), and the frozen P1 outcome (+/-1.5 % within 48 five-min bars, same session, right-first / wrong-first / neither) from the
signal bar close. PASS = P1 outcomes agree on >= 95 % of the union of both pick lists (same ticker / day / side scored on each vendor's bars). Pick overlap is reported.
Usage: python -I grid_g5_b2.py <schwab5_dir> <old_stock5_dir> <universe_g5.csv> <repo_root> <out_csv>"""
import sys, glob, numpy as np, pandas as pd
S5, OLD, UNI, REPO, OUT = sys.argv[1:6]
sys.path.insert(0, REPO)
import tester.core as core
def fast_wma(s, n):
    n = int(n); w = np.arange(1, n + 1, dtype=float); v = s.values.astype(float); out = np.full(len(v), np.nan)
    if len(v) >= n: out[n - 1:] = np.convolve(v, w[::-1], mode='valid') / w.sum()
    return pd.Series(out, index=s.index)
core.wma = fast_wma
NY = 'America/New_York'; FAR = pd.Timestamp('2030-01-01', tz=NY); D0, D1 = '2026-03-24', '2026-11-18'
CORE = set(pd.read_csv(UNI).query("group == 'core49'").ticker)
agg = {'Open': 'first', 'High': 'max', 'Low': 'min', 'Close': 'last', 'Volume': 'sum'}
def run(pat):
    st = pd.concat([pd.read_csv(f, compression='gzip', usecols=['timestamp', 'ticker', 'open', 'high', 'low', 'close', 'volume']) for f in sorted(glob.glob(pat))], ignore_index=True)
    st = st[st.ticker.isin(CORE)]; st['ts'] = pd.to_datetime(st.timestamp, utc=True).dt.tz_convert(NY)
    st = st.sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts']); m = st.ts.dt.hour * 60 + st.ts.dt.minute; st = st[(m >= 570) & (m < 960)]
    st = st[st.ts.dt.date.astype(str) >= '2026-03-10']
    rows, P1 = [], {}
    for tk, g in st.groupby('ticker'):
        d5 = g.set_index('ts')[['open', 'high', 'low', 'close', 'volume']].rename(columns=str.capitalize)
        d15 = d5.resample('15min').agg(agg).dropna(subset=['Close']); d15 = d15[d15.index.hour * 60 + d15.index.minute >= 570]
        day, atr_s, sma_s = core.daily_from_15m(d15)
        a = core.build_tf(d15, 15, FAR); b = core.build_tf(core.to_1h(d15), 60, FAR); a5 = core.build_tf(d5, 5, FAR)
        if a is None or b is None or a5 is None: continue
        b = b[['end', 'pxv', 'mcol']].rename(columns={'pxv': 'pxv_1h', 'mcol': 'mcol_1h'})
        x = pd.merge_asof(a.sort_values('end'), b.sort_values('end'), on='end', direction='backward')
        x = pd.merge_asof(x, a5[['end', 'sq', 'fired', 'tight']].rename(columns={'sq': 'sq5', 'fired': 'fired5', 'tight': 'tight5'}), on='end', direction='backward')
        x['ticker'] = tk; x['date'] = x.end.dt.date.astype(str); gg = x.groupby('date')
        x['prev_close'] = x.date.map(gg.close.last().shift(1)); dn = pd.Series(atr_s.values, index=atr_s.index.date.astype(str)); x['atr'] = x.date.map(dn)
        x['sma20'] = x.date.map(pd.Series(sma_s.values, index=sma_s.index.date.astype(str)))
        x['gap_atr'] = ((gg.open.transform('first') / x.prev_close - 1) * 100).abs() / x.atr; x['mins'] = x.end.dt.hour * 60 + x.end.dt.minute
        rows.append(x[(x.mins == 600) & (x.date >= D0) & (x.date <= D1)])
        H, L, C = d5.High.values, d5.Low.values, d5.Close.values; dd = d5.index.date.astype(str); e5 = (d5.index + pd.Timedelta(minutes=5))
        for i in np.where((e5.hour * 60 + e5.minute == 600) & (dd >= D0) & (dd <= D1))[0]:
            j = np.arange(i + 1, min(i + 49, len(C))); j = j[dd[j] == dd[i]]
            for sg, nm in [(1, 'CALL'), (-1, 'PUT')]:
                f = (H[j] >= C[i] * 1.015) if sg > 0 else (L[j] <= C[i] * 0.985); w_ = (L[j] <= C[i] * 0.985) if sg > 0 else (H[j] >= C[i] * 1.015)
                jf = j[f][0] if f.any() else 9999; jw = j[w_][0] if w_.any() else 9999
                P1[(tk, dd[i], nm)] = 'right' if jf < jw else ('wrong' if jw < jf else 'neither')
    X = pd.concat(rows, ignore_index=True)
    fr = (X.sq5.isin(['orange', 'red']) | ((X.fired5 <= 4) & (X.tight5 >= 4))).astype(int)
    c = X.pxv_1h.isin(['above', 'inside']).astype(int) + (X.mcol_1h == 'yellow').astype(int) + (X.rib == 'lime').astype(int) + (X.mcol == 'aqua').astype(int) + fr
    p = X.pxv_1h.isin(['below', 'inside']).astype(int) + (X.mcol_1h == 'blue').astype(int) + (X.rib == 'red').astype(int) + (X.mcol == 'red').astype(int) + fr
    call, put = (c >= 4) & (c > p), (p >= 4) & (p > c); dirn = np.where(call, 1, -1); chk = np.where(call, c, p)
    comp = X.sq.map({'orange': 25, 'red': 20, 'black': 10}).fillna(0).values; real = X.fired.notna() & (X.tight >= 4)
    firep = np.where(~real, 0, np.where(X.fired <= 2, 25, np.where(X.fired <= 4, 20, np.where(X.fired <= 8, 10, 0))))
    e = dirn * (X.close / X.sma20 - 1) * 100; ext = np.where(e.isna(), 0, np.where(e <= X.atr, 15, np.where(e <= 2 * X.atr, 8, 0)))
    mv = X.mcol.values == np.where(dirn == 1, 'aqua', 'red'); rk = X.groupby('date').atr.rank(pct=True).fillna(0.5).values
    X['opp'] = np.column_stack([chk / 5, np.maximum(comp, firep) / 25, mv.astype(float), ext / 15, rk]) @ core.CUR_W
    X['side'] = np.where(call, 'CALL', np.where(put, 'PUT', None))
    Y = X[X.side.notna() & (X.gap_atr <= 1.0)].sort_values(['date', 'opp'], ascending=[True, False]).groupby('date').head(5)
    return Y[['date', 'ticker', 'side', 'opp']], P1
A, PA = run(f'{S5}/schwab5_*.csv.gz'); B, PB = run(f'{OLD}/stock5_*.csv.gz')
ka = set(zip(A.ticker, A.date, A.side)); kb = set(zip(B.ticker, B.date, B.side)); U = sorted(ka | kb)
agree = [PA.get(k) == PB.get(k) for k in U if k in PA and k in PB]
R = pd.DataFrame([dict(days=len(set(A.date) | set(B.date)), picks_schwab=len(ka), picks_old=len(kb), picks_both=len(ka & kb), pick_overlap_pct=100 * len(ka & kb) / max(1, len(U)),
                       union_scored=len(agree), P1_agreement_pct=100 * np.mean(agree) if agree else np.nan,
                       P1_agreement_common_picks_pct=100 * np.mean([PA.get(k) == PB.get(k) for k in ka & kb if k in PA and k in PB]) if ka & kb else np.nan)])
R['PASS'] = R.P1_agreement_pct >= 95; R.to_csv(OUT, index=False); print(R.T.to_string())
