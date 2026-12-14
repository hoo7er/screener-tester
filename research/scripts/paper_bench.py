"""Paper bench tables for the Screener Lab dashboard (descriptive scoreboard only; never a verdict, never fed back into any rule).
Reads the unattended paper test's results (branch paper-data: paper/trades.csv, paper/positions.json) and the rule-set list (VARIANTS) from
research/scripts/colab_paper_trader.py, and writes three CSVs:
  paper_strategies.csv  one row per rule set (all of them, also those with no trades yet): how it enters, executes and filters days, and its
                        closed trades, unfilled entries, open contracts, days traded, win %, avg / total return % (option, real Schwab bid / ask)
  paper_pairs.csv       each twin next to the rule set it was copied from (w = entries until 10:00, f = 5-min entries, m = buy mid / sell ask,
                        g = SPY+QQQ 0.5-5 % gap days only, P8 / P9 / P10 = order handling vs P0), same numbers side by side
  paper_trades.csv      the latest 400 closed / unfilled contract rows, newest first
Rows closed by a session outage ('left open overnight ...', or a same-day rule set closed on a later date: the trader did not run at the 12:45 close)
are flagged `outage` and kept out of the stats.
Usage: python -I paper_bench.py <colab_paper_trader.py> <paper_data_dir> <out_dir>"""
import ast, json, os, sys, datetime as dt
import pandas as pd

SRC, PD, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)

# --- rule sets, exactly as the trader defines them ---
src = open(SRC).read(); tree = ast.parse(src); code = ['import datetime as dt', 'SPY_GAP_SKIP = 1.0']
for n in tree.body:
    seg = ast.get_source_segment(src, n)
    if isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'VARIANTS' or (isinstance(t, ast.Subscript) and getattr(t.value, 'id', '') == 'VARIANTS') for t in n.targets): code.append(seg)   # also single rule sets added as VARIANTS['..'] = ... (P11)
    if isinstance(n, ast.For) and 'VARIANTS[' in seg: code.append(seg)
G = {}; exec('\n'.join(code), G); V = G['VARIANTS']
tok = lambda name: str(name).split(' ')[0]
BASE_EXIT = {'P0': 'VWAP stop + hold while the 5-min trend fires, flat 12:45', 'P1': 'as P0, also trades SPY-gap days', 'P2': 'as P0, fixed +15 % target',
             'P3': 'as P0, 0.25 x ATR10 stock stop', 'P4': 'as P0, holds overnight (sold 12:45 PT next trading day; 1-day max hold since 2026-12-15)', 'P5': '+15 % target / -20 % stop, sold 12:45 PT next trading day (1-day max hold since 2026-12-15)',
             'P6': 'as P0 (late-scan entries)', 'P7': 'as P0 + -20 % daily loss limit', 'P8': 'as P0', 'P9': 'as P0', 'P10': 'as P0',
             'P11': '-8 % option stop from the first check (no VWAP stop), +25 % target at the bid, flat 12:45',
             'RC': 'as P0 (random control: random same-side stock instead of the v2 pick)',
             'ST1': 'as P0 (VWAP stop, +15% profit lock, -40% stop, hold while trend fires, flat 12:45)', 'ST2': 'as P0 (VWAP stop, +15% profit lock, -40% stop, hold while trend fires, flat 12:45)',
             'STC': 'as P0 (VWAP stop, +15% profit lock, -40% stop, hold while trend fires, flat 12:45)'}
STARTED = {'': '2026-11-24', 'P11': '2026-12-11', 'RC': '2026-12-14', 'ST1': '2026-12-14', 'ST2': '2026-12-14', 'STC': '2026-12-14', 'P8': '2026-12-01', 'P9': '2026-12-02', 'P10': '2026-12-02', 'm': '2026-12-02', 'g': '2026-12-03', 'w': '2026-12-08', 'f': '2026-12-08'}


def base(t):
    b = t[:-2] if (t[-2:-1] == 'c' and t[-1:].isdigit()) else t
    while b and b[-1] in 'wfgm' and b not in ('P',): b = b[:-1]
    return b


def describe(t, c):
    entry = 'S&P 500 scan, every 15 min 07:00-10:00 PT: ' + c['strat'] if c.get('st') and not c.get('rand') else 'S&P 500: 5 random stocks at 07:00 PT, side = 1-hour ribbon' if c.get('st') else 'MTF ' + c['mtf'] + ': 5-min squeeze, 15m / 1H confirm' if c.get('mtf') else 'late scan 07:15-09:30 (2 new / scan)' if c.get('late') else '5-min rescans 06:45-10:00' if c.get('fast') else \
            '07:00 + 15-min rescans to 10:00' if c.get('window') else '07:00 picks'
    exe = 'buy mid, sell at ask' if c.get('sell_at_ask') else 'buy mid, sell mid' if (c.get('limit_only') and c.get('buy_frac') == 0 and c.get('sell_frac') == 0) else \
          'limits mid +/- 1/4' if c.get('limit_only') else 'buy mid + 1/4, sell bid'
    day = 'SPY & QQQ gap 0.5-5 % only' if c.get('daywin') else 'skips SPY gap >= 1 %' if c.get('gapskip') else 'every day'
    b = base(t); suf = t[len(b):]
    start = max([STARTED.get(b, STARTED[''])] + [STARTED.get(s, '2026-12-08') for s in suf])
    return dict(strategy=t, family=b, entry=entry, execution=exe, day_filter=day, exits=BASE_EXIT.get(b, ''), started=start)


