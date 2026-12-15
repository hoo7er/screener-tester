"""Offline test of the position check in alpaca_exec.py (no network, no keys). Run: python3 paper/test_alpaca_position_check.py
Replays the AMZN261224P00255000 case of 2026-12-15: the position was sold by hand, then the trader's close rule fired and the sender must NOT sell again."""
import datetime as dt, json, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["ALPACA_EXECUTE"] = "paper"
import alpaca_exec as A

PT = A.PT
OCC = "AMZN261224P00255000"
FAILS = []


def check(c, msg):
    print(("PASS " if c else "FAIL ") + msg)
    if not c:
        FAILS.append(msg)


class Fake:
    """Tiny stand-in for Alpaca: orders fill at once, positions follow fills, hand trades can be injected."""
    def __init__(self):
        self.pos, self.orders, self.n, self.down, self.reject_intent = {}, {}, 0, False, False
        self.posted = []

    def call(self, method, path, body=None, params=None):
        if self.down and path.startswith("/v2/positions"):
            raise A.ApiError(503, "down")
        if method == "GET" and path == "/v2/positions":
            return [dict(symbol=s, qty=str(abs(q)), side="long" if q > 0 else "short") for s, q in self.pos.items() if q]
        if method == "GET" and path.startswith("/v2/positions/"):
            s = path.rsplit("/", 1)[1]
            if not self.pos.get(s):
                raise A.ApiError(404, "position does not exist")
            q = self.pos[s]
            return dict(symbol=s, qty=str(abs(q)), side="long" if q > 0 else "short")
        if method == "POST" and path == "/v2/orders":
            if self.reject_intent and "position_intent" in body:
                raise A.ApiError(422, "unknown field position_intent")
            self.posted.append(dict(body))
            self.n += 1
            oid = f"o{self.n}"
            self.orders[oid] = dict(id=oid, status="filled", filled_qty="1", filled_avg_price=body["limit_price"], side=body["side"], symbol=body["symbol"])
            self.pos[body["symbol"]] = self.pos.get(body["symbol"], 0) + (1 if body["side"] == "buy" else -1)
            return self.orders[oid]
        if method == "GET" and path.startswith("/v2/orders/"):
            return self.orders[path.rsplit("/", 1)[1]]
        if method == "DELETE":
            return {}
        raise AssertionError((method, path))


def positions(status="open", exit_px=None):
    v = dict(status=status, entry_px=6.35, entry_pt="2026-12-15 07:46")
    if exit_px is not None:
        v.update(exit_px=exit_px, exit_reason="same-day close 12:45 PT")
    return [dict(day="2026-12-15", symbol="AMZN  261224P00255000", ticker="AMZN", entry_px=6.35, entry_pt="2026-12-15 07:46", spread_pct=3.0, vars={"P2f x": v})]


def make():
    d = tempfile.mkdtemp()
    f = Fake()
    ex = A.Executor(f, d, "2026-12-15", ("P2f",), {}, log=lambda *a: None)
    return ex, f, d


def t(h, m, s=0):
    return dt.datetime(2026, 12, 15, h, m, s, tzinfo=PT)


def alerts(d):
    p = os.path.join(d, "ALERT_alpaca_2026-12-15.txt")
    return open(p).read() if os.path.exists(p) else ""


# 1) normal cycle still works: buy, hold, sell
ex, f, d = make()
ex.step(t(7, 46), positions())
check(f.posted and f.posted[0]["side"] == "buy" and f.posted[0].get("position_intent") == "buy_to_open", "buy sent with position_intent buy_to_open")
ex.step(t(7, 47), positions())
check(ex.state[f"2026-12-15|AMZN  261224P00255000"]["status"] == "held", "buy filled -> held")
ex.step(t(12, 46), positions("closed", 7.0))
check(f.pos.get(OCC) == 0 and f.posted[-1]["side"] == "sell" and f.posted[-1].get("position_intent") == "sell_to_close", "normal sell closes the long, sent as sell_to_close")

# 2) THE BUG: sold by hand at 12:36, close rule fires at 12:46 -> no sell, alert, never short
ex, f, d = make()
ex.step(t(7, 46), positions()); ex.step(t(7, 47), positions())
f.pos[OCC] = 0                                                    # you sold it by hand
n_before = len(f.posted)
ex.step(t(12, 46), positions("closed", 7.0))
check(len(f.posted) == n_before, "closed by hand -> NO sell order sent")
check(f.pos.get(OCC, 0) == 0, "account stays flat (no short opened)")
check(ex.state["2026-12-15|AMZN  261224P00255000"]["status"] == "closed_outside", "state marked closed_outside")
check("closed by hand" in alerts(d) or "sold or closed by hand" in alerts(d), "alert written")

# 3) Alpaca cannot answer -> no sell this cycle, retried next cycle
ex, f, d = make()
ex.step(t(7, 46), positions()); ex.step(t(7, 47), positions())
f.down = True
n_before = len(f.posted)
ex.step(t(12, 46), positions("closed", 7.0))
check(len(f.posted) == n_before, "position lookup failing -> no sell sent")
f.down = False
ex.step(t(12, 46, 20), positions("closed", 7.0))
check(len(f.posted) == n_before + 1 and f.posted[-1]["side"] == "sell", "lookup recovers -> sell goes out next cycle")

# 4) an existing short is only alerted, never traded
ex, f, d = make()
f.pos["NVDA261224C00129000"] = -1
ex.step(t(10, 0), [])
check("SHORT" in alerts(d) and not f.posted, "short position -> alert, no order")

# 5) a position opened by hand is alerted, not touched
ex, f, d = make()
f.pos["IBM261224C00265000"] = 1
ex.step(t(10, 0), [])
check("did not open" in alerts(d) and not f.posted, "unknown position -> alert, no order")

# 6) held contract vanishes before any sell: marked closed_outside without waiting for the trader
ex, f, d = make()
ex.step(t(7, 46), positions()); ex.step(t(7, 47), positions())
f.pos[OCC] = 0
ex.step(t(9, 0), positions())
check(ex.state["2026-12-15|AMZN  261224P00255000"]["status"] == "closed_outside", "vanished position noticed by the one-minute reconcile")
ex.step(t(12, 46), positions("closed", 7.0))
check(len([x for x in f.posted if x["side"] == "sell"]) == 0, "and no sell is ever sent for it")

# 7) fill grace: a position that has not appeared yet right after the fill is NOT treated as gone
ex, f, d = make()
ex.step(t(7, 46), positions())
ex.step(t(7, 46, 30), positions())                                # state held, position exists in the fake
f.pos[OCC] = 0
ex._rec_t = None
ex.step(t(7, 46, 50), positions())                                # < 60 s after the fill
check(ex.state["2026-12-15|AMZN  261224P00255000"]["status"] == "held", "inside the 60 s fill grace -> still held")

# 8) position_intent rejected by Alpaca -> retried without it, still protected by the position check
ex, f, d = make()
f.reject_intent = True
ex.step(t(7, 46), positions())
check(f.posted and "position_intent" not in f.posted[0], "intent field refused -> order resent without it")

print("\nALL PASSED" if not FAILS else f"\n{len(FAILS)} FAILED: {FAILS}")
sys.exit(1 if FAILS else 0)
