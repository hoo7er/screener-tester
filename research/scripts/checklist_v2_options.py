"""OPTION-PRICE test of the checklist v2 top-5 picks (pre-registered 2026-11-23 PT, with the ATR10 amendments).
Usage: python -I v2_options.py <v2_picks_5min_dir> <bars_5min_dir> <mtf_feat.pkl> <out_dir>"""
import sys, glob, numpy as np, pandas as pd
from scipy.stats import norm
V5, B5, FTP, OUT = sys.argv[1:5]
NY = 'America/New_York'; CUT = '2025-12-30'; rng = np.random.default_rng(1123); L_ = 700; SL = 2.5; R_ = 0.045
t = pd.read_csv(f'{V5}/v2_contracts.csv').dropna(subset=['symbol']).reset_index(drop=True)
de = pd.to_datetime(t.decision_end, utc=True).dt.tz_convert(NY); N = len(t); sg = np.where(t.side == 'CALL', 1, -1); dates = t.date.astype(str).values; fit = dates < CUT
print('contract rows', N, flush=True)
ob = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{V5}/optv2_*.csv.gz'))], ignore_index=True)
ob['ts'] = pd.to_datetime(ob.timestamp, utc=True).dt.tz_convert(NY); ob = ob.sort_values(['symbol', 'ts']).drop_duplicates(['symbol', 'ts']); by = {s_: g for s_, g in ob.groupby('symbol')}
# stock: 5-min bars, session VWAP, daily ATR10, 5-min ATR14, 5-min momentum colour
st = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{B5}/stock5_*.csv.gz'))], ignore_index=True)
st['ts'] = pd.to_datetime(st.timestamp, utc=True).dt.tz_convert(NY); st = st.sort_values(['ticker', 'ts']).drop_duplicates(['ticker', 'ts'])
mm = st.ts.dt.hour * 60 + st.ts.dt.minute; st = st[(mm >= 570) & (mm < 960)].copy(); st['d'] = st.ts.dt.date
FT = pd.read_pickle(FTP)[['ticker', 'end', 'mcol']]
SB = {}
for tk, g in st.groupby('ticker'):
    g = g.copy(); g['end'] = g.ts + pd.Timedelta(minutes=5)
    tp = (g.high + g.low + g.close) / 3; g['vwap'] = (tp * g.volume).groupby(g.d).cumsum() / g.volume.groupby(g.d).cumsum().clip(lower=1)
    day = g.groupby('d').agg(h=('high', 'max'), l=('low', 'min'), c=('close', 'last')); pc = day.c.shift(1)
    tr = pd.concat([day.h - day.l, (day.h - pc).abs(), (day.l - pc).abs()], axis=1).max(axis=1); atr10 = tr.rolling(10).mean().shift(1)
    pc5 = g.close.shift(1); tr5 = pd.concat([g.high - g.low, (g.high - pc5).abs(), (g.low - pc5).abs()], axis=1).max(axis=1)
    g = g.merge(FT[FT.ticker == tk][['end', 'mcol']], on='end', how='left')
    SB[tk] = dict(end=g.end.dt.tz_convert('UTC').dt.tz_localize(None).values.astype('datetime64[ns]').astype(np.int64), h=g.high.values, l=g.low.values, c=g.close.values,
                  vw=g.vwap.values, atr10=g.d.map(atr10).values.astype(float), atr5=tr5.rolling(14).mean().values, mc=g.mcol.values)
