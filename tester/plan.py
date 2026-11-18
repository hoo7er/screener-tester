"""Scores every hypothetical entry with YOUR exit plan instead of a fixed hold.

For each trade and each profile (A = 7 DTE, 2-day max; B = 21 DTE, 7-day max) it walks the 15-minute bars after entry:
    option % = leverage * (stock move in your direction, %) - theta % per calendar day * days held
    - TARGET: your resting sell limit at +13% fills once the bid reaches it, i.e. the option's mid must get half a spread above +13%
              at some point inside a bar -> sold at exactly +13%
    - STOP:   the option is at or below -25% at a bar's close -> sold at the next bar's open, less half a spread (your alert/stop)
    - TIME:   neither by the last day -> sold at the open of the 12:45 PT bar, less half a spread
    A trade is `pending` until one of those happens (it can take up to 7 trading days).
This is a model, not real option prices: leverage and theta are constants (see variants.py), and gamma and IV changes are ignored.
"""
import glob
from pathlib import Path

import numpy as np
import pandas as pd

from . import core
from .variants import (EXIT_SPREAD_PCT, FADE_BARS, FADE_SINCE, FADE_VARIANTS, NO_ENTRY_WEEKDAYS, PLAN, STOP_PCT, TARGET_PCT,
                       TIME_STOP_BAR_ET)

BAR = pd.Timedelta(minutes=15)
DAY = pd.Timedelta(days=1)


def load_bars(bars_dir):
    """data/bars/*.csv.gz -> {ticker: arrays}. `time` in those files is the bar START (UTC)."""
    files = sorted(glob.glob(str(Path(bars_dir) / "*.csv.gz")))
    if not files:
        return {}
    df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    df["start"] = pd.to_datetime(df["time"], utc=True)
    out = {}
    for t, g in df.sort_values("start").groupby("ticker"):
        g = g.drop_duplicates("start").reset_index(drop=True)
        mom = core.squeeze_calc(g)[1].values.astype(float)                              # 15m squeeze momentum histogram (same as the screener)
        et = g["start"].dt.tz_convert(core.NY)
        dcode = pd.factorize(et.dt.date)[0]
        mins = (et.dt.hour * 60 + et.dt.minute).values
        last_of_day = pd.Series(np.arange(len(g))).groupby(dcode).max().values
        out[t] = dict(start=g["start"].values, open=g["Open"].values.astype(float), high=g["High"].values.astype(float),
                      low=g["Low"].values.astype(float), close=g["Close"].values.astype(float), dcode=dcode, mins=mins,
                      last=last_of_day, mom=mom, index={ts: i for i, ts in enumerate(g["start"])})
    return out


