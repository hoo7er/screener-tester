# Colab cell: UNIVERSAL 5-MIN OPTION PANEL for the grand grid G5 -> Drive screener_results/option_panel/
# Run in the "premarket export" notebook (Colab Secrets ALPACA_KEY / ALPACA_SECRET, same as the v2-pick export). Nothing here prints or saves any key.
# For EVERY ticker and EVERY trading day of the Schwab 5-min window (~9 months; Schwab has no option history, so option prices come from Alpaca) it picks, at that day's open:
#   profile A (first Friday >= 4 days out): ATM call, ATM put, delta ~0.30 call, delta ~0.30 put
#   profile B (Friday nearest 21 days out): ATM call, ATM put
# (delta strike from Black-Scholes with HV20 as the volatility, as in the earlier delta export), then saves each contract's 5-min bars
# from the day's open to the NEXT trading day's close (enough for same-day and day-2 exits).
# Output: panel_contracts.csv (date, ticker, profile, kind, side, target_strike, symbol, strike, expiry) + optpanel_YYYY-MM.csv.gz (bars).
# Resume-safe: re-running skips finished months and reuses the chain cache. Expect ~2-5 hours for ~150 tickers; you can stop and re-run any time.
!pip -q install alpaca-py scipy
import os, time, math, pandas as pd, numpy as np
from scipy.stats import norm
from google.colab import drive, userdata
from alpaca.trading.client import TradingClient
from alpaca.trading.requests import GetOptionContractsRequest
from alpaca.trading.enums import ContractType, AssetStatus
from alpaca.data.historical.option import OptionHistoricalDataClient
from alpaca.data.historical.stock import StockHistoricalDataClient
from alpaca.data.requests import OptionBarsRequest, StockBarsRequest
from alpaca.data.timeframe import TimeFrame, TimeFrameUnit

if not os.path.ismount('/content/drive'): drive.mount('/content/drive')
OUT = '/content/drive/MyDrive/screener_results/option_panel'; os.makedirs(OUT, exist_ok=True)
KEY, SEC = userdata.get('ALPACA_KEY'), userdata.get('ALPACA_SECRET')
tc = TradingClient(KEY, SEC, paper=True); oc = OptionHistoricalDataClient(KEY, SEC); sc = StockHistoricalDataClient(KEY, SEC)
NY = 'America/New_York'; TF5 = TimeFrame(5, TimeFrameUnit.Minute)
_uni = '/content/drive/MyDrive/screener_results/bars_5min_schwab/universe_g5.csv'   # written by colab_schwab_5min_pull.py (49 + 100 extra)
TICKERS = pd.read_csv(_uni).ticker.tolist() if os.path.exists(_uni) else ('NVDA SPCX AMZN INTC GOOG MRNA PLTR ORCL MRVL BE MSTR CRM CRWV NBIS LRCX NFLX XOM CRWD QCOM CSCO '
           'COHR KLAC HOOD NOW ACN MCD MRK ABBV BA SHOP ANET IBM VRT NKE UBER COIN BKNG RKLB C ADBE SMCI GLW MS TJX NXPI APH ARM GILD HPE').split()
