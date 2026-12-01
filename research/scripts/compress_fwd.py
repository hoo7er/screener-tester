"""FORWARD H17 COMPRESSION AT A LEVEL (pre-registered 2026-11-30 PT, LEDGER 'FORWARD H16 ... and H17'; written 2026-12-01 from that frozen text, before any day was scored).
SHARES on Schwab 5-min stock bars (Drive screener_results/bars_5min_schwab/schwab5_*.csv.gz), 1H = tester/core to_1h of Schwab 30-min bars (schwab30_*.csv.gz),
ATR14 % and prior-day high / low from schwab_daily.csv.gz (previous trading day's row, known before the day). Indicators = tester/core build_tf on CLOSED bars.
49 live tickers (universe.txt). Days are scored once their 5-min bars exist; PENDING until then. Qualifying days 2026-12-01 onward.
- Scan bars ending 07:00-11:00 PT. Setup at the close of bar t: 5-min squeeze ON (orange or red) for >= 4 consecutive closed bars (t-3..t);
  bias = sign of the last CLOSED 1H squeeze momentum (1H bar end <= bar t end; > 0 long, < 0 short, 0 / none = no setup);
  a level within 0.15 x ATR on the supporting side -- long: close - 0.15 x ATR <= L <= close; short: close <= L <= close + 0.15 x ATR
  (ATR = ATR14 % x close / 100); levels = prior-day high, prior-day low, opening-range (06:30-07:00 PT) high and low. If several levels qualify, the nearest.
- Entry = close of bar t. Stop = L -/+ 0.10 x ATR (beyond the level); R = |entry - stop|; target = entry +/- 2R; otherwise flat at the close of the bar ending 12:45 PT.
  First setup per ticker per day; at most 5 trades per day, first come first served (ties: smaller distance to the level, in ATR).
- Intrabar (conservative, frozen): target at its price; stop at the stop or at the bar open if the bar opens beyond it; stop and target in one bar -> stop.
- Cost 0.05 % round trip (0.10 % stress). Control: for every trade one random OTHER ticker of the 49 (bars that day), same day, same side, entry at the close of its bar
  with the same end time, R = the same multiple of its own ATR, same stop / target / 12:45 mechanics (seed fixed per date / ticker / bar).
- Decision ONCE at 60 qualifying days AND >= 100 filled trades: PASS = avg net per trade > 0 AND beats the control (per-day mean difference, one-sided day-clustered
  sign-flip, 10,000 flips) with p < 0.05 after BH over {H15, H16, H17}. 'Too early, no conclusion' until then.
Usage: python -I compress_fwd.py <repo_root> <schwab_dir> <out_csv>      |   python -I compress_fwd.py --selftest <repo_root>
Outputs <out_csv> (summary) and <out>_trades.csv. Read-only; never used for tuning."""
import sys, glob, zlib, numpy as np, pandas as pd
PT = 'America/Los_Angeles'; NY = 'America/New_York'; START = '2026-12-01'; COST, STRESS = 0.05, 0.10; SEED = 20261201


def load(SD, pat, univ):
    fs = sorted(glob.glob(f'{SD}/{pat}'))
    if not fs: return None
    b = pd.concat([pd.read_csv(f) for f in fs], ignore_index=True); b = b[b.ticker.isin(univ)].copy()
    b['start'] = pd.to_datetime(b.timestamp, utc=True).dt.tz_convert(PT); m = b.start.dt.hour * 60 + b.start.dt.minute
    b = b[(m >= 390) & (m < 780)].sort_values(['ticker', 'start']).drop_duplicates(['ticker', 'start'])
    return b.rename(columns={'open': 'Open', 'high': 'High', 'low': 'Low', 'close': 'Close', 'volume': 'Volume'})