def simulate(b, entry_i, side, cfg, fade=False):
    """b = one ticker's arrays, entry_i = index of the entry bar (we buy at its open). Returns dict(reason, ret_pct, days, exit_time).
    fade=True adds one more exit: FADE_BARS bars in a row where the 15m squeeze momentum moves against you (calls: falling, puts: rising),
    checked at the bar close, sold at the next bar's open less half a spread (same fill as the stop)."""
    lev, theta, cap = cfg["lev"], cfg["theta"], cfg["days"]
    n = len(b["close"])
    entry = b["open"][entry_i]
    t0 = b["start"][entry_i]
    d0 = b["dcode"][entry_i]
    final = d0 + cap
    ndays = b["dcode"][-1] + 1
    day = lambda i: (b["start"][i] - t0) / np.timedelta64(1, "D")                 # calendar days since entry (float)
    opt = lambda px, days: lev * side * (px / entry - 1) * 100 - theta * days
    for j in range(entry_i, n):
        # time stop: the 12:45 PT bar of the final day, sold at its open
        if b["dcode"][j] == final and b["mins"][j] >= TIME_STOP_BAR_ET:
            return dict(reason="time", ret_pct=opt(b["open"][j], day(j)) - EXIT_SPREAD_PCT, days=day(j), exit_time=b["start"][j])
        t_end = day(j) + 15 / 1440
        fav = b["high"][j] if side == 1 else b["low"][j]
        if opt(fav, t_end) >= TARGET_PCT + EXIT_SPREAD_PCT:                         # resting sell limit at +13%: fills once the BID gets there, so the mid must be half a spread higher
            return dict(reason="target", ret_pct=TARGET_PCT, days=t_end, exit_time=b["start"][j] + BAR)
        if opt(b["close"][j], t_end) <= -STOP_PCT:                                  # alert: sell at the next bar's open
            if j + 1 >= n:
                return dict(reason="pending", ret_pct=np.nan, days=np.nan, exit_time=pd.NaT)
            return dict(reason="stop", ret_pct=opt(b["open"][j + 1], day(j + 1)) - EXIT_SPREAD_PCT, days=day(j + 1), exit_time=b["start"][j + 1])
        if fade and j - FADE_BARS >= entry_i - 1:                                   # momentum faded: FADE_BARS bars in a row against the trade
            m = b["mom"][j - FADE_BARS:j + 1]
            if not np.isnan(m).any() and (np.diff(m) * side < 0).all():
                if j + 1 >= n:
                    return dict(reason="pending", ret_pct=np.nan, days=np.nan, exit_time=pd.NaT)
                return dict(reason="fade", ret_pct=opt(b["open"][j + 1], day(j + 1)) - EXIT_SPREAD_PCT, days=day(j + 1), exit_time=b["start"][j + 1])
    return dict(reason="pending", ret_pct=np.nan, days=np.nan, exit_time=pd.NaT)


def compute(trades_dir, bars_dir):
    """One row per (trade, profile) for every entry in data/trades (Fridays excluded, exit-rule duplicates excluded)."""
    files = [f for f in sorted(glob.glob(str(Path(trades_dir) / "*.csv"))) if Path(f).stat().st_size > 20]
    frames = [pd.read_csv(f) for f in files]
    frames = [f for f in frames if len(f)]
    if not frames:
        return pd.DataFrame()
    tr = pd.concat(frames, ignore_index=True)
    tr = tr[tr["group"] != "exit rule"]                       # those variants only differ in the old fixed exit: same entries as score_setup_70
    tr = tr[~pd.to_datetime(tr["date"]).dt.weekday.isin(NO_ENTRY_WEEKDAYS)]
    bars = load_bars(bars_dir)
    rows = []
    for r in tr.itertuples():
        b = bars.get(r.ticker)
        if b is None:
            continue
        i = b["index"].get(pd.Timestamp(r.decision_end).tz_convert("UTC"))               # decision bar END == entry bar START
        if i is None:
            continue
        side = 1 if r.side == "CALL" else -1
        for prof, cfg in PLAN.items():
            res = simulate(b, i, side, cfg)
            rows.append(dict(date=r.date, kind=r.kind, variant=r.variant, group=r.group, ticker=r.ticker, side=r.side, profile=prof,
                             decision_end=r.decision_end, entry=b["open"][i], reason=res["reason"], ret_pct=res["ret_pct"],
                             days_held=res["days"], exit_time=res["exit_time"]))
            if r.variant in FADE_VARIANTS:                      # same entry, plus the momentum-fade exit; counts as forward only from FADE_SINCE
                res = simulate(b, i, side, cfg, fade=True)
                rows.append(dict(date=r.date, kind=r.kind if str(r.date) >= FADE_SINCE else "replay", variant=r.variant + "+fade",
                                 group="momentum-fade exit", ticker=r.ticker, side=r.side, profile=prof, decision_end=r.decision_end,
                                 entry=b["open"][i], reason=res["reason"], ret_pct=res["ret_pct"], days_held=res["days"], exit_time=res["exit_time"]))
    return pd.DataFrame(rows)
