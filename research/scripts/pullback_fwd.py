"""FORWARD H16 PULLBACK LIMIT (pre-registered 2026-11-30 PT, LEDGER 'FORWARD H16 ... and H17'; written 2026-12-01 from that frozen text, before any day was scored).
SHARES on Schwab 5-min stock bars (regular session), Drive screener_results/bars_5min_schwab/schwab5_YYYY-MM.csv.gz + schwab_daily.csv.gz (user's Colab pull).
Days are scored once their 5-min bars exist; PENDING until then. 49 live tickers (universe.txt).
- Picks = the H13 picks (checklist_v2_fwd.py rule 'H13 v2 (15m squeeze), >=4 of 5', top 5 at 07:00 PT; CALL = long, PUT = short). Qualifying days 2026-12-01 onward.
- Level = session VWAP of the 5-min bars 06:30-07:00 PT ((H+L+C)/3 x volume), at the close of the bar ending 07:00 PT. If that close is already on the wrong side of the
  level (long: close < level; short: close > level) -> no order. Otherwise a resting limit at the level, live for bars ending 07:05-09:30 PT; filled when a bar's
  low <= level (long) / high >= level (short), at the level.
- Stop = 0.25 x ATR14 % beyond the fill; target = 2R (0.50 x ATR14 %) in the trade direction; otherwise flat at the close of the 5-min bar ending 12:45 PT.
  ATR14 % and prior-day values from Schwab daily bars, known before the day (last daily row = the previous trading day, else PENDING).
- Intrabar (conservative, frozen): limit / target fill at their price; a stop fills at the stop, or at the bar open if the bar opens beyond it; stop and target
  inside one bar -> stop; if the fill bar itself reaches the stop -> stopped in that bar (the target is not credited in the fill bar: order unknown -> conservative).
- Cost 0.05 % round trip per filled trade (0.10 % stress). Reported per filled trade and per pick (unfilled = 0).
- Control: for every pick one random OTHER ticker of the 49 (with bars that day), same day, same side, same mechanics on its own bars (seed fixed per date / ticker / side).
- Decision ONCE at 60 qualifying days AND >= 100 filled trades: PASS = avg net per filled trade > 0 AND beats the control (per-day mean difference, one-sided day-clustered
  sign-flip, 10,000 flips) with p < 0.05 after Benjamini-Hochberg over {H15, H16, H17}. 'Too early, no conclusion' until then.
Usage: python -I pullback_fwd.py <repo_root> <schwab_dir> <checklist_v2_fwd.csv> <out_csv>      |   python -I pullback_fwd.py --selftest
Outputs <out_csv> (summary) and <out>_trades.csv. Read-only; never used for tuning."""
import sys, glob, zlib, numpy as np, pandas as pd
PT = 'America/Los_Angeles'; START = '2026-12-01'; COST, STRESS = 0.05, 0.10; SEED = 20261201


def load5(SD, univ):
    b = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{SD}/schwab5_*.csv.gz'))], ignore_index=True)
    b = b[b.ticker.isin(univ)].copy(); b['start'] = pd.to_datetime(b.timestamp, utc=True).dt.tz_convert(PT)
    m = b.start.dt.hour * 60 + b.start.dt.minute; b = b[(m >= 390) & (m < 780)].sort_values(['ticker', 'start']).drop_duplicates(['ticker', 'start'])
    b['end'] = b.start + pd.Timedelta(minutes=5); b['em'] = b.end.dt.hour * 60 + b.end.dt.minute; b['date'] = b.start.dt.strftime('%Y-%m-%d')
    return b.rename(columns={'open': 'Open', 'high': 'High', 'low': 'Low', 'close': 'Close', 'volume': 'Volume'})


def prior_daily(SD, univ, days5):
    """{(date, ticker): (atr_pct, pdh, pdl)} using only the previous trading day's daily row and the 14 before it."""
    d = pd.read_csv(f'{SD}/schwab_daily.csv.gz'); d = d[d.ticker.isin(univ)].sort_values(['ticker', 'date'])
    pc = d.groupby('ticker').close.shift(1); tr = pd.concat([d.high - d.low, (d.high - pc).abs(), (d.low - pc).abs()], axis=1).max(axis=1)
    d['atr'] = tr.groupby(d.ticker).transform(lambda s: s.rolling(14).mean()) / d.close * 100
    alld = sorted(set(days5) | set(d.date)); prev = {alld[i]: alld[i - 1] for i in range(1, len(alld))}
    idx = d.set_index(['date', 'ticker'])[['atr', 'high', 'low']]; out = {}
    for day in days5:
        p = prev.get(day)
        if p is None: continue
        for tk in univ:
            if (p, tk) in idx.index: r = idx.loc[(p, tk)]; out[(day, tk)] = (r.atr, r.high, r.low)
    return out


