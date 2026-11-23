# Colab cell: PAPER TRADER for the checklist v2 strategy with REAL Schwab quotes -> Drive screener_results/paper/
# Places NO orders. It only records what the strategy would have done, with the real bid / ask at every step.
# Run it in the SAME notebook as your Schwab login, AFTER the login cell (and after the morning snapshot cell, if you use it -- Colab runs them one after another).
# Start any time before 07:00 AM PT on a trading day and leave the tab open until it prints 'session done' (~1:05 PM PT).
#   07:00 PT  v2 top-5 picks (15-min / 1H / 5-min bars from Schwab, same rules as the research), contracts ATM + delta ~0.30 (0.20-0.35), ~7 DTE
#   entry     only if option spread <= 8 % and IV < HV20; paper fill = mid + 1/4 of the spread (below the ask)
#   exits     every 5 min: VWAP stop (5-min close on the wrong side of session VWAP), -40 % catastrophe, +15 % -> hold while the 5-min
#             momentum is still strong (aqua CALL / red PUT), sell when it fades or falls back to +16 %; everything still open is sold at 12:45 PT the same day (no overnight holds). Sells at the bid.
# If Colab disconnects and a position is left open, the next run sells it at the first check. Set TEST_MODE = True to see today's picks and contracts once (no positions).
TEST_MODE = False
import os, sys, json, time, subprocess, datetime as dt
import numpy as np, pandas as pd
from zoneinfo import ZoneInfo
from google.colab import drive
if not os.path.ismount('/content/drive'): drive.mount('/content/drive')
OUT = '/content/drive/MyDrive/screener_results/paper' + ('/test' if TEST_MODE else ''); os.makedirs(OUT, exist_ok=True)
PT, ET = ZoneInfo('America/Los_Angeles'), ZoneInfo('America/New_York')
if not os.path.exists('/content/st'):
    subprocess.run(['git', 'clone', '-q', '--depth', '1', 'https://github.com/hoo7er/screener-tester', '/content/st'], check=True)
sys.path.insert(0, '/content/st'); import tester.core as core
def _wma(s, n):
    n = int(n); w = np.arange(1, n + 1, dtype=float); v = s.values.astype(float); out = np.full(len(v), np.nan)
    if len(v) >= n: out[n - 1:] = np.convolve(v, w[::-1], mode='valid') / w.sum()
    return pd.Series(out, index=s.index)
core.wma = _wma

# ---------- Schwab client (schwab-py or schwabdev), reused from your login cell ----------
SCHWAB_CLIENT = None   # set to your client variable's name if it is not found automatically, e.g. 'client'
def _is_client(v):
    return 'schwab' in (type(v).__module__ or '').lower() and (hasattr(v, 'get_quotes') or hasattr(v, 'quotes'))
cl = globals().get(SCHWAB_CLIENT) if SCHWAB_CLIENT else next((v for v in list(globals().values()) if _is_client(v)), None)
if cl is None: raise SystemExit('No logged-in Schwab client found. Run your Schwab login cell first, then this cell.')
LIB = 'schwab-py' if hasattr(cl, 'get_quotes') else 'schwabdev'
def q_quotes(syms):
    out = {}
    for i in range(0, len(syms), 40):
        try: out.update(cl.get_quotes(syms[i:i + 40]).json() if LIB == 'schwab-py' else cl.quotes(syms[i:i + 40]).json())
        except Exception as ex: print('quote error', str(ex)[:80])
    return out
def q_hist5(sym, days):
    st, en = dt.datetime.now(ET) - dt.timedelta(days=days), dt.datetime.now(ET)
    try:
        if LIB == 'schwab-py': js = cl.get_price_history_every_five_minutes(sym, start_datetime=st, end_datetime=en, need_extended_hours_data=False).json()
        else: js = cl.price_history(sym, periodType='day', frequencyType='minute', frequency=5, startDate=int(st.timestamp() * 1000), endDate=int(en.timestamp() * 1000), needExtendedHoursData=False).json()
    except Exception as ex:
        print('history error', sym, str(ex)[:80]); return None
    c = pd.DataFrame(js.get('candles', []))
    if c.empty: return None
    c.index = pd.to_datetime(c.datetime, unit='ms', utc=True).dt.tz_convert(ET); c = c.rename(columns=str.capitalize)[['Open', 'High', 'Low', 'Close', 'Volume']]
    m = c.index.hour * 60 + c.index.minute; return c[(m >= 570) & (m < 960)].sort_index()
