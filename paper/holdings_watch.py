"""Read-only watcher (owner, 2026-12-22: 'our scanners need to do significantly better in finding if we have any positions still holding').
Compares what the Alpaca PAPER account REALLY holds with the sender's records (alpaca_state.json on branch paper-data). Sends no order, changes nothing.
Exit code 1 (the job turns red) when ANY of these is true:
  * a short option position;
  * a position the sender does not manage (not held / sell_sent in its state): lost record, or opened by hand;
  * a same-day position still held 10 minutes after the close time (12:55 PM PT, 9:50 AM PT on an early-close day);
  * an overnight position that is past its day-2 close;
  * an open BUY order older than 15 minutes (it could fill unmanaged).
Usage: python paper/holdings_watch.py <path to alpaca_state.json>   (needs ALPACA_PAPER_KEY_ID / ALPACA_PAPER_SECRET_KEY)"""
import datetime as dt, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alpaca_exec as A


def check(now, positions, orders, state):
    """Returns (lines, problems) for `now` (Pacific), the Alpaca positions / open orders and the sender state. Pure function, tested offline."""
    day = now.date().isoformat()
    early = day in A.EARLY_CLOSES
    flat = (A.EARLY_FLAT_T if early else A.FLAT_T)
    flat_late = (dt.datetime.combine(now.date(), flat) + dt.timedelta(minutes=10)).time()
    lines, problems = [], []
    live = {st["occ"]: (k, st) for k, st in (state or {}).items() if st.get("occ") and st.get("status") in ("buy_sent", "held", "sell_sent")}
    for p in positions:
        sym = str(p.get("symbol", "")).upper()
        if not A.OCC.match(sym):
            continue
        q = float(p.get("qty") or 0)
        side = str(p.get("side") or "long")
        k, st = live.get(sym, (None, None))
        who = st["leader"] if st else "NOBODY"
        lines.append(f"{sym} qty {q:g} {side} avg {p.get('avg_entry_price')} now {p.get('current_price')} pl {p.get('unrealized_pl')} | managed by {who}" + (" (overnight, entered " + str(st.get("day")) + ")" if st and st.get("overnight") else ""))
        if q < 0 or side == "short":
            problems.append(f"{sym}: SHORT position on Alpaca paper")
        elif not st:
            problems.append(f"{sym}: held on Alpaca paper but the sender is not managing it (lost record or opened by hand)")
        elif st.get("overnight") and st.get("day") != day and now.time() >= flat_late:
            problems.append(f"{sym}: overnight position (bought {st.get('day')}) still held after the day-2 close")
        elif st.get("overnight") and st.get("day") != day and A.busdays_between(st["day"], day) >= 2:
            problems.append(f"{sym}: overnight position older than day 2 (bought {st.get('day')})")
        elif not st.get("overnight") and now.time() >= flat_late:
            problems.append(f"{sym}: still held {flat_late.strftime('%H:%M')} PT, after the close time (managed by {who})")
    for o in orders:
        if o.get("side") == "buy" and o.get("submitted_at"):
            t = dt.datetime.fromisoformat(str(o["submitted_at"]).replace("Z", "+00:00"))
            age = (now - t.astimezone(A.PT)).total_seconds() / 60
            if age > 15:
                problems.append(f"{o.get('symbol')}: open BUY order {age:.0f} min old (limit {o.get('limit_price')}); it could fill unmanaged")
    return lines, problems


def main():
    state = json.load(open(sys.argv[1])) if len(sys.argv) > 1 and os.path.exists(sys.argv[1]) else {}
    api = A.Api(os.environ["ALPACA_PAPER_KEY_ID"].strip(), os.environ["ALPACA_PAPER_SECRET_KEY"].strip())
    now = dt.datetime.now(A.PT)
    positions = api.call("GET", "/v2/positions") or []
    orders = api.call("GET", "/v2/orders", params={"status": "open", "limit": 100}) or []
    lines, problems = check(now, positions, orders, state)
    print(f"{now:%Y-%m-%d %H:%M} PT: {len(lines)} option position(s) on Alpaca paper, {len(orders)} open order(s)")
    for l in lines:
        print("  ", l)
    if problems:
        for pr in problems:
            print("##[error]HOLDINGS ALERT:", pr)
        sys.exit(1)
    print("all positions are managed and none is held past its close time")


if __name__ == "__main__":
    main()
