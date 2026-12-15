"""Local stand-ins for the minute-logger tests: a fake clock (accelerated time), a fake Schwab market-data client (quotes + 1-minute bars,
deterministic per ticker) and a fake 'trader' that rewrites positions.json every 5 minutes from the real 2026-12-15 sample. No network."""
import datetime as dt
import json
import os
import random
import zlib
from zoneinfo import ZoneInfo

PT = ZoneInfo("America/Los_Angeles")
HERE = os.path.dirname(os.path.abspath(__file__))
SAMPLE = os.path.join(HERE, "data", "positions_sample_2026-12-15.json")


class Resp:
    def __init__(self, js, status=200):
        self._js, self.status_code = js, status

    def json(self):
        return self._js


class Clock:
    """now() is fake time; wait(sec) jumps forward at once and runs the hooks (the fake trader) -- the logger thread drives the clock."""

    def __init__(self, t0, stop, hooks=()):
        self.t, self.stop, self.hooks = t0, stop, list(hooks)
        for h in self.hooks:
            h(self.t)

    def now(self):
        return self.t

    def wait(self, sec):
        self.t += dt.timedelta(seconds=sec)
        for h in self.hooks:
            h(self.t)
        return self.stop.is_set()


class FakeSchwab:
    """fail(kind, now) -> None (normal), an int HTTP status, or raises. Records every call as (time, kind, detail)."""

    def __init__(self, clock, day, fail=None, drop_quotes=(), spikes=None):
        self.clock, self.day, self.fail, self.drop = clock, day, fail, set(drop_quotes)
        self.spikes = spikes or {}                    # {(option symbol, 'HH:MM'): amount added to the mark (and bid/ask) in that minute}
        self.calls, self._paths = [], {}
        self.o0 = dt.datetime.combine(day, dt.time(6, 30), PT)

    def path(self, tk):
        """390 one-minute bars (o, h, l, c, v) of a random walk, fixed per ticker."""
        if tk not in self._paths:
            rnd = random.Random(zlib.crc32(tk.encode()))
            p = 20 + rnd.random() * 300
            bars = []
            for _ in range(390):
                o = p
                moves = [p * (1 + rnd.gauss(0, 0.0012)) for _ in range(4)]
                p = moves[-1]
                bars.append((o, max([o] + moves), min([o] + moves), p, int(rnd.uniform(2e4, 2e5))))
            self._paths[tk] = bars
        return self._paths[tk]

    def price(self, tk, t):
        i = int((t - self.o0).total_seconds() // 60)
        bars = self.path(tk)
        return bars[max(0, min(i, 389))][3] if i >= 0 else bars[0][0]

    def _check(self, kind):
        now = self.clock.now()
        if self.fail:
            r = self.fail(kind, now)
            if isinstance(r, int):
                return Resp({}, r)
        return None

    def get_quotes(self, symbols, **kw):
        now = self.clock.now()
        syms = [symbols] if isinstance(symbols, str) else list(symbols)
        self.calls.append((now, "quotes", len(syms)))
        bad = self._check("quotes")
        if bad:
            return bad
        out = {}
        for s in syms:
            if s in self.drop:
                continue
            if len(s.replace(" ", "")) > 12:                                   # option symbol: 'PLTR  261218C00190000'
                tk = s[:6].strip()
                k = int(s.replace(" ", "")[-8:]) / 1000
                cp = s.replace(" ", "")[-9]
                S = self.price(tk, now)
                intr = max(0.0, (S - k) if cp == "C" else (k - S))
                mark = round(intr + S * 0.02 + 0.05 + self.spikes.get((s, now.strftime("%H:%M")), 0), 2)
                out[s] = {"assetMainType": "OPTION", "quote": {"bidPrice": round(mark * 0.98, 2), "askPrice": round(mark * 1.02, 2), "mark": mark,
                                                               "lastPrice": mark, "totalVolume": 1234, "delta": 0.5 if cp == "C" else -0.5,
                                                               "volatility": 55.5}}
            else:
                out[s] = {"assetMainType": "EQUITY", "quote": {"lastPrice": round(self.price(s.replace("/", "-"), now), 4), "totalVolume": 10 ** 6}}
        return Resp(out)

    def get_price_history_every_minute(self, symbol, start_datetime=None, end_datetime=None, need_extended_hours_data=False, **kw):
        now = self.clock.now()
        self.calls.append((now, "history", symbol))
        bad = self._check("history")
        if bad:
            return bad
        bars = self.path(symbol.replace("/", "-"))
        cand = []
        for i, (o, h, l, c, v) in enumerate(bars):
            t = self.o0 + dt.timedelta(minutes=i)
            if t < start_datetime or t > end_datetime or t > now:
                continue
            if t + dt.timedelta(minutes=1) > now:                              # the bar still forming: partial values, like the real API
                o, h, l, c, v = o, o * 1.0001, o * 0.9999, o, v // 3
            cand.append({"open": o, "high": h, "low": l, "close": c, "volume": v, "datetime": int(t.timestamp() * 1000)})
        return Resp({"candles": cand, "symbol": symbol, "empty": not cand})


def redate_sample(day, sample=SAMPLE):
    """The real 2026-12-15 positions moved to `day`, with an exit time per contract (entry + 20..170 min, at most 12:45)."""
    src = json.load(open(sample))
    prev = (day - dt.timedelta(days=1 if day.weekday() else 3)).isoformat()
    out = []
    for p in src:
        p = json.loads(json.dumps(p))
        if p["day"] == "2026-12-15":
            hm = p["entry_pt"][11:16]
            p["day"], p["entry_pt"] = day.isoformat(), f"{day} {hm} PT"
            ent = dt.datetime.combine(day, dt.time(int(hm[:2]), int(hm[3:5])), PT)
            ex = ent + dt.timedelta(minutes=20 + zlib.crc32((p["symbol"] + hm).encode()) % 150)
        else:                                                              # yesterday's entries: the overnight one stays open to 12:45
            p["day"] = prev
            ent = dt.datetime.combine(day, dt.time(0, 0), PT)
            ex = dt.datetime.combine(day, dt.time(12, 45), PT) if p["status"] == "open" else ent
        out.append((ent, min(ex, dt.datetime.combine(day, dt.time(12, 45), PT)), p))
    return out


class FakeTrader:
    """Rewrites positions.json at every 5-minute mark like the real trader (statuses open between entry and exit). Hook for Clock."""

    def __init__(self, paper_dir, plan, garbage_at=(), price_fn=None):
        self.dir, self.plan, self.garbage_at, self.last = paper_dir, plan, set(garbage_at), None
        self.price_fn, self.last_chk = price_fn, None           # price_fn(ticker, time) -> stock price, for the fake check log

    @staticmethod
    def chk_values(price, side):
        """What the fake trader 'reads' at a check: stock = price, VWAP 0.1 % on the trade's side, so the margin is +0.1 %."""
        return price, round(price * (0.999 if side == "CALL" else 1.001), 4)

    def write_checks(self, now):
        """Like the real check(): one row per OPEN position at each 5-minute mark from 06:35, appended to quotes_<day>.csv about a minute
        after the mark (the real trader needs its 5-minute bars first)."""
        if self.price_fn is None:
            return
        t = now - dt.timedelta(minutes=1)
        chk = t.replace(minute=t.minute - t.minute % 5, second=0, microsecond=0)
        if chk.time() < dt.time(6, 35) or chk == self.last_chk or chk.date() != now.date():
            return
        self.last_chk = chk
        path = os.path.join(self.dir, f"quotes_{now.date()}.csv")
        new = not os.path.exists(path)
        with open(path, "a") as fh:
            if new:
                fh.write("pt,symbol,bid,ask,mark,stock,vwap,mcol\n")
            for ent, ex, p in self.plan:
                if ent <= chk < ex:
                    st, vw = self.chk_values(self.price_fn(p["ticker"], chk), p["side"])
                    fh.write(f"{chk:%H:%M},{p['symbol']},1.11,1.13,1.12,{st},{vw},aqua\n")

    def __call__(self, now):
        self.write_checks(now)
        slot = now.replace(minute=now.minute - now.minute % 5, second=0, microsecond=0)
        if slot == self.last:
            return
        self.last = slot
        path = os.path.join(self.dir, "positions.json")
        if slot.strftime("%H:%M") in self.garbage_at:                  # the trader caught mid-write: half a JSON file
            open(path, "w").write('[{"day": "2026-12-16", "ticker": "PLT')
            return
        out = []
        for ent, ex, p in self.plan:
            if ent > now:
                continue
            q = json.loads(json.dumps(p))
            st = "open" if now < ex else "closed"
            q["status"] = st
            today = q["entry_pt"].startswith(now.date().isoformat())
            for v in (q.get("vars") or {}).values():
                if isinstance(v, dict) and (today or v.get("status") == "open"):     # yesterday's closed sets stay closed
                    v["status"] = st
                    if st == "closed":                                               # a real sale: exit price and time recorded
                        v["exit_px"], v["exit_pt"] = 1.0, f"{now.date()} {ex:%H:%M} PT"
            if not today and p["status"] != "open":
                q["status"] = p["status"]
            out.append(q)
        tmp = path + ".tmp"
        json.dump(out, open(tmp, "w"))
        os.replace(tmp, path)
