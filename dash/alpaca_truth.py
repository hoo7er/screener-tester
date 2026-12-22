"""What the Alpaca paper account REALLY did, per contract and per day, from the account's own fills (the bot's and any made by hand).
Needs paper-data files written by paper/alpaca_eod.py (alpaca_fills_<day>.json, alpaca_account_<day>.json, alpaca_equity.csv).
Realized profit is matched first-in-first-out per contract; a sell with nothing to close opens a short, and the later buy that covers it is booked against it,
so a doubled sell (like AMZN on Dec 15) shows up as the loss it was."""
import csv, glob, json, os


def _pt(ts):
    """'2026-12-21T17:37:54Z' -> 'Dec 21 9:37 AM PT' (the owner reads Pacific time only)."""
    try:
        import datetime as dt
        from zoneinfo import ZoneInfo
        d = dt.datetime.fromisoformat(str(ts).replace("Z", "+00:00")).astimezone(ZoneInfo("America/Los_Angeles"))
        return f"{d:%b} {d.day} {d.hour % 12 or 12}:{d:%M} {'AM' if d.hour < 12 else 'PM'} PT"
    except Exception:
        return str(ts)[:16]


def realized(fills, carry=None):
    """fills: list of dict(time, symbol, side, qty, price). Returns per-contract rows (sorted by first fill time).
    carry: {symbol: open lots [[signed qty, price, fill time], ...]} left open by earlier days (2026-12-22: a position bought on Dec 21 and sold on Dec 22 must be matched, not booked as a short).
    Each row also holds open_lots (to carry into the next day), carried_in / carried_since / carried_px when it started the day open, and the order ids."""
    by = {}
    for f in sorted(fills, key=lambda x: str(x.get("time", ""))):
        by.setdefault(f["symbol"], []).append(f)
    out = []
    for sym, fs in by.items():
        lots = [list(l) for l in (carry or {}).get(sym, [])]                  # lots: [signed qty, price, fill time]; positive = long, negative = short
        c0 = [list(l) for l in lots]
        pnl, closed_n = 0.0, 0
        bought = sold = 0.0
        for f in fs:
            q, px = float(f.get("qty") or 0), float(f.get("price") or 0)
            buy = not str(f.get("side")).startswith("sell")
            if buy:
                bought += q * px * 100
            else:
                sold += q * px * 100
            q_s = q if buy else -q
            while q_s and lots and lots[0][0] * q_s < 0:       # closes against the opposite side
                take = min(abs(q_s), abs(lots[0][0]))
                long_ = lots[0][0] > 0
                pnl += ((px - lots[0][1]) if long_ else (lots[0][1] - px)) * take * 100
                closed_n += take
                lots[0][0] += -take if long_ else take
                q_s += -take if q_s > 0 else take
                if abs(lots[0][0]) < 1e-9:
                    lots.pop(0)
            if abs(q_s) > 1e-9:
                lots.append([q_s, px, str(f.get("time", ""))])
        left = sum(l[0] for l in lots)
        out.append(dict(symbol=sym, first=str(fs[0].get("time", "")), fills=len(fs), bought_usd=round(bought, 2), sold_usd=round(sold, 2),
                        realized_usd=round(pnl, 2), still_open=left if abs(left) > 1e-9 else 0, open_lots=[list(l) for l in lots],
                        carried_in=sum(l[0] for l in c0) if c0 else 0, carried_since=(c0[0][2] if c0 else ""), carried_px=(c0[0][1] if c0 else None),
                        order_ids=[str(f.get("order_id", "")) for f in fs]))
    return sorted(out, key=lambda r: r["first"])


