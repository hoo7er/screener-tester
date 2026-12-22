"""Offline test of orphan handling in alpaca_exec.py (no network, no keys). Run: python3 paper/test_alpaca_orphans.py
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


# 1) an open buy of a killed run (today's, unknown state) is cancelled
ex, f, d = make("2026-12-21")
f.add(id="orph-buy", client_order_id="scr-2026-12-21-abc123-B", side="buy", status="new", limit_price="3.1")
f.add(id="foreign", client_order_id="my-own-order", side="buy", status="new", limit_price="1.0")
ex.step(t(9, 26, day=21), [])
check(f.orders["orph-buy"]["status"] == "canceled", "open scr- buy unknown to the state is cancelled")
check(f.orders["foreign"]["status"] == "new", "an order without the scr- prefix is left alone")
check("cancelled an open buy order" in alerts(d, "2026-12-21"), "alert written for the cancelled orphan buy")

# 2) a buy the state KNOWS is not touched
ex, f, d = make("2026-12-21")
o = f.add(id="known", client_order_id="scr-2026-12-21-zzz-B", side="buy", status="new", limit_price="3.1")
ex.state["k"] = dict(day="2026-12-21", leader="ST1", occ=OCC, status="buy_sent", buy_id="known", buy_px=3.1, buy_t=t(9, 25, day=21).isoformat())
ex.reconcile(t(9, 26, day=21))
check(f.orders["known"]["status"] == "new", "a buy known to the state is not cancelled")

# 3) THE CASE: position filled after the run died, found next morning -> adopted and managed
ex, f, d = make("2026-12-22", bid=3.0)
f.add(id="b-crm", client_order_id="scr-2026-12-21-1a2b3c-B2", side="buy", filled_avg_price="3.15", limit_price="3.15", filled_at="2026-12-21T17:37:54Z")
f.pos[OCC] = 1
ex.step(t(7, 30), [])
k = f"orphan|{OCC}"
check(k in ex.state and ex.state[k]["status"] == "held" and ex.state[k]["filled_px"] == 3.15, "overnight orphan is adopted as held at its fill price")
check("adopted a position" in alerts(d) and "did not open" not in alerts(d), "adoption alert written, no 'opened by hand' alert")
check(ex.state[k]["symbol"] == "CRM   261231P00155000", "paper-style symbol rebuilt")
n = len(f.posted)
ex.step(t(7, 31), [])
check(len(f.posted) == n, "no order while the bid is only -5 %")
ex._bid = 2.30                                                                       # -27 % vs 3.15
ex.step(t(7, 40), [])
check(len(f.posted) == n, "no no-comeback sale before 20 minutes after adoption")
ex.step(t(7, 51), [])
check(f.posted and f.posted[-1]["side"] == "sell" and f.posted[-1].get("position_intent") == "sell_to_close", "no-comeback stop sells (sell_to_close) 20 min after adoption")
ex.step(t(7, 52), [])
check(f.pos.get(OCC) == 0 and ex.state[k]["status"] == "done", "sell fills, state done, account flat")

# 4) +15 % lock
ex, f, d = make("2026-12-22", bid=3.0)
f.add(id="b2", client_order_id="scr-2026-12-21-1a2b3c-B", side="buy", filled_avg_price="3.15", limit_price="3.15", filled_at="2026-12-21T17:37:54Z"); f.pos[OCC] = 1
ex.step(t(7, 30), []); ex._bid = 3.70
ex.step(t(7, 31), [])
check(f.posted and f.posted[-1]["side"] == "sell" and "+15 %" in open(ex.lp).read(), "+15 % lock sells an adopted position")

# 5) 12:45 PM flat
ex, f, d = make("2026-12-22", bid=3.1)
f.add(id="b3", client_order_id="scr-2026-12-21-1a2b3c-B", side="buy", filled_avg_price="3.15", limit_price="3.15", filled_at="2026-12-21T17:37:54Z"); f.pos[OCC] = 1
ex.step(t(12, 30), [])
check(not f.posted, "nothing sold at 12:30 at a flat price")
ex.step(t(12, 46), [])
check(f.posted and f.posted[-1]["side"] == "sell" and "12:45" in open(ex.lp).read(), "adopted position is flatted at 12:45 PM PT")

# 6) a REAL hand-made position (no scr- buy) is NOT adopted
ex, f, d = make("2026-12-22")
f.pos[OCC] = 1
ex.step(t(7, 30), [])
check(not any(s.get("orphan") for s in ex.state.values()), "hand-made position is not adopted")
check("did not open" in alerts(d), "hand-made position still raises the 'opened by hand?' alert")
ex.step(t(12, 50), []); check(not f.posted, "and the sender never sells it")

# 7) the sender already SOLD after that buy -> something else is held now -> not adopted
ex, f, d = make("2026-12-22")
f.add(id="b4", client_order_id="scr-2026-12-21-aa-B", side="buy", filled_avg_price="3.15", limit_price="3.15", filled_at="2026-12-21T17:37:54Z")
f.add(id="s4", client_order_id="scr-2026-12-21-aa-S0", side="sell", filled_avg_price="3.3", limit_price="3.3", filled_at="2026-12-21T19:00:00Z")
f.pos[OCC] = 1
ex.step(t(7, 30), [])
check(not any(s.get("orphan") for s in ex.state.values()), "buy already sold by the sender: not adopted")

# 8) an open scr- sell left by the killed run: adopted as sell_sent, no duplicate sell
ex, f, d = make("2026-12-22")
f.add(id="b5", client_order_id="scr-2026-12-21-bb-B", side="buy", filled_avg_price="3.15", limit_price="3.15", filled_at="2026-12-21T17:37:54Z")
f.add(id="s5", client_order_id="scr-2026-12-21-bb-S0", side="sell", status="new", limit_price="3.4")
f.pos[OCC] = 1
ex.step(t(7, 30), [])
k = f"orphan|{OCC}"
check(k in ex.state and ex.state[k]["status"] == "sell_sent" and ex.state[k]["sell_id"] == "s5", "open scr- sell is adopted as sell_sent")
check(not f.posted, "no duplicate sell sent")

# 9) Alpaca cannot answer the order list: retried at the next reconcile, not given up
ex, f, d = make("2026-12-22")
f.add(id="b6", client_order_id="scr-2026-12-21-cc-B", side="buy", filled_avg_price="3.15", limit_price="3.15", filled_at="2026-12-21T17:37:54Z"); f.pos[OCC] = 1
real = f.call
def flaky(method, path, body=None, params=None):
    if path == "/v2/orders" and params and params.get("status") == "all": raise A.ApiError(503, "down")
    return real(method, path, body, params)
f.call = flaky; ex.step(t(7, 30), [])
check(not any(s.get("orphan") for s in ex.state.values()), "outage: not adopted yet")
f.call = real; ex.step(t(7, 32), [])
check(any(s.get("orphan") for s in ex.state.values()), "outage over: adopted at the next reconcile")

print("\nALL PASSED" if not FAILS else f"\n{len(FAILS)} FAILED: {FAILS}")
sys.exit(1 if FAILS else 0)
