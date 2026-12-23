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
        self.hold_sells = False

    def call(self, method, path, body=None, params=None):
        if self.down and path.startswith("/v2/positions"):
            raise A.ApiError(503, "down")
        if method == "GET" and path == "/v2/positions":
            return [dict(symbol=s, qty=str(abs(q)), side="long" if q > 0 else "short") for s, q in self.pos.items() if q]
        if method == "GET" and path == "/v2/account/activities/FILL":
            return [dict(transaction_time="2026-12-15T15:00:00Z", symbol=o["symbol"], side=o["side"], qty="1", price=o.get("filled_avg_price"), order_id=o["id"])
                    for o in self.orders.values() if o["status"] == "filled"]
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
            if self.hold_sells and body["side"] == "sell":                  # resting, unfilled
                self.orders[oid] = dict(id=oid, status="new", filled_qty="0", side="sell", symbol=body["symbol"])
                return self.orders[oid]
            self.orders[oid] = dict(id=oid, status="filled", filled_qty="1", filled_avg_price=body["limit_price"], side=body["side"], symbol=body["symbol"])
            self.pos[body["symbol"]] = self.pos.get(body["symbol"], 0) + (1 if body["side"] == "buy" else -1)
            return self.orders[oid]
        if method == "GET" and path == "/v2/orders":                       # order list (orphan check, 2026-12-22): this test has none
            return []
        if method == "GET" and path.startswith("/v2/orders/"):
            return self.orders[path.rsplit("/", 1)[1]]
        if method == "DELETE":
            return {}
        raise AssertionError((method, path))


def positions(status="open", exit_px=None):
    v = dict(status=status, entry_px=6.35, entry_pt="2026-12-15 07:46")
    if exit_px is not None:
        v.update(exit_px=exit_px, exit_reason="same-day close 12:45 PT")
    return [dict(day="2026-12-15", symbol="AMZN  261224P00255000", ticker="AMZN", entry_px=6.35, entry_pt="2026-12-15 07:46", spread_pct=3.0, stock_entry=150.0, bid=6.30, ask=6.40, vars={"P2f x": v})]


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

def stop_pos(reason):
    p = positions("closed", 6.00)
    p[0]["vars"]["P2f x"]["exit_reason"] = reason
    return p


def sells(f):
    return [float(x["limit_price"]) for x in f.posted if x["side"] == "sell"]


# 9) stop-loss exit: re-sent after 30 s (not 120 s) and stepped down 5 % (not 3 %)
ex, f, d = make()
ex.step(t(7, 46), positions()); ex.step(t(7, 47), positions())
f.hold_sells = True
ex.step(t(10, 0, 0), stop_pos("VWAP stop"))
ex.step(t(10, 0, 20), stop_pos("VWAP stop"))
check(len(sells(f)) == 1, "stop: nothing re-sent after 20 s")
ex.step(t(10, 0, 40), stop_pos("VWAP stop"))
s9 = sells(f)
check(len(s9) == 2 and abs(s9[1] / s9[0] - 0.95) < 0.01, f"stop: re-sent lower by ~5 % after 40 s {s9}")

# 10) profit target / close exit keeps the patient timing (120 s, 3 %)
ex, f, d = make()
ex.step(t(7, 46), positions()); ex.step(t(7, 47), positions())
f.hold_sells = True
ex.step(t(10, 0, 0), stop_pos("same-day close 12:45 PT"))
ex.step(t(10, 0, 40), stop_pos("same-day close 12:45 PT"))
check(len(sells(f)) == 1, "non-stop exit: still waiting at 40 s")
ex.step(t(10, 2, 10), stop_pos("same-day close 12:45 PT"))
s10 = sells(f)
check(len(s10) == 2 and abs(s10[1] / s10[0] - 0.97) < 0.01, f"non-stop exit: re-sent ~3 % lower after 2 min {s10}")

# 11) stop uses Alpaca's own bid when it is lower than the trader's price (within the sanity band); ignores a crazy one
for bid, want in ((5.70, 5.70), (2.00, 6.00), (6.50, 6.00)):
    ex, f, d = make()
    ex.step(t(7, 46), positions()); ex.step(t(7, 47), positions())
    ex.quote_fn = lambda occ, b=bid: (b, b + 0.2)
    ex.step(t(10, 0, 0), stop_pos("VWAP stop"))
    check(abs(sells(f)[0] - want) < 0.011, f"stop with Alpaca bid {bid}: first sell at {want} (got {sells(f)[0]})")

