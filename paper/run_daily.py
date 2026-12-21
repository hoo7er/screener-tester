"""Runs the Colab cells unattended on GitHub Actions (workflow .github/workflows/paper.yml), so the paper test no longer needs a browser tab.
The cells are taken UNCHANGED from branch research-log (research/scripts/colab_*.py, the frozen rule sets) and executed with three mechanical patches:
no Google Drive mount, outputs to the checked-out branch paper-data instead of Drive screener_results/, and a run-time cap so a GitHub job
(max 6 h) stops cleanly; the next scheduled trigger resumes from positions.json, exactly like a Colab restart. Places NO orders itself; the optional Alpaca PAPER order sender (paper/alpaca_exec.py) is a separate thread, off unless switched on.
A 1-minute logger of the open contracts (paper/minute_logger.py, research data only) is another separate thread; MINUTE_LOG=0 turns it off.

What it does, by Pacific time, on NYSE trading days (Schwab market-hours check, holiday list as fallback):
  05:35-06:25 PT   morning snapshot (if today's is missing)          -> paper-data:morning/
  05:50-13:05 PT   paper trader (07:00 picks, all rule sets, exits)   -> paper-data:paper/
  after 13:05 PT   options-market logger (if today's file is missing) -> paper-data:options_flow/
A run that starts before 05:35 PT exits at once (GitHub fires some scheduled runs at odd hours; one that waited through the night used up its whole
6 h limit and blocked the real run behind it). A run that stops at its time cap before 13:05 PT starts its own successor (workflow_dispatch), so the
session never depends on a later trigger being delivered.
Results are committed and pushed to branch paper-data every 10 minutes and at the end.
Usage (from the repo root, with SCHWAB_* secrets in the environment): python paper/run_daily.py <cells_dir> <paper_data_dir>"""
import os
import sys
import time
import glob
import threading
import subprocess
import datetime as dt
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "paper"))
import schwab_client  # noqa: E402

PT = ZoneInfo("America/Los_Angeles")
CELLS, DATA = (os.path.abspath(p) for p in sys.argv[1:3])
MAX_RUN_S = float(os.environ.get("PAPER_MAX_RUN_MIN", "335")) * 60          # GitHub caps a job at 6 h; stop a bit before and let the next trigger resume
T0 = time.time()
EARLIEST = dt.time(5, 35)           # a run that starts before this exits at once (no snapshot, no trader)
SESSION_END = dt.time(13, 5)
HOLIDAYS = {"2026-12-25", "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31", "2027-06-18", "2027-07-05", "2027-09-06",
            "2027-11-25", "2027-12-24"}


def git(*a):
    return subprocess.run(["git", "-C", DATA, *a], capture_output=True, text=True)


def push(msg):
    git("add", "-A")
    if git("diff", "--cached", "--quiet").returncode == 0:
        return
    git("commit", "-q", "-m", msg)
    for _ in range(4):
        a = git("pull", "--rebase", "--autostash", "-q")     # the trader keeps writing files while this runs: without --autostash git refuses ("cannot rebase: You have unstaged changes") and nothing is saved (2026-12-18 08:52 and 2026-12-21 09:37)
        if a.returncode == 0:
            b = git("push", "-q")
            if b.returncode == 0:
                return
            a = b
        print("push attempt failed:", (a.stderr or a.stdout or "")[-300:].replace("\n", " | "), flush=True)
        git("rebase", "--abort")
        time.sleep(6)
    print("WARNING: push to paper-data failed (will retry at the next save)", flush=True)


def pusher(stop):
    while not stop.wait(600):
        push(f"paper {dt.datetime.now(PT):%Y-%m-%d %H:%M} PT")


def run_cell(name, patches=()):
    path = os.path.join(CELLS, name)
    src = open(path).read()
    src = src.replace("from google.colab import drive\n", "").replace("if not os.path.ismount('/content/drive'): drive.mount('/content/drive')\n", "")
    assert "/content/drive/MyDrive/screener_results" in src, name
    src = src.replace("/content/drive/MyDrive/screener_results", DATA)
    for a, b in patches:
        assert src.count(a) == 1, (name, a[:60])
        src = src.replace(a, b)
    g = {"__name__": "__colab_cell__", "SCHWAB": schwab_client.SchwabREST(), "_RUN_T0": T0, "_RUN_MAX": MAX_RUN_S}
    print(f"===== {name} start {dt.datetime.now(PT):%H:%M:%S} PT", flush=True)
    try:
        exec(compile(src, path, "exec"), g)
    except SystemExit as e:
        print(f"{name} stopped: {e}", flush=True)
    print(f"===== {name} end {dt.datetime.now(PT):%H:%M:%S} PT", flush=True)


def now_pt():
    return dt.datetime.now(PT)


