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
Usage: python -I alpaca_review.py <paper_dir (paper-data paper/)> <bars_dir (paper-data bars/ with m1_*.csv.gz)> <out_dir>"""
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


def main(PD, BD, OUT):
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
    open(f'{OUT}/summary.md', 'w').write('\n'.join(md) + '\n'); print('\n'.join(md))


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
    main(*sys.argv[1:4])
