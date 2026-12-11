"""Daily profit / loss stop replay on the paper trader's REAL option trades (read-only, changes nothing).
Question: if we had stopped for the day once the day's total result reached +X (or -X), would the average result per day have improved?
Usage: python3 -I daily_stop_replay.py <paper_dir (paper-data:paper)> <out_dir> [variant id, default P0f]
Rules (kept simple):
  * One rule-set id is replayed (default P0f = the main strategy's twin that scans every 5 minutes: it trades every day, 8-20 contracts; P0 itself trades on only ~2 of 5 days). One contract = one unit; a contract's result = % return from entry_px.
  * Day total = sum of the contracts' % results; open contracts are valued at their latest quoted BID (the trader sells at the bid), closed ones at their real exit.
  * Rule: the first quote time at which the day total >= +X (profit stop) or <= -X (loss stop), every open contract is sold at its bid at that time and
    contracts that would have been bought later that day are skipped. Quotes come from paper/quotes_<day>.csv (06:35-13:00 PT).
  * Targets X in summed-% units: +25 +50 +100 +150 +250 profit, -50 -100 -150 loss.
  * Verdict needs MIN_DAYS trading days with closed P0 trades; before that the report says "too early".
Writes daily_stop.json {rows, meta} and prints a summary."""
import sys, os, json, glob
import numpy as np, pandas as pd

PD, OUT = sys.argv[1], sys.argv[2]
VID = sys.argv[3] if len(sys.argv) > 3 else "P0f"
MIN_DAYS = 30
PROFIT = [25, 50, 100, 150, 250]
LOSS = [50, 100, 150]
os.makedirs(OUT, exist_ok=True)
tr = pd.read_csv(f"{PD}/trades.csv")
tr = tr[tr.ret_pct.notna()].copy()
tr["v"] = tr.variant.astype(str).str.split().str[0]
p0 = tr[tr.v == VID].copy()
p0["t_in"] = p0.entry_pt.astype(str).str.extract(r"(\d\d:\d\d)")[0]
p0["t_out"] = p0.exit_pt.astype(str).str.extract(r"(\d\d:\d\d)")[0]
p0["d_out"] = p0.exit_pt.astype(str).str[:10]
p0 = p0[p0.d_out == p0.day]                      # same-day trades only
days = sorted(p0.day.unique())

def quotes(day):
    f = f"{PD}/quotes_{day}.csv"
    if not os.path.exists(f):
        return None
    q = pd.read_csv(f)
    q["pt"] = q.pt.astype(str).str[:5]
    return q

def day_result(g, q, tgt=None, loss=None):
    """returns (day total %, contracts bought, stopped?)"""
    if q is None:
        return None
    times = sorted(set(q.pt))
    bid = {}                                      # (symbol) -> list of (time, bid)
    for r in q.itertuples():
        if r.bid == r.bid and r.bid > 0:
            bid.setdefault(r.symbol, []).append((r.pt, float(r.bid)))
    def last_bid(sym, t):
        best = None
        for tt, b in bid.get(sym, []):
            if tt <= t:
                best = b
            else:
                break
        return best
    g = g.sort_values("t_in")
    stopped_at = None
    bought = 0
    total = 0.0
    realized = 0.0
    for t in times:
        open_val = 0.0
        for r in g.itertuples():
            if r.t_in > t:
                continue
            if r.t_out <= t:
                continue
            b = last_bid(r.symbol, t)
            if b is not None:
                open_val += 100 * (b / r.entry_px - 1)
        done = sum(float(r.ret_pct) for r in g.itertuples() if r.t_out <= t and r.t_in <= t)
        total = done + open_val
        if (tgt is not None and total >= tgt) or (loss is not None and total <= -loss):
            stopped_at = t
            break
    if stopped_at is None:
        return float(g.ret_pct.sum()), len(g), False
    kept = g[g.t_in <= stopped_at]
    return float(total), len(kept), True

base, Q, G = {}, {}, {}
for d in days:
    q = quotes(d)
    if q is None:
        continue
    G[d], Q[d] = p0[p0.day == d], q
    base[d] = float(G[d].ret_pct.sum())
n_days = len(base)
b = np.array(list(base.values()))
rows = [dict(rule="no stop", days=n_days, contracts=int(sum(len(G[d]) for d in base)), avg_per_day=round(float(b.mean()), 2) if n_days else None,
             day_sd=round(float(b.std(ddof=1)), 2) if n_days > 1 else None, worst_day=round(float(b.min()), 1) if n_days else None,
             best_day=round(float(b.max()), 1) if n_days else None, days_stopped=0, diff_per_day=0.0, t=None, enough=bool(n_days >= MIN_DAYS))]
for kind, vals in (("profit", PROFIT), ("loss", LOSS)):
    for v in vals:
        res = [day_result(G[d], Q[d], tgt=v if kind == "profit" else None, loss=v if kind == "loss" else None) for d in base]
        x = np.array([r[0] for r in res]); diff = x - b
        t = float(diff.mean() / (diff.std(ddof=1) / np.sqrt(len(diff)))) if len(diff) >= 10 and diff.std(ddof=1) > 1e-9 else None
        rows.append(dict(rule=f"{kind} stop {'+' if kind == 'profit' else '-'}{v}", days=n_days, contracts=int(sum(r[1] for r in res)),
                         avg_per_day=round(float(x.mean()), 2) if n_days else None, day_sd=round(float(x.std(ddof=1)), 2) if n_days > 1 else None,
                         worst_day=round(float(x.min()), 1) if n_days else None, best_day=round(float(x.max()), 1) if n_days else None,
                         days_stopped=int(sum(r[2] for r in res)), diff_per_day=round(float(diff.mean()), 2) if n_days else None,
                         t=round(t, 2) if t is not None else None, enough=bool(n_days >= MIN_DAYS)))
code = open(__file__, encoding="utf-8").read()
meta = [dict(label="daily_stop_replay.py", value=code, type="code", lang="python"),
        dict(label="Measure", value="Rule set " + VID + ", one unit per contract, % result summed per day; open contracts valued at the latest quoted bid. Replay only: no trade is changed.")]
json.dump(dict(rows=rows, meta=meta), open(f"{OUT}/daily_stop.json", "w", encoding="utf-8"), ensure_ascii=False)
print(pd.DataFrame(rows).drop(columns=["enough"]).to_string(index=False))
print(f"\nrule set {VID}: trading days with closed trades and quotes: {n_days} of the {MIN_DAYS} needed" + ("  -> TOO EARLY, no conclusion" if n_days < MIN_DAYS else "  -> enough to read"))
