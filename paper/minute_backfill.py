"""One-off backfill of 1-minute STOCK bars for past paper trades (added 2026-12-16), so the first 'will the gain be given back in 5-10 minutes'
study can use real 1-minute bars for trades that were logged only every 5 minutes. Market data only: no orders, no positions.json writes.

For every (ticker, day) in trades.csv (and, if given, positions.json) between --from and --to, plus SPY and QQQ on each of those days, it asks
Schwab for that day's regular-session 1-minute bars (06:30-12:59 PT) with ONE call per ticker-day, and writes
    <out_dir>/<day>/<TICKER>.csv.gz     bar_pt (bar START, PT), open, high, low, close, volume
    <out_dir>/manifest.csv              ticker, day, bars, first_bar, last_bar, status
Files already present are skipped (re-running only fills what is missing). gzip mtime is fixed, so identical data gives identical bytes.

Schwab history depth for 1-minute bars is limited (its documentation speaks of roughly 48 days; it can be shorter): a day it has nothing for is
recorded in the manifest as 'no data' and the script carries on. Pacing: one call per --pause seconds (default 1.0, ~60 a minute, half the
account's 120/min), 429 -> wait and retry up to 4 times, 401 -> stop (login problem; never forces a token refresh, never prints a secret).
To stay out of the live trader's way it refuses to run between 05:30 and 13:15 PT on weekdays unless --force is given.

Usage: python paper/minute_backfill.py <trades.csv> <out_dir> [--from 2026-12-07] [--to 2026-12-15] [--positions positions.json] [--force]"""
import argparse
import csv
import datetime as dt
import gzip
import io
import json
import os
import sys
import time
from zoneinfo import ZoneInfo

PT = ZoneInfo("America/Los_Angeles")
UTC = dt.timezone.utc
MARKET = ("SPY", "QQQ")
QUIET_START, QUIET_END = dt.time(5, 30), dt.time(13, 15)
MANIFEST_COLS = ["ticker", "day", "bars", "first_bar", "last_bar", "status"]


def ticker_days(trades_csv, d0, d1, positions=None):
    pairs = set()
    with open(trades_csv, newline="") as fh:
        for r in csv.DictReader(fh):
            d, t = str(r.get("day") or "")[:10], str(r.get("ticker") or "").strip().upper()
            if t and d0 <= d <= d1:
                pairs.add((t, d))
    if positions and os.path.exists(positions):
        try:
            for p in json.load(open(positions)):
                d, t = str(p.get("day") or "")[:10], str(p.get("ticker") or "").strip().upper()
                if t and d0 <= d <= d1:
                    pairs.add((t, d))
        except Exception as e:
            print(f"positions file not used ({type(e).__name__})")
    for d in sorted({d for _, d in pairs}):
        for m in MARKET:
            pairs.add((m, d))
    return sorted(pairs, key=lambda x: (x[1], x[0]))


def session(day):
    d = dt.date.fromisoformat(day)
    return dt.datetime.combine(d, dt.time(6, 30), PT), dt.datetime.combine(d, dt.time(13, 0), PT)


def fetch(client, ticker, day, pause, sleep=time.sleep):
    """Returns (bars, status). bars = sorted list of (bar_start_pt, o, h, l, c, v) inside the regular session."""
    o, c = session(day)
    for attempt in range(4):
        try:
            r = client.get_price_history_every_minute(ticker.replace("-", "/"), start_datetime=o.astimezone(UTC), end_datetime=c.astimezone(UTC),
                                                      need_extended_hours_data=False)
            code = r.status_code
            js = r.json() if code == 200 else {}
        except Exception as e:
            code, js = 0, {}
            print(f"  {ticker} {day}: {type(e).__name__}")
        sleep(pause)
        if code == 200:
            break
        if code == 401:
            return None, "login rejected (HTTP 401)"
        if code in (0, 429, 500, 502, 503, 504, 598, 599):
            sleep(10 * (attempt + 1))
            continue
        return [], f"HTTP {code}"
    else:
        return [], f"still failing (HTTP {code})"
    bars = {}
    lo, hi = int(o.timestamp()), int(c.timestamp())
    for cd in (js or {}).get("candles") or []:
        try:
            t = int(cd["datetime"]) // 1000
            if lo <= t < hi and t % 60 == 0:
                bars[t] = (t, float(cd["open"]), float(cd["high"]), float(cd["low"]), float(cd["close"]), float(cd.get("volume") or 0))
        except (KeyError, TypeError, ValueError):
            continue
    out = [bars[t] for t in sorted(bars)]
    return out, ("ok" if len(out) >= 300 else "partial" if out else "no data (older than Schwab's 1-minute history, or no trading)")


