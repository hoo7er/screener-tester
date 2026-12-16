# Strategy testing protocol (clean slate, owner-approved 2026-12-16; day 0 = 2026-12-15)

Goal: profit on the Alpaca paper account. One place tests, ranks and categorizes strategies: the Paper optimizer dashboard (selector + trade autopsy). Screener Lab is an archive.

1. Evidence day 0 is 2026-12-15, the first day of Alpaca live paper trading (owner, 2026-12-16; Dec 14 was a dry run). Earlier results are reference only: they suggest ideas, they never count as evidence.
2. Scoring: option return in % of premium under Live Paper rules (buy at the mid or worse and only if it fills, sell at the bid, spread 5 % or less, VWAP stop, hourly profit ladder, flat 12:45 PT, entries until 10:20 PT).
3. Candidates: a written, frozen list of same-day rule sets. A new idea enters as a NEW rule set with a start date. Nothing is retuned mid-test.
4. Every ranking uses the random control and the many-tests correction (Benjamini-Hochberg), and shrinks small samples.
5. Tiers: PROVISIONAL (5+ days, 20+ trades; may fill live slots to gather real fills, always labelled) and PROVEN (20+ days, 100+ trades, positive score, beats the control, positive in both halves).
6. Promotion and demotion are automatic. The owner is notified (push) of every change; no approval step (owner, 2026-12-16). Only PAPER money is ever involved. A kill switch (alpaca_halt.txt) stays.
7. Retirement is slow and only for rule sets clearly worse than the control (selector.py rules).
8. Every executed Alpaca trade, win or lose, gets an autopsy (dash/trade_autopsy.py). Losses are reviewed for shared causes; a pattern is a candidate to test, not a conclusion.
