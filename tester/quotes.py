"""Real option bid/ask logger: what the options you would really buy and sell cost.

Why: the exit-plan scoring (plan.py) and every replay assumes a 5% bid/ask spread (2.5 points each way). Nobody has measured it on these contracts,
and the thin ones may be much wider. This logs real quotes so the assumption can be checked and replaced with data.

What it does (no API keys: it uses Yahoo's option chains through yfinance, the same source the stock bars use):
  entry     the first time a name is flagged on a day (per direction): the at-the-money contract for both profiles
            (A ~7 DTE, B ~21 DTE): bid, ask, last, volume, open interest, implied volatility
  plus1h    the SAME contract about an hour after the signal bar (>= 60 minutes)
  nextday   the SAME contract at the first run after 10:30 ET on the next trading day
From these: the real spread, how often there is no bid at all, and a real round trip "buy at the ask, sell at the later bid".

Limits (read before trusting it): Yahoo option quotes are delayed (about 15 minutes) and can be stale or zero outside market hours; the quote is taken when the
live job sees the signal, not at the exact fill moment; only three snapshots per signal, not a full path. `last_trade_age_min` tells you how stale the
contract's last print is. A failed or slow Yahoo call is skipped; nothing here can stop the live job.

CLI:  python -m tester.quotes summary
"""
import datetime as dt
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import yfinance as yf

from . import schwab

ROOT = Path(__file__).resolve().parent.parent
QUOTES = ROOT / "data" / "quotes"
REPORTS = ROOT / "reports"
PROFILES = {"A": dict(dte=7, lo=4, hi=11), "B": dict(dte=21, lo=14, hi=28)}
MAX_NEW_PER_RUN = 12          # new signals quoted per live run (highest opp score first)
MAX_REQUOTE_PER_RUN = 24      # plus1h / nextday re-quotes per live run
TIME_BUDGET_S = 150           # stop quoting after this many seconds in one run
PLUS1H_MIN = 60               # minutes after the signal bar
NEXTDAY_FROM_MIN = 10 * 60 + 30   # ET minutes of the day: first run after 10:30 ET
PAUSE = 0.25
COLS = ["logged_at", "stage", "date", "ticker", "side", "profile", "signal_end", "spot", "expiry", "dte", "strike", "bid", "ask", "mid",
        "spread_pct", "last", "volume", "open_interest", "iv", "last_trade_age_min", "variants", "source", "quote_age_min"]
KEY = ["ticker", "side", "profile", "signal_end"]


# ---------------- helpers ----------------
def pick_expiry(expiries, today, prof):
    """The listed expiry whose days-to-expiry is inside the profile's range and closest to its target."""
    p = PROFILES[prof]
    best = None
    for e in expiries or []:
        try:
            d = (dt.date.fromisoformat(str(e)) - today).days
        except ValueError:
            continue
        if p["lo"] <= d <= p["hi"] and (best is None or abs(d - p["dte"]) < best[0]):
            best = (abs(d - p["dte"]), str(e), d)
    return (best[1], best[2]) if best else (None, None)


class Chains:
    """Real-time Schwab chains first (one call per ticker per run: every expiry up to 30 days, 21 strikes either side of the money), Yahoo (delayed about
    15 minutes) for any ticker Schwab does not answer. `used[(ticker, expiry)]` says which source a quote came from."""

    def __init__(self, today=None):
        self.today = today or dt.date.today()
        self.exp, self.chain, self.sch, self.used = {}, {}, {}, {}
        self.schwab_off = not schwab.available()

    def _schwab(self, t):
        if self.schwab_off:
            return None
        if t not in self.sch:
            e = None
            for attempt in range(2):                                    # one retry before the delayed Yahoo chain is used
                try:
                    self.sch[t] = schwab.option_chain(t, self.today, self.today + dt.timedelta(days=30))
                    e = None
                    break
                except Exception as err:
                    e = err
                    if "token" in str(err):
                        break                                           # a dead token will not recover within a second
                    time.sleep(1.5)
            if e is not None:
                self.sch[t] = None
                print("quotes: Schwab chain failed for", t, "-", type(e).__name__, str(e)[:100], "-> Yahoo (last resort)")
                if "token" in str(e):
                    self.schwab_off = True                              # a dead token: do not hammer it for every ticker
        return self.sch[t]

    def expiries(self, t):
        if t not in self.exp:
            s = self._schwab(t)
            if s:
                self.exp[t] = sorted(s)
            else:
                try:
                    self.exp[t] = list(yf.Ticker(t).options)
                except Exception:
                    self.exp[t] = []
                time.sleep(PAUSE)
        return self.exp[t]

    def frame(self, t, expiry, side):
        s = self._schwab(t)
        if s and expiry in s:
            self.used[(t, expiry)] = "schwab"
            return s[expiry][0 if side == "CALL" else 1]
        k = (t, expiry)
        if k not in self.chain:
            try:
                oc = yf.Ticker(t).option_chain(expiry)
                self.chain[k] = (oc.calls, oc.puts)
            except Exception:
                self.chain[k] = (None, None)
            time.sleep(PAUSE)
        self.used[k] = "yahoo"
        return self.chain[k][0 if side == "CALL" else 1]


