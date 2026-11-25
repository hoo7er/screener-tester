# Colab cell: FRESH STOCK BARS from Schwab (~9 months back), ALL timeframes Schwab serves -> Drive screener_results/bars_5min_schwab/
#   schwab5_YYYY-MM.csv.gz (5-min), schwab15_YYYY-MM.csv.gz (15-min), schwab30_YYYY-MM.csv.gz (30-min; 1H is built from these), schwab_daily.csv.gz (daily).
# Run it in the SAME notebook as your Schwab quote logger, AFTER your Schwab login cell (it reuses that logged-in client).
# Schwab keeps only ~9 months of 5-min bars (rolling), so re-run this cell about once a month to keep the archive growing:
# months already saved are kept and only the last 2 months are refreshed. Nothing here prints or saves any key or token.
# Same columns as the existing stock5 files: timestamp (UTC), ticker, open, high, low, close, volume. Regular session only (06:30-13:00 PT).
# Universe: your 49 + 100 extra names chosen by pre-window dollar volume (see POOL below); SPY / QQQ as index references. Takes ~1-1.5 hours.
import os, time, datetime as dt
import pandas as pd
from zoneinfo import ZoneInfo
from google.colab import drive
if not os.path.ismount('/content/drive'): drive.mount('/content/drive')
OUT = '/content/drive/MyDrive/screener_results/bars_5min_schwab'; os.makedirs(OUT, exist_ok=True)
ET = ZoneInfo('America/New_York')

SCHWAB_CLIENT = None   # if the cell cannot find your client, put its variable NAME here, e.g. 'client'
def _is_client(v):
    m = type(v).__module__ or ''
    return ('schwab' in m.lower()) and (hasattr(v, 'get_quotes') or hasattr(v, 'quotes'))
cl = globals().get(SCHWAB_CLIENT) if SCHWAB_CLIENT else next((v for v in list(globals().values()) if _is_client(v)), None)
if cl is None: raise SystemExit('No logged-in Schwab client found. Run your Schwab login cell first (or set SCHWAB_CLIENT).')
LIB = 'schwab-py' if hasattr(cl, 'get_quotes') else 'schwabdev'
print('using Schwab client', LIB)

CORE = ('NVDA SPCX AMZN INTC GOOG MRNA PLTR ORCL MRVL BE MSTR CRM CRWV NBIS LRCX NFLX XOM CRWD QCOM CSCO COHR KLAC HOOD NOW ACN MCD MRK ABBV BA SHOP '
        'ANET IBM VRT NKE UBER COIN BKNG RKLB C ADBE SMCI GLW MS TJX NXPI APH ARM GILD HPE').split()
# Candidate pool for the extra ~100 names (user 2026-11-25: "most-liquid options"): S&P 100 + large Nasdaq / high option-volume names.
# The 100 extras are picked by a RULE, not by hand: highest median daily DOLLAR volume (price x volume, a proxy for option liquidity) over the
# 60 trading days BEFORE the 5-min window starts, price >= $10, >= 60 days of history. Saved to universe_g5.csv.
POOL = ('AAPL MSFT META GOOGL TSLA AVGO AMD JPM BAC WFC GS V MA AXP COF SCHW BLK BX KKR APO UNH LLY JNJ PFE BMY AMGN ABT TMO DHR ISRG MDT CVS CI ELV HUM '
        'REGN VRTX BIIB ZTS WMT COST HD LOW TGT DG DLTR LULU ROST SBUX CMG YUM KO PEP PG PM MO MDLZ CL DIS CMCSA CHTR T VZ TMUS NEE DUK SO CEG VST NRG TLN '
        'CVX COP OXY SLB HAL DVN MPC VLO PSX FCX NEM AA CLF NUE CAT DE GE HON RTX LMT GD NOC UPS FDX UNP CSX DAL UAL AAL LUV CCL RCL NCLH ABNB BKNG EXPE '
        'DASH LYFT CVNA F GM RIVN LCID NIO LI XPEV BABA PDD JD BIDU TSM ASML AMAT MU ADI TXN ON MCHP TER WDC STX DELL HPQ INTU PANW ZS NET DDOG SNOW MDB '
        'OKTA TTD APP RDDT PINS SNAP ROKU RBLX U SPOT PYPL XYZ AFRM UPST SOFI NU SE MELI DKNG GME AMC RIOT MARA CLSK IREN CORZ WULF CIFR HUT BITF IONQ RGTI '
        'QBTS SOUN ACHR JOBY LUNR ASTS OKLO SMR FSLR ENPH RUN PLUG HIMS TEM CELH ENVX TOST CAVA DUOL Z').split()
END = dt.datetime.now(ET); START = END - dt.timedelta(days=290)   # ask a bit more than 9 months; Schwab returns what it has
def bars(sym, st, en, freq):
    if LIB == 'schwab-py':
        fn = {5: cl.get_price_history_every_five_minutes, 15: cl.get_price_history_every_fifteen_minutes,
              30: cl.get_price_history_every_thirty_minutes, 'D': cl.get_price_history_every_day}[freq]
        r = fn(sym, start_datetime=st, end_datetime=en) if freq == 'D' else fn(sym, start_datetime=st, end_datetime=en, need_extended_hours_data=False)
    elif freq == 'D':
        r = cl.price_history(sym, periodType='year', frequencyType='daily', frequency=1, startDate=int(st.timestamp() * 1000), endDate=int(en.timestamp() * 1000))
    else:
        r = cl.price_history(sym, periodType='day', frequencyType='minute', frequency=freq, startDate=int(st.timestamp() * 1000),
                             endDate=int(en.timestamp() * 1000), needExtendedHoursData=False)
    return r.json().get('candles', []) if r.status_code == 200 else None