def q_chain(sym, side, d0, d1):
    try:
        if LIB == 'schwab-py':
            ct = cl.Options.ContractType.CALL if side == 'CALL' else cl.Options.ContractType.PUT
            js = cl.get_option_chain(sym, contract_type=ct, from_date=d0, to_date=d1, strike_count=40).json()
        else: js = cl.option_chains(sym, contractType=side, fromDate=d0.isoformat(), toDate=d1.isoformat(), strikeCount=40).json()
    except Exception as ex:
        print('chain error', sym, str(ex)[:80]); return []
    rows = []
    for ek, strikes in (js.get('callExpDateMap' if side == 'CALL' else 'putExpDateMap') or {}).items():
        for k, lst in strikes.items():
            for o in lst: rows.append(dict(exp=ek.split(':')[0], strike=float(k), symbol=o.get('symbol'), bid=o.get('bid'), ask=o.get('ask'), mark=o.get('mark'),
                                           delta=o.get('delta'), iv=o.get('volatility'), vol=o.get('totalVolume'), oi=o.get('openInterest')))
    return rows

TICKERS = ['NVDA', 'SPCX', 'AMZN', 'INTC', 'GOOG', 'MRNA', 'PLTR', 'ORCL', 'MRVL', 'BE', 'MSTR', 'CRM', 'CRWV', 'NBIS', 'LRCX', 'NFLX',
           'XOM', 'CRWD', 'QCOM', 'CSCO', 'COHR', 'KLAC', 'HOOD', 'NOW', 'ACN', 'MCD', 'MRK', 'ABBV', 'BA', 'SHOP', 'ANET', 'IBM', 'VRT',
           'NKE', 'UBER', 'COIN', 'BKNG', 'RKLB', 'C', 'ADBE', 'SMCI', 'GLW', 'MS', 'TJX', 'NXPI', 'APH', 'ARM', 'GILD', 'HPE']
SEC = pd.read_csv('/content/st/data/sectors.csv').set_index('ticker').sector.to_dict()
FAR = pd.Timestamp('2030-01-01', tz=ET)

# ---------- v2 checklist at the 07:00 PT bar (same rules as research/scripts/checklist_v2.py, 5-min squeeze for step 6) ----------
def v2_picks(today):
    t_end = pd.Timestamp(f'{today} 10:00', tz=ET); feats = []
    for tk in TICKERS:
        d5 = q_hist5(tk, 75)
        if d5 is None or len(d5) < 2000: continue
        d5 = d5[d5.index < t_end]
        d15 = d5.resample('15min').agg({'Open': 'first', 'High': 'max', 'Low': 'min', 'Close': 'last', 'Volume': 'sum'}).dropna(subset=['Close'])
        day, atr_s, sma_s = core.daily_from_15m(d15)
        a = core.build_tf(d15, 15, FAR); b = core.build_tf(core.to_1h(d15), 60, FAR); a5 = core.build_tf(d5, 5, FAR)
        if a is None or b is None or a5 is None: continue
        r = a.iloc[-1]
        if r.end != t_end: continue
        bb = b[b.end <= t_end].iloc[-1]; r5 = a5[a5.end <= t_end].iloc[-1]
        dd = t_end.normalize(); atr = atr_s.get(dd, np.nan); sma = sma_s.get(dd, np.nan)
        prev_close = day.Close[day.index < dd].iloc[-1] if (day.index < dd).any() else np.nan
        gap_atr = abs(d15[d15.index.normalize() == dd].Open.iloc[0] / prev_close - 1) * 100 / atr if atr == atr else np.nan
        fr = int(r5.sq in ('orange', 'red') or (r5.fired <= 4 and r5.tight >= 4))
        c = int(bb.pxv in ('above', 'inside')) + int(bb.mcol == 'yellow') + int(r.rib == 'lime') + int(r.mcol == 'aqua') + fr
        p = int(bb.pxv in ('below', 'inside')) + int(bb.mcol == 'blue') + int(r.rib == 'red') + int(r.mcol == 'red') + fr
        side = 'CALL' if (c >= 4 and c > p) else 'PUT' if (p >= 4 and p > c) else None
        dirn = 1 if side == 'CALL' else -1; e = dirn * (r.close / sma - 1) * 100 if sma == sma else np.nan
        ext = 0 if e != e else 15 if e <= atr else 8 if e <= 2 * atr else 0
        comp = {'orange': 25, 'red': 20, 'black': 10}.get(r.sq, 0)
        fire = 0 if not (r.fired == r.fired and r.tight >= 4) else 25 if r.fired <= 2 else 20 if r.fired <= 4 else 10 if r.fired <= 8 else 0
        chk = max(c, p); mv = r.mcol == ('aqua' if dirn > 0 else 'red')
        feats.append(dict(ticker=tk, side=side, chk=chk, c=c, p=p, close=r.close, atr=atr, gap_atr=gap_atr, comp=max(comp, fire), mv=mv, ext=ext))
    F = pd.DataFrame(feats)
    if F.empty: return F
    F['atr_rank'] = F.atr.rank(pct=True).fillna(0.5)
    F['opp'] = np.column_stack([F.chk / 5, F.comp / 25, F.mv.astype(float), F.ext / 15, F.atr_rank]) @ core.CUR_W
    S = F[F.side.notna() & (F.gap_atr <= 1.0)].sort_values(['chk', 'opp', 'ticker'], ascending=[False, False, True])
    keep, cnt = [], {}
    for i, rr in S.iterrows():
        s_ = SEC.get(rr.ticker, rr.ticker); s_ = rr.ticker if (not isinstance(s_, str) or s_ in ('', 'Unknown')) else s_
        if cnt.get(s_, 0) >= 2: continue
        cnt[s_] = cnt.get(s_, 0) + 1; keep.append(i)
        if len(keep) == 5: break
    return S.loc[keep]

