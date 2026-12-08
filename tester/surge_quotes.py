"""Volume-surge option quote logger: do options already price in a flat-price volume surge, and what does a call + put really cost at that moment?

Why: the research (Directional notebook, Cells 13-17) found that a volume surge while the price is flat is followed by a bigger move, but not which way.
Buying one call AND one put only pays if the options do NOT already charge for that bigger move. The replay can only see last-trade prints, so this logs REAL bid/ask
and implied volatility, on the surge moments AND on ordinary flat moments of the same names, so the two can be compared.

What it does (no API keys: Yahoo option chains through yfinance, like quotes.py):
  surge      the newest finished 15-minute bar of a liquid name has volume >= 3x its median for that time of day AND a price move <= 0.5 of its normal 15-minute move
             (the 15-minute version of the 5-minute 'flat surge' of Cells 13-16), entry window 9:45-13:00 ET, Monday-Thursday: the at-the-money CALL and PUT of the
             NEAREST Friday expiry (1-4 days, 'NEAR') and of the Friday after that (8-11 days, 'NEXT'): bid, ask, mid, spread, last, volume, open interest, implied volatility
  control    the same quotes for up to 2 ordinary moments per run (volume < 1.5x normal and flat) of the same liquid names, one per name per day
  plus1h     the SAME contracts about an hour later (>= 60 minutes after the signal bar), to see how the option and the stock moved
From these: the real spread, the implied volatility of surges against ordinary moments, and the real cost and result of holding a call + put for an hour.

Limits (read before trusting it): Yahoo option quotes are delayed (about 15 minutes) and can be stale; the quote is taken when the live job sees the bar, not at the fill moment;
the surge here uses raw 15-minute bars of this universe (the research used market-neutral 5-minute bars of 49 names), so the events are similar, not identical.
A failed or slow Yahoo call is skipped; nothing here can stop the live job.

CLI:  python -m tester.surge_quotes summary
"""
import datetime as dt
import time
from pathlib import Path

import numpy as np
import pandas as pd

from .quotes import Chains, quote_row

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "data" / "surge_quotes"
REPORTS = ROOT / "reports"
N_LIQ = 20                    # the most liquid names of the universe (median dollar volume)
LOOKBACK_DAYS, MIN_DAYS = 40, 15
SURGE_X, CTRL_X, FLAT_Z = 3.0, 1.5, 0.5
ENTRY_FROM, ENTRY_TO = 9 * 60 + 45, 13 * 60            # ET minutes of the bar END
BAR_MIN = 15
MAX_SURGE_PER_RUN, MAX_CTRL_PER_RUN, MAX_REQUOTE_PER_RUN = 8, 2, 24
MAX_SURGE_PER_NAME_DAY = 2
TIME_BUDGET_S = 120
PLUS1H_MIN = 60
CONTRACTS = {"NEAR": (1, 4), "NEXT": (8, 11)}
COLS = ["logged_at", "stage", "kind", "date", "ticker", "side", "contract", "signal_end", "vol_ratio", "spot", "expiry", "dte", "strike", "bid", "ask", "mid",
        "spread_pct", "last", "volume", "open_interest", "iv", "last_trade_age_min"]
KEY = ["ticker", "side", "contract", "signal_end"]


# ---------------- pure helpers (unit-tested) ----------------
def pick_expiry(expiries, today, contract):
    """The listed expiry in the contract's day range that is closest to its lower end (NEAR: the soonest, NEXT: the first one 8+ days out)."""
    lo, hi = CONTRACTS[contract]
    best = None
    for e in expiries or []:
        try:
            d = (dt.date.fromisoformat(str(e)) - today).days
        except ValueError:
            continue
        if lo <= d <= hi and (best is None or d < best[1]):
            best = (str(e), d)
    return best if best else (None, None)


def liquid_names(bars, n=N_LIQ):
    """The n names with the highest median daily dollar volume over the stored bars."""
    score = {}
    for t, d in bars.items():
        if len(d) < 50:
            continue
        dv = (d["Close"] * d["Volume"]).groupby(d.index.normalize()).sum()
        score[t] = float(dv.tail(LOOKBACK_DAYS).median())
    return [t for t, _ in sorted(score.items(), key=lambda kv: -kv[1])[:n]]


