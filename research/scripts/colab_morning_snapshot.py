# Colab cell: PRE-MARKET SNAPSHOT from Schwab -> Drive screener_results/morning/morning_YYYY-MM-DD.json (+ .csv)
# Run it in the SAME notebook as your Schwab quote logger, AFTER your Schwab login cell (it reuses that logged-in client).
# Start it any time before 06:00 AM PT on a trading day and leave the tab open: it saves a snapshot at 06:00, 06:10 and 06:20 AM PT, then stops.
# The 06:17 PT morning report reads the newest snapshot. Nothing here prints or saves any key or token.
import os, json, time, datetime as dt
import pandas as pd
from zoneinfo import ZoneInfo
from google.colab import drive
if not os.path.ismount('/content/drive'): drive.mount('/content/drive')
OUT = '/content/drive/MyDrive/screener_results/morning'; os.makedirs(OUT, exist_ok=True)
PT, ET = ZoneInfo('America/Los_Angeles'), ZoneInfo('America/New_York')

# reuse the Schwab client your login cell created. Works with schwab-py (client.get_quotes) and schwabdev (client.quotes).
# If it still cannot find it, put the NAME of your client variable here, e.g. SCHWAB_CLIENT = 'client'
SCHWAB_CLIENT = None
def _is_client(v):
    m = type(v).__module__ or ''
    return ('schwab' in m.lower()) and (hasattr(v, 'get_quotes') or hasattr(v, 'quotes'))
cl = globals().get(SCHWAB_CLIENT) if SCHWAB_CLIENT else next((v for v in list(globals().values()) if _is_client(v)), None)
if cl is None:
    near = [k for k, v in list(globals().items()) if not k.startswith('_') and 'schwab' in (type(v).__module__ or '').lower()]
    raise SystemExit('No logged-in Schwab client found in this notebook session. Run your Schwab login cell first, then this cell. '
                     f'Schwab-related variables seen: {near or "none"} -- if your client has another name, set SCHWAB_CLIENT above.')
LIB = 'schwab-py' if hasattr(cl, 'get_quotes') else 'schwabdev'
print('using Schwab client from', type(cl).__module__, '(', LIB, ')')
def get_quotes(syms):
    return cl.get_quotes(syms).json() if LIB == 'schwab-py' else cl.quotes(syms).json()
def five_min(sym, start):
    if LIB == 'schwab-py':
        return cl.get_price_history_every_five_minutes(sym, start_datetime=start, need_extended_hours_data=True).json().get('candles', [])
    return cl.price_history(sym, periodType='day', period=1, frequencyType='minute', frequency=5, needExtendedHoursData=True).json().get('candles', [])
def daily(sym):
    if LIB == 'schwab-py':
        return cl.get_price_history_every_day(sym, start_datetime=dt.datetime.now(ET) - dt.timedelta(days=50)).json().get('candles', [])
    return cl.price_history(sym, periodType='month', period=2, frequencyType='daily', frequency=1).json().get('candles', [])

TICKERS = ['NVDA', 'SPCX', 'AMZN', 'INTC', 'GOOG', 'MRNA', 'PLTR', 'ORCL', 'MRVL', 'BE', 'MSTR', 'CRM', 'CRWV', 'NBIS', 'LRCX', 'NFLX',
           'XOM', 'CRWD', 'QCOM', 'CSCO', 'COHR', 'KLAC', 'HOOD', 'NOW', 'ACN', 'MCD', 'MRK', 'ABBV', 'BA', 'SHOP', 'ANET', 'IBM', 'VRT',
           'NKE', 'UBER', 'COIN', 'BKNG', 'RKLB', 'C', 'ADBE', 'SMCI', 'GLW', 'MS', 'TJX', 'NXPI', 'APH', 'ARM', 'GILD', 'HPE']
INDEX = ['SPY', 'QQQ', 'IWM', '$VIX', '$VIX9D', '$VVIX']

def snapshot():
    now = dt.datetime.now(PT); day = now.strftime('%Y-%m-%d')
    rows = []
    for i in range(0, len(INDEX + TICKERS), 40):
        syms = (INDEX + TICKERS)[i:i + 40]
        try:
            js = get_quotes(syms)
        except Exception as ex:
            print('quote error', str(ex)[:80]); continue
        for s, q in js.items():
            if not isinstance(q, dict): continue
            r = {'symbol': s}
            for blk in ('quote', 'extended', 'regular', 'fundamental'):
                for k, v in (q.get(blk) or {}).items():
                    if isinstance(v, (int, float, str, bool)) or v is None: r[f'{blk}.{k}'] = v
            rows.append(r)
    # SPY / QQQ 5-min bars incl. pre-market (from 04:00 ET today) and 30 daily closes for the trend
    bars = {}
    start = dt.datetime.now(ET).replace(hour=4, minute=0, second=0, microsecond=0)
    for s in ('SPY', 'QQQ'):
        try:
            c5 = five_min(s, start); cd = daily(s)
            bars[s] = {'pre5': c5[-60:], 'daily': cd[-30:]}
        except Exception as ex:
            print('history error', s, str(ex)[:80])
    snap = {'saved_pt': now.strftime('%Y-%m-%d %H:%M:%S PT'), 'quotes': rows, 'bars': bars}
    path = f'{OUT}/morning_{day}.json'
    old = json.load(open(path)) if os.path.exists(path) else {'snapshots': []}
    old['snapshots'].append(snap); json.dump(old, open(path, 'w'))
    pd.DataFrame(rows).assign(saved_pt=snap['saved_pt']).to_csv(f'{OUT}/morning_{day}.csv', index=False)
    print('saved', snap['saved_pt'], len(rows), 'quotes ->', path, flush=True)

taken = 0
for hh, mm in [(6, 0), (6, 10), (6, 20)]:
    target = dt.datetime.now(PT).replace(hour=hh, minute=mm, second=0, microsecond=0)
    wait = (target - dt.datetime.now(PT)).total_seconds()
    if wait < -300: continue                      # that time already passed today
    if wait > 0: print('waiting until', target.strftime('%H:%M PT'), flush=True); time.sleep(wait)
    snapshot(); taken += 1
if taken == 0: snapshot()                         # started late: take one snapshot now
print('done for today')