def hv20(tk):
    d5 = q_hist5(tk, 45)
    if d5 is None: return np.nan
    c = d5.Close.groupby(d5.index.date).last(); return float(np.log(c).diff().tail(20).std() * np.sqrt(252))
def pick_contracts(tk, side, spot, today):
    d = pd.Timestamp(today); exp = (d + pd.Timedelta(days=4)); exp = exp + pd.Timedelta(days=(4 - exp.dayofweek) % 7)
    ch = q_chain(tk, side, (exp - pd.Timedelta(days=1)).date(), (exp + pd.Timedelta(days=7)).date())
    if not ch: return []
    C = pd.DataFrame(ch); C = C[pd.to_datetime(C.exp) >= d + pd.Timedelta(days=4)]
    if C.empty: return []
    C = C[C.exp == C.exp.min()].copy(); C['adelta'] = C.delta.abs()
    atm = C.iloc[(C.strike - spot).abs().argsort()[:1]]
    otm = C[(C.adelta >= 0.20) & (C.adelta <= 0.35)]; otm = otm.iloc[(otm.adelta - 0.30).abs().argsort()[:1]] if len(otm) else otm
    return [('ATM', atm.iloc[0])] + ([('d30', otm.iloc[0])] if len(otm) else [])

# ---------- state ----------
POS = f'{OUT}/positions.json'; TRADES = f'{OUT}/trades.csv'
pos = json.load(open(POS)) if os.path.exists(POS) else []
def save(): json.dump(pos, open(POS, 'w'), default=str)
def close_trade(p, px, why, now):
    p.update(status='closed', exit_px=px, exit_pt=now.strftime('%Y-%m-%d %H:%M PT'), exit_reason=why, ret_pct=round((px / p['entry_px'] - 1) * 100, 2))
    pd.DataFrame([p]).to_csv(TRADES, mode='a', header=not os.path.exists(TRADES), index=False)
    print('EXIT', p['ticker'], p['side'], p['kind'], why, f"{p['ret_pct']:+.1f}%", flush=True)
def sleep_until(t):
    w = (t - dt.datetime.now(PT)).total_seconds()
    if w > 0: time.sleep(w)

today = dt.datetime.now(PT).date()
if dt.date.weekday(today) >= 5: raise SystemExit('weekend -- nothing to do')
print('Schwab client:', LIB, '| open positions carried over:', sum(p['status'] == 'open' for p in pos))
PICKS = f'{OUT}/picks_{today}.csv'
def do_picks():
    P = v2_picks(today); rows = []
    print('v2 top 5:', [] if P.empty else list(zip(P.ticker, P.side)), flush=True)
    for r in (P.itertuples() if not P.empty else []):
        hv = hv20(r.ticker)
        for kind, o in pick_contracts(r.ticker, r.side, r.close, today):
            bid, ask = o.bid or 0, o.ask or 0; mid = (bid + ask) / 2 if ask else np.nan
            spr = (ask - bid) / mid * 100 if mid and mid > 0 else np.nan; iv = (o.iv or 0) / 100
            ok = bool(spr == spr and spr <= 8 and iv > 0 and iv < hv)
            why = 'taken' if ok else ('spread > 8%' if not (spr == spr and spr <= 8) else 'IV >= HV')
            rec = dict(day=str(today), ticker=r.ticker, side=r.side, chk=r.chk, kind=kind, symbol=o.symbol, exp=o.exp, strike=o.strike, delta=o.delta,
                       bid=bid, ask=ask, spread_pct=round(spr, 2) if spr == spr else None, iv=round(iv, 4), hv20=round(hv, 4), decision=why,
                       entry_px=round(mid + 0.25 * (ask - bid), 4) if mid == mid else None, entry_pt=dt.datetime.now(PT).strftime('%Y-%m-%d %H:%M PT'))
            rows.append(rec); print(r.ticker, r.side, kind, o.symbol, f'bid {bid} ask {ask} spread {spr:.1f}% IV {iv:.2f} HV {hv:.2f} ->', why, flush=True)
            if ok and not TEST_MODE: pos.append(dict(rec, status='open', held=False))
    pd.DataFrame(rows).to_csv(PICKS, index=False); save()
