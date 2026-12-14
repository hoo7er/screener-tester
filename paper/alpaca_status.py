"""Read-only look at the Alpaca PAPER account: status, cash/buying power, open positions, open orders, recent closed orders. Sends nothing, changes nothing."""
import os, sys
sys.path.insert(0, "paper")
import alpaca_exec as A
api = A.Api(os.environ["ALPACA_PAPER_KEY_ID"].strip(), os.environ["ALPACA_PAPER_SECRET_KEY"].strip())
a = api.call("GET", "/v2/account")
print("account:", a.get("status"), "| trading_blocked", a.get("trading_blocked"), "| equity", a.get("equity"), "| cash", a.get("cash"), "| buying_power", a.get("buying_power"),
      "| options level", a.get("options_trading_level"), "| options buying power", a.get("options_buying_power"), "| pattern day trader", a.get("pattern_day_trader"), "| daytrade_count", a.get("daytrade_count"))
pos = api.call("GET", "/v2/positions"); print("open positions:", len(pos))
for p in pos: print("  ", p.get("symbol"), p.get("qty"), "avg", p.get("avg_entry_price"), "now", p.get("current_price"), "pl", p.get("unrealized_pl"))
oo = api.call("GET", "/v2/orders", params={"status": "open", "limit": 100}); print("open orders:", len(oo))
for o in oo: print("  ", o.get("symbol"), o.get("side"), o.get("qty"), o.get("type"), o.get("limit_price"), o.get("status"), o.get("submitted_at"))
cl = api.call("GET", "/v2/orders", params={"status": "closed", "limit": 30, "direction": "desc"}); print("recent closed orders:", len(cl))
for o in cl[:30]: print("  ", (o.get("submitted_at") or "")[:19], o.get("symbol"), o.get("side"), "limit", o.get("limit_price"), "filled", o.get("filled_avg_price"), o.get("status"))
