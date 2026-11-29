# Colab cell (improvement agent, 2026-11-28): 5-min option bars for the SAME checklist-v2 top-5 picks at delta 0.20 and 0.27 (~7 and ~21 DTE)
# -> Drive screener_results/v2_picks_5min_delta/ (ATM and delta 0.35 already exist in v2_picks_5min/). Copy of research/scripts/colab_v2pick_export.py; only paths / file names changed.
# Run in the "premarket export" notebook (Secrets ALPACA_KEY / ALPACA_SECRET). Upload delta_targets.csv.gz (research/improve/ on branch research-log) when asked.
# For each pick it finds the listed contract on the target expiry (falls back to the day before, e.g. a holiday Thursday, or one week later)
# with the strike nearest the target, then saves that contract's 5-min bars from the signal to the time stop.
# Output: v2d_contracts.csv + optv2d_YYYY-MM.csv.gz. Re-running skips finished months. Expect ~1-2 hours.
!pip -q install alpaca-py
import os, time, pandas as pd
from google.colab import drive, userdata, files
from alpaca.trading.client import TradingClient
from alpaca.trading.requests import GetOptionContractsRequest
from alpaca.trading.enums import ContractType, AssetStatus
from alpaca.data.historical.option import OptionHistoricalDataClient
from alpaca.data.requests import OptionBarsRequest
from alpaca.data.timeframe import TimeFrame, TimeFrameUnit

if not os.path.ismount('/content/drive'): drive.mount('/content/drive')
OUT = '/content/drive/MyDrive/screener_results/v2_picks_5min_delta'; os.makedirs(OUT, exist_ok=True)
KEY, SEC = userdata.get('ALPACA_KEY'), userdata.get('ALPACA_SECRET')
tc = TradingClient(KEY, SEC, paper=True); oc = OptionHistoricalDataClient(KEY, SEC)
NY = 'America/New_York'; TF5 = TimeFrame(5, TimeFrameUnit.Minute)
cutoff = pd.Timestamp.now(tz=NY) - pd.Timedelta(minutes=30)
src = f'{OUT}/delta_targets.csv.gz'
if not os.path.exists(src):
    up = files.upload(); open(src, 'wb').write(up[next(iter(up))])
x = pd.read_csv(src)

# 1) listed strikes per (ticker, expiry, side) -> nearest to each target strike
ck = f'{OUT}/v2d_contracts.csv'
def listed(tk, exp, side, lo, hi):
    out = []
    for status in (AssetStatus.INACTIVE, AssetStatus.ACTIVE):
        tok = None
        while True:
            try:
                r = tc.get_option_contracts(GetOptionContractsRequest(underlying_symbols=[tk], status=status,
                        type=ContractType.CALL if side == 'CALL' else ContractType.PUT, expiration_date=exp,
                        strike_price_gte=str(round(lo, 2)), strike_price_lte=str(round(hi, 2)), limit=1000, page_token=tok))
            except Exception as ex:
                print('skip', tk, exp, side, str(ex)[:60]); break
            out += [(c.symbol, float(c.strike_price), str(c.expiration_date)) for c in (r.option_contracts or [])]
            tok = r.next_page_token
            if not tok: break
    return out
if os.path.exists(ck):
    picked = pd.read_csv(ck)
else:
    chains = {}
    groups = x.groupby(['ticker', 'expiry', 'side'])
    for n_, ((tk, exp, side), g) in enumerate(groups):
        lo, hi = g.target_strike.min() * 0.9, g.target_strike.max() * 1.1
        e0 = pd.Timestamp(exp)
        for alt in (e0, e0 - pd.Timedelta(days=1), e0 + pd.Timedelta(days=7)):
            ch = listed(tk, alt.strftime('%Y-%m-%d'), side, lo, hi)
            if ch: break
        chains[(tk, exp, side)] = ch
        if n_ % 200 == 0: print('chains', n_, 'of', groups.ngroups, time.strftime('%H:%M:%S'), flush=True)
        time.sleep(0.2)
    def pick(r):
        ch = chains.get((r.ticker, r.expiry, r.side)) or []
        if not ch: return pd.Series({'symbol': None, 'strike': None, 'listed_expiry': None})
        s, k, e = min(ch, key=lambda c: abs(c[1] - r.target_strike)); return pd.Series({'symbol': s, 'strike': k, 'listed_expiry': e})
    picked = pd.concat([x, x.apply(pick, axis=1)], axis=1); picked.to_csv(ck, index=False)
print('contracts found', picked.symbol.notna().sum(), 'of', len(picked))

# 2) 5-min bars per month, grouped by entry date and profile
picked = picked.dropna(subset=['symbol']); picked['month'] = picked.date.str[:7]
for month, cm in picked.groupby('month'):
    f = f'{OUT}/optv2d_{month}.csv.gz'
    if os.path.exists(f): continue
    parts = []
    for (d, prof), g in cm.groupby(['date', 'profile']):
        syms = sorted(set(g.symbol)); st = pd.Timestamp(g.start_et.min(), tz=NY); en = min(pd.Timestamp(g.end_et.max(), tz=NY), cutoff)
        for i in range(0, len(syms), 50):
            try:
                r = oc.get_option_bars(OptionBarsRequest(symbol_or_symbols=syms[i:i + 50], timeframe=TF5, start=st, end=en))
                if len(r.df): parts.append(r.df.reset_index())
            except Exception as ex:
                print('skip', d, prof, str(ex)[:60]); time.sleep(2)
            time.sleep(0.3)
    if parts:
        df = pd.concat(parts, ignore_index=True).drop_duplicates(['symbol', 'timestamp'])
        et = pd.to_datetime(df.timestamp, utc=True).dt.tz_convert(NY); mm = et.dt.hour * 60 + et.dt.minute
        df[(mm >= 570) & (mm < 960)].to_csv(f, index=False); print('options', month, len(df), 'rows', flush=True)
print('done:', len(os.listdir(OUT)), 'files in', OUT)
