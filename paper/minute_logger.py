"""1-minute logger for the option positions the paper trader holds (added 2026-12-16). RESEARCH DATA ONLY: places no orders, never writes
positions.json, never changes the trader, the rule sets or the Alpaca sender. It runs in its own daemon thread and catches everything.

Why: to learn when an option that is in profit is about to give the gain back in the next 5-10 minutes, from the 1-minute trend of the stock
and how it agrees with the 5- and 15-minute trend. quotes_<day>.csv has only 5-minute snapshots; this adds 1-minute data.

Which contracts: every contract OPEN in any rule set of positions.json (rows until 13:00 PT), and every contract a rule set ENTERED TODAY
(filled; the trader's own 'no fill' does not count) even after all sets have closed it (rows until 12:45 PT, state = closed), so what the
option did after the exit is on record.
Every minute (about 5 s after the minute turns) from 06:30 to 13:00 PT:
  * Batched quote calls of 40 symbols (as the trader does), at most 2: open contracts + their stocks + SPY + QQQ first, then closed ones.
  * 1-minute bars of the stocks, fetched incrementally (only the new bars since the last one stored), at most HIST_PER_CYCLE stocks a minute,
    stalest first; stocks held by the priority rule sets (P0f, P2f, ST1, ST2 and today's selector choice) count as 2 minutes staler, so they
    are refreshed about every minute while no other stock falls far behind; a stock held only by closed contracts counts as 2 minutes
    fresher (lowest priority). A stock whose newest completed bar is stored is not fetched.
  * Peak bid between the trader's 5-minute checks: peak_bid_win is the highest bid seen in the current window, which ends at the next
    5-minute mark (peak_win_end; the trader checks at about :25 s past each mark, our row at :05 s precedes it). So "up $50 at 08:12,
    gone by the 08:15 check" shows as peak_bid_win / peak_bid_win_pt / peak_bid_win_usd on the 08:12-08:15 rows.
  * The trader's VWAP-stop inputs at each check, read from its own quotes_<day>.csv (local file, NO API call): chk_pt, chk_bid, chk_stock
    (the close of the 5-minute bar it read), chk_vwap (VWAP of today's 5-minute bars), chk_mcol (momentum colour) and chk_vwap_margin_pct
    (side * (stock / vwap - 1) * 100; below 0 = the VWAP stop fires). vwap_margin_pct is the same margin from our 1-minute bars, every minute,
    so a stop that would have fired between two checks is visible. The trader writes a check only for contracts still open.
  * SPY and QQQ: last price in every quote call; their 1-minute bars come in the sweep below (saves the budget for the traded stocks).
  * 13:01-13:05 PT: a sweep completes the day's bars (06:30-12:59) for every stock seen today plus SPY and QQQ, within the same budget.
Hard cap: MAX_CALLS_PER_MIN calls in any 60 s (default 6). Any non-200 answer, 429 or network error -> no calls for 60 s, doubling to 10 min.
No contracts to track -> no calls at all. Rows of closed contracts carry the option quote and the peak only (stock features blank: the
raw bars file has the stock's whole day anyway), to keep the file small.

Outputs (in the paper folder, pushed with everything else by run_daily's pusher):
  minute_<day>.csv          one row per tracked contract per minute (COLUMNS below; features from COMPLETED 1-minute bars only)
  minute_bars_<day>.csv.gz  raw regular-session 1-minute OHLCV of every tracked stock (bar_pt = bar START, PT); appended as small gzip
                            members, so earlier bytes never change (git stores the appends as small deltas)
Restart-safe: on start it reads both files back; a row is keyed by (minute, contract) and a bar by (stock, minute), so nothing is written
twice, whether the job restarted or a second process runs the same minute (a lock file stops two loggers on one machine). A cut-off last
line or gzip member is repaired. A changed column list goes to minute_<day>_2.csv instead of mixing layouts.
Switches: MINUTE_LOG=0 (environment) turns it off; a file minute_halt.txt in the paper folder (e.g. committed to paper-data) stops it within a minute. Weekends and the holiday list: does not start."""
import csv
import datetime as dt
import gzip
import hashlib
import io
import json
import os
import re
import tempfile
import threading
from collections import deque
from zoneinfo import ZoneInfo

try:
    import fcntl
except ImportError:                       # not on Linux: the in-process guard still works
    fcntl = None