print('stock ready', flush=True)
O = np.full((N, L_), np.nan); H = O.copy(); Lo = O.copy(); C = O.copy(); TIME = np.zeros((N, L_), bool); BD = np.zeros((N, L_), np.int8); MIN = np.zeros((N, L_), np.int16)
TSM = np.full((N, L_), np.iinfo(np.int64).max); VWW = np.zeros((N, L_), bool); MFL = np.zeros((N, L_), bool); STR5 = np.zeros((N, L_), bool); SRET = np.full((N, L_), np.nan)
RULES = ['ATR10 x0.25', 'ATR10 x0.5', 'ATR10 x1.0', '5m-ATR x2']; TRIG = np.full((N, len(RULES)), np.iinfo(np.int64).max); S0 = np.full(N, np.nan)
for i in range(N):
    x = by.get(t.symbol.iat[i]); sb = SB.get(t.ticker.iat[i])
    if x is None or sb is None: continue
    x = x[x.ts >= de.iat[i]]; mins = (x.ts.dt.hour * 60 + x.ts.dt.minute).values; x = x[(mins >= 570) & (mins < 960)]; mins = (x.ts.dt.hour * 60 + x.ts.dt.minute).values
    bd = np.busday_count(np.datetime64(de.iat[i].date()), x.ts.dt.date.values.astype('datetime64[D]')); cap = 2 if t.profile.iat[i] == 'A' else 7
    keep = (bd < cap) | ((bd == cap) & (mins <= 945)); x = x[keep]; bd = bd[keep]; mins = mins[keep]; n = min(len(x), L_)
    if n == 0: continue
    O[i, :n], H[i, :n], Lo[i, :n], C[i, :n] = x.open.values[:n], x.high.values[:n], x.low.values[:n], x.close.values[:n]
    TIME[i, :n] = (bd[:n] == cap) & (mins[:n] >= 945); BD[i, :n] = bd[:n]; MIN[i, :n] = mins[:n]
    tsn = x.ts.dt.tz_convert('UTC').dt.tz_localize(None).values.astype('datetime64[ns]').astype(np.int64)[:n]; TSM[i, :n] = tsn
    en = sb['end']; d0 = np.datetime64(de.iat[i].tz_convert('UTC').tz_localize(None)).astype('datetime64[ns]').astype(np.int64); p0 = np.searchsorted(en, d0, side='right') - 1
    if p0 < 0: continue
    s = sg[i]; q = np.searchsorted(en, tsn, side='right') - 1; cl = sb['c']; S0[i] = cl[p0]
    SRET[i, :n] = s * (cl[q] / cl[p0] - 1) * 100; VWW[i, :n] = s * (cl[q] - sb['vw'][q]) < 0
    mc = sb['mc'][q]; MFL[i, :n] = ~np.isin(mc, ['aqua', 'blue'] if s > 0 else ['red', 'yellow']); STR5[i, :n] = mc == ('aqua' if s > 0 else 'red')
    p1 = np.searchsorted(en, tsn[-1], side='right')
    if p1 > p0 + 1:
        adv = (sb['l'] if s > 0 else -sb['h'])[p0 + 1:p1]; P = cl[p0] * s; A, A5 = sb['atr10'][p0], sb['atr5'][p0]
        for r, L in enumerate([P - 0.25 * A, P - 0.5 * A, P - 1.0 * A, P - 2 * A5]):
            if np.isfinite(L):
                hit = adv <= L
                if hit.any(): TRIG[i, r] = en[p0 + 1:p1][hit.argmax()]
valid = ~np.isnan(O); nval = valid.sum(1)
# implied vol at entry (Black-Scholes, bisection) vs HV20
K = t.strike.values.astype(float); Tm = np.maximum((pd.to_datetime(t.listed_expiry.fillna(t.expiry)) - pd.to_datetime(t.date)).dt.days.values, 1) / 365 + 0.25 / 365
def bs(sig):
    d1 = (np.log(S0 / K) + (R_ + sig * sig / 2) * Tm) / (sig * np.sqrt(Tm)); d2 = d1 - sig * np.sqrt(Tm)
    return np.where(sg > 0, S0 * norm.cdf(d1) - K * np.exp(-R_ * Tm) * norm.cdf(d2), K * np.exp(-R_ * Tm) * norm.cdf(-d2) - S0 * norm.cdf(-d1))
e0 = O[:, 0]; lo_, hi_ = np.full(N, 0.01), np.full(N, 5.0)
for _ in range(60):
    mid = (lo_ + hi_) / 2; v = bs(mid); up = v < e0; lo_ = np.where(up, mid, lo_); hi_ = np.where(up, hi_, mid)
IV = np.where(np.isfinite(e0) & np.isfinite(S0), (lo_ + hi_) / 2, np.nan); IV[(IV < 0.02) | (IV > 4.9)] = np.nan
ivlt = IV < t.hv20.values
print('trades with path', int((nval > 0).sum()), 'IV<HV share', round(100 * np.nanmean(ivlt[nval > 0]), 1), flush=True)

