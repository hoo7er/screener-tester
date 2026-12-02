"""Real-time 5- and 15-minute bars from the Schwab market-data API (price history), used BEFORE Yahoo (which is delayed) whenever the three
secrets below are set. Without them, or when anything goes wrong for a ticker, the tester falls back to Yahoo exactly as before, so this module can never stop a run.

Secrets (GitHub: Settings -> Secrets and variables -> Actions):
    SCHWAB_APP_KEY, SCHWAB_APP_SECRET   your Schwab developer app
    SCHWAB_REFRESH_TOKEN                the refresh token from your Schwab login (Schwab expires it after 7 days: re-authorise weekly and update this secret)

Not verified against the live API from the build environment (no access to Schwab there), so every response is sanity-checked before use:
a ticker whose bars do not look like start-of-bar 09:30 ET regular-session bars is dropped and read from Yahoo instead.
"""
import base64
import json
import os
import re
import time

import pandas as pd
import requests

from . import core

TOKEN_URL = "https://api.schwabapi.com/v1/oauth/token"
HISTORY_URL = "https://api.schwabapi.com/marketdata/v1/pricehistory"
CHAINS_URL = "https://api.schwabapi.com/marketdata/v1/chains"
PAUSE = float(os.environ.get("SCHWAB_PAUSE", "0.55"))       # about 110 requests a minute (Schwab allows 120)
TIMEOUT = 25
_tok = {"value": None, "exp": 0.0}


class SchwabError(Exception):
    pass


def available():
    return all(os.environ.get(k) for k in ("SCHWAB_APP_KEY", "SCHWAB_APP_SECRET", "SCHWAB_REFRESH_TOKEN"))


def clean_refresh(raw):
    """Tolerates the usual paste mistakes: spaces / newline, surrounding quotes, the whole token JSON (also quoted and escaped, or a Python dict), or the field name + value."""
    s = (raw or "").strip()
    for _ in range(3):                                           # undo quoting / escaping layers: "\"{...}\"" -> {...} -> dict
        if s[:1] in "\"'{[":
            try:
                v = json.loads(s)
            except Exception:
                break
            if isinstance(v, str):
                s = v.strip()
                continue
            if isinstance(v, dict):
                v = v["token"] if isinstance(v.get("token"), dict) else v
                s = str(v.get("refresh_token", ""))
        break
    m = re.search(r'refresh_token\\*["\']?\s*[:=]\s*\\*["\']?([^"\'\\\s,}]+)', s)   # a paste that includes the field name (and maybe neighbouring fields)
    if m:
        return m.group(1)
    f = re.match(r'\s*["\']([^"\']+)["\']', s)                       # the value copied together with everything after it: "TOKEN", "access_token": ...
    if f:
        return f.group(1)
    return s.strip().strip("\"'").strip()


def shape(raw):
    """Safe description of the secret for the log (never the value itself)."""
    s = raw or ""
    c = clean_refresh(s)
    return (f"length {len(c)}" + (", had surrounding spaces/newline" if s != s.strip() else "") + (", had quotes" if s.strip()[:1] in "\"'" else "")
            + (", was a JSON object" if s.strip().startswith("{") else "") + (", contains a space inside" if " " in c else ""))


def access_token(force=False):
    """30-minute access token from the refresh token (cached in memory). Never prints a secret."""
    if not force and _tok["value"] and time.time() < _tok["exp"] - 120:
        return _tok["value"]
    key, secret, rt_raw = (os.environ[k] for k in ("SCHWAB_APP_KEY", "SCHWAB_APP_SECRET", "SCHWAB_REFRESH_TOKEN"))
    key, secret, rt = key.strip(), secret.strip(), clean_refresh(rt_raw)
    basic = base64.b64encode(f"{key}:{secret}".encode()).decode()
    r = requests.post(TOKEN_URL, headers={"Authorization": f"Basic {basic}", "Content-Type": "application/x-www-form-urlencoded"},
                      data={"grant_type": "refresh_token", "refresh_token": rt}, timeout=TIMEOUT)
    if r.status_code != 200:
        err = ""
        try:
            err = str(r.json().get("error", ""))[:40]
        except Exception:
            pass
        hint = " (the refresh token expired or was revoked: re-authorise and update SCHWAB_REFRESH_TOKEN)" if err == "invalid_grant" else \
               " (check SCHWAB_APP_KEY / SCHWAB_APP_SECRET)" if err == "invalid_client" else ""
        if err == "unsupported_token_type":
            hint = f" (the SCHWAB_REFRESH_TOKEN value is not accepted as a refresh token; it is {shape(rt_raw)}. Copy the refresh_token field, not access_token or id_token)"
        raise SchwabError(f"token request failed: HTTP {r.status_code} {err}{hint}")
    j = r.json()
    _tok["value"], _tok["exp"] = j["access_token"], time.time() + float(j.get("expires_in", 1800))
    return _tok["value"]


def symbol_for(ticker):
    return ticker.replace("-", "/")            # Yahoo style BRK-B -> Schwab BRK/B


