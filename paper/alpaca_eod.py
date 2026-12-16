"""After the close: copy the REAL Alpaca paper account state for one day into the paper-data folder (READ-ONLY: sends no order, changes nothing at Alpaca).
Writes  alpaca_fills_<day>.json  every option fill of that Pacific-time day (the sender's and any made by hand),
        alpaca_account_<day>.json equity, last close equity, cash and the open option positions,
        alpaca_equity.csv         one row per day (day, equity, last_equity, cash), re-written for the day on every run.
Usage: python paper/alpaca_eod.py <paper_dir> [YYYY-MM-DD]   (needs ALPACA_PAPER_KEY_ID / ALPACA_PAPER_SECRET_KEY in the environment)"""
import csv, datetime as dt, json, os, re, sys
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alpaca_exec as A

PT = ZoneInfo("America/Los_Angeles")
OCC = re.compile(r"^[A-Z]{1,6}\d{6}[CP]\d{8}$")

def day_fills(api, day):
    d0 = dt.datetime.strptime(day, "%Y-%m-%d").replace(tzinfo=PT)
    after, until = d0.astimezone(dt.timezone.utc), (d0 + dt.timedelta(days=1)).astimezone(dt.timezone.utc)
    rows, token = [], None
    for _ in range(20):
        params = {"after": after.strftime("%Y-%m-%dT%H:%M:%SZ"), "until": until.strftime("%Y-%m-%dT%H:%M:%SZ"), "direction": "asc", "page_size": 100}
        if token:
            params["page_token"] = token
        acts = api.call("GET", "/v2/account/activities/FILL", params=params) or []
        rows += acts
        if len(acts) < 100:
            break
        token = acts[-1].get("id")
    return [dict(time=str(a.get("transaction_time", "")), symbol=a.get("symbol"), side=a.get("side"), qty=a.get("qty"), price=a.get("price"), order_id=a.get("order_id"))
            for a in rows if OCC.match(str(a.get("symbol", "")).upper())]

def run(paper_dir, day, api):
    os.makedirs(paper_dir, exist_ok=True)
    now = dt.datetime.now(PT).isoformat(timespec="seconds")
    fills = day_fills(api, day)
    json.dump(dict(day=day, updated=now, fills=fills), open(os.path.join(paper_dir, f"alpaca_fills_{day}.json"), "w"), indent=1)
    acct = api.call("GET", "/v2/account")
    today = dt.datetime.now(PT).date()
    d = dt.date.fromisoformat(day)
    prev = today - dt.timedelta(days=1)
    while prev.weekday() >= 5:
        prev -= dt.timedelta(days=1)
    pos = []
    if d == today:                                              # the account as it is now = the close of `day`
        eq, last, cash = float(acct.get("equity") or 0), float(acct.get("last_equity") or 0), float(acct.get("cash") or 0)
        pos = [p for p in (api.call("GET", "/v2/positions") or []) if OCC.match(str(p.get("symbol", "")).upper())]
    elif d == prev:                                             # run the next morning: Alpaca's last_equity IS that day's closing equity
        eq, last, cash = float(acct.get("last_equity") or 0), None, None
    else:
        eq = None                                               # an older day: today's account says nothing about it, so only the fills are written
    if eq is not None:
        a = dict(day=day, updated=now, equity=eq, last_equity=last, cash=cash,
                 positions=[dict(symbol=p.get("symbol"), qty=p.get("qty"), side=p.get("side"), avg_entry=p.get("avg_entry_price"), price=p.get("current_price"), unrealized=p.get("unrealized_pl")) for p in pos])
        json.dump(a, open(os.path.join(paper_dir, f"alpaca_account_{day}.json"), "w"), indent=1)
        f = os.path.join(paper_dir, "alpaca_equity.csv")
        old = [r for r in csv.reader(open(f))][1:] if os.path.exists(f) else []
        old = [r for r in old if r and r[0] != day] + [[day, eq, "" if last is None else last, "" if cash is None else cash]]
        with open(f, "w", newline="") as fh:
            w = csv.writer(fh); w.writerow(["day", "equity", "last_equity", "cash"]); w.writerows(sorted(old))
    else:
        a = dict(equity=0.0)
    print(f"alpaca eod {day}: {len(fills)} option fills, closing equity {eq if eq is None else round(eq, 2)}, {len(pos)} open option positions")
    return a

if __name__ == "__main__":
    d = sys.argv[2] if len(sys.argv) > 2 else dt.datetime.now(PT).strftime("%Y-%m-%d")
    run(sys.argv[1], d, A.Api(os.environ["ALPACA_PAPER_KEY_ID"].strip(), os.environ["ALPACA_PAPER_SECRET_KEY"].strip()))