def sim(R, T=15, S_=20, trail=False, hold5=False, stock=None, vwap=False, mom=False, nolose=False, flat0=False, atr=None):
    o_, h_, l_, c_ = O[R], H[R], Lo[R], C[R]; V = valid[R]; TI = TIME[R]; bd = BD[R]; mn = MIN[R]; n = len(R); last = nval[R] - 1
    e0 = o_[:, 0]; acc = np.full(n, np.nan); done = np.isnan(e0); peak = e0.copy(); act = np.zeros(n, bool); tgt = e0 * (1 + (T + SL) / 100); flo = e0 * (1 + (T + 1 + SL) / 100)
    stp = e0 * (1 - S_ / 100) if S_ is not None else np.full(n, -np.inf)
    xt = (TSM[R] >= TRIG[R, atr][:, None]) if atr is not None else None
    cutj = np.where((((bd > 0) | ((bd == 0) & (mn >= 945))) & V).any(1), np.argmax(((bd > 0) | ((bd == 0) & (mn >= 945))) & V, axis=1), -1)
    sr, vww, mfl, s5 = SRET[R], VWW[R], MFL[R], STR5[R]
    def close(m, px):
        nonlocal done
        acc[m] = (px[m] / e0[m] - 1) * 100 - SL; done |= m
    for j in range(int(last.max()) + 1 if n else 0):
        a = ~done & V[:, j]
        if not a.any(): continue
        o, h, l, c = o_[:, j], h_[:, j], l_[:, j], c_[:, j]; later = j > 0
        m = a & TI[:, j] & later; close(m, o); a &= ~m
        if flat0: m = a & later & (j >= cutj) & (cutj >= 0); close(m, o); a &= ~m
        if nolose: m = a & later & (j == cutj) & ~act & (o < e0); close(m, o); a &= ~m
        if hold5: m = a & act & ~s5[:, j] & later; close(m, o); a &= ~m
        rule = np.zeros(n, bool)
        if stock is not None: rule |= sr[:, j] <= -stock
        if vwap: rule |= vww[:, j]
        if mom: rule |= mfl[:, j]
        if xt is not None: rule |= xt[:, j]
        m = a & later & ~act & rule; close(m, o); a &= ~m
        lvl = stp.copy()
        if trail: lvl = np.where(act, np.maximum(lvl, peak * 0.9), lvl)
        if hold5: lvl = np.where(act, np.maximum(lvl, flo), lvl)
        m = a & (l <= lvl); fill = np.minimum(np.where(j == 0, e0, o), lvl); acc[m] = (fill[m] / e0[m] - 1) * 100 - SL; done |= m; a &= ~m
        th = a & ~act & (h >= tgt)
        if trail: act |= th
        elif hold5: sell = th & ~s5[:, j]; acc[sell] = T; done |= sell; a &= ~sell; act |= th & s5[:, j]
        else: acc[th] = T; done |= th; a &= ~th
        peak = np.where(a, np.fmax(peak, h), peak)
        m = a & (j == last); close(m, c)
    return acc
EX = {'T15/S20 (user)': {}, 'T15 hold while 5m fires, floor +16 (user)': dict(hold5=True), 'VWAP stop': dict(vwap=True, S_=40), 'momentum-flip stop': dict(mom=True, S_=40),
      'stock stop 1%': dict(stock=1.0, S_=40), 'no losing overnight': dict(nolose=True), 'flat 12:45 PT day 0': dict(flat0=True), 'trail10 after +15, no stop': dict(trail=True, S_=None),
      'VWAP stop + no losing overnight': dict(vwap=True, S_=40, nolose=True)}
for r, nm in enumerate(RULES):
    for cat, cn in [(None, 'no option stop'), (40, 'S40')]:
        for nl in [False, True]:
            EX[f'{nm} stock stop, {cn}{" + no losing overnight" if nl else ""}'] = dict(atr=r, S_=cat, nolose=nl)
def sflip(dd, nf=4000):
    dd = np.asarray(dd, float); dd = dd[~np.isnan(dd)]
    if len(dd) < 5: return np.nan
    s = rng.choice([-1.0, 1.0], size=(nf, len(dd))); return (1 + ((s * dd).mean(1) >= dd.mean()).sum()) / (nf + 1)
