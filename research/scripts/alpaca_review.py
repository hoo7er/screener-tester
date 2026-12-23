"""ALPACA / LIVE-PAPER REVIEW (owner 2026-12-23: "shift over to analyze alpaca or any trades that go into alpaca ... extensive testing
and ... ways of improvement on our strategies on live paper"; owner chose: changes go straight to Alpaca, frozen forward tests kept
as one line a day). Read-only on the paper-data folders; writes csv tables + a markdown summary to <out_dir>.

Sections
  A account      Alpaca equity per day; cash P&L from the real fills; reconciliation (fills vs equity change = fees / unknowns).
  B positions    real positions rebuilt from the fills (FIFO per contract); anomalies: sell_short (an option SOLD to open -- the owner
                 never sells options), sells with nothing held, contracts the sender never opened (hand / overnight).
  C sim_vs_real  every sender trade (alpaca_state.json 'done') joined to the paper trader's row for the same day + contract + leading
                 rule set: entry / exit slippage %, return gap (real - simulated).
  D funnel       every Alpaca candidate: done / skipped / not bought, and why (spread cap, premium cap, not mirrored ...).
  E feeders      the paper rule sets that feed Alpaca (selector_chosen.json 'chosen', plus every leader seen in alpaca_state.json):
                 per set n, days, mean ret %, win %, and pooled over UNIQUE trades (twins copy the same trade).
  F levers       improvement study on the feeders' unique trades: mean ret % by bucket of a feature known at entry (entry time,
                 move from the open at entry, distance from VWAP, spread, days to expiry, SPY gap with / against, IV / HV) and by
                 exit reason; for each bucket vs the rest: difference, day-clustered bootstrap 95 % interval, days, n.
                 A bucket is a CANDIDATE CHANGE when n >= 30, days >= 8, and the 95 % interval excludes 0. In-sample: a candidate
                 is a proposal for the owner, never adopted by this script.
  H entry quality (added 2026-12-23, owner: theta burn, Vega / IV risk, timing and IV environment, support / resistance of the day and week vs the entry):
                 for every paper trade (and so every Alpaca trade, which copies one): Black-Scholes theta at entry as % of the premium per day and the days
                 of theta the premium covers; IV / HV20; IV vs the ticker's own median ATM IV over the previous <= 10 logged chain days; front / back IV
                 ratio (the contract's expiry vs ~25-45 days out on the prior day's chain: > 1.10 = event premium, a likely catalyst); the stock at entry
                 vs prior-day high / low, prior-5-day (week) high / low, the 30-min opening range and the day's range so far: 'room' = distance to the
                 next level in the trade's direction and 'behind' = to the level behind, both in ATR14 (daily, from 1-min bars). Feeder trades are
                 bucketed on these like section F; every Alpaca trade is listed with its values.
  I more time for losers (owner: "give a losing trade more time" -> sunk cost): on the paper trader's 5-min quotes, for every trade whose bid first
                 fell to -10 / -15 / -20 % of the entry, compare selling at that bid with what holding to the rule's exit gave; share that recovered.
  J open positions: for anything Alpaca holds at the end of the day, the fresh-entry test 'if we were in cash today, would we buy this exact
                 contract now?': spread, DTE, theta % per day, IV / HV, front / back IV, room to the next level -- vs the entry rules' own limits.
Usage: python -I alpaca_review.py <paper_dir (paper-data paper/)> <bars_dir (paper-data bars/ with m1_*.csv.gz)> <out_dir> [flow_dir with flow_YYYY-MM-DD.csv.gz]"""
import sys, os, glob, json, numpy as np, pandas as pd

PT = 'America/Los_Angeles'


def boot_diff(df, mask, col='ret_pct', B=4000, seed=7):
    """Day-clustered bootstrap of mean(col | mask) - mean(col | ~mask)."""
    days = df.day.unique(); rng = np.random.default_rng(seed)
    g = {d: x for d, x in df.groupby('day')}
    obs = df.loc[mask, col].mean() - df.loc[~mask, col].mean()
    out = []
    for _ in range(B):
        s = pd.concat([g[d] for d in rng.choice(days, len(days))])
        m = s['_m']
        if m.sum() == 0 or (~m).sum() == 0: continue
        out.append(s.loc[m, col].mean() - s.loc[~m, col].mean())
    lo, hi = (np.percentile(out, [2.5, 97.5]) if out else (np.nan, np.nan))
    return obs, lo, hi


