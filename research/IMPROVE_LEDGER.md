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

## Starting point (from research/LEDGER.md, 2026-11-23)
Best entry: checklist v2 top 5 at 07:00 PT (direction edge ~+2-3 points, not significant). Best exit: VWAP stop + hold while the 5-min trend fires
(-5.5 % per trade at a 5 % spread on 7-DTE ATM, CHECK -3.9 %). Real entry spreads ~10 %. Nothing is profitable after costs yet.

## Backlog (not yet tested)
- Concentration: top 1 / top 2 / top 3 v2 picks vs top 5 (does rank predict accuracy?).
- Contract choice: delta 0.30-0.45 band (user preference: slightly OTM, delta >= 0.2) vs ATM, with the VWAP + hold exit.
- Holding period with the VWAP + hold exit: same day only / day 1 / day 2 / ~21 DTE profile.
- Cost-aware selection: rank picks by option liquidity proxies (option volume, trade count, premium size) known at entry.
- Day filters knowable at 07:00 PT (VIX level, SPY gap size, SPY trend) on the v2 + VWAP strategy.

## Log
