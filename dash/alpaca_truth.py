"""What the Alpaca paper account REALLY did, per contract and per day, from the account's own fills (the bot's and any made by hand).
Needs paper-data files written by paper/alpaca_eod.py (alpaca_fills_<day>.json, alpaca_account_<day>.json, alpaca_equity.csv).
Realized profit is matched first-in-first-out per contract; a sell with nothing to close opens a short, and the later buy that covers it is booked against it,
so a doubled sell (like AMZN on Dec 15) shows up as the loss it was."""
import csv, glob, json, os


def realized(fills):
    """fills: list of dict(time, symbol, side, qty, price). Returns per-contract rows (sorted by first fill time)."""
    by = {}
    for f in sorted(fills, key=lambda x: str(x.get("time", ""))):
        by.setdefault(f["symbol"], []).append(f)
    out = []
    for sym, fs in by.items():
        lots, pnl, closed_n = [], 0.0, 0                      # lots: [signed qty, price]; positive = long, negative = short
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
                lots.append([q_s, px])
        left = sum(l[0] for l in lots)
        out.append(dict(symbol=sym, first=str(fs[0].get("time", "")), fills=len(fs), bought_usd=round(bought, 2), sold_usd=round(sold, 2),
                        realized_usd=round(pnl, 2), still_open=left if abs(left) > 1e-9 else 0))
    return sorted(out, key=lambda r: r["first"])


def build(paper_dir, today):
    """Returns a dict for the page: today's per-contract table, day totals, equity history. Empty days are left out; no file -> note."""
    days = []
    for f in sorted(glob.glob(os.path.join(paper_dir, "alpaca_fills_*.json"))):
        try:
            j = json.load(open(f))
            rows = realized(j.get("fills") or [])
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