print('option panel tickers:', len(TICKERS))
# Only the Schwab stock window (user 2026-11-25): start at the first day most tickers have Schwab 5-min bars (coverage file written by colab_schwab_5min_pull.py -- run that cell first).
_cov = '/content/drive/MyDrive/screener_results/bars_5min_schwab/schwab5_coverage.csv'
_fb = pd.read_csv(_cov).first_bar_pt.dropna().sort_values().tolist() if os.path.exists(_cov) else ['2026-02-01']
START = pd.Timestamp(_fb[len(_fb) // 2], tz=NY)   # the date most tickers start (a late-listed ticker like SPCX simply has fewer days)
print('option panel from', START.date(), '(should say 2026-03-10)')
END = pd.Timestamp.now(tz=NY).normalize() - pd.Timedelta(days=1)

# 1) daily stock bars -> open and HV20 per ticker / day
dfile = f'{OUT}/stock_daily.csv'
_sd = '/content/drive/MyDrive/screener_results/bars_5min_schwab/schwab_daily.csv.gz'   # Schwab daily bars (preferred: same source as the stock data)
if os.path.exists(_sd): dl = pd.read_csv(_sd).rename(columns={'ticker': 'symbol'}); print('daily bars from Schwab')
elif os.path.exists(dfile): dl = pd.read_csv(dfile)
else:
    r = sc.get_stock_bars(StockBarsRequest(symbol_or_symbols=TICKERS, timeframe=TimeFrame.Day, start=START - pd.Timedelta(days=60), end=END))
    dl = r.df.reset_index(); dl['date'] = pd.to_datetime(dl.timestamp, utc=True).dt.tz_convert(NY).dt.strftime('%Y-%m-%d'); dl.to_csv(dfile, index=False)
dl = dl.sort_values(['symbol', 'date'])
dl['hv20'] = dl.groupby('symbol').close.transform(lambda c: np.log(c).diff().rolling(20).std().shift(1) * math.sqrt(252))
days = sorted(d for d in dl.date.unique() if d >= START.strftime('%Y-%m-%d'))
nxt = {d: days[i + 1] if i + 1 < len(days) else None for i, d in enumerate(days)}

def friday_on_or_after(d):
    return d + pd.Timedelta(days=(4 - d.weekday()) % 7)
def targets():
    rows = []
    for x in dl[dl.date.isin(days)].itertuples():
        d = pd.Timestamp(x.date); S = x.open; sg = x.hv20 if np.isfinite(x.hv20) and x.hv20 > 0 else 0.5
        eA = friday_on_or_after(d + pd.Timedelta(days=4))
        eB = friday_on_or_after(d + pd.Timedelta(days=18))
        for prof, e in [('A', eA), ('B', eB)]:
            T = max((e - d).days, 1) / 365
            kinds = [('ATM', 'CALL', S), ('ATM', 'PUT', S)]
            if prof == 'A':
                kinds += [('d30', 'CALL', S * math.exp(-norm.ppf(0.30) * sg * math.sqrt(T) + 0.5 * sg * sg * T)),
                          ('d30', 'PUT', S * math.exp(-norm.ppf(0.70) * sg * math.sqrt(T) + 0.5 * sg * sg * T))]
            for kind, side, k in kinds:
                rows.append(dict(date=x.date, ticker=x.symbol, profile=prof, kind=kind, side=side, target_strike=round(k, 2), expiry=e.strftime('%Y-%m-%d')))
    return pd.DataFrame(rows)

# 2) listed contracts (chain cache per ticker) -> nearest strike to each target
ck = f'{OUT}/panel_contracts.csv'
picked = pd.read_csv(ck) if os.path.exists(ck) else None
if picked is not None and not (set(TICKERS) <= set(picked.ticker) and picked.date.max() >= days[-1] and picked.date.min() <= days[0]):   # also rebuild if it starts too late
    print('panel_contracts.csv is from an older / smaller run -> rebuilding it (cached chains are reused)')
    os.replace(ck, f'{OUT}/panel_contracts_old.csv'); picked = None
if picked is None:
    tg = targets(); os.makedirs(f'{OUT}/chains', exist_ok=True); out = []
    for i, (tk, g) in enumerate(tg.groupby('ticker')):
        cf = f'{OUT}/chains/{tk}.csv'
        ch = pd.read_csv(cf) if os.path.exists(cf) else pd.DataFrame(columns=['expiry', 'side', 'symbol', 'strike', 'listed_expiry'])
        have = set(zip(ch.expiry.astype(str), ch.side.astype(str)))
        need = [(k, h) for k, h in g.groupby(['expiry', 'side']) if (str(k[0]), str(k[1])) not in have]   # only expiries not cached yet
        if need:
            lst = []
            for (exp, side), h in need:
                lo, hi = h.target_strike.min() * 0.85, h.target_strike.max() * 1.15; e0 = pd.Timestamp(exp)
                for alt in (e0, e0 - pd.Timedelta(days=1), e0 + pd.Timedelta(days=7)):
                    got = []
                    for status in (AssetStatus.INACTIVE, AssetStatus.ACTIVE):
                        tok = None
                        while True:
                            try:
                                r = tc.get_option_contracts(GetOptionContractsRequest(underlying_symbols=[tk], status=status,
                                        type=ContractType.CALL if side == 'CALL' else ContractType.PUT, expiration_date=alt.strftime('%Y-%m-%d'),
                                        strike_price_gte=str(round(lo, 2)), strike_price_lte=str(round(hi, 2)), limit=1000, page_token=tok))
                            except Exception as ex:
                                print('skip', tk, exp, side, str(ex)[:60]); time.sleep(2); break
                            got += [(exp, side, c.symbol, float(c.strike_price), str(c.expiration_date)) for c in (r.option_contracts or [])]
                            tok = r.next_page_token
                            if not tok: break
                        time.sleep(0.15)
                    if got: lst += got; break
            ch = pd.concat([ch, pd.DataFrame(lst, columns=['expiry', 'side', 'symbol', 'strike', 'listed_expiry'])], ignore_index=True); ch.to_csv(cf, index=False)
        m = g.merge(ch, on=['expiry', 'side'], how='left'); m['dist'] = (m.strike - m.target_strike).abs()
        m = m.sort_values('dist').drop_duplicates(['date', 'ticker', 'profile', 'kind', 'side']).drop(columns='dist')
        out.append(m); print(f'chains {i + 1}/{tg.ticker.nunique()} {tk}', time.strftime('%H:%M:%S'), flush=True)
    picked = pd.concat(out, ignore_index=True); picked.to_csv(ck, index=False)
print('contracts found', picked.symbol.notna().sum(), 'of', len(picked))

# 3) 5-min bars, day open -> next trading day close, one file per month
picked = picked.dropna(subset=['symbol']); picked['month'] = picked.date.str[:7]
for month, cm in picked.groupby('month'):
    f = f'{OUT}/optpanel_{month}.csv.gz'; sigf = f'{OUT}/optpanel_{month}.sig'; sig = f'{cm.symbol.nunique()}|{cm.date.max()}'
    if os.path.exists(f) and os.path.exists(sigf) and open(sigf).read() == sig: continue   # month already saved for exactly these contracts
    parts = []
    for d, g in cm.groupby('date'):
        n = nxt.get(d) or d
        st = pd.Timestamp(f'{d} 09:30', tz=NY); en = pd.Timestamp(f'{n} 16:00', tz=NY)
        syms = sorted(set(g.symbol))
        for i in range(0, len(syms), 100):
            for attempt in range(3):
                try:
                    r = oc.get_option_bars(OptionBarsRequest(symbol_or_symbols=syms[i:i + 100], timeframe=TF5, start=st, end=en))
                    if len(r.df): parts.append(r.df.reset_index().assign(entry_date=d))
                    break
                except Exception as ex:
                    print('retry', d, str(ex)[:60]); time.sleep(3)
            time.sleep(0.3)
    if parts:
        df = pd.concat(parts, ignore_index=True).drop_duplicates(['entry_date', 'symbol', 'timestamp'])
        et = pd.to_datetime(df.timestamp, utc=True).dt.tz_convert(NY); mm = et.dt.hour * 60 + et.dt.minute
        df[(mm >= 570) & (mm < 960)].to_csv(f, index=False); open(sigf, 'w').write(sig); print('options', month, len(df), 'rows', time.strftime('%H:%M:%S'), flush=True)
print('done:', len([x for x in os.listdir(OUT) if x.startswith('optpanel_')]), 'month files in', OUT)
