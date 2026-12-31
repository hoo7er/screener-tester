# Colab cell: PAPER TRADER for the checklist v2 strategy with REAL Schwab quotes -> Drive screener_results/paper/
# Places NO orders. It records what the strategy would have done, with the real bid / ask at every step, under 6 rule sets at once (P0 = main; P1-P5 each change one parameter),
# P7 = P0 with a -20 % daily loss limit, plus P6: a separate 'late scan' stream that re-checks v2 every 15 min from 07:15 to 09:30 PT and enters up to 2 NEW setups per scan.
# Run it in the SAME notebook as your Schwab login, AFTER the login cell (and after the morning snapshot cell, if you use it -- Colab runs them one after another).
# Start before 07:00 AM PT on a trading day (entries are only made between 07:00 and 07:15 PT) and leave the tab open until it prints 'session done' (~1:05 PM PT).
#   07:00 PT  v2 top-5 picks (15-min / 1H / 5-min bars from Schwab, same rules as the research), contracts ATM + delta ~0.30 (0.20-0.35), ~7 DTE
#   entry     only if option spread <= 8 % and IV < HV20 (P0 also sits out days SPY opens >= 1 % from its prior close); paper fill = mid + 1/4 of the spread (below the ask)
#   exits     every 5 min: VWAP stop (5-min close on the wrong side of session VWAP), -40 % catastrophe, +15 % -> hold while the 5-min
#             momentum is still strong (aqua CALL / red PUT), sell when it fades or falls back to +16 %; everything still open is sold at 12:45 PT the same day (no overnight holds). Sells at the bid.
# P8 (added 2026-11-30, user: 'NO market orders'): P0's rules with LIMIT ORDERS ONLY. Buy limit = mid + 1/4 spread, counted as filled only when a later real quote's
#   ask is <= that limit within 15 min (else no trade). Every exit except the +15% target (already a limit) = sell limit at mid - 1/4 spread; filled at the next 5-min check
#   if the bid is >= it, otherwise the limit is moved to the bid (still a limit order, never a market order) and filled there.
# P9 (added 2026-12-01, user: 'limit buy at the mid point, reduce our costs per trade'): P8 with both limits AT THE MID. Buy limit = mid (07:00 PT quote), filled only when a
#   later real quote's ask is <= the mid within 15 min (else no trade); exits = sell limit at the mid of the trigger quote, filled at the next check if bid >= it, else moved to the bid.
# P10 (added 2026-12-02, user: 'buy around mid, sell at ask ONLY'): P9's mid buy; EVERY exit (incl. the +15 % target) = sell limit at the current ASK, filled at a later check
#   only if the bid has risen to it, else re-posted at the new ask every 5 min; if still unfilled at 12:45 PT (or posted at/after 12:45 and unfilled at the next check) -> sold at the bid.
# P1m-P7m (added 2026-12-02, user: 'make that rule apply to all P's'): each of P1-P7 with P10's execution (buy limit at the mid, sell only at the ask, bid at 12:45 if unfilled).
#   The originals P0-P9 keep running unchanged so their records are not mixed; P0's mid/ask twin is P10. P6m's late-scan entries also wait for the ask to reach the mid (15 min).
# ...g twins (added 2026-12-02, user's day rule: 'sit out the whole day when SPY or QQQ opens under 0.5 % or over 5 %'): every rule set that skips SPY-gap days (>= 1 %) gets a twin
#   that instead enters ONLY when BOTH SPY and QQQ open 0.5-5 % (either direction) from their prior close; a missing SPY / QQQ quote = no entry. Originals unchanged.
# PROFIT LOCK + STALE CLOSE (added 2026-12-07, user: 'sell immediately at that profit ... update that to all strategies so they dont keep on contracts; we dont let theta reduce our unrealized gains'):
#   EVERY rule set (all P's and every twin) now sells at the BID at the first 5-min check where the bid is >= +15 % over its entry (PROFIT_LOCK), including the hold-while-the-trend-fires sets and the
#   sell-at-the-ask sets (no more waiting for a momentum fade or for the bid to reach the ask). Anything still open past its max hold (same-day sets on a later date, day-2 sets on the third trading day: the
#   trader did not run at the close) is sold at the bid at the first check, labelled 'left open overnight (stale close at the bid)' so paper_bench keeps it out of the averages as an outage row.
#   Earlier rows keep the rules they were run under; results before and after this date are not comparable for the hold / ask sets.
# ...w twins (added 2026-12-07, user: 'all strategies look and execute trades to their likeliness and stop entries at 10am'): every rule set that enters at 07:00 PT gets a twin
#   that also enters LATER, until 10:00 PT: the 07:00 top 5 as usual (or the current top 5 if the session starts after 07:15), then at every 15-min bar close 07:15-10:00 PT
#   each ticker in the current v2 top 5 that this twin family has not entered today (same contract rules: spread <= 8 %, IV < HV20, its day filter; same exits / execution).
#   No entries after 10:00 PT. Originals unchanged (07:00 only; P6 keeps its 07:15-09:30, 2-per-scan late scan).
# ...f twins (added 2026-12-07, user: 'our entries and using the 15 min chart is what is making us lose ... this has to change'): every 07:00 rule set (originals, m, g) gets a twin
#   whose ENTRY SIGNAL is the checklist one timeframe faster -- signal chart 5-min (was 15-min), trend chart 15-min (was 1H), squeeze step 5-min -- rescanned at EVERY 5-min bar
#   close from 06:45 to 10:00 PT; it enters each ticker in that 5-min top 5 that the f family has not entered today (same contract filters, day filter, execution and exits).
# ...c1 / c2 / c3 (added 2026-12-07, user: '5 min timeframe looked at first, then the 15min and 1h to confirm that a move is potentially arising ... the 15min and 1hr trends are
#   barely forming ... find the right combinations of signals'): MULTI-TIMEFRAME entries, scanned at every 5-min bar close 06:45-10:00 PT on all 49 tickers (closed bars only).
#   5-min first: squeeze ON (orange / red) on each of the last 3 closed 5-min bars AND 5-min momentum turning (CALL: yellow or aqua; PUT: blue or red) = the direction.
#   Then 15-min and 1H (last CLOSED bar of each), 'barely forming':  coiled = dot orange / red / black, or fired <= 2 bars ago;
#     turning = CALL: yellow, or aqua for <= 2 bars; PUT: blue, or red for <= 2 bars.
#   c1 = 5-min + both coiled; c2 = 5-min + both turning; c3 = 5-min + both coiled AND turning. Gap <= 1 ATR. Enter at that 5-min close; one entry per ticker per day,
#   at most 5 per day per combination (first come; ties: longer 5-min squeeze). Run with the execution / exits of P0, P10, P4 and P5 (P0c1-3, P10c1-3, P4c1-3, P5c1-3;
#   P4 / P5 added because they had the most losing trades so far).
#   Every scan's per-ticker states are logged to mtf_states_<day>.csv, so other combinations can be examined later (descriptive; a new combination needs its own registration).
# If Colab disconnects and a position is left open, the next run sells it at the first check. Set TEST_MODE = True to see today's picks and contracts once (no positions).
TEST_MODE = False
import os, sys, json, time, math, random, threading, zlib, glob, datetime as dt
import numpy as np, pandas as pd
from zoneinfo import ZoneInfo
from google.colab import drive
if not os.path.ismount('/content/drive'): drive.mount('/content/drive')
OUT = '/content/drive/MyDrive/screener_results/paper' + ('/test' if TEST_MODE else ''); os.makedirs(OUT, exist_ok=True)
PT, ET = ZoneInfo('America/Los_Angeles'), ZoneInfo('America/New_York')
# ---------- indicator code embedded from the screener (tester/core.py), so no GitHub download is needed ----------
class _Core: pass
core = _Core()
NY = "America/New_York"

# ---------------- Settings (same as the notebook) ----------------
SQ_LENGTH, BB_MULT, KC_MULTS = 20, 1.5, (1.0, 1.5, 2.0)
HMA_LENGTH, KAHLMAN_GAIN = 22, 0.7
FIRE_WINDOW = 4          # a squeeze that fired within this many bars counts as "fresh"
MIN_TIGHT_BARS = 4       # a fire only counts if orange/red showed this many bars before it
MIN_SCORE = 5            # of 6, needed to call a side a "setup"
WARMUP_BARS = 60
MAX_DAYS = 60            # trading days of bars used for indicators (same in live and settle)
CUR_W = np.array([40, 25, 10, 15, 10], float)   # opp weights: checks, timing, momentum, extension, movement



# ---------------- Indicator ports ----------------
def wma(s, n):
    n = int(n)
    w = np.arange(1, n + 1)
    v = np.asarray(s, dtype=float); out = np.full(len(v), np.nan)
    if len(v) >= n:
        out[n - 1:] = (np.lib.stride_tricks.sliding_window_view(v, n) @ w) / w.sum()          # same weights, same division; windows with a NaN give NaN as the rolling version did
    return pd.Series(out, index=s.index) if isinstance(s, pd.Series) else pd.Series(out)


def hma(x, n):
    return wma(2 * wma(x, n / 2) - wma(x, n), round(math.sqrt(n)))


def hma3(x, n):
    p = n / 2
    return wma(3 * wma(x, p / 3) - wma(x, p / 2) - wma(x, p), p)


def kahlman(x, g):
    out = np.full(len(x), np.nan)
    kf_prev, velo_prev = None, 0.0
    for i, xv in enumerate(x):
        if np.isnan(xv):
            continue
        base = xv if kf_prev is None else kf_prev
        dk = xv - base
        smooth = base + dk * math.sqrt(g * 2)
        velo = velo_prev + g * dk
        kf_prev, velo_prev = smooth + velo, velo
        out[i] = kf_prev
    return out


def ribbon(d):
    price = (d["High"] + d["Low"]) / 2
    a = pd.Series(kahlman(hma(price, HMA_LENGTH).values, KAHLMAN_GAIN), index=d.index)
    b = pd.Series(kahlman(hma3(d["Close"], HMA_LENGTH).values, KAHLMAN_GAIN), index=d.index)
    return a, b


def linreg(y, n):
    x = np.arange(n)
    xm = x.mean()
    sxx = ((x - xm) ** 2).sum()
    v = y.values.astype(float)
    out = np.full(len(v), np.nan)
    if len(v) >= n:
        win = np.lib.stride_tricks.sliding_window_view(v, n)
        wm = win.mean(axis=1)
        out[n - 1:] = wm + (((x - xm) * (win - wm[:, None])).sum(axis=1) / sxx) * (n - 1 - xm)       # a window holding a NaN gives NaN, as the loop's "continue" left it
    return pd.Series(out, index=y.index)


def squeeze_calc(d):
    c, h, l = d["Close"], d["High"], d["Low"]
    basis = c.rolling(SQ_LENGTH).mean()
    dev = BB_MULT * c.rolling(SQ_LENGTH).std(ddof=0)
    bb_u, bb_l = basis + dev, basis - dev
    prev = c.shift(1)
    tr = pd.concat([h - l, (h - prev).abs(), (l - prev).abs()], axis=1).max(axis=1)
    dev_kc = tr.rolling(SQ_LENGTH).mean()
    comb = lambda p, q: p | q                      # same as your Pine script
    hi_sq = comb(bb_l >= basis - dev_kc * KC_MULTS[0], bb_u <= basis + dev_kc * KC_MULTS[0])
    mid_sq = comb(bb_l >= basis - dev_kc * KC_MULTS[1], bb_u <= basis + dev_kc * KC_MULTS[1])
    low_sq = comb(bb_l >= basis - dev_kc * KC_MULTS[2], bb_u <= basis + dev_kc * KC_MULTS[2])
    state = pd.Series(np.where(hi_sq, "orange", np.where(mid_sq, "red", np.where(low_sq, "black", "green"))),
                      index=d.index)
    mid = ((h.rolling(SQ_LENGTH).max() + l.rolling(SQ_LENGTH).min()) / 2 + basis) / 2
    return state, linreg(c - mid, SQ_LENGTH)


# ---------------- Time helpers ----------------
def to_et(d):
    d = d.copy()
    idx = d.index
    d.index = (idx.tz_localize(NY) if idx.tz is None else idx).tz_convert(NY)
    return d


def bar_end(ts, minutes):
    return min(ts + pd.Timedelta(minutes=minutes), ts.normalize() + pd.Timedelta(hours=16))


def bar_ends(idx, minutes):
    """bar_end for a whole index at once (same rule: bar start + length, capped at 16:00)."""
    a, b = idx + pd.Timedelta(minutes=minutes), idx.normalize() + pd.Timedelta(hours=16)
    return a.where(a <= b, b)


def regular_et(d):
    d = to_et(d)[["Open", "High", "Low", "Close", "Volume"]].dropna(subset=["Close"])
    return d.between_time("09:30", "15:59")


def to_1h(d):
    """9:30-aligned hourly bars built from 15m bars (last bar = 15:30-16:00)."""
    return d.resample("60min", offset="30min").agg(
        {"Open": "first", "High": "max", "Low": "min", "Close": "last", "Volume": "sum"}).dropna(subset=["Close"])


def last_days(d, n=MAX_DAYS):
    days = d.index.normalize().unique()
    return d[d.index >= days[-n]] if len(days) > n else d


def daily_from_15m(d):
    day = d.groupby(d.index.normalize()).agg(Open=("Open", "first"), High=("High", "max"),
                                             Low=("Low", "min"), Close=("Close", "last"))
    prev = day["Close"].shift(1)
    tr = pd.concat([day.High - day.Low, (day.High - prev).abs(), (day.Low - prev).abs()], axis=1).max(axis=1)
    atr_pct = (tr.rolling(14).mean() / day["Close"] * 100).shift(1)      # known BEFORE each day
    sma20 = day["Close"].rolling(20).mean().shift(1)
    return day, atr_pct, sma20


def _runlen(flag):
    out = np.zeros(len(flag), int)
    c = 0
    for i, x in enumerate(flag):
        c = c + 1 if x else 0
        out[i] = c
    return out


# ---------------- Features for one timeframe ----------------
def build_tf(d, minutes, now):
    d = to_et(d)
    ends = bar_ends(d.index, minutes)
    keep = np.asarray(ends <= now)
    d, ends = d[keep], ends[keep]
    if len(d) < WARMUP_BARS + 60:
        return None
    state, mom = squeeze_calc(d)
    a, b = ribbon(d)
    n = len(d)
    st = state.values
    green = st == "green"
    trans = green & ~np.r_[False, green[:-1]]
    pos = np.arange(n)
    fired = pos - pd.Series(np.where(trans, pos, np.nan)).ffill().values
    tl = np.full(n, np.nan)       # orange/red bars right before a fire
    pb = np.full(n, np.nan)       # black bars right before a fire
    for i in np.flatnonzero(trans):
        j, c, k = i - 1, 0, 0
        while j >= 0 and st[j] != "green":
            c += int(st[j] in ("orange", "red"))
            k += int(st[j] == "black")
            j -= 1
        tl[i], pb[i] = c, k
    m, mp = mom.values, mom.shift(1).values
    mcol = np.where(m > 0, np.where(m > mp, "aqua", "blue"), np.where(m < mp, "red", "yellow"))
    lo, hi = np.minimum(a.values, b.values), np.maximum(a.values, b.values)
    cl = d["Close"].values
    out = pd.DataFrame({"end": ends, "open": d["Open"].values, "high": d["High"].values,
                        "low": d["Low"].values, "close": cl, "sq": st, "mom": m, "mcol": mcol,
                        "rib": np.where(b.values > a.values, "lime", "red"),
                        "pxv": np.where(cl > hi, "above", np.where(cl < lo, "below", "inside")),
                        "fired": fired, "tight": pd.Series(tl).ffill().values,
                        "pre_black": pd.Series(pb).ffill().values,
                        "run_aqua": _runlen(mcol == "aqua"), "run_red": _runlen(mcol == "red")})
    return out.iloc[WARMUP_BARS:].reset_index(drop=True)



for _n in ["wma","hma","hma3","kahlman","ribbon","linreg","squeeze_calc","to_et","bar_end","regular_et","to_1h","daily_from_15m","_runlen","build_tf"]:
    setattr(core, _n, globals()[_n])
core.CUR_W, core.WARMUP_BARS, core.FIRE_WINDOW, core.MIN_TIGHT_BARS = CUR_W, WARMUP_BARS, FIRE_WINDOW, MIN_TIGHT_BARS
def _wma(s, n):
    n = int(n); w = np.arange(1, n + 1, dtype=float); v = s.values.astype(float); out = np.full(len(v), np.nan)
    if len(v) >= n: out[n - 1:] = np.convolve(v, w[::-1], mode='valid') / w.sum()
    return pd.Series(out, index=s.index)
wma = _wma; core.wma = _wma

# ---------- Schwab client (schwab-py or schwabdev), reused from your login cell ----------
SCHWAB_CLIENT = None   # set to your client variable's name if it is not found automatically, e.g. 'client'
def _is_client(v):
    return 'schwab' in (type(v).__module__ or '').lower() and (hasattr(v, 'get_quotes') or hasattr(v, 'quotes'))
cl = globals().get(SCHWAB_CLIENT) if SCHWAB_CLIENT else next((v for v in list(globals().values()) if _is_client(v)), None)
if cl is None: raise SystemExit('No logged-in Schwab client found. Run your Schwab login cell first, then this cell.')
LIB = 'schwab-py' if hasattr(cl, 'get_quotes') else 'schwabdev'
AUTH_WORDS = ('unsupported_token_type', 'invalid_grant', 'invalid_client')       # the Schwab login itself is rejected (not a passing hiccup)
def auth_seen(ex=None):
    """Call with the exception of a failed Schwab call (counts login rejections) or with nothing after a success (resets the count)."""
    if ex is None: AUTH_ERR['n'] = 0; return
    if any(w in str(ex) for w in AUTH_WORDS):
        AUTH_ERR['n'] += 1; AUTH_ERR['first'] = AUTH_ERR['first'] or dt.datetime.now(PT); AUTH_ERR['last'] = str(ex)[:300]
def auth_watch():
    """Main loop, every 5 min: after 10 login rejections in a row (nothing succeeded in between) the run FAILS LOUDLY (red job, GitHub e-mail, ALERT file in the paper folder)."""
    if AUTH_ERR['n'] < 10: return
    msg = f"ALERT {dt.datetime.now(PT):%Y-%m-%d %H:%M} PT: Schwab login rejected {AUTH_ERR['n']} times in a row since {AUTH_ERR['first']:%H:%M} PT -- renew the Schwab login and update the SCHWAB_REFRESH_TOKEN secret. Last error: {AUTH_ERR['last']}"
    try: open(f'{OUT}/ALERT_{today}.txt', 'a').write(msg + '\n')
    except Exception: pass
    save(); print('##[error]' + msg, flush=True)
    raise RuntimeError(msg)
import threading as _thr
CALL_T = {'quote': [], 'chain': []}; _CALL_L = _thr.Lock()                  # per-call seconds since the last round log (measurement only)
def _call_t(kind, t0):
    try:
        with _CALL_L: CALL_T[kind].append(time.time() - t0)
    except Exception: pass
def q_quotes(syms):
    _t0 = time.time()
    try: return _q_quotes(syms)
    finally: _call_t('quote', _t0)
def _q_quotes(syms):
    out = {}
    for i in range(0, len(syms), 40):
        try: out.update(cl.get_quotes(syms[i:i + 40]).json() if LIB == 'schwab-py' else cl.quotes(syms[i:i + 40]).json()); auth_seen()
        except Exception as ex: print('quote error', str(ex)[:80]); auth_seen(ex)
    return out
def q_hist5(sym, days):
    st, en = dt.datetime.now(ET) - dt.timedelta(days=days), dt.datetime.now(ET)
    try:
        if LIB == 'schwab-py': js = cl.get_price_history_every_five_minutes(sym, start_datetime=st, end_datetime=en, need_extended_hours_data=False).json()
        else: js = cl.price_history(sym, periodType='day', frequencyType='minute', frequency=5, startDate=int(st.timestamp() * 1000), endDate=int(en.timestamp() * 1000), needExtendedHoursData=False).json()
    except Exception as ex:
        print('history error', sym, str(ex)[:80]); auth_seen(ex); return None
    auth_seen()
    c = pd.DataFrame(js.get('candles', []))
    if c.empty: return None
    c.index = pd.to_datetime(c.datetime, unit='ms', utc=True).dt.tz_convert(ET); c = c.rename(columns=str.capitalize)[['Open', 'High', 'Low', 'Close', 'Volume']]
    m = c.index.hour * 60 + c.index.minute; return c[(m >= 570) & (m < 960)].sort_index()