def prior_daily(SD, univ, days5):
    d = pd.read_csv(f'{SD}/schwab_daily.csv.gz'); d = d[d.ticker.isin(univ)].sort_values(['ticker', 'date'])
    pc = d.groupby('ticker').close.shift(1); tr = pd.concat([d.high - d.low, (d.high - pc).abs(), (d.low - pc).abs()], axis=1).max(axis=1)
    d['atr'] = tr.groupby(d.ticker).transform(lambda s: s.rolling(14).mean()) / d.close * 100
    alld = sorted(set(days5) | set(d.date)); prev = {alld[i]: alld[i - 1] for i in range(1, len(alld))}
    idx = d.set_index(['date', 'ticker'])[['atr', 'high', 'low']]; out = {}
    for day in days5:
        p = prev.get(day)
        for tk in univ:
            if p is not None and (p, tk) in idx.index: r = idx.loc[(p, tk)]; out[(day, tk)] = (r.atr, r.high, r.low)
    return out


def features(core, b5, b30):
    """Per ticker: 5-min closed-bar table with sq run length and last closed 1H momentum."""
    FAR = pd.Timestamp('2030-01-01', tz=NY); out = {}
    for tk, g in b5.groupby('ticker'):
        d = g.set_index('start')[['Open', 'High', 'Low', 'Close', 'Volume']]; a = core.build_tf(d, 5, FAR)
        if a is None: continue
        on = a.sq.isin(['orange', 'red']).values; run = np.zeros(len(on), int); c = 0
        for i, x in enumerate(on): c = c + 1 if x else 0; run[i] = c
        a['sq_run'] = run
        h = b30[b30.ticker == tk] if b30 is not None else None
        if h is not None and len(h):
            hb = core.build_tf(core.to_1h(core.to_et(h.set_index('start')[['Open', 'High', 'Low', 'Close', 'Volume']])), 60, FAR)
            if hb is not None: a = pd.merge_asof(a.sort_values('end'), hb[['end', 'mom']].rename(columns={'mom': 'mom_1h'}).sort_values('end'), on='end', direction='backward')
        if 'mom_1h' not in a: a['mom_1h'] = np.nan
        a['end_pt'] = a.end.dt.tz_convert(PT); a['date'] = a.end_pt.dt.strftime('%Y-%m-%d'); a['em'] = a.end_pt.dt.hour * 60 + a.end_pt.dt.minute
        out[tk] = a
    return out


def setup(row, atr, pdh, pdl, orh, orl):
    """Rule check on one closed bar. Returns (side, level, dist_atr) or None."""
    if row.sq_run < 4 or not np.isfinite(row.mom_1h) or row.mom_1h == 0 or not np.isfinite(atr): return None
    side = 1 if row.mom_1h > 0 else -1; A = atr / 100 * row.close; best = None
    for L in (pdh, pdl, orh, orl):
        if not np.isfinite(L): continue
        ok = (row.close - 0.15 * A <= L <= row.close) if side > 0 else (row.close <= L <= row.close + 0.15 * A)
        if ok:
            dist = abs(row.close - L) / A
            if best is None or dist < best[2]: best = (side, L, dist)
    return best


def walk(a, j0, side, stop, target):
    O, H, L, C, em = a.open.values, a.high.values, a.low.values, a.close.values, a.em.values
    last = np.flatnonzero(em == 765); jl = last[0] if len(last) else len(a) - 1
    for j in range(j0, jl + 1):
        hs = L[j] <= stop if side > 0 else H[j] >= stop; ht = H[j] >= target if side > 0 else L[j] <= target
        if hs:
            px = O[j] if (side > 0 and O[j] < stop) or (side < 0 and O[j] > stop) else stop
            return px, 'stop+target same bar -> stop' if ht else 'stop', a.end_pt.iloc[j].strftime('%H:%M')
        if ht: return target, 'target', a.end_pt.iloc[j].strftime('%H:%M')
    return C[jl], ('12:45 close' if len(last) else 'half-day last bar'), a.end_pt.iloc[jl].strftime('%H:%M')


def trade(a, i, side, entry, R):
    stop, tgt = entry - side * R, entry + side * 2 * R; px, why, t = walk(a, i + 1, side, stop, tgt); ret = side * (px / entry - 1) * 100
    return dict(entry=entry, stop=stop, target=tgt, exit=px, exit_pt=t, reason=why, ret=ret, net=ret - COST, net_stress=ret - STRESS, R_mult=side * (px - entry) / R)


