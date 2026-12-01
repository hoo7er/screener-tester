"""FORWARD H18 (pre-registered 2026-11-30 PT, LEDGER 'FORWARD H18' = SW1 rule S6, 5-day hold; written 2026-12-01 from that frozen text, before any date was scored).
- Daily bars per ticker from the repo's forward 15-min bars (origin/main data/bars, regular session 06:30-13:00 PT): open = first bar open, high / low = max / min,
  close = last bar close (history from 2026-08-25 gives the SMA50). Split guard: a close-to-open or close-to-close move > 35 % = data break -> no signal for
  that ticker for 50 trading days (the break day included).
- Signal at day t's close (49 live tickers, not SPY / QQQ): RSI(2) (Wilder, exactly as swing_sw1.py: ewm alpha 1/2 of up / down closes) and SMA50 of closes.
  LONG if close > SMA50 and RSI(2) < 10; SHORT if close < SMA50 and RSI(2) > 90. No new trade for the same ticker / side while one is open
  (a signal on day s is skipped if an earlier trade of that ticker / side exits after s, or is still pending). Qualifying signal dates: 2026-12-01 onward.
- Entry = day t+1 open; exit = close of day t+5 (trading days). net = side x (exit / entry - 1) - 0.10 %;
  excess = side x (stock return - equal-weight return of the 49 over the same entry / exit window). Trades without day t+5 yet are PENDING.
- Decision ONCE at the later of 60 qualifying signal dates (trading days) and 100 closed trades (cap 120 trading days).
  PASS = mean net > 0 AND mean excess > 0 AND one-sided block sign-flip on per-signal-date mean excess (blocks of 5 trading days, 20,000 flips) p < 0.025
  AND long and short not both <= 0 in excess. 'Too early, no conclusion' until then.
Usage: python -I rsi2_fwd.py <data_dir with bars/> <universe.txt> <out_csv>      |   python -I rsi2_fwd.py --selftest
Outputs <out_csv> (summary) and <out>_trades.csv. Read-only; never used for tuning."""
import sys, glob, numpy as np, pandas as pd
PT = 'America/Los_Angeles'; START = '2026-12-01'; COST = 0.10


