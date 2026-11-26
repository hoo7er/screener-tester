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

### Run 2026-11-25 16:45 PT (first weekly improvement run)

**Insights (before any new computation; forward data read for ideas only, never scored):**
1. Paper bench forward sample = 1 trade day (Nov 24), 1 taken pick (RKLB PUT, ATM + d30) -> far too small to mean anything. Of the 5 picks that day, 3 were refused for IV >= HV
   (NFLX, CRM, plus one leg each) and 2 for spread > 8 % (NKE, ACN): the entry gates removed 80 % of the picks. Entry happened at 10:25 PT, not 07:00 PT (late Colab start).
2. The one taken PUT was entered while RKLB was ABOVE its session VWAP (46.76 vs 45.98) -> P0/P1/P2/P4 stopped out on the entry bar (ATM -1.6 %, d30 -3.3 %), i.e. paid the
   round-trip cost for nothing; P3 (ATR stop, no VWAP rule) ended +12 %. In history the VWAP stop exits ~2/3 of trades before +5 % (winrate_vwap), so 'instant' VWAP exits are a
   cost leak worth measuring (descriptive this run).
3. History (LEDGER, P0 at 6.5 %): win 33.9 %, +18.5 / -16.1, -4.4 % per trade, 6 / 33 months positive; break-even needs ~46 % wins. The cost alone (0.25 x spread in + 0.5 x spread
   out = 4.9 points at 6.5 %) is larger than the whole loss -> the strategy is roughly break-even BEFORE costs; selection that removes the worst DAYS is the cheapest lever.
4. SPY-gap days (>= 1 %) were the worst days in history (-12.1 % per trade, win 24 %): market-wide shock days hurt the VWAP stop most. Other pre-open shock measures
   (VIX term-structure inversion, VIX spike, VVIX) have NOT been tested on the P0 strategy (context_test only used VIX terciles / VIX change on older signals with T15/S18).
5. Earlier lead (context_test, older 15-min signals, T15/S18 family): trades AGAINST SPY's move since the open did better (+2.5 fit / +7.7 CHECK) but equally for random control
   trades -> a market-tag effect, never tested on the v2 top 5 with the P0 exit.

**New ideas added to the backlog (rationale):**
- VIX term-structure / fear-spike day filters for P0 (known at the prior close, i.e. before 06:30 PT): inverted VIX9D/VIX, VIX up >= 10 % the prior day, VVIX high. Rationale: like
  SPY-gap days, stressed-market days give whipsaw moves through VWAP -> stop-outs that pay full cost. Fewer, better days raise monthly net even if per-trade edge is unchanged.
