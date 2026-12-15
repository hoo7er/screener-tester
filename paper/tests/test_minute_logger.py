"""Tests for paper/minute_logger.py, paper/minute_backfill.py and paper/minute_schwab.py. Local only: fake Schwab client, fake clock, no network.
Run:  python paper/tests/test_minute_logger.py      (or: pytest paper/tests/test_minute_logger.py)
Every logger test runs a whole simulated morning (06:25-13:05 PT) in about a second: the logger thread drives a fake clock."""
import csv
import datetime as dt
import gzip
import json
import os
import shutil
import sys
import tempfile
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
sys.path[:0] = [PAPER, HERE]
import minute_logger as ml  # noqa: E402
import minute_backfill as mb  # noqa: E402
from fake_schwab import PT, Clock, FakeSchwab, FakeTrader, Resp, redate_sample  # noqa: E402

WED, FRI, SAT, XMAS = dt.date(2026, 12, 16), dt.date(2026, 12, 18), dt.date(2026, 12, 19), dt.date(2026, 12, 25)
BUDGET = ml.MAX_CALLS_PER_MIN
THREAD_ERRORS = []
threading.excepthook = lambda a: THREAD_ERRORS.append(f"{a.exc_type.__name__}: {a.exc_value}")


def at(day, hm, s=0):
    return dt.datetime.combine(day, dt.time(int(hm[:2]), int(hm[3:5]), s), PT)


def simulate(d, day=WED, t0="06:25", t1=None, plan=None, fail=None, garbage_at=(), client=None, drop=(), logs=None, spikes=None):
    """Run the logger thread from t0 until it stops by itself (13:05) or until t1 (stop event). Returns (client, logs, thread)."""
    stop = threading.Event()
    logs = [] if logs is None else logs
    hooks, trader = [], None
    if plan is not None:
        trader = FakeTrader(d, plan, garbage_at)
        hooks.append(trader)
    if t1:
        hooks.append(lambda now: stop.set() if now >= at(day, t1) else None)
    clock = Clock(at(day, t0), stop, hooks)
    cl = client or FakeSchwab(clock, day, fail=fail, drop_quotes=drop, spikes=spikes)
    if client is not None:
        cl.clock = clock
    if trader is not None:
        trader.price_fn = cl.price                 # the fake trader's 5-minute check log uses the same fake prices
    th = ml.start(d, day, stop, log=logs.append, client=cl, now_fn=clock.now, wait_fn=clock.wait)
    if th is not None:
        th.join(60)
        assert not th.is_alive(), "logger thread did not finish"
    return cl, logs, th


def read_rows(d, day=WED):
    with open(os.path.join(d, f"minute_{day}.csv"), newline="") as fh:
        return list(csv.reader(fh))


def read_bars(d, day=WED):
    with gzip.open(os.path.join(d, f"minute_bars_{day}.csv.gz"), "rt") as fh:
        return list(csv.reader(fh))


def max_calls_in_60s(calls):
    ts = sorted(c[0].timestamp() for c in calls)
    return max((sum(1 for u in ts if t <= u < t + 60) for t in ts), default=0)


def fresh_dir():
    return tempfile.mkdtemp(prefix="minlog_")


