"""FORWARD OPTIMIZATION (FO), step 1: replay EVERY screener-lab tester on Charles Schwab bars only, then read the 5-minute chart at each entry.
User 2026-12-03: "build your own test model ... find correlations within the winners and the losers ... all Charles Schwab data ... 5 min entries
on all the testers ... our goal is to be correct at catching the way of the drift and making a profit."

Data (Schwab only): 5-min regular-session bars (Drive bars_5min_schwab/schwab5_YYYY-MM*.csv.gz from the user's Schwab pull, and from 2026-12 the
repo's automatic Schwab pull data/research/bars_schwab/schwab5_YYYY-MM-DD.csv.gz). 15-min and 1-hour bars are BUILT from those 5-min bars
(exact OHLCV aggregation), so the testers run on Schwab prices, not on the live scan's Yahoo-fallback store.

What it does:
 1. 15-min bars -> tester/core.build_panel -> tester/engine.run_day: every tester's hypothetical entries for every day, exactly the live rules
    (same variants.py, same 15-min exits). MAX_DAYS is lifted so the whole archive is one continuous indicator history.
 2. For every entry (signal bar ending at T), the 5-minute chart AT T (only 5-min bars that have CLOSED by T): squeeze state / fired / coil,
    momentum colour + run length, HMA-Kahlman ribbon, price vs ribbon, session VWAP distance (ATR units), move since the open, last-30-min move,
    relative volume vs the same time on the prior 20 days, plus SPY / QQQ move since the open and opening gap, the ticker's gap, ATR, weekday, time.
 3. Outcomes measured on 5-min bars with a 5-MINUTE ENTRY = the open of the first 5-min bar after T (the live testers fill at the next 15-min open):
      drift_r  = side x (close at T + 60 min / entry - 1)  (in % and in daily-ATR units), and the same at +30 / +120 min and the 12:45 PT close
      first    = which comes first within 2 h: +0.3 ATR in the trade direction (1) or -0.3 ATR against (-1), neither (0)
      net_2h   = side x 2-hour return in %  - 0.05 % round-trip share cost
    These are STOCK (shares) outcomes on real Schwab prices; no option prices are invented.
Usage: python -I fo_build.py <main_checkout (tester/ + data/sectors.csv)> <schwab5 dir(s), comma-separated> <out.csv.gz> [append_to.csv.gz]
  With append_to: only dates AFTER the newest date already in that file are kept, and they are appended to it (daily mode)."""
import sys, glob, os, numpy as np, pandas as pd

MAIN, SRC, OUT = sys.argv[1], sys.argv[2], sys.argv[3]; APPEND = sys.argv[4] if len(sys.argv) > 4 else None
sys.path.insert(0, MAIN)
from tester import core, engine          # noqa: E402
core.MAX_DAYS = 100000
_ld = core.last_days
core.last_days = lambda d, n=None: _ld(d, 100000)     # its default n was bound to 60 days at import
ET, PT = 'America/New_York', 'America/Los_Angeles'
COST = 0.05


def load5():
    fs = []
    for d in SRC.split(','):
        fs += sorted(glob.glob(f'{d}/schwab5_*.csv.gz'))
    b = pd.concat([pd.read_csv(f) for f in fs], ignore_index=True)
    b['ts'] = pd.to_datetime(b.timestamp, utc=True).dt.tz_convert(ET)
    b = b.drop_duplicates(['ticker', 'ts'], keep='last').sort_values(['ticker', 'ts'])
    m = b.ts.dt.hour * 60 + b.ts.dt.minute
    b = b[(m >= 570) & (m < 960)]
    return {t: g.set_index('ts')[['open', 'high', 'low', 'close', 'volume']].rename(columns=str.capitalize).astype(float)
            for t, g in b.groupby('ticker')}


def to15(d):
    x = d.resample('15min', offset='30min').agg({'Open': 'first', 'High': 'max', 'Low': 'min', 'Close': 'last', 'Volume': 'sum'})
    x = x.dropna(subset=['Close']); m = x.index.hour * 60 + x.index.minute
    return x[(m >= 570) & (m < 960)]


