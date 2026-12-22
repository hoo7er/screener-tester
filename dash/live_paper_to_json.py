"""Page data for the "Live Paper" dashboard (read-only; changes no trade, order or rule).
Reads the paper-data folder `paper/`: alpaca_exec_<day>.csv (every order action the Alpaca PAPER sender took), alpaca_state.json (one record per mirrored contract),
trades.csv (the paper trader's own results), selector_chosen.json (today's strategies), ALERT_alpaca_<day>.txt, and writes four small JSON files:
  lp_status.json      one row: what the sender is doing today, the live tally, alerts
  lp_strategies.json  one row per strategy used (chosen today or ever mirrored): description, Alpaca wins/losses (live) and paper-trader wins/losses (simulated, all days)
  lp_trades.json      one row per mirrored contract: buy, sell, result in % and in dollars (1 contract = 100 shares), the paper trader's result for the same trade, skipped ones with the reason
  lp_orders.json      every order action as logged
  lp_days.json        one row per live day: trades, wins, losses, the day's average, and the running total (each trade counted equally, no compounding)
  lp_card.json        the selector's report card (rows: all rule sets, the selector's graded picks, the random control), from dash/selector_to_json.py
Usage: python3 live_paper_to_json.py <paper_dir> <out_dir> [today YYYY-MM-DD, default today in Pacific time]
A win is a trade with a result above 0 %. Results are limit-order fills on the Alpaca PAPER account (simulated money)."""
import datetime as dt
import glob
import json
import os
import re
import sys
from zoneinfo import ZoneInfo

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import selector as S  # noqa: E402

PT = ZoneInfo("America/Los_Angeles")
ENTRY = {"f": "5-minute rescans from 6:45 to 10:00 AM PT", "w": "15-minute rescans until 10:00 AM PT", "g": "only on days SPY and QQQ gap 0.5 to 5 %", "m": "buys at the mid price and sells at the ask"}
EXIT = {"P0": "VWAP stop, holds while the 5-minute trend fires, +15 % profit lock, -40 % option stop, flat at 12:45 PM PT",
        "P1": "same exits as P0, also trades SPY-gap days", "P2": "same as P0 but a fixed +15 % target", "P3": "same as P0 with a 0.25 x ATR(10) stock stop",
        "P4": "same as P0 but holds overnight and sells at 12:45 PM PT the next trading day (1-day maximum)",
        "P5": "+15 % target or -20 % stop, sold at 12:45 PM PT the next trading day (1-day maximum)",
        "P6": "same exits as P0, late-scan entries", "P7": "same as P0 plus a -20 % daily loss limit",
        "P11": "-8 % option stop, +25 % target at the bid, flat at 12:45 PM PT",
        "P12a": "same as P2f (fixed +15 % target) but the VWAP stop only fires once the stock closes 0.25 % beyond VWAP (breathing room)",
        "P12b": "same as P2f but the VWAP stop only fires once the stock closes 0.5 % beyond VWAP (breathing room)",
        "P12c": "same as P2f but the VWAP stop only fires once the stock closes 0.75 % beyond VWAP (breathing room)"}


def num(v, nd=2):
    return None if v is None or (isinstance(v, float) and v != v) else round(float(v), nd)


def base_of(t):
    b = t[:-2] if (t[-2:-1] == "c" and t[-1:].isdigit()) else t
    while b and b[-1] in "wfgm" and b != "P":
        b = b[:-1]
    return b