def start_successor():
    """Hand the rest of the session to a fresh run (it queues behind this one in the 'paper' concurrency group and starts when this job ends)."""
    repo, ref = os.environ.get("GITHUB_REPOSITORY"), os.environ.get("GITHUB_REF_NAME", "main")
    if not repo or not os.environ.get("GH_TOKEN"):
        print("successor: GITHUB_REPOSITORY or GH_TOKEN missing -- not started (the watchdog task will start one)", flush=True); return False
    r = subprocess.run(["gh", "workflow", "run", "paper.yml", "-R", repo, "--ref", ref], capture_output=True, text=True)
    print("successor run requested:" if r.returncode == 0 else "successor run FAILED:", (r.stdout + r.stderr).strip()[:300], flush=True)
    return r.returncode == 0


def trading_day(today):
    if today.weekday() >= 5:
        return False
    try:
        o = schwab_client.SchwabREST().equity_open(today)
        if o is not None:
            return o
    except Exception as e:
        print("market-hours check failed:", type(e).__name__, str(e)[:120], "-> holiday list", flush=True)
    return today.isoformat() not in HOLIDAYS


def main():
    now = now_pt(); today = now.date()
    if not trading_day(today):
        print(f"{today}: market closed -- nothing to do"); return
    if now.time() < EARLIEST:
        print(f"{now:%H:%M} PT is before {EARLIEST:%H:%M}: too early to start, exiting at once (a later run does the day)"); return
    from tester import schwab
    schwab.access_token()                    # fails loudly (job turns red) if the weekly Schwab login has expired
    stop = threading.Event(); th = threading.Thread(target=pusher, args=(stop,), daemon=True); th.start()
    try:
        if EARLIEST <= now_pt().time() < dt.time(6, 25) and not os.path.exists(f"{DATA}/morning/morning_{today}.json"):
            run_cell("colab_morning_snapshot.py")
        if dt.time(5, 50) <= now_pt().time() < SESSION_END:
            try:                                   # make sure a strategy choice valid for today exists (the nightly step may not have run): chosen from earlier days only
                sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dash"))
                import selector
                print("selector:", selector.ensure_choice(f"{DATA}/paper", today), flush=True)
            except Exception as e:
                print("##[error]selector choice could not be prepared:", type(e).__name__, str(e)[:150], flush=True)
            try:                                   # Alpaca PAPER order sender (OFF unless ALPACA_EXECUTE=paper and the key secrets exist; never raises into the trader)
                import alpaca_exec
                os.makedirs(f"{DATA}/paper", exist_ok=True)
                alpaca_exec.start(f"{DATA}/paper", today, stop, log=lambda m: print(m, flush=True))
            except Exception as e:
                print("##[error]alpaca order sender could not start:", type(e).__name__, str(e)[:150], flush=True)
            try:                                   # 1-minute logger of the open contracts (research data only: reads positions.json, writes paper/minute_*.csv*; no orders; own daemon thread, never raises into the trader; MINUTE_LOG=0 turns it off)
                if os.environ.get("MINUTE_LOG", "1").strip() != "0":
                    import minute_logger
                    minute_logger.start(f"{DATA}/paper", today, stop, log=lambda m: print(m, flush=True))
            except Exception as e:
                print("##[error]minute logger could not start (harmless, trader unaffected):", type(e).__name__, str(e)[:150], flush=True)
            run_cell("colab_paper_trader.py", patches=[(
                "    if now.time() >= dt.time(13, 5): break\n",
                "    if now.time() >= dt.time(13, 5) or time.time() - _RUN_T0 > _RUN_MAX: break\n")])
            if time.time() - T0 > MAX_RUN_S - 120 and now_pt().time() < dt.time(12, 50):
                stop.set(); push(f"paper {now_pt():%Y-%m-%d %H:%M} PT (time cap, handing over)")
                start_successor()
        if now_pt().time() >= dt.time(12, 50):
            try:                                   # log-only Alpaca bridge: writes the paper orders it WOULD send (nothing is sent, no keys)
                import alpaca_bridge
                sets, tiers, why = alpaca_bridge.chosen_info(f"{DATA}/paper", str(today))     # last night's selector choice for today, else ST1/ST2/STC
                o, _ = alpaca_bridge.write_logs(f"{DATA}/paper", f"{DATA}/paper", sets, str(today), tiers)
                print(f"alpaca dry run: {len(o)} orders logged for {','.join(sets)} (nothing sent) -- {why}", flush=True)
            except Exception as e:
                print("alpaca dry run failed (harmless):", type(e).__name__, str(e)[:150], flush=True)
            try:                                   # nightly strategy selector: learns from the real paper results, picks up to 3 rule sets for tomorrow (read-only, orders nothing)
                sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dash"))
                import selector
                sel = selector.run(f"{DATA}/paper", f"{DATA}/paper")
                print(f"selector: chosen for {sel['valid_for']}: {sel['chosen']} | proven {sel['proven']} | {sel['self_grade']['verdict']}", flush=True)
            except Exception as e:
                print("selector failed (harmless):", type(e).__name__, str(e)[:150], flush=True)
        if now_pt().time() >= SESSION_END and not glob.glob(f"{DATA}/options_flow/flow_{today}.csv.gz"):
            run_cell("colab_options_flow_logger.py")
    finally:
        stop.set(); push(f"paper {now_pt():%Y-%m-%d %H:%M} PT (end of run)")


if __name__ == "__main__":
    main()