def bar_reading(d, now):
    """The newest FINISHED 15-minute bar of today for one name: (bar_start, bar_end, volume_ratio, flat_z) or None.
    volume_ratio = its volume / the median volume of the same clock-time bar over the previous LOOKBACK_DAYS days; flat_z = |close/open - 1| / the stdev of 15-minute returns on previous days."""
    if d is None or not len(d):
        return None
    today = now.normalize()
    td = d[d.index.normalize() == today]
    if not len(td):
        return None
    ends = td.index + pd.Timedelta(minutes=BAR_MIN)
    done = td[ends <= now]
    if not len(done):
        return None
    start = done.index[-1]
    end = start + pd.Timedelta(minutes=BAR_MIN)
    if (now - end).total_seconds() / 60 > 25:                            # stale: the newest finished bar is too old to be 'now'
        return None
    prev = d[d.index.normalize() < today]
    days = prev.index.normalize().unique()[-LOOKBACK_DAYS:]
    prev = prev[prev.index.normalize().isin(days)]
    same = prev[(prev.index.hour == start.hour) & (prev.index.minute == start.minute)]
    if len(same) < MIN_DAYS or same["Volume"].median() <= 0:
        return None
    ret = (prev["Close"] / prev["Open"] - 1).dropna()
    sd = float(ret.std())
    if not sd > 0:
        return None
    row = done.iloc[-1]
    return start, end, float(row["Volume"] / same["Volume"].median()), float(abs(row["Close"] / row["Open"] - 1) / sd), float(row["Close"])


def classify(vol_ratio, flat_z):
    if flat_z <= FLAT_Z and vol_ratio >= SURGE_X:
        return "surge"
    if flat_z <= FLAT_Z and vol_ratio < CTRL_X:
        return "control"
    return None


def in_window(end):
    m = end.hour * 60 + end.minute
    return end.weekday() <= 3 and ENTRY_FROM <= m <= ENTRY_TO


# ---------------- storage ----------------
def _read_all():
    files = sorted(DIR.glob("*.csv"))
    if not files:
        return pd.DataFrame(columns=COLS)
    return pd.concat([pd.read_csv(f) for f in files], ignore_index=True)


def _append(rows, day):
    if not rows:
        return
    DIR.mkdir(parents=True, exist_ok=True)
    f = DIR / f"{day}.csv"
    pd.DataFrame(rows).reindex(columns=COLS).to_csv(f, mode="a", header=not f.exists(), index=False)


# ---------------- the live-job hook ----------------
def run(now, bars):
    """Call from the live job. `now` = New York timestamp, `bars` = {ticker: 15-minute bar frame}. Never raises."""
    try:
        _run(now, bars)
    except Exception as e:
        print("surge_quotes: skipped (", type(e).__name__, str(e)[:100], ")")


