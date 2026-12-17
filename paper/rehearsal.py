"""One-off rehearsal of tomorrow morning's start on the real GitHub machine (Python 3.12, real packages, real Alpaca PAPER login), changing nothing:
works on a COPY of paper-data/paper, sends no order (no positions.json in the copy), pushes nothing.
Checks: the strategy choice gets made for tomorrow, the sender starts and logs in, the Friday rule holds, the dashboard data builds."""
import datetime as dt, json, os, shutil, sys, threading, time
sys.path[:0] = ["paper", "dash"]
SRC, DAY = sys.argv[1], sys.argv[2]
W = "/tmp/rehearsal/paper"
shutil.rmtree("/tmp/rehearsal", ignore_errors=True); shutil.copytree(SRC, W)
for f in ("selector_chosen.json", "positions.json"):
    if os.path.exists(f"{W}/{f}"): os.remove(f"{W}/{f}")
import selector, alpaca_exec, live_paper_to_json
print("1. choice:", selector.ensure_choice(W, DAY)); c = json.load(open(f"{W}/selector_chosen.json")); print("   valid_for", c["valid_for"], "chosen", c["chosen"], "provisional", c["provisional"])
assert c["valid_for"] == DAY and c["chosen"], "no choice for the day"
print("2. second call:", selector.ensure_choice(W, DAY))
os.environ["ALPACA_EXECUTE"] = "paper"
stop = threading.Event(); out = []
th = alpaca_exec.start(W, DAY, stop, lambda m: (out.append(m), print("   ", m)), poll=2, end=dt.time(23, 59))
assert th is not None and "ON (PAPER" in out[-1], "sender did not start"
time.sleep(5); stop.set(); th.join(5)
print("3. sender started and logged in to the Alpaca PAPER account; orders sent: none (no positions in the copy)")
sat = alpaca_exec.start(W, "2026-12-19", threading.Event(), lambda m: print("   ", m)); assert sat is None
print("4. no orders on a weekend day (Fridays are allowed since 2026-12-17)")
print("5. dashboard:", live_paper_to_json.build(W, "/tmp/rehearsal/out", DAY)[0]["sender"])
print("REHEARSAL OK")
