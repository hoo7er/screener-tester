"""Alpaca PAPER order sender (added 2026-12-14). Mirrors the paper trader's trades for the selector's chosen rule sets into the user's Alpaca PAPER account (simulated money).

OFF unless the environment variable ALPACA_EXECUTE is exactly "paper" AND the secrets ALPACA_PAPER_KEY_ID and ALPACA_PAPER_SECRET_KEY are present.
Only https://paper-api.alpaca.markets is ever called (anything else is refused). The keys are read from the environment, sent only in the two request headers and never printed or written.
It reads the trader's positions.json (read-only) and never changes the paper trader, its rule sets or its results.

Rules
  * Which rule sets: only the selector's choice for TODAY (selector_chosen.json with valid_for = today). No choice for today -> nothing is sent (the ST1/ST2/STC fallback of the dry-run log is NOT used for real orders).
  * Limit orders only, day orders, 1 contract. BUY at the trader's entry price; SELL at the trader's exit price when it sells (stepped down 3 % every 2 minutes if not filled, never below half the trader's price).
  * One Alpaca position per contract per entry day: when two chosen rule sets hold the same contract, the first (best-ranked) one that entered is the LEADER; the others are ignored and the exit follows the leader.
  * A BUY that has not filled after 10 minutes (or when the trader has already sold) is cancelled. A SELL is placed only for what actually filled.
  * Entries the executor sees more than 20 minutes after the trader entered (for example after a restart) are skipped as stale.
  * Overnight rule sets (P4/P5 families, which hold to 12:45 PM PT the next trading day) are never mirrored: such an entry is logged as skipped, and if a same-day rule set entered the same contract the buy follows that one.
  * Spread: only entries whose option bid-ask spread (spread_pct in positions.json, measured by the trader at entry) is 9 % or less are mirrored (owner 2026-12-21; was 5 %); a missing value is skipped.
  * Caps: MAX_BUYS_PER_DAY, MAX_PREMIUM_PER_ORDER, MAX_DAY_PREMIUM, MAX_OPEN_CONTRACTS. Kill switch: a file alpaca_halt.txt in the paper folder stops new BUY orders (SELL orders still go out).
  * Position check (added 2026-12-15 after AMZN261224P00255000: a hand-sold position was sold again by the sender and opened a short): before ANY sell the sender asks Alpaca how many contracts it really holds. Less than 1 -> nothing is sold, the contract is marked closed outside the sender and an ALERT is written. A short (negative quantity) is never touched, only alerted. If Alpaca cannot answer, nothing is sold this cycle and the check is retried. Every poll-minute the sender also compares Alpaca's option positions with its own state: a held contract that vanished is marked closed outside; a position the sender did not open (opened by hand) or any short raises an ALERT and is never touched. Sell orders also carry position_intent=sell_to_close, so Alpaca itself refuses a sell that would open a short.
  * BUY price (owner, 2026-12-15): starts at the mid price (rounded down to a tick), cancelled and re-sent higher about every 75 s up to the trader's entry price, never at the ask; cancelled after 10 minutes.
  * Profit ladder (owner, 2026-12-15): target 15 % in hour 1 after the fill, 8 % in hour 2, 5 % in hour 3, any profit from hour 4; once reached, hold while the bid rises and sell when it turns down (see ladder()).
  * Orphans (added 2026-12-22 after CRM261231P00155000: a run was cancelled right after it sent a buy, the order filled 10 minutes later and nothing managed it overnight): every order of this sender has a client_order_id starting 'scr-'. Each minute the sender (a) cancels open 'scr-' BUY orders today that its own state does not know, and (b) when Alpaca holds a long the state does not know, looks the contract up in the last days' orders; if a filled 'scr-' buy is there, it ADOPTS the position (and any open 'scr-' sell) and manages it: +15 % lock at the bid, the profit ladder, the no-comeback stop, flat at 12:45 PM PT (the clock starts at the adoption). A position with no 'scr-' buy (really opened by hand) is still only alerted.
  * Idempotent: deterministic client_order_id per contract, state kept in alpaca_state.json, so a restarted run never buys the same contract twice.
Outputs in the paper folder: alpaca_exec_<day>.csv (every order action and its result), alpaca_state.json, ALERT_alpaca_<day>.txt when something is wrong (login rejected, repeated API errors, a position that could not be sold).
Nothing here can raise into the trader: the loop runs in its own thread and catches everything.
"""
import csv
import datetime as dt
import hashlib
import json
import math
import os
import re
import threading
import time
from zoneinfo import ZoneInfo

PT = ZoneInfo("America/Los_Angeles")
ALPACA_BASE = "https://paper-api.alpaca.markets"
QTY = 1
MAX_BUYS_PER_DAY = 25                      # user, 2026-12-16: paper money, collect more data (was 8)
MAX_PREMIUM_PER_ORDER = 2500.0              # was 1000
MAX_DAY_PREMIUM = 15000.0                # was 4000, raised so 25 buys fit
MAX_OPEN_CONTRACTS = 15                     # was 6
STOCK_MIN_PRICE, STOCK_MAX_PRICE = 10.0, 220.0   # FOUNDATIONAL RULE (owner, 2026-12-21): Live Paper only trades stocks priced $10 to $220 at entry, for every strategy (dash/PROTOCOL.md)
EARLIEST_BUY = dt.time(7, 0)              # owner decision 2026-12-23: moved from 7:15 to 7:00 AM PT. Originally owner authority, 2026-12-17: paper trades entered 6:30-7:14 AM PT lost far more (7:00-7:14: avg -20 %, 3 % won on 384 trades; before 7:00: -16 %) than later ones (7:45-8:29: -1.3 %, 45 % won), so Alpaca buys nothing before 7:15 PT
MAX_SPREAD_PCT = 9.0                       # owner, 2026-12-21: 'lets allow up to 8%' (was 5 % since 2026-12-14): only mirror entries whose option bid-ask spread was 9 % or less; the buy still starts at the mid and never reaches the ask
STALE_ENTRY_MIN = 20
BUY_WAIT_MIN = 10
BUY_STEP_S = 75                            # owner, 2026-12-15 (option 2): a BUY starts at the mid price; about every 75 s it is cancelled and re-sent higher (about 4 steps) up to the trader's entry price, never above it and never at the ask
BUY_STEPS = 4
LADDER = (15.0, 8.0, 5.0, 0.0)             # owner, 2026-12-15: profit target by hour since the fill: hour 1 15 %, hour 2 8 %, hour 3 5 %, hour 4 and later any profit (the trader's +15 % lock, VWAP stop, -40 % and the 12:45 flat still apply)
LADDER_DROP = 0.02                         # 1-minute data only: sell when the bid is this far (2 %) under the highest bid since the target was reached; provisional, to be tuned on the minute log
SELL_WAIT_S = 120
SELL_STEP = 0.03
NOCOMEBACK = ((60, -15.0), (20, -25.0))     # owner, 2026-12-17: "no comeback" stop on the bid: (minutes since the fill, loss %): down 15 % or more after 1 hour, or 25 % or more after 20 minutes, means break-even is very unlikely, so sell
SELL_WAIT_STOP_S = 30                     # stop-loss exits: get out fast (waits 30 s, i.e. 1-2 polls, then steps down 5 %); profit targets and the close keep the patient 120 s / 3 %
SELL_STEP_STOP = 0.05
QUOTE_SANITY = 0.80                        # an Alpaca bid is used for a stop-loss sell only if it is within 20 % below the trader's exit price (otherwise the data is distrusted)
SELL_FLOOR = 0.5
POLL_S = 20
FLAT_T = dt.time(12, 45)                    # same-day close: the trader flats at 12:45 PM PT; adopted positions follow the same clock
EARLY_CLOSES = {"2026-12-24", "2027-11-26"}   # exchange closes 1:00 PM ET = 10:00 AM PT (options 10:15 AM PT): owner 2026-12-22, "it can do a day trade on thursday if there is time, but all positions must be sold"
EARLY_LAST_BUY = dt.time(8, 45)             # early-close day: no buys after 8:45 AM PT
EARLY_FLAT_T = dt.time(9, 40)               # early-close day: everything is sold at 9:40 AM PT (the trader flats then; fallback sale at the bid 5 minutes later)
MAX_OVERNIGHT = 3                          # owner, 2026-12-22: "i think we should allow overnight positions, force a 2-3 day sell": at most 3 overnight contracts open at once
OVERNIGHT_FLAT_T = dt.time(12, 50)          # fallback day-2 sale (the trader's own day-2 time stop at 12:45 PT normally fires first and is mirrored)
EXCHANGE_HOLIDAYS = {"2026-12-25", "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31", "2027-06-18", "2027-07-05", "2027-09-06", "2027-11-25", "2027-12-24", "2026-12-24", "2027-11-26"}   # closed days AND early closes (10:00 AM PT): no overnight entry the day before; keep in step with run_daily.HOLIDAYS
ORPHAN_LOOKBACK_D = 6                       # how far back the order list is searched when adopting
OCC = re.compile(r"^[A-Z]{1,6}\d{6}[CP]\d{8}$")
AUTH_CODES = (401, 403)