def history(ticker, minutes, days):
    """Regular-hours bars of `minutes` length for the last `days` calendar days, as the OHLCV frame core.regular_et gives for Yahoo (ET index = bar START)."""
    end = int(time.time() * 1000)
    params = dict(symbol=symbol_for(ticker), frequencyType="minute", frequency=minutes, startDate=end - int(days * 86400 * 1000), endDate=end,
                  needExtendedHoursData="false", needPreviousClose="false")
    for attempt in range(3):
        r = requests.get(HISTORY_URL, params=params, headers={"Authorization": f"Bearer {access_token(force=attempt == 1)}", "Accept": "application/json"}, timeout=TIMEOUT)
        if r.status_code == 200:
            break
        if r.status_code == 401 and attempt == 0:
            continue                                            # token went stale: refresh once and retry
        if r.status_code == 429:
            time.sleep(5 * (attempt + 1))
            continue
        raise SchwabError(f"{ticker}: HTTP {r.status_code}")
    else:
        raise SchwabError(f"{ticker}: still failing after retries")
    candles = (r.json() or {}).get("candles") or []
    if not candles:
        raise SchwabError(f"{ticker}: no candles")
    d = pd.DataFrame(candles)
    d.index = pd.to_datetime(d["datetime"], unit="ms", utc=True)
    d = d.rename(columns={"open": "Open", "high": "High", "low": "Low", "close": "Close", "volume": "Volume"})
    return core.regular_et(d[["Open", "High", "Low", "Close", "Volume"]].astype(float))


def looks_right(d, minutes):
    """Guard against a different timestamp convention (e.g. bar END): most full days must start at 09:30 ET and every bar must sit on the interval grid."""
    if d is None or len(d) < 10:
        return False
    mins = d.index.hour * 60 + d.index.minute - 570
    if (mins % minutes != 0).any():
        return False
    first = d.groupby(d.index.normalize()).apply(lambda g: g.index.hour[0] * 60 + g.index.minute[0])
    return float((first == 570).mean()) >= 0.8


def fetch(tickers, days, minutes):
    """{ticker: frame} for the tickers Schwab answered with sane bars. Stops early on an authorisation failure (never hammers a bad token)."""
    out, bad, t0 = {}, [], time.time()
    try:
        access_token()
    except Exception as e:
        print("Schwab:", str(e)[:200], "-> using Yahoo")
        return out
    for t in tickers:
        try:
            d = history(t, minutes, days)
            if looks_right(d, minutes):
                out[t] = d
            else:
                bad.append(t)
        except SchwabError as e:
            bad.append(t)
            if "token" in str(e):
                break
        except Exception as e:
            bad.append(t)
            print("Schwab:", t, type(e).__name__, str(e)[:80])
        time.sleep(PAUSE)
    last = max((d.index[-1] for d in out.values()), default=None)
    print(f"Schwab {minutes}m: {len(out)} of {len(tickers)} tickers in {time.time() - t0:.0f}s | newest bar start {last} | not used (Yahoo fills in): {bad[:8]}{'...' if len(bad) > 8 else ''}")
    return out


# ---------------- option chains (real-time bid / ask) ----------------
def _num(c, *names):
    for n in names:
        v = c.get(n)
        if v is not None:
            try:
                return float(v)
            except (TypeError, ValueError):
                pass
    return float("nan")


def parse_chain(js):
    """Schwab chain JSON -> {expiry 'YYYY-MM-DD': (calls_df, puts_df)} with the column names the quote logger already reads from Yahoo frames
    (strike, bid, ask, lastPrice, volume, openInterest, impliedVolatility, lastTradeDate) plus quoteTime (when Schwab stamped the bid/ask, UTC)."""
    out = {}
    for key, idx in (("callExpDateMap", 0), ("putExpDateMap", 1)):
        for ekey, strikes in (js.get(key) or {}).items():
            rows = []
            for sk, lst in (strikes or {}).items():
                for c in (lst if isinstance(lst, list) else [lst]):
                    iv = _num(c, "volatility")
                    qt, tt = _num(c, "quoteTimeInLong"), _num(c, "tradeTimeInLong")
                    rows.append(dict(strike=_num(c, "strikePrice") if _num(c, "strikePrice") == _num(c, "strikePrice") else float(sk),
                                     bid=_num(c, "bid", "bidPrice"), ask=_num(c, "ask", "askPrice"), lastPrice=_num(c, "last", "lastPrice"),
                                     volume=_num(c, "totalVolume"), openInterest=_num(c, "openInterest"),
                                     impliedVolatility=iv / 100 if iv == iv and iv >= 0 else float("nan"),
                                     lastTradeDate=pd.to_datetime(tt, unit="ms", utc=True) if tt == tt and tt > 0 else pd.NaT,
                                     quoteTime=pd.to_datetime(qt, unit="ms", utc=True) if qt == qt and qt > 0 else pd.NaT))
            if rows:
                out.setdefault(str(ekey).split(":")[0], [None, None])[idx] = pd.DataFrame(rows)
    return {e: tuple(v) for e, v in out.items()}


def option_chain(ticker, from_date, to_date, strike_count=21):
    """All expiries from `from_date` to `to_date` (dates), `strike_count` strikes either side of the money, calls and puts: {expiry: (calls, puts)}."""
    params = dict(symbol=symbol_for(ticker), contractType="ALL", strikeCount=strike_count, includeUnderlyingQuote="false", strategy="SINGLE",
                  fromDate=str(from_date), toDate=str(to_date))
    for attempt in range(3):
        r = requests.get(CHAINS_URL, params=params, headers={"Authorization": f"Bearer {access_token(force=attempt == 1)}", "Accept": "application/json"}, timeout=TIMEOUT)
        if r.status_code == 200:
            break
        if r.status_code == 401 and attempt == 0:
            continue
        if r.status_code == 429:
            time.sleep(5 * (attempt + 1))
            continue
        raise SchwabError(f"{ticker}: chains HTTP {r.status_code}")
    else:
        raise SchwabError(f"{ticker}: chains still failing after retries")
    out = parse_chain(r.json() or {})
    if not out:
        raise SchwabError(f"{ticker}: no option chain")
    time.sleep(PAUSE)
    return out