def day_trades(F, DLY, day):
    cands = []
    for tk, a in F.items():
        g = a[a.date == day].reset_index(drop=True)
        if not len(g): continue
        atr, pdh, pdl = DLY.get((day, tk), (np.nan, np.nan, np.nan)); orb = g[g.em <= 420]
        if not len(orb) or orb.em.max() != 420: continue
        orh, orl = orb.high.max(), orb.low.min()
        for i in np.flatnonzero((g.em >= 420).values & (g.em <= 660).values):
            s = setup(g.iloc[i], atr, pdh, pdl, orh, orl)
            if s: cands.append(dict(ticker=tk, i=i, em=g.em.iloc[i], side=s[0], level=s[1], dist_atr=s[2], atr=atr)); break
    cands = sorted(cands, key=lambda c: (c['em'], c['dist_atr']))[:5]; rows = []
    for c in cands:
        g = F[c['ticker']][F[c['ticker']].date == day].reset_index(drop=True); i = c['i']; entry = g.close.iloc[i]
        stop = c['level'] - c['side'] * 0.10 * c['atr'] / 100 * entry; R = abs(entry - stop); r = trade(g, i, c['side'], entry, R)
        others = sorted(t for t in F if t != c['ticker'] and (F[t].date == day).any())
        rng = np.random.default_rng([SEED, zlib.crc32(f'H17|{day}|{c["ticker"]}|{c["em"]}'.encode())]); ct = others[rng.integers(len(others))]
        gc = F[ct][F[ct].date == day].reset_index(drop=True); jc = np.flatnonzero(gc.em.values == c['em']); ca = DLY.get((day, ct), (np.nan,))[0]
        rc = trade(gc, jc[0], c['side'], gc.close.iloc[jc[0]], (R / entry) / (c['atr'] / 100) * (ca / 100) * gc.close.iloc[jc[0]]) if len(jc) and np.isfinite(ca) else {}
        rows.append(dict(date=day, ticker=c['ticker'], side='LONG' if c['side'] > 0 else 'SHORT', setup_pt=g.end_pt.iloc[i].strftime('%H:%M'), level=c['level'],
                         dist_atr=c['dist_atr'], atr_pct=c['atr'], **r, ctrl_ticker=ct, ctrl_net=rc.get('net', np.nan), ctrl_reason=rc.get('reason', 'no data')))
    return rows


def sf(x, n=10000, seed=1):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    if len(x) < 2: return np.nan
    r = np.random.default_rng(seed); s = r.choice([-1, 1], size=(n, len(x))); return float(((s * x).mean(1) >= x.mean()).mean())


def summarize(T, scored_days):
    out = dict(test='H17 compression at a level', days=len(scored_days), trades=len(T))
    if len(T):
        dd = T.groupby('date').apply(lambda x: x.net.mean() - x.ctrl_net.mean(), include_groups=False)
        out.update(avg_net=T.net.mean(), avg_net_stress=T.net_stress.mean(), win_pct=100 * (T.net > 0).mean(), avg_R=T.R_mult.mean(), ctrl_avg_net=T.ctrl_net.mean(),
                   diff_per_day=dd.mean(), p_signflip=sf(dd.values), target_pct=100 * (T.reason == 'target').mean(), stop_pct=100 * T.reason.str.startswith('stop').mean())
    out['status'] = 'DECISION POINT' if len(scored_days) >= 60 and len(T) >= 100 else 'too early, no conclusion'
    return pd.DataFrame([out])