def write_gz(path, bars):
    buf = io.StringIO()
    buf.write("bar_pt,open,high,low,close,volume\n")
    for t, o, h, l, c, v in bars:
        buf.write(f"{dt.datetime.fromtimestamp(t, PT):%H:%M},{round(o, 4)},{round(h, 4)},{round(l, 4)},{round(c, 4)},{int(v)}\n")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "wb") as fh, gzip.GzipFile(fileobj=fh, mode="wb", mtime=0, filename="") as gz:
        gz.write(buf.getvalue().encode())
    os.replace(tmp, path)


def run(trades_csv, out_dir, d0, d1, client, positions=None, pause=1.0, sleep=time.sleep, log=print):
    pairs = ticker_days(trades_csv, d0, d1, positions)
    man_path = os.path.join(out_dir, "manifest.csv")
    man = {}
    if os.path.exists(man_path):
        for r in csv.DictReader(open(man_path, newline="")):
            man[(r["ticker"], r["day"])] = r
    log(f"backfill: {len(pairs)} ticker-days {d0}..{d1}")
    n_calls = 0
    for t, d in pairs:
        path = os.path.join(out_dir, d, f"{t}.csv.gz")
        if os.path.exists(path) and man.get((t, d), {}).get("status") == "ok":
            continue
        bars, status = fetch(client, t, d, pause, sleep)
        n_calls += 1
        if bars is None:
            log(f"backfill: STOP: {status}")
            break
        if bars:
            write_gz(path, bars)
        man[(t, d)] = dict(ticker=t, day=d, bars=len(bars), status=status,
                           first_bar=f"{dt.datetime.fromtimestamp(bars[0][0], PT):%H:%M}" if bars else "",
                           last_bar=f"{dt.datetime.fromtimestamp(bars[-1][0], PT):%H:%M}" if bars else "")
        log(f"  {d} {t}: {len(bars)} bars ({status})")
    os.makedirs(out_dir, exist_ok=True)
    with open(man_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=MANIFEST_COLS, lineterminator="\n")
        w.writeheader()
        for k in sorted(man, key=lambda k: (k[1], k[0])):
            w.writerow({c: man[k].get(c, "") for c in MANIFEST_COLS})
    ok = sum(1 for r in man.values() if r.get("status") == "ok")
    log(f"backfill: {n_calls} calls; {ok}/{len(man)} ticker-days complete; manifest {man_path}")
    return man


def main(argv=None, now=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("trades_csv"); ap.add_argument("out_dir")
    ap.add_argument("--from", dest="d0", default="2026-12-07"); ap.add_argument("--to", dest="d1", default="2026-12-15")
    ap.add_argument("--positions"); ap.add_argument("--pause", type=float, default=1.0); ap.add_argument("--force", action="store_true")
    a = ap.parse_args(argv)
    for d in (a.d0, a.d1):
        dt.date.fromisoformat(d)                          # rejects anything that is not YYYY-MM-DD
    now = now or dt.datetime.now(PT)
    if not a.force and now.weekday() < 5 and QUIET_START <= now.time() < QUIET_END:
        print(f"{now:%H:%M} PT on a weekday: the live paper trader is using the Schwab rate limit; run after 13:15 PT (or pass --force)")
        return 2
    sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
    import minute_schwab
    man = run(a.trades_csv, a.out_dir, a.d0, a.d1, minute_schwab.MinuteSchwab(), a.positions, a.pause)
    return 0 if man else 1


if __name__ == "__main__":
    sys.exit(main())
