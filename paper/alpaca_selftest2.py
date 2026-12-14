"""Real test 2 of the Alpaca PAPER sender (manual workflow alpaca_test2.yml): (1) a wrong key raises the alert; (2) the REALISTIC buy price (mid + 1/4 spread) on a contract with a ~4 % spread:
does it fill within the 10-minute wait?; (3) restart safety with the real API (state kept, and state lost); (4) if it fills, the sell at the bid. Cleans up after itself (limit sell at the bid)."""
import datetime as dt
import os
import sys
import tempfile
import time

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alpaca_exec as A  # noqa: E402
import alpaca_selftest as T  # noqa: E402  (check(), data_get(), FAILS, KID, SEC)

now = lambda: dt.datetime.now(A.PT)
day = str(now().date())
os.environ["ALPACA_EXECUTE"] = "paper"


def pick_realistic():
    """A liquid option whose spread is near 4 % (like the paper trader's real entries), ask 0.40 to 4.00, 3 to 12 days out."""
    best = None
    today = dt.date.today()
    for und in ("SPY", "QQQ", "IWM"):
        px = float(T.data_get(f"/v2/stocks/{und}/trades/latest", feed="iex")["trade"]["p"])
        snaps = T.data_get(f"/v1beta1/options/snapshots/{und}", feed="indicative", type="call", limit=1000, strike_price_gte=round(px * 0.99), strike_price_lte=round(px * 1.03),
                           expiration_date_gte=str(today + dt.timedelta(days=3)), expiration_date_lte=str(today + dt.timedelta(days=12))).get("snapshots", {})
        for sym, s in snaps.items():
            q = s.get("latestQuote") or {}
            bid, ask = q.get("bp"), q.get("ap")
            if not bid or not ask or ask <= bid or not (0.40 <= ask <= 4.0):
                continue
            spr = (ask - bid) / ((ask + bid) / 2) * 100
            if best is None or abs(spr - 4.0) < abs(best[0] - 4.0):
                best = (spr, sym, bid, ask)
    if not best:
        raise SystemExit("no suitable option quote found")
    print(f"realistic test contract {best[1]} bid {best[2]} ask {best[3]} spread {best[0]:.1f} %", flush=True)
    return best


def quote(sym):
    q = T.data_get("/v1beta1/options/snapshots", feed="indicative", symbols=sym)["snapshots"][sym]["latestQuote"]
    return q["bp"], q["ap"]


def pos(sym, entry_px, spread, state):
    return dict(day=day, ticker=sym[:3], side="CALL", symbol=sym, spread_pct=spread, entry_px=entry_px, entry_pt=f"{day} {now():%H:%M} PT", vars={"TEST = real alpaca test 2": state})


