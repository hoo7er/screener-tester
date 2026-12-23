# Strategy testing protocol (clean slate, owner-approved 2026-12-16; day 0 = 2026-12-15)

Goal: profit on the Alpaca paper account. One place tests, ranks and categorizes strategies: the Paper optimizer dashboard (selector + trade autopsy). Screener Lab is an archive.

1. Evidence day 0 is 2026-12-15, the first day of Alpaca live paper trading (owner, 2026-12-16; Dec 14 was a dry run). Earlier results are reference only: they suggest ideas, they never count as evidence.
2. Scoring: option return in % of premium under Live Paper rules (buy at the mid or worse and only if it fills, sell at the bid, spread 9 % or less (was 5 % until 2026-12-21), VWAP stop, hourly profit ladder, flat 12:45 PT, entries until 10:20 PT).
3. Candidates: a written, frozen list of same-day rule sets. A new idea enters as a NEW rule set with a start date. Nothing is retuned mid-test.
4. Every ranking uses the random control and the many-tests correction (Benjamini-Hochberg), and shrinks small samples.
5. Tiers: PROVISIONAL (5+ days, 20+ trades; may fill live slots to gather real fills, always labelled) and PROVEN (20+ days, 100+ trades, positive score, beats the control, positive in both halves).
6. Promotion and demotion are automatic. The owner is notified (push) of every change; no approval step (owner, 2026-12-16). Only PAPER money is ever involved. A kill switch (alpaca_halt.txt) stays.
7. Retirement is slow and only for rule sets clearly worse than the control (selector.py rules).
8. Every executed Alpaca trade, win or lose, gets an autopsy (dash/trade_autopsy.py). Losses are reviewed for shared causes; a pattern is a candidate to test, not a conclusion.


## Update 2026-12-22 (owner: "it can do a day trade on thursday if there is time, but all positions must be sold" and "our scanners need to do significantly better in finding if we have any positions still holding"): on an early-close day (Thu 2026-12-24; the exchange closes at 10:00 AM PT) entries stop at 8:45 AM PT and everything is sold by 9:40 AM PT (fallback sale at the Alpaca bid 5 minutes later). The sender writes `alpaca_holdings.json` every minute (every option position Alpaca holds and who manages it), repeats an unmanaged-position alert every 10 minutes, and the read-only workflow `holdings_watch.yml` (`paper/holdings_watch.py`) checks every 10 minutes during the session and turns red on an unmanaged position, a short, a position held past its close time, an overnight position past day 2, or a stale open buy order.

## Update 2026-12-22 (owner: "i think we should allow overnight positions, force a 2-3 day sell to limit the theta decay cost"): Live Paper may now hold overnight. The S&P 500 twins of the P4 / P5 sets (`STP4`, `STP4m`, `STP4g`, `STP4mg`, `STP5`, `STP5m`, `OVERNIGHT_TWINS` in `dash/selector.py`) get trial slots; the sender (`paper/alpaca_exec.py`) lets them lead a contract when fewer than 3 overnight contracts are open (`MAX_OVERNIGHT`), never on a Friday or on the day before an exchange holiday or early close, and sells them at 12:45 PM PT on the next trading day (the trader's day-2 time stop is mirrored; fallback sale at the Alpaca bid at 12:50 PM PT). The hourly ladder and the no-comeback stop run on the entry day only. Twins of the 49-stock P4 / P5 sets stay paper-only research.

## Update 2026-12-21 (owner: "let all the rule sets have the opportunity"): while nobody has a winning record, every same-day rule set (the 49-stock P sets and twins too; never RC/STC, never the overnight P4/P5 families) also gets a trial slot on Alpaca paper (`RESEARCH_TRIAL`, `SP500_SETS_ONLY=False` in `dash/selector.py`). The paragraph below is the 2026-12-17 rule it relaxes.

## Foundational rule: Live Paper always uses the whole S&P 500 (owner, 2026-12-17)
The 49-stock universe is for paper research and training only. Any strategy that trades on Alpaca (Live Paper) must scan all ~500 S&P 500 stocks. A rule set that was researched on the 49 stocks is not promoted as it is: it gets an S&P 500 twin (built like the ST_* sets), the twin builds its own paper record from day 0, and only the twin can be chosen for Live Paper. The selector enforces this (`SP500_SETS_ONLY` in `dash/selector.py`, early winners and trial slots included); do not relax it.

## FOUNDATIONAL RULE: Live Paper price range $10-$220 (owner, 2026-12-21)
Every strategy on Live Paper, with no exceptions, trades only stocks priced between $10 and $220 at entry. The Alpaca sender enforces it (`STOCK_MIN_PRICE`, `STOCK_MAX_PRICE` in `paper/alpaca_exec.py`; a trade with no stock price is skipped too). Do not relax it without the owner.

## Live-stream universe filter (owner, 2026-12-21)
Live Paper's live scan watches up to 300 symbols on the Schwab stream (about 3 s median delay in the Dec 18 probe). Stocks qualify by: **price range $10 to $220**, plus two volume rules (values to be confirmed by the owner; placeholders: average daily volume above a minimum, and today's volume at least 1.5x normal for the time of day). The rest of the S&P 500 is watched with a fast live-quote screen and swapped into the stream when it moves. Bars are never downloaded for live decisions; if the stream drops it reconnects on its own.

## FOUNDATIONAL RULE: near-real-time execution (owner, 2026-12-18 and 2026-12-21: "DO NOT FORGET THAT")
Every Live Paper decision runs on the live Schwab stream (about 3-6 seconds from the market), never on downloaded bars; if the stream drops it reconnects on its own. Lag is unacceptable: a signal that arrives minutes late is a bad trade (the Dec 18 probe found a 3 s median delay; the old per-stock download scan was 8-12 minutes behind). Any new strategy (for example the VWAP mean-reversion fade, 2.1% from VWAP) must be built on the stream, and its entry-to-bar delay is logged and checked before it can be promoted.
