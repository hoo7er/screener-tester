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

### Result 2026-11-25 (PT) -- PRE-OPEN STRESS DAY FILTERS + SPY ALIGNMENT on P0: 0 of 5 pass; no filter picks bad days better than chance
Script `research/improve/stress_filters.py` (loader = firewall copy `vwap_smart_fw.py`; feature panel rebuilt by `build_feat.py`); tables `research/improve/stress_filters*.csv`, `null_dayskip.csv`.
Data dated < 2026-11-21 only. Base P0 reproduces the ledger exactly (ATM, 8 %: 1,167 trades / 525 days, -5.57 % per trade, fit -6.44 / CHECK -3.95).
ATM, user cost model, avg per trade (fit / CHECK) at 6.5 % | 8 %; win / avg win / avg loss at 6.5 %; months positive of 33 at 6.5 %:
- P0: -5.37 / -2.85 | -6.44 / -3.95; 35.6 / +16.4 / -16.0; 6. Worst month -486, median -152 (6.5 %).
- F1 skip VIX9D/VIX >= 1.00 (85 days): -5.14 / -2.24 | -6.22 / -3.34; 36.4 / +16.3 / -15.8; 8.
- F2 skip VIX up >= 10 % (45 days): -4.90 / -2.72 | -5.97 / -3.81; 5.   F3 skip VVIX >= 107.2 (fit p80; 84 days): -4.81 / -2.71 | -5.89 / -3.80; 6.
- S1 against SPY's 06:30-07:00 move (539 trades): -6.12 / -2.31 | -7.18 / -3.40; S2 with SPY (628): -4.70 / -3.28 | -5.78 / -4.38 -> S1 / S2 flip sign between fit and CHECK (noise).
- 10 % stress: every variant -9.4 to -10.2. Without the top 1 % of trades every variant -5.3 to -6.8 at 8 %. delta 0.35: F1 / F2 no help, F3 +0.5 pt, S1/S2 again flip.
Pass: 0 of 5 (every average and monthly sum is negative at every spread; the paired day test has p ~0 only because skipping days of a losing strategy always 'beats' it).
Descriptive null (drop the same number of RANDOM P0 days, 2,000 draws, change in avg per trade at 8 %): F1 fit +0.23 (null p95 +0.70, p 0.33) / CHECK +0.60 (p95 +0.61, p 0.05);
F2 fit +0.47 (p 0.05) / CHECK +0.13 (p 0.38); F3 fit +0.56 (p 0.09) / CHECK +0.15 (p 0.41). No filter beats random day-skipping in both periods. No change recommended.

### Result 2026-11-25 (PT) -- CONFIRM-THEN-ENTER (C1 / C2) on P0: 0 of 2 pass; waiting for confirmation is WORSE per trade
(Correction: the pre-registration heading says 17:15 PT; it was committed at 16:58 PT, before any C1/C2 computation.) Script `research/improve/confirm_entry.py`, table `confirm_entry.csv`.
Implementation bug found and fixed before reporting: v1 dropped every trade whose first option print came >= 5 min after the signal (520 of 1,167!) instead of checking the stock bars;
v1 numbers kept in `confirm_entry_v1_bug.csv` (also negative: C1 -6.35 at 8 %). Corrected rule checks the 07:00-07:05 (C2: and 07:05-07:10) PT stock bar closes vs VWAP.
ATM, avg per trade (fit / CHECK), 6.5 % | 8 %; gross before costs; trades:
- P0 -5.37 / -2.85 | -6.44 / -3.95; gross +0.19; 1,167.   C1 -6.86 / -3.64 | -7.92 / -4.72; gross -1.13; 788 (win 37.2, +15.5 / -18.3, 6 / 33 months positive).
- C2 -6.94 / -4.60 | -7.99 / -5.65; gross -1.55; 673. Random-drop null p95 at 8 %: fit -5.49 / CHECK -2.82 -> C1 / C2 are BELOW chance. delta 0.35 the same (C1 -6.41 vs -6.01).
Why: the confirmed trades give up the early move and still get VWAP-stopped soon after (154 of 788 C1 trades on the next bar, avg -13 %); the first-bar losers are not avoidable this way.