def main(PD, BD, OUT, FD=None):
    os.makedirs(OUT, exist_ok=True); md = []
    # ---------- A account ----------
    eq = pd.read_csv(f'{PD}/alpaca_equity.csv') if os.path.exists(f'{PD}/alpaca_equity.csv') else pd.DataFrame()
    F = []
    for f in sorted(glob.glob(f'{PD}/alpaca_fills_*.json')):
        for x in json.load(open(f)).get('fills', []): F.append(x)
    F = pd.DataFrame(F)
    if len(F):
        F['t'] = pd.to_datetime(F.time, utc=True).dt.tz_convert(PT); F['day'] = F.t.dt.strftime('%Y-%m-%d')
        F['qty'] = F.qty.astype(float); F['price'] = F.price.astype(float)
        F['cash'] = F.price * F.qty * 100 * F.side.map({'buy': -1, 'sell': 1, 'sell_short': 1}).fillna(0)
        F = F.sort_values('t')
    acct = F.groupby('day').cash.sum().rename('fills_cash').to_frame() if len(F) else pd.DataFrame()
    if len(eq):
        e = eq.set_index('day'); e['equity_change'] = e.equity.diff()
        acct = e.join(acct, how='outer')
    acct.to_csv(f'{OUT}/A_account.csv')
    tot_cash = F.cash.sum() if len(F) else 0.0
    md.append(f"**Account:** equity {eq.equity.iloc[-1]:,.2f} on {eq.day.iloc[-1]} ({len(eq)} days logged); real fills cash P&L {tot_cash:+,.0f} $"
              if len(eq) else f"**Account:** no equity file; fills cash P&L {tot_cash:+,.0f} $")
    # ---------- B positions ----------
    st = pd.DataFrame(json.load(open(f'{PD}/alpaca_state.json')).values()) if os.path.exists(f'{PD}/alpaca_state.json') else pd.DataFrame()
    sender_occ = set(st.occ) if len(st) else set()
    pos, anom = [], []
    for sym, g in (F.groupby('symbol') if len(F) else []):
        held = 0.0; cost = 0.0; opened = None
        for _, r in g.iterrows():
            if r.side == 'buy':
                if held < 0:   # buying back a short
                    anom.append((r.day, sym, 'short bought back', r.price, r.t.strftime('%H:%M')))
                held += r.qty; cost += r.price * r.qty * 100; opened = opened or r.t
            else:
                if held <= 0:
                    anom.append((r.day, sym, f'{r.side} with nothing held (opens a SHORT option)', r.price, r.t.strftime('%H:%M')))
                held -= r.qty
        pos.append((sym, g.day.iloc[0], g.day.iloc[-1], g.cash.sum(), held, sym in sender_occ))
    P = pd.DataFrame(pos, columns=['symbol', 'first_day', 'last_day', 'cash_pnl', 'still_held', 'opened_by_sender'])
    for s in P[~P.opened_by_sender].symbol:
        anom.append((P.loc[P.symbol == s, 'first_day'].iloc[0], s, 'not opened by the sender (hand / overnight)', np.nan, ''))
    P.to_csv(f'{OUT}/B_positions.csv', index=False)
    A = pd.DataFrame(anom, columns=['day', 'symbol', 'anomaly', 'price', 'time_pt']); A.to_csv(f'{OUT}/B_anomalies.csv', index=False)
    closed = P[P.still_held == 0]
    md.append(f"**Positions:** {len(closed)} closed, {int((P.still_held != 0).sum())} open; winners {int((closed.cash_pnl > 0).sum())}; "
              f"sender-opened {int(closed.opened_by_sender.sum())}. Anomalies: {len(A)}"
              + ('' if A.empty else ' -- ' + '; '.join(f"{r.day} {r.symbol} {r.anomaly}" for r in A.itertuples())))
    # ---------- C sim vs real ----------
    T = pd.read_csv(f'{PD}/trades.csv'); T['rs'] = T.variant.astype(str).str.split(' ').str[0]
    T['occ'] = T.symbol.astype(str).str.replace(' ', '')
    rows = []
    for _, r in (st[st.status == 'done'].iterrows() if len(st) else []):
        m = T[(T.day == r.day) & (T.occ == r.occ) & (T.rs == r.leader)]
        p = m.iloc[0] if len(m) else None
        rows.append(dict(day=r.day, set=r.leader, occ=r.occ, real_buy=r.filled_px, real_sell=r.sell_fill, real_ret=r.ret_pct,
                         sim_buy=None if p is None else p.entry_px, sim_sell=None if p is None else p.exit_px,
                         sim_ret=None if p is None else p.ret_pct, sim_exit=None if p is None else p.exit_reason))
    C = pd.DataFrame(rows)
    if len(C):
        C['buy_slip_pct'] = (C.real_buy / C.sim_buy - 1) * 100; C['sell_slip_pct'] = (C.real_sell / C.sim_sell - 1) * 100
        C['ret_gap'] = C.real_ret - C.sim_ret
        md.append(f"**Real vs simulated ({C.sim_ret.notna().sum()} matched sender trades):** real mean {C.real_ret.mean():+.1f} % vs paper "
                  f"{C.sim_ret.mean():+.1f} %; return gap median {C.ret_gap.median():+.1f} pt (mean {C.ret_gap.mean():+.1f}); entry slip median "
                  f"{C.buy_slip_pct.median():+.2f} %, exit slip median {C.sell_slip_pct.median():+.2f} %.")
    C.to_csv(f'{OUT}/C_sim_vs_real.csv', index=False)
    # ---------- D funnel ----------
    if len(st):
        st['reason'] = st.note.astype(str).str.replace(r'[\d.]+ %', 'X %', regex=True).str[:70].where(st.status != 'done', 'done')
        D = st.groupby(['day', 'status']).size().unstack(fill_value=0); D.to_csv(f'{OUT}/D_funnel_by_day.csv')
        R = st[st.status != 'done'].reason.value_counts(); R.to_csv(f'{OUT}/D_skip_reasons.csv')
        md.append(f"**Funnel:** {len(st)} candidates: " + ', '.join(f"{k} {v}" for k, v in st.status.value_counts().items())
                  + '; top reasons: ' + '; '.join(f"{k} ({v})" for k, v in R.head(3).items()))
    # ---------- E feeders ----------
    feeders = set()
    if os.path.exists(f'{PD}/selector_chosen.json'):
        feeders |= set(json.load(open(f'{PD}/selector_chosen.json')).get('chosen', []))
    if len(st): feeders |= set(st.leader.dropna())
    f = T[T.rs.isin(feeders) & T.ret_pct.notna()].copy()
    E = f.groupby('rs').agg(n=('ret_pct', 'size'), days=('day', 'nunique'), mean_ret=('ret_pct', 'mean'),
                            win=('ret_pct', lambda x: (x > 0).mean() * 100)).sort_values('mean_ret')
    E.round(2).to_csv(f'{OUT}/E_feeders.csv')
    u = f.drop_duplicates(['day', 'symbol', 'entry_pt']).copy()
    md.append(f"**Feeder sets (paper):** {len(feeders)} sets, {len(f)} rows = {len(u)} unique trades on {u.day.nunique()} days; unique mean "
              f"{u.ret_pct.mean():+.1f} %, win {(u.ret_pct > 0).mean() * 100:.0f} %.")
    # ---------- F levers ----------
    u['sgn'] = np.where(u.side.astype(str).str.upper().isin(['CALL', 'LONG']), 1, -1)
    u['entry_t'] = pd.to_datetime(u.entry_pt.astype(str).str.replace(' PT', ''), errors='coerce')
    u['entry_min'] = u.entry_t.dt.hour * 60 + u.entry_t.dt.minute
    u['dte'] = (pd.to_datetime(u.exp) - pd.to_datetime(u.day)).dt.days
    u['spy_with'] = u.spy_gap * u.sgn; u['ivhv'] = u.iv / u.hv20
    mv, vw = {}, {}
    for day, g in u.groupby('day'):
        fp = f'{BD}/m1_{day}.csv.gz'
        if not os.path.exists(fp): continue
        b = pd.read_csv(fp); b['t'] = pd.to_datetime(b.bar_utc, utc=True).dt.tz_convert(PT).dt.tz_localize(None)
        b = b.sort_values(['ticker', 't']); b['pv'] = (b.high + b.low + b.close) / 3 * b.volume
        b['vwap'] = b.groupby('ticker').pv.cumsum() / b.groupby('ticker').volume.cumsum().replace(0, np.nan)
        by = {k: v.set_index('t') for k, v in b.groupby('ticker')}
        for i, r in g.iterrows():
            x = by.get(r.ticker)
            if x is None or pd.isna(r.entry_t): continue
            x = x[x.index < r.entry_t]
            if len(x) == 0: continue
            mv[i] = (x.close.iloc[-1] / x.open.iloc[0] - 1) * 100 * r.sgn
            vw[i] = (x.close.iloc[-1] / x.vwap.iloc[-1] - 1) * 100 * r.sgn
    u['move_with'] = pd.Series(mv); u['vwap_with'] = pd.Series(vw)
    specs = [('entry time PT', 'entry_min', [0, 435, 465, 525, 600, 2000], ['< 07:15', '07:15-07:45', '07:45-08:45', '08:45-10:00', '>= 10:00']),
             ('move from open with trade %', 'move_with', [-99, -1, 0, 0.5, 1.5, 99], ['< -1', '-1..0', '0..0.5', '0.5..1.5', '> 1.5']),
             ('distance from VWAP with trade %', 'vwap_with', [-99, 0, 0.3, 0.7, 99], ['< 0', '0..0.3', '0.3..0.7', '> 0.7']),
             ('spread %', 'spread_pct', [0, 3, 5, 7, 99], ['< 3', '3..5', '5..7', '> 7']),
             ('days to expiry', 'dte', [0, 5, 8, 12, 99], ['<= 5', '6..8', '9..12', '> 12']),
             ('SPY gap with trade %', 'spy_with', [-99, -0.25, 0.25, 99], ['against < -0.25', 'flat', 'with > 0.25']),
             ('IV / HV20', 'ivhv', [0, 0.8, 1.0, 1.2, 99], ['< 0.8', '0.8..1.0', '1.0..1.2', '> 1.2'])]
    L = []
    for name, col, bins, labels in specs:
        if col not in u or u[col].notna().sum() == 0: continue
        cut = pd.cut(u[col], bins, labels=labels)
        for lab in labels:
            m = (cut == lab).fillna(False)
            if m.sum() < 5: continue
            u['_m'] = m; d, lo, hi = boot_diff(u[u[col].notna()].assign(_m=m[u[col].notna()]), m[u[col].notna()])
            L.append(dict(feature=name, bucket=lab, n=int(m.sum()), days=u.loc[m, 'day'].nunique(), mean_ret=u.loc[m, 'ret_pct'].mean(),
                          win=(u.loc[m, 'ret_pct'] > 0).mean() * 100, diff_vs_rest=d, lo95=lo, hi95=hi))
    for reason, g in u.groupby(u.exit_reason.astype(str).str.replace(r'[\d.]+', 'X', regex=True).str[:40]):
        if len(g) >= 5:
            L.append(dict(feature='exit reason (outcome, not a lever)', bucket=reason, n=len(g), days=g.day.nunique(),
                          mean_ret=g.ret_pct.mean(), win=(g.ret_pct > 0).mean() * 100))
    Lv = pd.DataFrame(L)
    if len(Lv):
        Lv['candidate'] = (Lv.n >= 30) & (Lv.days >= 8) & ((Lv.lo95 > 0) | (Lv.hi95 < 0))
    Lv.round(2).to_csv(f'{OUT}/F_levers.csv', index=False)
    cand = Lv[Lv.get('candidate', False) == True] if len(Lv) else Lv
    md.append(f"**Levers (in-sample, {len(u)} unique feeder trades):** {len(cand)} candidate bucket(s)"
              + ('' if cand.empty else ': ' + '; '.join(f"{r.feature} {r.bucket}: {r.mean_ret:+.1f} % (n {r.n}, {r.days} days; vs rest "
                                                         f"{r.diff_vs_rest:+.1f} [{r.lo95:+.1f}, {r.hi95:+.1f}])" for r in cand.itertuples())))
    md += alpaca_trades(F, st, T, OUT)
    EQ = entry_quality(BD, FD, T, OUT)
    md += entry_quality_report(EQ, u, st, OUT)
    md += losers_more_time(PD, T, u, st, OUT)
    md += open_positions(PD, EQ, OUT)
    open(f'{OUT}/summary.md', 'w').write('\n'.join(md) + '\n'); print('\n'.join(md))