# ---------------------------------------------------------------- tests
def test_full_morning():
    d = fresh_dir()
    cl, logs, th = simulate(d, plan=redate_sample(WED))
    rows = read_rows(d)
    assert rows[0] == ml.COLUMNS, "header"
    body = rows[1:]
    assert len(body) > 500, len(body)
    assert all(len(r) == len(ml.COLUMNS) for r in body), "column count"
    keys = [(r[0], r[1]) for r in body]
    assert len(keys) == len(set(keys)), "duplicate rows"
    ix = {c: i for i, c in enumerate(ml.COLUMNS)}
    assert all(r[ix["opt_mark"]] != "" for r in body), "option mark missing"
    late = [r for r in body if r[0][11:] >= "07:00" and r[ix["state"]] == "open"]
    assert all(r[ix["stock_1m_close"]] != "" and r[ix["m15_open"]] != "" and r[ix["vwap"]] != "" for r in late), "features missing"
    assert all(int(r[ix["bar_age_s"]]) >= 0 for r in late), "a bar that was not complete yet was used"
    assert {r[ix["trend_agree"]] for r in late} <= {"-3", "-2", "-1", "0", "1", "2", "3"}
    assert any(r[ix["pri_sets"]] for r in body), "priority sets not marked"
    assert all(r[0][11:] <= "13:00" for r in body)
    # positions open at 07:59 in the real sample (e.g. the COHR PUT) are logged
    assert any(r[ix["underlying"]] == "COHR" for r in body)
    bars = read_bars(d)
    assert bars[0] == ml.BAR_COLUMNS
    bk = [(b[0], b[1]) for b in bars[1:]]
    assert len(bk) == len(set(bk)), "duplicate bars"
    per = {}
    for u, t in bk:
        per.setdefault(u, []).append(t)
    for u in ("SPY", "QQQ", "PLTR", "COHR"):
        assert len(per.get(u, [])) == 390 and min(per[u]) == "06:30" and max(per[u]) == "12:59", (u, len(per.get(u, [])))
    # the 13:01-13:05 sweep made every traded stock complete
    assert all(len(v) == 390 for v in per.values()), {u: len(v) for u, v in per.items() if len(v) != 390}
    mx = max_calls_in_60s(cl.calls)
    assert mx <= BUDGET, mx
    assert not THREAD_ERRORS, THREAD_ERRORS
    sz = os.path.getsize(os.path.join(d, f"minute_{WED}.csv")), os.path.getsize(os.path.join(d, f"minute_bars_{WED}.csv.gz"))
    print(f"   rows {len(body)}, contracts {len({r[1] for r in body})}, stocks {len(per)}, bars {len(bk)}; "
          f"API calls {len(cl.calls)} ({sum(1 for c in cl.calls if c[1] == 'quotes')} quotes), max {mx} in any 60 s (budget {BUDGET}); "
          f"files {sz[0] / 1024:.0f} KB csv, {sz[1] / 1024:.0f} KB bars.gz")
    shutil.copy(os.path.join(d, f"minute_{WED}.csv"), os.path.join(tempfile.gettempdir(), "minlog_reference.csv"))
    return d


def test_restart_no_duplicates():
    ref = fresh_dir()
    simulate(ref, plan=redate_sample(WED))
    ref_rows = read_rows(ref)
    d = fresh_dir()
    simulate(d, plan=redate_sample(WED), t1="09:00")                      # first job stops at 09:00 ...
    with open(os.path.join(d, f"minute_{WED}.csv"), "a") as fh:            # ... with a half-written line (killed mid-write)
        fh.write("2026-12-16 09:00,PLTR  2612")
    p = os.path.join(d, f"minute_bars_{WED}.csv.gz")
    data = open(p, "rb").read()
    open(p, "wb").write(data[:-9])                                         # ... and a cut-off gzip member
    logs = []
    cl, logs, _ = simulate(d, plan=redate_sample(WED), t0="08:50", logs=logs)   # second job overlaps 10 minutes
    rows = read_rows(d)
    keys = [(r[0], r[1]) for r in rows[1:]]
    assert len(keys) == len(set(keys)), "duplicates after restart"
    assert rows[0] == ml.COLUMNS and all(len(r) == len(ml.COLUMNS) for r in rows[1:])
    assert set(keys) == {(r[0], r[1]) for r in ref_rows[1:]}, "restart lost or added rows"
    same = [i for i, c in enumerate(ml.COLUMNS) if c not in ml.FEATURE_COLUMNS and c != "vwap_margin_pct"]   # bar freshness may differ
    a = {(r[0], r[1]): [r[i] for i in same] for r in rows[1:]}
    b = {(r[0], r[1]): [r[i] for i in same] for r in ref_rows[1:]}
    diff = [k for k in a if a[k] != b[k]]
    assert not diff, ("restart changed row content (quotes / peak / trader checks)", diff[:3], a[diff[0]] if diff else None, b[diff[0]] if diff else None)
    bars = read_bars(d)
    bk = [(b[0], b[1]) for b in bars[1:]]
    assert len(bk) == len(set(bk)), "duplicate bars after restart"
    assert any("resumed" in m for m in logs) and any("repaired" in m for m in logs), logs[:5]
    assert max_calls_in_60s(cl.calls) <= BUDGET
    print(f"   {len(keys)} rows after restart = uninterrupted run (incl. peak-bid windows and trader checks); no duplicates; cut-off line and gzip tail repaired")


