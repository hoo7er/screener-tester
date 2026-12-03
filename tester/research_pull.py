"""After-close RESEARCH PULL from the Schwab market-data API (replaces the two Colab cells colab_schwab_5min_pull.py and colab_options_flow_logger.py
for the forward tests; read-only, places NO orders). Run by .github/workflows/research_pull.yml every weekday after the close, with the same three secrets
as live / settle (SCHWAB_APP_KEY, SCHWAB_APP_SECRET, SCHWAB_REFRESH_TOKEN -- Schwab expires the refresh token after 7 days: re-authorise weekly).

Writes into data/research/ (append-only day files, so git history does not churn):
  bars_schwab/schwab5_YYYY-MM-DD.csv.gz    5-min bars, regular session      columns timestamp (bar START, UTC), ticker, open, high, low, close, volume
  bars_schwab/schwab30_YYYY-MM-DD.csv.gz   30-min bars, regular session     (same columns and convention as the Colab files)
  bars_schwab/daily/schwab_daily_YYYY-MM-DD.csv.gz   that day's daily candle    columns date, ticker, open, high, low, close, volume
  bars_schwab/daily/schwab_daily_backfill.csv.gz     ~15 months of daily candles, written once
  options_flow/flow_YYYY-MM-DD.csv.gz      option chains 3-60 DTE, 30 strikes, calls + puts (exactly the Colab logger's columns)
Tickers: universe.txt (the 49) + SPY + QQQ. A day already saved is not fetched again; missed days are caught up (bars: last 12 calendar days, or 65 on
the first run). Option chains can only be logged for TODAY (Schwab has no chain history): a missed day stays missing (the forward tests treat it as absent).
Nothing here prints or stores a key or token.

Usage:  python -m tester.research_pull [all|bars|flow]
        python -I tester/research_pull.py assemble <data/research dir> <out_dir>
            -> the Drive-style files the forward scripts read: schwab5_*.csv.gz / schwab30_*.csv.gz (day files), stock5_*.csv.gz (same 5-min rows),
               schwab_daily.csv.gz (backfill + day files) and index_bars_schwab.csv.gz (SPY / QQQ 5-min rows as time, ticker, Open..Volume)."""
import datetime as dt
import glob
import os
import sys
import time
from pathlib import Path

import pandas as pd

ET = "America/New_York"
INDEX = ["SPY", "QQQ"]
DTE_MIN, DTE_MAX, STRIKES = 3, 60, 30
BAR_COLS = ["timestamp", "ticker", "open", "high", "low", "close", "volume"]
FLOW_COLS = ["day", "ticker", "side", "exp", "dte", "strike", "symbol", "underlying", "bid", "ask", "last", "mark", "volume", "oi", "iv",
             "delta", "gamma", "theta", "vega", "quote_time", "trade_time"]


def _paths(root):
    r = Path(root)
    return r / "bars_schwab", r / "bars_schwab" / "daily", r / "options_flow"


# ---------------- pure helpers (tested offline) ----------------
def frame_to_rows(ticker, d):
    """ET-indexed OHLCV frame (bar START) -> Colab-format rows with a UTC timestamp."""
    if d is None or not len(d):
        return pd.DataFrame(columns=BAR_COLS + ["day"])
    idx = pd.DatetimeIndex(d.index)
    idx = idx.tz_localize(ET) if idx.tz is None else idx
    out = pd.DataFrame({"timestamp": idx.tz_convert("UTC").astype(str), "ticker": ticker, "open": d.Open.values, "high": d.High.values,
                        "low": d.Low.values, "close": d.Close.values, "volume": d.Volume.values})
    out["day"] = idx.tz_convert(ET).strftime("%Y-%m-%d")
    return out


def save_day_files(rows, folder, prefix, today):
    """Write one file per COMPLETED day not yet saved (today counts as complete: this runs after the close). Returns the days written."""
    folder.mkdir(parents=True, exist_ok=True)
    have = {Path(f).name[len(prefix) + 1:len(prefix) + 11] for f in glob.glob(str(folder / f"{prefix}_*.csv.gz"))}
    written = []
    for day, g in rows.groupby("day"):
        if day in have or day > today:
            continue
        g.drop(columns="day").sort_values(["ticker", "timestamp"]).to_csv(folder / f"{prefix}_{day}.csv.gz", index=False)
        written.append(day)
    return written


def daily_rows(ticker, candles):
    out = []
    for c in candles or []:
        day = pd.Timestamp(c["datetime"], unit="ms", tz="UTC").tz_convert(ET).strftime("%Y-%m-%d")
        out.append(dict(date=day, ticker=ticker, open=c.get("open"), high=c.get("high"), low=c.get("low"), close=c.get("close"), volume=c.get("volume")))
    return out