def alpaca_trades(F, st, T, OUT):
    """G (added 2026-12-23, owner: "does the improvement study also happen on the alpaca trades? ... time-of-day patterns, average loser vs. average
    winner size, ... held past my planned stop or over-leveraged after a loss"). On the REAL Alpaca round trips (fills, FIFO per contract):
      G_trades.csv      one row per round trip: source (sender rule set / hand), entry / exit time PT, qty, premium $, P&L $, ret %
      G_time_of_day.csv by entry time bucket: n, wins, mean ret %, P&L $
      winners vs losers: average win and loss ($ and %), payoff ratio, win rate needed to break even at that payoff
      G_stop_discipline.csv  sender trades vs the rule's planned exit (the paper trader's exit for the same contract): minutes late, price, $ cost
      G_sizing.csv      each trade's qty and premium vs the previous closed trade: flags a bigger position right after a loss ('size up after loss')
    Small samples: descriptive, reported with n; never adopted from directly."""
    md = []
    if F is None or len(F) == 0: return ['**Alpaca trades:** no fills yet.']
    lead = {r.occ: r.leader for r in st.itertuples()} if len(st) else {}
    rt = []
    for sym, g in F.groupby('symbol'):
        lots = []                                    # open long lots: [qty, price, time]
        for _, r in g.iterrows():
            if r.side == 'buy' and not any(l[0] < 0 for l in lots): lots.append([r.qty, r.price, r.t]); continue
            if r.side == 'buy':                      # closing a short (never intended: flagged in B)
                l = next(l for l in lots if l[0] < 0)
                rt.append(dict(symbol=sym, source='SHORT (unintended)', entry_t=l[2], exit_t=r.t, qty=-l[0], entry_px=l[1], exit_px=r.price))
                lots.remove(l); continue
            q = r.qty
            while q > 0 and lots and lots[0][0] > 0:
                l = lots[0]; k = min(q, l[0])
                rt.append(dict(symbol=sym, source=lead.get(sym, 'hand / not the sender'), entry_t=l[2], exit_t=r.t, qty=k, entry_px=l[1], exit_px=r.price))
                l[0] -= k; q -= k
                if l[0] == 0: lots.pop(0)
            if q > 0: lots.append([-q, r.price, r.t])   # sold with nothing held -> short
    G = pd.DataFrame(rt)
    if G.empty: return ['**Alpaca trades:** no closed round trips yet.']
    short = G.source.str.startswith('SHORT')
    G.loc[short, 'pnl_usd'] = (G.entry_px - G.exit_px) * G.qty * 100
    G.loc[~short, 'pnl_usd'] = (G.exit_px - G.entry_px) * G.qty * 100
    G['premium_usd'] = G.entry_px * G.qty * 100
    G['ret_pct'] = np.where(short, (G.entry_px / G.exit_px - 1) * 100, (G.exit_px / G.entry_px - 1) * 100)
    G['day'] = G.entry_t.dt.strftime('%Y-%m-%d'); G['entry_pt'] = G.entry_t.dt.strftime('%H:%M'); G['exit_pt'] = G.exit_t.dt.strftime('%H:%M')
    G['minutes_held'] = (G.exit_t - G.entry_t).dt.total_seconds() / 60
    G = G.sort_values('exit_t').reset_index(drop=True)
    G.drop(columns=['entry_t', 'exit_t']).round(2).to_csv(f'{OUT}/G_trades.csv', index=False)
    # time of day
    em = G.entry_pt.str[:2].astype(int) * 60 + G.entry_pt.str[3:].astype(int)
    G['slot'] = pd.cut(em, [0, 435, 465, 525, 600, 2000], labels=['< 07:15', '07:15-07:45', '07:45-08:45', '08:45-10:00', '>= 10:00'])
    tod = G.groupby('slot', observed=True).agg(n=('ret_pct', 'size'), wins=('pnl_usd', lambda x: int((x > 0).sum())), mean_ret=('ret_pct', 'mean'), pnl_usd=('pnl_usd', 'sum'))
    tod.round(2).to_csv(f'{OUT}/G_time_of_day.csv')
    md.append(f"**Alpaca trades ({len(G)} real round trips, {G.day.nunique()} days; P&L {G.pnl_usd.sum():+,.0f} $):** by entry time PT -- "
              + '; '.join(f"{i} {int(r.n)} trades, {int(r.wins)} won, {r.mean_ret:+.1f} %, {r.pnl_usd:+,.0f} $" for i, r in tod.iterrows()) + '.')
    # winners vs losers
    W, Lo = G[G.pnl_usd > 0], G[G.pnl_usd <= 0]
    if len(W) and len(Lo):
        pay = W.pnl_usd.mean() / -Lo.pnl_usd.mean() if Lo.pnl_usd.mean() < 0 else np.nan
        md.append(f"**Winners vs losers:** {len(W)} won, avg {W.pnl_usd.mean():+,.0f} $ ({W.ret_pct.mean():+.1f} %); {len(Lo)} lost, avg {Lo.pnl_usd.mean():+,.0f} $ "
                  f"({Lo.ret_pct.mean():+.1f} %); payoff {pay:.2f} -> break-even needs a win rate of {100 / (1 + pay):.0f} % (actual {len(W) / len(G) * 100:.0f} %).")
    else:
        md.append(f"**Winners vs losers:** {len(W)} won / {len(Lo)} lost; avg loss {Lo.pnl_usd.mean():+,.0f} $ ({Lo.ret_pct.mean():+.1f} %)." if len(Lo) else '')
    # stop discipline: sender trades vs the rule's planned exit (paper trader's exit for the same day / contract / rule set)
    rows = []
    for r in G.itertuples():
        if r.source not in set(T.rs): continue
        m = T[(T.day == r.day) & (T.occ == r.symbol) & (T.rs == r.source) & T.exit_px.notna()]
        if m.empty: continue
        p = m.iloc[0]; pt = pd.to_datetime(str(p.exit_pt).replace(' PT', ''), errors='coerce')
        late = (pd.Timestamp(f"{r.day} {r.exit_pt}") - pt).total_seconds() / 60 if pd.notna(pt) else np.nan
        rows.append(dict(day=r.day, symbol=r.symbol, rule_set=r.source, planned_exit=str(p.exit_pt), planned_reason=p.exit_reason, planned_px=p.exit_px,
                         actual_exit=r.exit_pt, actual_px=r.exit_px, minutes_late=late, cost_usd=(r.exit_px - p.exit_px) * r.qty * 100))
    S = pd.DataFrame(rows); S.round(2).to_csv(f'{OUT}/G_stop_discipline.csv', index=False)
    if len(S):
        lt = S[S.minutes_late > 5]; er = S[S.minutes_late < -5]
        md.append(f"**Planned exit vs actual ({len(S)} sender trades):** median {S.minutes_late.median():+.0f} min after the rule's exit; {len(lt)} more than 5 min late (held past the plan)"
                  + ('' if lt.empty else ' (' + ', '.join(f"{r.day} {r.symbol[:4]} {r.minutes_late:+.0f} min, {r.cost_usd:+.0f} $" for r in lt.itertuples()) + ')')
                  + f"; {len(er)} more than 5 min early" + ('' if er.empty else ' (' + ', '.join(f"{r.day} {r.symbol[:4]} {r.minutes_late:+.0f} min, {r.cost_usd:+.0f} $" for r in er.itertuples()) + ')')
                  + f"; total effect of the timing vs the planned exit price {S.cost_usd.sum():+,.0f} $.")
    # sizing after a loss
    G['prev_pnl'] = G.pnl_usd.shift(); G['prev_qty'] = G.qty.shift(); G['prev_prem'] = G.premium_usd.shift()
    G['size_up_after_loss'] = (G.prev_pnl < 0) & (G.qty > G.prev_qty)          # more CONTRACTS right after a loss (premium alone follows the contract's price)
    G[['day', 'entry_pt', 'symbol', 'source', 'qty', 'premium_usd', 'prev_pnl', 'prev_qty', 'prev_prem', 'size_up_after_loss', 'pnl_usd']].round(2).to_csv(f'{OUT}/G_sizing.csv', index=False)
    su = G[G.size_up_after_loss]
    md.append(f"**Sizing:** contracts per trade {int(G.qty.min())}-{int(G.qty.max())}; $ at risk per trade {G.premium_usd.min():,.0f}-{G.premium_usd.max():,.0f} $ (median {G.premium_usd.median():,.0f}); "
              f"the 3 biggest premiums lost {G.nlargest(3, 'premium_usd').pnl_usd.sum():+,.0f} $ of the {G.pnl_usd.sum():+,.0f} $ total; {len(su)} trade(s) with more contracts right after a loss"
              + ('' if su.empty else ': ' + '; '.join(f"{r.day} {r.symbol[:4]} {r.premium_usd:,.0f} $ after {r.prev_prem:,.0f} $, result {r.pnl_usd:+,.0f} $" for r in su.itertuples())) + '.')
    return md



