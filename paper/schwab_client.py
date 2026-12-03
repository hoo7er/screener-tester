"""Minimal stand-in for the schwab-py client, so the Colab cells (paper trader, morning snapshot, options logger) run unchanged on GitHub Actions.
Market data only -- it has NO order methods. Login = the repo's existing secrets (SCHWAB_APP_KEY, SCHWAB_APP_SECRET, SCHWAB_REFRESH_TOKEN) through
tester.schwab.access_token, which never prints a secret. Schwab expires the refresh token after 7 days: re-authorise weekly and update the secret.
The module name contains 'schwab' and the object has get_quotes, so the cells detect it exactly like a schwab-py client (LIB = 'schwab-py')."""
import time
import datetime as dt

import requests

from tester import schwab as _s

BASE = "https://api.schwabapi.com/marketdata/v1"


class _Resp:
    def __init__(self, js, status=200):
        self._js, self.status_code = js, status

    def json(self):
        return self._js


class _ContractType:
    CALL, PUT, ALL = "CALL", "PUT", "ALL"


class _Options:
    ContractType = _ContractType


def _ms(t):
    if t is None:
        return None
    if isinstance(t, dt.date) and not isinstance(t, dt.datetime):
        t = dt.datetime.combine(t, dt.time())
    return int(t.timestamp() * 1000)


def _enum(v):
    return getattr(v, "value", v)


class SchwabREST:
    Options = _Options

    def _get(self, path, params):
        params = {k: v for k, v in params.items() if v is not None}
        for attempt in range(4):
            r = requests.get(f"{BASE}/{path}", params=params, timeout=_s.TIMEOUT,
                             headers={"Authorization": f"Bearer {_s.access_token(force=attempt == 1)}", "Accept": "application/json"})
            if r.status_code == 200:
                time.sleep(_s.PAUSE)
                return _Resp(r.json() or {})
            if r.status_code == 401 and attempt == 0:
                continue
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(4 * (attempt + 1))
                continue
            break
        print(f"Schwab {path}: HTTP {r.status_code}", flush=True)
        return _Resp({}, r.status_code)

    # --- quotes ---
    def get_quotes(self, symbols, **kw):
        syms = [symbols] if isinstance(symbols, str) else list(symbols)
        return self._get("quotes", {"symbols": ",".join(syms)})

    # --- price history (start / end like schwab-py; minute bars need no periodType, daily needs periodType=year) ---
    def _hist(self, symbol, ftype, freq, start, end, ext, ptype=None):
        end = end or dt.datetime.now(dt.timezone.utc)
        return self._get("pricehistory", {"symbol": symbol, "periodType": ptype, "frequencyType": ftype, "frequency": freq,
                                          "startDate": _ms(start), "endDate": _ms(end),
                                          "needExtendedHoursData": "true" if ext else "false", "needPreviousClose": "false"})

    def get_price_history_every_five_minutes(self, symbol, start_datetime=None, end_datetime=None, need_extended_hours_data=False, **kw):
        return self._hist(symbol, "minute", 5, start_datetime, end_datetime, need_extended_hours_data)

    def get_price_history_every_fifteen_minutes(self, symbol, start_datetime=None, end_datetime=None, need_extended_hours_data=False, **kw):
        return self._hist(symbol, "minute", 15, start_datetime, end_datetime, need_extended_hours_data)

    def get_price_history_every_thirty_minutes(self, symbol, start_datetime=None, end_datetime=None, need_extended_hours_data=False, **kw):
        return self._hist(symbol, "minute", 30, start_datetime, end_datetime, need_extended_hours_data)

    def get_price_history_every_day(self, symbol, start_datetime=None, end_datetime=None, **kw):
        return self._hist(symbol, "daily", 1, start_datetime, end_datetime, False, ptype="year")

    # --- option chains ---
    def get_option_chain(self, symbol, contract_type=None, strike_count=None, from_date=None, to_date=None, **kw):
        return self._get("chains", {"symbol": symbol, "contractType": _enum(contract_type) or "ALL", "strikeCount": strike_count,
                                    "fromDate": str(from_date) if from_date else None, "toDate": str(to_date) if to_date else None,
                                    "includeUnderlyingQuote": "true", "strategy": "SINGLE"})

    # --- market hours (used by the runner's holiday gate) ---
    def equity_open(self, day):
        js = self._get("markets/equity", {"date": day.isoformat()}).json()

        def find(o):
            if isinstance(o, dict):
                if "isOpen" in o:
                    return bool(o["isOpen"])
                for v in o.values():
                    r = find(v)
                    if r is not None:
                        return r
            return None
        return find(js)
