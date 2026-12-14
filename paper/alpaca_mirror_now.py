"""One-off LIVE mirror (2026-12-14, user request): copy ONE already-open paper-trader trade (NBIS 86 put, entered 09:06 PT by P2f/P0f/P4f, option spread 1.8 %) into the Alpaca PAPER account now,
then follow the paper trader's own exit exactly like the normal sender (same Executor, same caps, limit orders only). The buy is a limit AT THE CURRENT ASK (the trader's 09:06 price is stale),
so Alpaca's result will differ from the paper trader's. Reads paper-data (checked out beside this repo), never writes to it. Runs until the trade is done or 12:55 PT."""
import datetime as dt
import json
import os
import subprocess
import sys
import time

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alpaca_exec as A  # noqa: E402

SYMBOL = os.environ.get("MIRROR_SYMBOL", "NBIS  261218P00086000")
SETS = ("P2f", "P0f", "P4f")
KID, SEC = os.environ["ALPACA_PAPER_KEY_ID"].strip(), os.environ["ALPACA_PAPER_SECRET_KEY"].strip()
os.environ["ALPACA_EXECUTE"] = "paper"
A.STALE_ENTRY_MIN = 10 ** 6                                   # the entry is hours old by design
occ = A.occ_symbol(SYMBOL)
H = {"APCA-API-KEY-ID": KID, "APCA-API-SECRET-KEY": SEC}
now = lambda: dt.datetime.now(A.PT)
day = str(now().date())
PD = os.environ.get("PAPERDATA", "paperdata")


def refresh():
    subprocess.run(["git", "-C", PD, "fetch", "-q", "--depth=1", "origin", "paper-data"], check=False)
    subprocess.run(["git", "-C", PD, "reset", "-q", "--hard", "FETCH_HEAD"], check=False)
    return [p for p in json.load(open(f"{PD}/paper/positions.json")) if p["symbol"] == SYMBOL and p["day"] == day]


def live_quote():
    r = requests.get("https://data.alpaca.markets/v1beta1/options/snapshots", headers=H, params=dict(feed="indicative", symbols=occ), timeout=15)
    r.raise_for_status()
    q = r.json()["snapshots"][occ]["latestQuote"]
    return q["bp"], q["ap"]


def main():
    d = "/tmp/mirror"; os.makedirs(d, exist_ok=True)
    ex = A.Executor(A.Api(KID, SEC), d, day, SETS, {s: "PROVISIONAL" for s in SETS}, lambda m: print(m, flush=True))
    acct = ex.api_call(now(), "GET", "/v2/account")
    assert acct.get("status") == "ACTIVE" and str(acct.get("account_number", "")).startswith("PA"), "not an active PAPER account"
    first = True
    while now().time() < dt.time(12, 55):
        ps = refresh()
        if not ps:
            print("##[error]the contract is not in positions.json today", flush=True); break
        p = ps[0]
        v = next((v for vn, v in p["vars"].items() if vn.split(" ")[0] in SETS), {})
        key = f"{day}|{p['symbol']}"
        if first and key not in ex.state:
            if v.get("status") != "open":
                print(f"the paper trader's trade is already {v.get('status')} ({v.get('exit_reason')}); nothing to mirror", flush=True); return
            bid, ask = live_quote()
            print(f"current NBIS quote bid {bid} ask {ask}; the trader entered at {p['entry_px']} at {p['entry_pt']}", flush=True)
            if (ask - bid) / ((ask + bid) / 2) * 100 > A.MAX_SPREAD_PCT:
                print(f"##[error]spread now over {A.MAX_SPREAD_PCT} %: not buying", flush=True); return
            p = dict(p, entry_px=ask, entry_pt=f"{day} {now():%H:%M} PT")
            for vn in p["vars"]:
                if vn.split(" ")[0] in SETS and p["vars"][vn].get("status") == "open":
                    p["vars"][vn] = dict(p["vars"][vn], entry_px=ask)
            first = False
        ex.step(now(), [p])
        st = ex.state.get(key, {})
        if st.get("status") in ("done", "no_buy", "skipped"):
            print("final state:", st.get("status"), "result", st.get("ret_pct"), flush=True); break
        time.sleep(20)
    ex.finish(now())
    print(open(ex.lp).read() if os.path.exists(ex.lp) else "no orders", flush=True)
    print("state:", json.dumps(ex.state, indent=1), flush=True)
    if os.path.exists(f"{d}/ALERT_alpaca_{day}.txt"):
        print(open(f"{d}/ALERT_alpaca_{day}.txt").read()); sys.exit(1)


if __name__ == "__main__":
    main()