# ---------------- H / I / J ----------------
from math import log, sqrt, exp, erf, pi
def _bs_theta(S, K, T, iv, call, r=0.04):
    """Black-Scholes theta in $ per share per calendar day."""
    if not (S > 0 and K > 0 and T > 0 and iv > 0): return np.nan
    d1 = (log(S / K) + (r + iv * iv / 2) * T) / (iv * sqrt(T)); d2 = d1 - iv * sqrt(T)
    nd1 = exp(-d1 * d1 / 2) / sqrt(2 * pi); N = lambda x: 0.5 * (1 + erf(x / sqrt(2)))
    th = -S * nd1 * iv / (2 * sqrt(T)) + (-r * K * exp(-r * T) * N(d2) if call else r * K * exp(-r * T) * N(-d2))
    return th / 365.0


def _daily_from_m1(BD):
    rows = []
    for fp in sorted(glob.glob(f'{BD}/m1_*.csv.gz')):
        day = os.path.basename(fp)[3:13]
        b = pd.read_csv(fp, usecols=['ticker', 'open', 'high', 'low', 'close'])
        g = b.groupby('ticker').agg(o=('open', 'first'), h=('high', 'max'), l=('low', 'min'), c=('close', 'last')).reset_index(); g['day'] = day; rows.append(g)
    D = pd.concat(rows).sort_values(['ticker', 'day']) if rows else pd.DataFrame(columns=['ticker', 'day', 'o', 'h', 'l', 'c'])
    D['pc'] = D.groupby('ticker').c.shift()
    D['tr'] = np.maximum(D.h - D.l, np.maximum((D.h - D.pc).abs(), (D.l - D.pc).abs()))
    D['atr'] = D.groupby('ticker').tr.transform(lambda x: x.rolling(14, min_periods=5).mean().shift())   # ATR known before the day
    D['pdh'] = D.groupby('ticker').h.shift(); D['pdl'] = D.groupby('ticker').l.shift()
    D['wkh'] = D.groupby('ticker').h.transform(lambda x: x.rolling(5, min_periods=3).max().shift())
    D['wkl'] = D.groupby('ticker').l.transform(lambda x: x.rolling(5, min_periods=3).min().shift())
    return D.set_index(['ticker', 'day'])


