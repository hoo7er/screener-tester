"""One-off REAL test of the Alpaca PAPER order sender (paper/alpaca_exec.py) against the real Alpaca paper API. Run by .github/workflows/alpaca_test.yml (manual).
It uses a cheap, liquid SPY option and 1 contract of simulated money. Part A: a buy limit far below the market must be accepted, then cancelled by the 10-minute rule (time is simulated, no waiting).
Part B: a buy at the ask must fill, then a sell at the bid must fill (the full buy-hold-sell cycle). It touches no paper-trader file, no real money (paper URL only), and exits non-zero on any failure."""
import datetime as dt
import os
import sys
import tempfile
import time

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alpaca_exec as A  # noqa: E402

KID, SEC = os.environ.get("ALPACA_PAPER_KEY_ID", "").strip(), os.environ.get("ALPACA_PAPER_SECRET_KEY", "").strip()
os.environ["ALPACA_EXECUTE"] = "paper"
FAILS = []
DATA = "https://data.alpaca.markets"
H = {"APCA-API-KEY-ID": KID, "APCA-API-SECRET-KEY": SEC}


def check(c, msg):
    print(("PASS " if c else "FAIL ") + msg, flush=True)
    if not c:
        FAILS.append(msg)
    return c


def data_get(path, **params):
    r = requests.get(DATA + path, headers=H, params=params, timeout=15)
    if r.status_code >= 300:
        raise SystemExit(f"data API {path}: HTTP {r.status_code} {r.text[:200]}")
    return r.json()


def pick_contract():
    px = None
    for feed in ("sip", "iex"):
        try:
            px = float(data_get("/v2/stocks/SPY/trades/latest", feed=feed)["trade"]["p"]); break
        except SystemExit:
            continue
    check(px is not None, f"SPY price from Alpaca data: {px}")
    today = dt.date.today()
    snaps = data_get("/v1beta1/options/snapshots/SPY", feed="indicative", type="call", limit=1000, strike_price_gte=round(px * 0.995), strike_price_lte=round(px * 1.02),
                     expiration_date_gte=str(today + dt.timedelta(days=3)), expiration_date_lte=str(today + dt.timedelta(days=12))).get("snapshots", {})
    cands = []
    for sym, s in snaps.items():
        q = s.get("latestQuote") or {}
        bid, ask = q.get("bp"), q.get("ap")
        if not bid or not ask or ask <= bid or not (0.40 <= ask <= 4.0):
            continue
        spr = (ask - bid) / ((ask + bid) / 2)
        cands.append((spr, sym, bid, ask))
    cands.sort()
    if len(cands) < 2:
        raise SystemExit("no suitable SPY option quotes found (market closed?)")
    for c in cands[:2]:
        print(f"test contract {c[1]} bid {c[2]} ask {c[3]} spread {c[0]*100:.1f}%", flush=True)
    return [(c[1], c[2], c[3]) for c in cands[:2]]


def flatten(api):
    """Sell (limit, at the bid) any SPY option left over from an earlier test run, so the paper account ends flat. Only SPY option positions are touched."""
    for p in api.call("GET", "/v2/positions"):
        sym = p.get("symbol", "")
        if not (sym.startswith("SPY") and len(sym) > 10 and float(p.get("qty", 0)) > 0):
            continue
        q = data_get("/v1beta1/options/snapshots", feed="indicative", symbols=sym)["snapshots"][sym]["latestQuote"]
        px = A.round_px(max(q["bp"] - 0.05, 0.01), "sell")
        o = api.call("POST", "/v2/orders", body=dict(symbol=sym, qty=str(int(float(p["qty"]))), side="sell", type="limit", time_in_force="day", limit_price=f"{px:.2f}",
                                                      client_order_id=f"scr-test-flatten-{sym}-{int(time.time())}"))
        print(f"flatten leftover {sym}: SELL limit {px} order {o['id']}", flush=True)
        for _ in range(12):
            time.sleep(5)
            if api.call("GET", f"/v2/orders/{o['id']}")["status"] == "filled":
                print("flatten: filled", flush=True); break
        else:
            check(False, f"leftover {sym} not sold")


def mkpos(occ, entry_px, vars_state, day):
    return dict(day=day, ticker="SPY", side="CALL", symbol=occ, entry_px=entry_px, entry_pt=f"{day} {A.dt.datetime.now(A.PT):%H:%M} PT", vars={"TEST = real alpaca test": vars_state})


