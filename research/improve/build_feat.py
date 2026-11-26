"""Rebuild the minimal 5-min feature panel (mcol 5-min, mcol15) used by the P0 hold rule, same method as research/scripts/mtf_drift_grid.py.
Bars dated >= 2026-11-21 are dropped first (firewall). Usage: python -I build_feat.py <bars_5min_dir> <repo_root> <out.pkl>"""
import sys, glob, numpy as np, pandas as pd
B5, REPO, OUTP = sys.argv[1:4]
sys.path.insert(0, REPO)
import tester.core as core
def fast_wma(s, n):
    n = int(n); w = np.arange(1, n + 1, dtype=float); v = s.values.astype(float); out = np.full(len(v), np.nan)
    if len(v) >= n: out[n - 1:] = np.convolve(v, w[::-1], mode='valid') / w.sum()
    return pd.Series(out, index=s.index)
core.wma = fast_wma
NY = 'America/New_York'; FAR = pd.Timestamp('2030-01-01', tz=NY)
st = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/stock5_*.csv.gz'))], ignore_index=True)
st['ts'] = pd.to_datetime(st.timestamp, utc=True).dt.tz_convert(NY); st = st[st.ts.dt.strftime('%Y-%m-%d') < '2026-11-21']
st = st[~st.ticker.isin(['SPY', 'QQQ'])].sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts'])
agg = {'Open': 'first', 'High': 'max', 'Low': 'min', 'Close': 'last', 'Volume': 'sum'}; fr = []
for tk, g in st.groupby('ticker'):
    d5 = g.set_index('ts')[['open', 'high', 'low', 'close', 'volume']].rename(columns=str.capitalize)
    m = d5.index.hour * 60 + d5.index.minute; d5 = d5[(m >= 570) & (m < 960)]
    d15 = d5.resample('15min').agg(agg).dropna(subset=['Close']); d15 = d15[(d15.index.hour * 60 + d15.index.minute >= 570)]
    a5 = core.build_tf(d5, 5, FAR); a15 = core.build_tf(d15, 15, FAR)
    if a5 is None or a15 is None: continue
    x = pd.merge_asof(a5[['end', 'mcol']], a15[['end', 'mcol']].rename(columns={'mcol': 'mcol15'}), on='end', direction='backward'); x['ticker'] = tk; fr.append(x)
    print(tk, len(x), flush=True)
pd.concat(fr, ignore_index=True).to_pickle(OUTP)