- SPY alignment at entry for the v2 top 5 (with vs against SPY's 06:30-07:00 PT move). Rationale: insight 5.
- Cost-leak check 'instant VWAP exits' (descriptive first): share of P0 trades closed by the VWAP rule within the first 1-2 bars and their net; if large, an entry gate 'stock on the
  trade's side of VWAP at the entry bar' (simpler than the already-tested >= 0.1 ATR cushion) could save ~0.75 x spread on each. Cushion variants already tested -> only if the descriptive
  check shows a gap not covered by them.
- Replacement picks: when a top-5 pick fails IV < HV or the spread gate, take the next-ranked v2 pick (rank 6-10) passing the gates. Needs option bars for ranks 6-10 (new Colab export);
  only worth it if the base strategy turns positive (more trades of a negative strategy lose more).

## Pre-registration 2026-11-25 16:45 PT -- PRE-OPEN STRESS DAY FILTERS and SPY ALIGNMENT on P0 (BEFORE any computation; script `research/improve/stress_filters.py`)
Base = P0 as in `daily_loss_limit.py` (no loss limit): v2 top 5 at 07:00 PT (rules contain 'v2'), profile A (~7 DTE), ATM, IV < HV20, skip SPY-gap days (|SPY open / prior close - 1| >= 1 %),
entry first option bar at/after 07:00 PT, VWAP stop (one 5-min close on the wrong side), +15 % -> hold while 5-min momentum is strong (floor +16), -40 % catastrophe, sell by 12:45 PT day 0.
Data: `v2_picks_5min` (Alpaca 5-min option bars), `bars_5min/stock5_*` (5-min stock incl. SPY), `context/vix_daily.csv` (Yahoo ^VIX, ^VIX9D, ^VVIX daily closes), dates < 2026-11-23 only
(fit < 2025-12-30, CHECK 2025-12-30 .. 2026-11-20). Prior close = the last VIX row dated before the trade day.
Variants (family of 5; each is ONE change vs P0):
- F1 skip day if prior-close VIX9D / VIX >= 1.00 (inverted term structure).
- F2 skip day if prior-close VIX / VIX the close before >= 1.10 (VIX up >= 10 %).
- F3 skip day if prior-close VVIX >= its 80th percentile over FIT-period days (cut point from fit only).
- S1 keep only picks AGAINST SPY's move from the 06:30 PT open to the close of the 06:55 PT 5-min bar (CALL when that move < 0, PUT when > 0; move = 0 -> dropped).
- S2 keep only picks WITH that SPY move.
Costs = user model: entry mid + 1/4 spread, exits at the bid (0.5 x spread), +15 % target sold at the limit (no exit cost); spreads 5 / 6.5 / 8 %; 10 % market both ways = stress.
Pass (all required, per variant): at 5, 6.5 AND 8 %: average per trade > 0 AND summed monthly net > 0 in fit AND CHECK; CHECK n >= 100 trades and >= 30 days; beats P0 on the
same days: day-level paired difference (variant day net - P0 day net, skipped days count as 0 for the variant), one-sided day-clustered sign-flip at 8 % over all days, BH q < 0.10 over the 5.
Reported: win %, avg win, avg loss, avg per trade, months positive / total, median and worst month, year by year, 10 % stress, avg without the top 1 % of trades; plus delta 0.35 (reference only).
Descriptive add-on (no pass role): P0 trades closed by the VWAP rule on the 1st / 2nd option bar after entry: count, share, avg net at 6.5 %.
Honesty notes: CHECK has been looked at by earlier tests (not a clean holdout); S1 is motivated by a lead seen in an earlier test that used CHECK; the base is negative (-4.4 % per trade at
6.5 %), so a day filter alone is expected to fail the profitability part -- reported plainly either way.

## Pre-registration 2026-11-25 17:15 PT -- CONFIRM-THEN-ENTER on P0 (BEFORE computing it; script `research/improve/confirm_entry.py`)
Motivation (descriptive, from the stress-filter run's P0 exit reasons, history only): 377 of 1,167 P0 trades (32 %) are closed by the VWAP rule on the first 5-min bar after entry,
avg -10.2 % net at 6.5 % (-5.3 % before costs) = 73 % of P0's total net loss; P0 before costs is ~+0.2 % per trade. The cushion / not-extended / pullback entries in `winrate_vwap.py`
filtered on the price AT the signal; waiting for the next bar's close was not tested.
Rules (one change vs P0; same picks, IV < HV gate as P0 at 07:00 PT, SPY-gap skip, exits, costs):
- C1: after the 07:00 PT signal, wait for the 07:00-07:05 PT 5-min stock bar to close. Enter at the first option bar at/after 07:05 PT ONLY if that bar closed on the trade's side of
  session VWAP (CALL above, PUT below); otherwise no trade.
- C2: wait for TWO bars (07:00-07:05 and 07:05-07:10 PT); enter at the first option bar at/after 07:10 PT only if both closed on the trade's side of VWAP.
Exits from the new entry exactly as P0 (VWAP stop on stock bars closed after the entry, +15 % -> hold while 5-min strong, floor +16, -40 %, sell by 12:45 PT).
Family = 2 (C1, C2), contract ATM primary (delta 0.35 reported). Pass = the same rule as the stress-filter pre-registration (avg per trade > 0 and summed monthly net > 0 at 5 / 6.5 / 8 %
in fit AND CHECK; CHECK n >= 100 / 30 days; day-level paired difference vs P0 one-sided sign-flip at 8 %, BH q < 0.10). Because skipping trades of a losing strategy 'beats' it trivially,
also reported (no pass role): per-trade change vs a null that drops the same number of random P0 trades (2,000 draws). Same reporting list as before.