def build(paper_dir, today):
    """Returns a dict for the page: today's per-contract table, day totals, equity history. Empty days are left out; no file -> note."""
    days, carry = [], {}
    try:
        notes = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lp_annotations.json"))).get("contract_notes", {})
    except Exception:
        notes = {}
    for f in sorted(glob.glob(os.path.join(paper_dir, "alpaca_fills_*.json"))):
        try:
            j = json.load(open(f))
            rows = realized(j.get("fills") or [], carry)
            for r in rows:                                     # positions still open at the end of this day go into the next day's matching
                if r["open_lots"]:
                    carry[r["symbol"]] = r["open_lots"]
                else:
                    carry.pop(r["symbol"], None)
                r["note"] = notes.get(r["symbol"], "")
                if r["carried_in"]:
                    r["overnight"] = f"carried in from an earlier day (bought {_pt(r['carried_since'])} at {r['carried_px']})"
                elif r["still_open"] and j.get("day") != today:
                    r["overnight"] = "held overnight (still open at the close)"
                else:
                    r["overnight"] = ""
            if not rows and j.get("day") != today:
                continue
            days.append(dict(day=j.get("day"), updated=j.get("updated", ""), contracts=rows, realized_usd=round(sum(r["realized_usd"] for r in rows), 2), fills=len(j.get("fills") or [])))
        except Exception:
            pass
    eq = []
    try:
        eq = [dict(day=r[0], equity=float(r[1]), last_equity=(float(r[2]) if r[2] else None), cash=(float(r[3]) if r[3] else None)) for r in list(csv.reader(open(os.path.join(paper_dir, "alpaca_equity.csv"))))[1:] if r]
    except Exception:
        pass
    acct = None
    try:
        acct = json.load(open(os.path.join(paper_dir, f"alpaca_account_{today}.json")))
    except Exception:
        pass
    td = next((d for d in days if d["day"] == today and d["fills"]), None) or (days[-1] if days else None)   # today's fills, else the latest day that has any
    for e in eq:                                               # equity change versus the previous row's equity (the first row uses Alpaca's own last close)
        pass
    prev = None
    for e in eq:
        base = prev if prev is not None else e["last_equity"]
        e["change"] = None if base is None else round(e["equity"] - base, 2)
        prev = e["equity"]
    return dict(today=today, shown_day=(td or {}).get("day"), today_contracts=(td or {}).get("contracts", []), today_realized_usd=(td or {}).get("realized_usd"), today_fills=(td or {}).get("fills", 0),
                fills_updated=(td or {}).get("updated", ""), equity_today=(acct or {}).get("equity") if (td or {}).get("day") == today else None, last_close_equity=(acct or {}).get("last_equity"),
                open_positions=(acct or {}).get("positions", []), history=[dict(day=d["day"], realized_usd=d["realized_usd"], fills=d["fills"]) for d in days], equity=eq,
                total_realized_usd=round(sum(d["realized_usd"] for d in days), 2))


def summary(a):
    """One line for the page head."""
    if not a or not a.get("today_fills"):
        return ""
    s = f"Alpaca account {'today' if a.get('shown_day') == a.get('today') else a.get('shown_day')} (real fills): {a['today_realized_usd']:+,.2f} USD realized on {len(a['today_contracts'])} contract(s), {a['today_fills']} fills"
    if a.get("equity_today") is not None:
        s += f"; equity {a['equity_today']:,.2f}" + (f" ({a['equity_today'] - a['last_close_equity']:+,.2f} vs last close)" if a.get("last_close_equity") else "")
    return s


def hand_closed(paper_dir, known_occs, mine_ids=()):
    """Closed round trips the sender knows nothing about: sells of a contract that is in none of the sender's records (`known_occs`) and whose order the sender did not send, matched FIFO against the
    account's own earlier buys. Returns [dict(day, symbol, buy, sell, qty, pct, usd)] (day = the Pacific day of the sell). Never includes a short."""
    import datetime as dt
    from zoneinfo import ZoneInfo
    fills = []
    for f in sorted(glob.glob(os.path.join(paper_dir, "alpaca_fills_*.json"))):
        try:
            fills += json.load(open(f)).get("fills") or []
        except Exception:
            pass
    lots, out = {}, []
    for f in sorted(fills, key=lambda x: str(x.get("time", ""))):
        sym, q, px = f.get("symbol"), float(f.get("qty") or 0), float(f.get("price") or 0)
        if str(f.get("side")).startswith("sell"):
            need, cost, got = q, 0.0, 0.0
            L = lots.setdefault(sym, [])
            while need > 1e-9 and L:
                take = min(need, L[0][0]); cost += take * L[0][1]; got += take; L[0][0] -= take; need -= take
                if L[0][0] < 1e-9:
                    L.pop(0)
            if got > 0 and sym not in known_occs and str(f.get("order_id")) not in set(mine_ids):
                t = dt.datetime.fromisoformat(str(f["time"]).replace("Z", "+00:00")).astimezone(ZoneInfo("America/Los_Angeles"))
                buy = cost / got
                out.append(dict(day=t.strftime("%Y-%m-%d"), time_pt=t.strftime("%H:%M"), symbol=sym, buy=round(buy, 4), sell=px, qty=got, pct=round((px / buy - 1) * 100, 2), usd=round((px - buy) * got * 100, 2)))
        else:
            lots.setdefault(sym, []).append([q, px])
    return out