def test_exceptions_never_escape():
    d = fresh_dir()
    boom = {"n": 0}
    real_cycle = ml.MinuteLogger.cycle

    def flaky_cycle(self, now):
        if now.strftime("%H:%M") in ("07:30", "11:11"):
            raise ZeroDivisionError("injected bug in cycle")
        return real_cycle(self, now)

    def fail(kind, now):
        hm = now.strftime("%H:%M")
        if kind == "quotes" and "08:00" <= hm <= "08:02":
            boom["n"] += 1
            raise RuntimeError("connection reset (injected)")
        if kind == "quotes" and hm == "09:00":
            return 429
        if kind == "history" and "10:00" <= hm <= "10:05":
            raise TypeError("bad payload (injected)")
        if kind == "history" and hm == "10:30":
            return 503
        return None

    ml.MinuteLogger.cycle = flaky_cycle
    try:
        cl, logs, th = simulate(d, plan=redate_sample(WED), fail=fail, garbage_at=("08:30",), drop=("SPY",))
    finally:
        ml.MinuteLogger.cycle = real_cycle
    assert not THREAD_ERRORS, THREAD_ERRORS
    rows = read_rows(d)[1:]
    assert len(rows) > 300 and any(r[0][11:] >= "12:00" for r in rows), "logger did not keep going after errors"
    assert all(r[ml.COLUMNS.index("spy_last")] == "" for r in rows), "missing quote must give an empty cell"
    after429 = [c for c in cl.calls if at(WED, "09:00", 6) <= c[0] < at(WED, "09:02", 5)]
    assert not after429, f"calls during the 429 back-off: {after429}"
    assert any("429" in m for m in logs) and any("cycle error" in m for m in logs)
    assert max_calls_in_60s(cl.calls) <= BUDGET
    print(f"   injected: 2 bugs in the loop, 3 network errors, a 429, a 503, 6 bad history payloads, a half-written positions.json, "
          f"a missing SPY quote -> thread survived, {len(rows)} rows; {len([m for m in logs if 'minute logger:' in m])} log lines")


def test_zero_positions_and_missing_file():
    d = fresh_dir()
    cl, logs, th = simulate(d)                                            # no positions.json at all
    assert th is not None and not cl.calls and not os.path.exists(os.path.join(d, f"minute_{WED}.csv"))
    json.dump([], open(os.path.join(d, "positions.json"), "w"))
    cl, logs, th = simulate(d)                                            # empty list
    assert not cl.calls, cl.calls[:3]
    assert any("no open or entered-today positions" in m for m in logs)
    weird = [None, 7, "x", {"ticker": "AAPL"}, {"symbol": "AAPL  261218C00200000"}, {"symbol": 5, "ticker": [], "vars": []},
             {"day": "2026-12-16", "ticker": "AAPL", "symbol": "AAPL  261218C00200000", "vars": ["not", "a", "dict"], "status": "closed"},
             {"day": "2026-12-16", "ticker": "AAPL", "symbol": "AAPL  261218C00200000", "vars": {"P0f = x": "open"}},
             {"day": "2026-11-01", "ticker": "OLD", "symbol": "OLD   261218C00010000", "status": "open", "vars": {"P0f = x": {"status": "open"}}},
             {"day": "2026-12-16", "ticker": "MSFT", "symbol": "MSFT  261218P00400000", "entry_px": "n/a", "status": "open"},
             {"day": "2026-12-16", "ticker": "NVDA", "symbol": "NVDA  261218C00180000", "entry_px": 2.0, "status": "closed",      # sold today
              "vars": {"P0f = x": {"status": "closed", "exit_px": 2.2, "exit_pt": "2026-12-16 09:10 PT"}}},
             {"day": "2026-12-16", "ticker": "AMD", "symbol": "AMD   261218C00200000", "status": "closed",                      # never filled
              "vars": {"P8f = x": {"status": "closed", "exit_px": None}}},
             {"day": "2026-12-15", "ticker": "INTC", "symbol": "INTC  261218C00040000", "status": "closed",                     # yesterday's
              "vars": {"P0f = x": {"status": "closed", "exit_px": 1.0, "exit_pt": "2026-12-15 10:00 PT"}}}]
    json.dump(weird, open(os.path.join(d, "positions.json"), "w"))
    cl, logs, th = simulate(d, t0="06:25")
    rows = read_rows(d)[1:]
    assert {r[1] for r in rows} == {"MSFT  261218P00400000", "NVDA  261218C00180000"}, {r[1] for r in rows}   # open one + the one sold today
    assert all(r[ml.COLUMNS.index("opt_ret_pct")] == "" for r in rows if r[2] == "MSFT")
    nv = [r for r in rows if r[2] == "NVDA"]
    ix = {c: i for i, c in enumerate(ml.COLUMNS)}
    assert {r[ix["state"]] for r in nv} == {"closed"} and max(r[0][11:] for r in nv) == "12:45" and nv[0][ix["first_exit_pt"]] == "09:10"
    assert nv[0][ix["pri_sets"]] == "P0f" and nv[0][ix["n_sets"]] == "0"
    assert not THREAD_ERRORS
    print("   no file / empty list -> 0 API calls, no output file; odd entries skipped; open one logged to 13:00, sold-today one to 12:45, "
          "never-filled and yesterday's closed ones not logged")