def flow_rows(js, sym, today):
    """Schwab chain JSON -> rows with the Colab logger's columns (unchanged field mapping)."""
    rows = []
    und = js.get("underlyingPrice") or (js.get("underlying") or {}).get("last")
    for side, key in (("CALL", "callExpDateMap"), ("PUT", "putExpDateMap")):
        for ek, strikes in (js.get(key) or {}).items():
            for k, lst in (strikes or {}).items():
                for o in (lst if isinstance(lst, list) else [lst]):
                    rows.append(dict(day=str(today), ticker=sym, side=side, exp=ek.split(":")[0], dte=o.get("daysToExpiration"), strike=float(k),
                                     symbol=o.get("symbol"), underlying=und, bid=o.get("bid"), ask=o.get("ask"), last=o.get("last"), mark=o.get("mark"),
                                     volume=o.get("totalVolume"), oi=o.get("openInterest"), iv=o.get("volatility"), delta=o.get("delta"),
                                     gamma=o.get("gamma"), theta=o.get("theta"), vega=o.get("vega"), quote_time=o.get("quoteTimeInLong"),
                                     trade_time=o.get("tradeTimeInLong")))
    return rows


def assemble(src, out):
    """Drive-style files for the forward scripts (see the module docstring)."""
    bars, daily, _ = _paths(src); out = Path(out); out.mkdir(parents=True, exist_ok=True)
    n5 = 0
    for f in sorted(glob.glob(str(bars / "schwab5_*.csv.gz"))) + sorted(glob.glob(str(bars / "schwab30_*.csv.gz"))):
        name = Path(f).name; (out / name).write_bytes(Path(f).read_bytes())
        if name.startswith("schwab5_"):
            (out / name.replace("schwab5_", "stock5_")).write_bytes(Path(f).read_bytes()); n5 += 1
    fd = [str(daily / "schwab_daily_backfill.csv.gz")] if (daily / "schwab_daily_backfill.csv.gz").exists() else []
    fd += sorted(glob.glob(str(daily / "schwab_daily_2*.csv.gz")))
    ds = [pd.read_csv(f) for f in fd]
    if ds:
        d = pd.concat(ds, ignore_index=True)
        d = d.drop_duplicates(["date", "ticker"], keep="last").sort_values(["ticker", "date"])   # day files come after the backfill -> they win
        d.to_csv(out / "schwab_daily.csv.gz", index=False)
    f5 = sorted(glob.glob(str(bars / "schwab5_*.csv.gz")))
    if f5:
        x = pd.concat([pd.read_csv(f) for f in f5], ignore_index=True); x = x[x.ticker.isin(INDEX)]
        x.rename(columns={"timestamp": "time", "open": "Open", "high": "High", "low": "Low", "close": "Close", "volume": "Volume"}).to_csv(
            out / "index_bars_schwab.csv.gz", index=False)
    print(f"assembled {n5} five-min day files, daily rows {sum(len(x) for x in ds)}, into {out}")


# ---------------- Schwab calls (need the secrets) ----------------
def _api():
    from tester import schwab        # imported lazily so 'assemble' runs without the package / secrets
    return schwab


def _get(url, params, what):
    import requests
    s = _api()
    for attempt in range(3):
        r = requests.get(url, params=params, headers={"Authorization": f"Bearer {s.access_token(force=attempt == 1)}", "Accept": "application/json"},
                         timeout=s.TIMEOUT)
        if r.status_code == 200:
            time.sleep(s.PAUSE)
            return r.json() or {}
        if r.status_code == 401 and attempt == 0:
            continue
        if r.status_code == 429:
            time.sleep(5 * (attempt + 1)); continue
        raise s.SchwabError(f"{what}: HTTP {r.status_code}")
    raise s.SchwabError(f"{what}: still failing after retries")


def pull_bars(root, tickers, today):
    s = _api(); bars, daily, _ = _paths(root)
    first = not glob.glob(str(bars / "schwab5_*.csv.gz"))
    days = 65 if first else 12
    report = {}
    for minutes, prefix in ((5, "schwab5"), (30, "schwab30")):
        got = s.fetch(tickers, days, minutes)               # sanity-checked per ticker (start-of-bar 09:30 ET grid)
        if not got:
            report[prefix] = "no bars (token?)"; continue
        rows = pd.concat([frame_to_rows(t, d) for t, d in got.items()], ignore_index=True)
        report[prefix] = save_day_files(rows, bars, prefix, today) or "nothing new"
        missing = sorted(set(tickers) - set(got))
        if missing:
            report[prefix + "_missing"] = missing
    daily.mkdir(parents=True, exist_ok=True)
    back = daily / "schwab_daily_backfill.csv.gz"
    span = 460 if not back.exists() else 20
    end = int(time.time() * 1000); rows = []
    for t in tickers:
        try:
            js = _get(s.HISTORY_URL, dict(symbol=s.symbol_for(t), periodType="month", frequencyType="daily", frequency=1,
                                          startDate=end - span * 86400 * 1000, endDate=end, needExtendedHoursData="false"), f"{t} daily")
            rows += daily_rows(t, js.get("candles"))
        except Exception as e:
            print("daily:", t, type(e).__name__, str(e)[:80])
            if "token" in str(e):
                break
    if rows:
        report["daily"] = save_daily(pd.DataFrame(rows), daily, today) or "nothing new"
    return report