def main():
    if not KID or not SEC:
        raise SystemExit("ALPACA_PAPER_KEY_ID / ALPACA_PAPER_SECRET_KEY missing in this run")
    day = str(dt.datetime.now(A.PT).date())
    api = A.Api(KID, SEC)
    acct = api.call("GET", "/v2/account")
    check(acct.get("status") == "ACTIVE", f"account status {acct.get('status')}, trading_blocked {acct.get('trading_blocked')}, options level {acct.get('options_trading_level')}, "
          f"options buying power {acct.get('options_buying_power')}, number starts {str(acct.get('account_number'))[:2]} (PA = paper)")
    try:
        clock = api.call("GET", "/v2/clock")
        check(clock.get("is_open"), f"market open: {clock.get('is_open')}")
    except A.ApiError as e:
        print("clock check failed:", e)
    flatten(api)
    (occ, bid, ask), (occ2, _, _) = pick_contract()
    d = tempfile.mkdtemp(); logs = []
    ex = A.Executor(api, d, day, ("TEST",), {"TEST": "REAL TEST"}, lambda m: (print(m, flush=True), logs.append(m)))
    now = lambda: dt.datetime.now(A.PT)
    ex.salt = f"-t{int(time.time())}"                                        # test orders get their own ids

    # Part A: far-below buy, accepted, then cancelled by the 10-minute rule
    lowpx = A.round_px(max(bid * 0.5, 0.02), "buy")
    pa = mkpos(occ, lowpx, dict(status="open", held=False), day)
    t0 = now(); ex.step(t0, [pa])
    st = next(iter(ex.state.values()), {})
    check(st.get("status") == "buy_sent" and st.get("buy_id"), f"A: BUY limit {lowpx} accepted by Alpaca (order {st.get('buy_id')})")
    if st.get("buy_id"):
        o = api.call("GET", f"/v2/orders/{st['buy_id']}")
        check(o["status"] in ("new", "accepted", "pending_new") and o["type"] == "limit" and o["time_in_force"] == "day" and o["qty"] == "1", f"A: order shows status {o['status']}, type {o['type']}, qty {o['qty']}")
        ex.step(t0 + dt.timedelta(minutes=11), [pa])
        o = api.call("GET", f"/v2/orders/{st['buy_id']}")
        check(o["status"] == "canceled" and st["status"] == "no_buy", f"A: after the simulated 11 minutes the unfilled buy is cancelled at Alpaca (status {o['status']})")

    # Part B: buy at the ask (fills), then sell at the bid (fills)
    occ = occ2                                   # a different contract: the order id is fixed per contract and day, so Part A's cancelled order must not be reused
    q = data_get("/v1beta1/options/snapshots", feed="indicative", symbols=occ)["snapshots"][occ]["latestQuote"]
    bid, ask = q["bp"], q["ap"]
    pb = mkpos(occ, ask, dict(status="open", held=False), day)
    ex.step(now(), [pb]); key = f"{day}|{occ}"; st = ex.state.get(key, {})
    check(st.get("status") == "buy_sent", f"B: BUY limit {st.get('buy_px')} (the ask) sent")
    for _ in range(18):
        time.sleep(5); ex.step(now(), [pb])
        if ex.state[key]["status"] == "held": break
    check(ex.state[key]["status"] == "held", f"B: buy filled (avg price {ex.state[key].get('filled_px')}); state {ex.state[key]['status']}")
    if ex.state[key]["status"] == "held":
        q = data_get("/v1beta1/options/snapshots", feed="indicative", symbols=occ)["snapshots"][occ]["latestQuote"]
        exit_px = q["bp"]
        pb["vars"]["TEST = real alpaca test"] = dict(status="closed", exit_px=exit_px, exit_pt=f"{day} {now():%H:%M} PT", exit_reason="real test exit at the bid")
        ex.step(now(), [pb])
        check(ex.state[key]["status"] == "sell_sent", f"B: SELL limit {ex.state[key].get('sell_px')} (the bid) sent")
        t = now()
        for i in range(30):
            time.sleep(5); ex.step(t + dt.timedelta(seconds=5 * (i + 1) + (130 if i % 24 == 23 else 0)), [pb])
            if ex.state[key]["status"] == "done": break
        check(ex.state[key]["status"] == "done", f"B: sell filled, result {ex.state[key].get('ret_pct')}% (a small loss = the spread; state {ex.state[key]['status']})")
        for p in api.call("GET", "/v2/positions"):
            if p.get("symbol") == occ:
                check(False, f"B: position still open at Alpaca: {p.get('qty')} {occ} (sell it by hand in the paper account)")
    ex.finish(now() + dt.timedelta(hours=3))
    open_orders = [o for o in api.call("GET", "/v2/orders", params={"status": "open"}) if o.get("symbol") == occ]
    check(not open_orders, f"no test order left open ({len(open_orders)})")
    print("\n--- exec log ---"); print(open(ex.lp).read())
    print("ALERT files:", [f for f in os.listdir(d) if f.startswith("ALERT")])
    if FAILS:
        raise SystemExit("REAL TEST FAILED: " + " | ".join(FAILS))
    print("REAL TEST PASSED: login, order, fill, cancel and sell all worked against the Alpaca paper API")


if __name__ == "__main__":
    main()
