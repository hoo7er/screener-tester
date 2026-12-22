"""Offline test of paper/holdings_watch.py check(). Run: python3 paper/test_holdings_watch.py"""
import datetime as dt, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["ALPACA_EXECUTE"] = "paper"
import holdings_watch as H
PT = H.A.PT
FAILS = []
def check(c, msg):
    print(("PASS " if c else "FAIL ") + msg)
    if not c: FAILS.append(msg)
def t(day, h, m): return dt.datetime.fromisoformat(f"{day}T{h:02d}:{m:02d}:00").replace(tzinfo=PT)
CRM = "CRM261231P00155000"
P = lambda sym=CRM, q="1", side="long": dict(symbol=sym, qty=q, side=side, avg_entry_price="3.15", current_price="3.60", unrealized_pl="45")
S = lambda **k: {"2026-12-22|X": dict(day="2026-12-22", leader="ST1", occ=CRM, status="held", **k)}
_, pr = H.check(t("2026-12-22", 9, 40), [P()], [], S()); check(not pr, "managed same-day position mid-session: no problem")
_, pr = H.check(t("2026-12-22", 9, 40), [P()], [], {}); check(len(pr) == 1 and "not managing" in pr[0], "Dec 21 case: a position nobody manages is flagged")
_, pr = H.check(t("2026-12-22", 12, 50), [P()], [], S()); check(not pr, "12:50: still within the 10-minute grace after the close")
_, pr = H.check(t("2026-12-22", 12, 56), [P()], [], S()); check(len(pr) == 1 and "after the close time" in pr[0], "12:56: a same-day position still held is flagged")
_, pr = H.check(t("2026-12-24", 9, 51), [P()], [], {"2026-12-24|X": dict(day="2026-12-24", leader="ST1", occ=CRM, status="held")}); check(len(pr) == 1, "early-close day: flagged at 9:51")
_, pr = H.check(t("2026-12-24", 9, 45), [P()], [], {"2026-12-24|X": dict(day="2026-12-24", leader="ST1", occ=CRM, status="held")}); check(not pr, "early-close day: 9:45 is still in the grace period")
_, pr = H.check(t("2026-12-29", 7, 30), [P()], [], {"2026-12-28|X": dict(day="2026-12-28", leader="STP4", occ=CRM, status="held", overnight=True)}); check(not pr, "overnight position on day 2 in the morning: fine")
_, pr = H.check(t("2026-12-29", 12, 56), [P()], [], {"2026-12-28|X": dict(day="2026-12-28", leader="STP4", occ=CRM, status="held", overnight=True)}); check(len(pr) == 1, "overnight position still held after the day-2 close: flagged")
_, pr = H.check(t("2026-12-28", 12, 56), [P()], [], {"2026-12-28|X": dict(day="2026-12-28", leader="STP4", occ=CRM, status="held", overnight=True)}); check(not pr, "overnight position on its entry day after 12:55: fine (held on purpose)")
_, pr = H.check(t("2026-12-30", 7, 30), [P()], [], {"2026-12-28|X": dict(day="2026-12-28", leader="STP4", occ=CRM, status="held", overnight=True)}); check(len(pr) == 1 and "older than day 2" in pr[0], "overnight position older than day 2: flagged")
_, pr = H.check(t("2026-12-22", 9, 40), [P(q="-1", side="short")], [], S()); check(any("SHORT" in x for x in pr), "short position flagged")
old = dict(side="buy", symbol=CRM, limit_price="3.1", submitted_at=(t("2026-12-22", 9, 0).astimezone(dt.timezone.utc)).isoformat())
_, pr = H.check(t("2026-12-22", 9, 20), [], [old], {}); check(len(pr) == 1 and "BUY order" in pr[0], "an open buy order older than 15 minutes is flagged")
_, pr = H.check(t("2026-12-22", 9, 10), [], [old], {}); check(not pr, "a fresh open buy order is fine")
print("ALL PASSED" if not FAILS else f"{len(FAILS)} FAILED"); sys.exit(1 if FAILS else 0)
