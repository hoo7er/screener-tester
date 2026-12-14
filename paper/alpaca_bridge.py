"""Alpaca paper-trading bridge, LOG-ONLY version (added 2026-12-11).

It turns what the paper trader did into the orders it WOULD send to an Alpaca *paper* account, and writes them to a CSV. It never sends anything:
this file has no network code and needs no keys. Sending real paper orders is a separate step the user has to switch on (their own Alpaca keys as GitHub secrets).

What it reads (the paper-data branch folder `paper/`): positions.json (open contracts) and trades.csv (closed contracts), for the chosen rule sets only.
What it writes: alpaca_dryrun_<day>.csv and alpaca_dryrun_summary.csv in <out_dir>.

Order rules (the same contract the trader trades, whole contracts, 1 per trade to start):
  BUY  = limit order at the trader's entry price (mid + 1/4 spread), day order, OCC symbol (spaces removed from the Schwab symbol)
  SELL = limit order at the trader's exit price (the bid when it sold), day order, placed when the trader decided to sell
Safety caps (a capped order is written as `blocked` and would NOT be sent): MAX_ORDERS_PER_RULESET_DAY BUY orders per rule set per day, MAX_PREMIUM_PER_ORDER dollars per order,
only the paper URL below is ever allowed.
When two chosen rule sets hold the same contract on the same day Alpaca would see ONE net position, so both rows are flagged `shared_contract` (decide before real sending).

Which rule sets: when the nightly selector (dash/selector.py) wrote selector_chosen.json for THIS day, those rule sets (labelled PROVEN or PROVISIONAL in the `tier` column) are logged;
otherwise the default ST1, ST2, STC are logged and the reason is printed.

Usage: python3 alpaca_bridge.py <paper_dir> <out_dir> [RULESETS, comma separated; default ST1,ST2,STC] [day YYYY-MM-DD; default all days in the data]
"""
import json
import os
import re
import sys

import pandas as pd

ALPACA_BASE = "https://paper-api.alpaca.markets"        # paper only; a live URL is refused (see assert_paper)
DEFAULT_SETS = ("ST1", "ST2", "STC")
QTY = 1
MAX_ORDERS_PER_RULESET_DAY = 10
MAX_PREMIUM_PER_ORDER = 1000.0                           # dollars: price x 100 x qty
OCC = re.compile(r"^[A-Z]{1,6}\d{6}[CP]\d{8}$")


def assert_paper(url):
    if url.rstrip("/") != ALPACA_BASE:
        raise SystemExit(f"refusing {url}: only {ALPACA_BASE} (paper) is allowed")


def occ_symbol(schwab_symbol):
    """'AAA  261218C00100000' -> 'AAA261218C00100000' (None if it is not a valid OCC contract name)."""
    s = re.sub(r"\s+", "", str(schwab_symbol or "")).upper()
    return s if OCC.match(s) else None


def _tok(v):
    return str(v).split(" ")[0]


def contracts(paper_dir, sets, day=None):
    """One row per (rule set, contract, entry): entry price/time and, if sold, exit price/time/reason. Closed ones come from trades.csv, open ones from positions.json."""
    rows, seen = [], set()
    tp = os.path.join(paper_dir, "trades.csv")
    if os.path.exists(tp):
        t = pd.read_csv(tp)
        t = t[t.variant.map(_tok).isin(sets) & t.exit_px.notna()]
        for r in t.itertuples():
            k = (_tok(r.variant), r.symbol, str(r.entry_pt))
            seen.add(k)
            rows.append(dict(day=str(r.day), rule_set=_tok(r.variant), ticker=r.ticker, side=r.side, symbol=r.symbol, entry_px=float(r.entry_px), entry_pt=str(r.entry_pt),
                             exit_px=float(r.exit_px), exit_pt=str(r.exit_pt), exit_reason=str(r.exit_reason), ret_pct=r.ret_pct))
    pp = os.path.join(paper_dir, "positions.json")
    if os.path.exists(pp):
        for p in json.load(open(pp)):
            for vn, v in (p.get("vars") or {}).items():
                rs = _tok(vn)
                if rs not in sets or v.get("status") not in ("open", "closed"):
                    continue
                k = (rs, p.get("symbol"), str(p.get("entry_pt")))
                if k in seen:
                    continue
                seen.add(k)
                closed = v.get("status") == "closed" and v.get("exit_px") is not None
                rows.append(dict(day=str(p["day"]), rule_set=rs, ticker=p["ticker"], side=p["side"], symbol=p["symbol"], entry_px=float(v.get("entry_px", p["entry_px"])),
                                 entry_pt=str(p["entry_pt"]), exit_px=float(v["exit_px"]) if closed else None, exit_pt=str(v.get("exit_pt")) if closed else None,
                                 exit_reason=str(v.get("exit_reason")) if closed else None, ret_pct=v.get("ret_pct") if closed else None))
    df = pd.DataFrame(rows)
    if df.empty:
        return df
    return df[df.day == day] if day else df