def _atm_iv_table(FD):
    """Per ticker / day: ATM IV (%) at each expiry on the end-of-day chain."""
    out = []
    for fp in sorted(glob.glob(f'{FD}/flow_*.csv.gz')) if FD else []:
        try: f = pd.read_csv(fp, usecols=['day', 'ticker', 'exp', 'dte', 'strike', 'underlying', 'iv'])
        except Exception: continue
        f = f[(f.iv > 1) & (f.iv < 400)]
        f['dist'] = (f.strike / f.underlying - 1).abs()
        a = f.sort_values('dist').groupby(['ticker', 'exp']).head(4).groupby(['day', 'ticker', 'exp', 'dte']).iv.mean().reset_index(); out.append(a)
    return pd.concat(out) if out else pd.DataFrame(columns=['day', 'ticker', 'exp', 'dte', 'iv'])


def entry_quality(BD, FD, T, OUT):
    t = T[T.ret_pct.notna()].drop_duplicates(['day', 'symbol', 'entry_pt']).copy()
    t['call'] = t.side.astype(str).str.upper().isin(['CALL', 'LONG']); t['sgn'] = np.where(t.call, 1, -1)
    t['entry_t'] = pd.to_datetime(t.entry_pt.astype(str).str.replace(' PT', ''), errors='coerce')
    D = _daily_from_m1(BD); IVT = _atm_iv_table(FD); res = {}
    for day, g in t.groupby('day'):
        fp = f'{BD}/m1_{day}.csv.gz'
        if not os.path.exists(fp): continue
        b = pd.read_csv(fp); b['t'] = pd.to_datetime(b.bar_utc, utc=True).dt.tz_convert(PT).dt.tz_localize(None)
        by = {k: v.sort_values('t').set_index('t') for k, v in b.groupby('ticker')}
        prev = IVT[IVT.day < day]
        for i, r in g.iterrows():
            x = by.get(r.ticker)
            if x is None or pd.isna(r.entry_t): continue
            xb = x[x.index < r.entry_t]
            if xb.empty: continue
            S = float(xb.close.iloc[-1]); o = {'S': S}
            T_y = max(((pd.Timestamp(r.exp) + pd.Timedelta(hours=13)) - r.entry_t).total_seconds() / 86400, 0.05) / 365
            th = _bs_theta(S, float(r.strike), T_y, float(r.iv), bool(r.call))
            o['theta_usd_day'] = th * 100; o['theta_pct_day'] = -th / float(r.entry_px) * 100 if r.entry_px else np.nan
            o['dte'] = (pd.Timestamp(r.exp) - pd.Timestamp(day)).days
            o['ivhv'] = float(r.iv) / float(r.hv20) if r.hv20 else np.nan
            own = prev[prev.ticker == r.ticker].sort_values('day')
            if len(own):
                lastdays = own.day.unique()[-10:]; ow = own[own.day.isin(lastdays)]
                near = ow.loc[ow.groupby('day').dte.apply(lambda s: (s - o['dte']).abs().idxmin())]
                o['iv_vs_own'] = float(r.iv) * 100 / near.iv.median() if len(near) else np.nan
                pdv = own[own.day == own.day.max()]
                fr = pdv.iloc[(pdv.dte - max(o['dte'] - 1, 0)).abs().argsort()[:1]]
                bk = pdv[(pdv.dte >= 25) & (pdv.dte <= 45)]
                o['front_back_iv'] = float(fr.iv.iloc[0]) / bk.iv.mean() if len(fr) and len(bk) else np.nan
            k = (r.ticker, day)
            if k in D.index:
                d = D.loc[k]; atr = d.atr
                orx = x[(x.index.time >= pd.Timestamp('06:30').time()) & (x.index.time < pd.Timestamp('07:00').time())]
                lv = {'prior-day high': d.pdh, 'prior-day low': d.pdl, 'week high': d.wkh, 'week low': d.wkl,
                      'day high so far': xb.high.max(), 'day low so far': xb.low.min()}
                if r.entry_t.time() >= pd.Timestamp('07:00').time() and len(orx): lv['30-min OR high'] = orx.high.max(); lv['30-min OR low'] = orx.low.min()
                lv = {a: v for a, v in lv.items() if v == v}
                ahead = {a: (v - S) * r.sgn for a, v in lv.items() if (v - S) * r.sgn > 1e-9}
                behind = {a: (S - v) * r.sgn for a, v in lv.items() if (S - v) * r.sgn >= 0}
                if atr and atr == atr:
                    if ahead: a = min(ahead, key=ahead.get); o['room_atr'] = ahead[a] / atr; o['next_level'] = a
                    else: o['room_atr'] = np.inf; o['next_level'] = 'none (beyond the week range)'
                    if behind: bnm = min(behind, key=behind.get); o['behind_atr'] = behind[bnm] / atr; o['level_behind'] = bnm
                rng = xb.high.max() - xb.low.min()
                o['day_range_pos'] = ((S - xb.low.min()) / rng if r.call else (xb.high.max() - S) / rng) if rng > 0 else np.nan
            res[i] = o
    EQ = t.join(pd.DataFrame.from_dict(res, orient='index'))
    keep = ['day', 'ticker', 'side', 'symbol', 'variant', 'entry_pt', 'entry_px', 'exit_px', 'exit_reason', 'ret_pct', 'S', 'dte', 'theta_usd_day', 'theta_pct_day',
            'ivhv', 'iv_vs_own', 'front_back_iv', 'room_atr', 'next_level', 'behind_atr', 'level_behind', 'day_range_pos']
    EQ = EQ[[c for c in keep if c in EQ]]
    EQ.round(3).to_csv(f'{OUT}/H_entry_quality.csv', index=False)
    return EQ