def _run(now, bars, chains=None, now_utc=None):
    t0 = time.time()
    now_utc = now_utc if now_utc is not None else pd.Timestamp.now(tz="UTC")
    today = now.date()
    allq = _read_all()
    ch = chains if chains is not None else Chains()
    out, n_new, n_ctl, n_re = [], 0, 0, 0
    out_of_time = lambda: time.time() - t0 > TIME_BUDGET_S

    def add(stage, kind, base, contract, expiry, dte, strike, spot):
        df = ch.frame(base["ticker"], expiry, base["side"])
        q = quote_row(df, spot, strike, now_utc)
        if q is None:
            return False
        out.append(dict(logged_at=str(now), stage=stage, kind=kind, date=str(today), ticker=base["ticker"], side=base["side"], contract=contract, signal_end=base["signal_end"],
                        vol_ratio=base["vol_ratio"], spot=round(float(spot), 4), expiry=expiry, dte=dte, **q))
        return True

    # 1) new surge / control moments among the liquid names
    if in_window(now):
        names = liquid_names(bars)
        cur = allq[(allq["stage"] == "entry") & (allq["date"].astype(str) == str(today))] if len(allq) else allq
        n_name_day = cur[cur["kind"] == "surge"].groupby("ticker")["signal_end"].nunique().to_dict() if len(cur) else {}
        ctl_done = set(cur[cur["kind"] == "control"]["ticker"]) if len(cur) else set()
        seen = set(zip(cur["ticker"], cur["signal_end"].astype(str))) if len(cur) else set()
        cand = []
        for t in names:
            rd = bar_reading(bars.get(t), now)
            if rd is None:
                continue
            start, end, vr, fz, close = rd
            kind = classify(vr, fz)
            if kind is None or not in_window(end) or (t, str(end)) in seen:
                continue
            cand.append((vr if kind == "surge" else 0.0, t, kind, end, vr, close))
        cand.sort(key=lambda x: -x[0])
        for _, t, kind, end, vr, close in cand:
            if out_of_time():
                break
            if kind == "surge" and (n_new >= MAX_SURGE_PER_RUN or n_name_day.get(t, 0) >= MAX_SURGE_PER_NAME_DAY):
                continue
            if kind == "control" and (n_ctl >= MAX_CTRL_PER_RUN or t in ctl_done):
                continue
            exps = ch.expiries(t)
            got = False
            for contract in CONTRACTS:
                e, dte = pick_expiry(exps, today, contract)
                if not e:
                    continue
                for side in ("CALL", "PUT"):
                    base = dict(ticker=t, side=side, signal_end=str(end), vol_ratio=round(vr, 2))
                    got |= add("entry", kind, base, contract, e, dte, None, close)
            if got:
                if kind == "surge":
                    n_new += 1
                    n_name_day[t] = n_name_day.get(t, 0) + 1
                else:
                    n_ctl += 1
                    ctl_done.add(t)

    # 2) the same contracts about an hour later
    if len(allq):
        ent = allq[allq["stage"] == "entry"]
        have = {tuple(r) for r in allq[allq["stage"] == "plus1h"][KEY].astype(str).values}
        for r in ent.itertuples():
            if n_re >= MAX_REQUOTE_PER_RUN or out_of_time():
                break
            k = tuple(str(getattr(r, c)) for c in KEY)
            try:
                age = (now - pd.Timestamp(r.signal_end)).total_seconds() / 60
            except Exception:
                continue
            if str(r.date) != str(today) or age < PLUS1H_MIN or k in have or dt.date.fromisoformat(str(r.expiry)) < today:
                continue
            spot_now = None
            d = bars.get(r.ticker)
            if d is not None and len(d):
                spot_now = float(d["Close"].iloc[-1])
            base = dict(ticker=r.ticker, side=r.side, signal_end=str(r.signal_end), vol_ratio=r.vol_ratio)
            if add("plus1h", r.kind, base, r.contract, str(r.expiry), (dt.date.fromisoformat(str(r.expiry)) - today).days, float(r.strike), spot_now if spot_now else float(r.spot)):
                n_re += 1
                have.add(k)
    _append(out, today)
    print(f"surge_quotes: {n_new} surges, {n_ctl} controls, {n_re} re-quotes, {len(out)} rows in {time.time() - t0:.0f}s")
    return out