LEDGER_TRIAL = {"ST1": "the screener setup plus 3 or more momentum bars in the trade direction (Forward Ledger tester mom_run_3plus)",
                "ST2": "the screener setup plus a squeeze that fired after orange/red compression (Forward Ledger tester dot_fire_after_hot)",
                "ST_t0945": "setups scored 70+ whose 15-min bar closes 7:00-7:30 AM PT", "ST_t1030": "setups scored 70+ whose bar closes 7:30-8:30 AM PT", "ST_t1130": "setups scored 70+ whose bar closes 8:30-10:00 AM PT",
                "ST_dfb": "the screener setup plus a squeeze that fired after only black compression", "ST_dch": "the screener setup plus a squeeze still compressing orange/red",
                "ST_dcb": "the screener setup plus a squeeze compressing black", "ST_mom1": "the screener setup plus exactly 1 momentum bar in the trade direction",
                "ST_mom2": "the screener setup plus exactly 2 momentum bars in the trade direction", "ST_s70": "an opportunity score of 70 or more", "ST_s85": "an opportunity score of 85 or more",
                "ST_s92": "an opportunity score of 92 or more", "ST_su70": "a full screener setup with a score of 70 or more",
                "ST_hiatr": "a squeeze that fired after orange/red compression in a high-volatility stock (top third by ATR)"}


def describe(rs):
    if rs in LEDGER_TRIAL:
        return ("Trial slot from the Forward Ledger. Scans all 500 S&P 500 stocks every 15 minutes from 7:00 to 10:00 AM PT for " + LEDGER_TRIAL[rs] + ". Entries come about 12 minutes after each bar closes. "
                "Buys an ATM and a ~0.30-delta contract. Exits: " + EXIT.get("P0", "as P0") + ". No fixed hold time.")
    b = base_of(rs); suf = rs[len(b):]
    parts = ["Picks from the 7:00 AM PT screener scan"] + [ENTRY[c] for c in suf if c in ENTRY]
    return ", ".join(parts) + ". Buys an ATM and a ~0.30-delta contract. Exits: " + EXIT.get(b, "as P0") + "."


def contract(occ):
    m = re.match(r"^([A-Z]+)(\d{2})(\d{2})(\d{2})([CP])(\d{8})$", str(occ or ""))
    if not m:
        return str(occ)
    d = dt.date(2000 + int(m[2]), int(m[3]), int(m[4]))
    k = int(m[6]) / 1000
    return f"{m[1]} {d:%b} {d.day} ${k:g} {'call' if m[5] == 'C' else 'put'}"


def revisions_of(rs):
    """(count, history text) of logic changes for a rule set, from dash/rule_revisions_log.json (same rules as rule_revisions_to_json.py)."""
    try:
        log = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rule_revisions_log.json")))
    except (OSError, ValueError):
        return None, ""
    ctl = set(log.get("controls", [])); since = log.get("created", {}).get(rs, "0000-00-00"); hist = []
    for c in log["changes"]:
        a = c["applies"]
        if (a == "all" or (a == "all_but_controls" and rs not in ctl) or (isinstance(a, list) and rs in a)) and c["date"] >= since:
            hist.append(f'{c["date"][5:]}: {c["what"]}')
    return len(hist), " | ".join(hist)