def test_friday_weekend_holiday_switch():
    d = fresh_dir()
    plan = [x for x in redate_sample(FRI) if x[2]["day"] != FRI.isoformat()]           # Friday: no new entries, only yesterday's overnight hold
    cl, logs, th = simulate(d, day=FRI, plan=plan)
    rows = read_rows(d, FRI)[1:]
    assert th is not None and {r[2] for r in rows} == {"KLAC"} and max(r[0][11:] for r in rows) < "12:45", {r[2] for r in rows}
    d2 = fresh_dir()
    cl2, _, _ = simulate(d2, day=FRI, plan=[x for x in plan if x[2]["status"] != "open"])
    assert not cl2.calls
    for day in (SAT, XMAS):
        d3 = fresh_dir()
        cl3, logs3, th3 = simulate(d3, day=day, plan=redate_sample(day))
        assert th3 is None and not cl3.calls and any("not a trading day" in m for m in logs3)
    d5 = fresh_dir()
    halt = lambda now: open(os.path.join(d5, ml.HALT_FILE), "w").write("stop") if now >= at(WED, "08:00") else None
    plan = redate_sample(WED)
    stop = threading.Event(); logs5 = []
    clock = Clock(at(WED, "06:25"), stop, [FakeTrader(d5, plan), halt])
    cl5 = FakeSchwab(clock, WED)
    th5 = ml.start(d5, WED, stop, log=logs5.append, client=cl5, now_fn=clock.now, wait_fn=clock.wait); th5.join(30)
    assert not th5.is_alive() and cl5.calls and max(c[0] for c in cl5.calls) < at(WED, "08:01", 6) and any("minute_halt" in m for m in logs5)
    os.environ["MINUTE_LOG"] = "0"
    try:
        cl4, logs4, th4 = simulate(fresh_dir(), plan=redate_sample(WED))
        assert th4 is None and not cl4.calls and "OFF" in logs4[0]
    finally:
        os.environ.pop("MINUTE_LOG")
    print(f"   Friday: only the overnight KLAC hold logged ({len(rows)} rows), none open -> 0 calls; Saturday / 2026-12-25 / MINUTE_LOG=0 -> not started; minute_halt.txt stops it within a minute")


def test_single_instance_and_bad_inputs():
    d = fresh_dir()
    stop = threading.Event()
    gate = threading.Event()
    clock = Clock(at(WED, "07:00"), stop)

    def slow_wait(sec):                                               # keeps the first logger alive until we have tried a second one
        gate.wait(5)
        return clock.wait(sec)
    cl = FakeSchwab(clock, WED)
    logs = []
    th1 = ml.start(d, WED, stop, log=logs.append, client=cl, now_fn=clock.now, wait_fn=slow_wait)
    th2 = ml.start(d, WED, stop, log=logs.append, client=cl, now_fn=clock.now, wait_fn=clock.wait)
    assert th1 is not None and th2 is None and any("already running" in m for m in logs)
    stop.set(); gate.set(); th1.join(10)
    assert not th1.is_alive()
    th3 = ml.start(d, WED, threading.Event(), log=logs.append, client=cl, now_fn=lambda: at(WED, "13:06"), wait_fn=lambda s: True)
    assert th3 is not None; th3.join(5)                                   # lock released after the first one stopped
    # never raises: a broken day, a paper dir that is a FILE, and no usable Schwab client
    assert ml.start(d, "not-a-day", threading.Event(), log=logs.append) is None
    f = os.path.join(d, "a_file"); open(f, "w").write("x")
    t4 = ml.start(f, WED, threading.Event(), log=logs.append, client=cl, now_fn=lambda: at(WED, "07:00"), wait_fn=lambda s: True)
    if t4:
        t4.join(5)
    saved = sys.modules.pop("minute_schwab", None)
    sys.modules["minute_schwab"] = None                                    # import fails like a broken deploy would
    try:
        assert ml.start(fresh_dir(), WED, threading.Event(), log=logs.append) is None
    finally:
        sys.modules.pop("minute_schwab")
        if saved:
            sys.modules["minute_schwab"] = saved
    assert not THREAD_ERRORS, THREAD_ERRORS
    print("   second logger in the same process refused; lock freed on stop; bad day / file as folder / client import failure -> no exception")


