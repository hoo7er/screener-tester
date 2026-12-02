"""FORWARD F1-F4 (OPTIONS-MARKET family, pre-registered 2026-11-30 PT, LEDGER 'OPTIONS-MARKET forward family F1-F4'; written 2026-12-02 from that frozen
text when the first logger file appeared, committed BEFORE any signal was scored).
Data: Drive screener_results/options_flow/flow_YYYY-MM-DD.csv.gz (colab_options_flow_logger.py; 3-60 DTE, 30 strikes, calls + puts; 49 tickers + SPY / QQQ).
Features from day t's file (known after day t's close) give a signal for day t+1 = the next trading day in data/bars. Universe = the 49 (SPY / QQQ excluded).
- F1 U = sum(call volume) / sum(call OI) - sum(put volume) / sum(put OI); universe top 20 % -> LONG, bottom 20 % -> SHORT.
- F2 put / call volume ratio (sum put volume / sum call volume) vs the ticker's own prior 20 LOGGED days: z <= -1.5 -> LONG, z >= +1.5 -> SHORT
  (z = (x - mean) / std of the prior 20 logged values; fewer than 20 prior logged days = warm-up, no signal).
- F3 skew = IV of the put nearest |delta| 0.25 minus IV of the call nearest delta 0.25, both from the nearest expiration with DTE >= 20;
  change vs the prior LOGGED day; universe top 20 % (skew rising) -> SHORT, bottom 20 % -> LONG.
- F4 (not directional) net = (sum(call gamma x OI) - sum(put gamma x OI)) x 100 x spot. Test: net < 0 tickers have a higher P1 'either side hit' rate than net > 0
  (two-proportion z, one-sided), reported alongside.
Scoring: P1 = +/-1.5 % within 16 fifteen-min bars from the close of the 15-min bar ending 07:00 PT on day t+1 (repo data/bars), same session (cut at the close),
right-first vs wrong-first (same bar = neither), vs ALL tickers same day same side (edge = (right - wrong) - baseline (right - wrong), as checklist_v2_fwd.py).
S5 = 5-day share excess: day t+1 open (first regular bar) to the close of day t+5 (trading days), side x (return - equal-weight universe return).
Decision ONLY at >= 60 signal days AND >= 100 signals per feature: day-clustered one-sided sign-flip for F1-F3 x {P1 edge, S5 excess} (6 tests), BH q < 0.10.
A pass also needs right-first > wrong-first in absolute terms (P1) or mean S5 > 0.10 % (shares). Missing logger days are absent (no backfill).
Readings written into the code where the frozen text is silent (none changes a rule): 'top / bottom 20 %' = round(0.2 x N) tickers by rank among tickers with a
defined feature (ties by ticker name); a ticker with zero call or put OI (F1) / zero call volume (F2) has no feature that day; 'mean S5 net > 0.10 %' is read as the
mean S5 excess (S5's defined quantity) > 0.10 % (= H18's round-trip share cost); the P1 window is pending until 16 bars or the session close exist.
Usage: python -I flow_fwd.py <flow_dir> <data_dir with bars/> <out_csv>      |   python -I flow_fwd.py --selftest
Outputs <out_csv> (summary) and <out>_signals.csv. Read-only; never used for tuning."""
import sys, glob, os, numpy as np, pandas as pd
PT = 'America/Los_Angeles'; IDX = ('SPY', 'QQQ'); FLIPS = 20000


def feats(fl):
    """fl = one day's flow rows -> DataFrame per ticker: U, pcr, skew, gnet."""
    out = []
    for tk, g in fl[~fl.ticker.isin(IDX)].groupby('ticker'):
        c, p = g[g.side == 'CALL'], g[g.side == 'PUT']
        coi, poi, cv, pv = c.oi.sum(), p.oi.sum(), c.volume.sum(), p.volume.sum()
        U = cv / coi - pv / poi if coi > 0 and poi > 0 else np.nan
        pcr = pv / cv if cv > 0 else np.nan
        skew = np.nan; e = g[g.dte >= 20]
        if len(e):
            ex = e.loc[e.dte == e.dte.min()]; ce, pe = ex[(ex.side == 'CALL') & ex.delta.notna()], ex[(ex.side == 'PUT') & ex.delta.notna()]
            if len(ce) and len(pe):
                ci = ce.iloc[(ce.delta - 0.25).abs().argsort(kind='stable').iloc[0]]; pi = pe.iloc[(pe.delta.abs() - 0.25).abs().argsort(kind='stable').iloc[0]]
                skew = pi.iv - ci.iv
        spot = g.underlying.dropna().iloc[0] if g.underlying.notna().any() else np.nan
        gnet = ((c.gamma * c.oi).sum() - (p.gamma * p.oi).sum()) * 100 * spot
        out.append(dict(ticker=tk, U=U, pcr=pcr, skew=skew, gnet=gnet))
    return pd.DataFrame(out)


