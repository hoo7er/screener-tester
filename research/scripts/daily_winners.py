"""Daily WINNERS CATALOG (user request 2026-11-24 PT): which forward hypothesis / stream did best on each trading day.
DESCRIPTIVE ONLY: a day's 'winner' is noise on a handful of signals; it never feeds back into any rule, never changes a frozen
hypothesis, and is never a pass/fail. The pre-registered decisions (60 forward days etc.) stay the only verdicts.

Rebuilt from scratch every run from all forward days (so P2 results that complete later are filled in), from the outputs of:
  top5_fwd_h8.py  <out>_signals.csv   -> OLD top5 (all / H7 / H8) and the random same-side control, 07:00 PT entry
  checklist_v2_fwd.py out csv         -> H13 (v2 >= 4 of 5), H14 (step 3 x2 >= 5 of 6)
  h10_h11_fwd.py  <out>_triggers.csv  -> H10 (V2 all tickers)
  paper trader trades.csv (optional)  -> P0..Pn option P&L per day (real Schwab bid/ask), separate category
Direction score per day = P1 right-first count - wrong-first count, divided by n (net per signal, -1..+1); P2 the same where scored.
Winner of the day = highest P1 net per signal among direction streams with n >= 1 (ties all win). Paper winner = highest mean ret_pct.
Usage: python -I daily_winners.py <top5_signals.csv> <checklist_v2_fwd.csv> <h10h11_triggers.csv> <out_catalog.csv> <out_md> [paper_trades.csv] [h9_fwd.csv] [share trade csvs ...]
Added 2026-12-03: F1-F3 options-flow signals (flow_fwd.py <out>_signals.csv in the trade-file list; own category; scoreboard only).
Added 2026-12-01: share streams H15-H18 (category 'shares net %', mean net % per trade; scoreboard only).
Added 2026-11-25: H13b (exact v2, 5-min squeeze) as its own stream (was merged into H13), H11 GV-A / GV-B (M1 rows of the h10_h11 triggers), H9 (h9_fwd.py csv)."""
import sys, os, numpy as np, pandas as pd
T5, CK, H10, OUT, MD = sys.argv[1:6]; PAPER = sys.argv[6] if len(sys.argv) > 6 else None; H9 = sys.argv[7] if len(sys.argv) > 7 else None
START = '2026-11-18'; rows = []

def add(date, stream, cat, r1, w1, r2=None, w2=None, extra=None):
    n = len(r1)
    d = dict(date=date, category=cat, stream=stream, n=n, P1_right=int(np.nansum(r1)), P1_wrong=int(np.nansum(w1)),
             P1_net_per_signal=(np.nansum(r1) - np.nansum(w1)) / n if n else np.nan)
    if r2 is not None:
        ok = ~np.isnan(np.asarray(r2, float)); k = int(ok.sum())
        d.update(P2_scored=k, P2_pending=n - k, P2_right=int(np.nansum(r2)), P2_wrong=int(np.nansum(w2)),
                 P2_net_per_signal=(np.nansum(r2) - np.nansum(w2)) / k if k else np.nan)
    if extra: d.update(extra)
    rows.append(d)

s = pd.read_csv(T5); s = s[s.date > START]
for dt, g in s.groupby('date'):
    t5 = g[g.variant == 'screener_top5']; rc = g[g.variant == 'control_random']
    for nm, x in [('OLD top5 (all)', t5), ('H7 top5 not moved > +0.5 %', t5[t5.moved_at_signal <= 0.5]),
                  ('H8 top5 1H orange/red', t5[t5.h1_sq.isin(['orange', 'red'])]), ('random same-side control', rc)]:
        x = x[x.p1_r_07.notna()]
        if len(x): add(dt, nm, 'direction', x.p1_r_07.values, x.p1_w_07.values, x.p2_r_07.values, x.p2_w_07.values,
                       dict(picks=' '.join(f'{a}-{b[0]}' for a, b in zip(x.ticker, x.side))))
c = pd.read_csv(CK)
for (rule, dt), g in c.groupby(['rule', 'date']):
    nm = ('H13b checklist v2 exact (5m squeeze)' if rule.startswith('H13b') else 'H13 checklist v2 (>= 4 of 5)' if rule.startswith('H13')
          else 'H14 v2 step 3 x2 (>= 5 of 6)')
    p2 = g.P2.values.astype(float)
    add(dt, nm, 'direction', g.R1.values, g.W1.values, np.where(np.isnan(p2), np.nan, p2 > 0), np.where(np.isnan(p2), np.nan, p2 < 0),
        dict(picks=' '.join(f'{a}-{b[0]}' for a, b in zip(g.ticker, g.side))))