**Insights from this run (history, for the user):**
- P0 is ~break-even BEFORE costs (+0.19 % per trade, ATM). The user's costs (4.9 points at 6.5 %, 6 points at 8 %) are the whole loss -> any fix must raise the gross edge by >= 5 points
  or cut costs; day filters and entry delays move it by < 1 point.
- Exit mix of P0 (ATM, 6.5 %): 32 % of trades are VWAP-stopped on the first 5-min bar after entry (avg -10.2 % net, -5.3 gross) = 73 % of the total net loss; other VWAP stops 26 % (-17.3);
  the +15 % hold exits 23 % (+14.8) and target sells 6 % (+13.4) earn everything; flat-12:45 exits 11 % (-6.0).
- Data caveat: 45 % of P0 history trades (520 of 1,167) have no option print in the first 5 min after the 07:00 PT signal (some hours later or the next day) -> the history fills
  on illiquid contracts are later than a live 07:00 fill; this argues again for a liquidity gate (Stage B / U1 in LEDGER.md covers it).
- Forward paper bench: 1 trade day, 1 contract pair -> nothing can be said; 80 % of that day's picks were blocked by IV >= HV or spread > 8 %.

**Backlog update:** tested and closed: VIX term structure / VIX spike / VVIX day filters, SPY alignment at 07:00, confirm-then-enter (1 or 2 bars). Open (next runs):
- Contract delta 0.20 / 0.27 vs ATM / 0.35 with P0 (needs a Colab export; not built yet -- next run builds the target list + cell under research/improve/).
- Gross-edge levers only (costs are the whole loss): concentration (top 1-2 picks) and holding period remain; replacement picks only if the base turns positive.
- Cost lever: real Schwab spreads at entry vs time of day show 06:30-07:30 PT is the widest slot; a later fixed entry with the same picks was tested (top5_entry_times) -- no new test unless
  real-quote data grow.
No paper rule set proposed (nothing passed).