def original_of(t):
    if t[-2:-1] == 'c' and t[-1:].isdigit(): return t[:-2], 'c' + t[-1] + ': 5-min squeeze + 15m / 1H confirm'
    if t in ('P8', 'P9', 'P10'): return 'P0', 'order handling'
    if t == 'P11': return 'P0', 'exits: -8 % stop, +25 % target (no VWAP stop)'
    if t == 'RC': return 'P0', 'RANDOM CONTROL: random same-side stock instead of the v2 pick'
    if t in ('ST1', 'ST2'): return 'STC', 'the strategy signal on the S&P 500 instead of random S&P 500 stocks'
    if t[-1:] == 'w': return t[:-1], 'w: entries until 10:00'
    if t[-1:] == 'f': return t[:-1], 'f: 5-min entries'
    if t[-1:] == 'g': return t[:-1], 'g: 0.5-5 % gap days only'
    if t[-1:] == 'm': return t[:-1], 'm: buy mid / sell ask'
    return None, None


# --- trades / positions ---
tr = pd.read_csv(f'{PD}/paper/trades.csv') if os.path.exists(f'{PD}/paper/trades.csv') else pd.DataFrame(columns=['day', 'variant', 'ret_pct', 'exit_reason'])
tr['strategy'] = tr.variant.map(tok)
same = tr.variant.map(lambda v: bool(V.get(v, {}).get('sameday', True)))      # same-day rule sets closed on a later date = the session did not run at 12:45
tr['outage'] = tr.exit_reason.astype(str).str.contains('left open overnight') | (same & (tr.exit_pt.astype(str).str[:10] > tr.day.astype(str)))
tr['unfilled'] = tr.ret_pct.isna()
ok = tr[~tr.outage & ~tr.unfilled]
opn = {}
if os.path.exists(f'{PD}/paper/positions.json'):
    for p in json.load(open(f'{PD}/paper/positions.json')):
        for k, v in p.get('vars', {}).items():
            if v.get('status') in ('open', 'pending'): opn[tok(k)] = opn.get(tok(k), 0) + 1


def stats(t):
    g = ok[ok.strategy == t]; days = g.day.nunique()
    return dict(trades=len(g), unfilled=int((tr.strategy.eq(t) & tr.unfilled).sum()), outage_rows=int((tr.strategy.eq(t) & tr.outage).sum()), open_now=opn.get(t, 0),
                days_traded=days, win_pct=round(100 * (g.ret_pct > 0).mean(), 1) if len(g) else None, avg_ret=round(g.ret_pct.mean(), 2) if len(g) else None,
                total_ret=round(g.ret_pct.sum(), 2) if len(g) else None, per_day=round(g.ret_pct.sum() / days, 2) if days else None,
                trades_per_day=round(len(g) / days, 2) if days else None)


S = pd.DataFrame([{**describe(tok(k), c), **stats(tok(k))} for k, c in V.items()])
S.to_csv(f'{OUT}/paper_strategies.csv', index=False)
idx = S.set_index('strategy'); P = []
for t in S.strategy:
    o, kind = original_of(t)
    if o is None or o not in idx.index: continue
    a, b = idx.loc[t], idx.loc[o]
    P.append(dict(twin=t, original=o, change=kind, twin_trades=a.trades, twin_avg=a.avg_ret, twin_per_day=a.per_day, orig_trades=b.trades, orig_avg=b.avg_ret,
                  orig_per_day=b.per_day, avg_diff=round(a.avg_ret - b.avg_ret, 2) if pd.notna(a.avg_ret) and pd.notna(b.avg_ret) else None))
pd.DataFrame(P).to_csv(f'{OUT}/paper_pairs.csv', index=False)
T = tr.copy(); T['exit_sort'] = T.exit_pt.astype(str)
T = T.sort_values(['exit_sort', 'day'], ascending=False).head(400)
T['status'] = T.apply(lambda r: 'outage' if r.outage else 'not filled' if r.unfilled else 'closed', axis=1)
T[['day', 'strategy', 'ticker', 'side', 'kind', 'entry_px', 'entry_pt', 'exit_px', 'exit_pt', 'exit_reason', 'ret_pct', 'spread_pct', 'status']].to_csv(f'{OUT}/paper_trades.csv', index=False)
print({'strategies': len(S), 'with_trades': int((S.trades > 0).sum()), 'pairs': len(P), 'trade_rows': len(T), 'outage_rows': int(tr.outage.sum()),
       'newest_exit': tr.exit_pt.dropna().astype(str).max() if len(tr) else None})
