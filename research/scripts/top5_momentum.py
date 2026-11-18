"""Exploratory follow-up to the top-5 direction test (asked by the user 2026-11-18 after seeing the result, so everything here is
POST-HOC and EXPLORATORY; nothing here can count as a finding).
(1) 1-hour-scale windows: 3/4/5/6 fifteen-minute bars, threshold 1.5 % (user) plus 0.5/0.75/1.0 % for context.
(2) Follow-through: signed stock return (signal direction) at the end of 1..26 bars, screener vs random same-side same-day.
(3) Where is direction accurate? every indicator bucket (sq colour, fire age, opp, tight, setup, phase, stretch, ATR, move since open,
    prior-day move, side) on ALL screener entries (multi_entries_v2, all variants except controls) vs random same-side same-day.
(4) Is the market trending at these horizons? random-control entries split by agreement with the move since open / prior day.
(5) Repo replay/forward entries (40 days, data/bars): momentum colour mcol, 1H ribbon rib_1h, run_dir.
Usage: python -I top5_momentum.py <scratch_dir> <main_data_dir> <out_dir>"""
import sys, glob, pickle, numpy as np, pandas as pd
S, D, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
NY = 'America/New_York'; rng = np.random.default_rng(7)
sb = pickle.load(open(f'{S}/big/stock.clean.pkl', 'rb'))['adj']
bars = {}
for k, s in sb.items():
    s = s.sort_index()[['Open', 'High', 'Low', 'Close']].copy(); s.index = s.index.tz_convert('UTC'); bars[k] = s