def entry_quality_report(EQ, u, st, OUT):
    md = []
    if EQ is None or EQ.empty or 'theta_pct_day' not in EQ: return ['**Entry quality:** no data (no 1-min bars for these days).']
    E = EQ.merge(u[['day', 'symbol', 'entry_pt']], on=['day', 'symbol', 'entry_pt'])          # feeder unique trades
    E = E.replace([np.inf], 9.0)
    specs = [('theta % of premium per day', 'theta_pct_day', [0, 5, 10, 20, 999], ['< 5', '5..10', '10..20', '> 20']),
             ('IV vs own 10-day median', 'iv_vs_own', [0, 0.9, 1.1, 1.3, 99], ['< 0.9', '0.9..1.1', '1.1..1.3', '> 1.3']),
             ('front / back IV (event premium)', 'front_back_iv', [0, 1.1, 1.25, 99], ['< 1.10', '1.10..1.25', '> 1.25']),
             ('room to next level, ATR', 'room_atr', [-1, 0.25, 0.5, 1.0, 99], ['< 0.25', '0.25..0.5', '0.5..1.0', '> 1.0']),
             ('distance from level behind, ATR', 'behind_atr', [-1, 0.25, 0.5, 1.0, 99], ['< 0.25', '0.25..0.5', '0.5..1.0', '> 1.0']),
             ('position in day range (1 = at the extreme in the trade direction)', 'day_range_pos', [-0.01, 0.33, 0.67, 1.01], ['bottom third', 'middle', 'top third'])]
    L = []
    for name, col, bins, labels in specs:
        if col not in E or E[col].notna().sum() < 10: continue
        sub = E[E[col].notna()].copy(); cut = pd.cut(sub[col], bins, labels=labels)
        for lab in labels:
            m = (cut == lab).fillna(False)
            if m.sum() < 5: continue
            d, lo, hi = boot_diff(sub.assign(_m=m), m)
            L.append(dict(feature=name, bucket=lab, n=int(m.sum()), days=sub.loc[m, 'day'].nunique(), mean_ret=sub.loc[m, 'ret_pct'].mean(),
                          win=(sub.loc[m, 'ret_pct'] > 0).mean() * 100, diff_vs_rest=d, lo95=lo, hi95=hi))
    H = pd.DataFrame(L)
    if len(H): H['candidate'] = (H.n >= 30) & (H.days >= 8) & ((H.lo95 > 0) | (H.hi95 < 0))
    H.round(2).to_csv(f'{OUT}/H_entry_quality_levers.csv', index=False)
    md.append(f"**Entry quality, feeder trades ({len(E)} unique; medians):** theta {E.theta_pct_day.median():.1f} % of the premium per day "
              f"({E.theta_usd_day.median():+.0f} $ / contract / day); IV / HV {E.ivhv.median():.2f}; IV vs own 10-day {E.iv_vs_own.median():.2f}; front / back IV "
              f"{E.front_back_iv.median():.2f}; room to the next level {E.room_atr.median():.2f} ATR, level behind {E.behind_atr.median():.2f} ATR. "
              + f"{int(H.candidate.sum()) if len(H) else 0} candidate bucket(s) of {len(H)}"
              + ('' if not len(H) or not H.candidate.any() else ': ' + '; '.join(f"{r.feature} {r.bucket}: {r.mean_ret:+.1f} % (n {r.n}, {r.days} d; vs rest {r.diff_vs_rest:+.1f} [{r.lo95:+.1f}, {r.hi95:+.1f}])" for r in H[H.candidate].itertuples())) + '.')
    if len(st):
        done = st[st.status == 'done'][['day', 'occ']].drop_duplicates()
        EQ2 = EQ.assign(occ=EQ.symbol.astype(str).str.replace(' ', '')).merge(done, on=['day', 'occ'])
        EQ2.round(3).to_csv(f'{OUT}/H_entry_quality_alpaca.csv', index=False)
        if len(EQ2):
            md.append(f"**Entry quality, Alpaca trades ({len(EQ2)}):** " + '; '.join(
                f"{r.day[5:]} {r.ticker} {r.side[0]} {r.ret_pct:+.0f} %: theta {r.theta_pct_day:.0f} %/d, IV/HV {r.ivhv:.2f}, IV vs own {r.iv_vs_own:.2f}, "
                f"room {('%.2f' % r.room_atr) if r.room_atr == r.room_atr and r.room_atr != np.inf else 'open'} ATR to {r.next_level}" for r in EQ2.itertuples()) + '.')
    return md


