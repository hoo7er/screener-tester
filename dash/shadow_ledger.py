"""SHADOW LEDGER: grade the forward model against what the paper trader's option trades really did. Changes no trades.

Usage: python3 -I shadow_ledger.py <fo_out_dir> <paper_dir> <out_dir>
  fo_out_dir : research/fo/out of branch research-log (needs fo_trades.csv.gz and fo_daily.csv)
  paper_dir  : the paper/ folder of branch paper-data (needs positions.json; trades.csv is used too if present)
Writes shadow_trades.json, shadow_summary.json, shadow_days.json, shadow_status.json ({rows, meta} each).

Rules (kept simple on purpose):
  * One row per trade idea (day + stock + side). The paper trader buys up to two options for an idea (ATM and 30-delta) and many rule sets follow each.
    An option's result = the average of the rule sets that have sold it (profit lock, stop, 12:45 close, or a late close at the bid); the idea's result =
    the average of its options, and only once every option is fully sold. Anything still held is 'open' and not scored.
  * The model score is p_win from fo_trades.csv.gz for the same day, ticker and side, taking the signal closest BEFORE the paper entry
    (else the closest one) and only if it is within MAX_GAP (120) minutes of the entry. p_win for a day comes from a model trained only on earlier days, so nothing here leaks the future.
  * 'Top / middle / bottom third' = where that p_win ranks among all model-scored trades up to that day.
  * Nothing is called a result until a group has MIN_N closed trade ideas; before that the page says 'too early'.
"""
import sys, os, json
import numpy as np, pandas as pd

FO, PD, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
MIN_N = 30
MAX_GAP = 120  # minutes: a model signal further than this from the paper entry is not what drove that entry, so the trade is left unscored
PT, ET = "America/Los_Angeles", "America/New_York"
os.makedirs(OUT, exist_ok=True)

ft = pd.read_csv(f"{FO}/fo_trades.csv.gz")
ft["sig_pt"] = pd.to_datetime(ft.decision_end, utc=True).dt.tz_convert(PT)
fo_through = ft.date.max()
fod = pd.read_csv(f"{FO}/fo_daily.csv")
fo_daily_through = fod.date.max()
pos = [p for p in json.load(open(f"{PD}/positions.json")) if not (p.get("control") or p.get("st"))]   # RC random-control contracts are a yardstick, not model picks
ps = np.sort(ft.p_win.values)  # for ranks; the day filter is applied per contract below

def contract(p):
    vs = list((p.get("vars") or {}).values())
    closed = [v for v in vs if v.get("status") == "closed" and v.get("ret_pct") is not None]
    n_open = sum(v.get("status") == "open" for v in vs)
    res = float(np.mean([v["ret_pct"] for v in closed])) if closed else None
    late = any("left open overnight" in str(v.get("exit_reason", "")) for v in closed)
    return dict(day=p["day"], ticker=p["ticker"], side=p["side"], kind=p.get("kind", ""), entry=pd.Timestamp(str(p["entry_pt"]).replace(" PT", "")).tz_localize(PT),
                closed=bool(closed) and n_open == 0, res=res, late=late, n_open=n_open, n_closed=len(closed))

CL = [contract(p) for p in pos]
# contracts that positions.json no longer lists (fully sold) still live in trades.csv, so the history never shrinks
if os.path.exists(f"{PD}/trades.csv"):
    tr = pd.read_csv(f"{PD}/trades.csv")
    if "variant" in tr: tr = tr[~tr.variant.astype(str).str.startswith(("RC", "ST"))]
    seen = {(p["day"], str(p.get("symbol"))) for p in pos}
    for (day, sym), g in tr[tr.ret_pct.notna()].groupby(["day", "symbol"]):
        if (day, str(sym)) in seen:
            continue
        CL.append(dict(day=day, ticker=g.ticker.iloc[0], side=g.side.iloc[0], kind=g.kind.iloc[0], entry=pd.Timestamp(str(g.entry_pt.iloc[0]).replace(" PT", "")).tz_localize(PT),
                       closed=True, res=float(g.ret_pct.mean()), late=bool(g.exit_reason.astype(str).str.contains("left open overnight").any()), n_open=0, n_closed=len(g)))
