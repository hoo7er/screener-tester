# Colab cell: OPTIONS-MARKET LOGGER (read-only, places NO orders) -> Drive screener_results/options_flow/flow_YYYY-MM-DD.csv.gz
# Why: options flow / open interest / IV skew / dealer gamma were never testable on history (no free history). This logs them every trading day
# so the pre-registered forward test F1-F4 (LEDGER.md, 2026-11-30) can run once >= 60 days exist.
# Run it in the SAME notebook as your Schwab login, AFTER the login cell, once per trading day. If started before 13:05 PT (e.g. 'Run all' in the morning,
# after the paper trader) it waits until 13:06 PT and then logs; any time until 23:59 PT also works.
# Takes ~2-4 minutes (51 symbols). Running it twice on one day just overwrites that day's file.
import os, time, datetime as dt
import pandas as pd
from zoneinfo import ZoneInfo
from google.colab import drive
if not os.path.ismount('/content/drive'): drive.mount('/content/drive')
OUT = '/content/drive/MyDrive/screener_results/options_flow'; os.makedirs(OUT, exist_ok=True)
PT = ZoneInfo('America/Los_Angeles')
SYMBOLS = ['NVDA', 'SPCX', 'AMZN', 'INTC', 'GOOG', 'MRNA', 'PLTR', 'ORCL', 'MRVL', 'BE', 'MSTR', 'CRM', 'CRWV', 'NBIS', 'LRCX', 'NFLX',
           'XOM', 'CRWD', 'QCOM', 'CSCO', 'COHR', 'KLAC', 'HOOD', 'NOW', 'ACN', 'MCD', 'MRK', 'ABBV', 'BA', 'SHOP', 'ANET', 'IBM', 'VRT',
           'NKE', 'UBER', 'COIN', 'BKNG', 'RKLB', 'C', 'ADBE', 'SMCI', 'GLW', 'MS', 'TJX', 'NXPI', 'APH', 'ARM', 'GILD', 'HPE', 'SPY', 'QQQ']
DTE_MIN, DTE_MAX, STRIKES = 3, 60, 30          # expirations 3-60 days out, 30 strikes around the money per expiration

# ---------- Schwab client (schwab-py or schwabdev), reused from your login cell ----------
SCHWAB_CLIENT = None   # set to your client variable's name if it is not found automatically, e.g. 'client'
def _is_client(v):
    return 'schwab' in (type(v).__module__ or '').lower() and (hasattr(v, 'get_quotes') or hasattr(v, 'quotes'))
cl = globals().get(SCHWAB_CLIENT) if SCHWAB_CLIENT else next((v for v in list(globals().values()) if _is_client(v)), None)
if cl is None: raise SystemExit('No logged-in Schwab client found. Run your Schwab login cell first, then this cell.')
LIB = 'schwab-py' if hasattr(cl, 'get_quotes') else 'schwabdev'

now = dt.datetime.now(PT); today = now.date()
if today.weekday() >= 5: raise SystemExit('weekend -- nothing to log')
if now.time() < dt.time(13, 5):                 # started early (e.g. 'Run all' in the morning): wait for the close instead of stopping
    wake = dt.datetime.combine(today, dt.time(13, 6), PT)
    print(f'waiting until 13:06 PT for the day\'s option volume to be complete (~{(wake - now).total_seconds() / 3600:.1f} h); keep this tab open', flush=True)
    time.sleep(max(0, (wake - dt.datetime.now(PT)).total_seconds())); now = dt.datetime.now(PT)
d0, d1 = today + dt.timedelta(days=DTE_MIN), today + dt.timedelta(days=DTE_MAX)

def chain(sym):
    for attempt in range(3):
        try:
            if LIB == 'schwab-py':
                return cl.get_option_chain(sym, contract_type=cl.Options.ContractType.ALL, strike_count=STRIKES, from_date=d0, to_date=d1).json()
            return cl.option_chains(sym, contractType='ALL', strikeCount=STRIKES, fromDate=d0.isoformat(), toDate=d1.isoformat()).json()
        except Exception as ex:
            print('chain error', sym, str(ex)[:80]); time.sleep(2 + 3 * attempt)
    return {}

rows, missing = [], []
for i, sym in enumerate(SYMBOLS):
    js = chain(sym); und = js.get('underlyingPrice') or (js.get('underlying') or {}).get('last'); n0 = len(rows)
    for side, key in (('CALL', 'callExpDateMap'), ('PUT', 'putExpDateMap')):
        for ek, strikes in (js.get(key) or {}).items():
            for k, lst in strikes.items():
                for o in lst:
                    rows.append(dict(day=str(today), ticker=sym, side=side, exp=ek.split(':')[0], dte=o.get('daysToExpiration'), strike=float(k),
                                     symbol=o.get('symbol'), underlying=und, bid=o.get('bid'), ask=o.get('ask'), last=o.get('last'), mark=o.get('mark'),
                                     volume=o.get('totalVolume'), oi=o.get('openInterest'), iv=o.get('volatility'), delta=o.get('delta'), gamma=o.get('gamma'),
                                     theta=o.get('theta'), vega=o.get('vega'), quote_time=o.get('quoteTimeInLong'), trade_time=o.get('tradeTimeInLong')))
    if len(rows) == n0: missing.append(sym)
    if i % 10 == 9: print(f'{i + 1}/{len(SYMBOLS)} symbols, {len(rows)} contracts', flush=True)
    time.sleep(0.4)                              # stay well under Schwab's request limit
df = pd.DataFrame(rows); f = f'{OUT}/flow_{today}.csv.gz'; df.to_csv(f, index=False)
print(f'saved {len(df)} contracts for {df.ticker.nunique() if len(df) else 0} symbols -> {f}', '| missing:', missing or 'none')
