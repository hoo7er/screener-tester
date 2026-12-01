"""FORWARD H15 (pre-registered 2026-11-30 PT, LEDGER 'FORWARD H15'; written 2026-12-01 from that frozen text, before any H15 day was scored).
Checklist v2 picks (H13 = checklist_v2_fwd.py rule 'H13 v2 (15m squeeze), >=4 of 5', top 5 at 07:00 PT; CALL = long, PUT = short) traded as SHARES.
- Data: forward 15-min stock bars, origin/main data/bars (regular session 06:30-13:00 PT; 'time' = bar start, UTC). Entry = close of the bar ending 07:00 PT.
- Session VWAP = cumulative (H+L+C)/3 x volume / cumulative volume from the 06:30 PT bar (15-min bars).
- Exit: the first bar AFTER entry whose CLOSE is on the wrong side of VWAP (long: close < VWAP; short: close > VWAP) -> exit at that close;
  otherwise the close of the bar ending 12:45 PT. No target, no overnight. (Half day without a 12:45 bar: last session bar, flagged.)
- Return = side x (exit / entry - 1) in %; net = return - 0.05 % (stress 0.10 %). Equal dollar size.
- Control: per pick one random ticker of the same 49 (those with bars that day; uniform draw, seed fixed per date / ticker / side), same day, same side,
  same entry bar, same exit rule. Paired per-day mean difference (pick - control), one-sided day-clustered sign-flip, 10,000 flips.
- Decision ONCE at 60 qualifying days (from 2026-12-01): PASS = avg net > 0 AND sign-flip p < 0.05 AND >= 100 trades (and BH over {H15, H16, H17}
  per the H16 / H17 registration). Until then 'too early, no conclusion'. H14 picks and the OLD live top 5 are run with the same rule, descriptive only.
Usage: python -I stock_fwd.py <data_dir with bars/> <checklist_v2_fwd.csv> <top5_signals.csv> <out_csv>      |   python -I stock_fwd.py --selftest
Outputs <out_csv> (summary) and <out>_trades.csv. Read-only; never used for tuning."""
import sys, glob, zlib, numpy as np, pandas as pd
PT = 'America/Los_Angeles'; START = '2026-12-01'; COST, STRESS = 0.05, 0.10; SEED = 20261201


