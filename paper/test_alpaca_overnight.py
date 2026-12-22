"""Offline test of overnight positions (owner 2026-12-22) in alpaca_exec.py; harness copied from test_alpaca_orphans.py. Offline test of orphan handling in alpaca_exec.py (no network, no keys). Run: python3 paper/test_alpaca_orphans.py
Replays CRM261231P00155000 of 2026-12-21: a run sent a buy, was cancelled, the order filled 10 minutes later and nothing managed the position overnight."""
import datetime as dt, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["ALPACA_EXECUTE"] = "paper"
import alpaca_exec as A

PT = A.PT
OCC = "CRM261231P00155000"
FAILS = []


def check(c, msg):
    print(("PASS " if c else "FAIL ") + msg)
    if not c:
        FAILS.append(msg)


class Fake:
    def __init__(self):
        self.orders, self.pos, self.n, self.posted, self.deleted = {}, {}, 0, [], []

    def add(self, **o):
        o.setdefault("status", "filled"); o.setdefault("filled_qty", "1" if o["status"] == "filled" else "0"); o.setdefault("symbol", OCC)
        o.setdefault("id", f"id{len(self.orders) + 1}-0000"); self.orders[o["id"]] = o; return o

    def call(self, method, path, body=None, params=None):
        if method == "GET" and path == "/v2/positions":
            return [dict(symbol=s, qty=str(abs(q)), side="long" if q > 0 else "short") for s, q in self.pos.items() if q]
        if method == "GET" and path.startswith("/v2/positions/"):
            s = path.rsplit("/", 1)[1]
            if not self.pos.get(s):
                raise A.ApiError(404, "position does not exist")
            return dict(symbol=s, qty=str(abs(self.pos[s])), side="long")
        if method == "GET" and path == "/v2/account/activities/FILL":
            return []
        if method == "GET" and path == "/v2/orders":
            oo = list(self.orders.values())
            if params.get("status") == "open":
                oo = [o for o in oo if o["status"] in ("new", "accepted", "partially_filled")]
            if params.get("symbols"):
                oo = [o for o in oo if o["symbol"] in params["symbols"].split(",")]
            return oo
        if method == "GET" and path.startswith("/v2/orders/"):
            return self.orders[path.rsplit("/", 1)[1]]
        if method == "DELETE":
            oid = path.rsplit("/", 1)[1]; self.deleted.append(oid)
            if self.orders[oid]["status"] in ("new", "accepted"):
                self.orders[oid]["status"] = "canceled"
            return {}
        if method == "POST" and path == "/v2/orders":
            self.posted.append(dict(body)); self.n += 1
            o = self.add(id=f"p{self.n}", client_order_id=body["client_order_id"], side=body["side"], symbol=body["symbol"], limit_price=body["limit_price"], filled_avg_price=body["limit_price"])
            self.pos[body["symbol"]] = self.pos.get(body["symbol"], 0) + (1 if body["side"] == "buy" else -1)
            return o
        raise AssertionError((method, path))


def make(day="2026-12-22", bid=3.0):
    d = tempfile.mkdtemp(); f = Fake()
    ex = A.Executor(f, d, day, ("ST1",), {}, log=lambda *a: None)
    ex.quote_fn = lambda occ: (ex._bid, ex._bid + 0.2)
    ex._bid = bid
    return ex, f, d


def t(h, m, s=0, day=22):
    return dt.datetime(2026, 12, day, h, m, s, tzinfo=PT)


def alerts(d, day="2026-12-22"):
    p = os.path.join(d, f"ALERT_alpaca_{day}.txt")
    return open(p).read() if os.path.exists(p) else ""



SYM = "CRM   261231P00155000"
def pos(day, vars_, entry_pt="08:30"):
    return dict(day=day, symbol=SYM, ticker="CRM", side="PUT", stock_entry=155.0, spread_pct=3.0, bid=3.00, ask=3.10, entry_px=3.05, entry_pt=f"{day} {entry_pt} PT", vars=vars_)
def V(status="open", **k):
    return dict(status=status, held=False, entry_px=3.05, entry_pt="", **k)
def mk(day, sets=("STP4 x", "ST1")):
    ex, f, d = make(day, bid=3.0)
    ex.sets = tuple(s.split(" ")[0] for s in sets)
    return ex, f, d

# 1) Tuesday: overnight twin and a same-day set entered the same contract -> the overnight twin leads (cap free)
ex, f, d = mk("2026-12-22")
ex.step(t(8, 31), [pos("2026-12-22", {"STP4 = twin": V(), "ST1 = x": V()})])
k = f"2026-12-22|{SYM}"
check(k in ex.state and ex.state[k]["leader"] == "STP4" and ex.state[k].get("overnight") is True, "Tuesday: the overnight twin STP4 leads and the state is flagged overnight")
check(any(o["side"] == "buy" for o in f.posted), "the buy was sent")