def q_chain(sym, side, d0, d1):
    _t0 = time.time()
    try: return _q_chain(sym, side, d0, d1)
    finally: _call_t('chain', _t0)
def _q_chain(sym, side, d0, d1):
    try:
        if LIB == 'schwab-py':
            ct = cl.Options.ContractType.CALL if side == 'CALL' else cl.Options.ContractType.PUT
            js = cl.get_option_chain(sym, contract_type=ct, from_date=d0, to_date=d1, strike_count=40).json()
        else: js = cl.option_chains(sym, contractType=side, fromDate=d0.isoformat(), toDate=d1.isoformat(), strikeCount=40).json()
    except Exception as ex:
        print('chain error', sym, str(ex)[:80]); auth_seen(ex); return []
    auth_seen()
    rows = []
    for ek, strikes in (js.get('callExpDateMap' if side == 'CALL' else 'putExpDateMap') or {}).items():
        for k, lst in strikes.items():
            for o in lst: rows.append(dict(exp=ek.split(':')[0], strike=float(k), symbol=o.get('symbol'), bid=o.get('bid'), ask=o.get('ask'), mark=o.get('mark'),
                                           delta=o.get('delta'), iv=o.get('volatility'), vol=o.get('totalVolume'), oi=o.get('openInterest')))
    return rows

TICKERS = ['NVDA', 'SPCX', 'AMZN', 'INTC', 'GOOG', 'MRNA', 'PLTR', 'ORCL', 'MRVL', 'BE', 'MSTR', 'CRM', 'CRWV', 'NBIS', 'LRCX', 'NFLX',
           'XOM', 'CRWD', 'QCOM', 'CSCO', 'COHR', 'KLAC', 'HOOD', 'NOW', 'ACN', 'MCD', 'MRK', 'ABBV', 'BA', 'SHOP', 'ANET', 'IBM', 'VRT',
           'NKE', 'UBER', 'COIN', 'BKNG', 'RKLB', 'C', 'ADBE', 'SMCI', 'GLW', 'MS', 'TJX', 'NXPI', 'APH', 'ARM', 'GILD', 'HPE']
SEC = {'ABBV': 'Healthcare', 'ACN': 'Technology', 'ADBE': 'Technology', 'AMZN': 'Consumer Cyclical', 'ANET': 'Technology', 'APH': 'Technology', 'ARM': 'Technology', 'BA': 'Industrials', 'BE': 'Industrials', 'BKNG': 'Consumer Cyclical', 'C': 'Financial Services', 'COHR': 'Technology', 'COIN': 'Financial Services', 'CRM': 'Technology', 'CRWD': 'Technology', 'CRWV': 'Technology', 'CSCO': 'Technology', 'GILD': 'Healthcare', 'GLW': 'Technology', 'GOOG': 'Communication Services', 'HOOD': 'Financial Services', 'HPE': 'Technology', 'IBM': 'Technology', 'INTC': 'Technology', 'KLAC': 'Technology', 'LRCX': 'Technology', 'MCD': 'Consumer Cyclical', 'MRK': 'Healthcare', 'MRNA': 'Healthcare', 'MRVL': 'Technology', 'MS': 'Financial Services', 'MSTR': 'Technology', 'NBIS': 'Communication Services', 'NFLX': 'Communication Services', 'NKE': 'Consumer Cyclical', 'NOW': 'Technology', 'NVDA': 'Technology', 'NXPI': 'Technology', 'ORCL': 'Technology', 'PLTR': 'Technology', 'QCOM': 'Technology', 'RKLB': 'Industrials', 'SHOP': 'Technology', 'SMCI': 'Technology', 'SPCX': 'Industrials', 'TJX': 'Consumer Cyclical', 'UBER': 'Technology', 'VRT': 'Industrials', 'XOM': 'Energy'}
FAR = pd.Timestamp('2030-01-01', tz=ET)

# ---------- v2 checklist at the 07:00 PT bar (same rules as research/scripts/checklist_v2.py, 5-min squeeze for step 6) ----------
HIST = {}
def get_d5(tk):
    if tk not in HIST:
        HIST[tk] = q_hist5(tk, 75)
    else:
        new = q_hist5(tk, 1)
        if new is not None and HIST[tk] is not None: HIST[tk] = pd.concat([HIST[tk], new])[lambda x: ~x.index.duplicated(keep='last')].sort_index()
    return HIST[tk]
def v2_picks(today, t_end=None):
    t_end = t_end or pd.Timestamp(f'{today} 10:00', tz=ET); feats = []
    for tk in TICKERS:
        d5 = get_d5(tk)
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

def v2_picks_fast(today, t_end):
    """Checklist v2 one timeframe faster (f twins): signal = 5-min bars (ribbon, momentum, squeeze / fire, compression), trend = 15-min bars (price vs ribbon, momentum),
    squeeze step = 5-min; scored and ranked exactly like v2_picks (>= 4 of 5, gap <= 1 ATR, opp, max 2 per sector, top 5). t_end = the 5-min bar close (ET)."""
    feats = []
    for tk in TICKERS:
        d5 = get_d5(tk)
        if d5 is None or len(d5) < 2000: continue
        d5 = d5[d5.index < t_end - pd.Timedelta(minutes=5) + pd.Timedelta(seconds=1)]          # bars that have CLOSED by t_end
        d15 = d5.resample('15min').agg({'Open': 'first', 'High': 'max', 'Low': 'min', 'Close': 'last', 'Volume': 'sum'}).dropna(subset=['Close'])
        day, atr_s, sma_s = core.daily_from_15m(d15)
        a = core.build_tf(d5, 5, FAR); b = core.build_tf(d15, 15, FAR)
        if a is None or b is None: continue
        r = a.iloc[-1]
        if r.end != t_end: continue
        bb = b[b.end <= t_end].iloc[-1]
        dd = t_end.normalize(); atr = atr_s.get(dd, np.nan); sma = sma_s.get(dd, np.nan)
        prev_close = day.Close[day.index < dd].iloc[-1] if (day.index < dd).any() else np.nan
        gap_atr = abs(d5[d5.index.normalize() == dd].Open.iloc[0] / prev_close - 1) * 100 / atr if atr == atr else np.nan
        fr = int(r.sq in ('orange', 'red') or (r.fired <= 4 and r.tight >= 4))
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

# FOUNDATION ENTRY RULE (owner, 2026-12-16): do not enter unless the stock's last closed 5-min bar is at least VWAP_MIN_PCT on the RIGHT side of session VWAP for the trade
# (call: close above VWAP, put: close below). VWAP_MIN_PCT = 1.6 (owner, 2026-12-16; chosen between 1.5 and 1.75 on the Dec 7-16 data, re-check after a week of vwap_gate logs). It is the same test the VWAP stop uses, so an entry that
# the stop would sell on the first check can no longer happen. Applies to every rule set except the random controls (RC, STC), which stay unchanged as the baseline.
# Missing data = no entry (logged). Every decision is logged to entry_gate_<day>.csv (the evidence for tuning the numbers; was vwap_gate_<day>.csv until 2026-12-16). The gate looks at CLOSED 5-min bars only (changed 2026-12-17).
VWAP_MIN_PCT = 1.0                           # owner, 2026-12-21: the floor was 1.6 (too strict: 4 of 101 setups passed on Dec 17); now a BAND, 1.0 to 1.5 % on the right side of VWAP
VWAP_MAX_PCT = 1.5                           # ceiling of the band: further from VWAP is stretched
MAX_DAY_MOVE_PCT = 6.0                       # owner authority, 2026-12-17 (see entry_gate): no entry when the stock already moved more than this in the trade's direction versus the prior close
NOCHASE_WHY = f'stock already moved over {MAX_DAY_MOVE_PCT} % from the prior close, chasing'
VWAP_WHY = f'stock not between {VWAP_MIN_PCT} and {VWAP_MAX_PCT} % on the right side of VWAP'
TREND_WHY = '5-min ribbon and momentum not both in the trade direction'
# 5-MIN CONFIRM (owner, 2026-12-17): the S&P 500 sets (ST) are signalled on 15-min bars, and their entry comes minutes later. Before buying, the stock's own last CLOSED 5-min bars are re-read:
# the 5-min ribbon and the 5-min momentum colour must both point the trade's way (call: lime + aqua, put: red + red) AND the VWAP rule above must hold. All bars here are closed bars only.
# RUN CAP (owner, 2026-12-17, after BE was bought at the top of a +5 % first hour): no entry if the stock has already run more than RUN_CAP_ATR daily ranges (ATR10, in dollars) from today's open in the trade's direction.
# (0.5 since 2026-12-21, owner authority: CRM bought late in the leg.) 0.8 was what would have blocked that BE entry (it had run 0.84); it applies to every gated rule set and is NOT re-checked later (a pullback entry needs its own research). Missing ATR = no entry.
# VOLUME LOG (owner, 2026-12-17): every decision also records 5-min and 1-min volume features (vs the same time of day on earlier days, change vs the previous bar, rising 3 bars in a row). They change NO decision: research data.
# Every decision is logged once per stock and 5-min bucket to entry_gate_<day>.csv.
RUN_CAP_ATR = 0.5                                # 0.8 until 2026-12-21; replay of 288 past entries: trades that had already run 0.5+ ATR averaged -9.2 % vs -4.7 % for the rest
RUN_WHY = f'stock already ran more than {RUN_CAP_ATR} ATR from the open'
# 1-HOUR FADE (owner, 2026-12-21, after the CRM put was bought when its leg was already dying): no entry when the stock's own 1-hour trend (move over the last 12 closed 5-min bars) has already faded in the trade's direction:
# it is below H1_FADE_FRAC of the peak it reached over the last hour (peak at least H1_PEAK_MIN %), or it is flat/against (at most H1_FLAT %). Needs 25 closed 5-min bars today (from 08:35 PT); before that the check does nothing.
# Replay of 85 past entries after 08:35 PT: blocked 38 averaged -9.9 % (16 % win), kept 47 averaged +0.6 % (51 % win).
H1_FADE_FRAC, H1_PEAK_MIN, H1_FLAT = 0.5, 0.3, 0.1
H1_WHY = '1-hour trend already fading or flat in the trade direction'
def h1_moves(closes):
    """Unsigned 1-hour moves (percent, over 12 bars) at each of the last 13 closed 5-min bars, or None with fewer than 25 closes."""
    c = [float(x) for x in closes]
    if len(c) < 25: return None
    return [(c[j] - c[j - 12]) / c[j] * 100 for j in range(len(c) - 13, len(c))]
def h1_ok(moves, sgn):
    """False if the 1-hour trend in direction sgn (+1 call, -1 put) has faded or is flat; True when there is no data."""
    if moves is None: return True
    m = [sgn * x for x in moves]; cur, pk = m[-1], max(m)
    return not ((pk > H1_PEAK_MIN and cur < H1_FADE_FRAC * pk) or cur <= H1_FLAT)
_FS = {}; _VG = {}
def q_hist1(sym, days=2):
    """1-min regular-hours bars (None if the client cannot serve them). Used only for the volume log."""
    st, en = dt.datetime.now(ET) - dt.timedelta(days=days), dt.datetime.now(ET)
    try:
        if hasattr(cl, 'get_price_history_every_minute'): js = cl.get_price_history_every_minute(sym, start_datetime=st, end_datetime=en, need_extended_hours_data=False).json()
        elif hasattr(cl, '_hist'): js = cl._hist(sym, 'minute', 1, st, en, False).json()
        else: return None
    except Exception: return None
    c = pd.DataFrame((js or {}).get('candles', []))
    if c.empty: return None
    c.index = pd.to_datetime(c.datetime, unit='ms', utc=True).dt.tz_convert(ET); c = c.rename(columns=str.capitalize)[['Open', 'High', 'Low', 'Close', 'Volume']]
    m = c.index.hour * 60 + c.index.minute; return c[(m >= 570) & (m < 960)].sort_index()
def _atr10(d5, today_date):
    """Mean true range (dollars) of the 10 sessions before today, from 5-min bars. NaN if fewer than 10 earlier sessions."""
    dd = d5.groupby(d5.index.date).agg(h=('High', 'max'), l=('Low', 'min'), c=('Close', 'last')); pc = dd.c.shift(1)
    tr = pd.concat([dd.h - dd.l, (dd.h - pc).abs(), (dd.l - pc).abs()], axis=1).max(axis=1); tr = tr[[d != today_date for d in tr.index]].iloc[1:]
    return float(tr.tail(10).mean()) if len(tr) >= 10 else float('nan')
def _vol5(d5, td):
    """5-min volume features of the last closed bar: vs the same clock time on earlier days (rv5), vs the previous bar (acc5), rising 3 bars in a row (up3_5)."""
    out = dict(rv5=None, acc5=None, up3_5=None)
    try:
        v = td.Volume.values.astype(float); t = td.index[-1].time()
        past = d5[(d5.index.time == t) & (d5.index.date != td.index[-1].date())].Volume
        if len(past) >= 5 and past.mean() > 0: out['rv5'] = round(float(v[-1] / past.mean()), 3)
        if len(v) >= 2 and v[-2] > 0: out['acc5'] = round(float(v[-1] / v[-2]), 3)
        if len(v) >= 3: out['up3_5'] = bool(v[-1] > v[-2] > v[-3])
    except Exception: pass
    return out
def _vol1(tk, cut1):
    """1-min volume features of today's closed 1-min bars: last 3 minutes vs the 3 before (acc1), rising 3 minutes in a row (up3_1), last 3 minutes vs today's 1-min average (rv1)."""
    out = dict(rv1=None, acc1=None, up3_1=None)
    try:
        d1 = q_hist1(tk, 2)
        if d1 is None: return out
        d1 = d1[d1.index < cut1]; d1 = d1[d1.index.date == cut1.date()]; v = d1.Volume.values.astype(float)
        if len(v) >= 6 and v[-6:-3].sum() > 0: out['acc1'] = round(float(v[-3:].sum() / v[-6:-3].sum()), 3)
        if len(v) >= 3: out['up3_1'] = bool(v[-1] > v[-2] > v[-3])
        if len(v) >= 10 and v.mean() > 0: out['rv1'] = round(float(v[-3:].mean() / v.mean()), 3)
    except Exception: pass
    return out