rb = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/bars/*.csv.gz'))]).rename(columns={'time': 'Time'})
rb['Time'] = pd.to_datetime(rb.Time, utc=True)
for k, g in rb.groupby('ticker'):
    g = g.set_index('Time')[['Open', 'High', 'Low', 'Close']].sort_index()
    x = pd.concat([bars[k], g]) if k in bars else g
    bars[k] = x[~x.index.duplicated(keep='first')].sort_index()
B = {}
for k, s in bars.items():
    et = s.index.tz_convert(NY)
    d = np.array(et.date, dtype='datetime64[D]')
    first = pd.Series(s.Open.values).groupby(d).transform('first').values
    B[k] = dict(ts=s.index.values.astype('datetime64[ns]'), O=s.Open.values, H=s.High.values, L=s.Low.values, C=s.Close.values, d=d, dopen=first)
    dc = pd.Series(s.Close.values, index=d).groupby(level=0).last()
    B[k]['dc'] = dc

def load_sigs():
    e = pd.read_csv(f'{S}/dl/multi_entries_v2.csv')
    ea = pd.read_csv(f'{S}/dl/multi_early_features.csv').drop_duplicates(['date', 'ticker', 'side', 'decision_end'])
    K = ['date', 'ticker', 'side', 'decision_end']
    ctl = e[e.variant == 'control_random'].drop_duplicates(K).assign(grp='random')
    top = e[e.variant == 'screener_top5'].drop_duplicates(K).assign(grp='top5')
    scr = e[~e.variant.str.contains('control|ctl')].drop_duplicates(K).assign(grp='screener')
    h = pd.concat([ctl, top, scr], ignore_index=True).merge(ea, on=K, how='left').assign(src='hist')
    t = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/trades/*.csv'))])
    rc = t[t.variant == 'control_random'].drop_duplicates(K).assign(grp='random')
    rs = t[~t.variant.str.contains('control')].drop_duplicates(K).assign(grp='screener')
    r = pd.concat([rc, rs], ignore_index=True).assign(src='repo')
    return h, r

H_, R_ = load_sigs()
MAXB = 30
def paths(df):
    n = len(df); P0 = np.full(n, np.nan); HH = np.full((n, MAXB), np.nan); LL = HH.copy(); CC = HH.copy()
    since_open = np.full(n, np.nan); prev_day = np.full(n, np.nan)
    de = pd.to_datetime(df.decision_end, utc=True)
    for i, (tk, x) in enumerate(zip(df.ticker.values, de)):
        b = B.get(tk)
        if b is None: continue
        st = np.datetime64((x - pd.Timedelta(minutes=15)).tz_localize(None))
        j = np.searchsorted(b['ts'], st)
        if j >= len(b['ts']) or b['ts'][j] != st: continue
        P0[i] = b['C'][j]; d0 = b['d'][j]
        since_open[i] = (b['C'][j] / b['dopen'][j] - 1) * 100
        dc = b['dc']; k = dc.index.searchsorted(d0)
        if k >= 2: prev_day[i] = (dc.iloc[k - 1] / dc.iloc[k - 2] - 1) * 100
        sl = slice(j + 1, j + 1 + MAXB); same = b['d'][sl] == d0; m = int(same.sum())
        HH[i, :m] = b['H'][sl][:m]; LL[i, :m] = b['L'][sl][:m]; CC[i, :m] = b['C'][sl][:m]
    sg = np.where(df.side.values == 'CALL', 1.0, -1.0)
    return dict(P0=P0, H=HH, L=LL, C=CC, sg=sg, so=sg * since_open, pd=sg * prev_day)

def touch(p, x, nb, atr=None):
    """right-first / wrong-first / hit within nb same-session bars; x in % (or ATR multiple if atr given)."""
    xx = x * atr if atr is not None else np.full(len(p['P0']), x)
    up = p['H'][:, :nb] >= (p['P0'] * (1 + xx / 100))[:, None]; dn = p['L'][:, :nb] <= (p['P0'] * (1 - xx / 100))[:, None]
    fav = np.where(p['sg'][:, None] > 0, up, dn); adv = np.where(p['sg'][:, None] > 0, dn, up)
    BIG = 999; jf = np.where(fav.any(1), fav.argmax(1), BIG); ja = np.where(adv.any(1), adv.argmax(1), BIG)
    ok = ~np.isnan(p['P0']) & ~np.isnan(p['C'][:, 0])
    hit = np.where(ok, fav.any(1), np.nan); r1 = np.where(ok, jf < ja, np.nan); w1 = np.where(ok, ja < jf, np.nan)
    return hit.astype(float), r1.astype(float), w1.astype(float)

def fwdret(p, nb):
    c = p['C'][:, nb - 1]
    return p['sg'] * (c / p['P0'] - 1) * 100

def vs_random(df, y, sel):
    """day-clustered mean over (day, side) cells of y[sel] - mean y of random entries same day same side; returns (diff, p_one_sided, n, days)"""
    z = df.assign(y=y)
    a = z[sel & z.y.notna()]; c = z[(z.grp == 'random') & z.y.notna()].groupby(['date', 'side']).y.mean().rename('cm')
    g = a.groupby(['date', 'side']).y.agg(['sum', 'size']).join(c, how='inner')
    if len(g) == 0: return np.nan, np.nan, 0, 0
    g['w'] = g['sum'] - g['size'] * g['cm']; dd = g.groupby(level=0)[['w', 'size']].sum(); dd = (dd.w / dd['size']).values
    if len(dd) < 5: return dd.mean(), np.nan, int(g['size'].sum()), len(dd)
    s = rng.choice([-1.0, 1.0], size=(10000, len(dd))); p = (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / 10001
    return dd.mean(), p, int(g['size'].sum()), len(dd)

out = []
def rec(**k): out.append(k)
for src, df in [('hist', H_), ('repo', R_)]:
    p = paths(df); df = df.reset_index(drop=True)
    df['so'] = p['so']; df['pdm'] = p['pd']
    groups = ['top5', 'screener'] if src == 'hist' else ['screener']
    # (1) windows
    for nb in [3, 4, 5, 6, 16]:
        for x in [0.5, 0.75, 1.0, 1.5]:
            hit, r1, w1 = touch(p, x, nb)
            for gname in groups + ['random']:
                m = (df.grp == gname).values & ~np.isnan(hit)
                d_, pv, n, nd = vs_random(df, (r1 - w1) * 100, (df.grp == gname).values) if gname != 'random' else (np.nan, np.nan, int(m.sum()), df.date[m].nunique())
                rec(src=src, table='window', group=gname, bars=nb, x=x, n=int(m.sum()), hit=100 * np.nanmean(hit[m]), right1st=100 * np.nanmean(r1[m]),
                    wrong1st=100 * np.nanmean(w1[m]), edge=100 * np.nanmean(r1[m] - w1[m]), vs_random_edge=d_, p=pv)
    # (2) follow-through
    for nb in [1, 2, 3, 4, 6, 8, 12, 16, 24]:
        fr = fwdret(p, nb)
        for gname in groups + ['random']:
            m = (df.grp == gname).values & ~np.isnan(fr)
            d_, pv, _, _ = vs_random(df, fr, (df.grp == gname).values) if gname != 'random' else (np.nan, np.nan, 0, 0)
            rec(src=src, table='follow', group=gname, bars=nb, n=int(m.sum()), mean_signed_ret=np.nanmean(fr[m]), pct_right_way=100 * np.nanmean(fr[m] > 0), vs_random_ret=d_, p=pv)
    # (3)/(5) indicator buckets on screener entries; metric = edge at 1.5 %/4 bars, 0.75 %/4 bars, and signed return after 4 and 16 bars
    hit15, r15, w15 = touch(p, 1.5, 4); hit075, r075, w075 = touch(p, 0.75, 4)
    MET = {'edge_1.5%_1h': (r15 - w15) * 100, 'edge_0.75%_1h': (r075 - w075) * 100, 'ret_1h': fwdret(p, 4), 'ret_4h': fwdret(p, 16)}
    B_ = {}
    scr = (df.grp == 'screener').values
    B_['side=CALL'] = df.side.values == 'CALL'; B_['side=PUT'] = df.side.values == 'PUT'
    for v in ['green', 'red', 'orange', 'black']: B_[f'sq={v}'] = df.sq.values == v
    f = df.fired.values
    for lo, hi in [(0, 0), (1, 3), (4, 10), (11, 25), (26, 999)]: B_[f'fired {lo}-{hi}'] = (f >= lo) & (f <= hi)
    for c, edges in [('opp', [0, 60, 75, 85, 92, 101]), ('tight', [0, 1, 6, 16, 31, 999]), ('atr_pct', [0, 2.5, 3.5, 5, 7, 99]),
                     ('so', [-99, -2, -0.5, 0.5, 2, 99]), ('pdm', [-99, -2, -0.5, 0.5, 2, 99])]:
        v = df[c].values.astype(float)
        for lo, hi in zip(edges[:-1], edges[1:]): B_[f'{c} [{lo},{hi})'] = (v >= lo) & (v < hi)
    B_['setup'] = df.setup.astype(str).values == 'True'; B_['no setup'] = ~B_['setup']
    if src == 'hist':
        for v in ['FIRED', 'COMPRESSING', 'other']: B_[f'phase={v}'] = df.phase.values == v
        st = df.stretch_atr.values * p['sg']
        for lo, hi in [(-99, 0), (0, 0.5), (0, 1.0), (1.0, 2.0), (2.0, 99)]: B_[f'stretch_with_side [{lo},{hi})'] = (st >= lo) & (st < hi)
    else:
        for v in df.mcol.dropna().unique(): B_[f'mcol={v}'] = df.mcol.values == v
        B_['rib_1h agrees'] = ((df.rib_1h == 'lime') & (df.side == 'CALL') | (df.rib_1h == 'red') & (df.side == 'PUT')).values
        B_['rib_1h against'] = ~B_['rib_1h agrees']
        rd = df.run_dir.values
        for lo, hi in [(0, 0), (1, 2), (3, 5), (6, 99)]: B_[f'run_dir {lo}-{hi}'] = (rd >= lo) & (rd <= hi)
    for bn, bm in B_.items():
        for mn, y in MET.items():
            d_, pv, n, nd = vs_random(df, y, scr & bm)
            m = scr & bm & ~np.isnan(y)
            rec(src=src, table='bucket', group='screener', bucket=bn, metric=mn, n=n, days=nd, value=np.nanmean(y[m]) if m.any() else np.nan, vs_random=d_, p=pv)
    # (4) trend persistence on RANDOM entries (direction chosen at random): does agreeing with the move so far help?
    rnd = (df.grp == 'random').values
    for c, nm in [('so', 'move since open'), ('pdm', 'prior-day move')]:
        v = df[c].values
        for lab, mm in [('with the move (>+0.5%)', v > 0.5), ('flat', np.abs(v) <= 0.5), ('against the move (<-0.5%)', v < -0.5)]:
            for nb in [4, 16]:
                fr = fwdret(p, nb); m = rnd & mm & ~np.isnan(fr)
                rec(src=src, table='trend_random', bucket=f'{nm}: {lab}', bars=nb, n=int(m.sum()), mean_signed_ret=np.nanmean(fr[m]), pct_right_way=100 * np.nanmean(fr[m] > 0))
R = pd.DataFrame(out)
b = R.table == 'bucket'; pv = R.loc[b, 'p'].fillna(1).values
o = np.argsort(pv); q = np.empty(len(pv)); q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]
R.loc[b, 'q_bh_buckets'] = np.minimum(q, 1)
R.to_csv(f'{OUT}/momentum.csv', index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 500)
w = R[(R.table == 'window')]
print(w[w.src == 'hist'].pivot_table(index=['x', 'bars'], columns='group', values=['hit', 'edge']).round(1).to_string())
print(w[(w.src == 'hist') & (w.group == 'top5')][['bars', 'x', 'n', 'hit', 'right1st', 'wrong1st', 'edge', 'vs_random_edge', 'p']].round(3).to_string(index=False))
f_ = R[R.table == 'follow']
print(f_.pivot_table(index=['src', 'bars'], columns='group', values=['mean_signed_ret', 'pct_right_way']).round(3).to_string())
print(f_[f_.group != 'random'][['src', 'group', 'bars', 'vs_random_ret', 'p']].round(3).to_string(index=False))
bk = R[b]
print('bucket tests', len(bk), 'min q', bk.q_bh_buckets.min().round(3))
print(bk.pivot_table(index=['src', 'bucket'], columns='metric', values='vs_random').round(2).to_string())
print(bk[bk.metric == 'ret_4h'][['src', 'bucket', 'n', 'days']].to_string(index=False))
print(bk.sort_values('p').head(12)[['src', 'bucket', 'metric', 'n', 'value', 'vs_random', 'p', 'q_bh_buckets']].round(3).to_string(index=False))
print(R[R.table == 'trend_random'][['src', 'bucket', 'bars', 'n', 'mean_signed_ret', 'pct_right_way']].round(3).to_string(index=False))
