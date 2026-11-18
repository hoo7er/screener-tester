"""Build padded per-trade option paths (+ aligned stock price) and causal stock-bar entry features."""
import pickle, sys, numpy as np, pandas as pd
S = sys.argv[1]
ob = pickle.load(open(f'{S}/big/cell37_option_bars.clean.pkl', 'rb'))
sb = pickle.load(open(f'{S}/big/stock.clean.pkl', 'rb'))['adj']
t = pd.read_csv(f'{S}/big/cell37_scenario_trades.csv')
t['de'] = pd.to_datetime(t.decision_end, utc=True)
NY = 'America/New_York'
N = len(t); L = 240
O = np.full((N, L), np.nan); H = O.copy(); Lo = O.copy(); C = O.copy(); SC = O.copy()
NXT = np.zeros((N, L), bool); TIME = np.zeros((N, L), bool); BD = np.full((N, L), -1, np.int16); MIN = np.zeros((N, L), np.int16)
pre_bars = np.zeros(N); pre_vol = np.zeros(N)
# stock series
stk = {k: v.sort_index() for k, v in sb.items()}
for k in stk:
    stk[k].index = stk[k].index.tz_convert('UTC')
for i, r in enumerate(t.itertuples()):
    b = ob[r.symbol]
    k = b.index.searchsorted(r.de)
    pre = b.iloc[:k]; pre = pre[pre.index >= r.de - pd.Timedelta(days=4)]
    pre_bars[i] = len(pre); pre_vol[i] = pre.volume.sum()
    g = b.iloc[k:]
    et = g.index.tz_convert(NY)
    d0 = np.datetime64(et[0].date())
    bd = np.busday_count(d0, et.date.astype('datetime64[D]'))
    mins = et.hour * 60 + et.minute
    cap = 2 if r.profile == 'A' else 7
    keep = (bd < cap) | ((bd == cap) & (mins <= 945))
    g = g[keep]; bd = bd[keep]; mins = np.asarray(mins[keep])
    n = min(len(g), L)
    O[i, :n] = g.open.values[:n]; H[i, :n] = g.high.values[:n]; Lo[i, :n] = g.low.values[:n]; C[i, :n] = g.close.values[:n]
    BD[i, :n] = bd[:n]; MIN[i, :n] = mins[:n]
    ts = g.index[:n]
    gap = np.diff(ts.values).astype('timedelta64[m]').astype(int)
    # next bar is the next 15-min slot (or last bar of session -> first bar of the next session)
    nx = (gap == 15) | ((mins[:n - 1] == 945) & (mins[1:n] == 570) & (np.diff(bd[:n]) >= 1))
    NXT[i, :n - 1] = nx
    TIME[i, :n] = (bd[:n] == cap) & (mins[:n] >= 945)
    s = stk[r.ticker]
    # stock close of the bar that ENDS at the option bar's end (option bar start + 15m)
    j = s.index.searchsorted(ts, side='left')
    j = np.clip(j, 0, len(s) - 1)
    SC[i, :n] = s.Close.values[j]
np.savez_compressed(f'{S}/work/paths.npz', O=O, H=H, L=Lo, C=C, SC=SC, NXT=NXT, TIME=TIME, BD=BD, MIN=MIN, pre_bars=pre_bars, pre_vol=pre_vol)
print('paths done; max len', (~np.isnan(O)).sum(1).max(), 'any TIME', TIME.any(1).mean())

# causal stock-bar entry features at decision_end (bar END) -> use bars whose start < de
F = []
mkt = {}
daily = {}
for k, s in stk.items():
    et = s.index.tz_convert(NY)
    s = s.copy(); s['d'] = et.date; s['mins'] = et.hour * 60 + et.minute
    daily[k] = s.groupby('d').agg(o=('Open', 'first'), c=('Close', 'last'), h=('High', 'max'), l=('Low', 'min'), v=('Volume', 'sum'))
    stk[k] = s
for r in t.itertuples():
    s = stk[r.ticker]; dy = daily[r.ticker]
    j = s.index.searchsorted(r.de) - 1           # last bar fully closed at decision_end
    row = s.iloc[j]; d = row.d
    di = dy.index.get_loc(d)
    sg = 1 if r.side == 'CALL' else -1
    prev = dy.iloc[di - 1] if di >= 1 else None
    today = s[(s.d == d) & (s.index <= s.index[j])]
    px = row.Close
    f = dict(gap=sg * (dy.o.iloc[di] / prev.c - 1) * 100 if prev is not None else np.nan,
             intraday=sg * (px / dy.o.iloc[di] - 1) * 100,
             prev_ret=sg * (prev.c / dy.iloc[di - 2].c - 1) * 100 if di >= 2 else np.nan,
             ret5=sg * (prev.c / dy.iloc[di - 6].c - 1) * 100 if di >= 6 else np.nan,
             ret20=sg * (prev.c / dy.iloc[di - 21].c - 1) * 100 if di >= 21 else np.nan,
             pos20=((px - dy.l.iloc[max(0, di - 20):di].min()) / (dy.h.iloc[max(0, di - 20):di].max() - dy.l.iloc[max(0, di - 20):di].min() + 1e-9)) if di >= 5 else np.nan,
             dayrange_atr=(today.High.max() - today.Low.min()) / px * 100,
             )
    hist = s[(s.mins == row.mins) & (s.index < s.index[j]) & (s.index >= s.index[j] - pd.Timedelta(days=30))]
    f['rvol_bar'] = row.Volume / hist.Volume.mean() if len(hist) >= 5 else np.nan
    cumv = today.Volume.sum()
    hv = s[(s.index < s.index[j]) & (s.index >= s.index[j] - pd.Timedelta(days=30)) & (s.mins <= row.mins)]
    nd = hv.d.nunique()
    f['rvol_day'] = cumv / (hv.Volume.sum() / nd) if nd >= 5 else np.nan
    if hasattr(r, 'de'):
        pass
    F.append(f)
F = pd.DataFrame(F)
# market breadth (equal-weight of the 49 tickers' intraday return to decision time), causal
keyt = t.de.unique()
mk = {}
for de in keyt:
    vals = []
    for k, s in stk.items():
        j = s.index.searchsorted(de) - 1
        if j < 0: continue
        d = s.d.iloc[j]
        if d != pd.Timestamp(de).tz_convert(NY).date(): continue
        vals.append(s.Close.iloc[j] / daily[k].o.loc[d] - 1)
    mk[de] = (np.mean(vals) * 100 if len(vals) >= 20 else np.nan, np.mean(np.array(vals) > 0) if len(vals) >= 20 else np.nan)
sg = np.where(t.side == 'CALL', 1, -1)
F['mkt_intraday'] = sg * t.de.map(lambda x: mk[x][0]).values
F['mkt_breadth_side'] = np.where(sg == 1, t.de.map(lambda x: mk[x][1]).values, 1 - t.de.map(lambda x: mk[x][1]).values)
F['rel_strength'] = F.intraday - F.mkt_intraday
F['pre_bars'] = pre_bars; F['pre_vol'] = pre_vol
F.to_csv(f'{S}/work/stock_feats.csv', index=False)
print(F.describe().T)