def losers_more_time(PD, T, u, st, OUT):
    Q = []
    for fp in sorted(glob.glob(f'{PD}/quotes_*.csv')):
        if 'after' in fp: continue
        try: q = pd.read_csv(fp, usecols=['pt', 'symbol', 'bid']); q['day'] = os.path.basename(fp)[7:17]; Q.append(q)
        except Exception: pass
    for fp in sorted(glob.glob(f'{PD}/quotes_after_*.csv')):
        try: q = pd.read_csv(fp, usecols=['pt', 'symbol', 'bid']); q['day'] = os.path.basename(fp)[13:23]; Q.append(q)
        except Exception: pass
    if not Q: return ['**More time for losers:** no quote logs.']
    Q = pd.concat(Q); Q['occ'] = Q.symbol.astype(str).str.replace(' ', '')
    Q = Q.drop_duplicates(['day', 'occ', 'pt']).sort_values(['day', 'occ', 'pt'])
    qd = {k: v for k, v in Q.groupby(['day', 'occ'])}
    rows = []
    t = u.copy(); t['occ'] = t.symbol.astype(str).str.replace(' ', '')
    for r in t.itertuples():
        g = qd.get((r.day, r.occ))
        if g is None: continue
        e_pt = str(r.entry_pt)[11:16]; x_pt = str(r.exit_pt)[11:16]
        g = g[(g.pt > e_pt) & (g.pt <= x_pt)]
        for cut in (10, 15, 20):
            hit = g[g.bid <= r.entry_px * (1 - cut / 100)]
            if hit.empty: continue
            h = hit.iloc[0]
            rows.append(dict(day=r.day, occ=r.occ, cut=cut, cut_pt=h.pt, cut_ret=(h.bid / r.entry_px - 1) * 100, hold_ret=r.ret_pct, exit_reason=r.exit_reason))
    R = pd.DataFrame(rows); R.round(2).to_csv(f'{OUT}/I_losers_more_time.csv', index=False)
    if R.empty: return ['**More time for losers:** no trade fell 10 % or more while quotes were logged.']
    out = []
    for cut, g in R.groupby('cut'):
        d, lo, hi = boot_diff(pd.concat([g.assign(ret_pct=g.hold_ret, _m=True), g.assign(ret_pct=g.cut_ret, _m=False)]).reset_index(drop=True),
                              pd.Series([True] * len(g) + [False] * len(g)))
        out.append(f"-{cut} %: {len(g)} trades, sell then {g.cut_ret.mean():+.1f} % vs hold {g.hold_ret.mean():+.1f} % (holding {d:+.1f} pt [{lo:+.1f}, {hi:+.1f}]; "
                   f"{int((g.hold_ret > g.cut_ret).sum())} recovered above the cut, {int((g.hold_ret > 0).sum())} ended positive)")
    return ["**More time for losers? (feeder trades, 5-min quotes; sunk-cost check: once a contract is down, only what it does NEXT matters):** " + '; '.join(out) + '.']