# 12) buy-side: Alpaca already holds the contract (bought by hand) -> no buy, no stacking
ex, f, d = make()
f.pos[OCC] = 1
ex.step(t(7, 46), positions())
check(not f.posted, "already long at Alpaca -> no buy sent")
check("already shows" in open(ex.lp).read(), "and the skip is logged with the reason")
ex, f, d = make()
f.pos[OCC] = -1
ex.step(t(7, 46), positions())
check(not [x for x in f.posted if x["side"] == "buy"], "short left at Alpaca -> no buy sent")

# 13) buy-side: Alpaca position lookup down -> no buy this cycle, buys once it is back
ex, f, d = make()
f.down = True
ex.step(t(7, 46), positions())
check(not f.posted, "lookup down -> no buy sent")
f.down = False
ex.step(t(7, 46, 20), positions())
check(len(f.posted) == 1 and f.posted[0]["side"] == "buy", "lookup back -> buy goes out")

# 14) buy-side: 6 option contracts already at Alpaca (e.g. by hand) -> cap counts them
ex, f, d = make()
for i in range(A.MAX_OPEN_CONTRACTS):
    f.pos[f"IBM261210C{i:02d}265000"] = 1
ex.step(t(7, 45), [])                                             # reconcile sees them
ex.step(t(7, 46), positions())
check(not [x for x in f.posted if x["side"] == "buy"], "cap-many contracts already at Alpaca -> open-contract cap blocks the buy")

# 15) Alpaca quote logged with the buy; no quote -> still buys
ex, f, d = make()
ex.quote_fn = lambda occ: (6.30, 6.42)
ex.step(t(7, 46), positions())
check("Alpaca quote bid 6.30 ask 6.42" in open(ex.lp).read(), "buy row logs Alpaca's bid/ask next to our limit")
ex, f, d = make()
ex.quote_fn = lambda occ: None
ex.step(t(7, 46), positions())
check(f.posted and f.posted[0]["side"] == "buy", "no Alpaca quote available -> buy still sent")

# 16) real Alpaca fills are written to a file for the dashboard (including the sender's own)
ex, f, d = make()
ex.step(t(7, 46), positions()); ex.step(t(7, 47), positions())
ex._rec_t = None; ex.step(t(7, 49), positions())
p = os.path.join(d, "alpaca_fills_2026-12-15.json")
j = json.load(open(p)) if os.path.exists(p) else {}
check(os.path.exists(p) and len(j.get("fills", [])) == 1 and j["fills"][0]["side"] == "buy", "fills file written with the buy")
f.down = False
class Boom(Fake):
    def call(self, method, path, body=None, params=None):
        if path.startswith("/v2/account/activities"):
            raise A.ApiError(500, "boom")
        return super().call(method, path, body, params)
d2 = tempfile.mkdtemp(); f2 = Boom(); ex2 = A.Executor(f2, d2, "2026-12-15", ("P2f",), {}, log=lambda *a: None)
ex2.step(t(7, 46), positions())
check(f2.posted and f2.posted[0]["side"] == "buy", "activities endpoint failing never blocks trading")


# 15) no buys before 7:00 AM PT (owner 2026-12-23, was 7:15): an entry first seen at 6:50 is skipped and stays skipped; one at 7:00 is sent
ex, f, d = make()
ex.step(t(6, 50), positions())
check(not [x for x in f.posted if x["side"] == "buy"], "entry seen at 6:50 AM PT -> no buy")
ex.step(t(7, 2), positions())
check(not [x for x in f.posted if x["side"] == "buy"], "the 6:50 entry stays skipped at 7:02")
check("before 07:00" in open(ex.lp).read(), "skip reason written to the order log")
ex, f, d = make()
ex.step(t(7, 0, 5), positions())
check([x for x in f.posted if x["side"] == "buy"], "entry seen at 7:00 AM PT -> buy sent")

# 16) foundational rule (owner 2026-12-21): only stocks priced $10-$220 at entry
for px_, label in ((397.3, "TSLA-like $397"), (8.5, "a $8.50 stock"), (None, "no stock price")):
    ex, f, d = make()
    ps = positions()
    ps[0]["stock_entry"] = px_
    ex.step(t(7, 20), ps)
    check(not [x for x in f.posted if x["side"] == "buy"], f"{label} -> no buy")
    check("foundational rule" in open(ex.lp).read(), f"{label}: skip reason written to the order log")
ex, f, d = make()
ps = positions(); ps[0]["stock_entry"] = 219.9
ex.step(t(7, 20), ps)
check([x for x in f.posted if x["side"] == "buy"], "$219.90 stock (inside the range) -> buy sent")

print("\nALL PASSED" if not FAILS else f"\n{len(FAILS)} FAILED: {FAILS}")
sys.exit(1 if FAILS else 0)