def load_bars(D):
    b = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/bars/*.csv.gz')) if f.split('/')[-1][:10] >= START], ignore_index=True)
    b['start'] = pd.to_datetime(b.time, utc=True).dt.tz_convert(PT); b['end'] = b.start + pd.Timedelta(minutes=15)
    b['date'] = b.start.dt.strftime('%Y-%m-%d'); m = b.start.dt.hour * 60 + b.start.dt.minute
    b = b[(m >= 390) & (m < 780)].sort_values(['ticker', 'start']).drop_duplicates(['ticker', 'start'])
    return {k: g.reset_index(drop=True) for k, g in b.groupby(['date', 'ticker'])}


def sim(g, side):
    """g = one ticker's bars for one day (PT, sorted). side +1 long / -1 short. Returns dict or None (no entry bar)."""
    em = g.end.dt.hour * 60 + g.end.dt.minute
    tp = (g.High + g.Low + g.Close) / 3; vw = (tp * g.Volume).cumsum() / g.Volume.cumsum()
    ie = np.flatnonzero(em.values == 420)
    if len(ie) == 0: return None
    i0 = ie[0]; entry = g.Close.iloc[i0]
    last = np.flatnonzero(em.values == 765); half = len(last) == 0
    il = last[0] if not half else len(g) - 1
    if il <= i0: return None
    reason, ix = ('12:45 close' if not half else 'half-day last bar'), il
    for j in range(i0 + 1, il + 1):
        c, v = g.Close.iloc[j], vw.iloc[j]
        if (side > 0 and c < v) or (side < 0 and c > v): reason, ix = 'VWAP close', j; break
    ex = g.Close.iloc[ix]; ret = side * (ex / entry - 1) * 100
    return dict(entry=entry, exit=ex, exit_pt=g.end.iloc[ix].strftime('%H:%M'), reason=reason, ret=ret, net=ret - COST, net_stress=ret - STRESS)


def sf(x, n=10000, seed=1):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    if len(x) < 2: return np.nan
    r = np.random.default_rng(seed); s = r.choice([-1, 1], size=(n, len(x))); return float(((s * x).mean(1) >= x.mean()).mean())


def run(BARS, picks):
    rows = []
    days = sorted({k[0] for k in BARS})
    univ = {d: sorted(t for (dd, t) in BARS if dd == d) for d in days}
    for _, p in picks.iterrows():
        side = 1 if p.side == 'CALL' else -1; k = (p.date, p.ticker)
        r = sim(BARS[k], side) if k in BARS else None
        if r is None: rows.append(dict(stream=p.stream, date=p.date, ticker=p.ticker, side=p.side, status='no data')); continue
        rng = np.random.default_rng([SEED, zlib.crc32(f'{p.stream}|{p.date}|{p.ticker}|{p.side}'.encode())])
        ct = univ[p.date][rng.integers(len(univ[p.date]))]; rc = sim(BARS[(p.date, ct)], side)
        rows.append(dict(stream=p.stream, date=p.date, ticker=p.ticker, side=p.side, status='scored', **r, ctrl_ticker=ct,
                         ctrl_net=rc['net'] if rc else np.nan, ctrl_reason=rc['reason'] if rc else 'no data'))
    return pd.DataFrame(rows)


def summarize(T):
    out = []
    for s, g in T[T.status == 'scored'].groupby('stream', sort=False):
        days = g.date.nunique(); pd_ = g.groupby('date').apply(lambda x: x.net.mean() - x.ctrl_net.mean(), include_groups=False)
        w = g[g.net > 0]; l = g[g.net <= 0]
        out.append(dict(stream=s, days=days, trades=len(g), avg_net=g.net.mean(), avg_net_stress=g.net_stress.mean(), win_pct=100 * (g.net > 0).mean(),
                        avg_win=w.net.mean(), avg_loss=l.net.mean(), ctrl_avg_net=g.ctrl_net.mean(), diff_per_day=pd_.mean(), p_signflip=sf(pd_.values),
                        vwap_exit_pct=100 * (g.reason == 'VWAP close').mean(), days_to_decision=max(0, 60 - days),
                        status='too early, no conclusion' if days < 60 else 'DECISION POINT'))
    return pd.DataFrame(out)


def selftest():
    def day(closes, vol=None, date='2026-12-01', tk='AAA'):
        st = pd.date_range(f'{date} 06:30', periods=26, freq='15min', tz=PT); c = np.asarray(closes, float)
        return pd.DataFrame(dict(start=st, end=st + pd.Timedelta(minutes=15), Open=c, High=c + 0.05, Low=c - 0.05, Close=c, Volume=vol if vol is not None else np.ones(26), ticker=tk, date=date))
    # 1) steady uptrend, long never closes below VWAP -> 12:45 close exit
    up = day(np.linspace(100, 110, 26)); r = sim(up, 1)
    assert r['reason'] == '12:45 close' and abs(r['entry'] - up.Close.iloc[1]) < 1e-9 and abs(r['exit'] - up.Close.iloc[24]) < 1e-9 and r['ret'] > 0, r
    # 2) same day, short: first bar after entry closes above VWAP -> VWAP exit at bar 3 (ending 07:15)
    r = sim(up, -1); assert r['reason'] == 'VWAP close' and r['exit_pt'] == '07:15' and r['ret'] < 0, r
    # 3) planted drop: up to 07:00, then a crash below VWAP at bar ending 08:00 -> long exits there
    c = np.r_[100, 101, 102, 102.5, 103, 98, np.full(20, 97)]; r = sim(day(c), 1)
    assert r['reason'] == 'VWAP close' and r['exit_pt'] == '08:00' and abs(r['exit'] - 98) < 1e-9, r
    assert abs(r['net'] - (r['ret'] - 0.05)) < 1e-12
    # 4) no 07:00 bar -> None; half day (16 bars) -> last bar
    assert sim(day(np.linspace(100, 110, 26)).iloc[2:].reset_index(drop=True), 1) is None
    h = day(np.linspace(100, 110, 26)).iloc[:14].reset_index(drop=True); assert sim(h, 1)['reason'] == 'half-day last bar'
    # 5) control draw is deterministic
    B = {('2026-12-01', 'AAA'): up, ('2026-12-01', 'BBB'): day(np.linspace(100, 90, 26), tk='BBB')}
    P = pd.DataFrame([dict(stream='H15', date='2026-12-01', ticker='AAA', side='CALL')])
    a, b = run(B, P), run(B, P); assert a.ctrl_ticker.iloc[0] == b.ctrl_ticker.iloc[0]
    print('stock_fwd selftest OK')


if __name__ == '__main__':
    if sys.argv[1] == '--selftest': selftest(); sys.exit()
    D, CK, T5, OUT = sys.argv[1:5]
    BARS = load_bars(D)
    ck = pd.read_csv(CK); ck = ck[ck.date >= START]
    p13 = ck[ck.rule.str.startswith('H13 ')].assign(stream='H15 (H13 picks)')
    p14 = ck[ck.rule.str.startswith('H14 ')].assign(stream='H14 picks (descriptive)')
    t5 = pd.read_csv(T5); t5 = t5[(t5.kind == 'forward') & (t5.variant == 'screener_top5') & (t5.date >= START)].assign(stream='OLD top 5 (descriptive)')
    P = pd.concat([x[['stream', 'date', 'ticker', 'side']] for x in (p13, p14, t5)], ignore_index=True)
    T = run(BARS, P); T.to_csv(OUT.replace('.csv', '_trades.csv'), index=False)
    S = summarize(T); S.to_csv(OUT, index=False); print(S.T.to_string())
    print(T[T.date == T.date.max()].to_string())