C = pd.DataFrame(CL)
rows = []
# one row per trade idea = day + stock + side; its option contracts (ATM and 30-delta) are averaged, so one idea is never counted twice
for (day, tk, sd), g in C.groupby(["day", "ticker", "side"]):
    ent = g.entry.min()
    res = g[g.closed].res.dropna()
    state = "closed" if len(g) == len(res) and len(res) else "open"
    cand = ft[(ft.date == day) & (ft.ticker == tk) & (ft.side == sd)]
    m = None
    if len(cand):
        before = cand[cand.sig_pt <= ent]
        m = before.sort_values("sig_pt").iloc[-1] if len(before) else cand.assign(g=(cand.sig_pt - ent).abs()).sort_values("g").iloc[0]
        if abs((m.sig_pt - ent).total_seconds()) / 60 > MAX_GAP:
            m = None
    hist = ft[ft.date <= day].p_win.values
    pct = round(float((hist < m.p_win).mean()), 3) if m is not None and len(hist) else None
    band = None if pct is None else ("top third" if pct >= 2 / 3 else "middle third" if pct >= 1 / 3 else "bottom third")
    rows.append(dict(
        day=day, entry_pt=ent.strftime("%H:%M"), ticker=tk, side=sd, contracts=int(len(g)), contracts_closed=int(len(res)), state=state,
        paper_result_pct=(round(float(res.mean()), 2) if state == "closed" else None), closed_late=bool(g.late.any()),
        model_scored=m is not None, model_signal_pt=(m.sig_pt.strftime("%H:%M") if m is not None else None),
        signal_gap_min=(int(round((m.sig_pt - ent).total_seconds() / 60)) if m is not None else None),
        model_p_win=(round(float(m.p_win), 3) if m is not None else None), model_rank_pct=(round(100 * pct) if pct is not None else None), model_band=band,
        model_would_take=(bool(m.taken) if m is not None else None), model_n_testers=(int(m.n_testers) if m is not None else None),
        share_net_2h_pct=(round(float(m.net_2h), 3) if m is not None else None)))
T = pd.DataFrame(rows).sort_values(["day", "entry_pt", "ticker"], ascending=[False, False, True], kind="stable")

def grp(name, d):
    c = d[(d.state == "closed") & d.paper_result_pct.notna()]
    n = len(c)
    out = dict(group=name, trades=int(len(d)), closed=int(n),
               avg_paper_result_pct=(round(float(c.paper_result_pct.mean()), 2) if n else None),
               win_pct=(round(100 * float((c.paper_result_pct > 0).mean()), 1) if n else None),
               avg_share_net_2h_pct=(round(float(c.share_net_2h_pct.mean()), 3) if c.share_net_2h_pct.notna().any() else None),
               enough=bool(n >= MIN_N))
    return out

sc = T[T.model_scored]
S = [dict(grp("All paper trades", T), avg_share_net_2h_pct=None), grp("Scored by the model", sc),
     grp("Model would take it", sc[sc.model_would_take == True]), grp("Model would skip it", sc[sc.model_would_take == False]),
     grp("Top third of model scores", sc[sc.model_band == "top third"]), grp("Middle third", sc[sc.model_band == "middle third"]),
     grp("Bottom third", sc[sc.model_band == "bottom third"])]
S = pd.DataFrame(S)

days = []
for d, g in T.groupby("day"):
    fo_d = ft[ft.date == d]
    days.append(dict(day=d, model_picked=int(fo_d.taken.sum()) if len(fo_d) else None, model_scored_trades=int(len(fo_d)) if len(fo_d) else None,
                     paper_trades=int(len(g)), paper_with_score=int(g.model_scored.sum()),
                     paper_on_model_picks=int((g.model_would_take == True).sum()), model_built=bool(len(fo_d))))
D = pd.DataFrame(days).sort_values("day", ascending=False)

cl = T[(T.state == "closed") & T.paper_result_pct.notna()]
ST = pd.DataFrame([dict(model_through=fo_through, daily_through=fo_daily_through, paper_trades=int(len(T)), closed_trades=int(len(cl)), open_trades=int((T.state == "open").sum()),
                        scored_trades=int(T.model_scored.sum()), scored_closed=int(cl.model_scored.sum()), min_needed=MIN_N,
                        paper_first_day=T.day.min(), paper_last_day=T.day.max())])

code = open(__file__, encoding="utf-8").read()
meta = [dict(label="shadow_ledger.py", value=code, type="code", lang="python"),
        dict(label="Inputs", value="research/fo/out/fo_trades.csv.gz (branch research-log) and paper/positions.json (branch paper-data), hoo7er/screener-tester"),
        dict(label="Measure", value="Paper result = average of the rule sets that sold the option, at the bid or limit. Model score = p_win from a model trained only on earlier days. No trades are changed.")]

def dump(name, df):
    recs = json.loads(df.replace({np.nan: None}).to_json(orient="records"))
    json.dump(dict(rows=recs, meta=meta), open(f"{OUT}/{name}.json", "w", encoding="utf-8"), ensure_ascii=False)
    return len(recs)

print({n: dump(n, d) for n, d in [("shadow_trades", T), ("shadow_summary", S), ("shadow_days", D), ("shadow_status", ST)]})
print(ST.to_dict("records")[0])