def extremes(s, hi_side, lo_side):
    s = s.dropna(); n = int(round(0.2 * len(s)))
    if n == 0: return {}
    r = s.reset_index().sort_values([s.name, 'ticker'], ascending=[False, True])
    top, bot = r.ticker.iloc[:n], r.sort_values([s.name, 'ticker'], ascending=[True, True]).ticker.iloc[:n]
    both = set(top) & set(bot)                      # only possible with heavy ties: such a ticker gets no signal
    return {**{t: hi_side for t in top if t not in both}, **{t: lo_side for t in bot if t not in both}}


def build_signals(F):
    """F = {date: feats df} -> rows (feature, t, ticker, side)."""
    days = sorted(F); rows = []
    for i, t in enumerate(days):
        f = F[t].set_index('ticker')
        for tk, sd in extremes(f.U.rename('U'), 1, -1).items(): rows.append(dict(feature='F1', t=t, ticker=tk, side=sd, value=f.at[tk, 'U']))
        if i >= 20:
            hist = pd.concat([F[d].set_index('ticker').pcr.rename(d) for d in days[i - 20:i]], axis=1)
            cnt = hist.notna().sum(axis=1); mu, sdv = hist.mean(axis=1), hist.std(axis=1, ddof=1)
            z = ((f.pcr - mu) / sdv).where((cnt >= 20) & (sdv > 1e-9 * mu.abs().clip(lower=1e-12)))   # flat history (std ~ 0) -> no z
            for tk, zv in z.dropna().items():
                if zv <= -1.5: rows.append(dict(feature='F2', t=t, ticker=tk, side=1, value=zv))
                elif zv >= 1.5: rows.append(dict(feature='F2', t=t, ticker=tk, side=-1, value=zv))
        if i >= 1:
            ch = (f['skew'] - F[days[i - 1]].set_index('ticker')['skew']).rename('dskew')
            for tk, sd in extremes(ch, -1, 1).items(): rows.append(dict(feature='F3', t=t, ticker=tk, side=sd, value=ch[tk]))
        for tk, gv in f.gnet.dropna().items():
            if gv != 0: rows.append(dict(feature='F4', t=t, ticker=tk, side=0, value=gv))
    return pd.DataFrame(rows, columns=['feature', 't', 'ticker', 'side', 'value'])


