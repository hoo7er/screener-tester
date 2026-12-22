> **WITHDRAWN 2026-12-22:** the owner will not trade shares ("I wont be selling options or buying stock shares"). Kept for the record only; H16 stays a forward simulation.

# H16 pullback limit -- spec for an Alpaca live-paper SHARE rule set (owner OK 2026-12-22)

Frozen rule (pre-registration 'FORWARD H16 ... and H17', 2026-11-30; script `research/scripts/pullback_fwd.py` is the reference):
- **Picks:** the 07:00 PT checklist v2 top 5 (H13: v2 >= 4 of 5 on 15-min squeeze), side CALL -> long shares, PUT -> short shares.
- **Entry:** at 07:00 PT compute the session VWAP of the stock from the 5-min bars that have closed. Long: only if the 07:00 close is ABOVE VWAP; place a BUY LIMIT at that VWAP. Short: only if below; SELL SHORT LIMIT at VWAP. Wrong side at 07:00 -> no order. The order lives until 12:45 PT.
- **Stop:** 0.25 x ATR10 (daily ATR, dollars) beyond the entry price. **Target:** 2R (2 x 0.25 ATR in the trade's favour). Stop and target are bracket legs placed on fill.
- **Exit otherwise:** flat at 12:45 PT (market or marketable limit).
- **Size:** fixed dollar notional per pick (the forward test scores % returns; same notional for every pick).
- **Cost assumption in the forward test:** 0.05 % per side round trip (stress 0.10 %). Alpaca fills should be logged so real slippage can be compared.
- Log per order: day, ticker, side, VWAP level, 07:00 close, fill time / price, exit time / price / reason, so `pullback_fwd.py`'s simulation and the live fills can be matched day by day.
Do not change the rule while live; the registered decision (60 days AND >= 100 fills, BH over H15-H17) comes from the frozen simulation.
