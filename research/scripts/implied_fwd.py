"""FORWARD H19 (pre-registered 2026-11-30 PT, LEDGER 'FORWARD H19'; written 2026-12-01 from that frozen text, before any day was scored). No trade, a pricing check.
- Picks / implied vol: Drive screener_results/paper/picks_YYYY-MM-DD.csv (NOT paper/test/): every ticker with a kind = ATM row; sigma = its iv (annualised,
  ~7-DTE ATM, logged ~07:01 PT), S = stock_entry. Rows with missing / non-positive iv or stock_entry are excluded (counted). One ATM row per ticker per day.
- Expected |move| 07:00 -> 12:45 PT (frozen convention, trading time): E = S x sigma x sqrt((345/390)/252) x sqrt(2/pi).
- Realized = |close of the 15-min bar ending 12:45 PT (origin/main data/bars) - S|; ratio = realized / E.
  Also (descriptive): high-low range of the bars ending 07:15..12:45 PT / (S x sigma x sqrt((345/390)/252)), and the ratio by the 06:30-07:00 range / ATR14 % tercile.
- Days without a picks file are MISSING (paper trader did not run), not zero. Qualifying days: 2026-12-01 onward.
- Decision ONCE at 60 qualifying days AND >= 200 pick-rows: PASS = mean ratio > 1.0 AND one-sided day-clustered sign-flip on per-day mean (ratio - 1),
  10,000 flips, p < 0.05. 'Too early, no conclusion' until then.
Usage: python -I implied_fwd.py <picks_dir> <data_dir with bars/> <out_csv>      |   python -I implied_fwd.py --selftest
Outputs <out_csv> (summary) and <out>_rows.csv. Read-only; never used for tuning."""
import sys, glob, os, numpy as np, pandas as pd
PT = 'America/Los_Angeles'; START = '2026-12-01'; K = np.sqrt((345 / 390) / 252)


def bars(D):
    fs = [f for f in sorted(glob.glob(f'{D}/bars/*.csv.gz'))]
    b = pd.concat([pd.read_csv(f) for f in fs], ignore_index=True)
    b['start'] = pd.to_datetime(b.time, utc=True).dt.tz_convert(PT); b['end'] = b.start + pd.Timedelta(minutes=15)
    m = b.start.dt.hour * 60 + b.start.dt.minute; b = b[(m >= 390) & (m < 780)].sort_values(['ticker', 'start']).drop_duplicates(['ticker', 'start'])
    b['date'] = b.start.dt.strftime('%Y-%m-%d'); b['em'] = b.end.dt.hour * 60 + b.end.dt.minute
    day = b.groupby(['ticker', 'date']).agg(H=('High', 'max'), L=('Low', 'min'), C=('Close', 'last')).reset_index().sort_values(['ticker', 'date'])
    pc = day.groupby('ticker').C.shift(1); tr = pd.concat([day.H - day.L, (day.H - pc).abs(), (day.L - pc).abs()], axis=1).max(axis=1)
    day['atr'] = (tr.groupby(day.ticker).transform(lambda s: s.rolling(14).mean()) / day.C * 100).groupby(day.ticker).shift(1)
    return b, day.set_index(['date', 'ticker']).atr


def score(picks, b, atr):
    rows = []
    for _, p in picks.iterrows():
        g = b[(b.ticker == p.ticker) & (b.date == p.day)]; r = dict(date=p.day, ticker=p.ticker, iv=p.iv, S=p.stock_entry)
        if not (np.isfinite(p.iv) and p.iv > 0 and np.isfinite(p.stock_entry) and p.stock_entry > 0): rows.append({**r, 'status': 'excluded (iv / stock_entry)'}); continue
        c = g[g.em == 765]
        if len(c) == 0: rows.append({**r, 'status': 'pending / no 12:45 bar'}); continue
        sd = p.stock_entry * p.iv * K; E = sd * np.sqrt(2 / np.pi); real = abs(c.Close.iloc[0] - p.stock_entry)
        w = g[(g.em > 420) & (g.em <= 765)]; e = g[g.em <= 420]; a = atr.get((p.day, p.ticker), np.nan)
        rows.append({**r, 'status': 'scored', 'close_1245': c.Close.iloc[0], 'E': E, 'realized': real, 'ratio': real / E,
                     'range_ratio': (w.High.max() - w.Low.min()) / sd, 'early_range_atr': (e.High.max() - e.Low.min()) / e.Close.iloc[-1] * 100 / a if len(e) and np.isfinite(a) else np.nan})
    return pd.DataFrame(rows)