def five_min(sym, st, en): return bars(sym, st, en, 5)

# --- universe selection from Schwab DAILY bars (also saved as schwab_daily.csv.gz) ---
drow = []
for i, tk in enumerate(dict.fromkeys(CORE + POOL + ['SPY', 'QQQ'])):
    try: c = bars(tk, START - dt.timedelta(days=150), END, 'D')
    except Exception as ex: c = None; print('skip daily', tk, str(ex)[:60])
    if c: drow.append(pd.DataFrame(c).assign(ticker=tk))
    time.sleep(0.6)
    if i % 50 == 0: print('daily', i, flush=True)
dd = pd.concat(drow, ignore_index=True).drop_duplicates(['ticker', 'datetime'])
dd['date'] = pd.to_datetime(dd.datetime, unit='ms', utc=True).dt.tz_convert(ET).dt.strftime('%Y-%m-%d')
pre = dd[dd.date < START.strftime('%Y-%m-%d')].sort_values('date').groupby('ticker').tail(60)
st_ = pre.assign(dv=pre.close * pre.volume).groupby('ticker').agg(days=('date', 'size'), px=('close', 'median'), dv=('dv', 'median'))
ok = st_[(st_.days >= 60) & (st_.px >= 10) & ~st_.index.isin(CORE + ['SPY', 'QQQ'])].sort_values('dv', ascending=False)
EXTRA = list(ok.index[:100])
uni = pd.DataFrame({'ticker': CORE + EXTRA, 'group': ['core49'] * len(CORE) + ['extra100'] * len(EXTRA)})
uni = uni.merge(st_.reset_index(), on='ticker', how='left'); uni.to_csv(f'{OUT}/universe_g5.csv', index=False)
print('universe:', len(CORE), 'core +', len(EXTRA), 'extra (by pre-window dollar volume)')
TICKERS = CORE + EXTRA + ['SPY', 'QQQ']
dd = dd[dd.ticker.isin(TICKERS)]
dd[['date', 'ticker', 'open', 'high', 'low', 'close', 'volume']].to_csv(f'{OUT}/schwab_daily.csv.gz', index=False)

done_months = {f[8:15] for f in os.listdir(OUT) if f.startswith('schwab5_')}
keep_old = sorted(done_months)[:-2]          # refresh only the last 2 saved months
rows, first_bar = [], {}
for i, tk in enumerate(TICKERS):
    st = START
    while st < END:                          # 30-day chunks (safe size per request)
        en = min(st + dt.timedelta(days=30), END)
        c = None
        for attempt in range(3):
            try:
                c = five_min(tk, st, en); break
            except Exception as ex:
                print('retry', tk, str(ex)[:60]); time.sleep(3)
        if c:
            df = pd.DataFrame(c); df['ticker'] = tk; rows.append(df)
            first_bar[tk] = min(first_bar.get(tk, 10**15), int(df.datetime.min()))
        st = en; time.sleep(0.6)               # stay well under Schwab's ~120 requests / minute
    print(f'{i + 1}/{len(TICKERS)} {tk}', flush=True)

b = pd.concat(rows, ignore_index=True).drop_duplicates(['ticker', 'datetime'])
b['timestamp'] = pd.to_datetime(b.datetime, unit='ms', utc=True)
et = b.timestamp.dt.tz_convert(ET); mm = et.dt.hour * 60 + et.dt.minute
b = b[(mm >= 570) & (mm < 960)]
b = b[['timestamp', 'ticker', 'open', 'high', 'low', 'close', 'volume']]
b['month'] = b.timestamp.dt.tz_convert(ET).dt.strftime('%Y-%m')
for m, g in b.groupby('month'):
    if m in keep_old: continue
    g.drop(columns='month').sort_values(['ticker', 'timestamp']).to_csv(f'{OUT}/schwab5_{m}.csv.gz', index=False)
    print('saved', m, len(g), 'bars')
fb = pd.Series(first_bar).map(lambda x: pd.Timestamp(x, unit='ms', tz='UTC').tz_convert('America/Los_Angeles').strftime('%Y-%m-%d'))
print('earliest 5-min bar Schwab returned (PT date): SPY', fb.get('SPY'), '| median ticker', fb.sort_values().iloc[len(fb) // 2])
pd.DataFrame({'ticker': fb.index, 'first_bar_pt': fb.values}).to_csv(f'{OUT}/schwab5_coverage.csv', index=False)

# 15-min and 30-min bars (same window)
for freq in (15, 30):
    rows = []
    for tk in TICKERS:
        st = START
        while st < END:
            en = min(st + dt.timedelta(days=30), END)
            try: c = bars(tk, st, en, freq)
            except Exception as ex: c = None; print('skip', tk, freq, str(ex)[:60]); time.sleep(3)
            if c: rows.append(pd.DataFrame(c).assign(ticker=tk))
            st = en; time.sleep(0.6)
    x = pd.concat(rows, ignore_index=True).drop_duplicates(['ticker', 'datetime'])
    x['timestamp'] = pd.to_datetime(x.datetime, unit='ms', utc=True); et = x.timestamp.dt.tz_convert(ET); mm = et.dt.hour * 60 + et.dt.minute
    x = x[(mm >= 570) & (mm < 960)][['timestamp', 'ticker', 'open', 'high', 'low', 'close', 'volume']]
    x['month'] = x.timestamp.dt.tz_convert(ET).dt.strftime('%Y-%m')
    for m, g in x.groupby('month'):
        if m in keep_old: continue
        g.drop(columns='month').sort_values(['ticker', 'timestamp']).to_csv(f'{OUT}/schwab{freq}_{m}.csv.gz', index=False)
    print('saved', freq, 'min bars', len(x), flush=True)
print('all done:', len(TICKERS), 'tickers')