DAILY_COLS = ["date", "ticker", "open", "high", "low", "close", "volume"]


def save_daily(d, daily, today):
    """First call: everything before today -> schwab_daily_backfill.csv.gz. Then one file per date after the backfill's last date (never rewritten)."""
    daily.mkdir(parents=True, exist_ok=True); back = daily / "schwab_daily_backfill.csv.gz"; written = []
    if not back.exists():
        d[d.date < today][DAILY_COLS].sort_values(["ticker", "date"]).to_csv(back, index=False); written.append("backfill")
    last_back = pd.read_csv(back, usecols=["date"]).date.max()
    have = {Path(f).name[13:23] for f in glob.glob(str(daily / "schwab_daily_2*.csv.gz"))}
    for day, g in d[(d.date > str(last_back)) & (d.date <= today)].groupby("date"):
        if day not in have:
            g[DAILY_COLS].sort_values("ticker").to_csv(daily / f"schwab_daily_{day}.csv.gz", index=False); written.append(day)
    return written


def pull_flow(root, tickers, today):
    s = _api(); _, _, flow = _paths(root); flow.mkdir(parents=True, exist_ok=True)
    f = flow / f"flow_{today}.csv.gz"
    if f.exists():
        return "already logged"
    rows, missing = [], []
    for sym in tickers:
        try:
            js = _get(s.CHAINS_URL, dict(symbol=s.symbol_for(sym), contractType="ALL", strikeCount=STRIKES,
                                         fromDate=str(today_d(today) + dt.timedelta(days=DTE_MIN)), toDate=str(today_d(today) + dt.timedelta(days=DTE_MAX))),
                      f"{sym} chain")
            r = flow_rows(js, sym, today)
            rows += r
            if not r:
                missing.append(sym)
        except Exception as e:
            missing.append(sym); print("flow:", sym, type(e).__name__, str(e)[:80])
            if "token" in str(e):
                break
    if not rows:
        return f"no chains ({missing[:5]})"
    pd.DataFrame(rows, columns=FLOW_COLS).to_csv(f, index=False)
    return f"{len(rows)} contracts, {len({r['ticker'] for r in rows})} symbols, missing {missing or 'none'}"


def today_d(today):
    return dt.date.fromisoformat(today)


def main(what="all"):
    root = Path(__file__).resolve().parent.parent / "data" / "research"
    now = pd.Timestamp.now(tz=ET); today = now.strftime("%Y-%m-%d")
    s = _api()
    if not s.available():
        sys.exit("research_pull: Schwab secrets are not set (SCHWAB_APP_KEY / SCHWAB_APP_SECRET / SCHWAB_REFRESH_TOKEN)")
    try:
        s.access_token()
    except Exception as e:
        sys.exit(f"research_pull: Schwab login failed: {str(e)[:200]}")       # fail the run so it is visible (expired weekly token)
    from tester.collect import universe
    tickers = list(dict.fromkeys(universe() + INDEX))
    # a day is saved only once its session is over (files are never rewritten): before 16:05 ET the newest complete day is yesterday
    last_complete = today if now.hour * 60 + now.minute >= 16 * 60 + 5 else (now - pd.Timedelta(days=1)).strftime("%Y-%m-%d")
    if what in ("all", "bars"):
        print("bars (complete days through", last_complete + "):", pull_bars(root, tickers, last_complete))
    if what in ("all", "flow"):
        bars, _, _ = _paths(root)
        traded = (bars / f"schwab5_{today}.csv.gz").exists()
        if not traded:
            print("flow: no 5-min bars for today -> market closed or bars failed; chains not logged (they would be stale)")
        elif now.hour * 60 + now.minute < 16 * 60 + 5:
            print("flow: before 16:05 ET, the day's option volume is not complete yet; not logged")
        else:
            print("flow:", pull_flow(root, tickers, today))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "assemble":
        assemble(sys.argv[2], sys.argv[3])
    else:
        main(sys.argv[1] if len(sys.argv) > 1 else "all")