def walk(g, j0, side, stop, target, fill_bar=None):
    """Walk bars j0.. through the bar ending 12:45 PT. Returns (exit_px, reason, exit_end_hhmm)."""
    O, H, L, C, em = g.Open.values, g.High.values, g.Low.values, g.Close.values, g.em.values
    last = np.flatnonzero(em == 765); jl = last[0] if len(last) else len(g) - 1
    for j in range(j0, jl + 1):
        hs = L[j] <= stop if side > 0 else H[j] >= stop
        ht = (H[j] >= target if side > 0 else L[j] <= target) and j != fill_bar
        if hs:
            px = O[j] if (side > 0 and O[j] < stop) or (side < 0 and O[j] > stop) else stop
            if j == fill_bar: px = stop if (side > 0 and O[j] >= stop) or (side < 0 and O[j] <= stop) else O[j]
            return px, ('stop (fill bar)' if j == fill_bar else 'stop+target same bar -> stop' if ht else 'stop'), g.end.iloc[j].strftime('%H:%M')
        if ht: return target, 'target', g.end.iloc[j].strftime('%H:%M')
    return C[jl], ('12:45 close' if len(last) else 'half-day last bar'), g.end.iloc[jl].strftime('%H:%M')


def h16(g, side, atr):
    """One pick on one day. g = that ticker's 5-min bars that day (sorted). Returns dict."""
    em = g.em.values; i7 = np.flatnonzero(em == 420)
    if len(i7) == 0 or not np.isfinite(atr): return dict(status='pending (bars / ATR)')
    e = g.iloc[:i7[0] + 1]; tp = (e.High + e.Low + e.Close) / 3; lvl = float((tp * e.Volume).sum() / e.Volume.sum()); c0 = e.Close.iloc[-1]
    if (side > 0 and c0 < lvl) or (side < 0 and c0 > lvl): return dict(status='no order (wrong side at 07:00)', level=lvl, close_0700=c0)
    for j in range(i7[0] + 1, len(g)):
        if em[j] > 570: break
        if (side > 0 and g.Low.iloc[j] <= lvl) or (side < 0 and g.High.iloc[j] >= lvl):
            stop = lvl * (1 - side * 0.25 * atr / 100); tgt = lvl * (1 + side * 0.50 * atr / 100)
            px, why, t = walk(g, j, side, stop, tgt, fill_bar=j); ret = side * (px / lvl - 1) * 100
            return dict(status='filled', level=lvl, close_0700=c0, fill_pt=g.end.iloc[j].strftime('%H:%M'), stop=stop, target=tgt, exit=px, exit_pt=t, reason=why,
                        ret=ret, net=ret - COST, net_stress=ret - STRESS, R=ret / (0.25 * atr))
    return dict(status='unfilled', level=lvl, close_0700=c0)


def sf(x, n=10000, seed=1):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    if len(x) < 2: return np.nan
    r = np.random.default_rng(seed); s = r.choice([-1, 1], size=(n, len(x))); return float(((s * x).mean(1) >= x.mean()).mean())


def run(B5, DLY, picks):
    G = {k: g.reset_index(drop=True) for k, g in B5.groupby(['date', 'ticker'])}; days5 = set(B5.date); rows = []
    for _, p in picks.iterrows():
        side = 1 if p.side == 'CALL' else -1; base = dict(date=p.date, ticker=p.ticker, side=p.side)
        if p.date not in days5: rows.append({**base, 'status': 'pending (no Schwab 5-min bars yet)'}); continue
        if (p.date, p.ticker) not in G: rows.append({**base, 'status': 'pending (bars / ATR)'}); continue
        r = h16(G[(p.date, p.ticker)], side, DLY.get((p.date, p.ticker), (np.nan,))[0])
        others = sorted(t for (d, t) in G if d == p.date and t != p.ticker)
        rng = np.random.default_rng([SEED, zlib.crc32(f'H16|{p.date}|{p.ticker}|{p.side}'.encode())]); ct = others[rng.integers(len(others))]
        rc = h16(G[(p.date, ct)], side, DLY.get((p.date, ct), (np.nan,))[0])
        rows.append({**base, **r, 'ctrl_ticker': ct, 'ctrl_status': rc['status'], 'ctrl_net': rc.get('net', np.nan)})
    return pd.DataFrame(rows)


def summarize(T):
    if not len(T): return pd.DataFrame([dict(test='H16 pullback limit', status='too early, no conclusion', days=0, picks=0)])
    sc = T[~T.status.str.startswith('pending')]; f = sc[sc.status == 'filled']; days = sc.date.nunique()
    per_pick = sc.assign(pp=sc.net.where(sc.status == 'filled', 0.0) if 'net' in sc else 0.0, cp=sc.ctrl_net.fillna(0.0) if 'ctrl_net' in sc else 0.0)
    out = dict(test='H16 pullback limit', days=days, pending_days=T[T.status.str.startswith('pending')].date.nunique(), picks=len(sc), filled=len(f),
               fill_rate=100 * len(f) / len(sc) if len(sc) else np.nan, no_order=int(sc.status.str.startswith('no order').sum()))
    if len(f):
        dd = f.groupby('date').apply(lambda x: x.net.mean() - x.ctrl_net.fillna(0).mean(), include_groups=False)
        out.update(avg_net_filled=f.net.mean(), avg_net_stress=f.net_stress.mean(), avg_net_per_pick=per_pick.pp.mean(), win_pct=100 * (f.net > 0).mean(),
                   avg_R=f.R.mean(), ctrl_filled=int((sc.ctrl_status == 'filled').sum()), ctrl_avg_net_filled=sc.ctrl_net.mean(),
                   diff_per_day=dd.mean(), p_signflip=sf(dd.values), target_pct=100 * (f.reason == 'target').mean(), stop_pct=100 * f.reason.str.startswith('stop').mean())
    out['status'] = 'DECISION POINT' if days >= 60 and len(f) >= 100 else 'too early, no conclusion'
    return pd.DataFrame([out])