## Pre-registration 2026-11-26 15:40 PT -- PROFIT-TARGET EXITS on P0 (user: "can you add or are you testing other profit target exits?"; BEFORE computing; script `research/improve/target_exits.py`)
Already tested (not repeated): T5 / T8 / T10 / T12 / T15 plain, T15 + hold, half +8 / half hold (winrate_vwap, older symmetric cost model), T20/S18 and trail a10-15 on older signals without VWAP.
Base = P0 entries and stops unchanged (v2 top 5 at 07:00 PT, A ~7 DTE, IV < HV, skip SPY-gap days, VWAP stop until the target is reached, -40 % catastrophe, sell by 12:45 PT day 0).
ONE change per variant -- what happens at the profit target:
- X1 T20 + hold while 5-min momentum is strong, floor +21 (as P0 with +20 instead of +15).   X2 T25 + hold, floor +26.   X3 T30 + hold, floor +31.
- X4 plain resting limit +25 % (no hold).   X5 plain resting limit +35 %.
- X6 scale-out: half at a +15 % limit, the other half at a +30 % limit; the open half keeps the P0 stops (VWAP stop off once the first half filled, floor +16 for it).
- X7 trail after +15 %: floor = peak high - 10 points (instead of hold-while-firing), exit when an option bar's low touches the floor.
- X8 stock target: sell at the next option bar's open after a 5-min stock close >= 0.5 x ATR10 (daily, prior 10 days) in the trade's direction from the entry price.
Costs = user model: entry mid + 1/4 spread; limit-target fills (X4, X5, X6 legs, P0's plain +15 sale) pay no exit cost; every other exit sells at the bid (0.5 x spread); spreads 5 / 6.5 / 8 %, 10 % market both ways stress.
Contract ATM primary (delta 0.35 reported). Pass (per variant): avg per trade > 0 AND summed monthly net > 0 at 5, 6.5 AND 8 % in fit AND CHECK; CHECK n >= 100 / 30 days;
beats P0 on the SAME trades: day-clustered one-sided sign-flip on per-day mean paired differences at 8 %, BH q < 0.10 over the 8. Reported: win %, avg win / loss, months positive,
median / worst month, years, 10 % stress, without the top 1 % of trades, exit mix.

### Result 2026-11-26 (PT) -- PROFIT-TARGET EXITS X1-X8 on P0: 0 of 8 pass; best changes are +0.3 to +0.9 point per trade, all still negative
Script `research/improve/target_exits.py`; tables `research/improve/target_exits.csv`, `target_exits_mix.csv`. Base P0 reproduces the ledger (ATM 8 %: -5.57, fit -6.44 / CHECK -3.95; 1,167 trades).
ATM, avg per trade (fit / CHECK) at 8 %; win / avg win / avg loss at 6.5 %; months positive of 33 at 6.5 %; paired vs P0 on the same trades (fit / CHECK), p, q:
- P0 T15 + hold: -6.44 / -3.95; 35.6 / +16.4 / -16.0; 6.
- X1 T20 + hold: -6.19 / -3.77; 32.8 / +20.1 / -16.2; 6; +0.25 / +0.18, p 0.14.   X2 T25 + hold: -6.37 / -3.23; 7; +0.08 / +0.72, p 0.15.   X3 T30 + hold: -6.46 / -3.10; 8; -0.02 / +0.84, p 0.33.
- X4 limit +25: -6.49 / -3.47; 6.   X5 limit +35: -6.34 / -3.09; 28.3 / +25.6 / -16.0; 10; +0.11 / +0.85, p 0.19.
- X6 half +15 / half +30: -6.59 / -3.82; 37.5 % win (highest); 5.   X7 trail 10 after +15: -6.06 / -3.88; 4; +0.38 / +0.06.   X8 stock +0.5 ATR10: -6.64 / -3.35; 26.0 / +27.9 / -15.7; 9.
- 5 % spread: best CHECK X3 -0.92 (fit -4.29); 10 % stress: all -7.1 to -11.4. Without the top 1 % of trades: all -6.2 to -6.8 at 8 %. Min q 0.37.
- delta 0.35: X1 (+0.55 / +0.54, p 0.05) and X3 (+0.85 / +0.42, p 0.05) improve in both periods but stay at -5.3 to -5.5 % per trade at 8 % (q 0.37-0.40; reference only).
Why exits cannot fix it: 58 % of trades are VWAP-stopped before reaching ANY target (avg -13.4 % at 6.5 %); a target only changes the ~40 % that survive. Higher targets
lower the win rate about as much as they raise the average win. The lever is still entry selection (fewer first-bar VWAP stops), not the target.
No paper rule set proposed.

## Pre-registration 2026-11-26 16:05 PT -- COMBINATION GRID C1 on the v2 option data (user: "both. I want a complete variety testing on all possible combinations"; BEFORE computing; script `research/improve/combo_grid.py`)
Every combination of the dimensions below (15,552 variants), v2 top-5 picks at 07:00 PT, profile A (~7 DTE), data dated < 2026-11-21:
- contract {ATM, delta 0.35} x IV gate {IV < HV20, none} x SPY-gap skip (>= 1 %) {on, off} x VIX day filter {none, skip VIX9D/VIX >= 1.00, skip VVIX >= fit p80}
  x side {all, against SPY's 06:30-07:00 PT move, with it} x conviction {all v2 picks, also picked by v2 step-3-doubled, also picked by the OLD checklist}
  x volatility {all, hv20 >= fit-period median of the picks} x entry {at signal, C1 confirm one 5-min close on the trade's side of VWAP then enter 07:05 PT}
  x exit {P0 T15 + hold, X1 T20 + hold, X2 T25 + hold, X3 T30 + hold, X4 limit +25, X5 limit +35, X6 half +15 / half +30, X7 trail 10 after +15, X8 stock +0.5 ATR10}
  x timing {sell by 12:45 PT day 0, time stop day 2 12:45 PT}. VWAP stop + -40 % catastrophe as in P0. (No pick rank is stored, so 'conviction' overlap stands in for top-1/top-3.)
Costs = user model (entry mid + 1/4 spread, limit-target fills no exit cost, all other exits at the bid); spreads 5 / 6.5 / 8 %, 10 % stress.
Protocol (multiple-testing safe): DISCOVERY on FIT only (< 2025-12-30): eligible = fit n >= 150 trades and >= 40 days; rank by fit average per trade at 8 %; keep the top 20 with at most
4 per exit rule. ONLY those 20 are opened on CHECK. PASS = avg per trade > 0 AND summed monthly net > 0 at 5 / 6.5 / 8 % in fit AND CHECK; CHECK n >= 100 / 30 days; > 0 without the top 1 %
of trades; beats P0 on the same days (per-day mean net of the variant minus P0's per-day mean net on the days both trade, one-sided day-clustered sign-flip at 8 %), BH q < 0.10 over the 20.
Selection-bias report (no pass role): rank correlation of fit vs CHECK average across all eligible variants, and the share of all variants with CHECK average > 0.

### Result 2026-11-26 (PT) -- COMBINATION GRID C1: 0 of 20 pass; fit rankings do not carry into CHECK (rank correlation -0.05)
(The pre-registration heading says 16:05 PT; it was committed at 15:48 PT, before any grid computation.) Script `research/improve/combo_grid.py`; tables `combo_grid_all.csv.gz` (all 15,552 variants:
fit n / avg and CHECK n / avg at 8 %), `combo_grid_top20.csv` (the 20 opened on CHECK + P0), `combo_grid_summary.csv`.
- 15,552 variants, 11,430 eligible (fit n >= 150 / 40 days). Only 0.24 % of eligible variants are > 0 in FIT at 8 %, 0.77 % in CHECK. Fit-vs-CHECK rank correlation -0.05: being good in fit
  says nothing about CHECK -> the grid is mostly noise around a negative mean.
- The fit top 20 all share one corner: delta 0.35, NO IV gate, skip VIX9D/VIX >= 1, trade WITH SPY's 06:30-07:00 move, picks also chosen by the OLD checklist (~235 fit / ~120 CHECK trades).
  Best fit: + X7 trail 10 after +15, flat 12:45: fit +1.6 / CHECK -5.1 % per trade at 8 % (2024 +7.8, 2025 -2.1, 2026 -5.1). Fit positives come from 2024.
- Closest miss (#5): same corner + X3 T30 + hold + hold to day 2 12:45 + SPY-gap skip: 8 % fit +0.89 / CHECK +1.33, 6.5 % +1.96 / +2.40, 5 % +3.02 / +3.48; win 35.0 %, +38.3 / -17.4,
  13 / 33 months positive, worst month -144; 10 % stress -2.9 (CHECK); 2025 -0.99. FAILS: -1.23 without the top 1 % of trades (a few big winners carry it) and q 0.11 (p 0.06).
  Picked as 1 of 20 out of 11,430 with ~zero fit/CHECK correlation -> consistent with luck. Not a candidate; no paper rule set proposed.
- P0 for reference in the same run: fit -6.44 / CHECK -3.95 at 8 % (reproduced).
Next grid (per the updated weekly task, 2026-11-26): add delta 0.20 / 0.27 once exported, pick ranks, and new exits / entries as new dimension values.

### Run 2026-11-28 16:45 PT (Saturday improvement run)

**Insights (before any new computation; forward data read for ideas only, never scored):**
1. Paper bench: still ONE trade day (Nov 24, RKLB PUT, ATM + d30; `paper/trades.csv`, `picks_*`, `quotes_*` last modified Nov 24). No paper rows for Nov 25 or Nov 27 -> the bench did not run
   (Colab not started) on 2 of the 3 sessions since. Nothing can be said about rule sets P0-P7 forward; the bench itself is the bottleneck for forward evidence.
2. On that one day the 4 VWAP-based sets (P0/P1/P2/P4) lost -1.6 % (ATM) / -3.3 % (d30) on the entry bar while P3 (ATR stop) made +12 %: the same first-bar VWAP stop leak seen in history
   (32 % of P0 trades, 73 % of the net loss). One day, n = 2 contracts -> anecdote only.
3. Forward direction tallies (LEDGER, frozen): 6 days / 30 top-5 signals, 07:00 PT P1 right 33.3 % vs random 33.3 % -> no edge visible yet; too early.
4. History (C1 grid, 11,430 eligible variants): fit/CHECK rank correlation -0.05 and only 0.24 % of variants > 0 in fit at 8 % -> combining existing filters / exits is noise around a
   negative mean. The gross edge before costs (+0.2 % per trade) is the binding constraint; costs (~6 points at 8 %) are the whole loss.
5. Real spreads (LEDGER, Schwab logger, 2 days): ~21-DTE ATM median 6.1 % vs ~7-DTE ATM 8.8 %; first hour (06:30-07:30 PT) widest (14 %). The user's 5-8 % gate is met far more often
   on ~21-DTE contracts and later in the morning -> contract tenor is a cost lever not yet in the grid.

**New ideas added to the backlog (rationale):**
- I1 FEWER, MORE VOLATILE TRADES: per day keep only the 2 v2 picks with the highest hv20 (known at 07:00 PT). Rationale: the user wants volatile names; option % moves scale with the stock's
  volatility while the % cost is fixed, so the most volatile picks should cover the ~6-point cost best; fewer trades also concentrate on the highest-leverage names.
- I2 EARLY TIME EXIT 08:30 PT: sell anything still open at 08:30 PT (90 min after entry). Rationale: any edge of a 07:00 squeeze signal should show in the first 1-2 hours; later hours add
  theta and VWAP whipsaw (12:45 flat exits avg -6 %).
- I3 ~21-DTE CONTRACT (profile B) as a grid value: lower real spreads (6 vs 9 %), less theta; the grid had only ~7 DTE.
- I4 STOP RULE as a grid dimension: VWAP 1 close (P0) / 2 closes in a row / VWAP stop off for the first 15 min. Each was tested alone with plain T15 on 2026-11-23 (all worse), never with the
  hold exits, filters or ~21 DTE; joins the grid because the first-bar stop is the largest single loss.
- Delta 0.20 / 0.27 contracts: target list + Colab cell built this run (`research/improve/delta_targets.csv`, `colab_delta_export.py`); data needs the user's Colab run.

## Pre-registration 2026-11-28 16:45 PT -- SINGLE IDEAS I1 / I2 and COMBINATION GRID C2 (BEFORE computing; script `research/improve/combo_grid2.py`)
Data dated < 2026-11-21 only (fit < 2025-12-30, CHECK 2025-12-30 .. 2026-11-20). Costs = user model: entry mid + 1/4 spread; limit-target fills no exit cost; all other exits at the bid (0.5 x spread);
spreads 5 / 6.5 / 8 %; 10 % market both ways = stress. Option bar prices = mid.
(a) Single ideas (family of 2), each ONE change vs P0 (v2 top 5 at 07:00 PT, profile A ~7 DTE, ATM, IV < HV20, skip SPY-gap days >= 1 %, VWAP stop, +15 % -> hold while 5-min strong, floor +16,
-40 % catastrophe, sell by 12:45 PT day 0):
- I1 top 2 by hv20: per trade date, rank that day's v2 picks (all v2 top-5 picks of the day, before any other filter) by hv20 descending (ties by ticker); trade only ranks 1-2.
- I2 time exit 08:30 PT: sell at the open of the first option bar at/after 08:30 PT (11:30 ET) day 0 at the bid; everything else as P0.
Pass (each): avg per trade > 0 AND summed monthly net > 0 at 5, 6.5 AND 8 % in fit AND CHECK; CHECK n >= 100 trades and >= 30 days; > 0 without the top 1 % of trades; beats P0 on the
same days (per-day mean net minus P0's per-day mean net on days both trade, one-sided day-clustered sign-flip at 8 %, 4,000 draws), BH q < 0.10 over the 2. delta 0.35 reported as reference.
For I1 also reported (no pass role): change vs dropping the same number of random P0 picks per day (2,000 draws).
(b) Combination grid C2 = every combination of (C1 dims + new values; 279,936 variants):
- profile {A ~7 DTE, B ~21 DTE} (NEW) x contract {ATM, delta 0.35} x IV gate {IV < HV20, none} x SPY-gap skip {on, off} x VIX filter {none, skip VIX9D/VIX >= 1.00, skip VVIX >= fit p80}
  x side {all, against SPY's 06:30-07:00 PT move, with it} x conviction {all v2, +v2 step3x2, +old checklist} x volatility {all, hv20 >= fit median of the picks}
  x day cap {all picks, top 2 by hv20 per day (I1)} (NEW) x entry {at signal, C1 confirm one 5-min close on the trade's side of VWAP then enter 07:05 PT}
  x stop rule {VWAP 1 close, VWAP 2 closes in a row, VWAP stop off for the first 15 min after entry} (NEW)
  x exit {P0 T15+hold, X1 T20+hold, X2 T25+hold, X3 T30+hold, X4 limit +25, X5 limit +35, X6 half +15 / half +30, X7 trail 10 after +15, X8 stock +0.5 ATR10}
  x timing {sell by 12:45 PT day 0, time stop day 2 12:45 PT, sell by 08:30 PT day 0 (I2, NEW)}. -40 % catastrophe always on.
- Protocol as C1: DISCOVERY on FIT only; eligible = fit n >= 150 and >= 40 days; rank by fit avg per trade at 8 %; top 20 with at most 4 per exit rule; ONLY those 20 opened on CHECK;
  PASS = the single-idea pass rule above with BH over the 20. Selection-bias report: fit-vs-CHECK Spearman over all eligible variants; share with CHECK avg > 0.
Honesty notes: CHECK has been used by earlier tests (not a clean holdout); profile B and the stop variants were tested alone before (negative); I1 / I2 are new.

### Result 2026-11-28 (PT) -- SINGLE IDEAS I1 / I2: 0 of 2 pass. COMBINATION GRID C2 (279,936 variants): 0 of 20 pass; fit/CHECK rank correlation -0.18
Script `research/improve/combo_grid2.py` (run log `combo_grid2_run.log`); tables `single_I1_I2.csv`, `combo_grid2_top20.csv`, `combo_grid2_summary.csv`, `combo_grid2_dimvalues.csv`,
`combo_grid2_all.csv.gz` (every variant: fit n / days / avg and CHECK n / avg at 8 %). Data dated < 2026-11-21. P0 reproduces the ledger exactly (ATM, 1,167 trades, 8 %: fit -6.44 / CHECK -3.95).
Single ideas (ATM; avg per trade fit / CHECK at 6.5 % | 8 %; win / avg win / avg loss at 6.5 %; months positive of 33 at 6.5 % / 8 %; paired vs P0 at 8 %):
- P0: -5.37 / -2.85 | -6.44 / -3.95; 35.6 / +16.4 / -16.0; 6 / 3; median month -153, worst -486; 10 % stress -9.8; w/o top 1 % -6.70; 2024 -6.9, 2025 -6.1, 2026 -4.0.
- I1 top 2 by hv20 (628 trades): -5.32 / -3.98 | -6.40 / -5.07; 35.0 / +14.7 / -15.4; 4 / 3; median month -81, worst -346; 10 % -10.2; w/o top 1 % -6.67; 2024 -7.9, 2025 -5.3, 2026 -5.1;
  paired -0.57 (p 0.84, q 0.84). vs dropping the same number of random picks per day: fit +0.05 (null p95 +1.16, p 0.59), CHECK -1.13 (p95 +1.35, p 0.90) -> the most volatile picks are
  NOT better; FAIL.
- I2 sell by 08:30 PT (1,167 trades; 110 of them have their first option print after 08:30 PT and are sold on the next bar): -5.37 / -2.67 | -6.47 / -3.77; 34.8 / +15.4 / -15.0; 6 / 3;
  worst month -496; 10 % -9.7; w/o top 1 % -6.65; paired +0.32 (p 0.10, q 0.19). A 3-hour shorter hold gives the same result as P0 -> P0's money is made / lost in the first 90 minutes; FAIL.
- delta 0.35 (reference): P0 -5.85 / -6.34, I1 -4.19 / -7.14, I2 -6.07 / -6.92 at 8 %.
Combination grid C2: 279,936 variants, 179,010 eligible (fit n >= 150 / 40 days). Share of eligible variants > 0 at 8 %: 3.4 % in fit, 0.35 % in CHECK; fit-vs-CHECK Spearman -0.18
(being good in fit predicts being WORSE in CHECK).
- The fit top 20 are ALL one corner: profile B (~21 DTE) delta 0.35, IV < HV, skip SPY-gap, skip VIX9D/VIX >= 1, WITH SPY's move, +v2 step3x2 picks (270 fit / 146 CHECK trades, 90 CHECK days),
  differing only in stop / exit / timing. Fit avg +70 to +72 % per trade at 8 %, but -5.4 to -6.3 % without the top 1 % of trades, 2024 +175 %, 2025 -1.4 to -3.5 %, and CHECK -8.3 to -11.1 %
  (6.5 %: -7.2 to -10.0; 5 %: -6.1 to -8.9); paired vs P0 +20 pt (p 0.19-0.39, q 0.39). Best fit: B d35 + VWAP 2 closes + X7 trail + day 2: fit +71.7 / CHECK -10.3 at 8 %. FAIL (all 20).
- Why the fit top is meaningless (data-quality finding, descriptive): the 2024 profile-B delta-0.35 option bars contain impossible prints, e.g. GLW 2024-06 34 put (spot 34.81) first print $0.05,
  high $9.90 (4 bars); BE 2024-12 16 call $0.13 -> $8.30; ABBV 2024-11 185 put $0.24 -> $14.85. A handful of such trades (+1,000 % and more) carry the fit average. The ranking by fit
  AVERAGE is therefore dominated by bad prints; the CHECK side has none of them and is uniformly negative.
- Dimension values (mean over eligible variants, fit / CHECK at 8 %, descriptive): profile A -5.95 / -5.08 vs B -3.90 / -6.54; ATM -6.21 / -5.46 vs d35 -3.63 / -6.18; flat 12:45 -4.71 / -5.42,
  day 2 -5.15 / -6.22, 08:30 PT -4.90 / -5.82; stop rules equal (-5.76 / -5.90 / -5.81 CHECK); best CHECK exit X8 stock +0.5 ATR -5.27, worst X6 -6.02; with SPY -5.34 vs against -6.31;
  IV gate in CHECK -6.40 vs none -5.46; day cap top 2 -5.92 vs all -5.75. Every value of every dimension is negative in both periods.
Honesty notes: CHECK has been used by earlier tests; the bad-print problem was found AFTER the grid ran (no rule was changed and no pass depends on it: nothing passes with or without it).

**Insights from this run (history, for the user):**
- Neither fewer / more volatile picks (I1) nor a much shorter hold (I2) changes P0's ~-4 to -6 % per trade at the user's spreads; P0 is decided in the first 90 minutes.
- ~21-DTE contracts and alternative VWAP stop rules do not help either (CHECK -6.5 vs -5.1 for ~7 DTE; stop rules identical within 0.15 pt).
- Two grids (15.5k and 280k variants) now agree: no combination of the existing entry filters, contracts, stops, exits and timings is positive after the user's costs in CHECK; the fit
  ranking carries no information (rho -0.05, -0.18). More combinations of the same ingredients will not find profit; a NEW source of gross edge (entry signal) is needed.
- Data quality: the v2 option exports have impossible prints (mostly 2024, illiquid ~21-DTE OTM contracts). Next grid pre-registers a print-sanity rule (option first print within
  0.25x-4x of the Black-Scholes value from hv20, and no bar high > 5x the entry within 30 minutes) and ranks discovery by the fit average WITHOUT the top 1 % of trades.

**Backlog update:** tested and closed this run: I1 top 2 by hv20, I2 sell by 08:30 PT, profile B / stop rules inside the grid. Open:
- Delta 0.20 / 0.27: target list `research/improve/delta_targets.csv.gz` (24,004 rows = same 6,001 pick-profiles x {d20, d27} x {A, B}; median OTM distance A 4.8 % / 3.5 %) and Colab cell
  `research/improve/colab_delta_export.py` (writes Drive `screener_results/v2_picks_5min_delta/`). NEEDS THE USER to run it (Alpaca keys in Colab Secrets); then they join grid C3.
- Grid C3 changes (pre-register next run): print-sanity filter + robust (trimmed) fit ranking as above; delta 0.20 / 0.27 if exported; pick ranks 6-10 still need an export.
- Only remaining real lever per both grids: a stronger ENTRY signal (gross edge >= +6 points per trade). Candidate for the research agent, not this grid.
No paper rule set proposed (nothing passed).
