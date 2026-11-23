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

# reuse the Schwab client your login cell created (any variable holding a schwab-py client)
cl = next((v for v in list(globals().values()) if type(v).__module__.startswith('schwab') and hasattr(v, 'get_quotes')), None)
assert cl is not None, 'Run your Schwab login cell first (the one that creates the Schwab client), then run this cell again.'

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
            js = cl.get_quotes(syms).json()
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
            c5 = cl.get_price_history_every_five_minutes(s, start_datetime=start, need_extended_hours_data=True).json().get('candles', [])
            cd = cl.get_price_history_every_day(s, start_datetime=dt.datetime.now(ET) - dt.timedelta(days=50)).json().get('candles', [])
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