PT = ZoneInfo("America/Los_Angeles")
UTC = dt.timezone.utc
START_T, ROWS_END_T, END_T = dt.time(6, 30), dt.time(13, 0), dt.time(13, 5)
CLOSED_UNTIL_T = dt.time(12, 45)                                     # contracts every rule set has closed: rows until 12:45 PT
QUOTE_CHUNK, QUOTE_CHUNKS_MAX = 40, 2                                # the trader also asks for 40 symbols per quote call
SESSION_OPEN, SESSION_CLOSE = dt.time(6, 30), dt.time(13, 0)          # regular session, bar starts 06:30..12:59
OFFSET_S = 5                                                         # run 5 s after the minute turns, so the bar just closed is published
MAX_CALLS_PER_MIN = 6                                                # 1 quote + up to 5 price-history calls; trader + S&P scan use ~70/min of 120
HIST_PER_CYCLE = 5
PRIORITY_HEADSTART_S = 120
CLOSED_HANDICAP_S = 120
BACKOFF_MIN_S, BACKOFF_429_S, BACKOFF_MAX_S = 60, 120, 600
HALT_FILE = "minute_halt.txt"                                       # kill switch: this file in the paper folder stops the logger within a minute
PRIORITY_SETS = ("P0f", "P2f", "ST1", "ST2")
MARKET = ("SPY", "QQQ")
OPEN_STATUSES = ("open",)
MAX_ENTRY_AGE_DAYS = 7                                               # an 'open' entry older than this is treated as stale data, not tracked
HOLIDAYS = {"2026-12-25", "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31", "2027-06-18", "2027-07-05", "2027-09-06",
            "2027-11-25", "2027-12-24"}

COLUMNS = ["ts_pt", "symbol", "underlying", "side", "entry_day", "entry_px", "entry_pt", "pri_sets", "n_sets", "state", "first_exit_pt",
           "opt_bid", "opt_ask", "opt_mark", "opt_last", "opt_volume", "opt_delta", "opt_iv", "opt_ret_pct",
           "peak_win_end", "peak_bid_win", "peak_bid_win_pt", "peak_bid_win_usd",
           "stock_last", "spy_last", "qqq_last",
           "bar_pt", "stock_1m_open", "stock_1m_high", "stock_1m_low", "stock_1m_close", "stock_1m_volume", "bar_age_s",
           "slope_1m_3", "slope_1m_5", "vwap", "close_vs_vwap_pct",
           "m5_open", "m5_close", "m5_prev_close", "m15_open", "m15_close", "m15_prev_close", "slope_5m_3", "slope_15m_3",
           "vol_vs_avg20", "trend_agree",
           "vwap_margin_pct", "chk_pt", "chk_bid", "chk_stock", "chk_vwap", "chk_mcol", "chk_vwap_margin_pct"]
FEATURE_COLUMNS = COLUMNS[COLUMNS.index("bar_pt"):COLUMNS.index("trend_agree") + 1]
CHECK_COLUMNS = COLUMNS[COLUMNS.index("vwap_margin_pct"):]
BAR_COLUMNS = ["underlying", "bar_pt", "open", "high", "low", "close", "volume"]

_RUNNING = {}
_RUNNING_LOCK = threading.Lock()


# ---------------------------------------------------------------- small helpers
def _num(v):
    try:
        x = float(v)
        return x if x == x and abs(x) != float("inf") else None
    except (TypeError, ValueError):
        return None


def _r(x, nd=4):
    return "" if x is None else round(x, nd)


def _int(v):
    x = _num(v)
    return "" if x is None else int(x)


def _norm(sym):
    return re.sub(r"\s+", "", str(sym or "")).upper()


def api_symbol(ticker):
    return str(ticker).replace("-", "/")              # Yahoo style BRK-B -> Schwab BRK/B (same as tester.schwab.symbol_for)


def slope_pct(vals):
    """Least-squares slope of the values, in % of the last value per bar (None if fewer than 2 values)."""
    n = len(vals)
    if n < 2 or not vals[-1]:
        return None
    mx = (n - 1) / 2
    my = sum(vals) / n
    den = sum((i - mx) ** 2 for i in range(n))
    return sum((i - mx) * (v - my) for i, v in enumerate(vals)) / den / vals[-1] * 100


def _sign(x):
    return 0 if not x else (1 if x > 0 else -1)


def session_bounds(day):
    o = dt.datetime.combine(day, SESSION_OPEN, PT)
    c = dt.datetime.combine(day, SESSION_CLOSE, PT)
    return int(o.timestamp()), int(c.timestamp())


def is_trading_day(day):
    return day.weekday() < 5 and day.isoformat() not in HOLIDAYS


def priority_sets(paper_dir, day):
    """P0f/P2f/ST1/ST2 plus today's selector choice (and its member twins), the sets the Alpaca sender may mirror."""
    s = set(PRIORITY_SETS)
    try:
        c = json.load(open(os.path.join(paper_dir, "selector_chosen.json")))
        if isinstance(c, dict) and str(c.get("valid_for")) == str(day):
            for x in c.get("chosen") or []:
                s.add(str(x))
                for m in (c.get("members") or {}).get(x) or []:
                    s.add(str(m))
    except Exception:
        pass
    return s