def is_auth_error(code, msg=""):
    """401 is always a login problem. Alpaca also answers 403 when an order is refused for lack of buying power or shares: that is an order problem, not a login problem (it must not stop all trading)."""
    m = str(msg).lower()
    return code == 401 or (code == 403 and "buying power" not in m and "insufficient" not in m and "not enough" not in m)


def overnight(rs):
    """P4 and P5 families and their S&P 500 twins (STP4, STP4m, STP5 ...) hold to 12:45 PM PT of the next trading day (suffix letters w/f/g/m and cN twins ignored)."""
    rs = "P" + rs[3:] if str(rs).startswith("STP") else rs
    b = rs[:-2] if (rs[-2:-1] == "c" and rs[-1:].isdigit()) else rs
    while b and b[-1] in "wfgm" and b != "P":
        b = b[:-1]
    return b in ("P4", "P5")


def next_day_ok_for_overnight(day):
    """True when `day` is Monday-Thursday and the next weekday is a normal full trading day (no weekend, holiday or early close in between)."""
    d = dt.date.fromisoformat(str(day))
    if d.weekday() >= 4:
        return False
    return (d + dt.timedelta(days=1)).isoformat() not in EXCHANGE_HOLIDAYS


def busdays_between(a, b):
    """Weekdays from date a up to date b (Mon-Fri; holidays are not removed)."""
    d, e, n = dt.date.fromisoformat(str(a)), dt.date.fromisoformat(str(b)), 0
    while d < e:
        d += dt.timedelta(days=1)
        n += d.weekday() < 5
    return n


def tok(v):
    return str(v).split(" ")[0]


def occ_symbol(s):
    s = re.sub(r"\s+", "", str(s or "")).upper()
    return s if OCC.match(s) else None


def tick(price):
    return 0.05 if price >= 3 else 0.01


def round_px(price, side, step=None):
    """Whole ticks: BUY rounds up (a marketable limit never rounds against a fill), SELL rounds down."""
    t = step or tick(price)
    n = price / t
    n = math.ceil(n - 1e-9) if side == "buy" else math.floor(n + 1e-9)
    return round(max(n * t, 0.01), 2)


def parse_pt(s):
    m = re.match(r"(\d{4}-\d\d-\d\d) (\d\d):(\d\d)", str(s))
    return dt.datetime(int(m[1][:4]), int(m[1][5:7]), int(m[1][8:10]), int(m[2]), int(m[3]), tzinfo=PT) if m else None


class ApiError(Exception):
    def __init__(self, code, msg):
        super().__init__(f"HTTP {code}: {msg}")
        self.code, self.msg = code, msg


class Api:
    def __init__(self, key_id, secret, base=None):
        base = base or ALPACA_BASE
        if base.rstrip("/") != ALPACA_BASE:
            raise SystemExit(f"refusing {base}: only {ALPACA_BASE} (paper) is allowed")
        self.base, self._h = base.rstrip("/"), {"APCA-API-KEY-ID": key_id, "APCA-API-SECRET-KEY": secret}

    def call(self, method, path, body=None, params=None):
        import requests
        try:
            r = requests.request(method, self.base + path, headers=self._h, json=body, params=params, timeout=12)
        except Exception as e:
            raise ApiError(0, type(e).__name__)
        if r.status_code >= 300:
            raise ApiError(r.status_code, (r.text or "")[:200])
        return r.json() if r.text else {}