rows = []; OLD = t.rules.str.contains('old_live').values
for prof in ['A', 'B']:
    for con in ['ATM', 'd35']:
        R = np.where((t.profile.values == prof) & (t.contract.values == con) & (nval > 0) & ivlt)[0]
        for exn, kw in EX.items():
            acc = sim(R, **kw); v = np.full(N, np.nan); v[R] = acc; r5 = v - 2.5; r10 = v - 7.5; ok = ~np.isnan(v)
            for rule in ['v2', 'v2_step3x2', 'old_live']:
                inr = t.rules.str.contains(rule + r'(\||$)', regex=True).values if rule == 'v2' else t.rules.str.contains(rule).values
                r = dict(rule=rule, profile=prof, contract=con, exit=exn, primary=rule != 'old_live')
                for part, pm in [('all', np.ones(N, bool)), ('fit', fit), ('chk', ~fit)]:
                    m = ok & inr & pm; x5 = r5[m]
                    r[f'n_{part}'] = int(m.sum()); r[f'days_{part}'] = len(set(dates[m])); r[f'avg5_{part}'] = x5.mean() if len(x5) else np.nan; r[f'avg10_{part}'] = r10[m].mean() if m.any() else np.nan
                    if part != 'fit':
                        r[f'win_{part}'] = 100 * (x5 > 0).mean() if len(x5) else np.nan; r[f'avgwin_{part}'] = x5[x5 > 0].mean() if (x5 > 0).any() else np.nan
                        r[f'avgloss_{part}'] = x5[x5 <= 0].mean() if (x5 <= 0).any() else np.nan
                    if part == 'chk' and m.any():
                        r['p_profit_chk'] = sflip(pd.Series(x5).groupby(dates[m]).mean().values)
                        if rule != 'old_live':
                            mo = ok & OLD & pm
                            a_ = pd.Series(r5[m]).groupby(dates[m]).mean(); b_ = pd.Series(r5[mo]).groupby(dates[mo]).mean(); dd = (a_ - b_).dropna()
                            r['vs_old_chk'] = dd.mean(); r['p_vs_old_chk'] = sflip(dd.values)
                for y in ['2024', '2025', '2026']:
                    m = ok & inr & (pd.Series(dates).str[:4].values == y); r[f'avg5_{y}'] = r5[m].mean() if m.any() else np.nan
                rows.append(r)
        print('done', prof, con, flush=True)
G = pd.DataFrame(rows); pm = G.primary.values
pv = np.maximum(G.loc[pm, 'p_profit_chk'].fillna(1).values, G.loc[pm, 'p_vs_old_chk'].fillna(1).values); o = np.argsort(pv); q = np.empty(len(pv))
q[o] = np.minimum.accumulate((pv[o] * len(pv) / np.arange(1, len(pv) + 1))[::-1])[::-1]; G.loc[pm, 'q_bh'] = np.minimum(q, 1)
G['passes'] = pm & (G.avg5_fit > 0) & (G.avg5_chk > 0) & (G.avg10_fit > 0) & (G.avg10_chk > 0) & (G.n_chk >= 100) & (G.days_chk >= 30) & (G.vs_old_chk > 0) & (G.q_bh < 0.10)
G.to_csv(f"{OUT}/checklist_v2_options.csv", index=False)
pd.set_option('display.width', 280); pd.set_option('display.max_rows', 400)
c = ['rule', 'profile', 'contract', 'exit', 'n_all', 'win_all', 'avgwin_all', 'avgloss_all', 'avg5_all', 'avg10_all', 'avg5_fit', 'avg5_chk', 'vs_old_chk', 'q_bh', 'passes', 'avg5_2024', 'avg5_2025', 'avg5_2026']
print('variants', len(G), 'primary', int(pm.sum()), 'passes', int(G.passes.sum()), 'both periods > 0 at 5%', int((pm & (G.avg5_fit > 0) & (G.avg5_chk > 0)).sum()))
print(G[(G.rule != 'v2_step3x2') & (G.profile == 'A') & (G.contract == 'ATM')][c].round(1).to_string(index=False))
print(G[pm].sort_values('avg5_all', ascending=False)[c].head(20).round(1).to_string(index=False))