def build(paper_dir, out_dir, today=None):
    os.makedirs(out_dir, exist_ok=True)
    today = today or dt.datetime.now(PT).strftime("%Y-%m-%d")
    paper = S.load(paper_dir) if os.path.exists(os.path.join(paper_dir, "trades.csv")) else pd.DataFrame(columns=["rs", "day", "ret_pct", "symbol"])
    state = json.load(open(os.path.join(paper_dir, "alpaca_state.json"))) if os.path.exists(os.path.join(paper_dir, "alpaca_state.json")) else {}
    logs = [pd.read_csv(f) for f in sorted(glob.glob(os.path.join(paper_dir, "alpaca_exec_*.csv")))]
    orders = []
    for f in sorted(glob.glob(os.path.join(paper_dir, "alpaca_exec_*.csv"))):
        d = re.search(r"alpaca_exec_(\d{4}-\d\d-\d\d)\.csv", f)[1]
        for r in pd.read_csv(f).fillna("").itertuples():
            orders.append(dict(day=d, time_pt=r.time_pt, rule_set=r.rule_set, occ_symbol=r.occ_symbol, contract=contract(r.occ_symbol), action=r.action, limit_price=num(r.limit_price) if r.limit_price != "" else None,
                               status=r.status, note=str(r.note)))
    orders.sort(key=lambda o: (o["day"], o["time_pt"]), reverse=True)
    for i, o in enumerate(orders):
        o["id"] = i + 1
    # chosen today
    chosen, tiers, valid = [], {}, None
    try:
        j = json.load(open(os.path.join(paper_dir, "selector_chosen.json")))
        valid = str(j.get("valid_for"))
        if valid == today:
            chosen = list(j.get("chosen") or [])
            tiers = {c: (j.get("detail", {}).get(c, {}) or {}).get("tier", "PROVISIONAL") for c in chosen}
        next_chosen = list(j.get("chosen") or []) if valid > today else []
        if valid > today:
            tiers = {c: (j.get("detail", {}).get(c, {}) or {}).get("tier", "PROVISIONAL") for c in next_chosen}
    except Exception:
        next_chosen = []
    # trades
    pm = {}
    for r in paper.itertuples():
        pm[(str(r.day), str(r.symbol).replace(" ", ""), r.rs)] = r.ret_pct
    trades = []
    for key, st in state.items():
        sym, leader = st.get("occ"), st.get("leader")
        status = st.get("status")
        label = {"buy_sent": "buying", "held": "open", "sell_sent": "selling", "done": "closed", "no_buy": "not filled", "skipped": "skipped", "closed_outside": "closed by hand"}.get(status, status)
        bf, sf, ret = st.get("filled_px"), st.get("sell_fill"), st.get("ret_pct")
        if sf is None and status == "done" and bf and ret is not None:
            sf = round(bf * (1 + ret / 100), 2)
        usd = round((sf - bf) * 100, 2) if (sf is not None and bf) else None
        trades.append(dict(day=st.get("day"), contract=contract(sym), occ_symbol=sym, rule_set=leader, state=label, buy_limit=num(st.get("buy_px")), buy_fill=num(bf), sell_fill=num(sf),
                           result_pct=num(ret), result_usd=usd, paper_result_pct=num(pm.get((st.get("day"), str(sym), leader))), note=st.get("note", "") or ""))
    trades.sort(key=lambda t: (t["day"], t["contract"]), reverse=True)
    trades_state = list(trades)                                                # what the sender itself managed (the daily review and the strategy table use only these)
    hand = []                                                                  # positions closed BY HAND that the sender had lost track of (owner, 2026-12-22: "i have a win today from a sold position i had to manually do and its not counting that one")
    try:
        import alpaca_truth as AT0
        ids = {str(x) for f in glob.glob(os.path.join(paper_dir, "alpaca_exec_*.csv")) for x in pd.read_csv(f).fillna("")["order_id"]} | {str(st.get(k)) for st in state.values() for k in ("buy_id", "sell_id")}
        hand = AT0.hand_closed(paper_dir, {st.get("occ") for st in state.values() if st.get("occ")}, ids)
    except Exception:
        hand = []
    for h in hand:
        trades.append(dict(day=h["day"], contract=contract(h["symbol"]), occ_symbol=h["symbol"], rule_set="BY HAND", state="closed", buy_limit=None, buy_fill=num(h["buy"]), sell_fill=num(h["sell"]),
                           result_pct=num(h["pct"]), result_usd=h["usd"], paper_result_pct=None, note=f"bought by the sender, but its record was lost; sold by hand at {h['time_pt']} PT. Counted in the totals, not in any strategy."))
    trades.sort(key=lambda t: (t["day"], t["contract"]), reverse=True)
    closed = [t for t in trades if t["state"] == "closed" and t["result_pct"] is not None]
    wins = [t for t in closed if t["result_pct"] > 0]
    # strategies
    used = set(chosen) | set(next_chosen) | {t["rule_set"] for t in trades_state if t["rule_set"]} | {o["rule_set"] for o in orders if o["rule_set"]}
    strategies = []
    for rs in sorted(used):
        pc = paper[paper.rs == rs]
        ac = [t for t in closed if t["rule_set"] == rs]
        strategies.append(dict(rule_set=rs, today="today" if rs in chosen else "next day" if rs in next_chosen else "", tier=tiers.get(rs, ""), description=describe(rs),
                               live_trades=len(ac), live_wins=sum(1 for t in ac if t["result_pct"] > 0), live_losses=sum(1 for t in ac if t["result_pct"] <= 0),
                               live_avg_pct=num(sum(t["result_pct"] for t in ac) / len(ac)) if ac else None,
                               paper_trades=int(len(pc)), paper_wins=int((pc.ret_pct > 0).sum()), paper_losses=int((pc.ret_pct <= 0).sum()),
                               paper_avg_pct=num(pc.ret_pct.mean()) if len(pc) else None, paper_days=int(pc.day.nunique()),
                               revisions=revisions_of(rs)[0], revisions_history=revisions_of(rs)[1]))
    strategies.sort(key=lambda s: (s["today"] == "", s["rule_set"]))
    days = []
    cp = cu = cw = cl = 0
    for d in sorted({t["day"] for t in closed}):
        g = [t for t in closed if t["day"] == d]
        w = sum(1 for t in g if t["result_pct"] > 0)
        cp += sum(t["result_pct"] for t in g); cu += sum(t["result_usd"] or 0 for t in g); cw += w; cl += len(g) - w
        days.append(dict(day=d, trades=len(g), wins=w, losses=len(g) - w, day_avg_pct=num(sum(t["result_pct"] for t in g) / len(g)), day_usd=round(sum(t["result_usd"] or 0 for t in g), 2),
                         cum_pct=round(cp, 2), cum_usd=round(cu, 2), cum_wins=cw, cum_losses=cl))
    both = [t for t in closed if t["paper_result_pct"] is not None]
    card = []
    try:
        import selector_to_json as STJ
        import tempfile
        h, _rows, _tr = STJ.build(paper_dir, tempfile.mkdtemp())
        ctl = f"{h['control_trades']} trades over {h['control_days']} days" if h["control_trades"] else "no data yet"
        def pc(v, unit):
            return "—" if v is None else f"{v:+.2f} % {unit}"
        card = [dict(item="All rule sets (average)", result=pc(h["all_avg_trade"], "per trade"), basis=f"{h['all_trades']} trades", note=f"{h['all_win_pct']} % of trades won"),
                dict(item="Selector's picks, graded day by day", result=pc(h["selector_graded_avg"], "per day"), basis=f"{h['graded_days']} of {h['graded_needed']} graded days",
                     note=f"average rule set {pc(h['field_graded_avg'], 'per day')}. " + ("Too early to judge." if h["graded_days"] < h["graded_needed"] else str(h["verdict"])))]
    except Exception as e:
        card = [dict(item="Selector report card", result="—", basis="", note="could not be built: " + type(e).__name__)]
    alerts = []
    for f in sorted(glob.glob(os.path.join(paper_dir, "ALERT_alpaca_*.txt"))):
        alerts += [f"{os.path.basename(f)[13:23]} {ln.strip()}" for ln in open(f) if ln.strip()]
    try:                                                                       # known explanations (dash/lp_annotations.json), e.g. the CRM put the sender lost track of on Dec 21
        _notes = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lp_annotations.json"))).get("contract_notes", {})
        alerts = [a + "".join(f" [Update: {n}]" for sym, n in _notes.items() if sym in a) for a in alerts]
    except Exception:
        pass
    todays = [o for o in orders if o["day"] == today]
    if alerts and any(a.startswith(today) for a in alerts):
        sender = "ALERT: see below"
    elif chosen and todays:
        sender = f"Active today: {sum(1 for o in todays if o['action'] == 'BUY' and o['status'] == 'sent')} buys sent"
    elif chosen:
        sender = "Ready: waiting for the first trade that passes the rules"
    elif next_chosen:
        sender = "Waiting for the next trading day (first live orders are sent then)"
    else:
        sender = "No strategy chosen for today: nothing is sent"
    real_line = ""                                                             # what Alpaca itself shows for today (the sender's fills and any made by hand)
    try:
        fj = json.load(open(os.path.join(paper_dir, f"alpaca_fills_{today}.json")))
        mine_ids = {str(o.get("order_id", "")) for o in pd.read_csv(os.path.join(paper_dir, f"alpaca_exec_{today}.csv")).fillna("").to_dict("records")}
        fills = fj.get("fills") or []
        cash = sum((1 if str(x.get("side")).startswith("sell") else -1) * float(x.get("price") or 0) * float(x.get("qty") or 0) * 100 for x in fills)
        outside = [x for x in fills if str(x.get("order_id")) not in mine_ids]
        real_line = f"Alpaca account today: {len(fills)} fills, net cash {cash:+,.2f} USD (contracts still open count as money out); {len(outside)} fill(s) not sent by the bot (by hand)" if fills else "Alpaca account today: no fills yet"
    except Exception:
        real_line = ""
    alpaca_json = ""                                                           # the account's own numbers (paper/alpaca_eod.py), per contract, FIFO-matched
    try:
        import alpaca_truth as AT
        at = AT.build(paper_dir, today)
        if at["today_fills"] or at["equity"]:
            alpaca_json = json.dumps(at)
            real_line = AT.summary(at) or real_line
    except Exception as e:
        alpaca_json = ""
    head = dict(real_account=real_line, alpaca_json=alpaca_json, as_of=dt.datetime.now(PT).strftime("%Y-%m-%d %H:%M PT"), today=today, sender=sender, strategies_today=", ".join(chosen) or "none", 
                next_strategies=", ".join(next_chosen), first_live_day=min([o["day"] for o in orders], default=None),
                live_closed=len(closed), live_wins=len(wins), live_losses=len(closed) - len(wins), live_open=sum(1 for t in trades if t["state"] in ("open", "buying", "selling")),
                live_skipped=sum(1 for t in trades if t["state"] == "skipped"), live_not_filled=sum(1 for t in trades if t["state"] == "not filled"),
                live_usd=round(sum(t["result_usd"] for t in closed if t["result_usd"] is not None), 2), live_avg_pct=num(sum(t["result_pct"] for t in closed) / len(closed)) if closed else None,
                alerts=" | ".join(alerts[-3:]), alert_count=len(alerts), hand_closed=len(hand), hand_usd=round(sum(h["usd"] for h in hand), 2),
                matched_n=len(both), matched_live_avg=num(sum(t["result_pct"] for t in both) / len(both)) if both else None,
                matched_paper_avg=num(sum(t["paper_result_pct"] for t in both) / len(both)) if both else None)
    review_rows = []
    try:
        import daily_review as DR
        loss, review_rows, hypo = DR.build(paper, paper_dir, trades_state, out_dir, os.path.dirname(os.path.abspath(__file__)))
        head["post_mortem"] = DR.post_mortem(review_rows, loss, today)
        hd = [h for h in hand if h["day"] == today]
        if hd:
            head["post_mortem"] += " Closed by hand today (counted in the totals above, not in any strategy): " + "; ".join(f"{contract(h['symbol'])} {h['usd']:+.0f} USD ({h['pct']:+.1f} %)" for h in hd) + "."
    except Exception as e:
        loss, hypo = [], []
        for nm in ("lp_loss", "lp_review", "lp_hypo"):
            json.dump([], open(os.path.join(out_dir, nm + ".json"), "w"))
        head["post_mortem"] = "Daily review could not be built: " + type(e).__name__ + " " + str(e)[:120]
    for name, rows in (("lp_status", [head]), ("lp_strategies", strategies), ("lp_trades", trades), ("lp_orders", orders), ("lp_days", days), ("lp_card", card)):
        json.dump(rows, open(os.path.join(out_dir, name + ".json"), "w"), indent=1)
    return head, strategies, trades, orders


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    h, s, t, o = build(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    print(f"live paper data: {len(s)} strategies, {len(t)} mirrored contracts ({h['live_closed']} closed, {h['live_wins']} wins, {h['live_losses']} losses), {len(o)} order actions | {h['sender']} | strategies today: {h['strategies_today']}")