def load_bars(D):
    b = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/bars/*.csv.gz'))], ignore_index=True)
    b['start'] = pd.to_datetime(b.time, utc=True).dt.tz_convert(PT); m = b.start.dt.hour * 60 + b.start.dt.minute
    b = b[(m >= 390) & (m < 780)].sort_values(['ticker', 'start']).drop_duplicates(['ticker', 'start']); b['date'] = b.start.dt.strftime('%Y-%m-%d')
    b['m'] = b.start.dt.hour * 60 + b.start.dt.minute
    return b


def p1_table(b, dates_last):
    """Per (date, ticker): up-first / down-first / either-hit for +/-1.5 % in 16 bars after the bar ending 07:00 PT; NaN = pending / no bar."""
    rows = []
    for (d, tk), g in b.groupby(['date', 'ticker']):
        g = g.reset_index(drop=True); j = np.flatnonzero(g.m.values == 405)
        if not len(j): continue
        j = j[0]; p0 = g.Close[j]; w = g.iloc[j + 1:j + 17]
        complete = len(w) >= 16 or d < dates_last          # a finished session counts as complete (cut at the close)
        up = (w.High >= p0 * 1.015).values; dn = (w.Low <= p0 * 0.985).values
        ju = np.argmax(up) if up.any() else 999; jd = np.argmax(dn) if dn.any() else 999
        if not complete and ju == 999 and jd == 999: continue
        rows.append(dict(date=d, ticker=tk, up1=float(ju < jd), dn1=float(jd < ju), hit=float(up.any() or dn.any())))
    return pd.DataFrame(rows, columns=['date', 'ticker', 'up1', 'dn1', 'hit'])


def score(S, b, univ):
    dates = sorted(b.date.unique()); last = dates[-1] if dates else ''
    O = b.groupby(['date', 'ticker']).Open.first().unstack(); C = b.groupby(['date', 'ticker']).Close.last().unstack()
    O, C = O[[t for t in univ if t in O]], C[[t for t in univ if t in C]]
    P = p1_table(b[b.ticker.isin(univ)], last).set_index(['date', 'ticker'])
    base = P.groupby('date')[['up1', 'dn1']].mean()
    out = []
    for r in S.itertuples():
        nx = [d for d in dates if d > r.t]; row = dict(feature=r.feature, t=r.t, ticker=r.ticker, side=r.side, value=r.value)
        if not nx: out.append({**row, 'status': 'pending'}); continue
        d1 = nx[0]; row['day'] = d1
        if (d1, r.ticker) in P.index:
            q = P.loc[(d1, r.ticker)]; row['hit'] = q.hit
            if r.side != 0:
                R, W = (q.up1, q.dn1) if r.side > 0 else (q.dn1, q.up1); bR, bW = (base.at[d1, 'up1'], base.at[d1, 'dn1']) if r.side > 0 else (base.at[d1, 'dn1'], base.at[d1, 'up1'])
                row.update(R1=R, W1=W, P1_edge=100 * ((R - W) - (bR - bW)))
        if r.side != 0 and len(nx) >= 5 and r.ticker in C:
            e, x = nx[0], nx[4]; ret = (C.at[x, r.ticker] / O.at[e, r.ticker] - 1) * 100; ew = (C.loc[x] / O.loc[e] - 1).dropna().mean() * 100
            row.update(S5_ret=r.side * ret, S5_excess=r.side * (ret - ew))
        row['status'] = 'scored' if ('R1' in row or 'hit' in row) else 'pending'
        out.append(row)
    return pd.DataFrame(out)


def signflip(x, seed=7):
    x = x.dropna()
    if len(x) < 2: return np.nan
    s = np.random.default_rng(seed).choice([-1.0, 1.0], size=(FLIPS, len(x))); v = x.values
    return float((1 + ((s * v).mean(1) >= v.mean()).sum()) / (FLIPS + 1))


def bh(p, q=0.10):
    p = np.asarray(p, float); ok = ~np.isnan(p); res = np.zeros(len(p), bool)
    if not ok.any(): return res
    idx = np.flatnonzero(ok); ps = p[idx]; o = np.argsort(ps); m = len(ps); thr = q * np.arange(1, m + 1) / m; passed = ps[o] <= thr
    if passed.any(): k = np.max(np.flatnonzero(passed)); res[idx[o[:k + 1]]] = True
    return res


def summarize(R, n_logged):
    rows = []
    for f in ['F1', 'F2', 'F3']:
        z = R[R.feature == f] if len(R) else R; s1 = z[z.get('R1', pd.Series(dtype=float)).notna()] if len(z) and 'R1' in z else z.iloc[0:0]
        s5 = z[z.S5_excess.notna()] if len(z) and 'S5_excess' in z else z.iloc[0:0]
        sd = z.t.nunique() if len(z) else 0
        rows.append(dict(feature=f, signal_days=sd, signals=len(z), p1_scored=len(s1), right1st=100 * s1.R1.mean() if len(s1) else np.nan,
                         wrong1st=100 * s1.W1.mean() if len(s1) else np.nan, p1_edge=s1.P1_edge.mean() if len(s1) else np.nan,
                         p1_p=signflip(s1.groupby('day').P1_edge.mean()) if len(s1) else np.nan, s5_n=len(s5),
                         s5_excess=s5.S5_excess.mean() if len(s5) else np.nan, s5_p=signflip(s5.groupby('t').S5_excess.mean()) if len(s5) else np.nan,
                         pending=int((z.status == 'pending').sum()) if len(z) else 0))
    T = pd.DataFrame(rows); pv = np.r_[T.p1_p.values, T.s5_p.values]; bb = bh(pv)
    T['p1_bh'], T['s5_bh'] = bb[:3], bb[3:]
    T['decision'] = np.where((T.signal_days >= 60) & (T.signals >= 100), 'DECISION POINT', 'too early, no conclusion')
    T['pass_p1'] = (T.decision == 'DECISION POINT') & T.p1_bh & (T.right1st > T.wrong1st)
    T['pass_s5'] = (T.decision == 'DECISION POINT') & T.s5_bh & (T.s5_excess > 0.10)
    z = R[(R.feature == 'F4')] if len(R) else R; z = z[z.hit.notna()] if len(z) and 'hit' in z else z.iloc[0:0]
    neg, pos = (z[z.value < 0], z[z.value > 0]) if len(z) else (z, z)
    f4 = dict(feature='F4', signal_days=z.t.nunique() if len(z) else 0, signals=len(z), neg_n=len(neg), pos_n=len(pos),
              neg_hit=100 * neg.hit.mean() if len(neg) else np.nan, pos_hit=100 * pos.hit.mean() if len(pos) else np.nan)
    if len(neg) and len(pos):
        p_ = (neg.hit.sum() + pos.hit.sum()) / (len(neg) + len(pos)); se = np.sqrt(p_ * (1 - p_) * (1 / len(neg) + 1 / len(pos)))
        from math import erf
        zz = (neg.hit.mean() - pos.hit.mean()) / se if se > 0 else np.nan; f4['p_two_prop'] = 0.5 * (1 - erf(zz / np.sqrt(2))) if np.isfinite(zz) else np.nan
    T = pd.concat([T, pd.DataFrame([f4])], ignore_index=True); T['logged_days'] = n_logged
    return T


def selftest():
    rng = np.random.default_rng(0); tks = [f'T{i:02d}' for i in range(10)]; days = [d.strftime('%Y-%m-%d') for d in pd.bdate_range('2026-12-01', periods=27)]
    F = {}
    for k, d in enumerate(days):
        rows = []
        for i, tk in enumerate(tks):
            for side in ('CALL', 'PUT'):
                for dte, dl in ((7, 0.5), (21, 0.25), (21, 0.40), (35, 0.25)):
                    vol = 100.0 + (i if side == 'CALL' else 0) * 0; oi = 1000.0 + (10 * i if side == 'CALL' else 0); iv = 50.0
                    if tk == 'T00' and side == 'CALL': vol = 900.0                       # highest U -> F1 LONG
                    if tk == 'T09' and side == 'PUT': vol = 900.0                        # lowest U -> F1 SHORT
                    if tk == 'T05' and side == 'PUT' and k == 26: vol = 400.0             # put/call spike on the last day -> F2 SHORT
                    if tk == 'T05' and side == 'PUT' and k < 26: vol = 100.0 + (k % 3)    # some variance in the history
                    if tk == 'T03' and side == 'PUT' and dte == 21 and dl == 0.25: iv = 50.0 + (5.0 if k == 1 else 0.0)   # skew rises day 1 -> F3 SHORT
                    if tk == 'T03' and side == 'PUT' and dte == 35: iv = 99.0                                         # far expiry must be ignored
                    rows.append(dict(ticker=tk, side=side, dte=dte, volume=vol, oi=oi, iv=iv, delta=dl if side == 'CALL' else -dl,
                                     gamma=0.02 if side == 'CALL' else (0.05 if tk == 'T07' else 0.01), underlying=100.0))
        rows += [dict(ticker='SPY', side='CALL', dte=7, volume=1e6, oi=1.0, iv=10, delta=0.5, gamma=0.1, underlying=600.0)]
        F[d] = feats(pd.DataFrame(rows))
    assert 'SPY' not in set(F[days[0]].ticker)
    S = build_signals(F); a = S[(S.t == days[0])]
    f1 = a[a.feature == 'F1'].set_index('ticker').side      # call OI rises with i -> U falls with i (T00 / T09 planted extremes)
    assert dict(f1) == {'T00': 1, 'T01': 1, 'T09': -1, 'T08': -1}, dict(f1)
    assert extremes(pd.Series({'A': 1.0, 'B': 0.0, 'C': 0.0, 'D': 0.0, 'E': -1.0}, name='x').rename_axis('ticker'), 1, -1) == {'A': 1, 'E': -1}
    assert not len(S[(S.feature == 'F2') & (S.t < days[20])]), 'F2 warm-up'
    f2 = S[(S.feature == 'F2') & (S.t == days[26])]; assert list(f2.ticker) == ['T05'] and f2.side.iloc[0] == -1, f2
    f3 = S[(S.feature == 'F3') & (S.t == days[1]) & (S.ticker == 'T03')]; assert len(f3) and f3.side.iloc[0] == -1 and abs(f3.value.iloc[0] - 5.0) < 1e-9, f3
    assert not len(S[(S.feature == 'F3') & (S.t == days[0])]), 'F3 needs a prior day'
    f4 = S[(S.feature == 'F4') & (S.t == days[0])].set_index('ticker').value; assert f4['T07'] < 0 and f4['T00'] > 0
    assert abs(f4['T00'] - (0.02 * 4000 - 0.01 * 4000) * 100 * 100) < 1e-6
    # bars: day t+1 = days[1]; T00 rises 2 % in bar 3 after 07:00 -> right-first for LONG; T09 rises too -> wrong-first for SHORT
    bars = []
    for k, d in enumerate(days[:8]):
        for tk in tks:
            for j in range(26):
                ts = pd.Timestamp(f'{d} 06:30', tz=PT) + pd.Timedelta(minutes=15 * j); px = 100.0 + k
                hi, lo = px * 1.001, px * 0.999
                if k == 1 and tk in ('T00', 'T09') and j == 4: hi = px * 1.02
                if k == 1 and tk == 'T02' and j == 0: lo = px * 0.98                 # 06:30 bar, before entry -> ignored
                bars.append(dict(time=ts.tz_convert('UTC').isoformat(), Open=px, High=hi, Low=lo, Close=px, Volume=1, ticker=tk))
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        os.makedirs(f'{td}/bars'); pd.DataFrame(bars).to_csv(f'{td}/bars/x.csv.gz', index=False); b = load_bars(td)
    R = score(S[S.t <= days[2]], b, tks)
    r0 = R[(R.feature == 'F1') & (R.t == days[0]) & (R.ticker == 'T00')].iloc[0]; assert r0.day == days[1] and r0.R1 == 1 and r0.W1 == 0
    r9 = R[(R.feature == 'F1') & (R.t == days[0]) & (R.ticker == 'T09')].iloc[0]; assert r9.R1 == 0 and r9.W1 == 1
    base_up = 2 / 10; assert abs(r0.P1_edge - 100 * (1 - base_up)) < 1e-9, r0.P1_edge     # baseline LONG (R-W) = 0.2 - 0
    exp = ((101 + 4) / (101) - 1) * 100; assert abs(r0.S5_ret - exp) < 1e-9 and abs(r0.S5_excess) < 1e-9   # every ticker same path -> excess 0
    assert R[(R.feature == 'F4') & (R.t == days[0])].hit.sum() == 2
    rl = score(S[S.t == days[7]], b, tks); assert (rl.status == 'pending').all()                            # no t+1 yet
    T = summarize(R, 3); assert (T.decision.iloc[:3] == 'too early, no conclusion').all()
    assert list(bh([0.01, 0.04, 0.5, np.nan])) == [True, True, False, False]
    print('flow_fwd selftest OK')


if __name__ == '__main__':
    if sys.argv[1] == '--selftest': selftest(); sys.exit()
    FD, D, OUT = sys.argv[1:4]
    files = sorted(glob.glob(f'{FD}/flow_*.csv.gz')); F = {os.path.basename(f)[5:15]: feats(pd.read_csv(f)) for f in files}
    S = build_signals(F); b = load_bars(D); univ = sorted(set().union(*[set(F[d].ticker) for d in F])) if F else []
    R = score(S, b, univ) if len(S) else pd.DataFrame()
    R.to_csv(OUT.replace('.csv', '_signals.csv'), index=False); T = summarize(R, len(F)); T.to_csv(OUT, index=False)
    print('logged days:', len(F), sorted(F)); print(T.T.to_string()); print(R.tail(30).to_string() if len(R) else 'no signals')
