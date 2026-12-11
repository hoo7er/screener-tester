"""Build the 'Today, live' CSVs for the Screener Lab dashboard from a clone of hoo7er/screener-tester.
Usage: python3 today_live.py <clone_dir> <out_dir>     (needs: git fetch origin paper-data in the clone first)
Writes today_feed.csv (one row per tester signal / paper pick / open paper position today, newest first) and today_status.csv (one summary row)."""
import sys, os, io, json, subprocess
import pandas as pd

repo, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
PT = "America/Los_Angeles"
now = pd.Timestamp.now(tz=PT)
today = now.strftime("%Y-%m-%d")


def gshow(ref, path):
    r = subprocess.run(["git", "-C", repo, "show", f"{ref}:{path}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def csv_at(ref, path):
    s = gshow(ref, path)
    return pd.read_csv(io.StringIO(s)) if s else pd.DataFrame()


REF_ORDER = {"P0": 0, "P0f": 1, "P0w": 2, "P0c1": 3, "P0c2": 4}  # the main strategy P0 and its twins; the first one that traded a contract is that contract's reference


def vid(name):
    return str(name).split()[0] if str(name).strip() else ""


def ref_rows(tr, allpos):
    """One row per contract = the result of its reference strategy (P0, else P0f, P0w, P0c1, P0c2), counted only once that strategy has sold it."""
    t = tr[tr.ret_pct.notna()].copy()
    t["v"] = t.variant.map(vid)
    t = t[t.v.isin(REF_ORDER)].copy()
    t["xd"] = t.exit_pt.astype(str).str[:10]
    want = {}
    for p in allpos:
        vs = [vid(k) for k in (p.get("vars") or {}) if vid(k) in REF_ORDER]
        if vs:
            want[(p.get("symbol"), str(p.get("entry_pt", ""))[:10])] = min(vs, key=REF_ORDER.get)
    t["o"] = t.v.map(REF_ORDER)
    t = t.sort_values(["symbol", "day", "o"])
    keep = []
    for (sym, day), g in t.groupby(["symbol", "day"], sort=False):
        w = want.get((sym, str(day)))
        gg = g[g.v == w] if w else g
        if len(gg):
            keep.append(gg.iloc[0])
    cols = ["symbol", "day", "v", "xd", "ret_pct"]
    return pd.DataFrame(keep, columns=t.columns)[cols].rename(columns={"ret_pct": "res"}) if keep else pd.DataFrame(columns=["symbol", "day", "v", "xd", "res"])


feed = []
# 1) tester signals: bars where at least one RULE tester (not a random control) flagged the setup
live = csv_at("origin/main", f"data/live/{today}.csv")
quotes = csv_at("origin/main", f"data/quotes/{today}.csv")
n_rule = n_sig_bars = 0
lastclose = {}
oq = csv_at("origin/paper-data", f"paper/quotes_{today}.csv")
bidnow = {}
if len(oq):
    oq = oq.sort_values("pt", kind="stable")
    bidnow = {r.symbol: r.bid for r in oq.itertuples() if r.bid == r.bid}


def opt_move(sym, entry):
    b = bidnow.get(sym)
    try:
        return round(100 * (float(b) / float(entry) - 1), 1) if b and float(entry) > 0 else ""
    except Exception:
        return ""


def dte_of(exp):
    try:
        return (pd.Timestamp(str(exp)[:10]).date() - now.date()).days
    except Exception:
        return ""


def sofar(mv):
    return "" if mv == "" else "ahead" if mv > 0 else "behind" if mv < 0 else "flat"

bars_share = ""
if len(live):
    live["t"] = pd.to_datetime(live.end, utc=True).dt.tz_convert(PT)
    live["rule"] = live.variants.fillna("").map(lambda s: [v for v in s.split(",") if v and not v.startswith("control_")])
    live["n_rule"] = live.rule.map(len)
    sig = live[live.n_rule > 0].copy()
    lastclose = live.sort_values("end").groupby("ticker").close.last().to_dict()
    n_rule = len(sig)
    n_sig_bars = live.end.nunique()
    if "bar_source" in live:
        bars_share = round(100 * (live.bar_source == "schwab").mean(), 1)
    sp = {}
    if len(quotes):
        qa = quotes[(quotes.stage == "entry") & (quotes.profile == "A")]
        for r in qa.itertuples():
            sp[(r.ticker, r.side, str(r.signal_end)[:16])] = r.spread_pct
    for r in sig.itertuples():
        side = "CALL" if r.dir == 1 else "PUT"
        key = (r.ticker, side, str(pd.Timestamp(r.end).tz_convert("America/New_York"))[:16])
        names = r.rule
        det = f"{len(names)} rule tester{'s' if len(names) != 1 else ''}: " + ", ".join(names[:3]) + (f" +{len(names) - 3}" if len(names) > 3 else "")
        last = lastclose.get(r.ticker)
        mv = round(100 * r.dir * (last / r.close - 1), 2) + 0.0 if last and r.close else ""
        feed.append(dict(time_pt=r.t.strftime("%H:%M"), stream="Tester signal", ticker=r.ticker, side=side, detail=det,
                         spread_pct=sp.get(key, ""), move_pct=mv, measure="stock, latest closed bar",
                         so_far=("" if mv == "" else "ahead" if mv > 0 else "behind" if mv < 0 else "flat"),
                         status="hypothetical; scored after the close"))

# 2) paper trader (branch paper-data): every pick with its decision, and open positions
pos = gshow("origin/paper-data", "paper/positions.json")
allpos = [p for p in (json.loads(pos) if pos else []) if not (p.get("control") or p.get("st"))]   # RC / ST1 / ST2 / STC contracts (random control, S&P 500 strategy scan) are separate tests, not trade ideas
openpos = [p for p in allpos if p.get("status") == "open"]


def pos_state(p):
    """Per contract: how many rule sets still hold it and how the closed ones ended (rule sets that never filled are ignored)."""
    vs = list((p.get("vars") or {}).values())
    n_open = sum(v.get("status") == "open" for v in vs)
    cl = [v.get("ret_pct") for v in vs if v.get("status") == "closed" and v.get("ret_pct") is not None]
    avg = round(sum(cl) / len(cl), 1) if cl else ""
    if n_open:
        return f"open in {n_open} of {n_open + len(cl)} rule sets" + (f", {len(cl)} closed" if cl else ""), avg
    if cl:
        return f"closed (all {len(cl)} rule sets)", avg
    return "", ""


posinfo = {(p.get("symbol"), str(p.get("entry_pt", ""))[:10]): pos_state(p) for p in allpos if p.get("status") == "open" or str(p.get("entry_pt", ""))[:10] == today}
open_today = {(p.get("symbol"), str(p.get("entry_pt", ""))[:10]) for p in openpos if str(p.get("entry_pt", ""))[:10] == today}
pc = dict(picks_total=0, taken=0, iv=0, spread=0, late=0, other=0, open_pos=0)
for stem, label in (("picks", "main 7:00"), ("late_picks", "late scan"), ("fast_picks", "fast 5-min scan")):
    d = csv_at("origin/paper-data", f"paper/{stem}_{today}.csv")
    for r in d.itertuples():
        dec = str(r.decision)
        pc["picks_total"] += 1
        if dec.startswith("taken"):
            pc["taken"] += 1
        elif dec.startswith("IV"):
            pc["iv"] += 1
        elif dec.startswith("spread"):
            pc["spread"] += 1
        elif "too late" in dec:
            pc["late"] += 1
        else:
            pc["other"] += 1
        tpt = str(getattr(r, "entry_pt", ""))[-8:-3] if str(getattr(r, "entry_pt", "")) else ""
        mv = opt_move(r.symbol, getattr(r, "entry_px", "")) if dec.startswith("taken") else ""
        feed.append(dict(_k=(r.symbol, today), time_pt=tpt, stream="Paper pick", ticker=r.ticker, side=r.side, detail=f"{label}, {r.kind}, {r.symbol}",
                         spread_pct=getattr(r, "spread_pct", ""), move_pct=mv, measure=("option at bid" if mv != "" else ""),
                         so_far=sofar(mv), exp=str(getattr(r, "exp", ""))[:10], dte=dte_of(getattr(r, "exp", "")),
                         state=posinfo.get((r.symbol, today), ("", ""))[0] if dec.startswith("taken") else "",
                         closed_avg_pct=posinfo.get((r.symbol, today), ("", ""))[1] if dec.startswith("taken") else "", status=dec))
if True:
    for p in openpos:
        if True:
            pc["open_pos"] += 1
            if (p.get("symbol"), str(p.get("entry_pt", ""))[:10]) in open_today:
                continue  # entered today: already shown as a taken pick above
            mv = opt_move(p.get("symbol", ""), p.get("entry_px", ""))
            feed.append(dict(_k=(p.get("symbol"), str(p.get("entry_pt", ""))[:10]), time_pt=str(p.get("entry_pt", ""))[-8:-3], stream="Paper open position", ticker=p["ticker"], side=p["side"],
                             detail=f"{p.get('kind', '')}, {p.get('symbol', '')}, entered {str(p.get('entry_pt', ''))[:10]}", spread_pct=p.get("spread_pct", ""),
                             move_pct=mv, measure=("option at bid" if mv != "" else ""), so_far=sofar(mv),
                             exp=str(p.get("exp", ""))[:10], dte=dte_of(p.get("exp", "")),
                     state=posinfo.get((p.get("symbol"), str(p.get("entry_pt", ""))[:10]), ("", ""))[0],
                     closed_avg_pct=posinfo.get((p.get("symbol"), str(p.get("entry_pt", ""))[:10]), ("", ""))[1], status="open"))

trs = csv_at("origin/paper-data", "paper/trades.csv")
if len(trs) and "variant" in trs: trs = trs[~trs.variant.astype(str).str.startswith(("RC", "ST"))]
if len(trs):
    cc = trs[trs.exit_pt.astype(str).str.startswith(today) & trs.ret_pct.notna() & (trs.day.astype(str) != today)]
    for (sym, dday), g in cc.groupby(["symbol", "day"]):
        late = g.exit_reason.astype(str).str.contains("left open overnight").any()
        mv = round(float(g.ret_pct.mean()), 1)
        feed.append(dict(_k=(sym, str(dday)), time_pt=str(g.exit_pt.max())[-8:-3], stream="Paper closed position", ticker=g.ticker.iloc[0], side=g.side.iloc[0],
                         detail=f"{g.kind.iloc[0]}, {sym}, entered {dday}", spread_pct=g.spread_pct.iloc[0] if "spread_pct" in g else "",
                         move_pct=mv, measure="realized, sold at the bid or limit", so_far="", exp=str(g.exp.iloc[0])[:10], dte=dte_of(g.exp.iloc[0]),
                         state=f"closed today ({len(g)} rule set{'s' if len(g) != 1 else ''})", closed_avg_pct=mv,
                         status="closed late (the 12:45 close was missed or the exit was left over)" if late else "closed"))
feed = [x for x in feed if x["stream"] in ("Paper open position", "Paper closed position") or (x["stream"] == "Paper pick" and str(x["status"]).startswith("taken"))]  # list = executed positions only; skipped picks and tester signals are counted in today_status only

# one row per contract, with the same main-strategy rule as the circles: closed = the main strategy (P0, else its twin) sold it today; open = it is still held by the main strategy or, if the main strategy sold it earlier or never traded it, by any other rule set
refc = ref_rows(trs, allpos) if len(trs) else pd.DataFrame(columns=["symbol", "day", "v", "xd", "res"])
refd = {(r.symbol, str(r.day)): r for r in refc.itertuples()}
refopen, nopen = {}, {}
for p in allpos:
    kk = (p.get("symbol"), str(p.get("entry_pt", ""))[:10])
    vs_ = p.get("vars") or {}
    ro = [vid(n_) for n_, v_ in vs_.items() if vid(n_) in REF_ORDER and v_.get("status") == "open"]
    if ro:
        refopen[kk] = min(ro, key=REF_ORDER.get)
    nopen[kk] = nopen.get(kk, 0) + sum(v_.get("status") == "open" for v_ in vs_.values())
have = {x["_k"] for x in feed}
for p in allpos:  # contracts bought today that no picks file lists
    kk = (p.get("symbol"), str(p.get("entry_pt", ""))[:10])
    if kk[1] == today and kk not in have:
        feed.append(dict(_k=kk, time_pt=str(p.get("entry_pt", ""))[-8:-3], stream="Paper pick", ticker=p.get("ticker", ""), side=p.get("side", ""),
                         detail=f"{p.get('kind', '')}, {p.get('symbol', '')}", spread_pct=p.get("spread_pct", ""), move_pct=opt_move(p.get("symbol", ""), p.get("entry_px", "")),
                         measure="option at bid", so_far="", exp=str(p.get("exp", ""))[:10], dte=dte_of(p.get("exp", "")), state="", closed_avg_pct="", status="taken (not in a picks file)"))
        have.add(kk)


def ref_state(kk):
    r = refd.get(kk)
    if r is not None and r.xd == today:
        return f"closed today: main strategy {r.v} sold it", round(float(r.res), 1)
    if r is not None:
        return f"open: main strategy {r.v} sold it on {r.xd[5:]}, other rule sets still hold it", round(float(r.res), 1)
    if kk in refopen:
        return f"open: main strategy {refopen[kk]} still holds it", ""
    if nopen.get(kk, 0):
        return "open: no main-strategy trade, other rule sets hold it", ""
    return "not scored: no main-strategy trade, all sold", ""


for x in feed:
    x["state"], x["closed_avg_pct"] = ref_state(x["_k"])
    x["_o"] = 1 if x["stream"] == "Paper closed position" else 0
feed.sort(key=lambda x: (x["_o"], x["time_pt"]))
seen_, uniq = set(), []
for x in feed:
    if x["_k"] not in seen_:
        seen_.add(x["_k"])
        uniq.append(x)
feed = uniq
pc["open_pos"] = sum(str(x["state"]).startswith("open") for x in feed)
# per-strategy detail for the expandable list: one entry per rule set that filled the contract (main strategy first); orders that never filled are only counted
legs_by, fill_n, unf_n, unf_l = {}, {}, {}, {}
for p in allpos:
    kk = (p.get("symbol"), str(p.get("entry_pt", ""))[:10])
    ent = str(p.get("entry_pt", ""))[-8:-3]
    for n_, v_ in (p.get("vars") or {}).items():
        s_ = vid(n_)
        if v_.get("status") == "open":
            leg = [s_, ent, "open", "", "", "", ""]
        elif v_.get("ret_pct") is not None:
            xp = str(v_.get("exit_pt", ""))
            leg = [s_, ent, "sold", xp[5:10] if xp[:10] != today else "", xp[-8:-3], round(float(v_["ret_pct"]), 1), str(v_.get("exit_reason", ""))]
        else:
            unf_n.setdefault(kk, set()).add(s_)
            unf_l.setdefault(kk, []).append([s_, ent, "unfilled", "", "", "", v_.get("buy_lim", "")])
            continue
        if s_ not in {l_[0] for l_ in legs_by.setdefault(kk, [])}:
            legs_by[kk].append(leg)
for x in feed:
    ls_ = sorted(legs_by.get(x["_k"], []), key=lambda l_: (REF_ORDER.get(l_[0], 9), l_[0]))
    fn_ = {l_[0] for l_ in ls_}
    ul_, un_ = [], set()
    for l_ in sorted(unf_l.get(x["_k"], []), key=lambda l_: (REF_ORDER.get(l_[0], 9), l_[0])):
        if l_[0] not in fn_ and l_[0] not in un_:
            un_.add(l_[0])
            ul_.append(l_)
    x["legs"] = json.dumps(ls_ + ul_, separators=(",", ":"))
    x["unfilled"] = len(ul_)
f = pd.DataFrame(feed, columns=["time_pt", "stream", "ticker", "side", "detail", "spread_pct", "move_pct", "measure", "so_far", "exp", "dte", "state", "closed_avg_pct", "status", "legs", "unfilled"])
if len(f):
    f = f.sort_values(["time_pt", "stream", "ticker"], ascending=[False, True, True], kind="stable")
f.drop(columns=["so_far"]).to_csv(f"{out}/today_feed.csv", index=False)

# wins / losses today = contracts whose REFERENCE strategy (the main strategy P0, else its twin P0f / P0w / P0c1 / P0c2) sold them today, each scored by that one strategy's own result; same set as the "Closed positions" filter (a late close at the bid counts too; unfilled orders have no result)
wins = losses = 0
if len(trs):
    c0 = ref_rows(trs, allpos)
    c0 = c0[c0.xd == today]
    wins = int((c0.res > 0).sum())
    losses = int((c0.res <= 0).sum())
ws = int(now.weekday() < 5)
stt = pd.DataFrame([dict(
    date=today, refreshed_pt=now.strftime("%b %-d, %-I:%M %p PT"), tester_signals=n_rule, bars_schwab_pct=bars_share,
    paper_picks=pc["picks_total"], paper_taken=pc["taken"], paper_skip_iv=pc["iv"], paper_skip_spread=pc["spread"],
    paper_skip_late=pc["late"], paper_skip_other=pc["other"], paper_open=pc["open_pos"], wins_today=wins, losses_today=losses, weekday=ws)])
stt.to_csv(f"{out}/today_status.csv", index=False)

# daily history: per day, contracts whose reference strategy sold them that day (wins / losses, each contract scored by the reference strategy's own result) and contracts bought that day
hist = []
if len(trs):
    still = {(p.get("symbol"), str(p.get("entry_pt", ""))[:10]) for p in openpos}
    cc = ref_rows(trs, allpos)
    bought = {(p.get("symbol"), str(p.get("entry_pt", ""))[:10]) for p in allpos} | {(s_, str(d_)) for s_, d_ in zip(trs.symbol, trs.day)}
    bc = pd.Series([d_ for _, d_ in bought]).value_counts()
    for d_ in sorted(set(cc.xd) | set(bc.index) | {today}, reverse=True):
        g = cc[cc.xd == d_]
        hist.append(dict(date=d_, wins=int((g.res > 0).sum()), losses=int((g.res <= 0).sum()), closed=len(g),
                         avg_result_pct=(round(float(g.res.mean()), 1) if len(g) else ""), bought=int(bc.get(d_, 0))))
pd.DataFrame(hist, columns=["date", "wins", "losses", "closed", "avg_result_pct", "bought"]).to_csv(f"{out}/today_history.csv", index=False)
print(stt.to_dict("records")[0], len(f))