def test_after_exit_peak_and_checks():
    d = fresh_dir()
    plan = redate_sample(WED)
    today = [(p["symbol"], ent, ex) for ent, ex, p in plan if p["day"] == WED.isoformat()]
    last_exit = {}
    for sym, ent, ex in today:
        last_exit[sym] = max(last_exit.get(sym, ex), ex)
    sym = next(s for s, ent, ex in today if ent <= at(WED, "08:05") and last_exit[s] >= at(WED, "08:30"))
    cl, logs, th = simulate(d, plan=plan, spikes={(sym, "08:12"): 3.0})        # bid jumps ~2.94 at 08:12 only
    rows = read_rows(d)[1:]
    ix = {c: i for i, c in enumerate(ml.COLUMNS)}
    g = lambda r, c: r[ix[c]]                                                   # noqa: E731
    # 1. contracts keep being logged after every rule set has sold them, until 12:45
    closed_syms = [s for s in last_exit if last_exit[s] < at(WED, "12:00")]
    assert closed_syms
    for s in closed_syms:
        rs = [r for r in rows if r[1] == s]
        after = [r for r in rs if g(r, "state") == "closed"]
        assert after and max(r[0][11:] for r in rs) == "12:45", (s, len(after))
        assert all(g(r, "opt_bid") != "" and g(r, "stock_1m_close") == "" and g(r, "chk_pt") == "" and g(r, "first_exit_pt") for r in after)
    assert not [r for r in rows if g(r, "state") == "closed" and r[0][11:] > "12:45"]
    n_closed = sum(1 for r in rows if g(r, "state") == "closed")
    # 2. peak bid between the trader's checks: a running maximum per (contract, window ending at the next 5-minute mark)
    run = {}
    for r in rows:
        k = (r[1], g(r, "peak_win_end"))
        assert g(r, "peak_win_end") == ml.win_end(r[0][11:16])
        b = float(g(r, "opt_bid"))
        run[k] = max(run.get(k, b), b)
        assert abs(float(g(r, "peak_bid_win")) - run[k]) < 1e-9, (r[0], r[1])
    sp = {r[0][11:]: r for r in rows if r[1] == sym and "08:11" <= r[0][11:] <= "08:16"}
    pk = float(g(sp["08:12"], "opt_bid"))
    assert pk > float(g(sp["08:11"], "opt_bid")) + 2 and pk > float(g(sp["08:15"], "opt_bid")) + 2
    for m in ("08:12", "08:13", "08:14", "08:15"):
        r = sp[m]
        assert g(r, "peak_win_end") == "08:15" and float(g(r, "peak_bid_win")) == pk and g(r, "peak_bid_win_pt") == "08:12"
        assert abs(float(g(r, "peak_bid_win_usd")) - round((pk - float(g(r, "entry_px"))) * 100, 2)) < 0.02
    assert g(sp["08:16"], "peak_win_end") == "08:20" and g(sp["08:16"], "peak_bid_win_pt") != "08:12"
    # 3. the trader's VWAP-stop inputs at its last check (from its own quotes_<day>.csv, no API call)
    op = [r for r in rows if g(r, "state") == "open" and r[0][11:] >= "07:00"]
    with_chk = [r for r in op if g(r, "chk_pt")]
    assert len(with_chk) > 0.9 * len(op), (len(with_chk), len(op))
    for r in with_chk:
        m = int(r[0][11:13]) * 60 + int(r[0][14:16]) - 1
        assert g(r, "chk_pt") == f"{m // 60:02d}:{m % 60 - m % 5:02d}", (r[0], g(r, "chk_pt"))        # the latest check written
        st, vw = FakeTrader.chk_values(cl.price(r[2], at(WED, g(r, "chk_pt"))), g(r, "side"))
        assert abs(float(g(r, "chk_stock")) - st) < 1e-3 and abs(float(g(r, "chk_vwap")) - vw) < 1e-3 and g(r, "chk_mcol") == "aqua"
        assert abs(float(g(r, "chk_vwap_margin_pct")) - 0.1) < 0.002
        assert g(r, "vwap_margin_pct") != ""
    assert max_calls_in_60s(cl.calls) <= BUDGET and not THREAD_ERRORS
    print(f"   {len(closed_syms)} contracts sold before 12:00 kept logging to 12:45 ({n_closed} closed rows of {len(rows)}); "
          f"08:12 bid spike on {sym.split()[0]} shows as the window peak on the 08:12-08:15 rows (${float(g(sp['08:15'], 'peak_bid_win_usd')):.0f}) "
          f"and resets at 08:16; trader check inputs on {len(with_chk)}/{len(op)} open rows; max {max_calls_in_60s(cl.calls)} calls in 60 s")


