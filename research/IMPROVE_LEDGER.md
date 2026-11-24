# Improvement agent ledger

Purpose: look for ways to improve the user's live trades (entries, contract choice, exits, holding period, costs) WITHOUT touching the data being gathered.

## Firewall (set 2026-11-23 PT at the user's request)
- Data used for any test: history BEFORE 2026-11-23 only (fit < 2025-12-30, CHECK 2025-12-30 .. 2026-11-20). Days from 2026-11-23 on belong to the forward test
  (H13 / H14 and the other live hypotheses in research/LEDGER.md) and are never looked at, scored or tuned on by this agent.
- Writes ONLY this file and files under research/improve/ on branch research-log. Never edits research/LEDGER.md, research/results/, any other research script
  (it may copy them into research/improve/ and change the copy), data/*, .github/workflows, the live scan, tester/*, or branch main.
- Never changes the frozen forward rules or scripts (checklist_v2_fwd.py, top5_fwd*.py, h10_h11_fwd.py, fwd_tally.py). Never opens PRs.
- Google Drive read-only. Never opens credential files (*token*, *secret*, *key*). Never prints or stores API keys.
- An idea that passes here is only a CANDIDATE: it becomes a new forward hypothesis only if the user asks.

## Goal and insight duty (user, 2026-11-24)
Goal: increase NET PROFIT per month of the user's trades (after the user's real costs), not win rate or average alone. Each run the agent must also produce INSIGHTS and NEW IDEAS.
It MAY READ the live paper test bench (Drive screener_results/paper/: picks, trades per rule set P0-P5, quotes) and the forward tallies in LEDGER.md to SPOT patterns
(e.g. which exit reason loses most, which tickers / times / spreads hurt), but it NEVER tests, tunes or scores a rule on those forward days: every idea is tested on history
before 2026-11-23 only. An idea that passes there is PROPOSED to the user as a new paper rule set (P6, P7, ...); it is added only if the user approves.

## Starting point (from research/LEDGER.md, 2026-11-23)
Best entry: checklist v2 top 5 at 07:00 PT (direction edge ~+2-3 points, not significant). Best exit: VWAP stop + hold while the 5-min trend fires
(-5.5 % per trade at a 5 % spread on 7-DTE ATM, CHECK -3.9 %). Real entry spreads ~10 %. Nothing is profitable after costs yet.

## Cost model (user, 2026-11-23)
Trades only when the option spread is 5-8 %, buying BELOW the ask (limit between mid and ask). Model: entry fill = mid + 1/4 of the spread, exit at the bid (market) for stops and
at the limit for targets; test at spreads of 5 %, 6.5 % and 8 % (round trip = 0.75 x spread on stops, 0.5 x spread on target fills). 10 % (market both ways) reported as a stress case.
Pass needs > 0 at the 8 % spread with the under-ask entry, in fit AND CHECK.

## Backlog (not yet tested)
- Concentration: top 1 / top 2 / top 3 v2 picks vs top 5 (does rank predict accuracy?).
- Contract choice: delta 0.20-0.35 (user preference, set 2026-11-23) vs ATM, with the VWAP + hold exit. v2 picks have delta 0.35 data; 0.20 / 0.27 need a Colab export.
- Holding period with the VWAP + hold exit: same day only / day 1 / day 2 / ~21 DTE profile.
- Cost-aware selection: rank picks by option liquidity proxies (option volume, trade count, premium size) known at entry.
- Day filters known as EARLY as possible (user, 2026-11-23): before or at the 06:30 PT open -- VIX / VIX9D prior close and their ratio, SPY's opening gap, SPY's pre-market
  trend (screener_results/premarket index bars), SPY's prior-day / 20-day trend -- applied to the v2 + VWAP strategy.
- Volatility / liquidity floor (user, 2026-11-23: 'not good volatile high-liquid stocks'): only picks with ATR% >= the universe median (or top half by option volume / open interest),
  and ranking that weights ATR rank more than the current 10 %. Example that prompted it: on 2026-11-23 the v2 top 5 were TJX / MRK / XOM (ATR 2.8-3.5 % vs universe median 6.8 %) + CRWD.
- Market-gap days: on 2026-11-23, 30 of 49 tickers gapped > 1 ATR and were skipped by the gap filter, leaving only 4 setups (3 puts on a +5 % SPY day). Test: when SPY gaps >= 1 %,
  (a) skip the day, (b) relax the per-ticker gap filter to the stock's gap minus SPY's gap, (c) no trades against SPY's gap direction. History only.
- Liquid-only universe / liquidity-aware top 5 (user, 2026-11-24, 'MRK / TJX / XOM are not volatile'): real screener quotes Nov 18-23 (data/quotes, ~7 DTE ATM): median spread
  MRK 35.5 %, TJX 37.6 %, GILD 38.1 %, KLAC 41.1 %, ABBV 27.5 % with ~10-30 contracts / day and last trade 37-67+ min old; NVDA 2.1 %, MSTR 2.4 %, NFLX 3.9 %, PLTR 4.6 %, XOM 7.5 %.
  Test: rank the v2 top 5 only among tickers whose option liquidity proxy (historical 5-min option volume / trade count at entry from the Alpaca bars) is in the liquid half, and/or
  ATR10 % >= the universe median; compare monthly net vs P0.

## Log
