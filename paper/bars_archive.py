"""Bar archive (added 2026-12-17, owner request): saves the 5-minute and 1-minute stock bars (with volume) that the paper trader reads live, so any entry / exit / VWAP / volume rule can be re-tested later.
RESEARCH DATA ONLY: market-data calls only, places no orders, never writes outside <data_dir>/bars/. Login = the repo's SCHWAB_* secrets through paper/schwab_client.py (never printed).

Files (branch paper-data, folder bars/), one file per trading day, regular session only, bar_utc = bar START in UTC (ISO):
  m5_<day>.csv.gz   5-minute bars: whole S&P 500 (daily mode) or the 49 research stocks (backfill goes as far back as Schwab serves)
  m1_<day>.csv.gz   1-minute bars: the 49 research stocks plus every stock that signalled today (st_picks_<day>.csv)
  manifest.json     what was saved: per kind the earliest and latest day, rows, and what Schwab refused (so the limit of the history is on record)

Modes (python paper/bars_archive.py <data_dir> <cells_dir> daily|backfill [days]):
  daily      after the close: today's 5-min bars for the whole S&P 500 (about 500 calls) + today's 1-min bars for the 49 + signalled stocks (about 100 calls). Re-running is safe (merged, de-duplicated).
  backfill   one-off: the 49 stocks' 5-min and 1-min bars as far back as Schwab serves (1-min is asked back 10 days at a time until Schwab returns nothing three times in a row),
             plus 5-min bars of the whole S&P 500 for the last `days` calendar days (default 45).
Pace: the client waits about 0.55 s per request (about 110 a minute, under Schwab's 120): run it only when the paper trader is not running."""
import ast
import datetime as dt
import gzip
import io
import json
import os
import re
import sys
import time
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "paper"))

PT, ET = ZoneInfo("America/Los_Angeles"), ZoneInfo("America/New_York")
COLS = ["ticker", "bar_utc", "open", "high", "low", "close", "volume"]


def list_from_cell(path, name):
    """The module-level list `name = [...]` of the frozen trader cell, read without running it."""
    for node in ast.parse(open(path, encoding="utf-8").read()).body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == name for t in node.targets):
            return [str(x) for x in ast.literal_eval(node.value)]
    raise SystemExit(f"{name} not found in {path}")


def parse(js, ticker):
    """Schwab candles -> rows for the regular session only (9:30-16:00 ET by bar start)."""
    rows = []
    for c in (js or {}).get("candles") or []:
        try:
            t = dt.datetime.fromtimestamp(c["datetime"] / 1000, dt.timezone.utc)
            e = t.astimezone(ET)
            m = e.hour * 60 + e.minute
            if 570 <= m < 960:
                rows.append((ticker, t.strftime("%Y-%m-%dT%H:%M:%SZ"), c["open"], c["high"], c["low"], c["close"], int(c.get("volume") or 0)))
        except Exception:
            continue
    return rows


def et_day(bar_utc):
    return dt.datetime.strptime(bar_utc, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).astimezone(ET).strftime("%Y-%m-%d")


def read_day(path):
    if not os.path.exists(path):
        return {}
    out = {}
    with gzip.open(path, "rt") as f:
        next(f, None)
        for line in f:
            p = line.rstrip("\n").split(",")
            if len(p) == 7:
                out[(p[0], p[1])] = tuple(p)
    return out


def write_day(path, rows):
    buf = io.StringIO()
    buf.write(",".join(COLS) + "\n")
    for k in sorted(rows, key=lambda k: (k[1], k[0])):
        buf.write(",".join(str(x) for x in rows[k]) + "\n")
    tmp = path + ".tmp"
    with gzip.GzipFile(tmp, "wb", mtime=0) as gz:
        gz.write(buf.getvalue().encode())
    os.replace(tmp, path)


class Archive:
    def __init__(self, data_dir):
        self.dir = os.path.join(data_dir, "bars")
        os.makedirs(self.dir, exist_ok=True)
        self.mf_path = os.path.join(self.dir, "manifest.json")
        try:
            self.mf = json.load(open(self.mf_path))
        except Exception:
            self.mf = {}
        self.new = {"m5": {}, "m1": {}}          # kind -> day -> {(ticker, bar_utc): row}

    def add(self, kind, rows):
        for r in rows:
            self.new[kind].setdefault(et_day(r[1]), {})[(r[0], r[1])] = tuple(str(x) for x in r)

    def save(self):
        for kind, days in self.new.items():
            for day, rows in days.items():
                p = os.path.join(self.dir, f"{kind}_{day}.csv.gz")
                merged = read_day(p)
                merged.update(rows)
                write_day(p, merged)
            if days:
                have = sorted(re.findall(rf"{kind}_(\d{{4}}-\d\d-\d\d)\.csv\.gz", " ".join(os.listdir(self.dir))))
                m = self.mf.setdefault(kind, {})
                m.update(earliest=have[0], latest=have[-1], days=len(have))
        self.mf["updated_pt"] = dt.datetime.now(PT).strftime("%Y-%m-%d %H:%M")
        json.dump(self.mf, open(self.mf_path, "w"), indent=1, sort_keys=True)


def fetch(client, ticker, freq, start, end):
    r = client._hist(ticker.replace("-", "/"), "minute", freq, start, end, False)
    if getattr(r, "status_code", 200) != 200:
        return None
    return parse(r.json(), ticker)