# 2) Friday: nothing overnight; the same-day set leads
ex, f, d = mk("2026-12-18")
ex.step(t(8, 31, day=18), [pos("2026-12-18", {"STP4 = twin": V(), "ST1 = x": V()})])
k = f"2026-12-18|{SYM}"
check(ex.state[k]["leader"] == "ST1" and not ex.state[k].get("overnight"), "Friday: the same-day set leads, no overnight")
ex, f, d = mk("2026-12-18")
ex.step(t(8, 31, day=18), [pos("2026-12-18", {"STP4 = twin": V()})])
check(ex.state[k]["status"] == "skipped" and not f.posted, "Friday: an overnight-only entry is skipped, no order")

# 3) Wednesday Dec 23: the next day (Dec 24) is an early close -> no overnight
ex, f, d = mk("2026-12-23")
ex.step(t(8, 31, day=23), [pos("2026-12-23", {"STP4 = twin": V(), "ST1 = x": V()})])
check(ex.state[f"2026-12-23|{SYM}"]["leader"] == "ST1", "day before an early close: no overnight")

# 4) cap: 3 overnight positions already open -> a 4th goes same-day
ex, f, d = mk("2026-12-22")
for i in range(3):
    xo = f"AAA26123{i}C00010000"; f.pos[xo] = 1
    ex.state[f"2026-12-22|X{i}"] = dict(day="2026-12-22", leader="STP4", occ=xo, status="held", overnight=True, buy_px=1.0, filled_px=1.0)
ex.step(t(8, 31), [pos("2026-12-22", {"STP4 = twin": V(), "ST1 = x": V()})])
check(ex.state[f"2026-12-22|{SYM}"]["leader"] == "ST1" and ex.overnight_open() == 3, "cap of 3 overnight contracts: the 4th entry is same-day")

# 5) day 2: carried position is NOT adopted / alerted, and the trader's day-2 sale is mirrored
ex, f, d = mk("2026-12-23")
k1 = f"2026-12-22|{SYM}"
ex.state[k1] = dict(day="2026-12-22", leader="STP4", symbol=SYM, occ=OCC, buy_px=3.05, filled_px=3.05, status="held", overnight=True, buy_id="b0", held_t="2026-12-22T08:40:00-08:00", fill_t="2026-12-22T08:40:00-08:00", buy_t="2026-12-22T08:31:00-08:00")
f.pos[OCC] = 1
ex.step(t(7, 30, day=23), [pos("2026-12-22", {"STP4 = twin": V()})])
check(ex.state[k1]["status"] == "held" and "did not open" not in alerts(d, "2026-12-23") and not any(s.get("orphan") for s in ex.state.values()), "day 2: carried overnight position is recognized (no adoption, no 'opened by hand' alert)")
ex._bid = 2.4                                                                  # -21 %: the entry-day no-comeback stop must NOT fire on day 2
ex.step(t(11, 30, day=23), [pos("2026-12-22", {"STP4 = twin": V()})])
check(not f.posted, "day 2: no ladder / no-comeback sale at 11:30")
ex.step(t(12, 46, day=23), [pos("2026-12-22", {"STP4 = twin": V("closed", exit_px=2.4, exit_reason="time stop day 2 (1-day max hold)")})])
check(f.posted and f.posted[-1]["side"] == "sell" and ex.state[k1]["status"] in ("sell_sent", "done") and "time stop day 2" in open(ex.lp).read(), "day 2: the trader's 12:45 time stop is mirrored as a sell")

# 6) fallback: the trader did not sell by 12:50 -> the sender sells at Alpaca's bid
ex, f, d = mk("2026-12-23")
ex.state[k1] = dict(day="2026-12-22", leader="STP4", symbol=SYM, occ=OCC, buy_px=3.05, filled_px=3.05, status="held", overnight=True, buy_id="b0", held_t="2026-12-22T08:40:00-08:00", fill_t="2026-12-22T08:40:00-08:00", buy_t="2026-12-22T08:31:00-08:00")
f.pos[OCC] = 1
ex.step(t(12, 40, day=23), [pos("2026-12-22", {"STP4 = twin": V()})])
check(not f.posted, "no fallback sale at 12:40")
ex.step(t(12, 51, day=23), [pos("2026-12-22", {"STP4 = twin": V()})])
check(f.posted and f.posted[-1]["side"] == "sell" and ex.state[k1]["status"] in ("sell_sent", "done"), "fallback: sold at the bid at 12:51 when the trader did not")

# 7) end of day 2 with the position still held: alert
ex, f, d = mk("2026-12-23")
ex.state[k1] = dict(day="2026-12-22", leader="STP4", symbol=SYM, occ=OCC, buy_px=3.05, filled_px=3.05, status="held", overnight=True)
ex.finish(t(13, 4, day=23))
check("still held at the close of day 2" in alerts(d, "2026-12-23"), "end of day 2: alert if the overnight position is still held")
ex, f, d = mk("2026-12-22")
ex.state[f"2026-12-22|{SYM}"] = dict(day="2026-12-22", leader="STP4", symbol=SYM, occ=OCC, buy_px=3.05, filled_px=3.05, status="held", overnight=True)
ex.finish(t(13, 4))
check("still held" not in alerts(d, "2026-12-22"), "end of day 1: an overnight position held on purpose raises no alert")