def five_features(t, d5, sig, spy, qqq):
    """sig = this ticker's entries (decision_end T). Features from 5-min bars closed by T; outcomes from the 5-min open after T."""
    if not len(sig):
        return []
    tf = core.build_tf(d5, 5, d5.index[-1] + pd.Timedelta(days=1))      # 5-min squeeze / momentum / ribbon (rows indexed by bar END)
    if tf is None:
        return []
    tf = tf.set_index('end')
    day = d5.index.normalize()
    tp = (d5.High + d5.Low + d5.Close) / 3
    vwap = (tp * d5.Volume).groupby(day).cumsum() / d5.Volume.groupby(day).cumsum()
    dopen = d5.Open.groupby(day).transform('first')
    tod = d5.index.hour * 60 + d5.index.minute
    cumv = d5.Volume.groupby(day).cumsum()
    cv = pd.DataFrame({'d': day, 'tod': tod, 'cv': cumv.values}, index=d5.index)
    piv = cv.pivot_table(index='d', columns='tod', values='cv')
    rv_base = piv.shift(1).rolling(20, min_periods=10).mean()                 # prior 20 days' cumulative volume at the same clock time
    ends = d5.index + pd.Timedelta(minutes=5)
    rows = []
    o, h, l, c = d5.Open.values, d5.High.values, d5.Low.values, d5.Close.values
    for r in sig.itertuples():
        T = pd.Timestamp(r.decision_end).tz_convert(ET)
        k = np.searchsorted(ends.values, T.to_datetime64(), side='right') - 1     # last 5-min bar closed by T
        if k < 0 or k + 1 >= len(d5) or day[k] != T.normalize() or day[k + 1] != day[k]:
            continue
        s = 1 if r.side == 'CALL' else -1; atr = r.atr_pct; e = o[k + 1]
        f = tf.loc[ends[k]] if ends[k] in tf.index else None
        row = dict(idx=r.Index, e5_entry=e, e5_time=str(d5.index[k + 1].tz_convert(PT))[:16])
        if f is not None:
            row.update(sq5=f.sq, fired5=f.fired, tight5=f.tight, preblack5=f.pre_black, mcol5=f.mcol, rib5=f.rib, pxv5=f.pxv,
                       run5=(f.run_aqua if s > 0 else f.run_red), mom5_side=np.sign(f.mom) * s)
        row['vwap_atr'] = s * (c[k] / vwap.iloc[k] - 1) * 100 / atr
        row['from_open_atr'] = s * (c[k] / dopen.iloc[k] - 1) * 100 / atr
        k0 = max(k - 6, int(np.flatnonzero(day == day[k])[0]))                  # 30 min back, or the day's first bar
        row['last30_atr'] = s * (c[k] / (c[k0] if k0 < k else o[k0]) - 1) * 100 / atr
        b = rv_base.at[day[k], tod[k]] if (day[k] in rv_base.index and tod[k] in rv_base.columns) else np.nan
        row['rvol'] = cumv.iloc[k] / b if b and b == b else np.nan
        for nm, ix in (('spy', spy), ('qqq', qqq)):
            if ix is not None and T.normalize() in ix.index:
                z = ix.loc[T.normalize()]; row[f'{nm}_gap'] = s * z.gap; row[f'{nm}_from_open'] = s * z.path.asof(T - pd.Timedelta(minutes=5))
        # outcomes, all from the 5-min entry e
        same = (day == day[k]); idx = np.flatnonzero(same); last = idx[-1]
        def at(mins):
            j = min(k + mins // 5, last); return s * (c[j] / e - 1) * 100
        for mins in (30, 60, 120):
            row[f'drift{mins}'] = at(mins); row[f'drift{mins}_atr'] = row[f'drift{mins}'] / atr
        j1245 = idx[tod[idx] <= 15 * 60 + 40][-1] if (tod[idx] <= 15 * 60 + 40).any() else last
        row['drift_eod'] = s * (c[max(j1245, k + 1)] / e - 1) * 100
        seg = slice(k + 1, min(k + 24, last) + 1); up = h[seg] >= e * (1 + 0.003 * atr); dn = l[seg] <= e * (1 - 0.003 * atr)
        fav, adv = (up, dn) if s > 0 else (dn, up)
        jf = np.argmax(fav) if fav.any() else 999; ja = np.argmax(adv) if adv.any() else 999
        row['first'] = 1 if jf < ja else (-1 if ja < jf else 0)
        row['net_2h'] = row['drift120'] - COST
        rows.append(row)
    return rows


def index_paths(B5):
    out = {}
    for nm in ('SPY', 'QQQ'):
        d = B5.get(nm)
        if d is None:
            out[nm] = None; continue
        day = d.index.normalize(); g = d.groupby(day)
        o = g.Open.first(); pc = g.Close.last().shift(1)
        rec = {}
        for dd, x in d.groupby(day):
            rec[dd] = pd.Series({'gap': (o[dd] / pc[dd] - 1) * 100 if pc[dd] == pc[dd] else np.nan,
                                 'path': pd.Series((x.Close / o[dd] - 1).values * 100, index=x.index)})
        out[nm] = pd.DataFrame(rec).T
    return out['SPY'], out['QQQ']


if __name__ == '__main__':
    B5 = load5()
    univ = [l.split('#')[0].strip().upper() for l in open(f'{MAIN}/universe.txt') if l.split('#')[0].strip()]
    bars15 = {t: to15(B5[t]) for t in univ if t in B5}
    print('tickers', len(bars15), 'days', len(next(iter(bars15.values())).index.normalize().unique()))
    panel = core.build_panel(bars15, pd.Timestamp('2100-01-01', tz=ET))
    sec = pd.read_csv(f'{MAIN}/data/sectors.csv').set_index('ticker').sector
    panel['sector'] = panel.ticker.map(sec)
    trades = []
    for day in sorted(panel.date.unique()):
        sub = panel[panel.date == day]
        if sub.ticker.nunique() < 5:
            continue
        tr = engine.run_day(sub, pd.Timestamp(day).date(), 'fo')
        if len(tr):
            trades.append(tr)
    T = pd.concat(trades, ignore_index=True)
    print('tester entries', len(T), 'testers', T.variant.nunique(), 'days', T.date.nunique())
    spy, qqq = index_paths(B5)
    feats = []
    for t, g in T.groupby('ticker'):
        feats += five_features(t, B5[t], g, spy, qqq)
    F = pd.DataFrame(feats).set_index('idx')
    X = T.join(F, how='inner')
    X['mins_pt'] = pd.to_datetime(X.decision_end, utc=True).dt.tz_convert(PT).dt.strftime('%H:%M')
    X['weekday'] = pd.to_datetime(X.date).dt.dayofweek
    X = X.drop(columns=[c for c in X.columns if c.startswith('p') and c[1:].isdigit()])
    if APPEND and os.path.exists(APPEND):
        old = pd.read_csv(APPEND); X = X[X.date.astype(str) > str(old.date.max())]
        print('new dates', sorted(X.date.astype(str).unique())); X = pd.concat([old, X], ignore_index=True)
    X.to_csv(OUT, index=False)
    print('rows with 5-min reads', len(X), '->', OUT)
