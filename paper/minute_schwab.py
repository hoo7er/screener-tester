"""1-minute price history for the minute logger and the one-off backfill (added 2026-12-16). ADDITIVE: subclasses schwab_client.SchwabREST
and changes nothing in it, so the paper trader's client behaves exactly as before.

Differences from SchwabREST._get, on purpose:
  * ONE try per call (no internal retry/sleep): the caller owns the call budget and the back-off, so a 429 can never turn into 4 extra calls.
  * Shorter timeout (10 s) so a hung request cannot stall the logger for long.
  * Never forces a token refresh: it uses the shared cached access token (tester.schwab.access_token(), refreshed only when it is about to
    expire, exactly like the trader's own calls). A 401 is reported back as a status code and the caller backs off.
  * Network errors come back as status 599, an unreadable body as 598. Nothing here prints; no token or key is ever logged.
Schwab's pricehistory endpoint takes frequencyType=minute with frequency 1, 5, 10, 15 or 30; SchwabREST._hist already builds that request
(symbol, frequencyType, frequency, startDate/endDate in epoch ms, needExtendedHoursData), so the new method only passes frequency 1."""
import requests

import schwab_client
from schwab_client import BASE, SchwabREST, _Resp

TIMEOUT_S = 10


class MinuteSchwab(SchwabREST):
    def _get(self, path, params):
        params = {k: v for k, v in params.items() if v is not None}
        try:
            r = requests.get(f"{BASE}/{path}", params=params, timeout=TIMEOUT_S,
                             headers={"Authorization": f"Bearer {schwab_client._s.access_token()}", "Accept": "application/json"})
        except requests.RequestException:
            return _Resp({}, 599)
        if r.status_code != 200:
            return _Resp({}, r.status_code)
        try:
            return _Resp(r.json() or {})
        except ValueError:
            return _Resp({}, 598)

    def get_price_history_every_minute(self, symbol, start_datetime=None, end_datetime=None, need_extended_hours_data=False, **kw):
        return self._hist(symbol, "minute", 1, start_datetime, end_datetime, need_extended_hours_data)
