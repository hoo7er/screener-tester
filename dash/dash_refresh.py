"""Rebuild the Screener Lab dashboard CSVs from a clone of hoo7er/screener-tester.
Usage: python3 dash_refresh.py <repo_dir> <out_dir>
Writes scoreboard, confirm5, plan2, ledger, health CSVs. (research and parameters are hand-written; not touched.)"""
import sys, glob, os, json
import pandas as pd

repo, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
D = os.path.join(repo, "data")

# scoreboard: forward rows of data/summary.csv. era "all" = every forward day; era "schwab" = days from the first real-time Schwab day on (kind forward_schwab)
s = pd.read_csv(f"{D}/summary.csv")
s = s[s.kind.isin(["forward", "forward_schwab"])].copy()
s["era"] = s.kind.map({"forward": "all", "forward_schwab": "schwab"})
sb = s[["era","variant","group","profile","n","days","win_pct","be_win","avg_ret","vs_control","p_luck","verdict"]].copy()
for c in ["win_pct","be_win","avg_ret","vs_control","p_luck"]:
    sb[c] = sb[c].round(3)
sb.to_csv(f"{out}/scoreboard.csv", index=False)

# 5-minute confirmation
c = pd.read_csv(f"{D}/confirm5_summary.csv")
c = c[c.kind.isin(["forward", "forward_schwab"]) & (c.variant == "ALL signals (unique)")].copy()
c["era"] = c.kind.map({"forward": "all", "forward_schwab": "schwab"})
cols = ["era","plan","profile","level","days","signals","confirm_rate","n_immediate","avg_immediate","n_confirm","avg_confirm","n_not_confirmed","avg_not_confirmed","confirm_minus_not","p_luck","verdict"]
c = c[cols].copy()
for k in ["confirm_rate","avg_immediate","avg_confirm","avg_not_confirmed","confirm_minus_not"]:
    c[k] = c[k].round(3)
c.to_csv(f"{out}/confirm5.csv", index=False)

# plan v2: pooled rows only
p = pd.read_csv(f"{D}/plan2_summary.csv")
p = p[p.variant == "ALL signals (unique)"]
p.to_csv(f"{out}/plan2.csv", index=False)

# ledger: every forward trade, Pacific times
meta = json.load(open(f"{D}/meta.json"))
start = meta["forward_start"]
rows = []
for f in sorted(glob.glob(f"{D}/trades/*.csv")):
    t = pd.read_csv(f)
    t = t[(t.kind == "forward") & (t.date >= start)]
    rows.append(t)
t = pd.concat(rows, ignore_index=True)
t["signal_pt"] = pd.to_datetime(t.decision_end, utc=True).dt.tz_convert("America/Los_Angeles").dt.strftime("%H:%M")
ex = pd.to_datetime(t.exit_time, utc=True).dt.tz_convert("America/Los_Angeles")
t["exit_pt"] = ex.dt.strftime("%m-%d %H:%M")
t["stock_ret_pct"] = t.ret_pct.round(3)
t = t.sort_values(["date","signal_pt"], ascending=False, kind="stable")
for k in ["entry","exit"]:
    t[k] = t[k].round(2)
led = t[["date","signal_pt","variant","group","ticker","side","entry","exit_pt","exit","reason","stock_ret_pct","bars_held"]].rename(columns={"group":"tester_group"})
led.to_csv(f"{out}/ledger.csv", index=False)

# health: per day trades, live rows, quote counts by source
h = []
for d, g in t.groupby("date"):
    lf = f"{D}/live/{d}.csv"
    live = len(pd.read_csv(lf)) if os.path.exists(lf) else 0
    qf = f"{D}/quotes/{d}.csv"
    qs = qy = 0
    if os.path.exists(qf):
        q = pd.read_csv(qf)
        src = q["source"].fillna("").str.lower() if "source" in q else pd.Series([""] * len(q))
        qs = int((src == "schwab").sum()); qy = len(q) - qs
    h.append({"date": d, "forward_trades": len(g), "live_rows": live, "quotes_schwab": qs, "quotes_yahoo": qy})
hd = pd.DataFrame(h)
sf = f"{D}/sources.csv"
share = {}
if os.path.exists(sf):
    so = pd.read_csv(sf)
    so = so[(so.interval == "15m") & (so.stage.isin(["settle", "live"]))].copy()
    so["date"] = so.logged_at.str[:10]
    share = (so.groupby("date").apply(lambda g: round(100 * g.schwab.sum() / max(g.tickers.sum(), 1), 1), include_groups=False)).to_dict()
hd["bars_schwab_pct"] = hd.date.map(share)
hd["schwab_start"] = meta.get("schwab_start", "")
hd["refreshed_pt"] = pd.Timestamp.now(tz="America/Los_Angeles").strftime("%b %-d, %-I:%M %p PT")
hd.to_csv(f"{out}/health.csv", index=False)
print({k: len(pd.read_csv(f"{out}/{k}.csv")) for k in ["scoreboard","confirm5","plan2","ledger","health"]})
