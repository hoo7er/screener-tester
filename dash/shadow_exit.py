"""Shadow exit study (read-only; changes no trade, order or rule): lay a different exit rule over the paper trader's P0f entries and see what it would have returned.
The trader's own exits (VWAP stop, -40 %, +15 % lock, 12:45 flat) still apply, so a shadow rule can only sell EARLIER than P0f, never later.
Rule "ladder": the profit target falls with the hours since entry. targets = (hour 1, hour 2, hour 3, hour 4 and later) in % of the entry price; 0 means any profit.
  mode "now"   : sell at the bid at the first 5-minute check at or above the current target (so a jump to +14 % sells at +14 %, not at +8 %).
  mode "ride"  : once the bid is at or above the target, keep holding while it keeps rising; sell at the first check where the bid is below the previous check's bid (or at the +15 % lock).
Usage: python3 shadow_exit.py <paper_dir> [first_day]"""
import os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from midfill import hm

def paths(paper_dir, first="2026-12-07", variant="P0f"):
    t = pd.read_csv(os.path.join(paper_dir, "trades.csv"))
    t = t[(t.day >= first) & t.variant.astype(str).str.startswith(variant + " ") & t.exit_px.notna() & t.bid.notna()]
    t = t[~t.exit_reason.astype(str).str.contains("overnight", case=False)].drop_duplicates(["day", "symbol", "entry_pt"])
    out = []
    for _, r in t.iterrows():
        f = os.path.join(paper_dir, f"quotes_{r.day}.csv")
        if not os.path.exists(f): continue
        q = pd.read_csv(f); q = q[q.symbol.astype(str).str.replace(" ", "") == str(r.symbol).replace(" ", "")]
        q = q.assign(m=q.pt.map(hm)).sort_values("m")
        e0, x0 = hm(str(r.entry_pt).split()[1]), hm(str(r.exit_pt).split()[1])
        out.append((r, q[(q.m > e0) & (q.m < x0)], e0))
    return out

def run(P, targets=(15, 8, 5, 0), mode="now", lock=15.0):
    res = []
    for r, q, e0 in P:
        E = r.entry_px; ret = (r.exit_px / E - 1) * 100; why = "P0f"
        prev = None; armed = False
        for _, w in q.iterrows():
            g = (w.bid / E - 1) * 100; h = min(int((w.m - e0) // 60), 3); T = targets[h]
            if mode == "now":
                if g >= T and (T > 0 or g > 0): ret, why = g, f"hour {h + 1} target"; break
            else:
                if g >= lock: ret, why = g, "lock"; break
                if armed and prev is not None and w.bid < prev: ret, why = g, "ride ended"; break
                if g >= T and (T > 0 or g > 0): armed = True
            prev = w.bid
        res.append((ret, (r.exit_px / E - 1) * 100, why))
    return pd.DataFrame(res, columns=["new", "old", "why"])

if __name__ == "__main__":
    P = paths(sys.argv[1], *(sys.argv[2:3]))
    for name, tg, mode in [("old rule (15 % lock only)", (15, 15, 15, 15), "now"), ("ladder 15/8/5/any, sell at the bid when reached", (15, 8, 5, 0), "now"),
                           ("ladder 15/8/5/any, ride while rising", (15, 8, 5, 0), "ride"), ("literal 7.5/8/5/any, sell at the bid", (7.5, 8, 5, 0), "now"),
                           ("literal 7.5/8/5/any, ride while rising", (7.5, 8, 5, 0), "ride")]:
        d = run(P, tg, mode)
        print(f"{name:<52} n={len(d)} avg {d.new.mean():+.2f} %  win {100 * (d.new > 0).mean():.0f} %  worst {d.new.min():+.1f} %  early sells {(d.why != 'P0f').sum()}")
