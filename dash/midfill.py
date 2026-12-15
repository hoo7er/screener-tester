"""What-if study (read-only, changes nothing): would a BUY limit left at the mid price for 20 minutes have filled, and what would those trades have returned?
For every P0f paper trade: limit = mid of the bid/ask at entry, rounded down to a tick. The order counts as FILLED when a later 5-minute quote (within 20 minutes of entry, and before the trader's own exit)
shows an ask at or below the limit. A filled trade's result = trader exit price / limit - 1 (the exit price is the trader's own). Unfilled orders are no trade.
Usage: python3 midfill.py <paper_dir> [first_day]"""
import glob, math, os, sys
import pandas as pd

def tick(p): return 0.05 if p >= 3 else 0.01
def floor_tick(p):
    t = tick(p); return round(max(math.floor(p / t + 1e-9) * t, 0.01), 2)
def hm(s): s = str(s); return int(s[0:2]) * 60 + int(s[3:5])

def run(paper_dir, first="2026-12-07", wait=20, variant="P0f"):
    t = pd.read_csv(os.path.join(paper_dir, "trades.csv"))
    t = t[(t.day >= first) & t.variant.astype(str).str.startswith(variant + " ") & t.exit_px.notna() & t.bid.notna() & t.ask.notna()]
    t = t[~t.exit_reason.astype(str).str.contains("overnight", case=False)].drop_duplicates(["day", "symbol", "entry_pt"])
    rows = []
    for _, r in t.iterrows():
        f = os.path.join(paper_dir, f"quotes_{r.day}.csv")
        if not os.path.exists(f): continue
        q = pd.read_csv(f); q = q[q.symbol.astype(str).str.replace(" ", "") == str(r.symbol).replace(" ", "")]
        e0 = hm(str(r.entry_pt).split()[1]); x0 = hm(str(r.exit_pt).split()[1])
        mid = (r.bid + r.ask) / 2; lim = floor_tick(min(mid, r.entry_px))
        fill = None
        for _, z in q.iterrows():
            m = hm(z.pt)
            if m <= e0 or m > e0 + wait or m >= x0: continue
            if z.ask <= lim: fill = (m - e0); break
        base = (r.exit_px / r.entry_px - 1) * 100
        rows.append(dict(day=r.day, symbol=str(r.symbol).strip(), spread=r.spread_pct, base=base, instant_mid=(r.exit_px / lim - 1) * 100, filled=fill is not None, wait=fill, mid=(r.exit_px / lim - 1) * 100 if fill is not None else None))
    return pd.DataFrame(rows)

if __name__ == "__main__":
    d = run(sys.argv[1], *(sys.argv[2:3]))
    f = d[d.filled]
    print(f"{len(d)} P0f trades with quotes; mid order filled on {len(f)} ({len(f) / len(d) * 100:.0f} %)")
    print(f"average result, all trades at the old entry price      : {d.base.mean():+.2f} %  (win rate {(d.base > 0).mean() * 100:.0f} %)")
    print(f"average result if every trade filled at the mid (ideal): {d.instant_mid.mean():+.2f} %")
    print(f"mid order, only the trades that filled                 : {f.mid.mean():+.2f} %  (win rate {(f.mid > 0).mean() * 100:.0f} %)")
    print(f"same trades at the old entry price                     : {f.base.mean():+.2f} %")
    u = d[~d.filled]
    print(f"trades the mid order MISSED ({len(u)}): average result at the old price {u.base.mean():+.2f} %  (win rate {(u.base > 0).mean() * 100:.0f} %)")
    print(f"average dollars per trade are not computed; each row counts equally")