def five_state(tk):
    """Last closed 5-min bar of stock tk: close, session VWAP (closed bars), ribbon colour, momentum colour, today's open and ATR10 (for the run cap), volume features. Cached per stock and 5-min bucket
    (two Schwab calls: 5-min bars, 1-min bars). None = no usable data."""
    now = dt.datetime.now(PT); k = (tk, now.hour, now.minute // 5)
    if k in _FS: return _FS[k]
    st = None
    try:
        cut = pd.Timestamp(now.astimezone(ET)).floor('5min')
        d5 = q_hist5(tk, 21); d5 = None if d5 is None else d5[d5.index < cut]                       # bars that have CLOSED
        td = None if d5 is None else d5[d5.index.date == cut.date()]
        if td is not None and len(td) >= 2 and d5.index[-1] >= cut - pd.Timedelta(minutes=10):     # today's bars, and the newest one is at most 2 bars old
            last = core.build_tf(d5, 5, FAR).iloc[-1]
            tp = (td.High + td.Low + td.Close) / 3; vw = float((tp * td.Volume).sum() / max(td.Volume.sum(), 1))
            prev = d5[d5.index.date < cut.date()]                                                   # NO-CHASE (other chat, owner authority 2026-12-17): the previous session's last close
            st = dict(close=float(last.close), vwap=vw, rib=str(last.rib), mcol=str(last.mcol), day_open=float(td.Open.iloc[0]), atr=_atr10(d5, cut.date()),
                      prev_close=float(prev.Close.iloc[-1]) if len(prev) else float('nan'), h1=h1_moves(td.Close.values))
            st.update(_vol5(d5, td)); st.update(_vol1(tk, now.astimezone(ET).replace(second=0, microsecond=0)))
    except Exception as ex:
        st = None
    _FS[k] = st; return st
def entry_gate(tk, side, trend=False):
    """True if the stock may be entered now: VWAP rule, run cap, and (trend=True, the ST sets) the 5-min ribbon + momentum confirm. Every decision is logged once per stock and 5-min bucket."""
    now = dt.datetime.now(PT); k = (tk, side, bool(trend), now.hour, now.minute // 5)
    if k in _VG: return _VG[k][0]
    st = five_state(tk); ok, dist, why, rib, mc, run, mv = False, None, 'no data', None, None, None, None
    if st is not None:
        sgn = 1 if side == 'CALL' else -1
        dist = sgn * (st['close'] - st['vwap']) / st['vwap'] * 100; rib, mc = st['rib'], st['mcol']
        run = sgn * (st['close'] - st['day_open']) / st['atr'] if st['atr'] == st['atr'] and st['atr'] > 0 else None
        v_ok = bool(VWAP_MIN_PCT <= dist <= VWAP_MAX_PCT); t_ok = (rib == ('lime' if side == 'CALL' else 'red')) and (mc == ('aqua' if side == 'CALL' else 'red')); r_ok = run is not None and run <= RUN_CAP_ATR
        pc = st.get('prev_close'); mv = sgn * (st['close'] / pc - 1) * 100 if pc == pc and pc else None; n_ok = mv is None or mv <= MAX_DAY_MOVE_PCT      # no previous close = the no-chase filter does nothing
        h_ok = h1_ok(st.get('h1'), sgn)
        ok = v_ok and (t_ok or not trend) and r_ok and n_ok and h_ok
        why = 'ok' if ok else (VWAP_WHY if not v_ok else TREND_WHY if (trend and not t_ok) else (NOCHASE_WHY if not n_ok else H1_WHY if not h_ok else RUN_WHY if run is not None else 'no ATR'))
    _VG[k] = (ok, why)
    try:
        v = st or {}
        pd.DataFrame([dict(pt=now.strftime('%H:%M'), ticker=tk, side=side, dist_pct=None if dist is None else round(dist, 3), min_pct=VWAP_MIN_PCT, trend_rule=bool(trend), rib5=rib, mcol5=mc,
                           run_atr=None if run is None else round(run, 3), run_cap=RUN_CAP_ATR, move_pct=None if mv is None else round(mv, 2), rv5=v.get('rv5'), acc5=v.get('acc5'), up3_5=v.get('up3_5'), rv1=v.get('rv1'), acc1=v.get('acc1'), up3_1=v.get('up3_1'),
                           passed=ok, why=why)]).to_csv(f'{OUT}/entry_gate_{today}.csv', mode='a', header=not os.path.exists(f'{OUT}/entry_gate_{today}.csv'), index=False)
    except Exception: pass
    return ok
def vwap_gate(tk, side): return entry_gate(tk, side, False)
def gate_why(tk, side, trend=False):
    now = dt.datetime.now(PT); v = _VG.get((tk, side, bool(trend), now.hour, now.minute // 5)); return v[1] if v else VWAP_WHY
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

def pick_contracts_min(tk, side, spot, today, min_days=9):
    """P0f9 (added 2026-12-22, owner): the same two slots as pick_contracts (ATM and |delta| 0.20-0.35 nearest 0.30) but on the nearest expiry at least min_days calendar days out (instead of 4+)."""
    d = pd.Timestamp(today); exp = (d + pd.Timedelta(days=min_days)); exp = exp + pd.Timedelta(days=(4 - exp.dayofweek) % 7)
    ch = q_chain(tk, side, (exp - pd.Timedelta(days=4)).date(), (exp + pd.Timedelta(days=7)).date())
    if not ch: return []
    C = pd.DataFrame(ch); C = C[pd.to_datetime(C.exp) >= d + pd.Timedelta(days=min_days)]
    if C.empty: return []
    C = C[C.exp == C.exp.min()].copy(); C['adelta'] = C.delta.abs()
    atm = C.iloc[(C.strike - spot).abs().argsort()[:1]]
    otm = C[(C.adelta >= 0.20) & (C.adelta <= 0.35)]; otm = otm.iloc[(otm.adelta - 0.30).abs().argsort()[:1]] if len(otm) else otm
    return [('ATM', atm.iloc[0])] + ([('d30', otm.iloc[0])] if len(otm) else [])

def pick_contracts_tight(tk, side, spot, today):
    """Same two contract slots as pick_contracts (ATM and d30) but chosen for the TIGHTEST spread: the two nearest expiries (4+ days out), ATM slot = |delta| 0.40-0.65, d30 slot = |delta| 0.20-0.40,
    live bid and ask required; lowest spread % wins (ties: closest to delta 0.50 / 0.30). Falls back to pick_contracts when nothing has a live two-sided quote."""
    d = pd.Timestamp(today); exp = (d + pd.Timedelta(days=4)); exp = exp + pd.Timedelta(days=(4 - exp.dayofweek) % 7)
    ch = q_chain(tk, side, (exp - pd.Timedelta(days=1)).date(), (exp + pd.Timedelta(days=7)).date())
    try:
        if not ch: return []
        C = pd.DataFrame(ch); C = C[pd.to_datetime(C.exp) >= d + pd.Timedelta(days=4)]
        if C.empty: return []
        C = C[C.exp.isin(sorted(C.exp.unique())[:2])].copy(); C['adelta'] = C.delta.abs()
        C = C[(C.bid.fillna(0) > 0) & (C.ask.fillna(0) > C.bid.fillna(0)) & C.adelta.notna()].copy()
        C['spr'] = (C.ask - C.bid) / ((C.ask + C.bid) / 2) * 100
        def best(lo, hi, tgt):
            X = C[(C.adelta >= lo) & (C.adelta <= hi)]
            if X.empty: return None
            X = X.assign(k=(X.adelta - tgt).abs()).sort_values(['spr', 'k']); return X.iloc[0]
        a, o = best(0.40, 0.65, 0.50), best(0.20, 0.40, 0.30)
        out = [(kd, x) for kd, x in (('ATM', a), ('d30', o)) if x is not None]
        if len(out) == 2 and out[0][1].symbol == out[1][1].symbol: out = out[:1]
        if out: return out
    except Exception as ex: print('tight pick error', tk, str(ex)[:80])
    return pick_contracts(tk, side, spot, today)

# ---------- parameter test bench: every taken contract is followed by ALL these rule sets at once, on the same real quotes ----------
# P0 is the main strategy; the others each change ONE thing, so differences show which parameter matters. Frozen 2026-11-24 PT.
VARIANTS = {
    'P0 main: VWAP stop + hold while 5m fires, sell by 12:45, skip SPY-gap days': dict(stop='vwap', hold=True, sameday=True, gapskip=True, cat=40),
    'P1 = P0 but also trades SPY-gap days':                                        dict(stop='vwap', hold=True, sameday=True, gapskip=False, cat=40),
    'P2 = P0 but fixed +15% target (no hold)':                                     dict(stop='vwap', hold=False, sameday=True, gapskip=True, cat=40),
    'P3 = P0 but 0.25 x ATR10 stock stop instead of VWAP':                         dict(stop='atr', hold=True, sameday=True, gapskip=True, cat=40),
    'P4 = P0 but holds overnight (time stop day 2 12:45)':                         dict(stop='vwap', hold=True, sameday=False, gapskip=True, cat=40),
    'P5 original rule: +15% target / -20% option stop, day-2 time stop':           dict(stop='none', hold=False, sameday=False, gapskip=False, cat=20),
    'P6 late scan: new v2 setups 07:15-09:30 PT, P0 exits':                      dict(stop='vwap', hold=True, sameday=True, gapskip=True, cat=40, late=True),
    'P7 = P0 + daily loss limit: sell everything when the day is down 20%':        dict(stop='vwap', hold=True, sameday=True, gapskip=True, cat=40, daylimit=20),
    'P8 = P0 with limit orders only (buy mid+1/4 if the ask comes down to it; sell mid-1/4, then at the bid)': dict(stop='vwap', hold=True, sameday=True, gapskip=True, cat=40, limit_only=True),
    'P9 = P8 with limits AT THE MID (buy at mid if the ask comes down to it; sell at mid, then at the bid)':    dict(stop='vwap', hold=True, sameday=True, gapskip=True, cat=40, limit_only=True, buy_frac=0.0, sell_frac=0.0),
    'P10 = P9 buy at mid, SELL ONLY AT THE ASK (re-posted every 5 min; bid only if unfilled at 12:45 PT)':     dict(stop='vwap', hold=True, sameday=True, gapskip=True, cat=40, limit_only=True, buy_frac=0.0, sell_at_ask=True),
}
# P1m-P7m: P1-P7 with P10's execution (frozen 2026-12-02, before their first live day)
for _k in [k for k in list(VARIANTS) if k.split(' ')[0] in ('P1', 'P2', 'P3', 'P4', 'P5', 'P6', 'P7')]:
    _r = _k.split(' ', 1)[1]; _r = _r[2:] if _r.startswith('= ') else _r
    VARIANTS[_k.split(' ')[0] + 'm = ' + _r + ' | buy at mid, sell only at the ask (bid at 12:45 if unfilled)'] = dict(VARIANTS[_k], limit_only=True, buy_frac=0.0, sell_at_ask=True)
# ...g twins: the user's 0.5-5 % SPY + QQQ opening-gap window instead of the 1 % SPY-gap skip (frozen 2026-12-02, before their first live day)
for _k in [k for k, v in list(VARIANTS.items()) if v.get('gapskip')]:
    _r = _k.split(' ', 1)[1]; _r = _r[2:] if _r.startswith('= ') else _r
    VARIANTS[_k.split(' ')[0] + 'g = ' + _r + ' | ONLY days SPY and QQQ open 0.5-5 % from prior close'] = dict(VARIANTS[_k], gapskip=False, daywin=(0.5, 5.0))
# ...w twins: entries allowed until 10:00 PT (frozen 2026-12-07, before their first live day)
for _k in [k for k, v in list(VARIANTS.items()) if not v.get('late')]:
    _t, _r = _k.split(' ', 1); _r = _r[2:] if _r.startswith('= ') else _r
    VARIANTS[_t + 'w = ' + _r + ' | entries until 10:00 PT (07:00 top 5, then new top-5 setups every 15 min)'] = dict(VARIANTS[_k], window=True)
# ...f twins: 5-min entry signal, rescanned every 5 min 06:45-10:00 PT (frozen 2026-12-07, before their first live day)
for _k in [k for k, v in list(VARIANTS.items()) if not v.get('late') and not v.get('window')]:
    _t, _r = _k.split(' ', 1); _r = _r[2:] if _r.startswith('= ') else _r
    VARIANTS[_t + 'f = ' + _r + ' | FAST entries: checklist on 5-min bars, rescanned every 5 min 06:45-10:00 PT'] = dict(VARIANTS[_k], fast=True)
FASTS = [k for k, v in VARIANTS.items() if v.get('fast')]
# P12a / P12b / P12c (added 2026-12-16, user: 'distance the VWAP a bit to let the position run and breathe'): twins of P2f (FAST entries, fixed +15 % target, same contracts and fills),
# identical except that the VWAP stop only fires when the 5-min close is more than 0.25 / 0.5 / 0.75 % (of the stock price) beyond session VWAP on the wrong side. Every other exit is unchanged. Paper only until the selector picks one.
_P2KEY = [k for k in VARIANTS if k.split(' ')[0] == 'P2'][0]
for _c, _b in (('a', 0.25), ('b', 0.5), ('c', 0.75)):
    VARIANTS[f"P12{_c} = P2f twin: VWAP stop only when the 5-min close is {_b} % beyond VWAP (breathing room) | FAST entries: checklist on 5-min bars, rescanned every 5 min 06:45-10:00 PT"] = dict(VARIANTS[_P2KEY], fast=True, vbuf=_b)
FASTS = [k for k, v in VARIANTS.items() if v.get('fast')]
# ...c1 / c2 / c3: multi-timeframe entries on P0 and P10 (frozen 2026-12-07, before their first live day)
for _k in [k for k in list(VARIANTS) if k.split(' ')[0] in ('P0', 'P10', 'P4', 'P5')]:   # P4 / P5 added at the user's request: the rule sets with the most losing trades so far
    _t, _r = _k.split(' ', 1); _r = _r[2:] if _r.startswith('= ') else _r
    for _c, _txt in (('c1', '5-min squeeze + 15m & 1H coiled'), ('c2', '5-min squeeze + 15m & 1H turning'), ('c3', '5-min squeeze + 15m & 1H coiled AND turning')):
        VARIANTS[f'{_t}{_c} = {_r} | MTF entry: {_txt} (5-min scans 06:45-10:00 PT)'] = dict(VARIANTS[_k], mtf=_c)
MTFS = [k for k, v in VARIANTS.items() if v.get('mtf')]
WINS = [k for k, v in VARIANTS.items() if v.get('window')]
# P11 (added 2026-12-10, user: 'an immediate stop loss, no higher than 8 %, with a profit target of 20-30 %; that would make our win rate lower'): P0's 07:00 entries, contracts, day filter, mid + 1/4 fill and same-day 12:45 close,
#   but NO VWAP stop: the only stop is the option bid falling 8 % under the entry (checked from the first 5-min check), and the only target is the bid reaching +25 % (sold at the bid; the +15 % lock does not apply).
#   Defined AFTER the twin loops on purpose, so it has no m / g / w / f / c twins. Breakeven win rate is about 24 % before costs. Results start with its first live day and are not comparable with earlier rows.
VARIANTS['P11 = P0 entries, but a -8% option stop from the first check (no VWAP stop) and a +25% profit target at the bid'] = dict(stop='none', hold=False, sameday=True, gapskip=True, cat=8, lock=0.25)
# RC (added 2026-12-11, user: 'as long as all of our data is coming from live Charles Schwab feeds'): RANDOM CONTROL. At the 07:00 PT scan, for every v2 top-5 pick it buys the SAME SIDE on a random other stock of the 49
#   (never one of today's top 5), with P0's contracts (ATM + delta ~0.30), filters (spread <= 8 %, IV < HV20, SPY-gap skip), mid + 1/4 fill and P0's exits. It answers: does the v2 pick selection beat luck + market drift + option decay?
#   Draws are seeded by the date, so a re-run picks the same stocks. Live Schwab quotes and chains only. Defined AFTER the twin loops on purpose (no m / g / w / f / c twins). Its positions carry control=True. Results start 2026-12-14.
VARIANTS['RC = RANDOM CONTROL: same side as each v2 top-5 pick but on a random other stock, P0 contracts, filters and exits'] = dict(stop='vwap', hold=True, sameday=True, gapskip=True, cat=40, rand=True)
RAND = [k for k, v in VARIANTS.items() if v.get('rand')][0]
# ST1 / ST2 / STC (added 2026-12-11): the Forward Ledger's profitable strategies scanned over the S&P 500 (code block 'ST1 / ST2 / STC' above the main loop). Exits = P0's (+15% profit lock at the bid, VWAP stop, -40% option stop, hold while the 5-min trend fires, flat 12:45; user asked for P0's exits, not the tester's fixed 2-hour hold). Start 2026-12-14.
VARIANTS['ST1 = S&P 500 scan, tester mom_run_3plus (screener setup + 3 or more momentum bars in the trade direction)  | exits as P0'] = dict(stop='vwap', hold=True, sameday=True, gapskip=False, cat=40, st=True, strat='mom_run_3plus')
VARIANTS['ST2 = S&P 500 scan, tester dot_fire_after_hot (screener setup + squeeze fired after orange/red compression)  | exits as P0'] = dict(stop='vwap', hold=True, sameday=True, gapskip=False, cat=40, st=True, strat='dot_fire_after_hot')
VARIANTS['STC = RANDOM CONTROL for ST1 / ST2: 5 random S&P 500 stocks at 07:00 PT, side = 1-hour ribbon, same contracts, filters and exits as P0'] = dict(stop='vwap', hold=True, sameday=True, gapskip=False, cat=40, st=True, strat='control_random', rand=True)
# ST_* (added 2026-12-16, user: 'revamp the forward ledger to fully support live paper'): the Forward Ledger's other ENTRY types, scanned on the S&P 500 exactly like ST1 / ST2 and traded on paper with the real option
# quote at the signal and P0's exits, so the Paper optimizer can learn which entry types make money in OPTIONS. (The ledger's seven 'exit_*' testers share one entry, score_setup_70, so they are one set; the screener top-5 and the
# controls are not repeated.) Smaller caps than ST1 / ST2 (3 per day, 4 tries per round) and they come after ST1 / ST2 in the loop, so a slow round never delays those two. Paper only until the selector picks one.
_ST_NEW = {  # token: (tester name, plain words, bar-close window in minutes ET or None)
    'ST_t0945': ('time_0945-1030', 'setups scored 70+ whose 15-min bar closes 7:00-7:30 AM PT', (600, 630)),
    'ST_t1030': ('time_1030-1130', 'setups scored 70+ whose bar closes 7:30-8:30 AM PT', (630, 690)),
    'ST_t1130': ('time_1130-1300', 'setups scored 70+ whose bar closes 8:30-10:00 AM PT', (690, 780)),
    'ST_dfb': ('dot_fire_after_black', 'screener setup plus a squeeze that fired after only black compression', None),
    'ST_dch': ('dot_compressing_hot', 'screener setup plus a squeeze still compressing orange/red', None),
    'ST_dcb': ('dot_compressing_black', 'screener setup plus a squeeze compressing black', None),
    'ST_mom1': ('mom_run_1', 'screener setup plus exactly 1 momentum bar in the trade direction', None),
    'ST_mom2': ('mom_run_2', 'screener setup plus exactly 2 momentum bars in the trade direction', None),
    'ST_s70': ('score_70', 'opportunity score 70 or more', None),
    'ST_s85': ('score_85', 'opportunity score 85 or more', None),
    'ST_s92': ('score_92', 'opportunity score 92 or more', None),
    'ST_su70': ('score_setup_70', 'a full screener setup with score 70 or more', None),
    'ST_hiatr': ('hot_fire_hiatr', 'squeeze fired after orange/red compression in a high-volatility stock (top third by ATR)', None)}
for _tok, (_strat, _txt, _w) in _ST_NEW.items():
    VARIANTS[f"{_tok} = S&P 500 scan, tester {_strat} ({_txt})  | exits as P0"] = dict(stop='vwap', hold=True, sameday=True, gapskip=False, cat=40, st=True, strat=_strat, max_day=5, tries=10)
# STP* (added 2026-12-21, owner: 'when it comes to actual live trading paper money on live paper, we use the whole s&p'; the 49-stock list is for training and testing only): the S&P 500 TWIN of every same-day
# 49-stock rule set. A twin takes the S&P 500 entry signal of ST_su70 (a full screener setup with score 70+; the 49-stock sets all share the screener checklist as their entry) and keeps the ORIGINAL set's exits,
# execution (limit-at-mid buy, sell at the ask ...), daily loss limit, VWAP buffer, profit lock and SPY/QQQ day filter. The scan-timing variants (...w entries until 10:00, ...f 5-minute rescans, P6 late scan) are the
# same recipe on the S&P scan (it already rescans every 15 min with the 5-min confirm until the 10:20 cut-off), so they share one twin. The multi-timeframe c1-c3 sets get none.
# OVERNIGHT TWINS (owner, 2026-12-22: 'i think we should allow overnight positions, force a 2-3 day sell to limit the theta decay cost'): the P4 / P5 families now get S&P 500 twins too (STP4, STP4m, STP4g, STP4mg, STP5, STP5m ...). They keep the original's
# exits: held past the close and sold at 12:45 PT on the NEXT trading day (1-day max hold, the P4 / P5 rule). They never enter on a Friday or on the day before an exchange holiday (see day_ok).
TWIN_OF = {}                                                # original rule-set token -> its S&P 500 twin token
_tw_seen = {}
for _k, _v in list(VARIANTS.items()):
    _tok = _k.split(' ')[0]
    if _v.get('st') or _v.get('rand') or _v.get('mtf'): continue
    _rec = tuple(sorted((a, str(b)) for a, b in _v.items() if a not in ('fast', 'window', 'late', 'cat')))
    if _rec in _tw_seen: TWIN_OF[_tok] = _tw_seen[_rec]; continue
    _tw = 'STP' + _tok[1:]; _tw_seen[_rec] = _tw; TWIN_OF[_tok] = _tw
    VARIANTS[f"{_tw} = S&P 500 twin of {_tok}: entry as ST_su70 (screener setup, score 70+), exits and execution of {_tok}"] = dict({a: b for a, b in _v.items() if a not in ('fast', 'window', 'late')}, st=True, strat='score_setup_70', max_day=5, tries=10, twin=_tok)
# P0f9 (added 2026-12-22, owner: 'yes. lets tackle this' to the paper comparison of 2026-12-22, LEDGER 'Registration 2026-12-22'): P0f's FAST entries, gates, filters, fills and exits, ONLY the contract
#   changes: nearest expiry at least 9 calendar days out (P0f: nearest 4+ days out, ~7 DTE). Its own positions (it never shares P0f's contracts). Frozen before its first live day, 2026-12-23. No twins.
_P0KEY = [k for k in VARIANTS if k.split(' ')[0] == 'P0'][0]
VARIANTS['P0f9 = P0f twin: options at least 9 days to expiry (nearest expiry 9+ days out instead of 4+) | FAST entries: checklist on 5-min bars, rescanned every 5 min 06:45-10:00 PT'] = dict(VARIANTS[_P0KEY], dte_min=9)
DTE9S = [k for k, v in VARIANTS.items() if v.get('dte_min')]
EARLY_CLOSES = {'2026-12-24', '2027-11-26'}                 # the exchange closes at 1:00 PM ET = 10:00 AM PT (options 10:15 AM PT)
EARLY_CLOSE_TODAY = dt.datetime.now(PT).date().isoformat() in EARLY_CLOSES
# EARLY-CLOSE DAY (owner, 2026-12-22: 'it can do a day trade on thursday if there is time, but all positions must be sold'): entries only until 8:45 AM PT and EVERYTHING is sold at 9:40 AM PT (options trade until 10:15 AM PT), not 12:45 PM PT.
WIN_END = dt.time(8, 45) if EARLY_CLOSE_TODAY else dt.time(10, 20)      # owner, 2026-12-16: entries until 10:20 PT (was 10:00); early-close days 8:45
FLAT_T = dt.time(9, 40) if EARLY_CLOSE_TODAY else dt.time(12, 45)       # same-day close: everything still open is sold at the bid from this time
def entry_vars(vns, mid, bid, ask):
    """Per-rule-set entry state for a new contract (P8 / P9 / P10 / m twins: pending buy limit; others: open at mid + 1/4)."""
    out = {}
    for vn in vns:
        cfg = VARIANTS[vn]
        out[vn] = (dict(status='pending', held=False, buy_lim=round(mid + cfg.get('buy_frac', 0.25) * (ask - bid), 4), buy_until=(dt.datetime.now(PT) + dt.timedelta(minutes=15)).strftime('%Y-%m-%d %H:%M'),
                        **({'entry_px': round(mid + cfg['buy_frac'] * (ask - bid), 4)} if 'buy_frac' in cfg else {}))
                   if cfg.get('limit_only') else dict(status='open', held=False))
    return out
LATE = [k for k, v in VARIANTS.items() if v.get('late')][0]
LATES = [k for k, v in VARIANTS.items() if v.get('late')]
POS = f'{OUT}/positions.json'; TRADES = f'{OUT}/trades.csv'
pos = json.load(open(POS)) if os.path.exists(POS) else []
for p in pos:                                   # positions saved by the older single-rule version
    if 'vars' not in p: p['vars'] = {} if p.get('status') != 'open' else {list(VARIANTS)[0]: dict(status='open', held=False)}
POSLOCK = threading.Lock()                       # the S&P 500 scan thread appends finished positions; saves never overlap an append
def save():
    with POSLOCK, open(POS, 'w') as f: json.dump(pos, f, default=str)
PROFIT_LOCK = 0.15      # sell at the bid once the bid is this far over entry (all rule sets, 2026-12-07)
def close_var(p, vn, px, why, now):
    v = p['vars'][vn]; e0 = v.get('entry_px', p['entry_px']); v.update(status='closed', exit_px=px, exit_pt=now.strftime('%Y-%m-%d %H:%M PT'), exit_reason=why, ret_pct=round((px / e0 - 1) * 100, 2))
    row = {k: p[k] for k in ('day', 'ticker', 'side', 'chk', 'kind', 'symbol', 'exp', 'strike', 'delta', 'bid', 'ask', 'spread_pct', 'iv', 'hv20', 'entry_px', 'entry_pt', 'spy_gap')}
    row.update(entry_px=e0, variant=vn, exit_px=px, exit_pt=v['exit_pt'], exit_reason=why, ret_pct=v['ret_pct'])
    pd.DataFrame([row]).to_csv(TRADES, mode='a', header=not os.path.exists(TRADES), index=False)
    print('EXIT', vn[:2], p['ticker'], p['side'], p['kind'], why, f"{v['ret_pct']:+.1f}%", flush=True)
    if all(x['status'] == 'closed' for x in p['vars'].values()): p['status'] = 'closed'
def no_fill(p, vn, why, now):
    v = p['vars'][vn]; v.update(status='closed', exit_reason=why, ret_pct=None)
    row = {k: p[k] for k in ('day', 'ticker', 'side', 'chk', 'kind', 'symbol', 'exp', 'strike', 'delta', 'bid', 'ask', 'spread_pct', 'iv', 'hv20', 'entry_px', 'entry_pt', 'spy_gap')}
    row.update(entry_px=v.get('entry_px', p['entry_px']), variant=vn, exit_px=None, exit_pt=now.strftime('%Y-%m-%d %H:%M PT'), exit_reason=why, ret_pct=None)
    pd.DataFrame([row]).to_csv(TRADES, mode='a', header=not os.path.exists(TRADES), index=False)
    print('NO FILL', vn[:2], p['ticker'], p['side'], p['kind'], why, flush=True)
    if all(x['status'] == 'closed' for x in p['vars'].values()): p['status'] = 'closed'
def sell(p, vn, cfg, bid, ask, why, now):
    """P0-P7: sell at the bid (as frozen). P8 / P9 (limit only): place a sell limit at mid - sell_frac x spread (P8 1/4, P9 0 = the mid); resolved at the next check."""
    if cfg.get('sell_at_ask'):                      # P10: sell limit at the current ask, resolved / re-posted at later checks
        v = p['vars'][vn]; a = ask if ask and ask > bid else bid
        v.update(ask_lim=round(a, 4), sell_why=why, ask_posted=now.strftime('%Y-%m-%d %H:%M')); print('SELL AT ASK', vn[:3], p['ticker'], p['kind'], why, v['ask_lim'], flush=True); return
    if not cfg.get('limit_only'): return close_var(p, vn, bid, why, now)
    v = p['vars'][vn]; a = ask if ask and ask > bid else bid
    v.update(sell_lim=round((bid + a) / 2 - cfg.get('sell_frac', 0.25) * (a - bid), 4), sell_why=why); print('SELL LIMIT', vn[:2], p['ticker'], p['kind'], why, v['sell_lim'], flush=True)
def sleep_until(t):
    w = (t - dt.datetime.now(PT)).total_seconds()
    if w > 0: time.sleep(w)
def atr10(tk):
    d5 = q_hist5(tk, 25)
    if d5 is None: return np.nan
    dd = d5.groupby(d5.index.date).agg(h=('High', 'max'), l=('Low', 'min'), c=('Close', 'last')); pc = dd.c.shift(1)
    tr = pd.concat([dd.h - dd.l, (dd.h - pc).abs(), (dd.l - pc).abs()], axis=1).max(axis=1)
    return float(tr.iloc[:-1].tail(10).mean()) if len(tr) > 11 else np.nan

today = dt.datetime.now(PT).date()
if dt.date.weekday(today) >= 5: raise SystemExit('weekend -- nothing to do')
# NO FRIDAY ENTRIES / NO WEEKEND HOLDS (added 2026-12-14, user: 'no option entries on Fridays, only Mon-Thu (weekend theta)'; 'not holding positions over the weekend on these short-DTE options'):
#   on a Friday every scan still runs and is logged, but NO rule set enters (day_ok() is False for all of them, the S&P 500 scan logs its signals only); anything still open at 12:45 PT
#   on a Friday is sold at the bid; and the overnight sets (P4 / P5 and their twins) now have a 1-DAY max hold: sold at 12:45 PT on the next trading day (was the third trading day).
# 2026-12-17, user: 'lets trade our foundational rule for now, we can trade fridays ... i want more trading days': FRIDAY ENTRIES ARE NOW ALLOWED for every SAME-DAY rule set (all S&P 500 sets, P0-P3, P6-P12 ...: sold by 12:45 PT, nothing is held over the weekend).
#   The overnight sets (P4 / P5 families, sameday=False) still do not enter on a Friday (they would sit through the weekend). NO_ENTRY_TODAY stays as a global off-switch (False).
FRIDAY = dt.date.weekday(today) == 4
EXCHANGE_HOLIDAYS = {'2026-12-25', '2027-01-01', '2027-01-18', '2027-02-15', '2027-03-26', '2027-05-31', '2027-06-18', '2027-07-05', '2027-09-06', '2027-11-25', '2027-12-24'}   # keep in step with paper/run_daily.py HOLIDAYS
_nx = today + dt.timedelta(days=1)
while dt.date.weekday(_nx) >= 5: _nx += dt.timedelta(days=1)
NEXT_DAY_CLOSED = _nx.isoformat() in EXCHANGE_HOLIDAYS or _nx.isoformat() in EARLY_CLOSES      # the next trading day is a holiday or an early close: an overnight set would sit through it
NO_ENTRY_TODAY = False
AUTH_ERR = dict(n=0, first=None, last='')    # consecutive Schwab LOGIN rejections (expired / wrong refresh token); see auth_watch()
print('Schwab client:', LIB, '| open positions carried over:', sum(p['status'] == 'open' for p in pos), '| rule sets:', len(VARIANTS))
PICKS = f'{OUT}/picks_{today}.csv'
SPY_GAP_SKIP = 1.0      # P0 sits out days when SPY opens >= 1 % above or below its prior close (research: worse on those days)
def spy_gap(sym='SPY'):
    q = (q_quotes([sym]).get(sym) or {}).get('quote', {})
    o, pc = q.get('openPrice'), q.get('closePrice')
    return (o / pc - 1) * 100 if o and pc else float('nan')
def day_ok(cfg, g, gq):
    """Day filter per rule set: ...g twins need BOTH SPY and QQQ gaps within their window; the others keep the frozen 1 % SPY-gap skip (if gapskip)."""
    if NO_ENTRY_TODAY: return False                    # global off-switch (unused: Fridays are allowed since 2026-12-17)
    if (FRIDAY or NEXT_DAY_CLOSED) and not cfg.get('sameday', True): return False   # Friday / the day before an exchange holiday: overnight sets (P4 / P5 families and their STP twins) do not enter, nothing may sit over the weekend or a holiday
    if cfg.get('retired'): return False                # retired by the nightly selector (clear loser): no NEW entries; open positions are still managed
    if cfg.get('daywin'): lo, hi = cfg['daywin']; return all(x == x and lo <= abs(x) <= hi for x in (g, gq))
    return not (g == g and abs(g) >= SPY_GAP_SKIP and cfg['gapskip'])
def rand_picks(P, g, gq, late):
    """Random control (RC): one random other stock per v2 top-5 pick, same side, same contract rules / filters; positions are flagged control=True. Logged to rc_picks_<day>.csv."""
    cfg = VARIANTS[RAND]
    if P.empty or late or not day_ok(cfg, g, gq):
        print('RC random control: no entries today' + (' (started late)' if late else ' (no v2 picks or day filter)'), flush=True); return
    rng = random.Random(f'{today}-RC'); pool = sorted(set(TICKERS) - set(P.ticker)); rows = []
    for side in list(P.side):
        if not pool: break
        tk = rng.choice(pool); pool.remove(tk)
        q = (q_quotes([tk]).get(tk) or {}).get('quote', {}); spot = q.get('lastPrice') or q.get('mark')
        if not spot: print('RC', tk, side, '-> no live quote, skipped', flush=True); continue
        hv = hv20(tk); a10 = atr10(tk)
        for kind, o in pick_contracts(tk, side, float(spot), today):
            bid, ask = o.bid or 0, o.ask or 0; mid = (bid + ask) / 2 if ask else np.nan
            spr = (ask - bid) / mid * 100 if mid and mid > 0 else np.nan; iv = (o.iv or 0) / 100
            ok = bool(spr == spr and spr <= 8 and iv > 0 and iv < hv)
            why = 'taken' if ok else ('spread > 8%' if not (spr == spr and spr <= 8) else ('IV >= HV' if not (iv > 0 and iv < hv) else VWAP_WHY))
            rec = dict(day=str(today), ticker=tk, side=side, chk=0, kind=kind, symbol=o.symbol, exp=o.exp, strike=o.strike, delta=o.delta, bid=bid, ask=ask,
                       spread_pct=round(spr, 2) if spr == spr else None, iv=round(iv, 4), hv20=round(hv, 4), decision=why, spy_gap=round(g, 3) if g == g else None,
                       entry_px=round(mid + 0.25 * (ask - bid), 4) if mid == mid else None, entry_pt=dt.datetime.now(PT).strftime('%Y-%m-%d %H:%M PT'),
                       stock_entry=float(spot), atr10=a10, qqq_gap=round(gq, 3) if gq == gq else None)
            rows.append(rec); print('RC', tk, side, kind, o.symbol, f'bid {bid} ask {ask} spread {spr:.1f}% IV {iv:.2f} HV {hv:.2f} ->', why, flush=True)
            if ok and not TEST_MODE: pos.append(dict(rec, status='open', control=True, vars={RAND: dict(status='open', held=False)}))
    pd.DataFrame(rows).to_csv(f'{OUT}/rc_picks_{today}.csv', index=False); save()
def do_picks():
    P = v2_picks(today); rows = []; g = spy_gap(); gq = spy_gap('QQQ'); gapday = g == g and abs(g) >= SPY_GAP_SKIP
    late = (not TEST_MODE) and dt.datetime.now(PT).time() > dt.time(7, 15)          # entries only at the 07:00 PT signal (+15 min grace)
    wlate = dt.datetime.now(PT).time() > WIN_END
    if late: print('Started after 07:15 PT: picks are logged; the 07:00 rule sets do NOT enter' + ('' if wlate else ', the ...w twins (entries until 10:00 PT) do') + '.', flush=True)
    print(f'SPY opening gap {g:+.2f}% | QQQ {gq:+.2f}%', '-> SPY-gap day: the 1 %-skip rule sets sit out' if gapday else '',
          '| 0.5-5 % window met: ...g twins enter' if day_ok({'daywin': (0.5, 5.0)}, g, gq) else '| 0.5-5 % window not met: ...g twins sit out', flush=True)
    if FRIDAY: print('FRIDAY: same-day rule sets enter as on any day; the overnight sets (P4 / P5 families) sit out (no weekend hold).', flush=True)
    print('v2 top 5:', [] if P.empty else list(zip(P.ticker, P.side)), flush=True)
    for r in (P.itertuples() if not P.empty else []):
        hv = hv20(r.ticker); a10 = atr10(r.ticker)
        for kind, o in pick_contracts(r.ticker, r.side, r.close, today):
            bid, ask = o.bid or 0, o.ask or 0; mid = (bid + ask) / 2 if ask else np.nan
            spr = (ask - bid) / mid * 100 if mid and mid > 0 else np.nan; iv = (o.iv or 0) / 100
            ok = bool(spr == spr and spr <= 8 and iv > 0 and iv < hv and vwap_gate(r.ticker, r.side))
            why = 'taken' if ok else ('spread > 8%' if not (spr == spr and spr <= 8) else ('IV >= HV' if not (iv > 0 and iv < hv) else VWAP_WHY))
            vars_ = {vn: (dict(status='pending', held=False, buy_lim=round(mid + cfg.get('buy_frac', 0.25) * (ask - bid), 4), buy_until=(dt.datetime.now(PT) + dt.timedelta(minutes=15)).strftime('%Y-%m-%d %H:%M'),
                               **({'entry_px': round(mid + cfg['buy_frac'] * (ask - bid), 4)} if 'buy_frac' in cfg else {}))
                          if cfg.get('limit_only') else dict(status='open', held=False))
                     for vn, cfg in VARIANTS.items() if not cfg.get('late') and not cfg.get('fast') and not cfg.get('mtf') and not cfg.get('rand') and not cfg.get('st') and not cfg.get('dte_min') and day_ok(cfg, g, gq) and (not late or (cfg.get('window') and not wlate))} if ok else {}
            if ok and NO_ENTRY_TODAY: ok, why = False, 'Friday: no new entries (weekend theta)'
            elif ok and late and not vars_: ok, why = False, 'started too late (after 07:15 PT), not entered'
            elif ok and not vars_: ok, why = False, f'day filters (SPY {g:+.2f}%, QQQ {gq:+.2f}%)'
            elif ok and late: why = f'started {dt.datetime.now(PT):%H:%M} PT: taken by the ...w twins only'
            elif ok and gapday: why = f'taken by {", ".join(v.split(" ")[0] for v in vars_)} only (SPY gap day {g:+.2f}%)'
            rec = dict(day=str(today), ticker=r.ticker, side=r.side, chk=r.chk, kind=kind, symbol=o.symbol, exp=o.exp, strike=o.strike, delta=o.delta,
                       bid=bid, ask=ask, spread_pct=round(spr, 2) if spr == spr else None, iv=round(iv, 4), hv20=round(hv, 4), decision=why, spy_gap=round(g, 3) if g == g else None,
                       entry_px=round(mid + 0.25 * (ask - bid), 4) if mid == mid else None, entry_pt=dt.datetime.now(PT).strftime('%Y-%m-%d %H:%M PT'),
                       stock_entry=float(r.close), atr10=a10, qqq_gap=round(gq, 3) if gq == gq else None)
            rows.append(rec); print(r.ticker, r.side, kind, o.symbol, f'bid {bid} ask {ask} spread {spr:.1f}% IV {iv:.2f} HV {hv:.2f} ->', why, flush=True)
            if ok and not TEST_MODE: pos.append(dict(rec, status='open', vars=vars_))
    pd.DataFrame(rows).to_csv(PICKS, index=False); save()
    try: rand_picks(P, g, gq, late)
    except Exception as e: print('RC random control failed (the real picks are unaffected):', type(e).__name__, str(e)[:160], flush=True)
if TEST_MODE:
    do_picks(); raise SystemExit('TEST_MODE: picks and contracts shown above (saved to paper/test/), no positions opened.')

def shadow_quotes(now):
    """LOGGING ONLY (2026-12-22, owner: exit replay): keeps recording the option quote and the stock's last price for every contract entered today AFTER all its rule sets have exited, until the
    same-day close, to paper/quotes_after_<day>.csv. One batched quote call per 5-min check. Changes no decision."""
    try:
        if now.time() > (dt.datetime.combine(today, FLAT_T) + dt.timedelta(minutes=5)).time(): return
        cl = [p for p in pos if p['day'] == str(today) and p['status'] != 'open']
        if not cl: return
        syms = sorted({p['symbol'] for p in cl}); tks = sorted({p['ticker'] for p in cl}); qs = q_quotes(syms + tks); rows = []
        for p in {p['symbol']: p for p in cl}.values():
            q = (qs.get(p['symbol']) or {}).get('quote', {}); sq = (qs.get(p['ticker']) or {}).get('quote', {})
            if not q.get('bidPrice') and not q.get('askPrice'): continue
            rows.append(dict(pt=now.strftime('%H:%M'), symbol=p['symbol'], ticker=p['ticker'], bid=q.get('bidPrice'), ask=q.get('askPrice'), mark=q.get('mark'), stock=sq.get('lastPrice')))
        if rows: pd.DataFrame(rows).to_csv(f'{OUT}/quotes_after_{today}.csv', mode='a', header=not os.path.exists(f'{OUT}/quotes_after_{today}.csv'), index=False)
    except Exception as ex: print('shadow quote log error (logging only):', type(ex).__name__, str(ex)[:100], flush=True)

def check(now):
    op = [p for p in pos if p['status'] == 'open']
    if not op: return
    qs = q_quotes([p['symbol'] for p in op]); ql = []
    for tk in sorted({p['ticker'] for p in op}):
        d5 = q_hist5(tk, 6)
        if d5 is None: continue
        a5 = core.build_tf(d5, 5, FAR); td = d5[d5.index.date == now.astimezone(ET).date()]
        if a5 is None or td.empty: continue
        tp = (td.High + td.Low + td.Close) / 3; vwap = float((tp * td.Volume).sum() / max(td.Volume.sum(), 1)); last = a5.iloc[-1]; lo5, hi5 = float(td.Low.iloc[-1]), float(td.High.iloc[-1])
        for p in [p for p in op if p['ticker'] == tk]:
            q = (qs.get(p['symbol']) or {}).get('quote', {}); bid, ask = q.get('bidPrice'), q.get('askPrice')
            if not bid and not ask: continue
            ql.append(dict(pt=now.strftime('%H:%M'), symbol=p['symbol'], bid=bid, ask=ask, mark=q.get('mark'), stock=float(last.close), vwap=round(vwap, 4), mcol=last.mcol))
            s = 1 if p['side'] == 'CALL' else -1; e0 = p['entry_px']; strong = last.mcol == ('aqua' if s > 0 else 'red')
            bd = int(np.busday_count(pd.Timestamp(p['day']).date(), now.date())); first_bar = (now - dt.datetime.strptime(p['entry_pt'][:16], '%Y-%m-%d %H:%M').replace(tzinfo=PT)).total_seconds() < 240
            for vn, v in p['vars'].items():
                if v['status'] not in ('open', 'pending'): continue
                cfg = VARIANTS.get(vn, list(VARIANTS.values())[0]); e0 = v.get('entry_px', p['entry_px'])
                if v['status'] == 'pending':                     # P8 buy limit waiting for the ask to come down to it
                    if ask and ask <= v['buy_lim']: v.update(status='open', entry_fill_pt=now.strftime('%Y-%m-%d %H:%M PT')); print('BUY FILLED', vn[:2], p['ticker'], p['kind'], v['buy_lim'], flush=True); continue
                    if now.strftime('%Y-%m-%d %H:%M') >= v['buy_until']: no_fill(p, vn, 'entry limit not filled in 15 min', now)
                    continue
                if (cfg['sameday'] and bd > 0) or bd >= 2:       # stale: past its max hold (the trader missed the close) -> straight to the bid, never wait at the ask
                    if bid: close_var(p, vn, bid, 'left open overnight (stale close at the bid)', now); continue
                if cfg.get('hold_min') and bid and p.get('signal_end') and now >= dt.datetime.strptime(p['signal_end'][:16], '%Y-%m-%d %H:%M').replace(tzinfo=PT) + dt.timedelta(minutes=cfg['hold_min']):
                    sell(p, vn, cfg, bid, ask, f"time exit {cfg['hold_min']} min after the signal (tester x8)", now); continue      # ST rule sets: the tester's fixed 2-hour hold
                _lk = cfg.get('lock', PROFIT_LOCK)                  # P11 has its own, wider lock (+25 %); every other rule set keeps +15 %
                if _lk and bid and bid >= (1 + _lk) * e0:   # profit lock: take the target at the bid now, do not let theta eat it (all rule sets)
                    close_var(p, vn, bid, f'profit lock +{int(round(_lk * 100))}% at the bid', now); continue
                if v.get('ask_lim'):                             # P10 sell limit at the ask placed at an earlier check
                    posted = dt.datetime.strptime(v['ask_posted'], '%Y-%m-%d %H:%M').replace(tzinfo=PT)
                    late = posted.date() < now.date() or posted.time() >= FLAT_T or now.time() >= FLAT_T
                    if bid >= v['ask_lim']: close_var(p, vn, v['ask_lim'], v['sell_why'] + ' (ask limit filled)', now)
                    elif late: close_var(p, vn, bid, v['sell_why'] + ' (ask limit unfilled by 12:45 PT -> bid)', now)
                    else: v['ask_lim'] = round(ask if ask and ask > bid else bid, 4)    # re-post at the new ask
                    continue
                if v.get('sell_lim'):                            # P8 sell limit placed at the previous check
                    if bid >= v['sell_lim']: close_var(p, vn, v['sell_lim'], v['sell_why'] + (' (limit mid-1/4 filled)' if cfg.get('sell_frac', 0.25) == 0.25 else ' (limit mid filled)'), now)
                    else: close_var(p, vn, bid, v['sell_why'] + ' (limit moved to the bid)', now)
                    continue
                if cfg['sameday']:
                    if bd > 0: sell(p, vn, cfg, bid, ask, 'left open overnight (Colab missed the 12:45 close)', now); continue
                    if now.time() >= FLAT_T: sell(p, vn, cfg, bid, ask, 'same-day close ' + ('9:40 PT (early-close day)' if EARLY_CLOSE_TODAY else '12:45 PT'), now); continue
                elif (bd >= 1 or FRIDAY) and now.time() >= FLAT_T:       # overnight sets: 1-day max hold (12:45 PT on the next trading day); Friday: nothing stays over the weekend
                    sell(p, vn, cfg, bid, ask, 'time stop day 2 (1-day max hold)' if bd >= 1 else 'Friday close 12:45 PT (no weekend hold)', now); continue
                if bid <= (1 - cfg['cat'] / 100) * e0: sell(p, vn, cfg, bid, ask, f"option stop -{cfg['cat']}%", now); continue
                if v['held']:
                    if not strong: sell(p, vn, cfg, bid, ask, '5m trend faded after +15%', now); continue
                    if bid <= 1.16 * e0: sell(p, vn, cfg, bid, ask, 'floor +16%', now); continue
                    continue
                if first_bar: continue
                if cfg['stop'] == 'vwap' and s * (float(last.close) - vwap) < -cfg.get('vbuf', 0) / 100.0 * vwap: sell(p, vn, cfg, bid, ask, 'VWAP stop' + (f" (buffer {cfg['vbuf']} %)" if cfg.get('vbuf') else ''), now); continue
                if cfg['stop'] == 'atr' and p.get('atr10') == p.get('atr10') and p.get('atr10'):
                    lvl = p['stock_entry'] - s * 0.25 * p['atr10']
                    if (s > 0 and lo5 <= lvl) or (s < 0 and hi5 >= lvl): sell(p, vn, cfg, bid, ask, '0.25 x ATR10 stock stop', now); continue
                if bid >= 1.15 * e0 and not cfg.get('lock'):
                    if cfg['hold'] and strong: v['held'] = True; print('HOLD', vn[:2], p['ticker'], p['kind'], '+15% reached, 5-min trend still firing', flush=True)
                    elif cfg.get('sell_at_ask'): sell(p, vn, cfg, bid, ask, 'target +15%', now)
                    else: close_var(p, vn, round(1.15 * e0, 4), 'target +15%', now)
    # daily loss limit (P7): today's P7 contracts, closed ones at their result, open ones marked at the bid, equal weight
    for vn, cfg in VARIANTS.items():
        if not cfg.get('daylimit'): continue
        todays = [p for p in pos if p['day'] == str(now.date()) and vn in p.get('vars', {})]
        vals, opn = [], []
        for p in todays:
            v = p['vars'][vn]
            if v['status'] == 'pending': continue                                   # P7m entry not filled (yet)
            if v['status'] == 'closed':
                if v.get('ret_pct') is not None: vals.append(v['ret_pct'])
                continue
            q_ = ((qs.get(p['symbol']) or {}).get('quote', {}) or {}); bid = q_.get('bidPrice')
            if bid:
                vals.append((bid / v.get('entry_px', p['entry_px']) - 1) * 100)
                if not v.get('ask_lim'): opn.append((p, bid, q_.get('askPrice')))
        if opn and vals and np.mean(vals) <= -cfg['daylimit']:
            print(f'DAILY LOSS LIMIT hit for {vn.split(" ")[0]}: day at {np.mean(vals):.1f}% -> selling {len(opn)} open contract(s)', flush=True)
            for p, bid, ask_ in opn:
                if cfg.get('sell_at_ask'): sell(p, vn, cfg, bid, ask_, f"daily loss limit -{cfg['daylimit']}%", now)
                else: close_var(p, vn, bid, f"daily loss limit -{cfg['daylimit']}%", now)
    if ql: pd.DataFrame(ql).to_csv(QLOG, mode='a', header=not os.path.exists(QLOG), index=False)
    save()

def late_scan(now):
    """P6: at each 15-min bar close 07:15-09:30 PT, enter up to 2 NEW v2 top setups (tickers not already picked today), same contract / cost / SPY-gap rules, P0 exits."""
    t_end = pd.Timestamp(now.astimezone(ET).replace(second=0, microsecond=0, minute=(now.astimezone(ET).minute // 15) * 15))
    try: _pk = set(pd.read_csv(PICKS).ticker) if os.path.exists(PICKS) and os.path.getsize(PICKS) > 0 else set()   # an empty picks file (no picks today) has no columns: never let that stop the trader
    except Exception: _pk = set()
    picked = {p['ticker'] for p in pos if p['day'] == str(today)} | _pk
    g = spy_gap(); gq = spy_gap('QQQ'); lates = [vn for vn in LATES if day_ok(VARIANTS[vn], g, gq)] if now.time() <= min(dt.time(9, 31), WIN_END) else []
    wins = [vn for vn in WINS if day_ok(VARIANTS[vn], g, gq)] if now.time() <= (dt.time(10, 21) if not EARLY_CLOSE_TODAY else WIN_END) else []
    if not lates and not wins: print('late scan', now.strftime('%H:%M'), f': day filters (SPY {g:+.2f}%, QQQ {gq:+.2f}%) / window over, no entries', flush=True); return
    PA = v2_picks(today, t_end)
    P = PA[~PA.ticker.isin(picked)].head(2) if (lates and not PA.empty) else PA.iloc[0:0]          # P6 family: as frozen (2 new per scan, not picked today)
    wheld = {p['ticker'] for p in pos if p['day'] == str(today) and any(VARIANTS.get(k, {}).get('window') for k in p.get('vars', {}))}
    PW = PA[~PA.ticker.isin(wheld)] if (wins and not PA.empty) else PA.iloc[0:0]                     # ...w twins: current top 5 they have not entered today
    print('late scan', now.strftime('%H:%M PT'), 'P6 new setups:', list(zip(P.ticker, P.side)), '| ...w new setups:', list(zip(PW.ticker, PW.side)), flush=True); rows = []
    for r in PA[PA.ticker.isin(set(P.ticker) | set(PW.ticker))].itertuples():
        vns = (lates if r.ticker in set(P.ticker) else []) + (wins if r.ticker in set(PW.ticker) else [])
        hv = hv20(r.ticker); a10 = atr10(r.ticker)
        for kind, o in pick_contracts(r.ticker, r.side, r.close, today):
            bid, ask = o.bid or 0, o.ask or 0; mid = (bid + ask) / 2 if ask else np.nan
            spr = (ask - bid) / mid * 100 if mid and mid > 0 else np.nan; iv = (o.iv or 0) / 100
            ok = bool(spr == spr and spr <= 8 and iv > 0 and iv < hv and vwap_gate(r.ticker, r.side))
            nw = sum(bool(VARIANTS[v].get('window')) for v in vns)
            why = f'taken (late scan: {len(vns) - nw} P6-family, {nw} ...w rule sets)' if ok else ('spread > 8%' if not (spr == spr and spr <= 8) else ('IV >= HV' if not (iv > 0 and iv < hv) else VWAP_WHY))
            rec = dict(day=str(today), ticker=r.ticker, side=r.side, chk=r.chk, kind=kind, symbol=o.symbol, exp=o.exp, strike=o.strike, delta=o.delta,
                       bid=bid, ask=ask, spread_pct=round(spr, 2) if spr == spr else None, iv=round(iv, 4), hv20=round(hv, 4), decision=why, spy_gap=round(g, 3) if g == g else None,
                       entry_px=round(mid + 0.25 * (ask - bid), 4) if mid == mid else None, entry_pt=dt.datetime.now(PT).strftime('%Y-%m-%d %H:%M PT'),
                       stock_entry=float(r.close), atr10=a10, scan=now.strftime('%H:%M'))
            rows.append(rec); print(' ', r.ticker, r.side, kind, o.symbol, f'spread {spr:.1f}% IV {iv:.2f} HV {hv:.2f} ->', why, flush=True)
            if ok:
                pos.append(dict(rec, status='open', vars=entry_vars(vns, mid, bid, ask)))
    LP = f'{OUT}/late_picks_{today}.csv'
    if rows: pd.DataFrame(rows).to_csv(LP, mode='a', header=not os.path.exists(LP), index=False)
    save()

def mtf_states(t_end):
    """Per-ticker 5-min / 15-min / 1H squeeze and momentum states at the 5-min bar close t_end (ET), closed bars only."""
    out = []
    for tk in TICKERS:
        d5 = get_d5(tk)
        if d5 is None or len(d5) < 2000: continue
        d5 = d5[d5.index < t_end - pd.Timedelta(minutes=5) + pd.Timedelta(seconds=1)]
        d15 = d5.resample('15min').agg({'Open': 'first', 'High': 'max', 'Low': 'min', 'Close': 'last', 'Volume': 'sum'}).dropna(subset=['Close'])
        day, atr_s, _ = core.daily_from_15m(d15)
        a = core.build_tf(d5, 5, FAR); b = core.build_tf(d15, 15, FAR); h = core.build_tf(core.to_1h(d15), 60, FAR)
        if a is None or b is None or h is None or a.end.iloc[-1] != t_end: continue
        b = b[b.end <= t_end]; h = h[h.end <= t_end]
        if not len(b) or not len(h): continue
        r, q, o = a.iloc[-1], b.iloc[-1], h.iloc[-1]
        on = a.sq.isin(['orange', 'red']).values[::-1]; run5 = int(np.argmin(on)) if not on.all() else len(on)
        dd = t_end.normalize(); atr = atr_s.get(dd, np.nan)
        prev_close = day.Close[day.index < dd].iloc[-1] if (day.index < dd).any() else np.nan
        gap_atr = abs(d5[d5.index.normalize() == dd].Open.iloc[0] / prev_close - 1) * 100 / atr if atr == atr else np.nan
        out.append(dict(ticker=tk, close=float(r.close), gap_atr=gap_atr, sq5=r.sq, sq5_run=run5, mcol5=r.mcol, sq15=q.sq, fired15=q.fired, mcol15=q.mcol, aqua15=q.run_aqua, red15=q.run_red,
                        sq1h=o.sq, fired1h=o.fired, mcol1h=o.mcol, aqua1h=o.run_aqua, red1h=o.run_red))
    return pd.DataFrame(out)
def mtf_signals(S):
    """Apply the frozen c1 / c2 / c3 rules to a states frame; returns rows with side and the combinations met."""
    if S.empty: return S.assign(side=[], c1=[], c2=[], c3=[])
    S = S.copy()
    S['side'] = np.where(S.mcol5.isin(['yellow', 'aqua']), 'CALL', np.where(S.mcol5.isin(['blue', 'red']), 'PUT', None))
    comp = (S.sq5_run >= 3) & S.side.notna() & (S.gap_atr <= 1.0)
    coil = lambda sq, fr: sq.isin(['orange', 'red', 'black']) | (fr <= 2)
    def turn(m, aq, rd):
        return np.where(S.side == 'CALL', (m == 'yellow') | ((m == 'aqua') & (aq <= 2)), (m == 'blue') | ((m == 'red') & (rd <= 2)))
    c_both = coil(S.sq15, S.fired15) & coil(S.sq1h, S.fired1h)
    t_both = pd.Series(turn(S.mcol15, S.aqua15, S.red15), index=S.index) & pd.Series(turn(S.mcol1h, S.aqua1h, S.red1h), index=S.index)
    S['c1'] = comp & c_both; S['c2'] = comp & t_both; S['c3'] = comp & c_both & t_both
    return S
def mtf_scan(now):
    """...c1 / c2 / c3: at every 5-min bar close 06:45-10:00 PT, enter the tickers that meet each combination (max 5 per day per combination, once per ticker per day)."""
    t_end = pd.Timestamp(now.astimezone(ET).replace(second=0, microsecond=0, minute=(now.astimezone(ET).minute // 5) * 5))
    g = spy_gap(); gq = spy_gap('QQQ')
    S = mtf_signals(mtf_states(t_end))
    if not S.empty:
        ML = f'{OUT}/mtf_states_{today}.csv'
        S.assign(scan=now.strftime('%H:%M')).to_csv(ML, mode='a', header=not os.path.exists(ML), index=False)
    rows = []
    for c in ('c1', 'c2', 'c3'):
        fam = [vn for vn in MTFS if VARIANTS[vn]['mtf'] == c and day_ok(VARIANTS[vn], g, gq)]
        if not fam or S.empty: continue
        held = {p['ticker'] for p in pos if p['day'] == str(today) and any(VARIANTS.get(k, {}).get('mtf') == c for k in p.get('vars', {}))}
        room = 5 - len(held)
        C = S[S[c] & ~S.ticker.isin(held)].sort_values(['sq5_run', 'ticker'], ascending=[False, True]).head(max(0, room))
        for r in C.itertuples():
            if r.ticker not in HVC: HVC[r.ticker] = (hv20(r.ticker), atr10(r.ticker))
            hv, a10 = HVC[r.ticker]
            for kind, o in pick_contracts(r.ticker, r.side, r.close, today):
                bid, ask = o.bid or 0, o.ask or 0; mid = (bid + ask) / 2 if ask else np.nan
                spr = (ask - bid) / mid * 100 if mid and mid > 0 else np.nan; iv = (o.iv or 0) / 100
                ok = bool(spr == spr and spr <= 8 and iv > 0 and iv < hv and vwap_gate(r.ticker, r.side))
                why = f'taken (MTF {c})' if ok else ('spread > 8%' if not (spr == spr and spr <= 8) else ('IV >= HV' if not (iv > 0 and iv < hv) else VWAP_WHY))
                rec = dict(day=str(today), ticker=r.ticker, side=r.side, chk=int(r.sq5_run), kind=kind, symbol=o.symbol, exp=o.exp, strike=o.strike, delta=o.delta,
                           bid=bid, ask=ask, spread_pct=round(spr, 2) if spr == spr else None, iv=round(iv, 4), hv20=round(hv, 4), decision=why, spy_gap=round(g, 3) if g == g else None,
                           entry_px=round(mid + 0.25 * (ask - bid), 4) if mid == mid else None, entry_pt=dt.datetime.now(PT).strftime('%Y-%m-%d %H:%M PT'),
                           stock_entry=float(r.close), atr10=a10, scan=now.strftime('%H:%M'), combo=c, qqq_gap=round(gq, 3) if gq == gq else None)
                rows.append(rec); print(' MTF', c, r.ticker, r.side, kind, f'spread {spr:.1f}% IV {iv:.2f} HV {hv:.2f} ->', why, flush=True)
                if ok and not TEST_MODE: pos.append(dict(rec, status='open', vars=entry_vars(fam, mid, bid, ask)))
    print('mtf scan', now.strftime('%H:%M PT'), {c: (int(S[c].sum()) if not S.empty else 0) for c in ('c1', 'c2', 'c3')}, flush=True)
    MP = f'{OUT}/mtf_picks_{today}.csv'
    if rows: pd.DataFrame(rows).to_csv(MP, mode='a', header=not os.path.exists(MP), index=False)
    save()

HVC = {}
def fast_scan(now):
    """f twins: at every 5-min bar close 06:45-10:00 PT, enter each ticker in the 5-min checklist top 5 that the f family has not entered today."""
    t_end = pd.Timestamp(now.astimezone(ET).replace(second=0, microsecond=0, minute=(now.astimezone(ET).minute // 5) * 5))
    g = spy_gap(); gq = spy_gap('QQQ'); fv = [vn for vn in FASTS if day_ok(VARIANTS[vn], g, gq)]
    if not fv: print('fast scan', now.strftime('%H:%M'), f': day filters (SPY {g:+.2f}%, QQQ {gq:+.2f}%), no f entries', flush=True); return
    PA = v2_picks_fast(today, t_end)
    held = {p['ticker'] for p in pos if p['day'] == str(today) and any(VARIANTS.get(k, {}).get('fast') for k in p.get('vars', {}))}
    PF = PA[~PA.ticker.isin(held)] if not PA.empty else PA
    print('fast scan', now.strftime('%H:%M PT'), '5-min top 5:', [] if PA.empty else list(zip(PA.ticker, PA.side)), '| new:', [] if PF.empty else list(PF.ticker), flush=True); rows = []
    for r in (PF.itertuples() if not PF.empty else []):
        if r.ticker not in HVC: HVC[r.ticker] = (hv20(r.ticker), atr10(r.ticker))
        hv, a10 = HVC[r.ticker]
        for kind, o in pick_contracts(r.ticker, r.side, r.close, today):
            bid, ask = o.bid or 0, o.ask or 0; mid = (bid + ask) / 2 if ask else np.nan
            spr = (ask - bid) / mid * 100 if mid and mid > 0 else np.nan; iv = (o.iv or 0) / 100
            ok = bool(spr == spr and spr <= 8 and iv > 0 and iv < hv and vwap_gate(r.ticker, r.side))
            why = f'taken (fast 5-min scan: {len(fv)} f rule sets)' if ok else ('spread > 8%' if not (spr == spr and spr <= 8) else ('IV >= HV' if not (iv > 0 and iv < hv) else VWAP_WHY))
            rec = dict(day=str(today), ticker=r.ticker, side=r.side, chk=r.chk, kind=kind, symbol=o.symbol, exp=o.exp, strike=o.strike, delta=o.delta,
                       bid=bid, ask=ask, spread_pct=round(spr, 2) if spr == spr else None, iv=round(iv, 4), hv20=round(hv, 4), decision=why, spy_gap=round(g, 3) if g == g else None,
                       entry_px=round(mid + 0.25 * (ask - bid), 4) if mid == mid else None, entry_pt=dt.datetime.now(PT).strftime('%Y-%m-%d %H:%M PT'),
                       stock_entry=float(r.close), atr10=a10, scan=now.strftime('%H:%M'), qqq_gap=round(gq, 3) if gq == gq else None)
            rows.append(rec); print(' ', r.ticker, r.side, kind, o.symbol, f'spread {spr:.1f}% IV {iv:.2f} HV {hv:.2f} ->', why, flush=True)
            if ok and not TEST_MODE: pos.append(dict(rec, status='open', vars=entry_vars(fv, mid, bid, ask)))
    # P0f9 (2026-12-22): same 5-min top 5 and the same gates, contracts 9+ days to expiry, its own positions
    v9 = [vn for vn in DTE9S if day_ok(VARIANTS[vn], g, gq)]
    held9 = {p['ticker'] for p in pos if p['day'] == str(today) and any(k in DTE9S for k in p.get('vars', {}))}
    for r in (PA.itertuples() if (v9 and not PA.empty) else []):
        if r.ticker in held9: continue
        try:
            if r.ticker not in HVC: HVC[r.ticker] = (hv20(r.ticker), atr10(r.ticker))
            hv, a10 = HVC[r.ticker]
            for kind, o in pick_contracts_min(r.ticker, r.side, r.close, today, 9):
                bid, ask = o.bid or 0, o.ask or 0; mid = (bid + ask) / 2 if ask else np.nan
                spr = (ask - bid) / mid * 100 if mid and mid > 0 else np.nan; iv = (o.iv or 0) / 100
                ok = bool(spr == spr and spr <= 8 and iv > 0 and iv < hv and vwap_gate(r.ticker, r.side))
                why = 'taken (P0f9: 9+ days to expiry)' if ok else ('P0f9: spread > 8%' if not (spr == spr and spr <= 8) else ('P0f9: IV >= HV' if not (iv > 0 and iv < hv) else 'P0f9: ' + VWAP_WHY))
                rec = dict(day=str(today), ticker=r.ticker, side=r.side, chk=r.chk, kind=kind, symbol=o.symbol, exp=o.exp, strike=o.strike, delta=o.delta,
                           bid=bid, ask=ask, spread_pct=round(spr, 2) if spr == spr else None, iv=round(iv, 4), hv20=round(hv, 4), decision=why, spy_gap=round(g, 3) if g == g else None,
                           entry_px=round(mid + 0.25 * (ask - bid), 4) if mid == mid else None, entry_pt=dt.datetime.now(PT).strftime('%Y-%m-%d %H:%M PT'),
                           stock_entry=float(r.close), atr10=a10, scan=now.strftime('%H:%M'), qqq_gap=round(gq, 3) if gq == gq else None)
                rows.append(rec); print(' ', r.ticker, r.side, kind, o.symbol, f'spread {spr:.1f}% IV {iv:.2f} HV {hv:.2f} ->', why, flush=True)
                if ok and not TEST_MODE: pos.append(dict(rec, status='open', vars=entry_vars(v9, mid, bid, ask)))
        except Exception as ex: print('P0f9 entry error (other rule sets unaffected):', r.ticker, type(ex).__name__, str(ex)[:120], flush=True)
    FP = f'{OUT}/fast_picks_{today}.csv'
    if rows: pd.DataFrame(rows).to_csv(FP, mode='a', header=not os.path.exists(FP), index=False)
    save()

# ---------- ST1 / ST2 / STC (added 2026-12-11, user request): the best ledger strategies, scanned over the whole S&P 500, option-traded ----------
# ST1 = tester 'mom_run_3plus', ST2 = tester 'dot_fire_after_hot' (the two testers with a positive cumulative average return on the Forward Ledger when this was written; frozen, they do not change).
# Each is the screener's setup (the same panel as tester/core.py + tester/variants.py: 15-min bars + 1-hour ribbon) with ONE extra filter, scanned on the S&P 500 (not our 49 stocks) at every 15-min bar close 07:00-10:00 PT.
# Entries follow the tester: bar-close window 10:00-13:00 ET, SPY-independent, gap <= 1 ATR, ranked by opp score, one entry per stock per day, at most 5 stocks per rule set per day.
# The best OPTION is chosen as for P0: ATM + ~0.30 delta, spread <= 8 %, IV < HV20, bought at mid + 1/4 spread, sold at the bid. Exits = P0's (see above); the tester's fixed 2-hour hold (cfg hold_min) is coded but not used.
# STC = random control for them (the tester's control_random): 5 random S&P 500 stocks at the first bar (07:00 PT), side = 1-hour ribbon, same contract rules and exits as P0. All data = live Schwab 5-min bars, quotes and chains.
# A background thread fetches the bars (about 1 call a second, so the 120-calls-a-minute limit is not hit) and builds the signals; it only appends finished positions to `pos`. Any failure here is logged and cannot touch P0-P11 / RC.
ST_ENABLED = True; ST_MAX_LAG = 20; ST_PAUSE = 0.3; ST_MAX_PER_DAY = 5; ST_TRY_PER_ROUND = 20; ST_TRY_STOP_LAG = 16; ST_SPREAD_MAX = 9   # owner 2026-12-17: more live-paper trades. Paper spread cap = the Alpaca sender's cap, 9 % (foundational rule; was 5 % until 2026-12-21; controls keep 8%), so no slot is spent on a contract the sender would skip; tries stop when the round is 16 min old
SP500 = ['MMM', 'AOS', 'ABT', 'ABBV', 'ACN', 'ADBE', 'AMD', 'AES', 'AFL', 'A', 'APD', 'ABNB', 'AKAM', 'ALB', 'ARE', 'ALGN', 'ALLE', 'LNT', 'ALL', 'GOOGL', 'GOOG', 'MO', 'AMZN', 'AMCR', 'AEE', 'AEP', 'AXP', 'AIG', 'AMT', 'AWK', 'AMP', 'AME', 'AMGN', 'APH', 'ADI', 'AON', 'APA', 'APO', 'AAPL', 'AMAT', 'APP', 'APTV', 'ACGL', 'ADM', 'ARES', 'ANET', 'AJG', 'AIZ', 'T', 'ATO', 'ADSK', 'ADP', 'AZO', 'AVY', 'AXON', 'BKR', 'BALL', 'BAC', 'BAX', 'BDX', 'BBY', 'TECH', 'BIIB', 'BLK', 'BX', 'XYZ', 'BE', 'BNY', 'BA', 'BKNG', 'BSX', 'BMY', 'AVGO', 'BR', 'BRO', 'BG', 'BXP', 'CHRW', 'CDNS', 'CPT', 'COF', 'CAH', 'CCL', 'CARR', 'CVNA', 'CASY', 'CAT', 'CBOE', 'CBRE', 'CDW', 'COR', 'CNC', 'CNP', 'CF', 'CRL', 'SCHW', 'CHTR', 'CVX', 'CMG', 'CB', 'CHD', 'CIEN', 'CI', 'CINF', 'CTAS', 'CSCO', 'C', 'CFG', 'CLX', 'CME', 'CMS', 'KO', 'CTSH', 'COHR', 'COIN', 'CL', 'CMCSA', 'FIX', 'COP', 'ED', 'STZ', 'CEG', 'COO', 'CPRT', 'GLW', 'CPAY', 'CSGP', 'COST', 'CRH', 'CRWD', 'CCI', 'CSX', 'CMI', 'CVS', 'DHR', 'DRI', 'DDOG', 'DVA', 'DECK', 'DE', 'DELL', 'DAL', 'DVN', 'DXCM', 'FANG', 'DLR', 'DG', 'DLTR', 'D', 'DPZ', 'DASH', 'DOV', 'DOW', 'DHI', 'DTE', 'DUK', 'DD', 'ETN', 'EBAY', 'ECHO', 'ECL', 'EIX', 'EW', 'ELV', 'EME', 'EMR', 'ETR', 'EOG', 'EQT', 'EFX', 'EQIX', 'ERIE', 'ESS', 'EL', 'EG', 'EVRG', 'P', 'ES', 'EXC', 'EXE', 'EXPE', 'EXPD', 'EXR', 'XOM', 'FFIV', 'FDS', 'FICO', 'FAST', 'FRT', 'FDX', 'FDXF', 'FERG', 'FIS', 'FITB', 'FSLR', 'FE', 'FISV', 'FLEX', 'F', 'FTNT', 'FTV', 'FOXA', 'FOX', 'BEN', 'FCX', 'GRMN', 'IT', 'GE', 'GEHC', 'GEV', 'GEN', 'GNRC', 'GD', 'GIS', 'GM', 'GPC', 'GILD', 'GPN', 'GL', 'GDDY', 'GS', 'HAL', 'HIG', 'HAS', 'HCA', 'DOC', 'HSIC', 'HSY', 'HPE', 'HLT', 'HD', 'HONA', 'HON', 'HRL', 'HST', 'HWM', 'HPQ', 'HUBB', 'HUM', 'HBAN', 'HII', 'IBM', 'IEX', 'IDXX', 'ITW', 'ILMN', 'INCY', 'IR', 'PODD', 'INTC', 'IBKR', 'ICE', 'IFF', 'IP', 'INTU', 'ISRG', 'IVZ', 'INVH', 'IQV', 'IRM', 'JBHT', 'JBL', 'JKHY', 'J', 'JNJ', 'JCI', 'JPM', 'KVUE', 'KDP', 'KEY', 'KEYS', 'KMB', 'KIM', 'KMI', 'KKR', 'KLAC', 'KHC', 'KR', 'LHX', 'LH', 'LRCX', 'LVS', 'LDOS', 'LEN', 'LII', 'LLY', 'LIN', 'LYV', 'LMT', 'L', 'LOW', 'LULU', 'LITE', 'LYB', 'MTB', 'MPC', 'MAR', 'MRSH', 'MLM', 'MRVL', 'MAS', 'MA', 'MKC', 'MCD', 'MCK', 'MDT', 'MRK', 'META', 'MET', 'MTD', 'MGM', 'MCHP', 'MU', 'MSFT', 'MAA', 'MRNA', 'MDLZ', 'MPWR', 'MNST', 'MCO', 'MS', 'MOS', 'MSI', 'MSCI', 'NDAQ', 'NTAP', 'NFLX', 'NEM', 'NWSA', 'NWS', 'NEE', 'NKE', 'NI', 'NDSN', 'NSC', 'NTRS', 'NOC', 'NCLH', 'NRG', 'NUE', 'NVDA', 'NVR', 'NXPI', 'ORLY', 'OXY', 'ODFL', 'OMC', 'ON', 'OKE', 'ORCL', 'OTIS', 'PCAR', 'PKG', 'PLTR', 'PANW', 'PH', 'PAYX', 'PYPL', 'PNR', 'PEP', 'PFE', 'PCG', 'PM', 'PSX', 'PNW', 'PNC', 'PPG', 'PPL', 'PFG', 'PG', 'PGR', 'PLD', 'PRU', 'PTC', 'PEG', 'PSA', 'PHM', 'Q', 'QCOM', 'PWR', 'DGX', 'RL', 'RJF', 'RDDT', 'O', 'REG', 'REGN', 'RF', 'RSG', 'RMD', 'RVTY', 'HOOD', 'ROK', 'ROL', 'ROP', 'ROST', 'RCL', 'RTX', 'SPGI', 'CRM', 'SNDK', 'SBAC', 'SLB', 'STX', 'SRE', 'NOW', 'SHW', 'SPG', 'SKYD', 'SWKS', 'SJM', 'SW', 'SNA', 'SOLV', 'SO', 'LUV', 'SWK', 'SBUX', 'STT', 'STLD', 'STE', 'SYK', 'SMCI', 'SYF', 'SNPS', 'SYY', 'TMUS', 'TROW', 'TTWO', 'TPR', 'TRGP', 'TGT', 'TEL', 'TDY', 'TER', 'TSLA', 'TXN', 'TPL', 'TXT', 'TMO', 'TJX', 'TKO', 'TSCO', 'TT', 'TDG', 'TRV', 'TRMB', 'TFC', 'TWLO', 'TYL', 'TSN', 'USB', 'UBER', 'UDR', 'ULTA', 'UNP', 'UAL', 'UPS', 'URI', 'UNH', 'UHS', 'VLO', 'VEEV', 'VTR', 'VLTO', 'VRSN', 'VRSK', 'VZ', 'VRTX', 'VRT', 'VTRS', 'VICI', 'V', 'VST', 'VMRK', 'VMC', 'VYLR', 'WRB', 'GWW', 'WAB', 'WMT', 'DIS', 'WM', 'WAT', 'WEC', 'WFC', 'WELL', 'WST', 'WDC', 'WY', 'WSM', 'WMB', 'WTW', 'WDAY', 'WYNN', 'XEL', 'XYL', 'YUM', 'ZBRA', 'ZBH', 'ZTS']
ST_MASKS = {'mom_run_3plus': lambda d: _st_base0(d) & (d.fresh == 1) & (d.run_dir >= 3),
            'dot_fire_after_hot': lambda d: _st_base0(d) & (d.fired <= FIRE_WINDOW) & (d.tight >= MIN_TIGHT_BARS)}
def _st_base0(df): return (df.agree5 >= 4) & (((df['dir'] == 1) & (df.rib_1h == 'lime')) | ((df['dir'] == -1) & (df.rib_1h == 'red')))
def _st_hot(d): return (d.fired <= FIRE_WINDOW) & (d.tight >= MIN_TIGHT_BARS)
def _st_black(d): return (d.fired <= FIRE_WINDOW) & (d.tight == 0) & (d.pre_black >= MIN_TIGHT_BARS)
def _st_ok(d): return d.setup & (d.opp >= 70)
ST_MASKS.update({'time_0945-1030': _st_ok, 'time_1030-1130': _st_ok, 'time_1130-1300': _st_ok, 'score_setup_70': _st_ok,
                 'dot_fire_after_black': lambda d: _st_base0(d) & _st_black(d), 'dot_compressing_hot': lambda d: _st_base0(d) & d.sq.isin(['orange', 'red']),
                 'dot_compressing_black': lambda d: _st_base0(d) & (d.sq == 'black'),
                 'mom_run_1': lambda d: _st_base0(d) & (d.fresh == 1) & (d.run_dir == 1), 'mom_run_2': lambda d: _st_base0(d) & (d.fresh == 1) & (d.run_dir == 2),
                 'score_70': lambda d: d.opp >= 70, 'score_85': lambda d: d.opp >= 85, 'score_92': lambda d: d.opp >= 92,
                 'hot_fire_hiatr': lambda d: _st_hot(d) & pd.Series((d.atr.rank(pct=True) >= 2 / 3).values, index=d.index)})
ST_WINDOWS = {v[0]: v[2] for v in _ST_NEW.values() if v[2]}          # tester name -> (lo, hi) bar-close minutes ET
ST_PREFETCH_WORKERS = 10                                              # was 4: the (up to 12) candidates' quote + chain lookups now run in one wave (speed only; same calls, same data)
ST_CACHE = {}                                                        # (ticker, side, bar) -> (spot, contracts): several rule sets often signal the same stock in one round
def st_score_panel(df, atr_rank):
    """Copy of tester.core.score_panel (checklist + opp score)."""
    fw, mt = FIRE_WINDOW, MIN_TIGHT_BARS
    fr = (df.sq.isin(["orange", "red"]) | ((df.fired <= fw) & (df.tight >= mt))).astype(int)
    c = ((df.rib_1h == "lime").astype(int) + (df.pxv_1h == "above").astype(int) + (df.mom_1h > 0).astype(int) + (df.rib == "lime").astype(int) + (df.mcol == "aqua").astype(int) + fr)
    p = ((df.rib_1h == "red").astype(int) + (df.pxv_1h == "below").astype(int) + (df.mom_1h < 0).astype(int) + (df.rib == "red").astype(int) + (df.mcol == "red").astype(int) + fr)
    call, put = (c >= MIN_SCORE) & (c > p), (p >= MIN_SCORE) & (p > c)
    df["fresh"] = fr; df["setup"] = call | put
    df["dir"] = np.where(call, 1, np.where(put, -1, np.where(df.rib_1h == "lime", 1, -1)))
    chk = np.where(df["dir"] == 1, c, p); df["agree5"] = chk - fr; df["chk"] = chk
    comp = df.sq.map({"orange": 25, "red": 20, "black": 10}).fillna(0).values
    real = df.fired.notna() & (df.tight >= mt)
    fire = np.where(~real, 0, np.where(df.fired <= fw // 2, 25, np.where(df.fired <= fw, 20, np.where(df.fired <= 2 * fw, 10, 0))))
    e = df["dir"] * (df.close / df.sma20 - 1) * 100
    ext = np.where(e.isna(), 0, np.where(e <= df.atr, 15, np.where(e <= 2 * df.atr, 8, 0)))
    mv = df.mcol.values == np.where(df["dir"] == 1, "aqua", "red")
    xs = np.column_stack([chk / 6, np.maximum(comp, fire) / 25, mv.astype(float), ext / 15, df.ticker.map(atr_rank).fillna(0.5).values])
    df["opp"] = xs @ CUR_W
    df["run_dir"] = np.where(df["dir"] == 1, df.run_aqua, df.run_red)
    return df
def st_row(tk, d5, B):
    """The row tester.core.build_panel would give for stock tk at the 15-min bar that closed at B (ET), from Schwab 5-min bars. Returns (row or None, latest daily ATR %)."""
    d15 = d5.resample('15min').agg({'Open': 'first', 'High': 'max', 'Low': 'min', 'Close': 'last', 'Volume': 'sum'}).dropna(subset=['Close'])
    d = last_days(d15)
    if len(d) < 200: return None, np.nan
    day, atr_s, sma_s = daily_from_15m(d)
    a, b = build_tf(d, 15, B), build_tf(to_1h(d), 60, B)
    atr_last = float(atr_s.dropna().iloc[-1]) if atr_s.notna().any() else np.nan
    if a is None or b is None: return None, atr_last
    b = b[["end", "rib", "pxv", "mom"]].rename(columns={"rib": "rib_1h", "pxv": "pxv_1h", "mom": "mom_1h"})
    m = pd.merge_asof(a.sort_values("end"), b.sort_values("end"), on="end", direction="backward")
    m["ticker"] = tk; m["date"] = m["end"].dt.normalize(); g = m.groupby("date")
    m["prev_close"] = m["date"].map(g["close"].last().shift(1)); m["atr"] = m["date"].map(atr_s); m["sma20"] = m["date"].map(sma_s)
    m["gap_atr"] = ((g["open"].transform("first") / m["prev_close"] - 1) * 100).abs() / m["atr"]
    m["mins"] = m["end"].dt.hour * 60 + m["end"].dt.minute
    r = m[m.end == B]
    return (r if len(r) else None), atr_last
# TRADABLE UNIVERSE (owner 2026-12-18: 'we need live and no lag'): the S&P 500 scan took ~10 min per round (500 stocks) and most signals landed on stocks whose options never had a spread within the cap (5 % then; the cap is now 9 %) (Dec 14-18: 177 of 201
# checked stocks). The ST sets now scan only stocks that have shown a tradable option (spread within the cap on some check; the first list was picked at 5 %, the live cap is now 9 %) plus the research list: ~65 stocks, about 1.5 min per round instead of 10. Refreshed by hand from st_picks_*.csv until a nightly census exists.
ST_LIQUID = ['AAPL', 'AMAT', 'AMZN', 'APP', 'BA', 'BAC', 'BE', 'BX', 'COST', 'F', 'HOOD', 'INTC', 'KO', 'META', 'NFLX', 'NKE', 'OXY', 'PYPL', 'SLB', 'T', 'TSLA', 'UNH', 'V', 'XOM']
ST_UNIVERSE = set(ST_LIQUID) | set(TICKERS)
ST_HIST = {}; ST_STATS = dict(calls=0, bad=0); ST_DAY = {}
ST_SIGS = f'{OUT}/st_picks_{today}.csv'; ST_STAT = f'{OUT}/st_status_{today}.csv'
ST_COLS = ['pt', 'bar', 'stocks', 'rows', 'nobar', 'failed', 'seconds', 'calls', 'bad', 'lag_min', 'skipped', 'error', 'ST1_signals', 'ST1_entered_today', 'ST1', 'ST2_signals', 'ST2_entered_today', 'ST2', 'STC_signals', 'STC_entered_today', 'STC']
ST_COLS += [c for _t in _ST_NEW for c in (_t, _t + '_signals', _t + '_entered_today')]          # status columns for the 13 added sets
def st_log(**kw):
    kw = dict(pt=dt.datetime.now(PT).strftime('%H:%M:%S'), **kw); print('ST', {k: v for k, v in kw.items()}, flush=True)
    pd.DataFrame([kw]).reindex(columns=ST_COLS).to_csv(ST_STAT, mode='a', header=not os.path.exists(ST_STAT), index=False)
def st_hist(tk, days):
    """5-min bars for one stock (same call as q_hist5, plus a call counter). The Schwab client already waits and retries on rate-limit answers."""
    st, en = dt.datetime.now(ET) - dt.timedelta(days=days), dt.datetime.now(ET)
    ST_STATS['calls'] += 1
    try:
        if LIB == 'schwab-py': r = cl.get_price_history_every_five_minutes(tk, start_datetime=st, end_datetime=en, need_extended_hours_data=False); js = r.json()
        else: r = None; js = cl.price_history(tk, periodType='day', frequencyType='minute', frequency=5, startDate=int(st.timestamp() * 1000), endDate=int(en.timestamp() * 1000), needExtendedHoursData=False).json()
        if r is not None and getattr(r, 'status_code', 200) != 200: ST_STATS['bad'] += 1; return None
    except Exception as ex:
        ST_STATS['bad'] += 1; return None
    c = pd.DataFrame(js.get('candles', []))
    if c.empty: return None
    c.index = pd.to_datetime(c.datetime, unit='ms', utc=True).dt.tz_convert(ET); c = c.rename(columns=str.capitalize)[['Open', 'High', 'Low', 'Close', 'Volume']]
    m = c.index.hour * 60 + c.index.minute; return c[(m >= 570) & (m < 960)].sort_index()
def st_hv20(d5):
    c = d5.Close.groupby(d5.index.date).last(); return float(np.log(c).diff().tail(20).std() * np.sqrt(252))
def st_atr10(d5):
    dd = d5.groupby(d5.index.date).agg(h=('High', 'max'), l=('Low', 'min'), c=('Close', 'last')); pc = dd.c.shift(1)
    tr = pd.concat([dd.h - dd.l, (dd.h - pc).abs(), (dd.l - pc).abs()], axis=1).max(axis=1)
    return float(tr.iloc[:-1].tail(10).mean()) if len(tr) > 11 else np.nan
ST_PENDING = {}                  # (rule set, ticker) -> signalled on a 15-min bar but blocked only by the 5-min confirm / VWAP gate: re-checked every 5 min until ST_PEND_MIN after the bar
ST_PEND_MIN = 30; ST_PEND_TRIES = 6; ST_TRY_LOCK = threading.Lock(); ST_PEND_LOG = f'{OUT}/st_pending_{today}.csv'
def pend_log(vn, tk, side, action, n=0, why=''):
    try: pd.DataFrame([dict(pt=dt.datetime.now(PT).strftime('%H:%M:%S'), rule_set=vn.split(' ')[0], ticker=tk, side=side, action=action, n=n, why=why)]).to_csv(ST_PEND_LOG, mode='a', header=not os.path.exists(ST_PEND_LOG), index=False)
    except Exception: pass
def st_try(vn, r, side, B, lag, fresh=False):
    with ST_TRY_LOCK: return _st_try(vn, r, side, B, lag, fresh)
def _st_try(vn, r, side, B, lag, fresh=False):
    """One signal -> look at its option contracts, log every one, enter those that pass the P0 filters. True if at least one contract was entered."""
    tk = r.ticker; cfg = VARIANTS[vn]; _fb = dt.datetime.now(PT); _ck = (tk, side, B.value, (_fb.hour, _fb.minute // 5) if fresh else None); pk = (vn, tk)
    with POSLOCK: _held = any(p['ticker'] == tk and p['day'] == str(today) and vn in p.get('vars', {}) for p in pos)
    if _held: ST_PENDING.pop(pk, None); return True                       # one entry per stock per day, also across the two threads
    gate_failed = False
    try: ST_T[B.value]['tries'] = ST_T[B.value].get('tries', 0) + 1
    except Exception: pass
    if _ck not in ST_CACHE:
        q = (q_quotes([tk]).get(tk) or {}).get('quote', {}); _spot = float(q.get('lastPrice') or q.get('mark') or r.close); ST_CACHE[_ck] = (_spot, list(pick_contracts_tight(tk, side, _spot, today)))
    spot, _cons = ST_CACHE[_ck]
    d5 = ST_HIST[tk]; hv = st_hv20(d5); a10 = st_atr10(d5); rows = []; got = False; sid = vn.split(' ')[0]
    for kind, o in _cons:
        bid, ask = o.bid or 0, o.ask or 0; mid = (bid + ask) / 2 if ask else np.nan
        spr = (ask - bid) / mid * 100 if mid and mid > 0 else np.nan; iv = (o.iv or 0) / 100
        _sm = 8 if cfg.get('rand') else ST_SPREAD_MAX
        ok = bool(spr == spr and spr <= _sm and iv > 0 and iv < hv and (cfg.get('rand') or entry_gate(tk, side, True)))
        why = 'taken' if ok else (f'spread > {_sm}%' if not (spr == spr and spr <= _sm) else ('IV >= HV' if not (iv > 0 and iv < hv) else gate_why(tk, side, True)))
        if not ok and spr == spr and spr <= _sm and iv > 0 and iv < hv and not cfg.get('rand') and gate_why(tk, side, True) not in (RUN_WHY, NOCHASE_WHY, 'no ATR'): gate_failed = True
        rec = dict(day=str(today), ticker=tk, side=side, chk=int(r.chk), kind=kind, symbol=o.symbol, exp=o.exp, strike=o.strike, delta=o.delta, bid=bid, ask=ask,
                   spread_pct=round(spr, 2) if spr == spr else None, iv=round(iv, 4), hv20=round(hv, 4), decision=why, spy_gap=None,
                   entry_px=round(mid + 0.25 * (ask - bid), 4) if mid == mid else None, entry_pt=dt.datetime.now(PT).strftime('%Y-%m-%d %H:%M PT'),
                   stock_entry=spot, atr10=a10, qqq_gap=None)
        rows.append(dict(rec, strategy=sid, bar_end=B.astimezone(PT).strftime('%H:%M'), lag_min=round(lag, 1), opp=round(float(r.opp), 1), retry=int(fresh)))
        print('ST', sid, tk, side, kind, o.symbol, f'bid {bid} ask {ask} spread {spr:.1f}% IV {iv:.2f} HV {hv:.2f} lag {lag:.0f}m ->', why, flush=True)
        if ok and not TEST_MODE:
            with POSLOCK: pos.append(dict(rec, status='open', st=True, control=bool(cfg.get('rand')), signal_end=B.astimezone(PT).strftime('%Y-%m-%d %H:%M'), vars=entry_vars([vn], mid, bid, ask)))
            got = True
    if rows: pd.DataFrame(rows).to_csv(ST_SIGS, mode='a', header=not os.path.exists(ST_SIGS), index=False)
    if got:
        st_timing_entry(B, sid, tk, rows, fresh)
        if ST_PENDING.pop(pk, None) is not None: pend_log(vn, tk, side, 'entered on re-check')
    elif gate_failed:                                                      # the signal itself is fine: only the 5-min confirm / VWAP is missing -> look again every 5 min
        it = ST_PENDING.get(pk)
        if it is None: ST_PENDING[pk] = dict(r=r, side=side, B=B, n=0, last=(_fb.hour, _fb.minute // 5)); pend_log(vn, tk, side, 'waiting', 0, gate_why(tk, side, True))
        elif fresh: it['n'] += 1; it['last'] = (_fb.hour, _fb.minute // 5); pend_log(vn, tk, side, 'still waiting', it['n'], gate_why(tk, side, True))
    else:
        if ST_PENDING.pop(pk, None) is not None: pend_log(vn, tk, side, 'dropped: ' + (rows[-1]['decision'] if rows else 'no contract'))
    save(); return got
# ---------- LIVE STREAM (owner 2026-12-18: 'no lag'): Schwab pushes every stock's 1-minute bars as they close (probe 2026-12-18: 300 symbols, median 3 s after the minute) -> 5-min bars are built here, no per-stock downloads ----------
ST_STREAM = True
ST_M1 = {}; ST_M1_LOCK = threading.Lock(); ST_SS = dict(on=False, msgs=0, bars=0, last=0.0, err='', logins=0, frm=None)
def st_stream_loop():
    """Background thread: connect, LOGIN, subscribe CHART_EQUITY for the whole S&P 500, keep ST_M1[ticker][minute start] = (o, h, l, c, v). Reconnects on any error until 10:30 PT. Read-only market data."""
    try:
        import requests as _rq
        from websockets.sync.client import connect as _ws_connect
        from tester import schwab as _sw
    except Exception as ex:
        ST_SS['err'] = f'stream unavailable: {type(ex).__name__} {str(ex)[:80]}'; print('ST stream', ST_SS['err'], flush=True); return
    ST_SS['syms'] = set(); syms = st_stream_symbols()
    while dt.datetime.now(PT).time() < dt.time(10, 30):
        try:
            tok = _sw.access_token(force=ST_SS['logins'] > 0)
            r = _rq.get('https://api.schwabapi.com/trader/v1/userPreference', headers={'Authorization': f'Bearer {tok}', 'Accept': 'application/json'}, timeout=30)
            if r.status_code != 200: raise RuntimeError(f'userPreference HTTP {r.status_code}')
            info = (r.json().get('streamerInfo') or [{}])[0]; ids = dict(SchwabClientCustomerId=info['schwabClientCustomerId'], SchwabClientCorrelId=info['schwabClientCorrelId'])
            with _ws_connect(info['streamerSocketUrl'], open_timeout=20, max_size=None) as ws:
                def send(service, command, params, rid): ws.send(json.dumps({'requests': [dict(service=service, requestid=str(rid), command=command, **ids, parameters=params)]}))
                send('ADMIN', 'LOGIN', {'Authorization': tok, 'SchwabClientChannel': info['schwabClientChannel'], 'SchwabClientFunctionId': info['schwabClientFunctionId']}, 1)
                subscribed = False; ST_SS['logins'] += 1
                while dt.datetime.now(PT).time() < dt.time(10, 30):
                    try: msg = ws.recv(timeout=10)
                    except TimeoutError:
                        if time.time() - ST_SS['last'] > 60: raise RuntimeError('no messages for 60 s')
                        continue
                    ST_SS['last'] = time.time(); js = json.loads(msg); ST_SS['msgs'] += 1
                    for rsp in js.get('response', []):
                        c = rsp.get('content', {})
                        if rsp.get('command') == 'LOGIN':
                            if c.get('code') != 0: raise RuntimeError(f"LOGIN code {c.get('code')} {str(c.get('msg'))[:60]}")
                            if not subscribed:
                                send('CHART_EQUITY', 'SUBS', {'keys': ','.join(syms), 'fields': '0,1,2,3,4,5,6,7,8'}, 2); subscribed = True; ST_SS['syms'] = set(syms)
                                n5 = pd.Timestamp.now(tz=ET).ceil('5min'); ST_SS['frm'] = n5 if ST_SS['frm'] is None else ST_SS['frm']      # full 5-min buckets only start here
                        elif rsp.get('command') in ('SUBS', 'ADD') and c.get('code') != 0: raise RuntimeError(f"subscribe refused: code {c.get('code')} {str(c.get('msg'))[:80]}")
                    for d in js.get('data', []):
                        if d.get('service') != 'CHART_EQUITY': continue
                        for row in d.get('content', []):
                            try: tk, ct = row.get('key'), row.get('7'); ts = pd.Timestamp(int(float(ct)), unit='ms', tz='UTC').tz_convert(ET); v = (float(row['2']), float(row['3']), float(row['4']), float(row['5']), float(row.get('6') or 0))
                            except Exception: continue
                            with ST_M1_LOCK: ST_M1.setdefault(tk, {})[ts] = v
                            ST_SS['bars'] += 1
                    ST_SS['on'] = True
        except Exception as ex:
            ST_SS['on'] = False; ST_SS['err'] = f'{type(ex).__name__}: {str(ex)[:100]}'; print('ST stream error, reconnecting in 5 s:', ST_SS['err'], flush=True); ST_SS['drops'] = ST_SS.get('drops', 0) + 1; time.sleep(5)
            if ST_SS['frm'] is not None: ST_SS['frm'] = None              # a gap is possible: only trust buckets after the next connection
    ST_SS['on'] = False
def st_last_bars():
    """{ticker: (last close, dollar volume)} from the newest 5-min bar archive file (paper-data/bars, written after each close); {} if there is none."""
    try:
        f = sorted(glob.glob(os.path.join(os.path.dirname(OUT.rstrip('/')), 'bars', 'm5_*.csv.gz')))[-1]
        d = pd.read_csv(f, usecols=['ticker', 'close', 'volume']); d['dv'] = d.close * d.volume
        return {t: (float(c), float(v)) for t, c, v in zip(d.groupby('ticker').close.last().index, d.groupby('ticker').close.last(), d.groupby('ticker').dv.sum())}
    except Exception: return {}
def st_stream_symbols():
    """Schwab allows 300 symbols on CHART_EQUITY. Order: (1) stocks that have shown a tradable option (the hand-picked ST_LIQUID list was chosen at a 5 % cap; the live cap is 9 %, see st_bad_set) + the research list, (2) priced $10-200 and not known to have wide spreads, (3) the rest not known to be wide, biggest dollar volume first, (4) known-wide last. First 300."""
    allx = [t for t in SP500 if '.' not in t]; bad = st_bad_set(); lb = st_last_bars()
    px = lambda t: lb.get(t, (None, 0))[0]
    g1 = [t for t in allx if t in ST_UNIVERSE]
    g2 = [t for t in allx if t not in ST_UNIVERSE and t not in bad and px(t) is not None and 10 <= px(t) <= 200]
    g3 = sorted([t for t in allx if t not in ST_UNIVERSE and t not in bad and t not in g2], key=lambda t: -lb.get(t, (0, 0))[1])
    g4 = [t for t in allx if t in bad and t not in ST_UNIVERSE]
    return (g1 + g2 + g3 + g4)[:300]
def st_ready(B):
    """True when nearly every stock that traded in minute B-2 has also delivered minute B-1 (the last minute of the 15-min bar), so the last 5-min candle is complete. Stocks with no trade that minute never block it."""
    try:
        m1, m2 = B - pd.Timedelta(minutes=1), B - pd.Timedelta(minutes=2)
        with ST_M1_LOCK: ks = [(tk, tk and (m1 in v, m2 in v)) for tk, v in ST_M1.items()]
        a = [x for tk, x in ks if x[1]]
        return (len(a) >= 20 and sum(1 for x in a if x[0]) / len(a) >= ST_READY_FRAC), (len(a), sum(1 for x in a if x[0]))
    except Exception: return False, (0, 0)
ST_READY_FRAC = 0.95; ST_WAIT_MIN_S = 5; ST_WAIT_MAX_S = 25
def st_stream_ok(): return bool(ST_STREAM and ST_SS['on'] and ST_SS['frm'] is not None and time.time() - ST_SS['last'] < 45)
def st_stream_bars(tk, B):
    """5-min bars (bucket start index, complete buckets before B) built from the stream's 1-min bars, only buckets from the first full one after the connection. Never downloads. None = the stream is down."""
    if not st_stream_ok(): return None
    with ST_M1_LOCK: m = dict(ST_M1.get(tk) or {})
    if not m: return pd.DataFrame(columns=['Open', 'High', 'Low', 'Close', 'Volume'])
    s = pd.DataFrame.from_dict(m, orient='index', columns=['Open', 'High', 'Low', 'Close', 'Volume']).sort_index()
    s = s[(s.index >= ST_SS['frm']) & (s.index < B)]; g = s.groupby(s.index.floor('5min'))
    return pd.DataFrame(dict(Open=g.Open.first(), High=g.High.max(), Low=g.Low.min(), Close=g.Close.last(), Volume=g.Volume.sum()))
def st_catchup():
    """History repair, not live trading: after each (re)connection, once the first full stream bucket has begun, download today's bars ONCE per streamed stock so the buckets before the stream joined are in ST_HIST (gap-free). Rounds meanwhile use what is there."""
    seen = None
    while dt.datetime.now(PT).time() < WIN_END:
        if not (ST_SS['on'] and ST_SS['frm'] is not None) or seen == ST_SS['frm'] or dt.datetime.now(ET) < ST_SS['frm'] + pd.Timedelta(seconds=20): time.sleep(5); continue
        seen = frm = ST_SS['frm']
        for tk in [t for t in st_stream_symbols() if t in ST_HIST]:
            if ST_SS['frm'] != frm: break
            d = st_hist(tk, 1)
            if d is not None and len(d): ST_HIST[tk] = pd.concat([ST_HIST[tk], d[d.index < frm]])[lambda x: ~x.index.duplicated(keep='last')].sort_index()
            time.sleep(ST_PAUSE)
def st_bad_set():
    """Stocks checked at least twice since the stream/scan began whose best contract spread never reached the cap: tried last, so the 20 tries per round go to tradable names first."""
    best, cnt = {}, {}
    try:
        for f in sorted(glob.glob(f'{OUT}/st_picks_*.csv'))[-5:]:
            d = pd.read_csv(f, usecols=['ticker', 'spread_pct'])
            for tk, v in zip(d.ticker, d.spread_pct):
                if v == v: best[tk] = min(best.get(tk, 1e9), float(v)); cnt[tk] = cnt.get(tk, 0) + 1
    except Exception: pass
    return {t for t, v in best.items() if v > ST_SPREAD_MAX and cnt[t] >= 2}
ST_PAR_WORKERS = 4
def st_rows_parallel(items, B):
    """st_row for every (ticker, 5-min bars) item, split over forked worker processes; results come back in the ORIGINAL order, so the panel is exactly what a one-by-one loop gives. Any problem -> the plain loop (same maths either way)."""
    def serial(its):
        out = []
        for tk, d5 in its:
            try: r, al = st_row(tk, d5, B); out.append((tk, r, al, None))
            except Exception as ex: out.append((tk, None, None, str(ex)[:80]))
        return out
    n = min(ST_PAR_WORKERS, os.cpu_count() or 1)
    if n <= 1 or len(items) < 40: return serial(items)
    try:
        import multiprocessing as mp
        ctx = mp.get_context('fork'); q = ctx.Queue(); chunks = [items[i::n] for i in range(n)]
        def work(i):
            try: q.put((i, serial(chunks[i])))
            except Exception as ex: q.put((i, None))
        procs = [ctx.Process(target=work, args=(i,), daemon=True) for i in range(n)]
        for p in procs: p.start()
        got = {}
        for _ in range(n):
            i, res = q.get(timeout=90)
            if res is None: raise RuntimeError('worker failed')
            got[i] = res
        for p in procs: p.join(timeout=5)
        by = {}
        for i in range(n):
            for k, x in enumerate(got[i]): by[i + k * n] = x                    # chunk i holds items i, i+n, i+2n ...
        return [by[j] for j in range(len(items))]
    except Exception as ex:
        print('ST parallel scoring failed, using the plain loop:', type(ex).__name__, str(ex)[:80], flush=True)
        try:
            for p in procs:
                if p.is_alive(): p.terminate()
        except Exception: pass
        return serial(items)
ST_T = {}                                                              # bar end (ns) -> stage times of that round, for st_timing_<day>.csv / st_entry_timing_<day>.csv (measurement only, never read by the trading logic)
def _iso(t): return t.strftime('%H:%M:%S.%f')[:-3] if t is not None else ''
def _call_stats():
    try:
        with _CALL_L:
            q, c = CALL_T['quote'], CALL_T['chain']; CALL_T['quote'], CALL_T['chain'] = [], []
        f = lambda L, fn: round(fn(L), 2) if L else None
        return dict(quote_calls=len(q), quote_avg_s=f(q, lambda L: sum(L) / len(L)), quote_max_s=f(q, max), chain_calls=len(c), chain_avg_s=f(c, lambda L: sum(L) / len(L)), chain_max_s=f(c, max))
    except Exception: return {}
def st_timing_round(B, B_pt, entered):
    try:
        T = ST_T.get(B.value)
        if not T: return
        end = dt.datetime.now(PT); rd = T.get('ready') or {}
        row = dict(day=str(today), bar=B_pt.strftime('%H:%M'), bar_close=_iso(B_pt), round_start=_iso(T['round_start']), waited_s=rd.get('waited_s'), minute_bars_have=rd.get('have'), minute_bars_of=rd.get('of'),
                   scored=_iso(T.get('scored')), score_s=round((T['scored'] - T['round_start']).total_seconds(), 2) if T.get('scored') else None, prefetch_s=round(T.get('prefetch_s', 0), 2), option_checks=T.get('tries', 0), entries=entered,
                   round_end=_iso(end), bar_close_to_scored_s=round((T['scored'] - B_pt).total_seconds(), 2) if T.get('scored') else None, bar_close_to_round_end_s=round((end - B_pt).total_seconds(), 2))
        f = f'{OUT}/st_timing_{today}.csv'; pd.DataFrame([row]).to_csv(f, mode='a', header=not os.path.exists(f), index=False)
        f2 = f'{OUT}/st_calls_{today}.csv'; pd.DataFrame([dict(day=str(today), bar=B_pt.strftime('%H:%M'), prefetch_s=row['prefetch_s'], **_call_stats())]).to_csv(f2, mode='a', header=not os.path.exists(f2), index=False)
    except Exception: pass
def st_timing_entry(B, sid, tk, rows, fresh):
    try:
        T = ST_T.get(B.value) or {}; now = dt.datetime.now(PT); B_pt = B.tz_convert(PT).to_pydatetime()
        for r in rows:
            if r.get('decision') != 'taken': continue
            row = dict(day=str(today), bar=B_pt.strftime('%H:%M'), strategy=sid, ticker=tk, kind=r.get('kind'), symbol=r.get('symbol'), recheck=int(bool(fresh)), bar_close=_iso(B_pt), round_start=_iso(T.get('round_start')), scored=_iso(T.get('scored')),
                       paper_entry=_iso(now), bar_close_to_paper_entry_s=round((now - B_pt).total_seconds(), 2), scored_to_paper_entry_s=round((now - T['scored']).total_seconds(), 2) if T.get('scored') else None)
            f = f'{OUT}/st_entry_timing_{today}.csv'; pd.DataFrame([row]).to_csv(f, mode='a', header=not os.path.exists(f), index=False)
    except Exception: pass
def st_prefetch(items, B):
    """items: (ticker, side, close). Look up quote + contracts for the strongest not-yet-cached candidates several at a time (read-only), so the one-by-one entry checks that follow hit the cache."""
    todo = [(tk, side, close) for tk, side, close in items if (tk, side, B.value, None) not in ST_CACHE][:12]
    if len(todo) < 2: return
    def one(a):
        tk, side, close = a
        try:
            q = (q_quotes([tk]).get(tk) or {}).get('quote', {}); sp = float(q.get('lastPrice') or q.get('mark') or close)
            ST_CACHE[(tk, side, B.value, None)] = (sp, list(pick_contracts_tight(tk, side, sp, today)))
        except Exception: pass
    from concurrent.futures import ThreadPoolExecutor
    _t = time.time()
    with ThreadPoolExecutor(ST_PREFETCH_WORKERS) as ex: list(ex.map(one, todo))
    try: ST_T[B.value]['prefetch_s'] = ST_T[B.value].get('prefetch_s', 0) + time.time() - _t
    except Exception: pass
def st_day_gaps():
    """(SPY gap %, QQQ gap %) for today, looked up once per day for the twins' day filters (NaN if unavailable: the ...g filters then sit out, the others enter)."""
    if 'gaps' not in ST_DAY:
        try: ST_DAY['gaps'] = (spy_gap(), spy_gap('QQQ'))
        except Exception: ST_DAY['gaps'] = (float('nan'), float('nan'))
    return ST_DAY['gaps']
def st_round(B, B_pt):
    """One 15-min round: refresh every stock's bars, build the panel for the bar that closed at B, pick signals, try the options."""
    t0 = time.time(); c0 = ST_STATS['calls']; rows, ctx, nobar, fail = [], {}, 0, 0
    n_str = n_rest = 0; ST_T[B.value] = dict(round_start=dt.datetime.now(PT), ready=dict(ST_SS.get('ready') or {}), prefetch_s=0.0, tries=0)
    if not st_stream_ok():
        st_log(bar=B_pt.strftime('%H:%M'), stocks=len(ST_HIST), rows=0, error='live stream is down: no scan this round (no downloads); reconnecting: ' + str(ST_SS['err'])[:80]); return
    items = []
    for tk in list(ST_HIST):
        if tk not in ST_SS['syms']: continue                                  # not in the 300 streamed stocks
        new = st_stream_bars(tk, B)
        if new is None: st_log(bar=B_pt.strftime('%H:%M'), error='live stream dropped during the round'); return
        n_str += 1
        if len(new): ST_HIST[tk] = pd.concat([ST_HIST[tk], new])[lambda x: ~x.index.duplicated(keep='last')].sort_index()
        d5 = ST_HIST[tk]; last3 = d5[(d5.index >= B - pd.Timedelta(minutes=15)) & (d5.index < B)]
        if len(last3) < 3: nobar += 1; continue                                # the 5-min bars of the signal bar are not all there yet
        items.append((tk, d5))
    for tk, r, al, err in st_rows_parallel(items, B):
        if err: fail += 1; continue
        ctx[tk] = al
        if r is not None: rows.append(r)
    fetched = time.time() - t0; ST_T[B.value]['scored'] = dt.datetime.now(PT)
    try: pd.DataFrame([dict(pt=dt.datetime.now(PT).strftime('%H:%M:%S'), bar=B_pt.strftime('%H:%M'), stream_on=ST_SS['on'], stocks_from_stream=n_str, stocks_downloaded=n_rest, msgs=ST_SS['msgs'], bars=ST_SS['bars'], last_msg_age_s=round(time.time() - ST_SS['last']), err=ST_SS['err'], waited_s=ST_SS.get('ready', {}).get('waited_s'), minute_bars_have=ST_SS.get('ready', {}).get('have'), minute_bars_of=ST_SS.get('ready', {}).get('of'))]).to_csv(f'{OUT}/st_stream_{today}.csv', mode='a', header=not os.path.exists(f'{OUT}/st_stream_{today}.csv'), index=False)
    except Exception: pass
    if not rows: st_log(bar=B_pt.strftime('%H:%M'), stocks=len(ST_HIST), rows=0, nobar=nobar, failed=fail, seconds=round(fetched), calls=ST_STATS['calls'] - c0, bad=ST_STATS['bad']); return
    panel = pd.concat(rows, ignore_index=True); panel = panel[panel["atr"].notna() & panel["sma20"].notna()].copy()
    panel = st_score_panel(panel, pd.Series(ctx).rank(pct=True))
    win = panel.mins.between(600, 780) & (panel.gap_atr <= 1.0)
    lag = (dt.datetime.now(PT) - B_pt).total_seconds() / 60; out = dict(bar=B_pt.strftime('%H:%M'), stocks=len(ST_HIST), rows=len(panel), nobar=nobar, failed=fail, seconds=round(fetched), calls=ST_STATS['calls'] - c0, bad=ST_STATS['bad'], lag_min=round(lag, 1))
    for vn, cfg in VARIANTS.items():
        if not cfg.get('st'): continue
        if cfg.get('retired'): out[vn.split(' ')[0]] = 'retired: no entries'; continue
        if cfg.get('twin') and not day_ok(cfg, *st_day_gaps()): out[vn.split(' ')[0]] = 'day filter: sits out today'; continue          # twins keep their original set's SPY / QQQ day filter
        sid = vn.split(' ')[0]; held = {p['ticker'] for p in pos if p['day'] == str(today) and vn in p.get('vars', {})}; tries = ST_DAY.setdefault(sid, {})
        if cfg.get('rand'):
            if B_pt.time() != dt.time(7, 0) or ST_DAY.get('ctrl_done') or held: out[sid] = 'control: first bar only'; continue
            ST_DAY['ctrl_done'] = True; ids = sorted(panel[win].ticker); order = np.random.default_rng(zlib.crc32(f'{today}'.encode())).permutation(len(ids))
            cand = panel[win].set_index('ticker').loc[[ids[i] for i in order]].reset_index()
        else:
            cand = panel[win & panel.mins.between(*ST_WINDOWS.get(cfg['strat'], (0, 10 ** 6))) & ST_MASKS[cfg['strat']](panel)].sort_values(['opp', 'ticker'], ascending=[False, True])
            _bad = st_bad_set(); cand = cand.assign(_b=cand.ticker.isin(_bad)).sort_values(['_b', 'opp', 'ticker'], ascending=[True, False, True], kind='stable').drop(columns='_b')
        out[sid + '_signals'] = len(cand)
        if NO_ENTRY_TODAY: out[sid] = 'Friday: signals logged, no entries (weekend theta)'; continue
        if lag > ST_MAX_LAG: out[sid] = f'too late ({lag:.0f} min after the bar): signals logged, no entries'; print('ST', sid, 'signals', list(cand.ticker)[:10], '-> too late', flush=True); continue
        try: st_prefetch([(r.ticker, ('CALL' if r.rib_1h == 'lime' else 'PUT') if cfg.get('rand') else ('CALL' if r.dir == 1 else 'PUT'), r.close) for r in cand.head(cfg.get('tries', ST_TRY_PER_ROUND)).itertuples() if r.ticker not in held and tries.get(r.ticker, 0) < 3], B)
        except Exception: pass
        n = 0
        for r in cand.itertuples():
            if len(held) >= cfg.get('max_day', ST_MAX_PER_DAY) or n >= cfg.get('tries', ST_TRY_PER_ROUND): break
            if (dt.datetime.now(PT) - B_pt).total_seconds() / 60 > ST_TRY_STOP_LAG: out[sid + '_note'] = 'stopped trying: round older than %d min' % ST_TRY_STOP_LAG; break
            if r.ticker in held or tries.get(r.ticker, 0) >= 3: continue
            tries[r.ticker] = tries.get(r.ticker, 0) + 1; n += 1
            if st_try(vn, r, ('CALL' if r.rib_1h == 'lime' else 'PUT') if cfg.get('rand') else ('CALL' if r.dir == 1 else 'PUT'), B, lag): held.add(r.ticker)
        out[sid + '_entered_today'] = len(held)
    st_log(**out); st_timing_round(B, B_pt, sum(v for k, v in out.items() if k.endswith('_entered_today') and isinstance(v, int)))
def st_rest_loader():
    """The rest of the S&P 500 (the priority universe is already in): download each stock's history once; with the stream there is no per-round download, so all 500 are scanned. Joins ST_HIST as each one lands."""
    while not ST_SS['syms'] and dt.datetime.now(PT).time() < WIN_END: time.sleep(2)
    for tk in [t for t in st_stream_symbols() if t not in ST_UNIVERSE and t not in ST_HIST]:
        if dt.datetime.now(PT).time() >= WIN_END: return
        d = st_hist(tk, 75)
        if d is not None and len(d) >= 2000: ST_HIST[tk] = d
        time.sleep(ST_PAUSE)
    st_log(bar='preload-rest', stocks=len(ST_HIST), rows=0, nobar=0, failed=0, seconds=0, calls=ST_STATS['calls'], bad=ST_STATS['bad'])
def st_worker():
    try:
        if not ST_ENABLED or TEST_MODE: return
        t0 = time.time(); todo = [t for t in SP500 if '.' not in t and t in ST_UNIVERSE]; bad = 0
        if ST_STREAM: threading.Thread(target=st_stream_loop, daemon=True).start()
        for tk in todo:
            if dt.datetime.now(PT).time() >= WIN_END: return
            d = st_hist(tk, 75)
            if d is not None and len(d) >= 2000: ST_HIST[tk] = d
            else: bad += 1
            time.sleep(ST_PAUSE)
        st_log(bar='preload', stocks=len(ST_HIST), rows=0, nobar=0, failed=bad, seconds=round(time.time() - t0), calls=ST_STATS['calls'], bad=ST_STATS['bad'])
        if ST_STREAM: threading.Thread(target=st_rest_loader, daemon=True).start()
        if ST_STREAM: threading.Thread(target=st_catchup, daemon=True).start()
        for k in range(13):
            B_pt = dt.datetime.combine(today, dt.time(7, 0), PT) + dt.timedelta(minutes=15 * k); B = pd.Timestamp(B_pt).tz_convert(ET)
            while dt.datetime.now(PT) < B_pt + dt.timedelta(seconds=ST_WAIT_MIN_S): time.sleep(0.5)
            _rd = (False, (0, 0))
            while dt.datetime.now(PT) < B_pt + dt.timedelta(seconds=ST_WAIT_MAX_S):          # stream up: start as soon as the last minute is in; stream down: the round will log it and skip
                _rd = st_ready(B)
                if _rd[0] or not st_stream_ok(): break
                time.sleep(0.5)
            ST_SS['ready'] = dict(waited_s=round((dt.datetime.now(PT) - B_pt).total_seconds(), 1), have=_rd[1][1], of=_rd[1][0])
            if (dt.datetime.now(PT) - B_pt).total_seconds() > 60 * (ST_MAX_LAG - 2): st_log(bar=B_pt.strftime('%H:%M'), skipped='started too late for this bar'); continue
            try: st_round(B, B_pt)
            except Exception as ex: st_log(bar=B_pt.strftime('%H:%M'), error=f'{type(ex).__name__}: {str(ex)[:150]}')
    except Exception as ex:
        print('ST worker stopped:', type(ex).__name__, str(ex)[:200], flush=True)
def st_pending_worker():
    """Every 5-min bar close (+20 s) until the entry cutoff: re-check the signals that only lacked the 5-min confirm / VWAP gate. Cheap: one bars call per waiting stock; chains and quotes only once it passes."""
    try:
        if not ST_ENABLED or TEST_MODE or NO_ENTRY_TODAY: return
        last = None
        while True:
            now = dt.datetime.now(PT)
            if now.time() >= WIN_END: return
            bucket = (now.hour, now.minute // 5)
            if bucket != last and now.second >= 20:
                last = bucket
                for pk, it in list(ST_PENDING.items()):
                    if it.get('last') == bucket: continue                      # already looked at in this 5-min bar
                    vn, tk = pk; cfg = VARIANTS.get(vn) or {}; B = it['B']; age = (now - B.astimezone(PT)).total_seconds() / 60
                    if cfg.get('retired') or age > ST_PEND_MIN or it['n'] >= ST_PEND_TRIES:
                        ST_PENDING.pop(pk, None); pend_log(vn, tk, it['side'], 'expired', it['n']); continue
                    with POSLOCK: nheld = len({p['ticker'] for p in pos if p['day'] == str(today) and vn in p.get('vars', {})})
                    if nheld >= cfg.get('max_day', ST_MAX_PER_DAY): ST_PENDING.pop(pk, None); pend_log(vn, tk, it['side'], 'dropped: daily limit'); continue
                    try: st_try(vn, it['r'], it['side'], B, age, fresh=True)
                    except Exception as ex: pend_log(vn, tk, it['side'], 'error', it['n'], f'{type(ex).__name__}: {str(ex)[:100]}')
            time.sleep(5)
    except Exception as ex:
        print('ST pending worker stopped:', type(ex).__name__, str(ex)[:200], flush=True)
# RETIRED RULE SETS (added 2026-12-14, user: 'retire clear losers, but slowly'): dash/selector.py writes retired.json (sticky) for rule sets that, after >= 20 days and >= 100 trades, are negative AND
#   below the random control (adjusted p < 0.10). They stop opening NEW positions; positions they already hold are still managed and closed. P0 and the controls are never retired.
RETIRED = {}
try: RETIRED = json.load(open(f'{OUT}/retired.json')).get('retired', {}) or {}
except Exception: RETIRED = {}
for _vn, _cfg in VARIANTS.items():
    if _vn.split(' ')[0] in RETIRED and not _cfg.get('rand'): _cfg['retired'] = True
if RETIRED: print('RETIRED rule sets (no new entries):', sorted(RETIRED), flush=True)
# ASK-ONLY SETS RETIRED (owner, 2026-12-22: 'yes' to retiring the 'm' sets after the paper comparison of 2026-12-22: selling only at the ask was worse than the plain twin in 29 of 32 pairs, median -9.6 pt
#   per trade). Every rule set with sell_at_ask (P10, P10c1-c3, P1m-P7m and their g / w / f twins, the STP...m twins) stops opening NEW positions; positions it already holds are still managed and closed. Sticky in code.
MANUAL_RETIRED = sorted(k.split(' ')[0] for k, v in VARIANTS.items() if v.get('sell_at_ask') and not v.get('rand'))
for _vn, _cfg in VARIANTS.items():
    if _cfg.get('sell_at_ask') and not _cfg.get('rand'): _cfg['retired'] = True
print('RETIRED by the owner 2026-12-22 (sell only at the ask; no new entries):', MANUAL_RETIRED, flush=True)
# PAIRED RETIREMENT (owner, 2026-12-22: 'yes' to faster retiring; LEDGER 'Registration 2026-12-22 (b)'; reference copy research/scripts/paired_retire.py): a set that changes ONE parameter of P0 is compared with
#   its sibling keeping P0's parameter under the same suffix (P<k><suffix> vs P0<suffix>, k = 1-5 and 7-11; P12a/b/c vs P2f; STP<k><suffix> vs STP0<suffix>). Retired (no NEW entries) when, on >= 10 days with
#   filled trades in both, its daily mean ret_pct is below the sibling's on >= 70 % of the days AND a one-sided sign-flip test of the daily differences gives p < 0.01. Sticky (paired_retired.json).
#   P0 sets, controls and ST_* sets are never retired by it. Any failure here retires nothing.
import re, itertools
def _pr_partner(tok, toks):
    m = re.match(r'^(STP|P)(\d+)([a-z0-9]*)$', tok)
    if not m: return None
    pre, k, suf = m.groups()
    if pre == 'P' and k == '12' and suf in ('a', 'b', 'c'): return 'P2f' if 'P2f' in toks else None
    if k in ('0', '6', '12'): return None
    c = f'{pre}0{suf}'; return c if c in toks else None
def _pr_p(d):
    d = np.asarray(d, float); n = len(d); obs = d.mean()
    if n <= 16: sums = np.array([np.mean(d * np.array(sg)) for sg in itertools.product((1, -1), repeat=n)])
    else: sums = (d * np.random.default_rng(0).choice((1, -1), size=(20000, n))).mean(1)
    return float((sums <= obs + 1e-12).mean())
PAIRED_RETIRED = []
try:
    _PRJ = f'{OUT}/paired_retired.json'
    try: PAIRED_RETIRED = list(json.load(open(_PRJ)).get('retired', []))
    except Exception: PAIRED_RETIRED = []
    if os.path.exists(TRADES):
        _t = pd.read_csv(TRADES); _t = _t[_t.ret_pct.notna()]; _t['rs'] = _t.variant.astype(str).str.split(' ').str[0]
        _dm = _t.groupby(['rs', 'day']).ret_pct.mean(); _have = set(_dm.index.get_level_values(0)); _toks = {k.split(' ')[0] for k in VARIANTS}; _rep = []
        for _x in sorted(_toks):
            _y = _pr_partner(_x, _toks)
            if _y is None or _x not in _have or _y not in _have: continue
            _a, _b = _dm.loc[_x], _dm.loc[_y]; _c = _a.index.intersection(_b.index)
            if len(_c) < 10: continue
            _d = (_a.loc[_c] - _b.loc[_c]).values; _pv = _pr_p(_d); _sh = float((_d < 0).mean())
            _rep.append(dict(set=_x, sibling=_y, days=len(_c), mean_diff=round(float(_d.mean()), 3), share_worse=round(_sh, 3), p=round(_pv, 4)))
            if _sh >= 0.70 and _pv < 0.01 and _x not in PAIRED_RETIRED: PAIRED_RETIRED.append(_x)
        json.dump(dict(rule='paired retirement, owner 2026-12-22', as_of=str(today), retired=sorted(PAIRED_RETIRED), last_check=_rep), open(_PRJ, 'w'), indent=1)
    for _vn, _cfg in VARIANTS.items():
        if _vn.split(' ')[0] in PAIRED_RETIRED and not _cfg.get('rand'): _cfg['retired'] = True
    print('RETIRED by the paired rule (worse than the P0 sibling, sticky):', sorted(PAIRED_RETIRED), flush=True)
except Exception as _ex:
    print('paired retirement check failed (nothing retired by it):', type(_ex).__name__, str(_ex)[:160], flush=True)
# AUTO-ADOPTED CHANGES (owner, 2026-12-23: "i'd like it to be automatic, i would just like to be informed/updated that the action took place"; LEDGER 'Registration 2026-12-23 (b)').
#   Written ONLY by the daily Alpaca review run (research/scripts/auto_change_check.py must pass before it pushes). Each entry changes run-time settings of named
#   Alpaca-feeding rule sets, or retires one; it takes effect at the next session. Allowed keys: cat (option stop %), stop ('vwap' / 'none'), vbuf (VWAP buffer %),
#   lock (profit lock, fraction), hold, gapskip, daywin, daylimit, max_day, tries, retired. Never controls (rand). Any failure here changes nothing.
AUTO_CHANGES = [
    # {'id': 'A1', 'adopted': 'YYYY-MM-DD', 'sets': ['ST1'], 'set': {'lock': 0.10}, 'why': 'one line + ledger reference'},   (plain literals only)
    {'id': 'A1', 'adopted': '2026-12-31', 'sets': ['ST1'], 'set': {'retired': True}, 'why': 'retire ST1: 36 paper trades, 11 days, mean -5.6 %, day-clustered 95 % interval [-9.2, -1.6]; its 4 real Alpaca trades all lost (-595 $). LEDGER Run 2026-12-31'},
]
AUTO_KEYS = {'cat', 'stop', 'vbuf', 'lock', 'hold', 'gapskip', 'daywin', 'daylimit', 'max_day', 'tries', 'retired'}
try:
    _applied = []
    for _ch in AUTO_CHANGES:
        _kv = {k: v for k, v in _ch.get('set', {}).items() if k in AUTO_KEYS}
        for _vn, _cfg in VARIANTS.items():
            if _vn.split(' ')[0] in _ch.get('sets', []) and not _cfg.get('rand'):
                _cfg.update(_kv); _applied.append((_ch.get('id'), _vn.split(' ')[0]))
    if AUTO_CHANGES: print('AUTO-ADOPTED changes applied:', _applied, flush=True)
except Exception as _ex:
    print('auto-adopted changes failed (no change applied):', type(_ex).__name__, str(_ex)[:160], flush=True)
ST_THREAD = threading.Thread(target=st_worker, daemon=True) if (ST_ENABLED and not TEST_MODE) else None
if ST_THREAD is not None: ST_THREAD.start()
ST_PEND_THREAD = threading.Thread(target=st_pending_worker, daemon=True) if (ST_ENABLED and not TEST_MODE) else None
if ST_PEND_THREAD is not None: ST_PEND_THREAD.start()

# ---------- main loop: every 5 minutes from the open (06:30 PT) to 13:05 PT; picks at 07:00 PT ----------
QLOG = f'{OUT}/quotes_{today}.csv'; DONE_SCANS = set(); FAST_DONE = set()
while True:
    now = dt.datetime.now(PT)
    if now.time() >= dt.time(13, 5): break
    if not os.path.exists(PICKS) and now.time() >= dt.time(7, 0, 40):
        do_picks(); continue
    if now.time() >= dt.time(6, 35): check(now); shadow_quotes(now)
    auth_watch()
    if dt.time(6, 45) <= now.time() <= (dt.time(10, 21) if not EARLY_CLOSE_TODAY else WIN_END) and now.strftime('%H:%M') not in FAST_DONE:
        FAST_DONE.add(now.strftime('%H:%M')); fast_scan(now); mtf_scan(now)
    if dt.time(7, 15) <= now.time() <= (dt.time(10, 21) if not EARLY_CLOSE_TODAY else WIN_END) and now.minute % 15 == 0 and now.strftime('%H:%M') not in DONE_SCANS and os.path.exists(PICKS):
        DONE_SCANS.add(now.strftime('%H:%M')); late_scan(now)
    if os.path.exists(PICKS) and now.time() > dt.time(10, 26) and not any(p['status'] == 'open' for p in pos) and not (any(p['day'] == str(today) for p in pos) and now.time() <= (dt.datetime.combine(today, FLAT_T) + dt.timedelta(minutes=5)).time()) and not (ST_THREAD is not None and ST_THREAD.is_alive()) and not (ST_PEND_THREAD is not None and ST_PEND_THREAD.is_alive()): break
    nxt = (now + dt.timedelta(minutes=5 - now.minute % 5)).replace(second=25, microsecond=0)
    if not os.path.exists(PICKS) and nxt.time() > dt.time(7, 0, 40) and now.time() < dt.time(7, 0, 40): nxt = dt.datetime.combine(today, dt.time(7, 0, 40), PT)
    sleep_until(nxt)
print('session done | open positions:', sum(p['status'] == 'open' for p in pos), '| trades file:', TRADES)
