"""Schwab live-stream probe (RESEARCH, read-only market data, no orders). Answers: does our Schwab app/token get the streamer, how many symbols can it carry, and how late do the 1-minute bars arrive?
Prints only counts and timings: never tokens, account data or ids. Usage: python paper/stream_probe.py cells <seconds> <n_symbols>"""
import sys, os, json, time, re, datetime as dt, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/..")
import requests
from tester import schwab as _s


def symbols_from_cell(cell, n):
    s = open(cell).read()
    m = re.search(r"^SP500 = \[(.*?)\]", s, re.S | re.M)
    return [t for t in re.findall(r"'([^']+)'", m.group(1)) if "." not in t][:n]


def main(argv):
    cell, secs, n = os.path.join(argv[1], "colab_paper_trader.py"), int(argv[2]), int(argv[3])
    out = dict(step="start")
    tok = _s.access_token()
    r = requests.get("https://api.schwabapi.com/trader/v1/userPreference", headers={"Authorization": f"Bearer {tok}", "Accept": "application/json"}, timeout=30)
    out.update(step="userPreference", http=r.status_code)
    print(json.dumps(out), flush=True)
    if r.status_code != 200:
        print("The streamer details were refused (HTTP", r.status_code, "): the Schwab app probably lacks the Trader API / streaming product. Body (first 200 chars, no secrets expected):", r.text[:200], flush=True)
        return 1
    info = (r.json().get("streamerInfo") or [{}])[0]
    need = ["streamerSocketUrl", "schwabClientCustomerId", "schwabClientCorrelId", "schwabClientChannel", "schwabClientFunctionId"]
    print("streamerInfo has:", {k: bool(info.get(k)) for k in need}, flush=True)
    if not all(info.get(k) for k in need):
        return 1
    from websockets.sync.client import connect
    ids = dict(SchwabClientCustomerId=info["schwabClientCustomerId"], SchwabClientCorrelId=info["schwabClientCorrelId"])
    syms = symbols_from_cell(cell, n)
    stats = collections.Counter(); lat = []; per = collections.Counter(); first = {}
    with connect(info["streamerSocketUrl"], open_timeout=20, max_size=None) as ws:
        def send(service, command, params, rid):
            ws.send(json.dumps({"requests": [dict(service=service, requestid=str(rid), command=command, **ids, parameters=params)]}))
        send("ADMIN", "LOGIN", {"Authorization": tok, "SchwabClientChannel": info["schwabClientChannel"], "SchwabClientFunctionId": info["schwabClientFunctionId"]}, 1)
        t_end = time.time() + secs; subscribed = False; t_sub = None
        while time.time() < t_end:
            try:
                msg = ws.recv(timeout=5)
            except TimeoutError:
                continue
            js = json.loads(msg)
            for rsp in js.get("response", []):
                c = rsp.get("content", {})
                print("response", rsp.get("service"), rsp.get("command"), "code", c.get("code"), "msg", str(c.get("msg"))[:80], flush=True)
                if rsp.get("command") == "LOGIN" and c.get("code") == 0 and not subscribed:
                    send("CHART_EQUITY", "SUBS", {"keys": ",".join(syms), "fields": "0,1,2,3,4,5,6,7,8"}, 2); subscribed = True; t_sub = time.time()
            now_ms = time.time() * 1000
            for d in js.get("data", []):
                for row in d.get("content", []):
                    if d.get("service") == "CHART_EQUITY":
                        stats["bars"] += 1; per[row.get("key")] += 1
                        ct = row.get("7")
                        if ct:
                            lat.append((now_ms - (float(ct) + 60000)) / 1000.0)      # seconds after the minute the bar covers
                            first.setdefault(row.get("key"), True)
                    else:
                        stats["other"] += 1
            if js.get("notify"): stats["heartbeat"] += 1
    lat.sort()
    q = lambda p: round(lat[int(p * (len(lat) - 1))], 1) if lat else None
    print(json.dumps(dict(symbols_asked=len(syms), symbols_with_bars=len(per), bars=stats["bars"], heartbeats=stats["heartbeat"], seconds=secs,
                          latency_s=dict(min=q(0), median=q(.5), p90=q(.9), max=q(1)))), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
