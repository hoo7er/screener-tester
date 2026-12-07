"""Pre-market snapshot, written automatically before the open (replaces the manual Colab cell).
Writes data/morning/morning_<YYYY-MM-DD>.json (+ .csv). Never raises: each source that fails is recorded in 'errors' and skipped.

Sources
  Schwab (SCHWAB_* secrets, if set): real-time quotes for the universe + SPY, QQQ, IWM and $VIX, $VIX9D, $VVIX.
  Yahoo / yfinance (always, no keys): ^VIX, ^VIX9D, ^VVIX, SPY/QQQ daily closes (SPY 5d / 20d trend) and pre-market prices of the universe.
Same shape the morning read expects: {saved_pt, snapshots:[{saved_pt, source, quotes:[...], indices:{...}, spy_trend:{...}}]}.
"""
import json
import os
import datetime as dt
from zoneinfo import ZoneInfo

import pandas as pd
import requests

PT = ZoneInfo("America/Los_Angeles")
OUT = os.path.join("data", "morning")
INDEX = ["SPY", "QQQ", "IWM"]
VOL = {"$VIX": "^VIX", "$VIX9D": "^VIX9D", "$VVIX": "^VVIX"}


def universe():
    return [l.strip() for l in open("universe.txt") if l.strip() and not l.startswith("#")]


def schwab_quotes(symbols, errors):
    try:
        from . import schwab
        if not schwab.available():
            errors.append("schwab: secrets not set"); return []
        tok = schwab.access_token()
        out = []
        for i in range(0, len(symbols), 40):
            r = requests.get("https://api.schwabapi.com/marketdata/v1/quotes",
                             params={"symbols": ",".join(symbols[i:i + 40]), "fields": "quote,extended"},
                             headers={"Authorization": f"Bearer {tok}"}, timeout=25)
            r.raise_for_status()
            for sym, v in r.json().items():
                if isinstance(v, dict):
                    out.append({"symbol": sym, "quote": v.get("quote", {}), "extended": v.get("extended", {})})
        return out
    except Exception as e:
        errors.append(f"schwab: {type(e).__name__}: {str(e)[:150]}")
        return []


def yahoo(symbols, errors):
    """Last price, prior close and pre-market price per symbol, plus daily history for SPY/QQQ and the volatility indexes."""
    res = {"quotes": {}, "daily": {}}
    try:
        import yfinance as yf
        for sym in symbols + list(VOL.values()):
            try:
                t = yf.Ticker(sym)
                fi = t.fast_info
                last, prev = float(fi["last_price"]), float(fi["previous_close"])
                res["quotes"][sym] = {"last": last, "prev_close": prev, "pct": (last / prev - 1) * 100}
                if sym in ("SPY", "QQQ") or sym in VOL.values():
                    h = t.history(period="2mo", interval="1d")["Close"].dropna()
                    res["daily"][sym] = [{"date": str(i.date()), "close": float(v)} for i, v in h.items()][-30:]
                if sym in symbols:
                    p = t.history(period="2d", interval="5m", prepost=True)["Close"].dropna()
                    if len(p):
                        res["quotes"][sym]["premarket_last"] = float(p.iloc[-1])
                        res["quotes"][sym]["premarket_time_pt"] = str(p.index[-1].tz_convert(PT))
            except Exception as e:
                errors.append(f"yahoo {sym}: {type(e).__name__}")
    except Exception as e:
        errors.append(f"yahoo: {type(e).__name__}: {str(e)[:150]}")
    return res


def trend(daily):
    c = [d["close"] for d in daily or []]
    if len(c) < 20:
        return None
    last, m5, m20 = c[-1], sum(c[-5:]) / 5, sum(c[-20:]) / 20
    return {"last_close": last, "sma5": m5, "sma20": m20, "vs5": last / m5 - 1, "vs20": last / m20 - 1}


def main():
    now = dt.datetime.now(PT)
    errors = []
    syms = universe() + INDEX
    sq = schwab_quotes(syms + list(VOL), errors)
    y = yahoo(syms, errors)
    snap = {
        "saved_pt": now.isoformat(timespec="seconds"),
        "source": "schwab+yahoo" if sq else "yahoo",
        "quotes": sq,
        "yahoo_quotes": y["quotes"],
        "indices": {k: y["quotes"].get(v) for k, v in VOL.items()},
        "daily": {k: y["daily"].get(k) for k in ("SPY", "QQQ")},
        "spy_trend": trend(y["daily"].get("SPY")),
        "errors": errors,
    }
    os.makedirs(OUT, exist_ok=True)
    day = now.strftime("%Y-%m-%d")
    with open(os.path.join(OUT, f"morning_{day}.json"), "w") as f:
        json.dump({"saved_pt": snap["saved_pt"], "snapshots": [snap]}, f)
    rows = [{"symbol": s, **q} for s, q in y["quotes"].items()]
    pd.DataFrame(rows).to_csv(os.path.join(OUT, f"morning_{day}.csv"), index=False)
    print(f"wrote morning_{day}: {len(sq)} schwab quotes, {len(y['quotes'])} yahoo quotes, {len(errors)} errors")


if __name__ == "__main__":
    main()