def quote_row(df, spot, strike, now_utc):
    """Quote of the strike nearest `strike` (or `spot` if strike is None) from a chain frame."""
    if df is None or not len(df):
        return None
    target = spot if strike is None else strike
    i = (df["strike"] - target).abs().idxmin()
    r = df.loc[i]
    if strike is not None and abs(float(r["strike"]) - strike) > 1e-6:
        return None
    bid, ask = float(r.get("bid", np.nan)), float(r.get("ask", np.nan))
    mid = (bid + ask) / 2 if bid > 0 and ask > 0 else np.nan
    age = np.nan
    try:
        lt = pd.Timestamp(r["lastTradeDate"])
        lt = lt.tz_localize("UTC") if lt.tzinfo is None else lt.tz_convert("UTC")
        age = round((now_utc - lt).total_seconds() / 60, 0)
    except Exception:
        pass
    qage = np.nan
    try:
        qt = r.get("quoteTime")
        if qt is not None and not pd.isna(qt):
            qage = round((now_utc - pd.Timestamp(qt)).total_seconds() / 60, 1)
    except Exception:
        pass
    return dict(quote_age_min=qage, strike=float(r["strike"]), bid=bid, ask=ask, mid=round(mid, 4) if mid == mid else np.nan,
                spread_pct=round((ask - bid) / mid * 100, 2) if mid == mid else np.nan, last=float(r.get("lastPrice", np.nan)),
                volume=float(r.get("volume", np.nan)), open_interest=float(r.get("openInterest", np.nan)),
                iv=round(float(r.get("impliedVolatility", np.nan)), 4), last_trade_age_min=age)


def _read_all():
    files = sorted(QUOTES.glob("*.csv"))
    if not files:
        return pd.DataFrame(columns=COLS)
    return pd.concat([pd.read_csv(f) for f in files], ignore_index=True)


def _append(rows, day):
    if not rows:
        return
    QUOTES.mkdir(parents=True, exist_ok=True)
    f = QUOTES / f"{day}.csv"
    if f.exists():
        old = pd.read_csv(f)
        if list(old.columns) != COLS:                                   # a file written before new columns existed: rewrite it with the full header
            old.reindex(columns=COLS).to_csv(f, index=False)
    pd.DataFrame(rows).reindex(columns=COLS).to_csv(f, mode="a", header=not f.exists(), index=False)


# ---------------- the live-job hook ----------------
def run(now, new_rows=None):
    """Call from the live job. `now` = New York timestamp, `new_rows` = the rows flagged on this run (columns ticker, close, dir, opp, end, variants).
    Never raises."""
    try:
        _run(now, new_rows)
    except Exception as e:                                                   # the live job must never fail because of quotes
        print("quotes: skipped (", type(e).__name__, str(e)[:100], ")")