# ---------------- summary ----------------
def summary(write=False):
    q = _read_all()
    if q.empty:
        print("no surge quotes logged yet (data/surge_quotes is empty)")
        return None
    for c in ["spread_pct", "mid", "iv", "spot", "bid", "ask", "vol_ratio"]:
        q[c] = pd.to_numeric(q[c], errors="coerce")
    ent, pl = q[q["stage"] == "entry"], q[q["stage"] == "plus1h"]
    rows = []
    for (kind, contract), g in ent.groupby(["kind", "contract"]):
        has_bid = g["bid"] > 0
        rows.append(dict(kind=kind, contract=contract, quotes=len(g), moments=g[["ticker", "signal_end"]].drop_duplicates().shape[0], median_spread_pct=g["spread_pct"].median(),
                         share_spread_le_6=100 * (g["spread_pct"] <= 6).mean(), share_no_bid=100 * (~has_bid).mean(), median_iv=g["iv"].median(), median_dte=g["dte"].median()))
    A = pd.DataFrame(rows)
    # pair (call + put) cost at entry as % of spot, and what the pair did over the hour (buy at the ask, sell at the later bid)
    e = ent.pivot_table(index=["kind", "contract", "ticker", "signal_end"], columns="side", values=["ask", "mid", "iv"], aggfunc="first")
    prow = []
    if not e.empty and ("ask", "CALL") in e.columns and ("ask", "PUT") in e.columns:
        spot = ent.drop_duplicates(["ticker", "signal_end"]).set_index(["ticker", "signal_end"])["spot"]
        e = e.reset_index()
        e["spot"] = [spot.get((t, s), np.nan) for t, s in zip(e["ticker"], e["signal_end"])]
        e["pair_mid_pct"] = (e[("mid", "CALL")] + e[("mid", "PUT")]) / e["spot"] * 100
        e["pair_ask"] = e[("ask", "CALL")] + e[("ask", "PUT")]
        e["iv_avg"] = (e[("iv", "CALL")] + e[("iv", "PUT")]) / 2
        b = pl.pivot_table(index=["kind", "contract", "ticker", "signal_end"], columns="side", values=["bid", "spot"], aggfunc="first")
        if not b.empty and ("bid", "CALL") in b.columns and ("bid", "PUT") in b.columns:
            b = b.reset_index()
            b["pair_bid_later"] = b[("bid", "CALL")] + b[("bid", "PUT")]
            b["spot_later"] = b[("spot", "CALL")]
            e.columns = ["_".join([c for c in col if c]) if isinstance(col, tuple) else col for col in e.columns]
            b.columns = ["_".join([c for c in col if c]) if isinstance(col, tuple) else col for col in b.columns]
            j = e.merge(b[["kind", "contract", "ticker", "signal_end", "pair_bid_later", "spot_later"]], on=["kind", "contract", "ticker", "signal_end"], how="left")
            j["round_trip_pct"] = (j["pair_bid_later"] / j["pair_ask"] - 1) * 100
            j["stock_move_pct"] = (j["spot_later"] / j["spot"] - 1).abs() * 100
        else:
            e.columns = ["_".join([c for c in col if c]) if isinstance(col, tuple) else col for col in e.columns]
            j = e.assign(round_trip_pct=np.nan, stock_move_pct=np.nan)
        for (kind, contract), g in j.groupby(["kind", "contract"]):
            prow.append(dict(kind=kind, contract=contract, pairs=len(g), median_pair_mid_pct_of_stock=g["pair_mid_pct"].median(), median_iv_avg=g["iv_avg"].median(),
                             pairs_with_hour_later=int(g["round_trip_pct"].notna().sum()), mean_round_trip_pct=g["round_trip_pct"].mean(), median_round_trip_pct=g["round_trip_pct"].median(),
                             mean_stock_move_1h_pct=g["stock_move_pct"].mean()))
    B = pd.DataFrame(prow)
    print("=== SURGE QUOTES: real spreads and implied volatility, surge vs ordinary flat moments (entry quotes) ===")
    print(A.round(2).to_string(index=False))
    print("\n=== CALL + PUT PAIR: cost at entry, and the REAL round trip (buy both at the ask, sell both at the bid about an hour later) ===")
    print(B.round(2).to_string(index=False) if len(B) else "(no pairs with both a call and a put yet)")
    print("\nHOW TO READ: if the surge's implied volatility is higher than the ordinary moments', the options already price it. A round trip that is no better for surges than for ordinary moments means the bigger move does not pay for the two spreads. Needs a few weeks of surges to say anything: look at the number of 'moments'.")
    if write:
        REPORTS.mkdir(parents=True, exist_ok=True)
        A.to_csv(REPORTS / "surge_quotes_entry.csv", index=False)
        B.to_csv(REPORTS / "surge_quotes_pairs.csv", index=False)
    return A, B


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "summary":
        summary(write="--write" in sys.argv)
    else:
        print(__doc__)
