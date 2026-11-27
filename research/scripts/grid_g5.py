"""Stage B = grand grid G5 (pre-registered 2026-11-25 PT in LEDGER.md: ULTIMATE TEST + Amendments 1-4; rules frozen before any computation).
DATA: Schwab stock bars only (5 / 15 / 30-min, 1H built from 30-min, daily); option prices = Alpaca 5-min panel (the ONE non-Schwab input).
PERIOD 2026-03-10 .. 2026-11-20 (179 trading days), FIT = first 119, CHECK = last 60. Forward days (>= 2026-11-23) never used.
Steps (each caches to <work>):  features | options | grid | null | b2      Usage: python -I grid_g5.py <step> <data_dir> <work_dir> <repo_root> [args]
Implementation choices (written BEFORE any outcome was computed; see the ledger entry 'Stage B implementation notes'):
- 12 trigger families on CLOSED 5-min bars; non-directional families (squeeze fired, squeeze coiled, volume) are wildcards: a combo takes its direction from
  its directional members (all must agree); a combo of only non-directional members takes the sign of the 5-min squeeze momentum.
- Confirmation on 15m / 1H = the same families evaluated on the last CLOSED 15m / 1H bar (V2 -> price on the trade side of VWAP; checklist -> always true).
- Ranking = v2-style opp in the trade direction (as checklist_v2_fwd.py, 5-min step 6); atr rank per day. Gap filter gap_atr <= 1 always.
- Contracts picked at the open (panel); entry fill = first traded option bar at / after the signal bar close, same day before 12:45 PT, at its open (mid proxy).
- Exits ported from checklist_v2_options.sim (SL 2.5 bookkeeping, T+SL target limit, hold5 floor T+1+SL), -40 % catastrophe where no tighter stop;
  'day 2' = next trading day 12:45 PT. Net = raw - 0.25*spread - (0 if target limit fill else 0.5*spread) (monthly_sweetspot.py). Equal premium per trade.
- Monthly net = total net % / (trading days / 21). Months positive = calendar months of CHECK.
"""
import sys, os, glob, math, json, time, numpy as np, pandas as pd
STEP, DATA, WORK, REPO = sys.argv[1:5]
sys.path.insert(0, REPO)
import tester.core as core
def fast_wma(s, n):
    n = int(n); w = np.arange(1, n + 1, dtype=float); v = s.values.astype(float); out = np.full(len(v), np.nan)
    if len(v) >= n: out[n - 1:] = np.convolve(v, w[::-1], mode='valid') / w.sum()
    return pd.Series(out, index=s.index)
core.wma = fast_wma
NY = 'America/New_York'; FAR = pd.Timestamp('2030-01-01', tz=NY); P0D, P1D = '2026-03-10', '2026-11-20'
os.makedirs(WORK, exist_ok=True)
FAM = ['sqfire', 'coiled', 'mom', 'momturn', 'ribbon', 'pxv', 'vwap', 'v2', 'orb', 'rs', 'vol', 'chk']
NONDIR = {'sqfire', 'coiled', 'vol'}
ESL = list(range(6, 37))            # option slots (5-min bar starts 10:00 .. 12:30 ET) = signal bar ends 07:00 .. 09:30 PT
EXITS = [('VWAP stop + hold5', dict(vwap=True, S_=40, hold5=True)), ('T15/S20', dict(T=15, S_=20)), ('T20/S25', dict(T=20, S_=25)),
         ('trail10 after +15', dict(trail=True, S_=40)), ('0.25xATR10 stock stop + hold5', dict(atr=True, S_=40, hold5=True))]
EXN = [f'{a} | {b}' for a, _ in EXITS for b in ['flat 12:45 PT day 0', 'time stop day 2 12:45 PT']]
CTY = [('A', 'ATM'), ('A', 'd30'), ('B', 'ATM')]
def log(*a): print(time.strftime('%H:%M:%S'), *a, flush=True)
def read_all(pat):
    return pd.concat([pd.read_csv(f, compression='gzip') for f in sorted(glob.glob(pat))], ignore_index=True)
def trading_days():
    return json.load(open(f'{WORK}/days.json'))