def _run(now, new_rows):
    t0 = time.time()
    now_utc = pd.Timestamp.now(tz="UTC")
    today = now.date()
    allq = _read_all()
    ch = Chains(today)
    out_today, n_new, n_re = [], 0, 0

    def out_of_time():
        return time.time() - t0 > TIME_BUDGET_S

    def add(stage, base, prof, expiry, dte, strike, spot):
        df = ch.frame(base["ticker"], expiry, base["side"])
        q = quote_row(df, spot, strike, now_utc)
        if q is None:
            return False
        out_today.append(dict(logged_at=str(now), stage=stage, date=str(today), ticker=base["ticker"], side=base["side"], profile=prof,
                              signal_end=base["signal_end"], spot=round(float(spot), 4), expiry=expiry, dte=dte, variants=base.get("variants", ""),
                              source=ch.used.get((base["ticker"], expiry), "yahoo"), **q))
        return True

    # 1) new signals: at-the-money contract for both profiles, first flag of the day per name and direction
    if new_rows is not None and len(new_rows):
        done_today = set()
        if len(allq):
            x = allq[(allq["stage"] == "entry") & (allq["date"].astype(str) == str(today))]
            done_today = set(zip(x["ticker"], x["side"]))
        cand = new_rows.sort_values("opp", ascending=False)
        for r in cand.itertuples():
            if n_new >= MAX_NEW_PER_RUN or out_of_time():
                break
            side = "CALL" if int(r.dir) == 1 else "PUT"
            if (r.ticker, side) in done_today:
                continue
            exps = ch.expiries(r.ticker)
            base = dict(ticker=r.ticker, side=side, signal_end=str(r.end), variants=str(getattr(r, "variants", "")))
            got = False
            for prof in PROFILES:
                e, d = pick_expiry(exps, today, prof)
                if e and add("entry", base, prof, e, d, None, float(r.close)):
                    got = True
            if got:
                done_today.add((r.ticker, side))
                n_new += 1

    # 2) re-quote the same contracts: +1h (today's signals) and next day (yesterday's signals)
    if len(allq):
        ent = allq[allq["stage"] == "entry"]
        have = {(s, tuple(r)) for s, r in zip(allq["stage"], allq[KEY].astype(str).values)}
        minutes_now = now.hour * 60 + now.minute
        for r in ent.itertuples():
            if n_re >= MAX_REQUOTE_PER_RUN or out_of_time():
                break
            k = tuple(str(getattr(r, c)) for c in KEY)
            try:
                age_min = (now - pd.Timestamp(r.signal_end)).total_seconds() / 60
            except Exception:
                continue
            stage = None
            if str(r.date) == str(today) and age_min >= PLUS1H_MIN and ("plus1h", k) not in have:
                stage = "plus1h"
            elif str(r.date) < str(today) and minutes_now >= NEXTDAY_FROM_MIN and ("nextday", k) not in have and \
                    (today - dt.date.fromisoformat(str(r.date))).days <= 4:
                stage = "nextday"
            if stage is None or dt.date.fromisoformat(str(r.expiry)) < today:
                continue
            base = dict(ticker=r.ticker, side=r.side, signal_end=str(r.signal_end), variants=str(getattr(r, "variants", "")))
            if add(stage, base, r.profile, str(r.expiry), (dt.date.fromisoformat(str(r.expiry)) - today).days, float(r.strike), float(r.spot)):
                n_re += 1
                have.add((stage, k))
    _append(out_today, today)
    print(f"quotes: {n_new} new signals, {n_re} re-quotes, {len(out_today)} rows in {time.time() - t0:.0f}s")


# ---------------- summary ----------------
def summary(write=False):
    q = _read_all()
    if q.empty:
        print("no quotes logged yet (data/quotes is empty)")
        return None
    q["spread_pct"] = pd.to_numeric(q["spread_pct"], errors="coerce")
    ent = q[q["stage"] == "entry"]
    rows = []
    for prof, g in ent.groupby("profile"):
        s = g["spread_pct"].dropna()
        rows.append(dict(what=f"entry spread % of mid, profile {prof}", n=len(g), median=s.median(), mean=s.mean(), p75=s.quantile(.75), p90=s.quantile(.9),
                         share_over_10=(s > 10).mean() * 100, share_no_bid=((g["bid"] <= 0) | g["bid"].isna()).mean() * 100))
    key = KEY
    a = ent.drop_duplicates(key).set_index(key)
    for stage in ["plus1h", "nextday"]:
        later = q[q["stage"] == stage].drop_duplicates(key).set_index(key)
        j = a.join(later, how="inner", rsuffix="_l")
        j = j[(j["ask"] > 0) & (j["bid_l"] > 0)]
        if len(j):
            ret = (j["bid_l"] / j["ask"] - 1) * 100
            gross = (j["mid_l"] / j["mid"] - 1) * 100
            for prof, g in ret.groupby(level="profile"):
                rows.append(dict(what=f"real round trip (buy ask, sell later bid) {stage}, profile {prof}", n=len(g), median=g.median(), mean=g.mean(),
                                 p75=g.quantile(.75), p90=g.quantile(.9), share_over_10=np.nan, share_no_bid=np.nan))
            for prof, g in gross.groupby(level="profile"):
                rows.append(dict(what=f"mid-to-mid move {stage}, profile {prof} (what a spread-free test would see)", n=len(g), median=g.median(),
                                 mean=g.mean(), p75=g.quantile(.75), p90=g.quantile(.9), share_over_10=np.nan, share_no_bid=np.nan))
    s = pd.DataFrame(rows).round(2)
    pd.set_option("display.width", 220)
    pd.set_option("display.max_colwidth", 90)
    print("model assumption in plan.py: 5% spread (2.5 points each way)\n")
    if "source" in q.columns:
        print("quotes by source:", q["source"].fillna("yahoo").value_counts().to_dict(), "| median quote age (minutes, Schwab only):", q["quote_age_min"].median(), "\n")
    print(s.to_string(index=False))
    if write:
        REPORTS.mkdir(parents=True, exist_ok=True)
        s.to_csv(REPORTS / "spreads.csv", index=False)
    return s


if __name__ == "__main__":
    summary()