if os.path.exists(H10):
    h = pd.read_csv(H10); h = h[h.tags.astype(str).str.contains('V2')]
    for dt, g in h.groupby('date'):
        add(dt, 'H10 V2 all tickers', 'direction', g.P1_r.values, g.P1_w.values, g.P2_r.values, g.P2_w.values,
            dict(picks=' '.join(f'{a}-{b[0]}' for a, b in zip(g.ticker, g.side))))
    h = pd.read_csv(H10)
    if 'M1' in h.columns:
        for tag, nm in [('V2', 'H11 GV-A M1 + V2'), ('VT', 'H11 GV-B M1 + VT')]:
            hh = h[h.M1.astype(str).eq('True') & h.tags.astype(str).str.contains(tag)]
            for dt, g in hh.groupby('date'):
                add(dt, nm, 'direction', g.P1_r.values, g.P1_w.values, g.P2_r.values, g.P2_w.values,
                    dict(picks=' '.join(f'{a}-{b[0]}' for a, b in zip(g.ticker, g.side))))
if H9 and os.path.exists(H9):
    h9 = pd.read_csv(H9); h9 = h9[h9.qualifies.astype(str).eq('True') & h9.P1_r.notna()]
    for r in h9.itertuples():
        add(r.date, 'H9 SPY against the gap (+/-0.5 %)', 'direction', np.array([r.P1_r]), np.array([r.P1_w]), np.array([np.nan]), np.array([np.nan]),
            dict(picks=f'SPY-{r.side[0]} gap {r.gap_pct:+.2f}% 13:00 {r.close1300_signed_pct:+.2f}%'))
if PAPER and os.path.exists(PAPER):
    p = pd.read_csv(PAPER); p['rs'] = p.variant.astype(str).str.split(' ').str[0]
    for (dt, rs), g in p.groupby(['day', 'rs']):
        rows.append(dict(date=dt, category='paper option P&L', stream=f'paper {rs}', n=len(g), mean_ret_pct=g.ret_pct.mean(),
                         win_pct=(g.ret_pct > 0).mean() * 100, picks=' '.join(f'{a}-{b}' for a, b in zip(g.ticker, g.kind))))

# Added 2026-12-01 (bookkeeping only, no rule change): SHARE streams H15-H18 from their forward scripts' trade files (argv[8:], any order):
# stock_fwd_trades (H15 + descriptive H14 / OLD top 5), pullback_fwd_trades (H16 filled), compress_fwd_trades (H17), rsi2_fwd_trades (H18 closed, by signal date).
for fp in sys.argv[8:]:
    if not os.path.exists(fp) or os.path.getsize(fp) < 5: continue
    t = pd.read_csv(fp)
    if not len(t): continue
    if 'feature' in t.columns: pass
    elif 'stream' in t.columns: t = t[t.status == 'scored']; t['nm'] = t.stream
    elif 'fill_pt' in t.columns or ('status' in t.columns and 'level' in t.columns and 'ctrl_status' in t.columns): t = t[t.status == 'filled']; t['nm'] = 'H16 pullback limit (filled)'
    elif 'setup_pt' in t.columns: t['nm'] = 'H17 compression at a level'
    elif 'signal_date' in t.columns: t = t[t.status == 'closed'].rename(columns={'signal_date': 'date'}); t['nm'] = 'H18 RSI(2) 5-day (by signal date)'
    else: continue
    if 'feature' in t.columns and 'R1' in t.columns:
        # Added 2026-12-03 (bookkeeping only, no rule change): F1-F3 options-flow signals from flow_fwd.py <out>_signals.csv, frozen P1 on the
        # trading day after the flow day ('day'); own category so they never compete with the 07:00 PT direction streams for a day win.
        t = t[t.feature.isin(['F1', 'F2', 'F3']) & t.status.eq('scored')]
        for (dt, ft), g in t.groupby(['day', 'feature']):
            add(dt, f'{ft} options flow (P1 day after)', 'direction (options flow)', g.R1.values, g.W1.values,
                extra=dict(picks=' '.join(f'{a}-{"L" if b > 0 else "S"}' for a, b in zip(g.ticker, g.side))))
        continue
    for (dt, nm), g in t.groupby(['date', 'nm']):
        rows.append(dict(date=dt, category='shares net %', stream=nm, n=len(g), mean_ret_pct=g.net.mean(), win_pct=(g.net > 0).mean() * 100,
                         picks=' '.join(f'{a}-{str(b)[0]}' for a, b in zip(g.ticker, g.side))))