class Executor:
    def __init__(self, api, paper_dir, day, sets, tiers=None, log=print):
        self.api, self.dir, self.day, self.sets, self.tiers, self.log = api, paper_dir, str(day), tuple(sets), tiers or {}, log
        self.sp, self.lp = os.path.join(paper_dir, "alpaca_state.json"), os.path.join(paper_dir, f"alpaca_exec_{self.day}.csv")
        self.state = json.load(open(self.sp)) if os.path.exists(self.sp) else {}
        self.errs, self.alerted, self.dead, self.salt = 0, set(), False, ""
        self._orph_rows, self._adopt_tried = {}, set()
        self.early = str(day) in EARLY_CLOSES
        self.flat_t = EARLY_FLAT_T if self.early else FLAT_T

    # ---------- bookkeeping ----------
    def save(self):
        tmp = self.sp + ".tmp"
        json.dump(self.state, open(tmp, "w"), indent=1)
        os.replace(tmp, self.sp)

    def row(self, now, rs, sym, action, px, status, note="", oid=""):
        new = not os.path.exists(self.lp)
        with open(self.lp, "a", newline="") as f:
            w = csv.writer(f)
            if new:
                w.writerow(["time_pt", "rule_set", "tier", "occ_symbol", "action", "limit_price", "status", "order_id", "note"])
            w.writerow([now.strftime("%H:%M:%S"), rs, self.tiers.get(rs, ""), sym, action, px, status, oid, note])
        self.log(f"alpaca {action} {sym} {px} {status} {note}".strip())

    def alert(self, now, key, text):
        if key in self.alerted:
            return
        self.alerted.add(key)
        with open(os.path.join(self.dir, f"ALERT_alpaca_{self.day}.txt"), "a") as f:
            f.write(f"{now:%H:%M} PT {text}\n")
        self.log(f"##[error]ALERT alpaca: {text}")

    def api_call(self, now, *a, **k):
        try:
            r = self.api.call(*a, **k)
            self.errs = 0
            return r
        except ApiError as e:
            if is_auth_error(e.code, e.msg):
                self.dead = True
                self.alert(now, "auth", f"Alpaca paper login rejected ({e.code}). Check the secrets ALPACA_PAPER_KEY_ID / ALPACA_PAPER_SECRET_KEY. No more orders will be sent today.")
            elif e.code in (0, 429) or e.code >= 500:
                self.errs += 1
                if self.errs >= 5:
                    self.alert(now, "errs", f"Alpaca API failing repeatedly (last: HTTP {e.code}).")
            raise

    # ---------- orders ----------
    def place(self, now, rs, occ, side, px, cid, intent=True):
        body = dict(symbol=occ, qty=str(QTY), side=side, type="limit", time_in_force="day", limit_price=f"{px:.2f}", client_order_id=cid)
        if intent:                                                                 # server-side guard: a sell_to_close that has nothing to close is refused by Alpaca instead of opening a short
            body["position_intent"] = "buy_to_open" if side == "buy" else "sell_to_close"
        try:
            return self.api_call(now, "POST", "/v2/orders", body=body)
        except ApiError as e:
            m = e.msg.lower()
            if e.code == 422 and "position_intent" in m and intent:                 # Alpaca did not accept the field: send without it (the position check above still protects every sell)
                return self.place(now, rs, occ, side, px, cid, intent=False)
            if e.code == 422 and "client_order_id" in m:                       # already sent before a restart: pick the existing order up
                return self.api_call(now, "GET", "/v2/orders:by_client_order_id", params={"client_order_id": cid})
            if e.code == 422 and "price" in m and "increment" in m or e.code == 422 and "tick" in m:
                px2 = round_px(px, "sell", 0.05 if tick(px) < 0.05 else 0.10)   # always rounds DOWN: a buy is never pushed above the mid
                body.update(limit_price=f"{px2:.2f}", client_order_id=cid + "x")
                return self.api_call(now, "POST", "/v2/orders", body=body)
            raise

    def alp_quote(self, occ):
        """Alpaca's own latest (bid, ask) for the contract, or None. Best effort: any failure returns None and nothing depends on it being there."""
        try:
            if getattr(self, "quote_fn", None):
                return self.quote_fn(occ)
            import requests
            r = requests.get("https://data.alpaca.markets/v1beta1/options/quotes/latest", headers=self.api._h, params={"symbols": occ, "feed": "indicative"}, timeout=6)
            if r.status_code >= 300:
                return None
            q = (r.json().get("quotes") or {}).get(occ) or {}
            b, a = float(q.get("bp") or 0), float(q.get("ap") or 0)
            return (b, a) if b > 0 and a > 0 else None
        except Exception:
            return None

    def held_qty(self, now, occ):
        """Contracts Alpaca really holds for occ: >0 long, <0 short, 0 none. Raises ApiError when Alpaca cannot answer (the caller must then NOT sell)."""
        try:
            p = self.api_call(now, "GET", f"/v2/positions/{occ}")
        except ApiError as e:
            if e.code == 404:
                return 0.0
            raise
        return self._signed_qty(p)

    @staticmethod
    def _signed_qty(p):
        q = float(p.get("qty") or 0)
        return -abs(q) if str(p.get("side", "")).lower() == "short" else q

    def closed_outside(self, now, key, st, why):
        """The position is gone at Alpaca (closed by hand): stop managing it, send no sell, tell the owner."""
        st["status"] = "closed_outside"
        self.row(now, st["leader"], st["occ"], "SELL", st.get("sell_px", st.get("buy_px")), "skipped", why, st.get("sell_id") or st.get("buy_id") or "")
        self.alert(now, "outside:" + key, f"{st['occ']}: {why} The sender sent no sell. Check the account.")

    def reconcile(self, now):
        """At most once a minute: compare Alpaca's option positions with the sender's state. Never sends an order."""
        last = getattr(self, "_rec_t", None)
        if last is not None and (now - last).total_seconds() < 60:
            return
        self._rec_t = now
        try:
            pos = self.api_call(now, "GET", "/v2/positions")
        except ApiError:
            return
        held = {}
        self._alp_long = set()
        for p in pos or []:
            sym = str(p.get("symbol", "")).upper()
            if OCC.match(sym):
                held[sym] = self._signed_qty(p)
                if held[sym] > 0:
                    self._alp_long.add(sym)
        self.cancel_orphan_buys(now)
        self.record_fills(now)
        self.write_holdings(now, pos)
        mine = {st["occ"]: (k, st) for k, st in self.state.items() if st.get("occ") and (st.get("day") == self.day or (st.get("overnight") and st["status"] in ("buy_sent", "held", "sell_sent")))}
        for sym, q in held.items():
            if q < 0:
                self.alert(now, f"short:{sym}:{now:%H}{now.minute // 10}", f"{sym}: Alpaca paper shows a SHORT position ({q:g}). The sender never opens shorts and will not touch it. Close it by hand (buy to close).")
            elif sym not in mine or mine[sym][1]["status"] in ("done", "no_buy", "skipped", "closed_outside"):
                if q > 0:
                    if (sym not in mine or mine[sym][1]["status"] == "no_buy") and self.adopt(now, sym):
                        continue
                    self.alert(now, f"unknown:{sym}:{now:%H}{now.minute // 10}", f"{sym}: Alpaca paper holds {q:g} contract(s) the sender did not open or has already finished with (opened by hand?). The sender will not touch it.")
        for sym, (key, st) in mine.items():
            if st["status"] == "held" and held.get(sym, 0.0) < QTY:
                t = st.get("held_t")
                if t and (now - dt.datetime.fromisoformat(t)).total_seconds() < 60:   # a fill can take a moment to show as a position
                    continue
                self.closed_outside(now, key, st, f"Alpaca shows {held.get(sym, 0.0):g} contracts held but the sender thought it held 1 (sold or closed by hand?).")

    # ---------- orphans: orders and positions of a run that was killed ----------
    def write_holdings(self, now, pos):
        """alpaca_holdings.json (owner, 2026-12-22: 'our scanners need to do significantly better in finding if we have any positions still holding'): every minute, every option position Alpaca really holds, with who manages it. Never raises."""
        try:
            by_occ = {st["occ"]: (k, st) for k, st in self.state.items() if st.get("occ") and st.get("status") in ("buy_sent", "held", "sell_sent")}
            rows = []
            for p in pos or []:
                sym = str(p.get("symbol", "")).upper()
                if not OCC.match(sym):
                    continue
                k, st = by_occ.get(sym, (None, None))
                rows.append(dict(occ=sym, qty=p.get("qty"), side=p.get("side"), avg_entry=p.get("avg_entry_price"), price=p.get("current_price"), unrealized_pl=p.get("unrealized_pl"),
                                 managed_by=(st["leader"] if st else None), state_key=k, state_status=(st["status"] if st else None), overnight=bool(st and st.get("overnight")), entry_day=(st or {}).get("day")))
            tmp = os.path.join(self.dir, "alpaca_holdings.json.tmp")
            json.dump(dict(updated=now.isoformat(timespec="seconds"), day=self.day, positions=rows, unmanaged=[r["occ"] for r in rows if not r["managed_by"]]), open(tmp, "w"), indent=1)
            os.replace(tmp, os.path.join(self.dir, "alpaca_holdings.json"))
        except Exception:
            pass

    def _known_ids(self):
        ids = set()
        for st in self.state.values():
            for f in ("buy_id", "sell_id"):
                if st.get(f):
                    ids.add(st[f])
        return ids

    def cancel_orphan_buys(self, now):
        """Open BUY orders this sender sent today that its state does not know (the run that sent them was killed): cancel them so nothing fills unmanaged. A fill that slips in during the cancel is adopted by the next reconcile."""
        try:
            oo = self.api_call(now, "GET", "/v2/orders", params={"status": "open", "limit": "100", "direction": "desc"})
        except ApiError:
            return
        known = self._known_ids()
        for o in oo or []:
            if not str(o.get("client_order_id", "")).startswith(f"scr-{self.day}") or str(o.get("side")) != "buy" or o.get("id") in known:
                continue
            try:
                self.api_call(now, "DELETE", f"/v2/orders/{o['id']}")
            except ApiError:
                pass                                                               # it may have filled a moment ago: the adoption below picks the position up
            self.row(now, "ORPHAN", o.get("symbol", ""), "BUY", o.get("limit_price", ""), "cancelled", "orphan buy order: sent by an earlier run that was killed, unknown to this run, cancelled so it cannot fill unmanaged", o["id"])
            self.alert(now, "orphanbuy:" + str(o["id"]), f"{o.get('symbol')}: cancelled an open buy order left by a killed run (order {str(o['id'])[:8]}, limit {o.get('limit_price')}).")

    @staticmethod
    def paper_symbol(occ):
        return occ[:-15].ljust(6) + occ[-15:]                                       # CRM261231P00155000 -> 'CRM   261231P00155000' (the form the trader's logs use)

    def adopt(self, now, sym):
        """Alpaca holds a long the state does not know. If a filled 'scr-' (this sender's) buy for it is in the recent orders, take it over; else False (a real hand-made position stays alert-only)."""
        if sym in self._adopt_tried:
            return False
        self._adopt_tried.add(sym)
        try:
            after = (now - dt.timedelta(days=ORPHAN_LOOKBACK_D)).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            oo = self.api_call(now, "GET", "/v2/orders", params={"status": "all", "symbols": sym, "after": after, "limit": "100", "direction": "desc"})
        except ApiError:
            self._adopt_tried.discard(sym)                                         # Alpaca could not answer: try again at the next reconcile
            return False
        mineo = [o for o in oo or [] if str(o.get("client_order_id", "")).startswith("scr-")]
        filled = lambda o: int(float(o.get("filled_qty") or 0)) >= QTY
        buys = sorted((o for o in mineo if o.get("side") == "buy" and filled(o)), key=lambda o: str(o.get("filled_at") or ""), reverse=True)
        if not buys:
            return False
        b = buys[0]
        if any(o.get("side") == "sell" and filled(o) and str(o.get("filled_at") or "") > str(b.get("filled_at") or "") for o in mineo):
            return False                                                           # the sender already sold after that buy: whatever Alpaca holds now is something else
        px = float(b.get("filled_avg_price") or b.get("limit_price") or 0)
        if px <= 0:
            return False
        key = f"orphan|{sym}"
        st = dict(day=self.day, leader="ORPHAN", symbol=self.paper_symbol(sym), occ=sym, buy_px=px, buy_id=b["id"], buy_t=now.isoformat(), held_t=now.isoformat(), fill_t=now.isoformat(),
                  filled_px=px, status="held", orphan=True, bought_at=str(b.get("filled_at") or ""), note="adopted after a restart")
        opens = [o for o in mineo if o.get("side") == "sell" and o.get("status") in ("new", "partially_filled", "accepted", "pending_new", "held")]
        if opens:
            lp = float(opens[0].get("limit_price") or px)
            st.update(status="sell_sent", sell_px0=lp, sell_px=lp, sell_id=opens[0]["id"], sell_t=now.isoformat(), sell_n=0, urgent=False)
        self.state[key] = st
        self.row(now, "ORPHAN", sym, "ADOPT", px, "adopted", f"bought {st['bought_at'][:16]} (order {str(b['id'])[:8]}), record lost in a restart; now managed again: +15 % lock, profit ladder, no-comeback stop, flat at 12:45 PM PT (clock starts now)", b["id"])
        self.alert(now, "adopt:" + sym, f"{sym}: adopted a position this sender bought ({st['bought_at'][:16]} UTC, fill {px}) whose record was lost in a restart; it is managed again from {now:%H:%M} PT (+15 % lock, profit ladder, no-comeback stop, flat at 12:45 PM PT).")
        return True

    def sell_orphan(self, now, key, st, bid, reason, urgent=False):
        occ = st["occ"]
        q = self.held_qty(now, occ)                                                # same check as every sell
        if q < QTY:
            self.closed_outside(now, key, st, f"adopted-position sale cancelled: Alpaca shows {q:g} contracts held (closed by hand?).")
            return
        lim = round_px(bid, "sell")
        o = self.place(now, st["leader"], occ, "sell", lim, self.cid(key, "S0"))
        st.update(status="sell_sent", sell_px0=lim, sell_px=lim, sell_id=o["id"], sell_t=now.isoformat(), sell_n=0, urgent=urgent)
        self.row(now, st["leader"], occ, "SELL", lim, "sent", reason, o["id"])

    def manage_orphans(self, now):
        for key, st in list(self.state.items()):
            if not st.get("orphan") or st.get("day") != self.day:
                continue
            if st["status"] == "sell_sent":
                self.advance(now, {}, key, st, {})
                continue
            if st["status"] != "held":
                continue
            aq = self.alp_quote(st["occ"])
            if not (aq and 0 < aq[0] <= aq[1]):
                continue
            bid, pt = aq[0], now.strftime("%H:%M")
            rows = self._orph_rows.setdefault(st["occ"], [])
            if not rows or rows[-1][0] != pt:
                rows.append((pt, bid, "1m"))
            g = (bid / st["filled_px"] - 1) * 100
            if now.timetz().replace(tzinfo=None) >= self.flat_t:
                self.sell_orphan(now, key, st, bid, f"same-day close {self.flat_t.strftime('%H:%M')} PT (adopted position, bid {bid} is {g:+.1f} % vs fill {st['filled_px']})")
            elif g >= 15.0:
                self.sell_orphan(now, key, st, bid, f"profit lock +15 % at the bid ({g:+.1f} %, adopted position)")
            else:
                self.ladder(now, st["leader"], st["occ"], key, st)

    def record_fills(self, now):
        """Write every fill Alpaca shows for today (the sender's own and any made by hand) to alpaca_fills_<day>.json, for the Live Paper page. Best effort, never required."""
        try:
            acts = self.api.call("GET", "/v2/account/activities/FILL", params={"date": self.day})
            rows = [dict(time=str(a.get("transaction_time", "")), symbol=a.get("symbol"), side=a.get("side"), qty=a.get("qty"), price=a.get("price"), order_id=a.get("order_id"))
                    for a in (acts or []) if OCC.match(str(a.get("symbol", "")).upper())]
            tmp = os.path.join(self.dir, f"alpaca_fills_{self.day}.json.tmp")
            json.dump(dict(day=self.day, updated=now.isoformat(), fills=rows), open(tmp, "w"), indent=1)
            os.replace(tmp, os.path.join(self.dir, f"alpaca_fills_{self.day}.json"))
        except Exception:
            pass

    def cid(self, key, tag):
        return f"scr-{self.day}{self.salt}-{hashlib.sha1(key.encode()).hexdigest()[:12]}-{tag}"

    def overnight_open(self):
        """Contracts the sender holds (or is buying / selling) as overnight positions, from today or an earlier day."""
        return sum(1 for s_ in self.state.values() if s_.get("overnight") and s_["status"] in ("buy_sent", "held", "sell_sent"))

    def manage_overnight(self, now):
        """Day-2 safety net for overnight positions: the trader's own day-2 time stop (12:45 PT) is mirrored by advance(); if it has not fired by 12:50 PT, or the position is older than day 2, sell at Alpaca's bid."""
        for key, st in list(self.state.items()):
            if not st.get("overnight") or st.get("status") != "held" or st.get("day") == self.day:
                continue
            aq = self.alp_quote(st["occ"])
            if not (aq and 0 < aq[0] <= aq[1]):
                continue
            late = now.timetz().replace(tzinfo=None) >= OVERNIGHT_FLAT_T or busdays_between(st["day"], self.day) >= 2      # past the day-2 close, or already older than day 2 (a missed close)
            if late:
                g = (aq[0] / st["filled_px"] - 1) * 100 if st.get("filled_px") else 0.0
                self.sell_orphan(now, key, st, aq[0], f"day-2 close (overnight position, fallback sale at the bid {aq[0]}, {g:+.1f} % vs fill {st.get('filled_px')})", urgent=True)

    def manage_flat(self, now):
        """Fallback for same-day positions (owner, 2026-12-22: all positions must be sold on an early-close day): the trader's own 12:45 PM PT (9:40 AM PT on an early-close day) sale is mirrored by advance(); if a position is still held 5 minutes later, sell it at Alpaca's bid."""
        t = now.timetz().replace(tzinfo=None)
        if t < (dt.datetime.combine(dt.date.today(), self.flat_t) + dt.timedelta(minutes=5)).time():
            return
        for key, st in list(self.state.items()):
            if st.get("day") != self.day or st.get("overnight") or st.get("orphan") or st.get("status") != "held":
                continue
            aq = self.alp_quote(st["occ"])
            if not (aq and 0 < aq[0] <= aq[1]):
                continue
            g = (aq[0] / st["filled_px"] - 1) * 100 if st.get("filled_px") else 0.0
            self.sell_orphan(now, key, st, aq[0], f"same-day close fallback: still held {self.flat_t.strftime('%H:%M')}+5 min PT, sold at the Alpaca bid {aq[0]} ({g:+.1f} % vs fill {st.get('filled_px')})", urgent=True)

    def totals(self):
        buys = [s for s in self.state.values() if s.get("day") == self.day and s.get("buy_id") and s["status"] != "no_buy"]
        return len(buys), sum(s["buy_px"] * 100 * QTY for s in buys), sum(1 for s in self.state.values() if s["status"] in ("buy_sent", "held", "sell_sent"))

    # ---------- the loop body ----------
    def step(self, now, positions):
        if self.dead:
            return
        halted = os.path.exists(os.path.join(self.dir, "alpaca_halt.txt"))
        self.reconcile(now)
        if self.dead:
            return
        try:
            self.manage_orphans(now)
        except ApiError:
            pass
        except Exception as e:
            self.alert(now, "orphan-bug", f"executor error while managing an adopted position {type(e).__name__}: {str(e)[:120]}")
        try:
            self.manage_flat(now)
        except ApiError:
            pass
        except Exception as e:
            self.alert(now, "flat-bug", f"executor error while selling the same-day close {type(e).__name__}: {str(e)[:120]}")
        try:
            self.manage_overnight(now)
        except ApiError:
            pass
        except Exception as e:
            self.alert(now, "overnight-bug", f"executor error while managing an overnight position {type(e).__name__}: {str(e)[:120]}")
        order = {rs: i for i, rs in enumerate(self.sets)}
        for p in positions:
            vs = [(order[tok(vn)], tok(vn), vn, v) for vn, v in (p.get("vars") or {}).items() if tok(vn) in order]
            if not vs:
                continue
            vs.sort()
            key = f"{p['day']}|{p['symbol']}"
            st = self.state.get(key)
            try:
                if st is None:
                    self.consider(now, p, key, vs, halted)
                else:
                    lead = next((x for x in vs if x[1] == st["leader"]), None)
                    if lead:
                        self.advance(now, p, key, st, lead[3])
            except ApiError as e:                                                 # login / outage errors were already counted and alerted in api_call; retried next cycle
                if 400 <= e.code < 500 and not is_auth_error(e.code, e.msg) and e.code != 429:       # the order itself was refused (contract not tradable, not enough buying power, ...): say so once
                    self.alert(now, "rej:" + key, f"Alpaca refused an order on {p.get('ticker')} {p.get('symbol')}: HTTP {e.code} {str(e.msg)[:100]}")
            except Exception as e:
                self.alert(now, "bug:" + key, f"executor error on {p.get('ticker')} {type(e).__name__}: {str(e)[:120]}")
            if self.dead:
                break
        self.save()

    def consider(self, now, p, key, vs, halted):
        if p["day"] != self.day:
            return
        entered = [x for x in vs if x[3].get("status") in ("open", "closed") and not (x[3].get("status") == "closed" and x[3].get("exit_px") is None)]
        if not entered:
            return
        ov = [x for x in entered if overnight(x[1])]
        same_day = [x for x in entered if not overnight(x[1])]
        ov_ok = bool(ov) and next_day_ok_for_overnight(self.day) and self.overnight_open() < MAX_OVERNIGHT
        if ov_ok:                                                                  # owner, 2026-12-22: overnight sets may lead (up to MAX_OVERNIGHT contracts at once, never Friday or before a holiday / early close); sold at 12:45 PM PT on day 2
            entered = ov + same_day
        elif same_day:
            entered = same_day
        else:                                                                      # only overnight rule sets entered it and there is no overnight slot (cap, Friday, holiday): not mirrored
            _, rs0, _, v0 = entered[0]
            why0 = f"overnight rule set: no overnight slot ({self.overnight_open()} of {MAX_OVERNIGHT} used, or Friday / the day before a holiday or early close)"
            self.state[key] = dict(day=self.day, leader=rs0, symbol=p["symbol"], occ=occ_symbol(p["symbol"]), buy_px=float(v0.get("entry_px", p["entry_px"])), t0=now.isoformat(),
                                   status="skipped", note=why0)
            self.row(now, rs0, occ_symbol(p["symbol"]) or p["symbol"], "BUY", round(float(v0.get("entry_px", p["entry_px"])), 2), "skipped", why0)
            return
        _, rs, vn, v = entered[0]
        px = float(v.get("entry_px", p["entry_px"]))
        occ, t0 = occ_symbol(p["symbol"]), parse_pt(v.get("entry_pt") or p.get("entry_pt"))
        base = dict(day=self.day, leader=rs, symbol=p["symbol"], occ=occ, buy_px=px, t0=now.isoformat(), **({"overnight": True} if overnight(rs) else {}))
        n, prem, openc = self.totals()
        why = None
        if os.environ.get("ALPACA_EXECUTE") != "paper": why = "ALPACA_EXECUTE is not 'paper'"
        elif halted: why = "halted (alpaca_halt.txt)"
        elif occ is None: why = "invalid contract symbol"
        elif self.early and now.timetz().replace(tzinfo=None) >= EARLY_LAST_BUY: why = f"early-close day: no buys after {EARLY_LAST_BUY.strftime('%H:%M')} PT (the exchange closes at 10:00 AM PT, everything must be sold by {EARLY_FLAT_T.strftime('%H:%M')})"
        elif now.timetz().replace(tzinfo=None) < EARLIEST_BUY: why = f"before {EARLIEST_BUY.strftime('%H:%M')} PT: entries in the first 45 minutes after the open have lost money"
        elif not isinstance(p.get("stock_entry"), (int, float)) or not (STOCK_MIN_PRICE <= p["stock_entry"] <= STOCK_MAX_PRICE): why = f"stock price {p.get('stock_entry')} is outside the ${STOCK_MIN_PRICE:.0f}-${STOCK_MAX_PRICE:.0f} range (foundational rule)"
        elif t0 is None or (now - t0).total_seconds() > STALE_ENTRY_MIN * 60: why = "stale entry (seen more than 20 min after the trader entered)"
        elif not isinstance(p.get("spread_pct"), (int, float)) or p["spread_pct"] > MAX_SPREAD_PCT: why = f"spread {p.get('spread_pct')} % is over the {MAX_SPREAD_PCT:.0f} % limit"
        elif px * 100 * QTY > MAX_PREMIUM_PER_ORDER: why = f"premium over ${MAX_PREMIUM_PER_ORDER:.0f}"
        elif n >= MAX_BUYS_PER_DAY: why = f"already {MAX_BUYS_PER_DAY} buys today"
        elif prem + px * 100 * QTY > MAX_DAY_PREMIUM: why = f"day premium cap ${MAX_DAY_PREMIUM:.0f}"
        elif openc >= MAX_OPEN_CONTRACTS: why = f"already {MAX_OPEN_CONTRACTS} open contracts"
        if not why:                                                                # buy-side position check: never stack on, or fight, something Alpaca already holds (opened by hand, or a leftover short)
            q = self.held_qty(now, occ)                                            # raises ApiError if Alpaca cannot answer: no buy this cycle, retried at the next poll
            if q != 0:
                why = f"Alpaca already shows {q:g} contracts of this contract (opened by hand or a leftover): no buy"
            elif max(openc, len(getattr(self, "_alp_long", ()))) >= MAX_OPEN_CONTRACTS:
                why = f"Alpaca already holds {MAX_OPEN_CONTRACTS} option contracts"
        if why:
            if "ALPACA_EXECUTE" not in why and "halted" not in why:
                self.state[key] = dict(base, status="skipped", note=why)
                self.row(now, rs, occ or p["symbol"], "BUY", round(px, 2), "skipped", why)
            return
        bid, ask = p.get("bid"), p.get("ask")
        if not (isinstance(bid, (int, float)) and isinstance(ask, (int, float)) and 0 < bid <= ask):
            self.state[key] = dict(base, status="skipped", note="no bid/ask to price the buy at the mid")
            self.row(now, rs, occ or p["symbol"], "BUY", round(px, 2), "skipped", "no bid/ask to price the buy at the mid")
            return
        lim = round_px(min((bid + ask) / 2, px), "sell")                          # starts at the mid price (rounded DOWN to a whole tick)
        cap = max(lim, min(round_px(px, "buy"), round(ask - tick(ask), 2)))       # most we will pay: the trader's entry price, but always at least one tick under the ask
        aq = self.alp_quote(occ)
        lnote = ""
        if aq and 0 < aq[0] <= aq[1]:                                              # live check (owner, 2026-12-16: "never overpay"): the trader's snapshot can be minutes old, so a "mid" limit can sit ABOVE the live ask and fill at the ask
            amid, smid = (aq[0] + aq[1]) / 2, (bid + ask) / 2                      # (NVDA 122C on Dec 16: limit 4.85, live ask 4.75, filled 4.80). Alpaca's indicative quote is trusted only when it is within 15 % of the snapshot
            if 0.85 * smid <= amid <= 1.15 * smid and (lim > round_px(amid, "sell") or cap > round(aq[1] - tick(aq[1]), 2)):
                lim = min(lim, round_px(amid, "sell")); cap = max(lim, min(cap, round(aq[1] - tick(aq[1]), 2)))
                lnote = f" | lowered to the live Alpaca quote (bid {aq[0]:.2f} ask {aq[1]:.2f})"
        inc = max(tick(lim), round_px((cap - lim) / BUY_STEPS, "buy", tick(lim)))  # step size: reaches the cap in about 4 steps
        qnote = f" | Alpaca quote bid {aq[0]:.2f} ask {aq[1]:.2f} (ask vs our limit {aq[1] / lim - 1:+.1%})" if aq else " | Alpaca quote n/a"
        o = self.place(now, rs, occ, "buy", lim, self.cid(key, "B"))
        self.state[key] = dict(base, status="buy_sent", buy_px=lim, buy_cap=cap, buy_inc=inc, buy_id=o["id"], buy_t=now.isoformat(), buy_step_t=now.isoformat(), buy_n=0)
        self.row(now, rs, occ, "BUY", lim, "sent", "leader of " + ",".join(x[1] for x in entered) + f"; starts at the mid price {lim}, steps up to at most {cap}" + lnote + qnote, o["id"])

    def ladder_rows(self, st):
        """(time PT 'HH:MM', bid, source) rows newer than the last one looked at. Prefers the 1-minute log (minute_<day>.csv, written by the minute logger); else the trader's 5-minute quote log."""
        last = st.get("lad_pt", "")
        if st.get("orphan"):                                                       # adopted position: the trader does not log its quotes, so the sender keeps its own one-per-minute bid rows
            return [r for r in self._orph_rows.get(st["occ"], []) if r[0] > last]
        mf = os.path.join(self.dir, f"minute_{self.day}.csv")
        if os.path.exists(mf):
            with open(mf, newline="") as fh:
                allm = [r for r in csv.DictReader(fh) if r.get("symbol") == st["symbol"] and r.get("opt_bid") not in (None, "")]
            if allm:
                return sorted(((r["ts_pt"][-5:], float(r["opt_bid"]), "1m") for r in allm if r["ts_pt"][-5:] > last))
        f = os.path.join(self.dir, f"quotes_{self.day}.csv")
        if not os.path.exists(f):
            return []
        with open(f, newline="") as fh:
            return sorted(((r["pt"], float(r["bid"]), "5m") for r in csv.DictReader(fh) if r.get("symbol") == st["symbol"] and r.get("pt", "") > last))

    def ladder(self, now, rs, occ, key, st):
        """Owner rule (2026-12-15): the profit target falls by the hour. Once the bid reaches the current hour's target we keep holding while it rises and sell when it turns down
        (5-minute log: the first check lower than the one before; 1-minute log: lower than the minute before AND 2 % or more under the highest bid since the target was reached, so one-tick wiggles do not sell)."""
        try:
            if not (st.get("filled_px") and st.get("symbol")):
                return
            ft = dt.datetime.fromisoformat(st.get("fill_t") or st["buy_t"]); fm = ft.hour * 60 + ft.minute
            for pt, bid, src in self.ladder_rows(st):
                m = int(pt[:2]) * 60 + int(pt[3:5])
                st["lad_pt"] = pt
                if m <= fm:
                    continue
                g = (bid / st["filled_px"] - 1) * 100
                T = LADDER[min((m - fm) // 60, 3)]
                prev = st.get("lad_prev"); st["lad_prev"] = bid
                if st.get("lad_armed"):
                    st["lad_peak"] = max(st.get("lad_peak", bid), bid)
                if g >= 15.0:
                    return                                                         # the trader's own +15 % lock handles it
                nc = next((L for mins, L in NOCOMEBACK if m - fm >= mins and g <= L), None)
                if nc is not None and not st.get("lad_armed"):
                    reason = f"no-comeback stop: bid {bid} is {g:+.1f} % vs fill {st['filled_px']} after {m - fm} min (rule: {nc:g} % or worse); break-even is very unlikely"
                    st["urgent"] = True
                    q = self.held_qty(now, occ)
                    if q < QTY:
                        self.closed_outside(now, key, st, f"no-comeback sale cancelled: Alpaca shows {q:g} contracts held (closed by hand?).")
                        return
                    lim = round_px(bid, "sell")
                    o = self.place(now, rs, occ, "sell", lim, self.cid(key, "S0"))
                    st.update(status="sell_sent", sell_px0=lim, sell_px=lim, sell_id=o["id"], sell_t=now.isoformat(), sell_n=0, urgent=True)
                    self.row(now, rs, occ, "SELL", lim, "sent", reason, o["id"])
                    return
                turned = st.get("lad_armed") and prev is not None and bid < prev and (src == "5m" or bid <= st["lad_peak"] * (1 - LADDER_DROP))
                if turned:
                    reason = f"ladder exit: bid turned down to {bid} at {pt} PT after reaching the hour target (peak {st['lad_peak']})"
                elif T == 0.0 and g > 0:
                    reason = f"ladder exit: hour 4, sell at any profit ({g:+.1f} %)"
                else:
                    if g >= T and (T > 0 or g > 0) and not st.get("lad_armed"):
                        st["lad_armed"] = True; st["lad_peak"] = bid
                    continue
                q = self.held_qty(now, occ)                                        # same check as every sell: Alpaca must really hold it
                if q < QTY:
                    self.closed_outside(now, key, st, f"ladder sale cancelled: Alpaca shows {q:g} contracts held (closed by hand?).")
                    return
                lim = round_px(bid, "sell")
                o = self.place(now, rs, occ, "sell", lim, self.cid(key, "S0"))
                st.update(status="sell_sent", sell_px0=lim, sell_px=lim, sell_id=o["id"], sell_t=now.isoformat(), sell_n=0, urgent=False)
                self.row(now, rs, occ, "SELL", lim, "sent", reason, o["id"])
                return
        except (OSError, ValueError, KeyError):
            return

    def advance(self, now, p, key, st, v):
        rs, occ = st["leader"], st["occ"]
        sold = v.get("status") == "closed" and v.get("exit_px") is not None
        gone = v.get("status") == "closed" and v.get("exit_px") is None            # the trader's own 'no fill'
        if st["status"] == "held" and gone:
            self.alert(now, "gone:" + key, f"{occ}: held at Alpaca paper but the trader has no position (its own no-fill). Check it by hand.")
        if st["status"] == "buy_sent":
            o = self.api_call(now, "GET", f"/v2/orders/{st['buy_id']}")
            fq = int(float(o.get("filled_qty") or 0))
            if o["status"] == "filled" or fq >= QTY:
                st.update(status="held", held_t=now.isoformat(), fill_t=now.isoformat(), filled_px=float(o.get("filled_avg_price") or st["buy_px"]))
                self.row(now, rs, occ, "BUY", st["buy_px"], "filled", f"avg {st['filled_px']}", st["buy_id"])
            elif o["status"] in ("canceled", "expired", "rejected", "done_for_day"):
                st["status"] = "no_buy"; self.row(now, rs, occ, "BUY", st["buy_px"], o["status"], "never held", st["buy_id"])
            elif sold or gone or (now - dt.datetime.fromisoformat(st["buy_t"])).total_seconds() > BUY_WAIT_MIN * 60:
                self.api_call(now, "DELETE", f"/v2/orders/{st['buy_id']}")
                o = self.api_call(now, "GET", f"/v2/orders/{st['buy_id']}")
                if int(float(o.get("filled_qty") or 0)) >= QTY:
                    st.update(status="held", held_t=now.isoformat(), fill_t=now.isoformat(), filled_px=float(o.get("filled_avg_price") or st["buy_px"]))
                    self.row(now, rs, occ, "BUY", st["buy_px"], "filled", "filled while cancelling", st["buy_id"])
                else:
                    st["status"] = "no_buy"; self.row(now, rs, occ, "BUY", st["buy_px"], "cancelled", "not filled in time or trader already sold", st["buy_id"])
            elif st["buy_px"] < st.get("buy_cap", st["buy_px"]) and (now - dt.datetime.fromisoformat(st.get("buy_step_t", st["buy_t"]))).total_seconds() >= BUY_STEP_S:
                try:
                    self.api_call(now, "DELETE", f"/v2/orders/{st['buy_id']}")
                except ApiError:
                    pass                                                           # it may have filled a moment ago: the read below tells us
                o = self.api_call(now, "GET", f"/v2/orders/{st['buy_id']}")
                if o["status"] == "filled" or int(float(o.get("filled_qty") or 0)) >= QTY:
                    st.update(status="held", held_t=now.isoformat(), fill_t=now.isoformat(), filled_px=float(o.get("filled_avg_price") or st["buy_px"]))
                    self.row(now, rs, occ, "BUY", st["buy_px"], "filled", f"avg {st['filled_px']}", st["buy_id"])
                else:
                    n = st.get("buy_n", 0) + 1
                    px = min(st["buy_cap"], round(st["buy_px"] + st.get("buy_inc", tick(st["buy_px"])), 2))
                    o = self.place(now, rs, occ, "buy", px, self.cid(key, f"B{n}"))
                    st.update(buy_px=px, buy_id=o["id"], buy_step_t=now.isoformat(), buy_n=n)
                    self.row(now, rs, occ, "BUY", px, "re-sent higher", f"step {n}", o["id"])
        if st["status"] == "held" and not sold and not gone and st.get("day") == self.day:      # the hourly ladder / no-comeback stop run on the entry day only; day 2 follows the trader's exits and the 12:45 PM PT sale
            self.ladder(now, rs, occ, key, st)
        if st["status"] == "held" and sold:
            q = self.held_qty(now, occ)                                            # raises ApiError if Alpaca cannot answer: no sell this cycle, retried at the next poll
            if q < QTY:
                self.closed_outside(now, key, st, f"the trader sold, but Alpaca shows {q:g} contracts held (already closed by hand?).")
                return
            lim = round_px(float(v["exit_px"]), "sell")
            urgent = "stop" in str(v.get("exit_reason") or "").lower()
            aq = self.alp_quote(occ)
            qnote = f" | Alpaca quote bid {aq[0]:.2f} ask {aq[1]:.2f}" if aq else " | Alpaca quote n/a"
            if urgent and aq and lim * QUOTE_SANITY <= aq[0] < lim:                # stop-loss: Alpaca's own bid is lower than the trader's price, so price at it and fill now
                lim = round_px(aq[0], "sell")
                qnote += " (stop: priced at Alpaca's bid)"
            o = self.place(now, rs, occ, "sell", lim, self.cid(key, "S0"))
            st.update(status="sell_sent", sell_px0=lim, sell_px=lim, sell_id=o["id"], sell_t=now.isoformat(), sell_n=0, urgent=urgent)
            self.row(now, rs, occ, "SELL", lim, "sent", str(v.get("exit_reason")) + qnote, o["id"])
        elif st["status"] == "sell_sent":
            o = self.api_call(now, "GET", f"/v2/orders/{st['sell_id']}")
            if o["status"] == "filled" or int(float(o.get("filled_qty") or 0)) >= QTY:
                st["status"] = "done"; fp = float(o.get("filled_avg_price") or st["sell_px"]); st["sell_fill"] = fp
                st["ret_pct"] = round((fp / st["filled_px"] - 1) * 100, 2) if st.get("filled_px") else None
                self.row(now, rs, occ, "SELL", st["sell_px"], "filled", f"avg {fp}, result {st['ret_pct']}%", st["sell_id"])
            elif o["status"] in ("canceled", "expired", "rejected", "done_for_day") or (now - dt.datetime.fromisoformat(st["sell_t"])).total_seconds() > (SELL_WAIT_STOP_S if st.get("urgent") else SELL_WAIT_S):
                if o["status"] not in ("canceled", "expired", "rejected", "done_for_day"):
                    self.api_call(now, "DELETE", f"/v2/orders/{st['sell_id']}")
                    o = self.api_call(now, "GET", f"/v2/orders/{st['sell_id']}")
                    if o["status"] == "filled":
                        return self.advance(now, p, key, st, v)
                q = self.held_qty(now, occ)                                        # the position may have been closed by hand since the first sell: never re-send then
                if q < QTY:
                    self.closed_outside(now, key, st, f"re-sell cancelled: Alpaca shows {q:g} contracts held (closed by hand?).")
                    return
                n = st["sell_n"] + 1
                floor = round_px(st["sell_px0"] * SELL_FLOOR, "sell")
                px = round_px(st["sell_px"] * (1 - (SELL_STEP_STOP if st.get("urgent") else SELL_STEP)), "sell")
                if px >= st["sell_px"]:
                    px = round(st["sell_px"] - tick(st["sell_px"]), 2)
                px = max(px, floor)                                                   # never below half the trader's exit price (re-posted at the floor)
                o = self.place(now, rs, occ, "sell", px, self.cid(key, f"S{n}"))
                st.update(sell_px=px, sell_id=o["id"], sell_t=now.isoformat(), sell_n=n)
                self.row(now, rs, occ, "SELL", px, "re-sent lower", f"step {n}", o["id"])

    def finish(self, now):
        """End of the session: cancel unfilled BUYs; flag contracts still held at Alpaca."""
        for key, st in self.state.items():
            if st.get("overnight") and st.get("day") != self.day and st["status"] == "held":
                self.alert(now, "unsold:" + key, f"{st['occ']}: overnight position (bought {st.get('day')}) still held at the close of day 2; check Alpaca paper.")
                continue
            if st.get("day") != self.day and st["status"] != "sell_sent":
                continue
            if st["status"] == "buy_sent":
                try:
                    self.api_call(now, "DELETE", f"/v2/orders/{st['buy_id']}")
                    st["status"] = "no_buy"; self.row(now, st["leader"], st["occ"], "BUY", st["buy_px"], "cancelled", "session end", st["buy_id"])
                except ApiError:
                    pass
            if st["status"] == "held" and st.get("orphan"):
                self.alert(now, "unsold:" + key, f"{st['occ']}: adopted position still held at the close; check Alpaca paper.")
            if st["status"] == "sell_sent":
                self.alert(now, "unsold:" + key, f"{st['occ']}: sell order not filled by the close; position may still be open at Alpaca paper.")
        self.save()


def start(paper_dir, day, stop, log=print, now_fn=lambda: dt.datetime.now(PT), end=dt.time(13, 4), poll=POLL_S):
    """Start the executor thread if switched on and allowed; returns the thread or None. Never raises."""
    try:
        if os.environ.get("ALPACA_EXECUTE") != "paper":
            log("alpaca orders: OFF (ALPACA_EXECUTE is not 'paper'); dry-run log only"); return None
        if dt.date.fromisoformat(str(day)).weekday() >= 5:
            log(f"alpaca orders: {day} is a weekend day, nothing is sent (Fridays are allowed since 2026-12-17: owner 'we can trade fridays'; only same-day rule sets are ever mirrored, all sold by 12:45 PT)"); return None
        kid, sec = os.environ.get("ALPACA_PAPER_KEY_ID", "").strip(), os.environ.get("ALPACA_PAPER_SECRET_KEY", "").strip()
        if not kid or not sec:
            log("##[error]alpaca orders: ALPACA_EXECUTE=paper but the key secrets are missing; no orders will be sent"); return None
        import alpaca_bridge
        sets, tiers, why = alpaca_bridge.chosen_info(paper_dir, str(day))
        if not why.startswith("selector choice"):
            log(f"alpaca orders: no selector choice for {day} ({why}); no orders will be sent today"); return None
        sets = tuple(x for x in sets if not str(x).startswith(("RC", "STC")))          # never the random controls (ST1/ST2, the Forward Ledger strategies, may trade: owner 2026-12-15)
        if not sets:
            log(f"alpaca orders: the choice for {day} holds only control rule sets; no orders will be sent today"); return None
        ex = Executor(Api(kid, sec), paper_dir, day, sets, tiers, log)
        acct = ex.api_call(now_fn(), "GET", "/v2/account")
        if acct.get("status") != "ACTIVE" or acct.get("trading_blocked") or acct.get("account_blocked"):
            ex.alert(now_fn(), "acct", f"Alpaca paper account not tradable (status {acct.get('status')}, trading_blocked {acct.get('trading_blocked')})"); return None
        log(f"alpaca orders: ON (PAPER account, 1 contract per trade) for {','.join(sets)} -- {why}")
    except SystemExit:
        raise
    except Exception as e:
        log(f"##[error]alpaca orders: could not start ({type(e).__name__}: {str(e)[:150]}); no orders will be sent")
        return None

    def loop():
        pp = os.path.join(paper_dir, "positions.json")
        while not stop.is_set():
            try: m0 = os.path.getmtime(pp)                                      # file time BEFORE this step: a rewrite during the step is then seen as a change
            except OSError: m0 = None
            t_last = time.time(); now = now_fn()
            try:
                if os.path.exists(pp):
                    try:
                        data = json.load(open(pp))
                    except ValueError:                                                 # the trader was writing the file at that moment: read it next cycle
                        data = None
                    if data is not None:
                        ex.step(now, data)
                if now.time() >= end:
                    ex.finish(now); break
            except Exception as e:
                try: ex.alert(now, "loop", f"executor loop error {type(e).__name__}: {str(e)[:120]}")
                except Exception: pass
            # wait up to `poll` s, but act at once (min 3 s apart) when the trader has just rewritten positions.json (a new entry): owner 2026-12-18 'no lag'
            t_end = t_last + poll
            while not stop.is_set() and time.time() < t_end:
                stop.wait(1.0)
                try: m1 = os.path.getmtime(pp)
                except OSError: m1 = m0
                if m1 != m0 and time.time() - t_last >= 3.0:
                    time.sleep(0.3); break
    th = threading.Thread(target=loop, daemon=True)
    th.start()
    return th