def test_quote_chunks_budget():
    d = fresh_dir()
    plan = []
    for i in range(70):                                                          # 70 open contracts on 20 stocks: 92 symbols to quote
        tk = f"T{i % 20:02d}"
        p = dict(day=str(WED), ticker=tk, side="CALL", symbol=f"{tk:<6}261218C{100000 + i * 500:08d}", entry_px=1.0,
                 entry_pt=f"{WED} 06:40 PT", status="open", vars={"P0f = x": {"status": "open"}})
        plan.append((at(WED, "06:40"), at(WED, "12:45"), p))
    cl, logs, th = simulate(d, plan=plan)
    per_min = {}
    for t, kind, n in cl.calls:
        if kind == "quotes":
            per_min.setdefault(t.strftime("%H:%M"), []).append(n)
    rows = read_rows(d)[1:]
    mx = max_calls_in_60s(cl.calls)
    assert max(len(v) for v in per_min.values()) == 2 and max(max(v) for v in per_min.values()) <= 40
    assert mx <= BUDGET, mx
    assert all(r[ml.COLUMNS.index("opt_bid")] != "" for r in rows), "an open contract lost its quote"
    print(f"   92 symbols -> 2 quote calls of <= 40 a minute, open contracts first; max {mx} calls in any 60 s; {len(rows)} rows all quoted")


def test_features_math():
    o0 = int(at(WED, "06:30").timestamp())
    bars = [(o0 + 60 * i, 100 + i, 100.5 + i, 99.5 + i, 100 + i, 1000) for i in range(20)]     # steady rise 1.0 per minute
    f = ml.features(bars, o0 + 20 * 60 + 5)
    assert f["bar_pt"] == "06:49" and f["bar_age_s"] == 5
    assert abs(f["slope_1m_3"] - 1 / 119 * 100) < 1e-9 and f["slope_1m_5"] > 0
    assert f["m5_open"] == 115 and f["m5_close"] == 119 and f["m5_prev_close"] == 114
    assert f["m15_open"] == 115 and f["m15_prev_close"] == 114 and f["slope_15m_3"] is None   # only 2 fifteen-minute buckets so far
    assert abs(f["vol_vs_avg20"] - 1) < 1e-9 and f["close_vs_vwap_pct"] > 0
    assert ml.trend_agree(f, "CALL") == 3 and ml.trend_agree(f, "PUT") == -3 and ml.trend_agree({}, "CALL") is None
    assert ml.features([], 0) == {}
    print("   slopes, VWAP, 5/15-minute buckets anchored at 06:30, volume ratio and trend_agree check out on a known series")