def tracked_contracts(positions, day, prio):
    """{contract symbol: info} for every contract open in at least one rule set, plus every contract a rule set entered (filled) TODAY,
    also after all sets closed it. state = open / closed; n_sets = sets holding it now; pri_sets = priority sets that entered it.
    Tolerates any odd entry (skipped, never raises)."""
    acc = {}
    if not isinstance(positions, list):
        return acc
    today = day.isoformat()
    oldest = (day - dt.timedelta(days=MAX_ENTRY_AGE_DAYS)).isoformat()
    for p in positions:
        try:
            if not isinstance(p, dict):
                continue
            sym, tk = p.get("symbol"), p.get("ticker")
            if not isinstance(sym, str) or not sym.strip() or not isinstance(tk, str) or not tk.strip():
                continue
            pday = str(p.get("day") or "")[:10]
            if pday and (pday > today or pday < oldest):
                continue
            open_sets, filled, exits = set(), set(), []
            vs = p.get("vars")
            if isinstance(vs, dict):
                for vn, v in vs.items():
                    if not isinstance(v, dict):
                        continue
                    t, st = str(vn).split(" ")[0], v.get("status")
                    if st in OPEN_STATUSES:
                        open_sets.add(t); filled.add(t)
                    elif st == "closed" and v.get("exit_px") is not None:         # exit_px None = the trader's own 'no fill': never held
                        filled.add(t)
                        xp = str(v.get("exit_pt") or "")
                        if xp.startswith(today) and re.match(r"\d\d:\d\d", xp[11:16]):
                            exits.append(xp[11:16])
            elif p.get("status") in OPEN_STATUSES:
                open_sets.add("?"); filled.add("?")
            if not open_sets and not (filled and pday == today):
                continue
            key = sym.strip()
            c = acc.get(key)
            if c is None or pday > c["entry_day"]:
                side = str(p.get("side") or "").upper()
                new = dict(symbol=key, underlying=tk.strip().upper(), side=side if side in ("CALL", "PUT") else "", entry_day=pday,
                           entry_px=_num(p.get("entry_px")), entry_pt=str(p.get("entry_pt") or ""), _open=set(), _filled=set(), _exits=[])
                if c is not None:
                    new["_open"], new["_filled"], new["_exits"] = c["_open"], c["_filled"], c["_exits"]
                c = acc[key] = new
            c["_open"] |= open_sets
            c["_filled"] |= filled
            c["_exits"] += exits
        except Exception:
            continue
    for c in acc.values():
        c["state"] = "open" if c["_open"] else "closed"
        c["n_sets"] = len(c["_open"])
        c["pri_sets"] = ";".join(sorted(x for x in c["_filled"] if x in prio))
        c["first_exit_pt"] = min(c["_exits"]) if c["_exits"] else ""
    return acc


open_contracts = tracked_contracts            # old name


