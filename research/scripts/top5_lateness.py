"""How late are the signals? Signed stock move (signal direction) in the k bars BEFORE the signal bar's close vs the k bars AFTER,
for top-5, all screener entries and random same-day entries. Pre-signal numbers are descriptive only (not tradeable: the signal is not known in advance).
Usage: python -I top5_lateness.py <scratch_dir> <out_csv>"""
import sys, pickle, numpy as np, pandas as pd
S, OUT = sys.argv[1], sys.argv[2]
NY = 'America/New_York'
sb = pickle.load(open(f'{S}/big/stock.clean.pkl', 'rb'))['adj']
B = {}
for k, s in sb.items():
    s = s.sort_index(); idx = s.index.tz_convert('UTC')
    et = idx.tz_convert(NY)
    B[k] = dict(ts=idx.values.astype('datetime64[ns]'), C=s.Close.values, O=s.Open.values, d=np.array(et.date, dtype='datetime64[D]'))
e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv'); K = ['date', 'ticker', 'side', 'decision_end']
grp = {'top5': e[e.variant == 'screener_top5'], 'screener': e[~e.variant.str.contains('control|ctl')], 'random': e[e.variant == 'control_random']}
rows = []
for g, df in grp.items():
    df = df.drop_duplicates(K)
    pre = {k: [] for k in [1, 2, 4, 8, 'open']}; post = {k: [] for k in [1, 2, 4, 8]}
    for r in df.itertuples():
        b = B.get(r.ticker); 
        if b is None: continue
        st = np.datetime64((pd.Timestamp(r.decision_end).tz_convert('UTC') - pd.Timedelta(minutes=15)).tz_localize(None))
        j = np.searchsorted(b['ts'], st)
        if j >= len(b['ts']) or b['ts'][j] != st: continue
        sg = 1 if r.side == 'CALL' else -1; c0 = b['C'][j]; d0 = b['d'][j]
        for k in [1, 2, 4, 8]:
            if j - k >= 0 and b['d'][j - k] == d0: pre[k].append(sg * (c0 / b['C'][j - k] - 1) * 100)
            if j + k < len(b['C']) and b['d'][j + k] == d0: post[k].append(sg * (b['C'][j + k] / c0 - 1) * 100)
        o = np.argmax(b['d'] == d0); pre['open'].append(sg * (c0 / b['O'][o] - 1) * 100)
    for k, v in pre.items():
        v = np.array(v); rows.append(dict(group=g, when='before', bars=k, n=len(v), mean_move=v.mean(), median_move=np.median(v), pct_with_side=100 * (v > 0).mean()))
    for k, v in post.items():
        v = np.array(v); rows.append(dict(group=g, when='after', bars=k, n=len(v), mean_move=v.mean(), median_move=np.median(v), pct_with_side=100 * (v > 0).mean()))
R = pd.DataFrame(rows); R.to_csv(OUT, index=False)
print(R.round(3).to_string(index=False))