def daily(client, arc, sp500, research, day):
    d0 = dt.datetime.combine(day, dt.time(0, 0), ET)
    d1 = d0 + dt.timedelta(days=1)
    t0 = time.time()
    n5 = bad5 = 0
    for tk in sp500:
        rows = fetch(client, tk, 5, d0, d1)
        if rows is None:
            bad5 += 1
        else:
            arc.add("m5", rows)
            n5 += len(rows)
    sig = set()
    p = os.path.join(os.path.dirname(arc.dir), "paper", f"st_picks_{day}.csv")
    if os.path.exists(p):
        import csv
        sig = {r["ticker"] for r in csv.DictReader(open(p))}
    n1 = bad1 = 0
    for tk in list(research) + sorted(sig - set(research)):
        rows = fetch(client, tk, 1, d0, d1)
        if rows is None:
            bad1 += 1
        else:
            arc.add("m1", rows)
            n1 += len(rows)
    arc.mf.setdefault("daily_log", {})[str(day)] = dict(m5_rows=n5, m5_failed=bad5, m1_rows=n1, m1_failed=bad1, signalled=len(sig), seconds=round(time.time() - t0))
    print(f"daily {day}: 5-min rows {n5} (failed {bad5} of {len(sp500)} stocks); 1-min rows {n1} (failed {bad1}); {len(sig)} signalled stocks; {time.time() - t0:.0f} s", flush=True)
    return n5


def backfill(client, arc, sp500, research, days):
    now = dt.datetime.now(dt.timezone.utc)
    log = arc.mf.setdefault("backfill_log", {})
    # 1-minute: back 10 days at a time until three empty or refused chunks in a row (per ticker the same limit applies, so the first ticker finds it, the rest use it)
    limit_days, first = None, True
    for tk in research:
        k, empty, refused = 0, 0, 0
        while True:
            if limit_days is not None and k * 10 >= limit_days:
                break
            e1, s1 = now - dt.timedelta(days=10 * k), now - dt.timedelta(days=10 * (k + 1))
            rows = fetch(client, tk, 1, s1, e1)
            k += 1
            if rows is None:
                refused += 1
                empty += 1
            elif not rows:
                empty += 1
            else:
                empty = 0
                arc.add("m1", rows)
            if empty >= 3 or k >= 30:
                break
        if first:
            limit_days = max(0, (k - empty)) * 10 + 10
            first = False
            log["m1_chunks_back_for_first_ticker"] = k - empty
            log["m1_refused_chunks_for_first_ticker"] = refused
        print(f"1-min {tk}: {k} chunks asked, last {empty} empty", flush=True)
    # 5-minute: the 49 stocks back 30 days at a time, until three empty chunks (cap about 330 days)
    for tk in research:
        k, empty = 0, 0
        while k < 11:
            e1, s1 = now - dt.timedelta(days=30 * k), now - dt.timedelta(days=30 * (k + 1))
            rows = fetch(client, tk, 5, s1, e1)
            k += 1
            if not rows:
                empty += 1
                if empty >= 3:
                    break
            else:
                empty = 0
                arc.add("m5", rows)
        print(f"5-min {tk}: {k} chunks asked", flush=True)
    # 5-minute for the whole S&P 500, last `days` days, one call per stock
    bad = 0
    for tk in sp500:
        if tk in research:
            continue
        rows = fetch(client, tk, 5, now - dt.timedelta(days=days), now)
        if rows is None:
            bad += 1
        else:
            arc.add("m5", rows)
    log["sp500_5min_days"] = days
    log["sp500_5min_failed"] = bad
    log["done_pt"] = dt.datetime.now(PT).strftime("%Y-%m-%d %H:%M")
    print(f"backfill done; S&P 500 stocks refused: {bad}", flush=True)


def backfill1m(client, arc, sp500, research, days):
    """1-minute bars for the whole S&P 500 for the last `days` calendar days (10-day chunks, one call per chunk per stock).
    The 49 research stocks already have theirs from the main backfill, so they are skipped."""
    now = dt.datetime.now(dt.timezone.utc)
    log = arc.mf.setdefault("backfill_log", {})
    bad, done = 0, 0
    for tk in sp500:
        if tk in research:
            continue
        failed = False
        k = 0
        while k * 10 < days:
            e1 = now - dt.timedelta(days=10 * k)
            s1 = now - dt.timedelta(days=min(10 * (k + 1), days))
            rows = fetch(client, tk, 1, s1, e1)
            k += 1
            if rows is None:
                failed = True
            elif rows:
                arc.add("m1", rows)
        bad += failed
        done += 1
    log["sp500_1min_days"] = days
    log["sp500_1min_stocks"] = done
    log["sp500_1min_failed"] = bad
    log["sp500_1min_done_pt"] = dt.datetime.now(PT).strftime("%Y-%m-%d %H:%M")
    print(f"1-min S&P 500 backfill done: {done} stocks, {bad} with refused chunks", flush=True)


def main(argv):
    data_dir, cells_dir, mode = argv[1], argv[2], argv[3]
    days = int(argv[4]) if len(argv) > 4 else 45
    cell = os.path.join(cells_dir, "colab_paper_trader.py")
    sp500 = [t for t in list_from_cell(cell, "SP500") if "." not in t]
    research = list_from_cell(cell, "TICKERS")
    import schwab_client
    client = schwab_client.SchwabREST()
    arc = Archive(data_dir)
    if mode == "daily":
        day = dt.datetime.now(PT).date()
        if day.weekday() >= 5:
            print("weekend: nothing to archive")
            return 0
        if daily(client, arc, sp500, research, day) == 0:
            print("no 5-min bars came back (market holiday or Schwab refused): nothing written")
            return 0
    elif mode == "backfill":
        backfill(client, arc, sp500, research, days)
    elif mode == "backfill1m":
        backfill1m(client, arc, sp500, research, days)
    else:
        raise SystemExit("mode must be daily, backfill or backfill1m")
    arc.save()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