def open_positions(PD, EQ, OUT):
    try: h = json.load(open(f'{PD}/alpaca_holdings.json'))
    except Exception: return []
    P = h.get('positions', []) or []
    if not P: return [f"**Open Alpaca positions ({h.get('updated', '')[:16]}):** none."]
    lines = []
    for p in P:
        sym = str(p.get('symbol', p.get('occ', '')))
        lines.append(f"{sym} x{p.get('qty', '?')} avg {p.get('avg_entry_price', p.get('avg', '?'))} now {p.get('current_price', p.get('mark', '?'))}")
    return [f"**Open Alpaca positions -- 'if we were in cash today, would we buy this exact contract at its current bid / ask and DTE?' (re-check vs the entry rules each day):** "
            + '; '.join(lines) + '.']


def selftest():
    import tempfile
    d = tempfile.mkdtemp(); p = f'{d}/paper'; b = f'{d}/bars'; os.makedirs(p); os.makedirs(b)
    pd.DataFrame({'day': ['2026-01-05', '2026-01-06'], 'equity': [100000.0, 99900.0], 'last_equity': [np.nan, 100000], 'cash': [0, 0]}).to_csv(f'{p}/alpaca_equity.csv', index=False)
    json.dump({'fills': [dict(time='2026-01-05T15:00:00Z', symbol='X260109C00010000', side='buy', qty='1', price='1.00'),
                         dict(time='2026-01-05T16:00:00Z', symbol='X260109C00010000', side='sell', qty='1', price='1.20'),
                         dict(time='2026-01-05T17:00:00Z', symbol='X260109C00010000', side='sell_short', qty='1', price='1.10')]},
              open(f'{p}/alpaca_fills_2026-01-05.json', 'w'))
    json.dump({'k': dict(day='2026-01-05', leader='ST1', occ='X260109C00010000', status='done', filled_px=1.0, sell_fill=1.2, ret_pct=20.0, note='')},
              open(f'{p}/alpaca_state.json', 'w'))
    pd.DataFrame({'day': ['2026-01-05'], 'ticker': ['X'], 'side': ['CALL'], 'symbol': ['X     260109C00010000'], 'exp': ['2026-01-09'],
                  'spread_pct': [4.0], 'iv': [0.5], 'hv20': [0.5], 'entry_px': [1.0], 'entry_pt': ['2026-01-05 07:00 PT'], 'spy_gap': [0.1],
                  'variant': ['ST1'], 'exit_px': [1.2], 'exit_pt': ['2026-01-05 08:00 PT'], 'exit_reason': ['x'], 'ret_pct': [20.0]}).to_csv(f'{p}/trades.csv', index=False)
    main(p, b, f'{d}/out')
    A = pd.read_csv(f'{d}/out/B_anomalies.csv'); C = pd.read_csv(f'{d}/out/C_sim_vs_real.csv')
    assert A.anomaly.str.contains('SHORT').any(), 'sell_short not flagged'
    assert abs(C.ret_gap.iloc[0]) < 1e-9 and abs(C.buy_slip_pct.iloc[0]) < 1e-9
    print('alpaca_review selftest OK')


if __name__ == '__main__':
    if sys.argv[1] == '--selftest': selftest(); sys.exit()
    main(*sys.argv[1:5])