def win_end(hm):
    """'HH:MM' -> the trader check this minute precedes: the next 5-minute mark, or this minute if it is one (our row runs at :05 s,
    the trader's check at about :25 s)."""
    x = int(hm[:2]) * 60 + int(hm[3:5])
    e = -(-x // 5) * 5
    return f"{e // 60:02d}:{e % 60:02d}"


class TraderChecks:
    """The trader's own 5-minute check log quotes_<day>.csv (pt,symbol,bid,ask,mark,stock,vwap,mcol): the exact inputs of its VWAP stop.
    Read only and incrementally (only complete new lines); a local file, so no API call. Columns are found by name."""

    def __init__(self, path):
        self.path, self.pos, self.cols, self.last = path, 0, None, {}

    def refresh(self):
        try:
            size = os.path.getsize(self.path)
        except OSError:
            return
        if size < self.pos:                                                  # file was rewritten: start over
            self.pos, self.cols, self.last = 0, None, {}
        if size == self.pos:
            return
        with open(self.path, "rb") as fh:
            fh.seek(self.pos)
            data = fh.read()
        cut = data.rfind(b"\n") + 1
        if not cut:
            return
        self.pos += cut
        for row in csv.reader(data[:cut].decode("utf-8", "replace").splitlines()):
            if not row:
                continue
            if "symbol" in row and "pt" in row:
                self.cols = {c: i for i, c in enumerate(row)}
                continue
            if self.cols is None:
                continue
            g = lambda k: row[self.cols[k]] if k in self.cols and self.cols[k] < len(row) else ""      # noqa: E731
            sym = _norm(g("symbol"))
            if sym:
                self.last[sym] = dict(pt=g("pt")[:5], bid=_num(g("bid")), stock=_num(g("stock")), vwap=_num(g("vwap")), mcol=g("mcol"))


class Budget:
    """At most `per_min` calls in any 60 s window (clock = now_fn, so tests can run at accelerated time)."""

    def __init__(self, per_min, now_fn):
        self.per_min, self.now_fn, self.q = per_min, now_fn, deque()

    def take(self):
        t = self.now_fn().timestamp()
        while self.q and t - self.q[0] >= 60:
            self.q.popleft()
        if len(self.q) >= self.per_min:
            return False
        self.q.append(t)
        return True


def features(bars, now_ts):
    """Features from the COMPLETED 1-minute bars of one stock (list of (t, o, h, l, c, v) sorted by t). Empty dict if no bars.
    _dir is the stock's direction on 1 / 5 / 15 minutes (each -1, 0 or +1); trend_agree(f, side) turns it into the trade's view."""
    if not bars:
        return {}
    t, o, h, l, c, v = bars[-1]
    closes = [b[4] for b in bars]
    f = {"bar_pt": dt.datetime.fromtimestamp(t, PT).strftime("%H:%M"), "stock_1m_open": o, "stock_1m_high": h, "stock_1m_low": l,
         "stock_1m_close": c, "stock_1m_volume": int(v), "bar_age_s": int(now_ts - (t + 60))}
    f["slope_1m_3"] = slope_pct(closes[-3:]) if len(closes) >= 3 else None
    f["slope_1m_5"] = slope_pct(closes[-5:]) if len(closes) >= 5 else None
    pv = sum((b[2] + b[3] + b[4]) / 3 * b[5] for b in bars)
    vol = sum(b[5] for b in bars)
    f["vwap"] = pv / vol if vol > 0 else None
    f["close_vs_vwap_pct"] = (c / f["vwap"] - 1) * 100 if f["vwap"] else None
    o0 = session_bounds(dt.datetime.fromtimestamp(t, PT).date())[0]
    for m, tag in ((5, "m5"), (15, "m15")):
        buckets = {}
        for b in bars:                                         # bucket -> [open, close], buckets anchored at 06:30 PT
            k = (b[0] - o0) // (60 * m)
            if k not in buckets:
                buckets[k] = [b[1], b[4]]
            else:
                buckets[k][1] = b[4]
        ks = sorted(buckets)
        cur = ks[-1]
        f[f"{tag}_open"], f[f"{tag}_close"] = buckets[cur]
        f[f"{tag}_prev_close"] = buckets[ks[-2]][1] if len(ks) >= 2 else None
        tail = [buckets[k][1] for k in ks[-3:]]
        f[f"slope_{m}m_3"] = slope_pct(tail) if len(tail) >= 3 else None
    prev = [b[5] for b in bars[-21:-1]]
    f["vol_vs_avg20"] = v / (sum(prev) / len(prev)) if len(prev) >= 5 and sum(prev) > 0 else None
    m5 = f["m5_close"] - (f["m5_prev_close"] if f["m5_prev_close"] is not None else f["m5_open"])
    m15 = f["m15_close"] - (f["m15_prev_close"] if f["m15_prev_close"] is not None else f["m15_open"])
    f["_dir"] = (_sign(f["slope_1m_3"]), _sign(m5), _sign(m15))
    return f


def trend_agree(f, side):
    """-3..+3: how many of the 1-, 5- and 15-minute moves go the trade's way (CALL wants up, PUT wants down) minus how many go against it."""
    d = 1 if side == "CALL" else -1 if side == "PUT" else 0
    return d * sum(f["_dir"]) if d and f.get("_dir") else None


# ---------------------------------------------------------------- the logger
class MinuteLogger:
    def __init__(self, paper_dir, day, client, log, now_fn, max_calls=MAX_CALLS_PER_MIN, hist_per_cycle=HIST_PER_CYCLE):
        self.dir, self.day, self.client, self.log, self.now_fn = paper_dir, day, client, log, now_fn
        self.hist_per_cycle = hist_per_cycle
        self.budget = Budget(max_calls, now_fn)
        self.rows_path = os.path.join(paper_dir, f"minute_{day}.csv")
        self.bars_path = os.path.join(paper_dir, f"minute_bars_{day}.csv.gz")
        self.so, self.sc = session_bounds(day)
        self.keys = set()                     # (ts_pt, symbol) already written
        self.bars = {}                        # underlying -> {bar start epoch: (t, o, h, l, c, v)}
        self.written = {}                     # underlying -> last bar start written to the bars file
        self.last_fetch = {}                  # underlying -> epoch of the last price-history call
        self.seen = set()                     # every stock tracked today (for the 13:01 sweep)
        self.block_until, self.backoff = 0.0, 0
        self.last_pos, self.prio = [], set(PRIORITY_SETS)
        self.errs, self.calls, self.rows_n, self.idle_logged = {}, 0, 0, False
        self.peak = {}                        # contract -> [window end 'HH:MM', peak bid, 'HH:MM' of the peak]
        self.checks = TraderChecks(os.path.join(paper_dir, f"quotes_{day}.csv"))

    def peak_update(self, sym, hm, bid):
        w = win_end(hm)
        st = self.peak.get(sym)
        if st is None or st[0] != w:
            st = self.peak[sym] = [w, None, ""]
        if bid is not None and (st[1] is None or bid > st[1]):
            st[1], st[2] = bid, hm
        return st

    # ----- logging that never floods the job log and never prints secrets (only error type / status codes)
    def err(self, kind, msg):
        n = self.errs[kind] = self.errs.get(kind, 0) + 1
        if n <= 3 or n % 30 == 0:
            self.log(f"minute logger: {kind}: {msg} (x{n})")

    # ----- resume from what is already on disk
    def load(self):
        os.makedirs(self.dir, exist_ok=True)
        if os.path.exists(self.rows_path):
            with open(self.rows_path, "rb+") as fh:                         # a line cut off by a crash is dropped
                data = fh.read()
                if data and not data.endswith(b"\n"):
                    cut = data.rfind(b"\n") + 1
                    fh.truncate(cut)
                    data = data[:cut]
            lines = data.decode("utf-8", "replace").splitlines()
            if lines and lines[0].split(",") != COLUMNS:
                self.log(f"minute logger: {os.path.basename(self.rows_path)} has another column layout; writing to a _2 file")
                self.rows_path = self.rows_path[:-4] + "_2.csv"
                return self.load()
            ib = COLUMNS.index("opt_bid")
            for row in csv.reader(lines[1:]):
                if len(row) >= 3:
                    self.keys.add((row[0], row[1]))
                    self.seen.add(row[2])
                if len(row) == len(COLUMNS):                                 # rebuild the peak-bid windows
                    self.peak_update(row[1], row[0][11:16], _num(row[ib]))
        if os.path.exists(self.bars_path):
            good, broken = [], False
            try:
                with gzip.open(self.bars_path, "rt") as fh:
                    for line in fh:
                        good.append(line)
            except (EOFError, OSError, gzip.BadGzipFile):
                broken = True
            rows = []
            for line in good:
                p = line.rstrip("\n").split(",")
                if len(p) != len(BAR_COLUMNS) or p[0] == "underlying" or not line.endswith("\n"):
                    continue
                try:
                    t = int(dt.datetime.strptime(f"{self.day} {p[1]}", "%Y-%m-%d %H:%M").replace(tzinfo=PT).timestamp())
                    b = (t, float(p[2]), float(p[3]), float(p[4]), float(p[5]), float(p[6]))
                except ValueError:
                    continue
                rows.append((p[0], b))
            for u, b in rows:
                self.bars.setdefault(u, {})[b[0]] = b
                self.written[u] = max(self.written.get(u, 0), b[0])
                if u not in MARKET:
                    self.seen.add(u)
            if broken:                                                       # rewrite the good part atomically
                self.log("minute logger: bars file had a cut-off tail; repaired")
                buf = io.StringIO()
                buf.write(",".join(BAR_COLUMNS) + "\n")
                for u, b in sorted(rows, key=lambda x: (x[1][0], x[0])):
                    buf.write(self._bar_line(u, b))
                tmp = self.bars_path + ".tmp"
                with open(tmp, "wb") as fh, gzip.GzipFile(fileobj=fh, mode="wb", mtime=0) as gz:
                    gz.write(buf.getvalue().encode())
                os.replace(tmp, self.bars_path)
        if self.keys or self.written:
            self.log(f"minute logger: resumed ({len(self.keys)} rows, {sum(len(v) for v in self.bars.values())} bars already on disk)")

    # ----- inputs
    def read_contracts(self):
        pp = os.path.join(self.dir, "positions.json")
        try:
            with open(pp) as fh:
                self.last_pos = json.load(fh)
        except FileNotFoundError:
            self.last_pos = []
        except (ValueError, OSError):                   # the trader was writing the file at this moment: use the last good read
            pass
        return open_contracts(self.last_pos, self.day, self.prio)

    def blocked(self, now):
        return now.timestamp() < self.block_until

    def fail(self, now, code, what):
        self.backoff = min(BACKOFF_MAX_S, max(BACKOFF_429_S if code == 429 else BACKOFF_MIN_S, self.backoff * 2))
        self.block_until = now.timestamp() + self.backoff
        self.err(f"{what} failed", f"HTTP {code}; pausing all calls for {self.backoff} s")

    def call(self, now, what, fn, *a, **k):
        """One budgeted API call. Returns the JSON dict, or None (budget used up, back-off, error)."""
        if self.blocked(now) or not self.budget.take():
            return None
        self.calls += 1
        try:
            r = fn(*a, **k)
            code = getattr(r, "status_code", 0)
            js = r.json() if code == 200 else None
        except Exception as e:
            self.fail(now, 0, f"{what} ({type(e).__name__})")
            return None
        if code != 200 or not isinstance(js, dict):
            self.fail(now, code, what)
            return None
        self.backoff = 0
        return js

    # ----- bars
    def need_bars(self, u, now_ts, upto=None):
        last_done = min((now_ts // 60) * 60 - 60, self.sc - 60) if upto is None else upto      # newest bar start that should be complete
        have = max(self.bars.get(u, {}) or [0])
        return have < last_done and now_ts - self.last_fetch.get(u, 0) >= 50

    def fetch_bars(self, now, u):
        now_ts = int(now.timestamp())
        have = self.bars.get(u) or {}
        start = max(self.so, (max(have) - 120) if have else self.so)                # small overlap; duplicates are merged by bar time
        self.last_fetch[u] = now_ts
        js = self.call(now, "price history", self.client.get_price_history_every_minute, api_symbol(u),
                       start_datetime=dt.datetime.fromtimestamp(start, UTC), end_datetime=now.astimezone(UTC),
                       need_extended_hours_data=False)
        if js is None:
            return False
        d = self.bars.setdefault(u, {})
        for cd in js.get("candles") or []:
            try:
                t = int(cd["datetime"]) // 1000
                if not (self.so <= t < self.sc) or t + 60 > now_ts or t % 60:
                    continue                                                        # outside the session, the bar still forming, or off-grid
                d[t] = (t, float(cd["open"]), float(cd["high"]), float(cd["low"]), float(cd["close"]), float(cd.get("volume") or 0))
            except (KeyError, TypeError, ValueError):
                continue
        return True

    def update_bars(self, now, order, upto=None):
        now_ts = int(now.timestamp())
        n = 0
        for u in order:
            if n >= self.hist_per_cycle or self.blocked(now):
                break
            if not self.need_bars(u, now_ts, upto):
                continue
            n += 1
            if not self.fetch_bars(now, u):
                break

    def _bar_line(self, u, b):
        return f"{u},{dt.datetime.fromtimestamp(b[0], PT):%H:%M},{_r(b[1])},{_r(b[2])},{_r(b[3])},{_r(b[4])},{int(b[5])}\n"

    def write_bars(self):
        new = []
        for u, d in self.bars.items():
            w = self.written.get(u, 0)
            for t in sorted(d):
                if t > w:
                    new.append((t, u, d[t]))
        if not new:
            return
        new.sort()
        buf = io.StringIO()
        if not os.path.exists(self.bars_path) or os.path.getsize(self.bars_path) == 0:
            buf.write(",".join(BAR_COLUMNS) + "\n")
        for t, u, b in new:
            buf.write(self._bar_line(u, b))
        with open(self.bars_path, "ab") as fh, gzip.GzipFile(fileobj=fh, mode="wb", mtime=0) as gz:
            gz.write(buf.getvalue().encode())
        for t, u, b in new:
            self.written[u] = max(self.written.get(u, 0), t)

    def newest(self, u):
        return max(self.bars.get(u) or [0])

    def sorted_bars(self, u):
        d = self.bars.get(u) or {}
        return [d[t] for t in sorted(d)]

    # ----- one minute
    def cycle(self, now):
        contracts = self.read_contracts()     # open ones and the ones entered today
        for c in contracts.values():
            self.seen.add(c["underlying"])
        if now.time() <= ROWS_END_T:
            if contracts:
                self.idle_logged = False
                self.minute_rows(now, contracts)
            elif not self.idle_logged:
                self.idle_logged = True
                self.log(f"minute logger: no open or entered-today positions at {now:%H:%M} PT; idle (no API calls)")
        elif self.seen:
            self.sweep(now)

    def minute_rows(self, now, contracts):
        ts, hm = now.strftime("%Y-%m-%d %H:%M"), now.strftime("%H:%M")
        late = now.replace(second=0, microsecond=0).time() > CLOSED_UNTIL_T              # the 12:45 row itself is kept
        todo = [s for s, c in contracts.items() if (ts, s) not in self.keys and not (late and c["state"] == "closed")]
        if not todo or self.blocked(now):
            return
        op = [s for s in todo if contracts[s]["state"] == "open"]
        cl = [s for s in todo if contracts[s]["state"] != "open"]
        u_open = sorted({contracts[s]["underlying"] for s in op})
        u_closed = sorted({contracts[s]["underlying"] for s in cl} - set(u_open))
        syms = []
        for x in op + [api_symbol(u) for u in u_open] + list(MARKET) + cl + [api_symbol(u) for u in u_closed]:
            if x not in syms:
                syms.append(x)
        q = {}
        for i in range(0, min(len(syms), QUOTE_CHUNK * QUOTE_CHUNKS_MAX), QUOTE_CHUNK):
            js = self.call(now, "quotes", self.client.get_quotes, syms[i:i + QUOTE_CHUNK])
            if js is None:
                if i == 0:
                    return                                                  # no quotes at all this minute: no rows
                break
            q.update({_norm(k): (v.get("quote") or {}) for k, v in js.items() if isinstance(v, dict)})
        pri = {contracts[s]["underlying"] for s in op if contracts[s]["pri_sets"]}

        def stale_key(u):                    # stalest bars first; priority stocks count 2 min staler, closed-only stocks 2 min fresher
            return (self.newest(u) - (PRIORITY_HEADSTART_S if u in pri else 0) + (CLOSED_HANDICAP_S if u in u_closed else 0),
                    self.last_fetch.get(u, 0))
        self.update_bars(now, sorted(u_open + u_closed, key=stale_key))       # SPY/QQQ bars: 13:01 sweep only
        self.write_bars()
        self.checks.refresh()
        now_ts = now.timestamp()
        feats = {u: features(self.sorted_bars(u), now_ts) for u in u_open}
        spy, qqq = _num(q.get("SPY", {}).get("lastPrice")), _num(q.get("QQQ", {}).get("lastPrice"))
        buf = io.StringIO()
        w = csv.writer(buf, lineterminator="\n")
        new_file = not os.path.exists(self.rows_path) or os.path.getsize(self.rows_path) == 0
        if new_file:
            w.writerow(COLUMNS)
        for s in todo:
            c = contracts[s]
            is_open = c["state"] == "open"
            oq, sq = q.get(_norm(s), {}), q.get(_norm(api_symbol(c["underlying"])), {})
            mark, bid = _num(oq.get("mark")), _num(oq.get("bidPrice"))
            ret = (mark / c["entry_px"] - 1) * 100 if mark is not None and c["entry_px"] else None
            iv = _num(oq.get("volatility"))
            pk = self.peak_update(s, hm, bid)
            pk_usd = (pk[1] - c["entry_px"]) * 100 if pk[1] is not None and c["entry_px"] else None
            row = {"ts_pt": ts, "symbol": s, "underlying": c["underlying"], "side": c["side"], "entry_day": c["entry_day"],
                   "entry_px": _r(c["entry_px"]), "entry_pt": c["entry_pt"], "pri_sets": c["pri_sets"], "n_sets": c["n_sets"],
                   "state": c["state"], "first_exit_pt": c["first_exit_pt"],
                   "opt_bid": _r(bid), "opt_ask": _r(_num(oq.get("askPrice"))), "opt_mark": _r(mark),
                   "opt_last": _r(_num(oq.get("lastPrice"))), "opt_volume": _int(oq.get("totalVolume")),
                   "opt_delta": _r(_num(oq.get("delta"))), "opt_iv": _r(iv, 2), "opt_ret_pct": _r(ret, 2),
                   "peak_win_end": pk[0], "peak_bid_win": _r(pk[1]), "peak_bid_win_pt": pk[2], "peak_bid_win_usd": _r(pk_usd, 2),
                   "stock_last": _r(_num(sq.get("lastPrice"))), "spy_last": _r(spy), "qqq_last": _r(qqq)}
            if is_open:
                f = dict(feats.get(c["underlying"]) or {})
                f["trend_agree"] = trend_agree(f, c["side"])
                for k in FEATURE_COLUMNS:
                    v = f.get(k)
                    row[k] = v if isinstance(v, (str, int)) and not isinstance(v, bool) else _r(v, 4 if "pct" not in k and "slope" not in k else 3)
                d = 1 if c["side"] == "CALL" else -1 if c["side"] == "PUT" else 0
                if d and f.get("close_vs_vwap_pct") is not None:
                    row["vwap_margin_pct"] = _r(d * f["close_vs_vwap_pct"], 3)
                ck = self.checks.last.get(_norm(s))
                if ck:
                    row.update(chk_pt=ck["pt"], chk_bid=_r(ck["bid"]), chk_stock=_r(ck["stock"]), chk_vwap=_r(ck["vwap"]), chk_mcol=ck["mcol"])
                    if d and ck["stock"] is not None and ck["vwap"]:
                        row["chk_vwap_margin_pct"] = _r(d * (ck["stock"] / ck["vwap"] - 1) * 100, 3)
            w.writerow([row.get(k, "") for k in COLUMNS])
        with open(self.rows_path, "a") as fh:
            fh.write(buf.getvalue())
        for s in todo:
            self.keys.add((ts, s))
        self.rows_n += len(todo)

    def sweep(self, now):
        """13:01-13:05 PT: complete 06:30-12:59 bars for every stock seen today and SPY/QQQ (for the after-exit part of the study)."""
        order = sorted(self.seen, key=lambda u: self.last_fetch.get(u, 0)) + list(MARKET)
        self.update_bars(now, order, upto=self.sc - 60)
        self.write_bars()


def _lock(paper_dir):
    """Machine-wide lock (a second process on the same runner gets None). Kept outside the git folder."""
    if fcntl is None:
        return True
    p = os.path.join(tempfile.gettempdir(), "minute_logger_" + hashlib.sha1(os.path.abspath(paper_dir).encode()).hexdigest()[:12] + ".lock")
    fh = open(p, "w")
    try:
        fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return fh
    except OSError:
        fh.close()
        return None


def _default_client():
    import minute_schwab
    return minute_schwab.MinuteSchwab()


def start(paper_dir, day, stop_event, log=print, client=None, now_fn=None, wait_fn=None,
          max_calls=MAX_CALLS_PER_MIN, hist_per_cycle=HIST_PER_CYCLE):
    """Start the logger thread; returns the thread or None. Never raises (any problem is logged and the logger simply does not run)."""
    key = lk = None
    try:
        if os.environ.get("MINUTE_LOG", "1").strip() == "0":
            log("minute logger: OFF (MINUTE_LOG=0)"); return None
        day = dt.date.fromisoformat(str(day)[:10])
        if not is_trading_day(day):
            log(f"minute logger: {day} is not a trading day; not started"); return None
        now_fn = now_fn or (lambda: dt.datetime.now(PT))
        wait_fn = wait_fn or stop_event.wait
        key = os.path.abspath(paper_dir)
        with _RUNNING_LOCK:
            if _RUNNING.get(key):
                log("minute logger: already running in this process; not started twice"); return None
            lk = _lock(paper_dir)
            if lk is None:
                log("minute logger: another process holds the lock; not started"); return None
            _RUNNING[key] = True
        lg = MinuteLogger(paper_dir, day, client if client is not None else _default_client(), log, now_fn, max_calls, hist_per_cycle)
        lg.prio = priority_sets(paper_dir, day)
    except Exception as e:
        try:
            _release(key, lk)
            log(f"##[error]minute logger: could not start ({type(e).__name__}: {str(e)[:150]}); trader unaffected")
        except Exception:
            pass
        return None

    def loop():
        try:
            try:
                lg.load()
            except Exception as e:
                lg.err("resume", f"{type(e).__name__}: {str(e)[:120]}")
            log(f"minute logger: ON for {day} ({max_calls} calls/min cap, priority sets {','.join(sorted(lg.prio))})")
            while not stop_event.is_set():
                now = now_fn()
                if now.date() != day or now.time() >= END_T:
                    break
                if os.path.exists(os.path.join(paper_dir, HALT_FILE)):
                    log(f"minute logger: {HALT_FILE} found; stopped (no more API calls today)")
                    break
                if now.time() >= START_T:
                    try:
                        lg.cycle(now)
                    except Exception as e:
                        lg.err("cycle error", f"{type(e).__name__}: {str(e)[:120]}")
                nxt = now.replace(second=0, microsecond=0) + dt.timedelta(minutes=1, seconds=OFFSET_S)
                if wait_fn(max(1.0, (nxt - now_fn()).total_seconds())):
                    break
            log(f"minute logger: stopped at {now_fn():%H:%M} PT ({lg.rows_n} rows this run, {lg.calls} API calls)")
        except Exception as e:
            try:
                log(f"minute logger: stopped by {type(e).__name__}: {str(e)[:120]}")
            except Exception:
                pass
        finally:
            _release(key, lk)

    th = threading.Thread(target=loop, daemon=True, name="minute-logger")
    th.start()
    return th


def _release(key, lk):
    try:
        with _RUNNING_LOCK:
            if key:
                _RUNNING.pop(key, None)
        if lk not in (None, True):
            lk.close()
    except Exception:
        pass