def test_backfill():
    d = fresh_dir()
    trades = os.path.join(HERE, "data", "trades_sample.csv")
    out = os.path.join(d, "bars_1min")

    class FakeHist:
        def __init__(self):
            self.n, self.first429 = 0, True

        def get_price_history_every_minute(self, symbol, start_datetime=None, end_datetime=None, **kw):
            self.n += 1
            if self.first429:
                self.first429 = False
                return Resp({}, 429)
            day = start_datetime.astimezone(PT).date()
            if day < dt.date(2026, 12, 8):                                     # pretend Schwab's 1-minute history does not reach that far
                return Resp({"candles": [], "empty": True})
            c = FakeSchwab(Clock(at(day, "13:30"), threading.Event()), day)
            return c.get_price_history_every_minute(symbol, start_datetime, end_datetime)

    fh = FakeHist()
    man = mb.run(trades, out, "2026-12-07", "2026-12-15", fh, pause=0, sleep=lambda s: None, log=lambda m: None)
    st = {}
    for r in man.values():
        st[r["status"].split(" ")[0]] = st.get(r["status"].split(" ")[0], 0) + 1
    assert st.get("ok", 0) > 0 and st.get("no", 0) > 0, st
    any_file = next(os.path.join(out, x, y) for x in sorted(os.listdir(out)) if x.startswith("2026") for y in os.listdir(os.path.join(out, x)))
    rows = list(csv.reader(gzip.open(any_file, "rt")))
    assert rows[0] == ["bar_pt", "open", "high", "low", "close", "volume"] and len(rows) == 391 and rows[1][0] == "06:30" and rows[-1][0] == "12:59"
    n1 = fh.n
    mb.run(trades, out, "2026-12-07", "2026-12-15", fh, pause=0, sleep=lambda s: None, log=lambda m: None)
    assert fh.n - n1 == st["no"], "a re-run must only retry the missing days"
    assert mb.main([trades, out], now=at(WED, "09:00")) == 2, "must refuse during market hours"
    try:
        mb.main([trades, out, "--from", "2026-12-7x"], now=at(WED, "09:00"))
        raise AssertionError("a bad date must be rejected")
    except ValueError:
        pass
    print(f"   {len(man)} ticker-days: {st}; a 429 was retried; re-run only retried the {st['no']} missing ones; refuses 05:30-13:15 PT weekdays; files have 390 bars 06:30-12:59")


def test_minute_schwab_request():
    root = os.environ.get("REPO_ROOT") or os.path.dirname(PAPER)
    if not os.path.exists(os.path.join(root, "paper", "schwab_client.py")) or not os.path.exists(os.path.join(root, "tester", "schwab.py")):
        print("   SKIPPED (repo root with paper/schwab_client.py not found; set REPO_ROOT)"); return
    sys.path[:0] = [os.path.join(root, "paper"), root]
    import minute_schwab
    import schwab_client
    seen = []

    class R:
        def __init__(self, code):
            self.status_code = code

        def json(self):
            return {"candles": []}
    codes = iter([200, 429])
    orig_get, orig_tok = minute_schwab.requests.get, schwab_client._s.access_token
    minute_schwab.requests.get = lambda url, params=None, timeout=None, headers=None: (seen.append((url, params, timeout)), R(next(codes)))[1]
    schwab_client._s.access_token = lambda force=False: "dummy-not-a-real-token"
    try:
        c = minute_schwab.MinuteSchwab()
        r1 = c.get_price_history_every_minute("BRK/B", start_datetime=at(WED, "06:30"), end_datetime=at(WED, "07:00"))
        r2 = c.get_quotes(["SPY", "QQQ"])
    finally:
        minute_schwab.requests.get, schwab_client._s.access_token = orig_get, orig_tok
    url, p, to = seen[0]
    assert url.endswith("/pricehistory") and p["frequencyType"] == "minute" and p["frequency"] == 1 and "periodType" not in p
    assert p["startDate"] == int(at(WED, "06:30").timestamp() * 1000) and p["needExtendedHoursData"] == "false" and to == 10
    assert r1.status_code == 200 and r2.status_code == 429 and len(seen) == 2, "a 429 must come back after ONE try"
    print("   pricehistory request: frequencyType=minute, frequency=1, start/end in epoch ms, 10 s timeout; 429 returned after one try")


if __name__ == "__main__":
    t0 = time.time()
    tests = [v for k, v in list(globals().items()) if k.startswith("test_")]
    bad = 0
    for t in tests:
        print(t.__name__)
        try:
            t()
            print("   PASS")
        except Exception as e:
            bad += 1
            import traceback
            traceback.print_exc()
            print("   FAIL", type(e).__name__, e)
    print(f"{len(tests) - bad}/{len(tests)} passed in {time.time() - t0:.1f} s")
    sys.exit(1 if bad else 0)
