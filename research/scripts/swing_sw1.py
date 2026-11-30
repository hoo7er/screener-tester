"""SW1 swing family (pre-registered 2026-11-30 PT in LEDGER.md, BEFORE any computation): daily signals held 5 / 10 / 20 days as share trades.
Usage: python -I swing_sw1.py <repo_root> <daily_csv.gz (ticker,date,open,high,low,close)> <out_prefix> [max_tickers_for_slice_test]
Entry = next day's open, exit = close of day t+N; net = side x return - 0.10 %; excess = side x (return - equal-weight universe return, same window).
FIT = first 2/3 of trading days, CHECK = last 1/3 (FIT trades exiting in CHECK dropped). Block sign-flip on per-date mean excess (blocks of N days), BH over 21."""
import sys, numpy as np, pandas as pd
ROOT, SRC, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, ROOT)
from tester import core
LIMIT = int(sys.argv[4]) if len(sys.argv) > 4 else None
END = '2026-11-18'; COST = 0.10; HOLDS = (5, 10, 20); rng = np.random.default_rng(1130)

D = pd.read_csv(SRC); D = D[(D.date <= END) & ~D.ticker.isin(['SPY', 'QQQ'])].sort_values(['ticker', 'date'])
tks = sorted(D.ticker.unique())[:LIMIT] if LIMIT else sorted(D.ticker.unique())
D = D[D.ticker.isin(tks)]
D = D[D.groupby('ticker').cumcount() > 0]                                   # drop each ticker's first day
dates = np.array(sorted(D.date.unique())); di = {d: i for i, d in enumerate(dates)}; ND = len(dates)
O = D.pivot(index='date', columns='ticker', values='open').reindex(dates)
H = D.pivot(index='date', columns='ticker', values='high').reindex(dates)
L = D.pivot(index='date', columns='ticker', values='low').reindex(dates)
C = D.pivot(index='date', columns='ticker', values='close').reindex(dates)

# ---------- signals: +1 LONG, -1 SHORT, 0 none, known at day t close ----------
def xsec(v, lo, hi):
    r = v.rank(axis=1, pct=True); return np.where(r <= lo, 1, np.where(r > hi, -1, 0)) * v.notna().values
r5 = C / C.shift(5) - 1; r60 = C / C.shift(60) - 1
SIG = {}
SIG['S1 reversal 5d (bottom 10% long / top 10% short)'] = pd.DataFrame(xsec(r5, 0.10, 0.90), index=dates, columns=C.columns)
hh, ll = H.rolling(252, min_periods=252).max(), L.rolling(252, min_periods=252).min()
SIG['S2 52-week extreme (within 2% of high long / low short)'] = pd.DataFrame(np.where(C >= 0.98 * hh, 1, np.where(C <= 1.02 * ll, -1, 0)), index=dates, columns=C.columns)
SIG['S3 60d momentum (top 20% long / bottom 20% short)'] = pd.DataFrame(-xsec(r60, 0.20, 0.80), index=dates, columns=C.columns)
s4, s5 = pd.DataFrame(0, index=dates, columns=C.columns), pd.DataFrame(0, index=dates, columns=C.columns)
for tk in C.columns:
    m = C[tk].notna()
    d = pd.DataFrame({'Open': O[tk], 'High': H[tk], 'Low': L[tk], 'Close': C[tk]})[m]
    if len(d) < 80: continue
    st, mom = core.squeeze_calc(d); st = st.values; n = len(st)
    green = st == 'green'; trans = green & ~np.r_[False, green[:-1]]
    for i in np.flatnonzero(trans):
        j, c = i - 1, 0
        while j >= 0 and st[j] != 'green': c += int(st[j] in ('orange', 'red')); j -= 1
        if c >= 4 and i >= 40 and np.isfinite(mom.values[i]) and mom.values[i] != 0: s4.loc[d.index[i], tk] = int(np.sign(mom.values[i]))
    a, b = core.ribbon(d); lime = (b > a).values; ok = np.isfinite(a.values) & np.isfinite(b.values)
    ok_prev = np.r_[False, ok[:-1]]; lp = np.r_[False, lime[:-1]]
    flip = ok & ok_prev & (lime != lp); flip[:60] = False
    s5.loc[d.index[flip], tk] = np.where(lime[flip], 1, -1)