def selftest(core):
    class Row:  # minimal bar row
        def __init__(s, close, sq_run, mom): s.close, s.sq_run, s.mom_1h = close, sq_run, mom
    # long: close 100, ATR 2 % -> A = 2, band [99.7, 100]; PDH 99.8 qualifies, ORH 100.5 does not
    s = setup(Row(100, 4, 1.0), 2.0, 99.8, 95, 100.5, 98); assert s[:2] == (1, 99.8) and abs(s[2] - 0.1) < 1e-9
    assert setup(Row(100, 3, 1.0), 2.0, 99.8, 95, 100.5, 98) is None                     # squeeze run 3 < 4
    assert setup(Row(100, 6, 0.0), 2.0, 99.8, 95, 100.5, 98) is None                     # no bias
    s = setup(Row(100, 5, -2.0), 2.0, 99.8, 95, 100.2, 98); assert s[0] == -1 and s[1] == 100.2   # short: band [100, 100.3]
    # mechanics on a planted day
    st = pd.date_range('2026-12-01 06:30', periods=78, freq='5min', tz=PT)
    def g_(o, h, l, c):
        a = pd.DataFrame(dict(end_pt=st + pd.Timedelta(minutes=5), open=o, high=h, low=l, close=c)); a['em'] = a.end_pt.dt.hour * 60 + a.end_pt.dt.minute; return a
    c = np.full(78, 100.0)
    a = g_(c, c + 0.1, c - 0.1, c); r = trade(a, 10, 1, 100.0, 0.5); assert r['reason'] == '12:45 close' and r['exit_pt'] == '12:45'
    h = c + 0.1; h[15] = 101.2; a = g_(c, h, c - 0.1, c); r = trade(a, 10, 1, 100.0, 0.5); assert r['reason'] == 'target' and abs(r['exit'] - 101) < 1e-9 and abs(r['R_mult'] - 2) < 1e-9
    l = c - 0.1; l[15] = 99.0; h = c + 0.1; h[15] = 101.5; a = g_(c, h, l, c); r = trade(a, 10, 1, 100.0, 0.5); assert r['reason'] == 'stop+target same bar -> stop' and abs(r['exit'] - 99.5) < 1e-9
    o = c.copy(); o[15] = 99.0; l = c - 0.1; l[15] = 98.9; a = g_(o, c + 0.1, l, c); r = trade(a, 10, 1, 100.0, 0.5); assert r['reason'] == 'stop' and abs(r['exit'] - 99.0) < 1e-9
    r = trade(g_(c, c + 0.1, c - 0.1, c), 10, -1, 100.0, 0.5); assert abs(r['net'] - (0 - 0.05)) < 1e-9
    # squeeze run on a real build_tf: flat-then-tight synthetic series produces orange/red runs (sanity that build_tf works on 5-min input)
    rs = np.random.default_rng(0); idx = pd.date_range('2026-11-02 14:30', periods=400, freq='5min', tz='UTC')
    px = 100 + np.cumsum(rs.normal(0, 0.3, 400)); px[300:] = px[299] + rs.normal(0, 0.01, 100)
    d = pd.DataFrame(dict(Open=px, High=px + 0.05, Low=px - 0.05, Close=px, Volume=1.0), index=idx)
    a = core.build_tf(d, 5, pd.Timestamp('2030-01-01', tz=NY)); assert a is not None and a.sq.iloc[-50:].isin(['orange', 'red']).sum() >= 4
    print('compress_fwd selftest OK')


if __name__ == '__main__':
    REPO = sys.argv[2] if sys.argv[1] == '--selftest' else sys.argv[1]
    sys.path.insert(0, REPO); import tester.core as core
    if sys.argv[1] == '--selftest': selftest(core); sys.exit()
    SD, OUT = sys.argv[2:4]
    univ = [l.strip() for l in open(f'{REPO}/universe.txt') if l.strip() and not l.startswith('#')]
    b5 = load(SD, 'schwab5_*.csv.gz', univ); b30 = load(SD, 'schwab30_*.csv.gz', univ)
    days5 = sorted(set(b5.start.dt.strftime('%Y-%m-%d'))); DLY = prior_daily(SD, univ, days5)
    F = features(core, b5, b30); qd = [d for d in days5 if d >= START]; rows = []
    for d in qd: rows += day_trades(F, DLY, d)
    T = pd.DataFrame(rows); T.to_csv(OUT.replace('.csv', '_trades.csv'), index=False)
    S = summarize(T, qd); S['newest_5min_day'] = days5[-1]; S.to_csv(OUT, index=False); print(S.T.to_string())