def chosen_info(paper_dir, day):
    """(sets, tiers, reason) for `day`: the selector's choice if selector_chosen.json is valid for that day, else the defaults. Local file only."""
    f = os.path.join(paper_dir, "selector_chosen.json")
    try:
        j = json.load(open(f))
        if str(j.get("valid_for")) == str(day) and j.get("chosen"):
            tiers = {c: (j.get("detail", {}).get(c, {}) or {}).get("tier", "PROVISIONAL") for c in j["chosen"]}
            return tuple(j["chosen"]), tiers, f"selector choice made after {j.get('as_of')} ({j.get('version')})"
        why = f"selector_chosen.json is for {j.get('valid_for')}, not {day}" if j.get("chosen") else "the selector chose nothing"
    except Exception as e:
        why = f"no usable selector_chosen.json ({type(e).__name__})"
    return DEFAULT_SETS, {}, f"default rule sets ({why})"


def plan_orders(paper_dir, sets=DEFAULT_SETS, day=None, tiers=None):
    """The orders the bridge would send, as a DataFrame (one BUY per contract entry, one SELL once the trader sold it)."""
    c = contracts(paper_dir, tuple(sets), day)
    tiers = tiers or {}
    cols = ["day", "rule_set", "tier", "ticker", "occ_symbol", "action", "qty", "type", "limit_price", "time_in_force", "decided_pt", "premium_usd", "status", "note", "trader_reason", "trader_ret_pct"]
    if c.empty:
        return pd.DataFrame(columns=cols)
    out, per_day = [], {}
    share = c.groupby(["day", "symbol"]).rule_set.nunique()
    for r in c.sort_values("entry_pt").itertuples():
        sym = occ_symbol(r.symbol); note = []
        n = per_day.get((r.day, r.rule_set), 0)
        status = "would_send"
        if sym is None: status, note = "blocked", ["invalid contract symbol"]
        elif n >= MAX_ORDERS_PER_RULESET_DAY: status, note = "blocked", [f"more than {MAX_ORDERS_PER_RULESET_DAY} orders for {r.rule_set} that day"]
        elif r.entry_px * 100 * QTY > MAX_PREMIUM_PER_ORDER: status, note = "blocked", [f"premium over ${MAX_PREMIUM_PER_ORDER:.0f}"]
        if share.get((r.day, r.symbol), 1) > 1: note.append("shared_contract (another chosen rule set holds it too: Alpaca would net them)")
        if status == "would_send": per_day[(r.day, r.rule_set)] = n + 1
        base = dict(day=r.day, rule_set=r.rule_set, tier=tiers.get(r.rule_set, ""), ticker=r.ticker, occ_symbol=sym, qty=QTY, type="limit", time_in_force="day", status=status, note="; ".join(note))
        out.append(dict(base, action="BUY", limit_price=round(r.entry_px, 2), decided_pt=r.entry_pt, premium_usd=round(r.entry_px * 100 * QTY, 2), trader_reason="", trader_ret_pct=None))
        if r.exit_px is not None and r.exit_px == r.exit_px:
            out.append(dict(base, action="SELL", limit_price=round(r.exit_px, 2), decided_pt=r.exit_pt, premium_usd=round(r.exit_px * 100 * QTY, 2),
                            status=status if status == "blocked" else "would_send", trader_reason=r.exit_reason, trader_ret_pct=r.ret_pct))
    return pd.DataFrame(out)[cols]


def write_logs(paper_dir, out_dir, sets=DEFAULT_SETS, day=None, tiers=None):
    os.makedirs(out_dir, exist_ok=True)
    o = plan_orders(paper_dir, sets, day, tiers)
    for d, g in o.groupby("day"):
        g.to_csv(os.path.join(out_dir, f"alpaca_dryrun_{d}.csv"), index=False)
    allo = [pd.read_csv(os.path.join(out_dir, f)) for f in sorted(os.listdir(out_dir)) if re.match(r"alpaca_dryrun_\d{4}-\d\d-\d\d\.csv$", f)]    # the summary covers every logged day
    o_all = pd.concat(allo, ignore_index=True) if allo else o
    if o_all.empty:
        s = pd.DataFrame(columns=["rule_set", "days", "buy_orders", "sell_orders", "blocked", "sold_trades", "avg_ret_pct"])
    else:
        o = o_all
        sells = o[o.action == "SELL"]
        s = o.groupby("rule_set").agg(days=("day", "nunique"), buy_orders=("action", lambda x: int((x == "BUY").sum())), sell_orders=("action", lambda x: int((x == "SELL").sum())),
                                       blocked=("status", lambda x: int((x == "blocked").sum()))).reset_index()
        s["sold_trades"] = s.rule_set.map(sells.groupby("rule_set").size()).fillna(0).astype(int)
        s["avg_ret_pct"] = s.rule_set.map(sells.groupby("rule_set").trader_ret_pct.mean()).round(2)
    s.to_csv(os.path.join(out_dir, "alpaca_dryrun_summary.csv"), index=False)
    return o, s


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    day = sys.argv[4] if len(sys.argv) > 4 else None
    tiers, why = {}, "rule sets given on the command line"
    if len(sys.argv) > 3 and sys.argv[3]:
        sets = tuple(sys.argv[3].split(","))
    elif day:
        sets, tiers, why = chosen_info(sys.argv[1], day)
    else:
        sets = DEFAULT_SETS
    o, s = write_logs(sys.argv[1], sys.argv[2], sets, day, tiers)
    print(f"alpaca dry run: {len(o)} orders (nothing sent) for {','.join(sets)} -- {why}")
    print(s.to_string(index=False))
