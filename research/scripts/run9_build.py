"""Run 9 step 1: (a) causal SECTOR features at decision time (sector map = data/sectors.csv on main), row-aligned with
cell37_scenario_trades.csv; (b) NEW exit family VT = volatility-scaled option trailing stop / stop, replayed with run8_sim (same fill rules).
Sector features (side-signed: + means the sector moved in the trade's direction):
  sec_intraday  equal-weight return of the ticker's sector peers (ticker excluded) from today's open to the last closed bar
  sec_prev      peers' prior-day close-to-close return;   sec_ret5  peers' 5-day return to the prior close
  rs_sec        ticker intraday - sec_intraday;           rs_sec5   ticker 5-day - sec_ret5
  sec_breadth   share of peers moving with the side intraday;  sec_vs_mkt  sec_intraday - 49-name market intraday
  sec_sig_same / sec_sig_opp  number of same-sector signals (other tickers) earlier today or in the same bar, same / opposite side
VT exits: unit u = expected option move for a 1-ATR(daily) stock move = atr_pct * 0.5 * stock_px / option_px (ATM delta ~0.5), in %.
  trail = k*u (activate at a*u gain on close, a in {0, 0.5, 1}), optional initial stop s*u (s in {none, 1, 2}); k in {0.25,0.5,0.75,1,1.5}.
Usage: python -I run9_build.py <scratch_dir> <sectors.csv>"""
import sys, os, pickle, itertools, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run8_sim import P, sim
S, SEC = sys.argv[1], sys.argv[2]
NY = 'America/New_York'
t = pd.read_csv(f'{S}/big/cell37_scenario_trades.csv', usecols=['date', 'ticker', 'side', 'decision_end', 'profile', 'symbol'])
t['de'] = pd.to_datetime(t.decision_end, utc=True)
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv').drop_duplicates(['date', 'ticker', 'side', 'decision_end'])
t = t.merge(e[['date', 'ticker', 'side', 'decision_end', 'atr_pct', 'entry']], how='left', on=['date', 'ticker', 'side', 'decision_end'])
sec = pd.read_csv(SEC).set_index('ticker').sector.to_dict()
sb = pickle.load(open(f'{S}/big/stock.clean.pkl', 'rb'))['adj']
stk, daily = {}, {}
for k, s in sb.items():
    s = s.sort_index().copy(); s.index = s.index.tz_convert('UTC')
    et = s.index.tz_convert(NY); s['d'] = et.date
    stk[k] = s
    daily[k] = s.groupby('d').agg(o=('Open', 'first'), c=('Close', 'last'))
SF = pd.read_csv(f'{S}/work/stock_feats.csv')
# per (ticker, decision time): intraday, prev-day, 5-day returns (unsigned)
cache = {}
def tk_state(k, de):
    key = (k, de)
    if key in cache: return cache[key]
    s = stk[k]; j = s.index.searchsorted(de) - 1
    out = (np.nan, np.nan, np.nan, np.nan)
    if j >= 0:
        d = s.d.iloc[j]; dy = daily[k]
        if d == pd.Timestamp(de).tz_convert(NY).date():
            di = dy.index.get_loc(d); px = s.Close.iloc[j]
            intr = (px / dy.o.iloc[di] - 1) * 100
            prv = (dy.c.iloc[di - 1] / dy.c.iloc[di - 2] - 1) * 100 if di >= 2 else np.nan
            r5 = (dy.c.iloc[di - 1] / dy.c.iloc[di - 6] - 1) * 100 if di >= 6 else np.nan
            out = (intr, prv, r5, 1.0)
    cache[key] = out; return out
peers = {k: [x for x in stk if sec.get(x) == sec.get(k) and x != k] for k in stk}
rows = []
for r in t.itertuples():
    sg = 1 if r.side == 'CALL' else -1
    own = tk_state(r.ticker, r.de)
    ps = [tk_state(x, r.de) for x in peers[r.ticker]]
    ps = np.array([p for p in ps if p[3] == 1.0]) if ps else np.zeros((0, 4))
    if len(ps) >= 2:
        si, sp, s5 = np.nanmean(ps[:, 0]), np.nanmean(ps[:, 1]), np.nanmean(ps[:, 2])
        br = np.mean(sg * ps[:, 0] > 0)
    else:
        si = sp = s5 = br = np.nan
    rows.append(dict(sector=sec.get(r.ticker), sec_npeers=len(ps), sec_intraday=sg * si, sec_prev=sg * sp, sec_ret5=sg * s5,
                     rs_sec=sg * (own[0] - si), rs_sec5=sg * (own[2] - s5), sec_breadth=br))
F = pd.DataFrame(rows)
F['sec_vs_mkt'] = F.sec_intraday - SF.mkt_intraday.values
# same-sector signal clustering (causal: decision bar <= own decision bar, other tickers)
u = e[['date', 'ticker', 'side', 'decision_end']].copy(); u['de'] = pd.to_datetime(u.decision_end, utc=True); u['sector'] = u.ticker.map(sec)
same, opp = [], []
grp = {k: g for k, g in u.groupby(['date', 'sector'])}
for r, sc in zip(t.itertuples(), F.sector):
    g = grp.get((r.date, sc))
    if g is None: same.append(0); opp.append(0); continue
    g = g[(g.de <= r.de) & (g.ticker != r.ticker)]
    same.append(int((g.side == r.side).sum())); opp.append(int((g.side != r.side).sum()))
F['sec_sig_same'] = same; F['sec_sig_opp'] = opp
F.to_csv(f'{S}/work/sector_feats.csv', index=False)
print(F.describe().T.round(3))
# ---- VT exits
z = np.load(f'{S}/work/paths.npz')
p = P(z, t.atr_pct.values); p.sg = np.where(t.side == 'CALL', 1, -1)
u_pct = t.atr_pct.values * 0.5 * t.entry.values / p.e
print('u (option % per 1 daily ATR) quantiles', np.nanquantile(u_pct, [.1, .25, .5, .75, .9]).round(1))
X = {}
for k, a, s in itertools.product([0.25, 0.5, 0.75, 1.0, 1.5], [0, 0.5, 1.0], [None, 1.0, 2.0]):
    # per-trade thresholds: run sim on groups of equal parameters is not possible with vectors -> quantise u into 12 bins
    out = np.full(p.N, np.nan)
    qb = np.nanquantile(u_pct, np.linspace(0, 1, 13)); b = np.clip(np.searchsorted(qb, u_pct, side='right') - 1, 0, 11)
    for bi in range(12):
        m = b == bi
        if not m.any(): continue
        uu = float(np.nanmedian(u_pct[m]))
        kw = dict(act=a * uu, tr=min(k * uu, 95))
        if s is not None: kw['S'] = min(s * uu, 95)
        out[m] = sim(p, **kw)[m]
    X[f'VT|k{k}_a{a}_s{s}'] = out
out = pd.DataFrame(X); out.insert(0, 'row', np.arange(len(t)))
out.to_pickle(f'{S}/work/exits9.pkl')
print(out.drop(columns='row').groupby(t.profile.values).mean().T.round(2).to_string())