def sf(x, n=10000, seed=1):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    if len(x) < 2: return np.nan
    r = np.random.default_rng(seed); s = r.choice([-1, 1], size=(n, len(x))); return float(((s * x).mean(1) >= x.mean()).mean())


def summarize(R, trading_days, pick_days):
    s = R[R.status == 'scored']; qd = s.date.nunique()
    out = dict(trading_days=len(trading_days), days_with_picks_file=len(pick_days), missing_days=len([d for d in trading_days if d not in pick_days]),
               qualifying_days=qd, pick_rows=len(s), excluded=int(R.status.str.startswith('excluded').sum()) if len(R) else 0)
    if len(s):
        out.update(mean_ratio=s.ratio.mean(), median_ratio=s.ratio.median(), mean_range_ratio=s.range_ratio.mean(),
                   p_signflip=sf(s.groupby('date').ratio.mean().values - 1))
    out['status'] = 'DECISION POINT' if qd >= 60 and len(s) >= 200 else 'too early, no conclusion'
    return pd.DataFrame([out])


def selftest():
    st = pd.date_range('2026-12-01 06:30', periods=26, freq='15min', tz=PT)
    c = np.r_[np.full(2, 100.0), np.linspace(100, 104, 24)]
    b = pd.DataFrame(dict(ticker='AAA', start=st, end=st + pd.Timedelta(minutes=15), Open=c, High=c + 0.5, Low=c - 0.5, Close=c, date='2026-12-01'))
    b['em'] = b.end.dt.hour * 60 + b.end.dt.minute
    P = pd.DataFrame([dict(day='2026-12-01', ticker='AAA', iv=0.40, stock_entry=100.0), dict(day='2026-12-01', ticker='AAA', iv=np.nan, stock_entry=100.0)])
    R = score(P, b, pd.Series(dtype=float))
    x = R.iloc[0]; E = 100 * 0.40 * K * np.sqrt(2 / np.pi); real = abs(b[b.em == 765].Close.iloc[0] - 100)
    assert x.status == 'scored' and abs(x.E - E) < 1e-12 and abs(x.ratio - real / E) < 1e-12, x
    assert abs(E - 100 * 0.4 * np.sqrt(345 / 390 / 252) * 0.7978845608) < 1e-6 and R.iloc[1].status.startswith('excluded')
    S = summarize(R, ['2026-12-01', '2026-12-02'], {'2026-12-01'}); assert S.missing_days.iloc[0] == 1 and S.pick_rows.iloc[0] == 1
    print('implied_fwd selftest OK  (planted: S=100, iv=0.40 -> E=%.3f, realized=%.3f, ratio=%.3f)' % (E, real, real / E))


if __name__ == '__main__':
    if sys.argv[1] == '--selftest': selftest(); sys.exit()
    PK, D, OUT = sys.argv[1:4]
    b, atr = bars(D); tdays = sorted(d for d in b.date.unique() if d >= START)
    fs = {os.path.basename(f)[6:16]: f for f in glob.glob(f'{PK}/picks_*.csv') if os.path.basename(f)[6:16] >= START}
    P = pd.concat([pd.read_csv(f) for f in fs.values()], ignore_index=True) if fs else pd.DataFrame(columns=['day', 'ticker', 'kind', 'iv', 'stock_entry'])
    P = P[P.kind == 'ATM'].drop_duplicates(['day', 'ticker'])
    R = score(P, b, atr) if len(P) else pd.DataFrame(columns=['date', 'ticker', 'status', 'ratio'])
    R.to_csv(OUT.replace('.csv', '_rows.csv'), index=False); S = summarize(R, tdays, set(fs)); S.to_csv(OUT, index=False); print(S.T.to_string())