# 9) early-close day (Thu 2026-12-24): buys until 8:45 AM PT only; everything sold by 9:40 (fallback 9:45)
ex, f, d = mk("2026-12-24", sets=("ST1",))
ex.step(t(8, 31, day=24), [pos("2026-12-24", {"ST1 = x": V()}, entry_pt="08:30")])
k24 = f"2026-12-24|{SYM}"
check(ex.state[k24]["status"] in ("buy_sent", "held") and any(o["side"] == "buy" for o in f.posted), "early-close day: a buy at 8:31 is allowed")
ex, f, d = mk("2026-12-24", sets=("ST1",))
ex.step(t(8, 50, day=24), [pos("2026-12-24", {"ST1 = x": V()}, entry_pt="08:49")])
check(ex.state[k24]["status"] == "skipped" and "early-close day" in ex.state[k24]["note"] and not f.posted, "early-close day: a buy at 8:50 is skipped")
ex, f, d = mk("2026-12-24", sets=("ST1", "STP4"))
ex.step(t(8, 31, day=24), [pos("2026-12-24", {"STP4 = twin": V(), "ST1 = x": V()}, entry_pt="08:30")])
check(ex.state[k24]["leader"] == "ST1" and not ex.state[k24].get("overnight"), "early-close day: no overnight (the next day is a holiday)")
ex, f, d = mk("2026-12-24", sets=("ST1",))
ex.state[k24] = dict(day="2026-12-24", leader="ST1", symbol=SYM, occ=OCC, buy_px=3.05, filled_px=3.05, status="held", buy_id="b0", held_t="2026-12-24T07:40:00-08:00", fill_t="2026-12-24T07:40:00-08:00", buy_t="2026-12-24T07:31:00-08:00")
f.pos[OCC] = 1
ex.step(t(9, 41, day=24), [pos("2026-12-24", {"ST1 = x": V()})])
check(not f.posted, "early-close day: no fallback sale at 9:41 (the trader's 9:40 sale comes first)")
ex.step(t(9, 46, day=24), [pos("2026-12-24", {"ST1 = x": V()})])
check(f.posted and f.posted[-1]["side"] == "sell" and ex.state[k24]["status"] in ("sell_sent", "done") and "same-day close fallback" in open(ex.lp).read(), "early-close day: a position still held at 9:46 is sold at the Alpaca bid")
ex, f, d = mk("2026-12-24", sets=("ST1",))
ex.state[k24] = dict(day="2026-12-24", leader="ST1", symbol=SYM, occ=OCC, buy_px=3.05, filled_px=3.05, status="held", buy_id="b0", held_t="2026-12-24T07:40:00-08:00", fill_t="2026-12-24T07:40:00-08:00", buy_t="2026-12-24T07:31:00-08:00")
f.pos[OCC] = 1
ex.step(t(9, 41, day=24), [pos("2026-12-24", {"ST1 = x": V("closed", exit_px=2.9, exit_reason="same-day close 9:40 PT (early-close day)")})])
check(ex.state[k24]["status"] in ("sell_sent", "done") and "same-day close 9:40" in open(ex.lp).read(), "early-close day: the trader's 9:40 sale is mirrored")

# 10) normal day fallback: a same-day position still held at 12:51 is sold at the bid
ex, f, d = mk("2026-12-23", sets=("ST1",))
k23 = f"2026-12-23|{SYM}"
ex.state[k23] = dict(day="2026-12-23", leader="ST1", symbol=SYM, occ=OCC, buy_px=3.05, filled_px=3.05, status="held", buy_id="b0", held_t="2026-12-23T07:40:00-08:00", fill_t="2026-12-23T07:40:00-08:00", buy_t="2026-12-23T07:31:00-08:00")
f.pos[OCC] = 1
ex.step(t(12, 46, day=23), [pos("2026-12-23", {"ST1 = x": V()})])
check(not f.posted, "normal day: no fallback at 12:46")
ex.step(t(12, 51, day=23), [pos("2026-12-23", {"ST1 = x": V()})])
check(f.posted and f.posted[-1]["side"] == "sell", "normal day: a same-day position still held at 12:51 is sold at the bid")

# 8) helpers
check(A.overnight("STP4") and A.overnight("STP4mg") and A.overnight("STP5m") and A.overnight("P4f") and not A.overnight("STP0") and not A.overnight("STP10g") and not A.overnight("ST1") and not A.overnight("STP11"), "overnight() recognises the P4/P5 twins and nothing else")
print("ALL PASSED" if not FAILS else f"{len(FAILS)} FAILED"); sys.exit(1 if FAILS else 0)
