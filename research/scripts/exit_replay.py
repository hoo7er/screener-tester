"""EXIT REPLAY on the live paper's recorded option quotes (owner OK 2026-12-22). DESCRIPTIVE: in-sample, ~3 weeks; any exit picked from it must go live as a new frozen paper set.
Entries = unique contracts entered by the plain (market-style, mid + 1/4 fill) rule sets, at their recorded entry_px and entry time. Quotes = paper/quotes_<day>.csv (5-min checks: bid, ask,
stock, session VWAP) plus paper/quotes_after_<day>.csv when present (logging added 2026-12-22, carries the contract after every rule set has exited).
Exit grid, fixed before looking at results: option stop on the bid {none, -10, -20, -30, -40 %} x profit target on the bid {none, +10, +15, +20, +30 %} x VWAP stop {off, on}
(VWAP stop = stock on the wrong side of session VWAP at a check). Every exit sells at that check's BID (the real fill, gaps included); otherwise flat at 12:45 PT at the bid.
A contract is RESOLVED for an exit if the exit fired, or the quotes reach 12:40 PT; otherwise it is unresolved (the log stopped when the paper sets had all exited).
Usage: python -I exit_replay.py <paper_dir> <out_dir>"""
import sys, os, glob, numpy as np, pandas as pd
PD, OUT = sys.argv[1:3]; os.makedirs(OUT, exist_ok=True)
T = pd.read_csv(f'{PD}/trades.csv'); T['rs'] = T.variant.astype(str).str.split(' ').str[0]
plain = T[T.ret_pct.notna() & ~T.rs.str.contains('m') & ~T.rs.str.match(r'^(P8|P9|P10|STP8|STP9|STP10)')]
E = plain.drop_duplicates(['day', 'symbol', 'entry_pt'])[['day', 'ticker', 'side', 'kind', 'symbol', 'entry_px', 'entry_pt']].copy()
E['t0'] = E.entry_pt.str[11:16]
Q = {}
for fp in sorted(glob.glob(f'{PD}/quotes_2*.csv')):
    d = os.path.basename(fp)[7:17]; q = pd.read_csv(fp)[['pt', 'symbol', 'bid', 'ask', 'stock', 'vwap']]
    fa = f'{PD}/quotes_after_{d}.csv'
    if os.path.exists(fa):
        a = pd.read_csv(fa)[['pt', 'symbol', 'bid', 'ask', 'stock']]; a['vwap'] = np.nan; q = pd.concat([q, a])
    Q[d] = q.drop_duplicates(['pt', 'symbol']).sort_values('pt')
STOPS = [None, -10, -20, -30, -40]; TGTS = [None, 10, 15, 20, 30]
rows = []
for e in E.itertuples():
    q = Q.get(e.day)
    if q is None: continue
    x = q[(q.symbol == e.symbol) & (q.pt > e.t0)]
    if x.empty: continue
    sg = 1 if e.side == 'CALL' else -1; last_pt = x.pt.iloc[-1]
    for st in STOPS:
        for tg in TGTS:
            for vw in (False, True):
                ret, why = None, None
                for r in x.itertuples():
                    if r.pt > '12:45': break
                    if not (r.bid == r.bid) or r.bid is None: continue
                    rr = (r.bid / e.entry_px - 1) * 100
                    if r.pt >= '12:45': ret, why = rr, 'flat 12:45'; break
                    if st is not None and rr <= st: ret, why = rr, 'stop'; break
                    if tg is not None and rr >= tg: ret, why = rr, 'target'; break
                    if vw and r.vwap == r.vwap and sg * (r.stock - r.vwap) < 0: ret, why = rr, 'vwap'; break
                if ret is None and last_pt >= '12:40':
                    b = x[(x.pt <= '12:45') & x.bid.notna()]
                    if len(b): ret, why = (b.bid.iloc[-1] / e.entry_px - 1) * 100, 'flat 12:45'
                rows.append(dict(day=e.day, symbol=e.symbol, stop=st if st is not None else 'none', target=tg if tg is not None else 'none', vwap_stop=vw,
                                 ret=ret, why=why, covered=last_pt >= '12:40'))
R = pd.DataFrame(rows); R.to_csv(f'{OUT}/exit_replay_rows.csv.gz', index=False)
n_c = R.drop_duplicates(['day', 'symbol']).covered.agg(['sum', 'size'])
g = R.groupby(['stop', 'target', 'vwap_stop'])
S = pd.DataFrame(dict(resolved=g.ret.apply(lambda s: s.notna().mean() * 100), mean_resolved=g.ret.mean(),
                      mean_covered=g.apply(lambda d: d[d.covered].ret.mean()), win_covered=g.apply(lambda d: (d[d.covered].ret > 0).mean() * 100),
                      days_pos_covered=g.apply(lambda d: (d[d.covered].groupby('day').ret.mean() > 0).sum()))).reset_index()
# stability: first half vs second half of the covered days
days = sorted(R[R.covered].day.unique()); h = set(days[:len(days) // 2])
S['covered_first_half'] = g.apply(lambda d: d[d.covered & d.day.isin(h)].ret.mean()).values
S['covered_second_half'] = g.apply(lambda d: d[d.covered & ~d.day.isin(h)].ret.mean()).values
S = S.sort_values('mean_covered', ascending=False); S.to_csv(f'{OUT}/exit_replay_summary.csv', index=False)
pd.set_option('display.width', 220)
print(f'contracts {R.drop_duplicates(["day","symbol"]).shape[0]}, covered to 12:40 PT: {int(n_c["sum"])} on {len(days)} days')
print(S.round(1).to_string(index=False))
