"""The testers. Each variant = an entry filter + a time window + an exit rule.
Add or edit variants here; nothing else needs to change. Times are bar-CLOSE minutes in ET
(600 = 10:00 ET = 07:00 PT)."""
import numpy as np
import pandas as pd

from .core import FIRE_WINDOW, MIN_TIGHT_BARS

SCAN = (600, 780)          # default entry window: 10:00-13:00 ET (07:00-10:00 PT)
MAX_PER_DAY = 5            # max hypothetical entries per variant per day (one per ticker)
TOP_N, MAX_PER_SECTOR = 5, 2   # the dashboard rule: top 5 names, at most 2 from one sector
GAP_SKIP_ATR = 1.0         # skip tickers that opened with a gap larger than this many daily ATRs

# exit rules (all in daily-ATR units, checked on 15m closes, filled at the next bar's open)
TRAIL_ATR = 0.5            # trail: exit when price falls this far from its best close
TP_ATR, SL_ATR = 0.5, 0.3  # tpsl: take profit / stop loss
HOLD_BARS = {"x4": 4, "x8": 8}   # fixed holds: 4 bars = 1 hour, 8 bars = 2 hours

# YOUR plan's exits, scored on every entry (this replaced the fixed 2-hour hold as the headline test).
# Option return is modelled from the stock move:  option % = leverage x stock %  -  theta % per calendar day x days held.
# leverage and theta come from your own Cell 23 quotes (14 runs on 2026-11-16, 75 contracts per profile; ATM; scaled to 7 and 21 days
# to expiry). Edit them here when you have better numbers. They are the weak point of a stock-based model: see README.
TARGET_PCT, STOP_PCT = 13.0, 25.0     # take profit at +13% on the option (resting limit), stop at -25% (alert, sold at the next open)
EXIT_SPREAD_PCT = 2.5                 # half a typical ~5% bid/ask spread, paid when you sell at the market (stop and time stop)
PLAN = {"A": dict(label="7 DTE, 2-day max", days=2, lev=16.0, theta=6.5),
        "B": dict(label="21 DTE, 7-day max", days=7, lev=10.0, theta=2.3)}
# Momentum-fade exit (added 2026-11-17): besides +13% / -25% / time stop, sell when the 15m squeeze momentum histogram moves against
# you FADE_BARS bars in a row (calls: 2 falling bars, puts: 2 rising bars). Scored as extra rows named "<variant>+fade" on the same
# entries as these variants (plus the random control, so there is a fair baseline). Earlier days are labelled replay.
FADE_BARS = 2
FADE_VARIANTS = ("score_setup_70", "screener_top5", "control_random")
FADE_SINCE = "2026-11-18"
TIME_STOP_BAR_ET = 15 * 60 + 45       # time stop = the open of the 15:45 ET bar (12:45 PT) on the last day
NO_ENTRY_WEEKDAYS = (4,)              # no new entries on Fridays (0 = Monday); scans still run on Fridays


def _aligned(df):          # 1H ribbon agrees with the trade direction
    return ((df["dir"] == 1) & (df.rib_1h == "lime")) | ((df["dir"] == -1) & (df.rib_1h == "red"))


def base_ok(df):           # the screener's own idea of a good setup
    return df.setup & (df.opp >= 70)


def base0(df):             # trend agrees (4 of the 5 non-squeeze checks) with the 1H ribbon on side
    return (df.agree5 >= 4) & _aligned(df)


def hot_fire(df):          # fired recently after orange/red compression
    return (df.fired <= FIRE_WINDOW) & (df.tight >= MIN_TIGHT_BARS)


def black_fire(df):        # fired recently after only black (weak) compression
    return (df.fired <= FIRE_WINDOW) & (df.tight == 0) & (df.pre_black >= MIN_TIGHT_BARS)


def _all(df):
    return np.ones(len(df), bool)


def hi_atr(df):            # the stock's daily ATR (% of price) is in the top third of all stocks on that day
    s = df.groupby(["date", "ticker"])["atr"].first()
    r = s.groupby(level=0).rank(pct=True)
    return r.reindex(pd.MultiIndex.from_arrays([df["date"], df["ticker"]])).values >= 2 / 3


def _rib_dir(df):
    return np.where(df.rib_1h == "lime", 1, -1)


VARIANTS = []


def add(name, group, mask, window=SCAN, exit="x8", dirfn=None, rand=False, select=None, since=None):
    """since = first trading day (YYYY-MM-DD) that counts as forward for this tester; earlier days are labelled replay
    (use it for testers added after a day's entries were already decided)."""
    VARIANTS.append(dict(name=name, group=group, mask=mask, window=window, exit=exit, dirfn=dirfn, rand=rand,
                         select=select, since=since))


# 1) Best time of day to enter (bar-close time, ET)
for lo, hi, lab in [(585, 630, "0945-1030"), (630, 690, "1030-1130"), (690, 780, "1130-1300"), (780, 900, "1300-1500")]:
    add(f"time_{lab}", "time of day", base_ok, window=(lo, hi))

# 2) What the squeeze dots were doing at entry
add("dot_fire_after_hot", "squeeze dot", lambda d: base0(d) & hot_fire(d))
add("dot_fire_after_black", "squeeze dot", lambda d: base0(d) & black_fire(d))
add("dot_compressing_hot", "squeeze dot", lambda d: base0(d) & d.sq.isin(["orange", "red"]))
add("dot_compressing_black", "squeeze dot", lambda d: base0(d) & (d.sq == "black"))

# 3) Momentum bars in your direction at entry (aqua for calls, red for puts)
add("mom_run_1", "momentum bars", lambda d: base0(d) & (d.fresh == 1) & (d.run_dir == 1))
add("mom_run_2", "momentum bars", lambda d: base0(d) & (d.fresh == 1) & (d.run_dir == 2))
add("mom_run_3plus", "momentum bars", lambda d: base0(d) & (d.fresh == 1) & (d.run_dir >= 3))

# 4) opp score thresholds
add("score_70", "opp score", lambda d: d.opp >= 70)
add("score_85", "opp score", lambda d: d.opp >= 85)
add("score_92", "opp score", lambda d: d.opp >= 92)
add("score_setup_70", "opp score", base_ok)

# 5) Exit rules on the same entries (setup + opp >= 70)
for ex in ["x4", "x8", "eod", "trail", "tpsl", "momturn", "ribflip"]:
    add(f"exit_{ex}", "exit rule", base_ok, exit=ex)

# 6) The screener dashboard's own top-5 rule, taken once at the start of the scan window
#    (decision at the 10:00 ET close = 7:00 AM PT): setups first, then checklist score, then opp score,
#    at most 2 names per sector. Same 2-hour exit and gap skip as the other testers.
add("screener_top5", "screener rule", _all, window=(600, 600), select="dashboard", since="2026-11-16")

# Control: random picks in the direction of the 1H ribbon only. Everything should beat this.
add("control_random", "control", _all, dirfn=_rib_dir, rand=True)

# 7) The one candidate from the 2026-11-14 option-exit study (Cell 22): a hot squeeze fire in a high-volatility stock
#    (daily ATR in the top third of all stocks that day). It looked better than random there, but it was one of 12
#    subgroup tests, so it only counts if it holds in FORWARD data. Compared with its own control: random picks in the
#    same high-ATR stocks (control_random_hiatr). Forward from Monday 2026-11-16.
add("hot_fire_hiatr", "volatility candidate", lambda d: hot_fire(d) & hi_atr(d), since="2026-11-16")
add("control_random_hiatr", "control", hi_atr, dirfn=_rib_dir, rand=True, since="2026-11-16")