def selftest():
    def day(o, h, l, c, v=None, tk='AAA'):
        st = pd.date_range('2026-12-01 06:30', periods=len(c), freq='5min', tz=PT)
        g = pd.DataFrame(dict(start=st, end=st + pd.Timedelta(minutes=5), Open=o, High=h, Low=l, Close=c, Volume=v if v is not None else np.ones(len(c)), ticker=tk, date='2026-12-01'))
        g['em'] = g.end.dt.hour * 60 + g.end.dt.minute; return g
    n = 78; base = np.full(n, 101.0)
    def mk(path_after):   # first 6 bars 100 -> 101 (VWAP ~100.5, close 101 above it), then path
        c = np.r_[np.linspace(100, 101, 6), path_after(n - 6)]; return c
    atr = 2.0                                 # stop = 0.5 % beyond fill, target = +1 %
    # fill then target: drop to 100.4 at bar 7, rally to 102 later
    c = mk(lambda k: np.r_[100.6, np.linspace(100.6, 102, k - 1)]); g = day(c, c + 0.05, c - 0.25, c); r = h16(g, 1, atr)
    lvl = r['level']; assert r['status'] == 'filled' and r['reason'] == 'target' and abs(r['exit'] - lvl * 1.01) < 1e-9, r
    # no fill: price stays above level + 0.3 through 09:30
    c = mk(lambda k: np.full(k, 101.5)); g = day(c, c + 0.05, c - 0.05, c); assert h16(g, 1, atr)['status'] == 'unfilled'
    # wrong side at 07:00 -> no order
    c = np.r_[np.linspace(101, 100, 6), np.full(n - 6, 100.0)]; g = day(c, c + 0.05, c - 0.05, c); assert h16(g, 1, atr)['status'].startswith('no order')
    # stop in the fill bar (bar's low far below)
    c = mk(lambda k: np.full(k, 100.0)); l = c - 0.05; l[6] = 99.0; g = day(c, c + 0.05, l, c); r = h16(g, 1, atr)
    assert r['reason'] == 'stop (fill bar)' and abs(r['exit'] - r['stop']) < 1e-9 and r['R'] < -0.99, r
    # stop + target in one later bar -> stop
    c = mk(lambda k: np.full(k, 100.45)); h = c + 0.02; l = c - 0.02; l[6] = 100.40; h[10] = 105; l[10] = 99.0; g = day(c, h, l, c); r = h16(g, 1, atr)
    assert r['status'] == 'filled' and r['reason'] == 'stop+target same bar -> stop', r
    # gap through stop: a later bar opens below the stop -> exit at that open
    o = c.copy(); h = c + 0.02; l = c - 0.02; l[6] = 100.40; o[12] = 99.0; l[12] = 98.9; g = day(o, h, l, c); r = h16(g, 1, atr)
    assert r['reason'] == 'stop' and abs(r['exit'] - 99.0) < 1e-9, r
    # 12:45 exit: fill, then drift without stop / target
    c = mk(lambda k: np.full(k, 100.6)); l = c - 0.02; l[6] = 100.45; g = day(c, c + 0.02, l, c); r = h16(g, 1, atr)
    assert r['reason'] == '12:45 close' and r['exit_pt'] == '12:45' and abs(r['exit'] - c[g.em.values == 765][0]) < 1e-9, r
    # short mirror: fill then stop
    c = np.r_[np.linspace(101, 100, 6), 100.4, np.full(n - 7, 101.5)]; g = day(c, c + 0.3, c - 0.05, c); r = h16(g, -1, atr)
    assert r['status'] == 'filled' and r['reason'].startswith('stop') and r['ret'] < 0, r
    print('pullback_fwd selftest OK')


if __name__ == '__main__':
    if sys.argv[1] == '--selftest': selftest(); sys.exit()
    REPO, SD, CK, OUT = sys.argv[1:5]
    univ = [l.strip() for l in open(f'{REPO}/universe.txt') if l.strip() and not l.startswith('#')]
    B5 = load5(SD, univ); DLY = prior_daily(SD, univ, sorted(set(B5.date)))
    ck = pd.read_csv(CK); P = ck[(ck.date >= START) & ck.rule.str.startswith('H13 ')]
    T = run(B5, DLY, P); T.to_csv(OUT.replace('.csv', '_trades.csv'), index=False)
    S = summarize(T); S.to_csv(OUT, index=False); print(S.T.to_string())
