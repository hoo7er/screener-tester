"""Trade autopsy: one row per contract the Alpaca PAPER sender considered on a day, winners and losers alike, built from files in the paper-data `paper/` folder:
  alpaca_state.json, alpaca_exec_<day>.csv (what the sender did and why), minute_<day>.csv (the minute logger: option bid/ask and the stock's VWAP, every minute, also after the exit).
Usage: python3 trade_autopsy.py <paper_dir> <day YYYY-MM-DD> <out_dir>     -> autopsy_<day>.json and a plain-text report on stdout.
Read-only. Every sentence it writes is computed from those files; numbers are option percent moves versus the fill price.
"""
import csv, json, os, re, sys
import pandas as pd
import numpy as np


def norm(s):
    return re.sub(r"\s+", "", str(s))


def r1(x):
    return None if x is None or (isinstance(x, float) and x != x) else round(float(x), 1)


def build(paper_dir, day, out_dir=None):
    sp = os.path.join(paper_dir, "alpaca_state.json")
    state = json.load(open(sp)) if os.path.exists(sp) else {}
    lp = os.path.join(paper_dir, f"alpaca_exec_{day}.csv")
    log = pd.read_csv(lp).fillna("") if os.path.exists(lp) else pd.DataFrame(columns=["time_pt", "occ_symbol", "action", "status", "note", "limit_price"])
    mp = os.path.join(paper_dir, f"minute_{day}.csv")
    mn = pd.read_csv(mp) if os.path.exists(mp) else pd.DataFrame()
    if len(mn):
        mn = mn[mn.entry_day.astype(str) == day].copy()
        mn["occ"] = mn.symbol.map(norm)
        mn["sgn"] = np.where(mn.side == "CALL", 1, -1)
        mn["margin"] = mn.sgn * mn.close_vs_vwap_pct
    spy_open = None
    if len(mn) and mn.spy_last.notna().any():
        spy_open = float(mn.sort_values("ts_pt").spy_last.dropna().iloc[0])
    rows = []
    for key, st in state.items():
        if st.get("day") != day:
            continue
        occ = norm(st["occ"])
        L = log[log.occ_symbol.map(norm) == occ]
        d = mn[mn.occ == occ].sort_values("ts_pt") if len(mn) else pd.DataFrame()
        r = dict(contract=occ, rule_set=st.get("leader"), status=st.get("status"), note=st.get("note", ""))
        buy_row = L[(L.action == "BUY") & (L.status == "sent")]
        sell_row = L[(L.action == "SELL") & (L.status == "sent")]
        r["buy_time"] = str(buy_row.time_pt.iloc[0])[:5] if len(buy_row) else None
        r["exit_time"] = str(sell_row.time_pt.iloc[0])[:5] if len(sell_row) else None
        r["exit_reason"] = str(sell_row.note.iloc[0]).split("|")[0].strip() if len(sell_row) else None
        r["filled_px"], r["sell_fill"], r["live_ret_pct"] = st.get("filled_px"), st.get("sell_fill"), st.get("ret_pct")
        if len(d):
            f = d.iloc[0]
            r["side"] = f.side
            r["spread_pct_at_entry"] = r1((f.opt_ask - f.opt_bid) / ((f.opt_ask + f.opt_bid) / 2) * 100)
            r["vwap_margin_at_entry_pct"] = r1(f.margin) if f.margin == f.margin else None
            r["market_vs_open_pct"] = r1((f.spy_last / spy_open - 1) * 100) if spy_open and f.spy_last == f.spy_last else None
            base = st.get("filled_px") or f.entry_px
            r["entry_ref"] = round(float(base), 4)
            held = d[d.state == "open"]
            after = d[d.state == "closed"]
            ret = lambda bid: (bid / base - 1) * 100
            if len(held):
                r["best_while_open_pct"] = r1(ret(held.opt_bid.max())); r["worst_while_open_pct"] = r1(ret(held.opt_bid.min()))
            if len(after):
                r["best_after_exit_pct"] = r1(ret(after.opt_bid.max())); r["worst_after_exit_pct"] = r1(ret(after.opt_bid.min())); r["last_seen_pct"] = r1(ret(after.opt_bid.iloc[-1]))
            elif len(held):
                r["last_seen_pct"] = r1(ret(held.opt_bid.iloc[-1]))
        # --- timing study (owner, 2026-12-17): could we have waited? how much profit was there before the drop? ---
        if len(d) and st.get("status") in ("done", "held", "sell_sent", "closed_outside"):
            try:
                base = r["entry_ref"]; t0 = str(d.ts_pt.iloc[0])[-5:]
                since = d[d.state.isin(["open", "closed"])]
                if len(since):
                    pk = since.loc[since.opt_bid.idxmax()]
                    r["peak_pct"] = r1((pk.opt_bid / base - 1) * 100); r["peak_time"] = str(pk.ts_pt)[-5:]
                    r["minutes_to_peak"] = int((pd.to_datetime(pk.ts_pt) - pd.to_datetime(since.ts_pt.iloc[0])).total_seconds() // 60)
                    last_bid = since.opt_bid.iloc[-1]
                    r["drop_from_peak_pct"] = r1((last_bid / pk.opt_bid - 1) * 100)
                    win = since[pd.to_datetime(since.ts_pt) <= pd.to_datetime(since.ts_pt.iloc[0]) + pd.Timedelta(minutes=30)]
                    if len(win) and (win.opt_ask > 0).any():
                        r["cheaper_within_30m_pct"] = r1((base / win.opt_ask.min() - 1) * 100)      # > 0: the ask got this much lower than our fill, so waiting would have paid less
                    if "stock_last" in since and since.stock_last.notna().any():
                        lo, hi, cur = since.stock_last.min(), since.stock_last.max(), since.stock_last.iloc[0]
                        r["stock_in_range_at_entry"] = r1((cur - lo) / (hi - lo) * 100) if hi > lo else None   # 100 = at the high of the range seen since entry, a rough "bought the top" marker
            except Exception:
                pass
        # --- plain-language findings (each from the numbers above) ---
        out = []
        lr = r["live_ret_pct"]
        if st.get("status") == "done" and lr is not None:
            r["result"] = "WIN" if lr > 0 else "LOSS"
            if r.get("vwap_margin_at_entry_pct") is not None and r["vwap_margin_at_entry_pct"] < -0.3:
                out.append(f"entered a {r.get('side','').lower()} with the stock {abs(r['vwap_margin_at_entry_pct'])}% on the WRONG side of VWAP, so the VWAP stop was already close")
            sp_ = r.get("spread_pct_at_entry")
            if sp_ is not None and lr < 0 and abs(lr) <= 1.5 * sp_ + 1:
                out.append(f"the loss is about the size of the {sp_}% bid-ask spread: the stock barely moved, we paid to get in and out")
            bw, bx = r.get("best_while_open_pct"), r.get("best_after_exit_pct")
            if bw is not None and lr is not None and lr < 0:
                out.append(f"it never got above {bw:+.1f}% while open" if bw < 3 else f"it was up {bw:+.1f}% at its best before the stop")
            if r.get("worst_after_exit_pct") is not None and lr < 0:
                if r["worst_after_exit_pct"] < lr - 5:
                    out.append(f"the stop SAVED money: after the sale the option fell as low as {r['worst_after_exit_pct']:+.1f}% (we sold at {lr:+.1f}%)")
                elif bx is not None and bx > lr + 8:
                    out.append(f"the stop COST money: after the sale the option got back to {bx:+.1f}% (we sold at {lr:+.1f}%)")
        elif st.get("status") in ("no_buy",):
            r["result"] = "NOT FILLED"
            if r.get("best_while_open_pct") is not None or r.get("best_after_exit_pct") is not None:
                best = max([x for x in (r.get("best_while_open_pct"), r.get("best_after_exit_pct")) if x is not None])
                if best >= 10:
                    out.append(f"MISSED WINNER: the buy limit never filled and the option later reached {best:+.1f}% above the entry price (limit buys at the mid fill when the price is falling, not rising)")
        elif st.get("status") == "skipped":
            r["result"] = "SKIPPED"
            best = max([x for x in (r.get("best_while_open_pct"), r.get("best_after_exit_pct")) if x is not None] or [None]) if (r.get("best_while_open_pct") is not None or r.get("best_after_exit_pct") is not None) else None
            tag = f"skipped ({st.get('note')})"
            if best is not None and best >= 10:
                out.append(f"{tag}: the paper contract reached {best:+.1f}%, so this rule skipped a winner")
            elif best is not None:
                out.append(f"{tag}: the paper contract peaked at {best:+.1f}%")
            else:
                out.append(tag)
        if r.get("peak_pct") is not None:
            tl = f"the best it showed was {r['peak_pct']:+.1f}% at {r['peak_time']} PT, {r['minutes_to_peak']} min after the buy"
            if r.get("drop_from_peak_pct") is not None and r["drop_from_peak_pct"] <= -8:
                tl += f"; since then it fell {r['drop_from_peak_pct']:.1f}% from that peak"
            if r["peak_pct"] < 15 and (lr is None or lr < 0):
                tl += " (never reached the +15% lock, so no profit rule could have sold it for a gain)"
            elif r["peak_pct"] >= 8 and lr is not None and lr < r["peak_pct"] - 10:
                tl += f" (a lower profit target or a trailing exit would have kept part of it; we ended at {lr:+.1f}%)"
            out.append(tl)
        if r.get("cheaper_within_30m_pct") is not None and r["cheaper_within_30m_pct"] >= 3:
            out.append(f"WAITING would have helped: within 30 min the ask dropped {r['cheaper_within_30m_pct']:.1f}% below our fill")
        if r.get("stock_in_range_at_entry") is not None and r["stock_in_range_at_entry"] >= 85 and (lr is None or lr < 0):
            out.append("bought near the top of the stock's move since entry (the stock was at the high of its range when we bought)")
        r["findings"] = out
        rows.append(r)
    rows.sort(key=lambda x: (x.get("buy_time") or "99", x["contract"]))
    summ = dict(day=day, contracts=len(rows), wins=sum(1 for x in rows if x.get("result") == "WIN"), losses=sum(1 for x in rows if x.get("result") == "LOSS"),
                not_filled=sum(1 for x in rows if x.get("result") == "NOT FILLED"), skipped=sum(1 for x in rows if x.get("result") == "SKIPPED"),
                missed_winners=sum(1 for x in rows if any("MISSED WINNER" in f or "skipped a winner" in f for f in x["findings"])),
                wrong_side_entries=sum(1 for x in rows if x.get("vwap_margin_at_entry_pct") is not None and x["vwap_margin_at_entry_pct"] < -0.3 and x.get("result") in ("WIN", "LOSS")))
    res = dict(summary=summ, trades=rows)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        json.dump(res, open(os.path.join(out_dir, f"autopsy_{day}.json"), "w"), indent=1)
    return res


def report(res):
    s = res["summary"]
    lines = [f"Trade autopsy {s['day']}: {s['contracts']} contracts: {s['wins']} won, {s['losses']} lost, {s['not_filled']} not filled, {s['skipped']} skipped; {s['missed_winners']} winners missed; {s['wrong_side_entries']} entries on the wrong side of VWAP."]
    for r in res["trades"]:
        head = f"{r['contract']} [{r.get('rule_set')}] {r.get('result', r['status'])}"
        if r.get("live_ret_pct") is not None:
            head += f" {r['live_ret_pct']:+.1f}% (bought {r.get('buy_time')} at {r.get('filled_px')}, sold {r.get('exit_time')} at {r.get('sell_fill')}; {r.get('exit_reason')})"
        lines.append("- " + head)
        for f in r["findings"]:
            lines.append("    * " + f)
    return "\n".join(lines)


if __name__ == "__main__":
    res = build(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    print(report(res))