def daily_from_bars(D):
    b = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/bars/*.csv.gz'))], ignore_index=True)
    b['start'] = pd.to_datetime(b.time, utc=True).dt.tz_convert(PT); m = b.start.dt.hour * 60 + b.start.dt.minute
    b = b[(m >= 390) & (m < 780)].sort_values(['ticker', 'start']).drop_duplicates(['ticker', 'start']); b['date'] = b.start.dt.strftime('%Y-%m-%d')
    g = b.groupby(['date', 'ticker'])
    day = g.agg(Open=('Open', 'first'), High=('High', 'max'), Low=('Low', 'min'), Close=('Close', 'last')).reset_index()
    return day.pivot(index='date', columns='ticker', values='Open'), day.pivot(index='date', columns='ticker', values='Close')


def rsi2(C):
    dlt = C.diff(); up = dlt.clip(lower=0).ewm(alpha=1 / 2, adjust=False).mean(); dn = (-dlt.clip(upper=0)).ewm(alpha=1 / 2, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)


def signals(O, C):
    sma50 = C.rolling(50, min_periods=50).mean(); r = rsi2(C)
    brk = ((O / C.shift(1) - 1).abs() > 0.35) | ((C / C.shift(1) - 1).abs() > 0.35)
    blocked = brk.astype(float).rolling(50, min_periods=1).max().fillna(0).astype(bool)
    s = pd.DataFrame(np.where((C > sma50) & (r < 10), 1, np.where((C < sma50) & (r > 90), -1, 0)), index=C.index, columns=C.columns)
    return s.where(~blocked, 0), r, sma50


def trades(O, C, S, start=START):
    dates = list(C.index); rows = []; open_until = {}
    for i, t in enumerate(dates):
        if t < start: continue
        for tk in S.columns:
            sd = S.at[t, tk]
            if sd == 0 or not np.isfinite(C.at[t, tk]): continue
            key = (tk, sd); ou = open_until.get(key)
            if ou is not None and (ou == 'pending' or ou > t): continue
            if i + 5 >= len(dates):
                rows.append(dict(signal_date=t, ticker=tk, side=int(sd), status='pending')); open_until[key] = 'pending'; continue
            e, x = dates[i + 1], dates[i + 5]; en, ex = O.at[e, tk], C.at[x, tk]
            ew = (C.loc[x] / O.loc[e] - 1).dropna().mean() * 100; ret = (ex / en - 1) * 100
            rows.append(dict(signal_date=t, ticker=tk, side=int(sd), status='closed', entry_date=e, exit_date=x, entry=en, exit=ex,
                             ret=sd * ret, net=sd * ret - COST, excess=sd * (ret - ew))); open_until[key] = x
    return pd.DataFrame(rows, columns=['signal_date', 'ticker', 'side', 'status', 'entry_date', 'exit_date', 'entry', 'exit', 'ret', 'net', 'excess'])


def block_sf(x_by_date, all_dates, n=20000, seed=1):
    x = x_by_date.dropna()
    if len(x) < 2: return np.nan
    pos = {d: i for i, d in enumerate(all_dates)}; blk = np.array([pos[d] // 5 for d in x.index]); ub, inv = np.unique(blk, return_inverse=True)
    r = np.random.default_rng(seed); s = r.choice([-1, 1], size=(n, len(ub)))[:, inv]; v = x.values
    return float(((s * v).mean(1) >= v.mean()).mean())


def summarize(T, C):
    qd = [d for d in C.index if d >= START]; cl = T[T.status == 'closed']
    base = dict(qualifying_signal_dates=len(qd), signals=len(T), closed=len(cl), pending=int((T.status == 'pending').sum()))
    if len(cl):
        pdx = cl.groupby('signal_date').excess.mean()
        base.update(signal_dates_with_trades=cl.signal_date.nunique(), mean_net=cl.net.mean(), mean_excess=cl.excess.mean(), win_pct=100 * (cl.net > 0).mean(),
                    avg_win=cl[cl.net > 0].net.mean(), avg_loss=cl[cl.net <= 0].net.mean(), long_n=int((cl.side > 0).sum()), short_n=int((cl.side < 0).sum()),
                    long_excess=cl[cl.side > 0].excess.mean(), short_excess=cl[cl.side < 0].excess.mean(), p_block_signflip=block_sf(pdx, list(C.index)))
    base['status'] = 'DECISION POINT' if (len(qd) >= 60 and len(cl) >= 100) or len(qd) >= 120 else 'too early, no conclusion'
    return pd.DataFrame([base])


def selftest():
    dates = [d.strftime('%Y-%m-%d') for d in pd.bdate_range('2026-09-01', periods=80)]
    up = 100 * 1.004 ** np.arange(80); C = pd.DataFrame({'AAA': up, 'BBB': np.full(80, 50.0), 'CCC': 100 * 0.996 ** np.arange(80)}, index=dates)
    st = dates[70]; C.loc[dates[70], 'AAA'] = up[70] * 0.94          # sharp dip in an uptrend -> RSI(2) < 10, close > SMA50 -> LONG on dates[70]
    C.loc[dates[70], 'CCC'] = C.loc[dates[70], 'CCC'] * 1.06          # spike in a downtrend -> SHORT
    O = C.shift(1).bfill() * 1.001
    S, r, sma = signals(O, C)
    assert S.at[st, 'AAA'] == 1 and r.at[st, 'AAA'] < 10 and S.at[st, 'CCC'] == -1 and S.at[st, 'BBB'] == 0, (S.loc[st], r.loc[st])
    T = trades(O, C, S, start=st); a = T[(T.ticker == 'AAA') & (T.signal_date == st)].iloc[0]
    assert a.entry_date == dates[71] and a.exit_date == dates[75] and abs(a.entry - O.at[dates[71], 'AAA']) < 1e-9 and abs(a.exit - C.at[dates[75], 'AAA']) < 1e-9
    ew = (C.loc[dates[75]] / O.loc[dates[71]] - 1).mean() * 100; ret = (a.exit / a.entry - 1) * 100
    assert abs(a.net - (ret - 0.10)) < 1e-9 and abs(a.excess - (ret - ew)) < 1e-9
    assert (T[T.ticker == 'AAA'].signal_date <= dates[75]).sum() == 1 or all(T[(T.ticker == 'AAA')].signal_date.iloc[1:] >= dates[75])
    # split guard: a 50 % jump blocks the ticker for 50 days
    C2 = C.copy(); C2.loc[dates[40]:, 'AAA'] = C2.loc[dates[40]:, 'AAA'] * 1.5; S2, _, _ = signals(C2.shift(1).bfill(), C2); assert S2.loc[dates[40]:dates[69], 'AAA'].abs().sum() == 0
    # pending near the end
    T3 = trades(O, C, S, start=dates[77]); assert (T3.status == 'pending').all() if len(T3) else True
    print('rsi2_fwd selftest OK')


if __name__ == '__main__':
    if sys.argv[1] == '--selftest': selftest(); sys.exit()
    D, U, OUT = sys.argv[1:4]
    univ = [l.strip() for l in open(U) if l.strip() and not l.startswith('#')]
    O, C = daily_from_bars(D); O, C = O[[t for t in univ if t in O]], C[[t for t in univ if t in C]]
    S, _, _ = signals(O, C); T = trades(O, C, S); T.to_csv(OUT.replace('.csv', '_trades.csv'), index=False)
    s = summarize(T, C); s.to_csv(OUT, index=False); print(s.T.to_string()); print(T.tail(20).to_string())
