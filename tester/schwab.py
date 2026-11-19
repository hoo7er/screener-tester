"""Charles Schwab market-data client (price history). Read-only: it never touches an account or places orders.

Credentials come ONLY from environment variables (GitHub Actions Secrets). Never put them in a file in this repo:
    SCHWAB_APP_KEY, SCHWAB_APP_SECRET, SCHWAB_REFRESH_TOKEN

Schwab refresh tokens expire about every 7 days and can only be renewed by logging in through a browser (the same OAuth
flow you used in Colab). When that happens `AUTH_FAILED` becomes True, the callers fall back to Yahoo, and the workflow
is made to FAIL at the end of the run so GitHub e-mails you that it is time to re-authorize.
"""
import base64
import os
import time

import pandas as pd
import requests

TOKEN_URL = "https://api.schwabapi.com/v1/oauth/token"
HIST_URL = "https://api.schwabapi.com/marketdata/v1/pricehistory"
MAX_DAYS = int(os.environ.get("SCHWAB_MAX_DAYS", "45"))     # minute-bar lookback Schwab allows: VERIFY against the current API docs
PAUSE = 0.55                                               # seconds between calls (Schwab allows about 120 requests a minute)

AUTH_FAILED = False


class SchwabAuthError(Exception):
    pass


_tok = {"access": None, "exp": 0.0}


def configured():
    return all(os.environ.get(k) for k in ("SCHWAB_APP_KEY", "SCHWAB_APP_SECRET", "SCHWAB_REFRESH_TOKEN"))


def symbol(t):
    return t.replace("-", "/")          # class shares: BRK-B -> BRK/B (check against Schwab's symbology if you add such tickers)


def _fail(msg):
    global AUTH_FAILED
    AUTH_FAILED = True
    raise SchwabAuthError(msg)


def access_token(force=False):
    if not force and _tok["access"] and time.time() < _tok["exp"] - 60:
        return _tok["access"]
    if not configured():
        _fail("Schwab credentials are not set")
    key, sec, rt = (os.environ[k] for k in ("SCHWAB_APP_KEY", "SCHWAB_APP_SECRET", "SCHWAB_REFRESH_TOKEN"))
    auth = base64.b64encode(f"{key}:{sec}".encode()).decode()
    r = requests.post(TOKEN_URL, headers={"Authorization": f"Basic {auth}", "Content-Type": "application/x-www-form-urlencoded"},
                      data={"grant_type": "refresh_token", "refresh_token": rt}, timeout=20)
    if r.status_code in (400, 401):
        _fail(f"Schwab refused the refresh token (HTTP {r.status_code}): it has probably expired, re-authorize")
    r.raise_for_status()
    j = r.json()
    _tok["access"], _tok["exp"] = j["access_token"], time.time() + int(j.get("expires_in", 1800))
    if j.get("refresh_token") and j["refresh_token"] != rt:
        print("NOTE: Schwab returned a NEW refresh token. Update the SCHWAB_REFRESH_TOKEN secret before the old one expires.")
    return _tok["access"]


def history(sym, minutes, days):
    """Regular-hours minute bars for one symbol -> DataFrame (Open, High, Low, Close, Volume) on a UTC DatetimeIndex (bar START)."""
    end = pd.Timestamp.now(tz="UTC")
    params = {"symbol": symbol(sym), "periodType": "day", "frequencyType": "minute", "frequency": minutes,
              "startDate": int((end - pd.Timedelta(days=min(days, MAX_DAYS))).timestamp() * 1000),
              "endDate": int(end.timestamp() * 1000), "needExtendedHoursData": "false", "needPreviousClose": "false"}
    for attempt in range(3):
        r = requests.get(HIST_URL, params=params, headers={"Authorization": f"Bearer {access_token(force=attempt == 1)}"}, timeout=25)
        if r.status_code == 401 and attempt < 2:
            continue                                  # access token expired: refresh and retry once
        if r.status_code == 429:
            time.sleep(5)
            continue
        if r.status_code == 401:
            _fail("Schwab rejected the access token")
        r.raise_for_status()
        c = r.json().get("candles", [])
        if not c:
            return None
        d = pd.DataFrame(c)
        d.index = pd.to_datetime(d["datetime"], unit="ms", utc=True)
        return d.rename(columns=str.capitalize)[["Open", "High", "Low", "Close", "Volume"]].sort_index()
    return None


def fetch_bars(tickers, minutes, days, regular_et):
    """{ticker: regular-hours ET frame}. `regular_et` is core.regular_et (passed in to avoid a circular import).
    Raises SchwabAuthError if the credentials stop working; single-ticker failures are skipped."""
    out = {}
    for t in tickers:
        try:
            h = history(t, minutes, days)
            if h is not None:
                d = regular_et(h)
                if len(d) >= 10:
                    out[t] = d
        except SchwabAuthError:
            raise
        except Exception as e:
            print("schwab fetch failed:", t, type(e).__name__, str(e)[:100])
        time.sleep(PAUSE)
    return out