# ------------------------------------------------------------------ features
def step_features():
    s5 = read_all(f'{DATA}/s5/schwab5_*.csv.gz'); s15 = read_all(f'{DATA}/s15/schwab15_*.csv.gz'); s30 = read_all(f'{DATA}/s30/schwab30_*.csv.gz')
    for d in (s5, s15, s30):
        d['ts'] = pd.to_datetime(d.timestamp, utc=True).dt.tz_convert(NY)
    dl = pd.read_csv(f'{DATA}/schwab_daily.csv.gz', compression='gzip').sort_values(['ticker', 'date'])
    uni = pd.read_csv(f'{DATA}/universe_g5.csv'); CORE = set(uni[uni.group == 'core49'].ticker)
    days_all = sorted(s5[s5.ticker == 'SPY'].ts.dt.date.astype(str).unique())
    PER = [d for d in days_all if P0D <= d <= P1D]; nf = (2 * len(PER)) // 3
    json.dump(dict(all=days_all, period=PER, fit=PER[:nf], chk=PER[nf:]), open(f'{WORK}/days.json', 'w'))
    log('period', len(PER), 'fit', nf, PER[nf - 1], 'chk', PER[nf], PER[-1])
    # daily (Schwab): atr% (14d TR mean / close, known before the day), sma20, hv20, ATR10 ($), (H-L)/C 14d mean % for V2, gap
    dd = {}
    for tk, g in dl.groupby('ticker'):
        g = g.set_index('date'); pc = g.close.shift(1)
        tr = pd.concat([g.high - g.low, (g.high - pc).abs(), (g.low - pc).abs()], axis=1).max(axis=1)
        dd[tk] = pd.DataFrame({'prev_close': pc, 'open_d': g.open, 'atr': (tr.rolling(14).mean() / g.close * 100).shift(1), 'sma20': g.close.rolling(20).mean().shift(1),
                               'hv20': np.log(g.close).diff().rolling(20).std().shift(1) * math.sqrt(252), 'atr10': tr.rolling(10).mean().shift(1),
                               'atrhl': ((g.high - g.low) / g.close * 100).rolling(14).mean().shift(1)})
    spyd = dd['SPY']; spygap = ((spyd.open_d / spyd.prev_close - 1) * 100).abs() >= 1.0
    json.dump({k: bool(v) for k, v in spygap.items()}, open(f'{WORK}/spygap.json', 'w'))
    # SPY return since the open at every 5-min bar end
    sp = s5[s5.ticker == 'SPY'].sort_values('ts'); sp = sp[(sp.ts.dt.hour * 60 + sp.ts.dt.minute >= 570)]
    SPYR = pd.Series((sp.close / sp.groupby(sp.ts.dt.date).open.transform('first') - 1).values * 100, index=sp.ts + pd.Timedelta(minutes=5))
    agg = {'Open': 'first', 'High': 'max', 'Low': 'min', 'Close': 'last', 'Volume': 'sum'}
    rows, grids = [], {}
    tks = sorted(set(s5.ticker) - {'SPY', 'QQQ'})
    def htf_extra(a, dsrc, minutes):
        """per HTF bar: its own day's VWAP at the bar end, ORB side, RS vs SPY, volume vs prior-20 average"""
        return a
    for ti, tk in enumerate(tks):
        g5 = s5[s5.ticker == tk].drop_duplicates('ts').set_index('ts').sort_index()[['open', 'high', 'low', 'close', 'volume']].rename(columns=str.capitalize)
        g5 = g5[(g5.index.hour * 60 + g5.index.minute >= 570) & (g5.index.hour * 60 + g5.index.minute < 960)]
        g15 = s15[s15.ticker == tk].drop_duplicates('ts').set_index('ts').sort_index()[['open', 'high', 'low', 'close', 'volume']].rename(columns=str.capitalize)
        g30 = s30[s30.ticker == tk].drop_duplicates('ts').set_index('ts').sort_index()[['open', 'high', 'low', 'close', 'volume']].rename(columns=str.capitalize)
        g15 = g15[(g15.index.hour * 60 + g15.index.minute >= 570) & (g15.index.hour * 60 + g15.index.minute < 960)]
        g30 = g30[(g30.index.hour * 60 + g30.index.minute >= 570) & (g30.index.hour * 60 + g30.index.minute < 960)]
        g60 = core.to_1h(g30)
        a5, a15, a60 = core.build_tf(g5, 5, FAR), core.build_tf(g15, 15, FAR), core.build_tf(g60, 60, FAR)
        if a5 is None or a15 is None or a60 is None or tk not in dd: log('skip', tk); continue
        # session VWAP / day open / ORB from 5-min bars, keyed by 5-min bar END
        d_ = g5.index.date; tp = (g5.High + g5.Low + g5.Close) / 3
        vw = (tp * g5.Volume).groupby(d_).cumsum() / g5.Volume.groupby(d_).cumsum().clip(lower=1)
        e5 = g5.index + pd.Timedelta(minutes=5)
        dopen = g5.Open.groupby(d_).transform('first')
        first6 = (g5.index.hour * 60 + g5.index.minute) < 600
        orh = g5.High.where(first6).groupby(d_).transform('max'); orl = g5.Low.where(first6).groupby(d_).transform('min')
        AUX = pd.DataFrame({'end': e5, 'vwap': vw.values, 'dopen': dopen.values, 'orh': orh.values, 'orl': orl.values}).set_index('end')
        AUX['spyr'] = SPYR.reindex(AUX.index).values
        def extra(a, g, minutes):
            a = a.copy(); en = a.end
            vol = g.Volume.values; vavg = pd.Series(vol).rolling(20).mean().shift(1).values
            ends = pd.DatetimeIndex([core.bar_end(t, minutes) for t in g.index])
            vm = pd.DataFrame({'end': ends, 'v': vol, 'vavg': vavg}).drop_duplicates('end').set_index('end')
            a['volok'] = (vm.v.reindex(en).values >= vm.vavg.reindex(en).values)
            x = AUX.reindex(en)
            a['vwap'] = x.vwap.values; a['dopen'] = x.dopen.values; a['orh'] = x.orh.values; a['orl'] = x.orl.values; a['spyr'] = x.spyr.values
            a['emin'] = en.dt.hour * 60 + en.dt.minute
            return a
        a5, a15, a60 = extra(a5, g5, 5), extra(a15, g15, 15), extra(a60, g60, 60)
        def fam_states(a, tf):
            sgn = lambda cond_up, cond_dn: np.where(cond_up, 1, np.where(cond_dn, -1, 0)).astype(np.int8)
            st = {}
            st['sqfire'] = ((a.fired <= 4) & (a.tight >= 4)).astype(np.int8).values
            st['coiled'] = a.sq.isin(['orange', 'red']).astype(np.int8).values
            st['mom'] = sgn(a.mcol == 'aqua', a.mcol == 'red'); st['momturn'] = sgn(a.mcol == 'yellow', a.mcol == 'blue')
            st['ribbon'] = sgn(a.rib == 'lime', a.rib == 'red'); st['pxv'] = sgn(a.pxv == 'above', a.pxv == 'below')
            st['vwap'] = sgn(a.close > a.vwap, a.close < a.vwap)
            orbok = a.emin >= 600
            st['orb'] = sgn(orbok & (a.close > a.orh), orbok & (a.close < a.orl))
            r = (a.close / a.dopen - 1) * 100
            st['rs'] = sgn(r > a.spyr, r < a.spyr)
            st['vol'] = a.volok.astype(np.int8).values
            return pd.DataFrame(st, index=a.index)
        F5 = fam_states(a5, 5); F15 = fam_states(a15, 15); F60 = fam_states(a60, 60)
        F15['v2'] = F15['vwap']; F60['v2'] = F60['vwap']; F15['chk'] = 2; F60['chk'] = 2
        # V2 event on 5-min bars (rule of vwap_fib.py): extended >= 0.5 x (H-L)/C 14d % earlier today, then low touches VWAP (<= x1.001) and closes above (CALL); mirror
        D = dd[tk]
        dstr = a5.end.dt.date.astype(str).values
        atrhl = D.atrhl.reindex(dstr).values
        C, L, H, V = a5.close.values, a5.low.values, a5.high.values, a5.vwap.values
        v2 = np.zeros(len(a5), np.int8)
        for sg in (1, -1):
            ext = False; prev = None
            for j in range(len(a5)):
                if dstr[j] != prev: ext = False; prev = dstr[j]
                if not np.isfinite(V[j]) or not np.isfinite(atrhl[j]): continue
                if ext and ((L[j] <= V[j] * 1.001) if sg > 0 else (H[j] >= V[j] * 0.999)) and sg * (C[j] - V[j]) > 0: v2[j] = sg if v2[j] == 0 else 0
                if sg * (C[j] / V[j] - 1) * 100 >= 0.5 * atrhl[j]: ext = True
        F5['v2'] = v2
        # checklist v2 (5-min step 6): 1H pxv above/inside, 1H momentum yellow (CALL) / blue (PUT), 15m ribbon, 15m momentum aqua/red, 5m fresh squeeze
        m15 = pd.merge_asof(a5[['end']], a15[['end', 'rib', 'mcol', 'sq', 'fired', 'tight', 'close']].rename(columns=lambda c: c if c == 'end' else c + '15'), on='end', direction='backward')
        m60 = pd.merge_asof(a5[['end']], a60[['end', 'pxv', 'mcol']].rename(columns=lambda c: c if c == 'end' else c + '60'), on='end', direction='backward')
        fr5 = ((a5.sq.isin(['orange', 'red'])) | ((a5.fired <= 4) & (a5.tight >= 4))).astype(int).values
        cc = (m60.pxv60.isin(['above', 'inside']).astype(int) + (m60.mcol60 == 'yellow').astype(int) + (m15.rib15 == 'lime').astype(int) + (m15.mcol15 == 'aqua').astype(int)).values + fr5
        pp = (m60.pxv60.isin(['below', 'inside']).astype(int) + (m60.mcol60 == 'blue').astype(int) + (m15.rib15 == 'red').astype(int) + (m15.mcol15 == 'red').astype(int)).values + fr5
        ok60 = m60.pxv60.notna().values & m15.rib15.notna().values
        F5['chk'] = np.where(ok60 & (cc >= 4) & (cc > pp), 1, np.where(ok60 & (pp >= 4) & (pp > cc), -1, 0)).astype(np.int8)
        # opp in each direction (core.CUR_W): chk/5, max(comp, fire timing) of the 15m squeeze /25, 15m momentum in direction, extension vs sma20, atr rank (per day, filled later)
        comp = m15.sq15.map({'orange': 25, 'red': 20, 'black': 10}).fillna(0).values
        real = m15.fired15.notna().values & (m15.tight15.values >= 4); fdv = m15.fired15.values
        firep = np.where(~real, 0, np.where(fdv <= 2, 25, np.where(fdv <= 4, 20, np.where(fdv <= 8, 10, 0))))
        timing = np.maximum(comp, firep) / 25
        sma = D.sma20.reindex(dstr).values; atrp = D.atr.reindex(dstr).values
        def oppd(dirn, chk):
            e = dirn * (C / sma - 1) * 100; ext_ = np.where(np.isnan(e), 0, np.where(e <= atrp, 15, np.where(e <= 2 * atrp, 8, 0)))
            mv = (m15.mcol15.values == ('aqua' if dirn > 0 else 'red')).astype(float)
            return core.CUR_W[0] * chk / 5 + core.CUR_W[1] * timing + core.CUR_W[2] * mv + core.CUR_W[3] * ext_ / 15
        opp_c, opp_p = oppd(1, cc), oppd(-1, pp)
        # confirmation states: last CLOSED 15m / 1H bar at the 5-min bar end
        c15 = pd.merge_asof(a5[['end']], F15.assign(end=a15.end), on='end', direction='backward')
        c60 = pd.merge_asof(a5[['end']], F60.assign(end=a60.end), on='end', direction='backward')
        emin = a5.emin.values; dmask = (emin >= 600) & (emin <= 750) & (dstr >= P0D) & (dstr <= P1D)
        out = pd.DataFrame({'ticker': tk, 'date': dstr, 'slot': (emin - 570) // 5, 'close': C, 'mom5': a5.mom.values, 'opp_c': opp_c, 'opp_p': opp_p,
                            'atr': atrp, 'gap_atr': ((D.open_d / D.prev_close - 1).abs() * 100 / D.atr).reindex(dstr).values, 'hv20': D.hv20.reindex(dstr).values,
                            'core': tk in CORE})
        for f in FAM:
            out['f5_' + f] = F5[f].values; out['f15_' + f] = c15[f].fillna(0).astype(np.int8).values; out['f60_' + f] = c60[f].fillna(0).astype(np.int8).values
        rows.append(out[dmask])
        # stock grids for exits: per day 78 bars (close, vwap, low, high, mcol)
        gg = pd.DataFrame({'d': dstr, 'slot': (a5.end.dt.hour * 60 + a5.end.dt.minute - 575).values // 5, 'c': C, 'vw': V, 'l': L, 'h': H, 'mc': a5.mcol.values})
        grids[tk] = gg
        if ti % 10 == 0: log('features', ti, tk)
    X = pd.concat(rows, ignore_index=True); X.to_pickle(f'{WORK}/features.pkl'); pd.to_pickle(grids, f'{WORK}/stockgrid.pkl')
    pd.to_pickle(dd, f'{WORK}/daily.pkl')
    log('features rows', len(X), 'tickers', X.ticker.nunique(), 'days', X.date.nunique())

# ------------------------------------------------------------------ options: grids + full return table
def sim(o_, h_, l_, c_, V, TI, cutj, s5, vww, xt, last, T=15, S_=20, trail=False, hold5=False, vwap=False, atr=False, flat0=False):
    """port of checklist_v2_options.sim on aligned paths (column 0 = entry bar)"""
    SL = 2.5; n = o_.shape[0]; e0 = o_[:, 0].copy(); acc = np.full(n, np.nan); done = np.isnan(e0); peak = e0.copy(); act = np.zeros(n, bool)
    tgt = e0 * (1 + (T + SL) / 100); flo = e0 * (1 + (T + 1 + SL) / 100); stp = e0 * (1 - S_ / 100) if S_ is not None else np.full(n, -np.inf)
    TG = np.zeros(n, bool)
    def close(m, px):
        nonlocal done
        acc[m] = (px[m] / e0[m] - 1) * 100 - SL; done |= m
    for j in range(int(np.nanmax(last)) + 1 if n else 0):
        a = ~done & V[:, j]
        if not a.any(): continue
        o, h, l, c = o_[:, j], h_[:, j], l_[:, j], c_[:, j]; later = j > 0
        if not flat0: m = a & TI[:, j] & later; close(m, o); a &= ~m
        if flat0: m = a & later & (j >= cutj) & (cutj >= 0); close(m, o); a &= ~m
        if hold5: m = a & act & ~s5[:, j] & later; close(m, o); a &= ~m
        rule = np.zeros(n, bool)
        if vwap: rule |= vww[:, j]
        if atr: rule |= xt[:, j]
        m = a & later & ~act & rule; close(m, o); a &= ~m
        lvl = stp.copy()
        if trail: lvl = np.where(act, np.maximum(lvl, peak * 0.9), lvl)
        if hold5: lvl = np.where(act, np.maximum(lvl, flo), lvl)
        m = a & (l <= lvl); fill = np.minimum(np.where(j == 0, e0, o), lvl); acc[m] = (fill[m] / e0[m] - 1) * 100 - SL; done |= m; a &= ~m
        th = a & ~act & (h >= tgt)
        if trail: act |= th
        elif hold5: sell = th & ~s5[:, j]; acc[sell] = T; TG |= sell; done |= sell; a &= ~sell; act |= th & s5[:, j]
        else: acc[th] = T; TG |= th; done |= th; a &= ~th
        peak = np.where(a, np.fmax(peak, h), peak)
        m = a & (j == last); close(m, c)
    return acc + SL, TG          # raw % (before costs), target-limit-fill flag

def step_options():
    DY = trading_days(); ALL = DY['all']; nxt = {d: ALL[i + 1] if i + 1 < len(ALL) else None for i, d in enumerate(ALL)}
    PER = DY['period']; DI = {d: i for i, d in enumerate(PER)}
    ct = read_all(f'{DATA}/contracts/panel_contracts_*.csv.gz'); ct = ct[ct.date.isin(PER)].dropna(subset=['symbol'])
    X = pd.read_pickle(f'{WORK}/features.pkl'); TK = sorted(X.ticker.unique()); TI_ = {t: i for i, t in enumerate(TK)}
    ct = ct[ct.ticker.isin(TI_)].reset_index(drop=True)
    ct['ctype'] = ct.profile.map({'A': 0, 'B': 2}) + ((ct.kind == 'd30') & (ct.profile == 'A')).astype(int)
    ct = ct[(ct.profile == 'A') | (ct.kind == 'ATM')].reset_index(drop=True)
    # DATA FIX (2026-11-26, found after the first run): for tickers with a later stock split the panel's strike targets came from split-ADJUSTED Schwab
    # prices while listed strikes are the real ones, so the 'nearest strike' was far from the target (CRWD, KLAC, BKNG, APH ...). Rule: a ticker-day whose
    # picked strike is > 10 % from its target in ANY of its contracts has no valid option data -> all its contracts are dropped (no trade).
    bad = (ct.strike / ct.target_strike - 1).abs() > 0.10; badtd = set(zip(ct.ticker[bad], ct.date[bad]))
    keep = np.array([(t, d) not in badtd for t, d in zip(ct.ticker, ct.date)]); log('dropped split-mismatch ticker-days', len(badtd), 'contract rows', int((~keep).sum()))
    ct = ct[keep].reset_index(drop=True)
    ct['side_i'] = (ct.side == 'PUT').astype(int); NR = len(ct); log('contract-days', NR)
    # option bars -> 156-slot grid (day 0 78 slots, next trading day 78 slots)
    O = np.full((NR, 156), np.nan, np.float32); H = O.copy(); L_ = O.copy(); C = O.copy(); VOL0 = np.zeros(NR, np.float64)
    key = {(r.date, r.symbol): i for i, r in enumerate(ct[['date', 'symbol']].itertuples(index=False))}
    for f in sorted(glob.glob(f'{DATA}/opt/optpanel_*.csv.gz')):
        ob = pd.read_csv(f, compression='gzip', usecols=['symbol', 'timestamp', 'open', 'high', 'low', 'close', 'volume', 'entry_date'])
        ob = ob[ob.entry_date.isin(PER)]
        ts = pd.to_datetime(ob.timestamp, utc=True).dt.tz_convert(NY); bd = ts.dt.date.astype(str).values
        ri = np.array([key.get((e, s), -1) for e, s in zip(ob.entry_date.values, ob.symbol.values)])
        day1 = np.array([b != e for b, e in zip(bd, ob.entry_date.values)]); nx_ok = np.array([(not d1) or (nxt.get(e) == b) for d1, e, b in zip(day1, ob.entry_date.values, bd)])
        sl = (ts.dt.hour * 60 + ts.dt.minute - 570).values // 5 + 78 * day1
        m = (ri >= 0) & nx_ok & (sl >= 0) & (sl < 156)
        O[ri[m], sl[m]] = ob.open.values[m]; H[ri[m], sl[m]] = ob.high.values[m]; L_[ri[m], sl[m]] = ob.low.values[m]; C[ri[m], sl[m]] = ob.close.values[m]
        np.add.at(VOL0, ri[m & ~day1], ob.volume.values[m & ~day1])
        log('option bars', os.path.basename(f), int(m.sum()))
    # stock grids per contract-day row (side-specific signals at the PRIOR closed stock bar)
    SG = pd.read_pickle(f'{WORK}/stockgrid.pkl'); DD = pd.read_pickle(f'{WORK}/daily.pkl')
    SC = np.full((NR, 156), np.nan, np.float32); SVW = SC.copy(); SLO = SC.copy(); SHI = SC.copy(); SMC = np.zeros((NR, 156), np.int8)
    for tk, g in SG.items():
        if tk not in TI_: continue
        g = g.assign(mcc=np.where(g.mc.values == 'aqua', 1, np.where(g.mc.values == 'red', 2, 0)).astype(np.int8)); byd = {d: x for d, x in g.groupby('d')}
        rows = np.where(ct.ticker.values == tk)[0]
        for i in rows:
            d = ct.date.iat[i]
            for k, dd_ in enumerate([d, nxt.get(d)]):
                x = byd.get(dd_)
                if x is None: continue
                s = x.slot.values + 78 * k; ok = (s >= 78 * k) & (s < 78 * (k + 1))
                SC[i, s[ok]] = x.c.values[ok]; SVW[i, s[ok]] = x.vw.values[ok]; SLO[i, s[ok]] = x.l.values[ok]; SHI[i, s[ok]] = x.h.values[ok]; SMC[i, s[ok]] = x.mcc.values[ok]
    sgn = np.where(ct.side_i.values == 0, 1, -1)
    # signal at option slot j uses stock bar j-1 (closed before the option bar opens)
    prevc = np.c_[np.full(NR, np.nan), SC[:, :-1]]; prevvw = np.c_[np.full(NR, np.nan), SVW[:, :-1]]; prevmc = np.c_[np.zeros(NR, np.int8), SMC[:, :-1]]
    VWW = (sgn[:, None] * (prevc - prevvw)) < 0
    S5 = np.where(sgn[:, None] > 0, prevmc == 1, prevmc == 2); del SMC, prevmc
    atr10 = np.array([DD[t].atr10.get(d, np.nan) if t in DD else np.nan for t, d in zip(ct.ticker.values, ct.date.values)])
    hv20 = np.array([DD[t].hv20.get(d, np.nan) if t in DD else np.nan for t, d in zip(ct.ticker.values, ct.date.values)])
    slots = np.arange(156); bdg = (slots >= 78).astype(int); mng = 570 + (slots % 78) * 5
    TIg = (bdg == 1) & (mng >= 945); CUTg = (bdg > 0) | (mng >= 945)
    K = ct.strike.values.astype(float); Tm = np.maximum((pd.to_datetime(ct.listed_expiry.fillna(ct.expiry)) - pd.to_datetime(ct.date)).dt.days.values, 1) / 365 + 0.25 / 365
    NE = len(ESL); RAW = np.full((NR, NE, len(EXN)), np.nan, np.float32); TGT = np.zeros((NR, NE, len(EXN)), bool); IVOK = np.zeros((NR, NE), bool); FILL = np.zeros((NR, NE), bool)
    from scipy.stats import norm
    for ei, e in enumerate(ESL):
        # first traded option bar at / after slot e on day 0 before 12:45 PT (slot 75)
        Vd = ~np.isnan(O[:, e:75]); has = Vd.any(1); f0 = np.where(has, e + Vd.argmax(1), -1)
        S0 = SC[:, e - 1]; P = S0
        rows = np.where(has & np.isfinite(S0))[0]; FILL[rows, ei] = True
        Lmax = 156 - e
        for c0 in range(0, len(rows), 30000):
            R = rows[c0:c0 + 30000]; f = f0[R]; idx = f[:, None] + np.arange(Lmax)[None, :]; okc = idx < 156; idx = np.minimum(idx, 155)
            g = lambda A: np.take_along_axis(A[R], idx, 1)
            o_, h_, l_, c_ = g(O), g(H), g(L_), g(C)
            for A in (o_, h_, l_, c_): A[~okc] = np.nan
            V = ~np.isnan(o_); last = np.where(V.any(1), Lmax - 1 - np.argmax(V[:, ::-1], 1), -1)
            TI = TIg[idx] & okc; cutm = CUTg[idx] & okc & V; cutj = np.where(cutm.any(1), cutm.argmax(1), -1)
            s5 = g(S5); vww = g(VWW)
            # 0.25 x ATR10 stock stop: any stock bar from the signal bar's next bar (slot e) up to the bar before this option bar breached
            sg = sgn[R][:, None]; lvl = (P[R] - sg[:, 0] * 0.25 * atr10[R])[:, None]
            lo_all = np.where(sg > 0, SLO[R], -SHI[R]); br = (lo_all <= np.where(sg > 0, lvl, -lvl)); br[:, :e] = False
            cum = np.maximum.accumulate(br, axis=1); cum_prev = np.c_[np.zeros((len(R), 1), bool), cum[:, :-1]]
            xt = np.take_along_axis(cum_prev, idx, 1) & okc
            for xi, (exn, kw) in enumerate(EXITS):
                for fi, fl in enumerate([True, False]):
                    raw, tg = sim(o_, h_, l_, c_, V, TI, cutj, s5, vww, xt, last, flat0=fl, **kw)
                    RAW[R, ei, xi * 2 + fi] = raw; TGT[R, ei, xi * 2 + fi] = tg
            # IV at the fill vs HV20 (Black-Scholes bisection, r 4.5 %)
            e0 = o_[:, 0].astype(float); S = P[R].astype(float); KK = K[R]; TT = Tm[R]; call = ct.side_i.values[R] == 0
            def bs(sig):
                d1 = (np.log(S / KK) + (0.045 + sig * sig / 2) * TT) / (sig * np.sqrt(TT)); d2 = d1 - sig * np.sqrt(TT)
                return np.where(call, S * norm.cdf(d1) - KK * np.exp(-0.045 * TT) * norm.cdf(d2), KK * np.exp(-0.045 * TT) * norm.cdf(-d2) - S * norm.cdf(-d1))
            lo, hi = np.full(len(R), 0.01), np.full(len(R), 5.0)
            for _ in range(50):
                mid = (lo + hi) / 2; up = bs(mid) < e0; lo = np.where(up, mid, lo); hi = np.where(up, hi, mid)
            iv = (lo + hi) / 2; iv[(iv < 0.02) | (iv > 4.9)] = np.nan
            IVOK[R, ei] = iv < hv20[R]
        log('slot', e, 'filled', len(rows))
    np.save(f'{WORK}/RAW.npy', RAW); np.save(f'{WORK}/TGT.npy', TGT); np.save(f'{WORK}/IVOK.npy', IVOK); np.save(f'{WORK}/FILL.npy', FILL)
    ct['vol0'] = VOL0; ct.to_pickle(f'{WORK}/contracts.pkl')
    log('options done', RAW.shape, 'nan share', float(np.isnan(RAW).mean()))

# ------------------------------------------------------------------ grid
def combos():
    from itertools import combinations
    out = [(f,) for f in FAM] + list(combinations(FAM, 2)) + list(combinations(FAM, 3))
    return out
CONF = ['none', '15m', '1H', '15m+1H']

def build_base(univ):
    """selection sets (trigger x confirm x entry time x liquidity): rows = (base id, feature row, rank within day), N = 5 max"""
    DY = trading_days(); PER = DY['period']; DI = {d: i for i, d in enumerate(PER)}
    X = pd.read_pickle(f'{WORK}/features.pkl')
    if univ == 'core49': X = X[X.core].reset_index(drop=True)
    X['di'] = X.date.map(DI).astype(int)
    # atr rank per day (known before the day) within the universe
    X['atr_rank'] = X.groupby(['date', 'slot']).atr.rank(pct=True).fillna(0.5)
    X['oppc'] = X.opp_c + core.CUR_W[4] * X.atr_rank; X['oppp'] = X.opp_p + core.CUR_W[4] * X.atr_rank
    # liquidity: A-ATM call+put option volume on the entry day; on-filter = median of the prior 20 trading days (>= 10 known) >= that day's universe median
    ct = pd.read_pickle(f'{WORK}/contracts.pkl'); a = ct[(ct.ctype == 0)].groupby(['ticker', 'date']).vol0.sum().reset_index()
    a = a[a.ticker.isin(set(X.ticker))]
    pv = a.pivot(index='date', columns='ticker', values='vol0').reindex(PER)
    med20 = pv.rolling(20, min_periods=10).median().shift(1); daymed = med20.median(axis=1)
    liq = med20.ge(daymed, axis=0) & med20.notna()
    X['liq'] = [bool(liq.at[d, t]) if t in liq.columns else False for d, t in zip(X.date, X.ticker)]
    X['gapok'] = X.gap_atr <= 1.0
    F = {tf: np.stack([X[f'{tf}_{f}'].values for f in FAM], 1).astype(np.int8) for tf in ['f5', 'f15', 'f60']}
    mom = np.sign(X.mom5.values).astype(np.int8)
    slot = X.slot.values; di = X.di.values; tki = pd.factorize(X.ticker)[0]
    out_rows, out_base, out_rank, out_dir, meta = [], [], [], [], []
    bid = 0
    for cb in combos():
        ix = [FAM.index(f) for f in cb]
        dirs = [f for f in cb if f not in NONDIR]
        def eval_tf(Ft):
            v = Ft[:, ix]
            dmask = np.array([f not in NONDIR for f in cb])
            nd_ok = (v[:, ~dmask] != 0).all(1) if (~dmask).any() else np.ones(len(v), bool)
            if dmask.any():
                dv = v[:, dmask]; up = (dv == 1).all(1) | False; dn = (dv == -1).all(1)
                if 'chk' in cb and Ft is not F['f5']:      # checklist has no HTF version (always true) -> do not let '2' break agreement
                    pass
                return nd_ok, up, dn
            return nd_ok, None, None
        ok5, up5, dn5 = eval_tf(F['f5'])
        if up5 is None: d5 = np.where(ok5, mom, 0)
        else: d5 = np.where(ok5 & up5, 1, np.where(ok5 & dn5, -1, 0))
        for conf in CONF:
            d = d5.copy()
            for tf in (['f15'] if conf in ('15m', '15m+1H') else []) + (['f60'] if conf in ('1H', '15m+1H') else []):
                v = F[tf][:, ix].astype(int)
                for k, f in enumerate(cb):
                    if f == 'chk': continue
                    if f in NONDIR: d = np.where(v[:, k] != 0, d, 0)
                    else: d = np.where(v[:, k] == d, d, 0)
            q = (d != 0) & X.gapok.values
            for liqon in (False, True):
                qq = q & (X.liq.values if liqon else True)
                opp = np.where(d > 0, X.oppc.values, X.oppp.values)
                for et in ('07:00 top', 'first bar 07:00-09:30'):
                    if et == '07:00 top':
                        r = np.where(qq & (slot == 6))[0]
                        if len(r):
                            o = np.lexsort((-opp[r], di[r])); r = r[o]
                            dd_ = di[r]; first = np.r_[True, dd_[1:] != dd_[:-1]]; grp = np.cumsum(first) - 1
                            start = np.r_[0, np.flatnonzero(first[1:]) + 1]; rk = np.arange(len(r)) - start[grp]
                    else:
                        r = np.where(qq)[0]
                        if len(r):
                            o = np.lexsort((slot[r], tki[r], di[r])); r = r[o]
                            key_ = di[r] * 10000 + tki[r]; fst = np.r_[True, key_[1:] != key_[:-1]]; r = r[fst]
                            o = np.lexsort((-opp[r], slot[r], di[r])); r = r[o]
                            dd_ = di[r]; first = np.r_[True, dd_[1:] != dd_[:-1]]; grp = np.cumsum(first) - 1
                            start = np.r_[0, np.flatnonzero(first[1:]) + 1]; rk = np.arange(len(r)) - start[grp]
                    if len(r):
                        keep = rk < 5; out_rows.append(r[keep]); out_rank.append(rk[keep].astype(np.int8)); out_base.append(np.full(int(keep.sum()), bid, np.int32))
                        out_dir.append(d[r[keep]].astype(np.int8))
                    meta.append(dict(base=bid, trigger='+'.join(cb), ntrig=len(cb), confirm=conf, entry=et, liquidity='on' if liqon else 'off'))
                    bid += 1
                    X_dir = None
        if bid % 400 == 0: log(univ, 'bases', bid)
    return X, np.concatenate(out_rows), np.concatenate(out_base), np.concatenate(out_rank), np.concatenate(out_dir), pd.DataFrame(meta)


# ------------------------------------------------------------------ aggregation (FIT selection, CHECK evaluation, controls, null)
SPS = [5.0, 6.5, 8.0, 10.0]
def net_of(raw, tg, sp):
    return raw - 0.25 * sp - np.where(tg, 0.0, 0.5 * sp)

class Ctx:
    def __init__(self, univ):
        self.univ = univ
        DY = trading_days(); self.PER = DY['period']; self.NF = len(DY['fit']); self.ND = len(self.PER)
        cache = f'{WORK}/base_{univ}.pkl'
        if os.path.exists(cache): X, rows, base, rank, dirs, meta = pd.read_pickle(cache)
        else:
            X, rows, base, rank, dirs, meta = build_base(univ); pd.to_pickle((X, rows, base, rank, dirs, meta), cache)
        self.X, self.rows, self.base, self.rank, self.dirs, self.meta = X, rows, base, rank, dirs, meta
        ct = pd.read_pickle(f'{WORK}/contracts.pkl'); self.ct = ct
        self.RAW = np.load(f'{WORK}/RAW.npy', mmap_mode='r'); self.TGT = np.load(f'{WORK}/TGT.npy', mmap_mode='r')
        self.IVOK = np.load(f'{WORK}/IVOK.npy'); self.FILL = np.load(f'{WORK}/FILL.npy')
        TK = sorted(X.ticker.unique()); self.TKI = {t: i for i, t in enumerate(TK)}; DI = {d: i for i, d in enumerate(self.PER)}
        # dense contract index [ticker, day, side, ctype]
        CI = np.full((len(TK), self.ND, 2, 3), -1, np.int64)
        m = ct.ticker.isin(self.TKI) & ct.date.isin(DI)
        c2 = ct[m]; CI[c2.ticker.map(self.TKI).values, c2.date.map(DI).values, c2.side_i.values, c2.ctype.values] = c2.index.values
        self.CI = CI
        self.xt = X.ticker.map(self.TKI).values; self.xd = X.di.values; self.xs = X.slot.values
        sg = json.load(open(f'{WORK}/spygap.json')); self.GAPDAY = np.array([sg.get(d, False) for d in self.PER])
        self.month = np.array([d[:7] for d in self.PER]); self.MON = sorted(set(self.month)); self.mi = np.array([self.MON.index(m) for m in self.month])
        # feature-row lookup for permutations / random control [ticker, day, slot]
        FR = np.full((len(TK), self.ND, 40), -1, np.int64); FR[self.xt, self.xd, self.xs] = np.arange(len(X)); self.FR = FR
        self.gapok = X.gapok.values; self.liq = X.liq.values
    def trades(self, dmap=None):
        """per selected row: day index (permuted if dmap), contract rows per ctype, slot index"""
        r = self.rows; t = self.xt[r]; d = self.xd[r] if dmap is None else dmap[self.xd[r]]; s = self.xs[r]; side = (self.dirs < 0).astype(int)
        cis = self.CI[t, d, side, :]          # (n, 3)
        return d, cis, s - 6
    def fit_table(self, dmap=None):
        """FIT metrics for every variant: base x N(1,3,5) x dayfilter x ctype x iv x exit"""
        d, cis, ei = self.trades(dmap); fit = d < self.NF
        B = len(self.meta); bucket = np.where(self.rank == 0, 0, np.where(self.rank < 3, 1, 2))
        key = (self.base * 3 + bucket)
        out = {}
        for c in range(3):
            ci = cis[:, c]; ok0 = (ci >= 0) & fit
            cc = np.where(ok0, ci, 0)
            fill = self.FILL[cc, ei] & ok0; iv = self.IVOK[cc, ei]
            raw = np.asarray(self.RAW[cc, ei, :]); tg = np.asarray(self.TGT[cc, ei, :])
            for x in range(len(EXN)):
                net8 = net_of(raw[:, x], tg[:, x], 8.0); okx = fill & np.isfinite(net8)
                for dfl in range(2):
                    okd = okx & (~self.GAPDAY[d] if dfl else True)
                    for ivon in range(2):
                        ok = okd & (iv if ivon else True); k = key[ok]
                        n = np.bincount(k, minlength=B * 3).reshape(B, 3); sm = np.bincount(k, weights=net8[ok], minlength=B * 3).reshape(B, 3)
                        dc = np.bincount(k * self.NF + d[ok], minlength=B * 3 * self.NF).reshape(B, 3, self.NF)
                        dcum = np.cumsum(dc, axis=1) > 0; days = dcum.sum(2)
                        out[(dfl, c, ivon, x)] = (np.cumsum(n, 1), np.cumsum(sm, 1), days)
        return out
    def select(self, tab, k=25, cap=3):
        recs = []
        for (dfl, c, ivon, x), (n, sm, days) in tab.items():
            for ni, N in enumerate([1, 3, 5]):
                good = np.where((n[:, ni] >= 150) & (days[:, ni] >= 40))[0]
                mon = sm[good, ni] / (self.NF / 21)
                recs.append(pd.DataFrame({'base': good, 'N': N, 'dayfilter': dfl, 'ctype': c, 'iv': ivon, 'exit': x, 'fit_n': n[good, ni], 'fit_days': days[good, ni],
                                          'fit_avg8': sm[good, ni] / n[good, ni], 'fit_month8': mon}))
        V = pd.concat(recs, ignore_index=True)
        V['trigger'] = self.meta.trigger.values[V.base.values]
        V = V.sort_values('fit_month8', ascending=False)
        sel = V.groupby('trigger', sort=False).head(cap).head(k)
        return V, sel
    def variant_trades(self, v, dmap=None):
        """all trades (FIT + CHECK) of one variant -> DataFrame"""
        m = (self.base == v.base) & (self.rank < v.N)
        r = self.rows[m]; d = self.xd[r] if dmap is None else dmap[self.xd[r]]; side = (self.dirs[m] < 0).astype(int)
        ci = self.CI[self.xt[r], d, side, v.ctype]; ei = self.xs[r] - 6; ok = ci >= 0; cc = np.where(ok, ci, 0)
        ok &= self.FILL[cc, ei]
        if v.iv: ok &= self.IVOK[cc, ei]
        if v.dayfilter: ok &= ~self.GAPDAY[d]
        raw = np.asarray(self.RAW[cc, ei, v.exit]); tg = np.asarray(self.TGT[cc, ei, v.exit]); ok &= np.isfinite(raw)
        return pd.DataFrame({'row': r[ok], 'di': d[ok], 'date': np.array(self.PER)[d[ok]], 'ticker': self.X.ticker.values[r[ok]], 'side': np.where(side[ok] == 0, 'CALL', 'PUT'),
                             'slot': self.xs[r[ok]], 'raw': raw[ok], 'tgt': tg[ok]})
    def control(self, v, T, rng):
        """random same-side control: per trade, a random ticker of the universe on the same day / entry bar, passing the same filters, same contract / exit"""
        out = np.full(len(T), np.nan); outt = np.zeros(len(T), bool)
        for i, (di, sl, sd) in enumerate(zip(T.di.values, T.slot.values, T.side.values)):
            cand = self.FR[:, di, sl]; cand = cand[cand >= 0]
            cand = cand[self.gapok[cand] & (self.liq[cand] if self.meta.liquidity.iat[v.base] == 'on' else True)]
            si = 0 if sd == 'CALL' else 1
            ci = self.CI[self.xt[cand], di, si, v.ctype]; cand, ci = cand[ci >= 0], ci[ci >= 0]
            ok = self.FILL[ci, sl - 6] & np.isfinite(np.asarray(self.RAW[ci, sl - 6, v.exit]))
            if v.iv: ok &= self.IVOK[ci, sl - 6]
            ci = ci[ok]
            if len(ci): j = rng.choice(ci); out[i] = self.RAW[j, sl - 6, v.exit]; outt[i] = self.TGT[j, sl - 6, v.exit]
        return out, outt

def sflip(dd, rng, nf=10000):
    dd = np.asarray(dd, float); dd = dd[~np.isnan(dd)]
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(nf, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / (nf + 1)

def describe(ctx, v, T):
    """full report for one variant (CHECK and FIT, all spreads)"""
    r = {}
    for part, m in [('fit', T.di < ctx.NF), ('chk', T.di >= ctx.NF)]:
        t = T[m]; nd = ctx.NF if part == 'fit' else ctx.ND - ctx.NF
        for sp in SPS:
            x = net_of(t.raw.values, t.tgt.values, sp); tag = f'{part}_{str(sp).replace(".0", "")}'
            r[f'{tag}_avg'] = x.mean() if len(x) else np.nan; r[f'{tag}_month'] = x.sum() / (nd / 21)
        x = net_of(t.raw.values, t.tgt.values, 8.0)
        r[f'{part}_n'] = len(t); r[f'{part}_days'] = t.date.nunique(); r[f'{part}_win8'] = 100 * (x > 0).mean() if len(x) else np.nan
        r[f'{part}_avgwin8'] = x[x > 0].mean() if (x > 0).any() else np.nan; r[f'{part}_avgloss8'] = x[x <= 0].mean() if (x <= 0).any() else np.nan
        mo = pd.Series(x).groupby(t.date.str[:7].values).sum()
        r[f'{part}_months'] = len(mo); r[f'{part}_months_pos'] = int((mo > 0).sum()); r[f'{part}_worst_month8'] = mo.min() if len(mo) else np.nan
        r[f'{part}_wo_top1pct_avg8'] = np.sort(x)[:-max(1, len(x) // 100)].mean() if len(x) > 1 else np.nan
    return r

def step_grid(univ, nperm=0, seed=2511):
    ctx = Ctx(univ); log(univ, 'bases', len(ctx.meta), 'selected rows', len(ctx.rows))
    t0 = time.time(); tab = ctx.fit_table(); log('fit table', round(time.time() - t0, 1), 's')
    V, sel = ctx.select(tab)
    V.head(5000).merge(ctx.meta, on=['base', 'trigger']).to_csv(f'{WORK}/fit_top5000_{univ}.csv.gz', index=False)
    log('variants passing the FIT size rule', len(V), '-> opened on CHECK', len(sel))
    rng = np.random.default_rng(seed); rows = []
    for v in sel.itertuples():
        T = ctx.variant_trades(v); r = dict(v._asdict()); r.update(ctx.meta.iloc[v.base].to_dict()); r.update(describe(ctx, v, T))
        Tc = T[T.di >= ctx.NF]
        craw, ctg = ctx.control(v, Tc, rng)
        a = pd.Series(net_of(Tc.raw.values, Tc.tgt.values, 8.0)).groupby(Tc.date.values).mean()
        b = pd.Series(net_of(craw, ctg, 8.0)).groupby(Tc.date.values).mean()
        dd = (a - b).dropna(); r['chk_vs_random8'] = dd.mean() if len(dd) else np.nan; r['p_vs_random'] = sflip(dd.values, rng)
        r['chk_random_avg8'] = np.nanmean(net_of(craw, ctg, 8.0)) if len(Tc) else np.nan
        rows.append(r)
    R = pd.DataFrame(rows)
    p = R.p_vs_random.fillna(1).values; o = np.argsort(p); q = np.empty(len(p)); q[o] = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    R['q_bh'] = np.minimum(q, 1)
    R.to_pickle(f'{WORK}/sel_{univ}.pkl'); pd.to_pickle(V[['base', 'N', 'dayfilter', 'ctype', 'iv', 'exit', 'fit_month8']], f'{WORK}/V_{univ}.pkl')
    log('selected 25 evaluated'); return R

def step_null(univ, nperm, seed):
    """date-shuffled control: every selection set's picks moved to other dates (within FIT and within CHECK), same pipeline -> best CHECK monthly net of the 25"""
    ctx = Ctx(univ); rng = np.random.default_rng(seed); out = []
    fn = f'{WORK}/null_{univ}_{seed}.csv'
    for p in range(nperm):
        dmap = np.r_[rng.permutation(ctx.NF), ctx.NF + rng.permutation(ctx.ND - ctx.NF)]
        tab = ctx.fit_table(dmap); V, sel = ctx.select(tab); vals = []
        for v in sel.itertuples():
            T = ctx.variant_trades(v, dmap); Tc = T[T.di >= ctx.NF]
            vals.append(net_of(Tc.raw.values, Tc.tgt.values, 8.0).sum() / ((ctx.ND - ctx.NF) / 21))
        out.append(dict(perm=p, seed=seed, best_chk_month8=max(vals) if vals else np.nan, median_chk_month8=float(np.median(vals)) if vals else np.nan,
                        best_fit_month8=sel.fit_month8.max() if len(sel) else np.nan))
        pd.DataFrame(out).to_csv(fn, index=False); log('null', univ, seed, p, out[-1])

if __name__ == '__main__':
    if STEP == 'features': step_features()
    elif STEP == 'options': step_options()
    elif STEP == 'grid': step_grid(sys.argv[5])
    elif STEP == 'null': step_null(sys.argv[5], int(sys.argv[6]), int(sys.argv[7]))