if TEST_MODE:
    do_picks(); raise SystemExit('TEST_MODE: picks and contracts shown above (saved to paper/test/), no positions opened.')

def check(now):
    op = [p for p in pos if p['status'] == 'open']
    if not op: return
    qs = q_quotes([p['symbol'] for p in op]); ql = []
    for tk in sorted({p['ticker'] for p in op}):
        d5 = q_hist5(tk, 6)
        if d5 is None: continue
        a5 = core.build_tf(d5, 5, FAR); td = d5[d5.index.date == now.astimezone(ET).date()]
        if a5 is None or td.empty: continue
        tp = (td.High + td.Low + td.Close) / 3; vwap = float((tp * td.Volume).sum() / max(td.Volume.sum(), 1)); last = a5.iloc[-1]
        for p in [p for p in op if p['ticker'] == tk]:
            q = (qs.get(p['symbol']) or {}).get('quote', {}); bid, ask = q.get('bidPrice'), q.get('askPrice')
            if not bid and not ask: continue
            ql.append(dict(pt=now.strftime('%H:%M'), symbol=p['symbol'], bid=bid, ask=ask, mark=q.get('mark'), stock=float(last.close), vwap=round(vwap, 4), mcol=last.mcol))
            s = 1 if p['side'] == 'CALL' else -1; e0 = p['entry_px']; strong = last.mcol == ('aqua' if s > 0 else 'red')
            if p['day'] != str(now.date()): close_trade(p, bid, 'left open overnight (Colab missed the 12:45 close)', now); continue
            if now.time() >= dt.time(12, 45): close_trade(p, bid, 'same-day close 12:45 PT', now); continue
            if bid <= 0.6 * e0: close_trade(p, bid, 'catastrophe -40%', now); continue
            if p['held']:
                if not strong: close_trade(p, bid, '5m trend faded after +15%', now); continue
                if bid <= 1.16 * e0: close_trade(p, bid, 'floor +16%', now); continue
            else:
                if p['day'] == str(now.date()) and now.time() < dt.time(7, 5): continue      # no exit before the first bar after entry
                if s * (float(last.close) - vwap) < 0: close_trade(p, bid, 'VWAP stop', now); continue
                if bid >= 1.15 * e0:
                    if strong: p['held'] = True; print('HOLD', p['ticker'], p['kind'], '+15% reached, 5-min trend still firing', flush=True)
                    else: close_trade(p, round(1.15 * e0, 4), 'target +15%', now); continue
    if ql: pd.DataFrame(ql).to_csv(QLOG, mode='a', header=not os.path.exists(QLOG), index=False)
    save()

# ---------- main loop: every 5 minutes from the open (06:30 PT) to 13:05 PT; picks at 07:00 PT ----------
QLOG = f'{OUT}/quotes_{today}.csv'
while True:
    now = dt.datetime.now(PT)
    if now.time() >= dt.time(13, 5): break
    if not os.path.exists(PICKS) and now.time() >= dt.time(7, 0, 40):
        do_picks(); continue
    if now.time() >= dt.time(6, 35): check(now)
    if os.path.exists(PICKS) and not any(p['status'] == 'open' for p in pos): break
    nxt = (now + dt.timedelta(minutes=5 - now.minute % 5)).replace(second=25, microsecond=0)
    if not os.path.exists(PICKS) and nxt.time() > dt.time(7, 0, 40) and now.time() < dt.time(7, 0, 40): nxt = dt.datetime.combine(today, dt.time(7, 0, 40), PT)
    sleep_until(nxt)
print('session done | open positions:', sum(p['status'] == 'open' for p in pos), '| trades file:', TRADES)