C = pd.DataFrame(rows).sort_values(['date', 'category', 'stream']).reset_index(drop=True)
C['day_winner'] = False
for (dt, cat), g in C.groupby(['date', 'category']):
    col = 'P1_net_per_signal' if cat.startswith('direction') else 'mean_ret_pct'
    m = g[col].max()
    if np.isfinite(m): C.loc[g.index[g[col] == m], 'day_winner'] = True
C.to_csv(OUT, index=False)

# leaderboard (descriptive): days won, cumulative P1 net per signal, days present
L = []
for (cat, st), g in C.groupby(['category', 'stream']):
    d = dict(category=cat, stream=st, days=g.date.nunique(), days_won=int(g.day_winner.sum()), n=int(g.n.sum()))
    if cat.startswith('direction'):
        d.update(P1_right=int(g.P1_right.sum()), P1_wrong=int(g.P1_wrong.sum()), P1_net_per_signal=(g.P1_right.sum() - g.P1_wrong.sum()) / g.n.sum(),
                 P2_net_per_signal=(g.P2_right.sum() - g.P2_wrong.sum()) / g.P2_scored.sum() if g.P2_scored.sum() else np.nan)
    else:
        d.update(mean_ret_pct=(g.mean_ret_pct * g.n).sum() / g.n.sum())
    L.append(d)
L = pd.DataFrame(L).sort_values(['category', 'days_won'], ascending=[True, False])
f = lambda v, k=2: '' if pd.isna(v) else (f'{v:+.{k}f}' if isinstance(v, float) else str(v))
md = ['# Winners catalog (descriptive only -- never a verdict; pre-registered decisions stay at 60 forward days)', '',
      'Rebuilt every run by `research/scripts/daily_winners.py`; full rows in `research/results/winners_catalog.csv`.',
      'Direction score = (P1 right-first - wrong-first) / n, 07:00 PT entry, frozen P1 (+/-1.5 % within 16 bars). Paper = mean option return % at real bid/ask.', '',
      '## Leaderboard so far', '', '| category | stream | days | days won | n | P1 right / wrong | P1 net / signal | P2 net / signal | paper mean ret % |', '|---|---|---|---|---|---|---|---|---|']
for r in L.itertuples():
    md.append(f'| {r.category} | {r.stream} | {r.days} | {r.days_won} | {r.n} | ' + (f'{int(r.P1_right)} / {int(r.P1_wrong)} | {f(r.P1_net_per_signal)} | {f(r.P2_net_per_signal)} | |'
              if r.category.startswith('direction') else f' | | | {f(getattr(r, "mean_ret_pct", np.nan))} |'))
md += ['', '## Day by day (winner in bold)', '', '| date | category | stream | n | P1 right / wrong | P1 net / signal | P2 net / signal (scored) | paper mean ret % | picks |', '|---|---|---|---|---|---|---|---|---|']
for r in C.sort_values(['date', 'category', 'stream'], ascending=[False, True, True]).itertuples():
    nm = f'**{r.stream}**' if r.day_winner else r.stream
    if r.category.startswith('direction'):
        p2 = f'{f(r.P2_net_per_signal)} ({int(r.P2_scored)})' if r.P2_scored == r.P2_scored and r.P2_scored else ('n/a' if r.category != 'direction' else 'pending')
        md.append(f'| {r.date} | {r.category} | {nm} | {r.n} | {int(r.P1_right)} / {int(r.P1_wrong)} | {f(r.P1_net_per_signal)} | {p2} | | {r.picks} |')
    else:
        md.append(f'| {r.date} | {"paper" if r.category.startswith("paper") else "shares"} | {nm} | {r.n} | | | | {f(r.mean_ret_pct)} | {r.picks} |')
open(MD, 'w').write('\n'.join(md) + '\n')
print(L.to_string()); print(C[C.day_winner][['date', 'category', 'stream', 'n', 'P1_net_per_signal', 'mean_ret_pct'] if 'mean_ret_pct' in C else ['date', 'stream']].to_string())