def main():
    # 1 wrong key -> alert
    d0 = tempfile.mkdtemp(); out = []
    exb = A.Executor(A.Api("BADKEYID", "BADSECRET"), d0, day, ("TEST",), {}, out.append)
    exb.step(now(), [pos("SPY261218C00700000", 1.0, 3.0, dict(status="open", held=False))])
    T.check(exb.dead and os.path.exists(f"{d0}/ALERT_alpaca_{day}.txt") and any("##[error]" in x for x in out), "1: a wrong key is rejected by Alpaca and raises the ALERT (file + ##[error] line)")
    ks = A.os.environ.pop("ALPACA_PAPER_KEY_ID", None); A.os.environ["ALPACA_PAPER_KEY_ID"] = "BADKEYID"; A.os.environ["ALPACA_PAPER_SECRET_KEY"] = "BADSECRET"
    out2 = []
    T.check(A.start(d0, day, __import__("threading").Event(), out2.append) is None, "1b: start() with a wrong key does not start the sender")
    A.os.environ["ALPACA_PAPER_KEY_ID"], A.os.environ["ALPACA_PAPER_SECRET_KEY"] = T.KID, T.SEC

    api = A.Api(T.KID, T.SEC)
    spr, sym, bid, ask = pick_realistic()
    mid = (bid + ask) / 2; entry = round(mid + 0.25 * (ask - bid), 4)
    d = tempfile.mkdtemp(); lg = []
    ex = A.Executor(api, d, day, ("TEST",), {}, lambda m: (print(m, flush=True), lg.append(m)))
    ex.salt = f"-u{int(time.time())}"
    p = pos(sym, entry, spr, dict(status="open", held=False)); key = f"{day}|{sym}"
    t_start = now(); ex.step(t_start, [p]); st = ex.state.get(key, {})
    T.check(st.get("status") == "buy_sent", f"2: BUY at mid + 1/4 spread = {st.get('buy_px')} (bid {bid}, mid {mid:.3f}, ask {ask}) sent")
    oid = st.get("buy_id")

    # 3 restart with state kept / with state lost
    ex2 = A.Executor(api, d, day, ("TEST",), {}, lambda m: print(m, flush=True)); ex2.salt = ex.salt
    ex2.step(now(), [p])
    openo = [o for o in api.call("GET", "/v2/orders", params={"status": "open", "symbols": sym})]
    T.check(len(openo) <= 1 and ex2.state[key]["buy_id"] == oid, f"3a: restart with saved state: same order {oid[:8]}, no second BUY (open orders for it: {len(openo)})")
    d3 = tempfile.mkdtemp(); ex3 = A.Executor(api, d3, day, ("TEST",), {}, lambda m: print(m, flush=True)); ex3.salt = ex.salt
    ex3.step(now(), [p])
    openo = [o for o in api.call("GET", "/v2/orders", params={"status": "open", "symbols": sym})]
    T.check(ex3.state.get(key, {}).get("buy_id") == oid and len(openo) <= 1, f"3b: restart with LOST state: the same order is picked up again, no duplicate BUY (state order {str(ex3.state.get(key, {}).get('buy_id'))[:8]})")

    # 2 wait for the realistic buy to fill (the sender's own 10-minute rule cancels it)
    filled_at = None
    while now() - t_start < dt.timedelta(minutes=10, seconds=45):
        time.sleep(15); ex.step(now(), [p]); s = ex.state[key]["status"]
        b, a = quote(sym)
        if s != "buy_sent":
            filled_at = now(); print(f"after {(now() - t_start).seconds}s: {s}  (quote bid {b} ask {a}; our limit {st['buy_px']})", flush=True); break
    s = ex.state[key]["status"]
    print(f"RESULT realistic buy (limit mid+1/4 spread, spread {spr:.1f} %): {'FILLED after ' + str((filled_at - t_start).seconds) + ' s' if s == 'held' else 'NOT filled: ' + s}", flush=True)
    if s == "held":
        b, a = quote(sym)
        p["vars"]["TEST = real alpaca test 2"] = dict(status="closed", exit_px=b, exit_pt=f"{day} {now():%H:%M} PT", exit_reason="real test exit at the bid")
        ex.step(now(), [p])
        for i in range(24):
            time.sleep(5); ex.step(now() + dt.timedelta(seconds=130 if i == 12 else 0), [p])
            if ex.state[key]["status"] == "done": break
        T.check(ex.state[key]["status"] == "done", f"4: sell at the bid filled, result {ex.state[key].get('ret_pct')} %")
    # cleanup: cancel anything open on this contract, sell any leftover at the bid
    for o in api.call("GET", "/v2/orders", params={"status": "open", "symbols": sym}):
        api.call("DELETE", f"/v2/orders/{o['id']}")
    for ps in api.call("GET", "/v2/positions"):
        if ps.get("symbol") == sym:
            b, a = quote(sym); px = A.round_px(max(b - 0.05, 0.01), "sell")
            o = api.call("POST", "/v2/orders", body=dict(symbol=sym, qty=str(int(float(ps["qty"]))), side="sell", type="limit", time_in_force="day", limit_price=f"{px:.2f}", client_order_id=f"scr-test2-flat-{int(time.time())}"))
            time.sleep(15); print("cleanup sell", o["id"], api.call("GET", f"/v2/orders/{o['id']}")["status"], flush=True)
    print("\n--- exec log ---"); print(open(ex.lp).read() if os.path.exists(ex.lp) else "")
    if T.FAILS:
        raise SystemExit("REAL TEST 2 FAILED: " + " | ".join(T.FAILS))
    print("REAL TEST 2 PASSED (see the RESULT line for the realistic-buy fill behaviour)")


if __name__ == "__main__":
    main()