SIG['S4 daily squeeze fire (side = momentum sign)'] = s4
SIG['S5 daily HMA-Kahlman ribbon flip'] = s5
sma50 = C.rolling(50, min_periods=50).mean(); dlt = C.diff()
up = dlt.clip(lower=0).ewm(alpha=1 / 2, adjust=False).mean(); dn = (-dlt.clip(upper=0)).ewm(alpha=1 / 2, adjust=False).mean(); rsi2 = 100 - 100 / (1 + up / dn)
SIG['S6 RSI(2) pullback in trend (SMA50)'] = pd.DataFrame(np.where((C > sma50) & (rsi2 < 10), 1, np.where((C < sma50) & (rsi2 > 90), -1, 0)), index=dates, columns=C.columns)
atr = ((H - L) / C * 100).shift(1).rolling(14, min_periods=14).mean(); gap = (O / C.shift(1) - 1) * 100; rngd = (H - L).replace(0, np.nan); pos = (C - L) / rngd
SIG['S7 gap continuation (>= 1 ATR, close in best 25%)'] = pd.DataFrame(np.where((gap >= atr) & (pos >= 0.75), 1, np.where((gap <= -atr) & (pos <= 0.25), -1, 0)), index=dates, columns=C.columns)

# ---------- trades ----------
Ov, Cv = O.values, C.values; cols = list(C.columns)
cut = dates[int(ND * 2 / 3)]                                               # first CHECK date
rows = []
for sn, S in SIG.items():
    Sv = np.nan_to_num(S.reindex(index=dates, columns=cols).values.astype(float))
    for N in HOLDS:
        for k in range(len(cols)):
            busy = {1: -1, -1: -1}
            for t in np.flatnonzero(Sv[:, k] != 0):
                side = int(Sv[t, k]); e, x = t + 1, t + N
                if x >= ND or t <= busy[side]: continue
                pe, px = Ov[e, k], Cv[x, k]
                if not (np.isfinite(pe) and np.isfinite(px) and pe > 0): continue
                mk = np.nanmean(Cv[x, :] / Ov[e, :] - 1)
                ret = px / pe - 1; busy[side] = x
                rows.append((sn, N, cols[k], dates[t], dates[x], side, side * ret * 100 - COST, side * (ret - mk) * 100))
T = pd.DataFrame(rows, columns=['signal', 'hold', 'ticker', 'date', 'exit_date', 'side', 'net', 'excess'])
T['part'] = np.where(T.date >= cut, 'CHECK', 'FIT'); T = T[~((T.part == 'FIT') & (T.exit_date >= cut))]
T['year'] = T.date.str[:4]
T.to_csv(OUT + '_trades.csv.gz', index=False)

def block_p(g, N):
    dm = g.groupby('date').excess.mean(); idx = np.array([di[d] for d in dm.index]) // N
    bs = dm.groupby(idx).sum().values; tot = bs.sum()
    if len(bs) < 3: return np.nan
    fl = rng.choice([-1.0, 1.0], size=(20000, len(bs))); return (1 + ((fl * bs).sum(1) >= tot).sum()) / 20001
res = []
for (sn, N), g in T.groupby(['signal', 'hold'], sort=False):
    r = dict(signal=sn, hold=N)
    for part in ('FIT', 'CHECK'):
        z = g[g.part == part]
        r.update({f'{part}_n': len(z), f'{part}_dates': z.date.nunique(), f'{part}_net': z.net.mean(), f'{part}_excess': z.excess.mean(), f'{part}_win': (z.net > 0).mean() * 100})
    ck = g[g.part == 'CHECK']; r['CHECK_p'] = block_p(ck, N) if len(ck) else np.nan
    for y in ('2024', '2025', '2026'): r[f'net_{y}'] = g[g.year == y].net.mean(); r[f'excess_{y}'] = g[g.year == y].excess.mean()
    for s, nm in ((1, 'long'), (-1, 'short')):
        z = g[g.side == s]; r[f'{nm}_n'] = len(z); r[f'{nm}_net'] = z.net.mean(); r[f'{nm}_excess'] = z.excess.mean()
    res.append(r)
R = pd.DataFrame(res)
p = R.CHECK_p.fillna(1).values; o = np.argsort(p); m = len(p); q = np.empty(m); run = 1.0
for i in range(m - 1, -1, -1): run = min(run, p[o[i]] * m / (i + 1)); q[o[i]] = run
R['CHECK_q'] = q
R['PASS'] = ((R.CHECK_n >= 100) & (R.CHECK_dates >= 30) & (R.FIT_net > 0) & (R.FIT_excess > 0) & (R.CHECK_net > 0) & (R.CHECK_excess > 0) & (R.CHECK_q < 0.10))
R.to_csv(OUT + '.csv', index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 40)
print('dates', dates[0], '..', dates[-1], ND, '| CHECK from', cut, '| tickers', len(cols), '| trades', len(T))
print(R[['signal', 'hold', 'FIT_n', 'FIT_net', 'FIT_excess', 'CHECK_n', 'CHECK_dates', 'CHECK_net', 'CHECK_excess', 'CHECK_win', 'CHECK_p', 'CHECK_q', 'PASS']].round(3).to_string())
print('PASS:', int(R.PASS.sum()), 'of', len(R))
