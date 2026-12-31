# Research ledger

Append-only log of automated research runs. All times are Pacific (PT).
Rules every run follows: fit = first 2/3 of distinct trade dates, CHECK = last 1/3 (never tuned on CHECK).
A **finding** needs: same sign in fit and CHECK; CHECK n >= 100 trades and >= 30 days; CHECK avg option return
after costs > 0; beats `control_random` (same exit, same profile) with a day-clustered sign-flip p that stays < 0.10
after Benjamini-Hochberg over **every** variation tested (cumulative); still > 0 at both 2.5% and 5% spread.
Everything else is exploratory. Returns are real Alpaca historical option bars replayed (some prints stale/illiquid);
the stock universe has survivor bias. Nothing here is a promise of profit.

Cost convention: `ret_after = strict-fill return (the *_s columns) - 2.5` (5% spread, half paid on entry);
2.5% spread = `- 1.25`. A stress case (`- 5.0`) is also stored.

---

## Run 2026-11-17 18:17 PT (first run)

**Data used** (Drive `screener_results`, read-only): `multi_entries_v2.csv` (8,527 rows / 6,426 unique entries, 12 entry sets),
`multi_real_results.csv` (11,688 entry x profile rows with a real ATM contract; exits T13/S25, MOM1, MOM2, TRAIL15/10, raw and strict),
`cell37_scenarios.csv` (summary only). 180 trade dates 2024-03-06 .. 2026-11-12; fit < 2025-12-30 <= CHECK (60 CHECK days).

**Could not use this run:** `cell37_scenario_trades.csv` (18 MB) and both pickles (`cell37_option_bars.pkl` 94 MB,
`multi_stock_bars.pkl` 89 MB) are over the Drive connector's 10 MB download limit. So no new exit paths (scale-out,
other trails, scaled entries) and no stock-bar features (gap, relative volume, SPY/QQQ/sector alignment) could be computed.
The entries file also lacks `rib_1h`, `mcol`, `run_dir`, so ribbon/1H alignment and momentum-run filters were not testable.

**What was tested (366,932 variations in total)**
- Atoms (thresholds = fit-sample quintiles, per profile): atr_pct, opp, fired (fire age), tight bars, time of day,
  option price, premium % of stock, IV proxy (premium% / sqrt(DTE)), moneyness, bars_with_trades_pct, same-day call share
  so far (breadth, causal), side-with-breadth, signals so far today, stock price, DTE; side; setup; squeeze dot colour
  (green/red/orange/black, compressing); weekday; first vs repeat entry on a ticker that day; membership in each of the 12 entry sets
  (screener_top5, score_setup_70, dot_fire_after_hot, hot_fire_hiatr, fire-age sets, controls) and their negations.
- Every single atom and every pair (AND), x 4 exits (T13/S25, MOM1, MOM2, TRAIL15/10) x 2 profiles (A ~7 DTE, B ~21 DTE).
- Run 1: all contracts -> 196,920 variations. Run 2: only contracts with bars_with_trades_pct >= 40 and the liquidity atoms removed -> 170,012.
- BH applied over the cumulative 366,932. Secondary "pre-registered" protocol: top 25 per profile by FIT average, BH over those 50 only.

**Baselines (CHECK, strict fills, 5% spread)**
| profile | exit | all entries avg | control avg | all-contracts win% |
|---|---|---|---|---|
| A | T13/S25 | -9.6% | -8.9% | 58.8% |
| A | MOM1 | -6.7% | -5.0% | 52.2% |
| A | TRAIL15/10 | -5.2% | -4.8% | 40.1% |
| B | T13/S25 | -11.4% | -11.8% | 55.6% |
| B | MOM1 | -6.6% | -7.2% | 52.0% |
| B | TRAIL15/10 | -4.4% | -0.6% | 37.4% |
Liquid contracts only (bars_with_trades_pct >= 40): every exit is worse, -7% to -13% (A TRAIL -7.1%, B TRAIL -11.0%).

**Survivors: none.** Smallest BH q over all variations = 0.98 (run 1) and 1.0 (run 2). Pre-registered protocol: best q = 0.70 (run 1), 1.0 (run 2).
In the liquid universe only 2 of 85,252 eligible variations were positive in both fit and CHECK, and none beat control significantly.
Best-in-fit filters did not carry over: in the liquid universe the 50 pre-registered filters (FIT +0.4..+9.6%) were negative in CHECK 90% of the time (CHECK -18.5..+4.6%; only 3 had enough CHECK trades). In run 1 they looked better (FIT +12..+30%, 76% positive in CHECK) only because they select illiquid contracts (see below).

**Most important observation (a data artifact, not an edge)**
Returns rise steadily as contract liquidity falls. By bars_with_trades_pct quintile (CHECK, TRAIL15/10): A +1.4, +0.1, -7.3, -8.4, -12.1;
B +12.6, -0.7, -6.8, -10.9, -11.4. MOM exits show the same gradient. Every "positive" filter in run 1 (e.g. B TRAIL15/10
`opp <= 70 & bars_with_trades_pct <= 13%`: CHECK +26%, n=116) leans on the least-traded contracts. That is what stale or sparse prints
do to a replay (fills at prices that weren't really there), and bars_with_trades_pct is measured over the holding period, so it
isn't known at entry. Real spreads on those contracts are also far wider than 5%. **The "wider trailing stops lose least" result
probably owes much of its edge to illiquid contracts too.** Treat illiquid-contract results as unreliable.

**Dead ends this run (none passed; don't repeat as single/pair filters on these exits):**
opp thresholds; squeeze dot colour / compressing; fire age; tight-bar count; ATR quintiles; time of day (06:45-10:00 PT window);
weekday; call vs put; setup flag; option price / premium% / IV proxy / moneyness / DTE quintiles; same-day breadth & side-with-breadth;
signal count today; repeat ticker entries; membership in any existing entry set (incl. screener_top5, hot_fire_hiatr); all pairs of these.

**Exploratory only (failed fit/CHECK sign or BH; noted so they are not re-mined):** A TRAIL15/10 with mid call-share days and high ATR or high premium
(CHECK +9..+11% but FIT -7..-9%, sign flip); B MOM1/MOM2 `opp <= 70 & IV-proxy quintile 4` (CHECK +0.6%, FIT -9.6%).

**Next ideas**
1. Get the exit-path data under 10 MB per file so exits can be replayed: e.g. gzip `cell37_scenario_trades.csv` (or split by profile/year),
   and save option bars / stock bars as per-year `.csv.gz` or parquet parts. Then test scale-out, trailing variants, momentum-fade and time stops
   with **liquid contracts only**.
2. Add `rib_1h`, `mcol`, `run_dir`, gap and relative volume to the entries export so ribbon/1H alignment, momentum run length, gap and RVOL filters can be tested.
3. Build a liquidity-aware cost: a per-contract spread estimate (e.g. from high-low of trade bars or quote data), and require
   bars_with_trades_pct measured **before** entry, not over the hold.
4. Re-check the 70 Cell-37 exit scenarios split by liquidity tier to see whether the TRAIL advantage survives on liquid contracts.

Files: `research/results/2026-11-17_1824.csv.gz` (baselines, liquidity table, top/pre-registered rows, 200 lowest-p eligible rows per run),
scripts `research/scripts/run1.py` (run 1) and `run2.py` (run 2: `python -I run2.py <dl> <out> 40 196920`).

---

## Run 2026-11-17 21:17 PT (run 2)

**Data used** (Drive `screener_results`, read-only; no new files since run 1): `multi_entries_v2.csv`, `multi_real_results.csv` (same 180 days,
fit < 2025-12-30 <= CHECK, 60 CHECK days), plus for the first time `real_exit_trades.csv` / `real_exit_trades_round2.csv` (recent replay,
2026-09-23 .. 2026-11-16, 30-31 days, 28 + 16 exit rules) joined to `real_plan_cache.csv` for bars_with_trades_pct.
Still blocked: `cell37_scenario_trades.csv` (18 MB) and both pickles are over the connector's 10 MB limit (re-tried, same error).

**What was tested (70,690 new variations; cumulative 437,622; BH uses the cumulative count)** -- all new idea families, nothing from run 1 repeated:
- (a) Causal history atoms (only past trades whose exit is before the entry date): ticker's past mean return / win rate / same-side mean
  for the same exit, ticker has/has-no history, global regime = mean of the last 50 closed trades, days since the ticker's previous
  signal, number of signals on the ticker in the past 90 days, same side vs flipped side vs previous signal, first-ever signal.
  Singles (464), pairs among them (10,590), and each paired with every run-1 atom (59,498), x 4 exits x 2 profiles.
- (b) 128 pre-registered ML selectors: Ridge and HistGradientBoosting (return target), Logistic and HGB classifier (win target), trained on
  FIT only, thresholds from time-blocked 5-fold out-of-fold FIT predictions, keep top 10/20/30/50 %. bars_with_trades_pct NOT a feature.
- (c) 10 meta-exit rules: per trade pick the exit (T13/S25, MOM1, MOM2, TRAIL15/10) with the highest HGB-predicted return, keep top x %.

**Survivors: none.** min BH q = 1.0 (cumulative, this-run-only, and within the 138 pre-registered ML/meta rules alone).
49,235 variations met the CHECK size rule (n >= 100, >= 30 days); only 30 were positive in both FIT and CHECK (0.06 %), 25 of those beat control,
best sign-flip p = 0.01 (A TRAIL15/10 `n_sig_90d>8 & in_control_random`, CHECK +1.1 %, n=145, liquid-only -1.5 %) -- consistent with chance at this scale.
- ML selectors: **0 of 128 positive in CHECK** (best A T13/S25 hgbc:win top10 %: CHECK -4.5 %, win 67.9 %). Most top-decile picks were worse in CHECK than FIT.
- Meta-exit: all negative in CHECK (A -5.7..-8.2 %, B -3.0..-6.5 %); picking the "best" exit per trade does not generalise.
- History atoms: ticker past performance, regime, and signal recency/frequency carry no stable information. The few positive CHECK pairs
  all ride a run-1 dead end (cheap / OTM options: entry_px <= 2.33, mny <= -0.49 on A TRAIL15/10) and have 2025 negative.

**Liquidity artifact confirmed on the recent 30-day exit grid (exploratory: < 30 days, no fit/CHECK split)** -- answers run-1 idea 4 for recent data:
on contracts with bars_with_trades_pct >= 40 **every one of 44 exit rules is negative** after 5 % spread (A: -8.0 % TRAIL15/10 best, MOM1 -8.3 %,
T13/S15 -8.8 %; B: -10.3 % T13/S15 best, TRAIL15/10 -10.8 %); on illiquid contracts the same rules show +5..+35 % (hold-to-time T-/S- A +35 %).
So "no target / wide trail loses least" is mostly an illiquid-print effect. The overall B T-/S- +4.5 % is entirely illiquid (liquid -21.3 %).
Tighter stop helps a little on liquid contracts (A T13/S15 -8.8 vs T13/S25 -10.9) -- noted, not a finding.

**Dead ends added (don't repeat):** ticker past-result filters, global regime (last-50 trades) filter, days-since-last-signal / 90-day signal
count / side flip vs previous signal, their pairs with run-1 atoms; Ridge/Logit/HGB top-k selectors on the run-1 feature set + history;
model-picked per-trade exit among the 4 stored exits.

**Next ideas**
1. Same blocker as run 1: exit-path data (`cell37_scenario_trades.csv`, option and stock bars) must be split into < 10 MB parts
   (e.g. per profile and year, `.csv.gz`) before scale-out, new trails, scaled entries or stock-bar features (gap, RVOL, SPY/QQQ alignment) can be tested.
2. Evaluate everything on liquid contracts only, using a liquidity measure known AT ENTRY (e.g. trade count / volume of the contract in the
   prior session), not bars_with_trades_pct over the hold. Needs pre-entry option bars (in the pickle).
3. Use the logged real bid/ask quotes (add-option-quote-logger) once enough forward days exist, to replace the flat 5 % spread with real spreads.
4. If more entry features are exported (rib_1h, mcol, run_dir), test ribbon/1H alignment and momentum run length.

Files: `research/results/2026-11-17_2122.csv.gz` (run-3 top / ML / lowest-p rows, the 30 FIT+CHECK-positive rows, recent exit grid by liquidity),
script `research/scripts/run3.py` (`python -I run3.py <dl> <out> 366932`).

---

## Run 2026-11-18 00:17 PT (run 3)

**Data used** (Drive `screener_results`, read-only; no new result files since run 2): `multi_entries_v2.csv`, `multi_real_results.csv`
(same 180 days, fit < 2025-12-30 <= CHECK, 60 CHECK days, 11,688 entry x profile rows), and for the first time `tradability_log.csv`
(240 real bid/ask quotes, 15 tickers, logged 2026-11-16/17) and `cell37_scenarios_by_year.csv`.
Still blocked: `cell37_scenario_trades.csv` (18 MB, re-tried) and both pickles (> 10 MB connector limit).
Repo replay trades carry rib_1h / mcol / run_dir, but they overlap the option results on only 11 days (452 rows) -- too few to test; skipped.

**What was tested (214,206 new variations; cumulative 651,828; BH uses the cumulative count)** -- new families only:
- (a) **Causal ticker liquidity known at entry** = mean bars_with_trades_pct of the ticker's earlier trades whose exit is before the entry date
  (corr. with the trade's own in-hold liquidity: 0.74 on A, 0.67 on B, so it is a usable pre-entry proxy). 96 single tiers (>= / < 20..60, history >= 3/10),
  then inside tiers `cliq>=40`, `cliq>=30`, `c_hist>=3`: every run-1 atom (3,148) and every pair of run-1 atoms (194,503 three-way conditions).
- (b) Within-bar ranking: keep top 1/2/3 signals of the same decision bar by opp / atr_pct / tight / fired / premium%, high or low (240).
- (c) Portfolio rules: skip if the ticker is already held; max 3/5/10/20 open positions, with/without that rule (72).
- (d) Pre-registered triples: 25 run-1 atoms with the best FIT average per profile x exit -> all triples (16,147).
- (e) Cost realism: spread model fitted on the real logged quotes, log(spread%) = 1.31 + 0.28 log(mid) - 0.04 log(DTE) (resid sd 0.72),
  applied per trade. Estimated median spread on the historical contracts: A 4.7-5.3 %, B 5.1-5.8 % -> real-quote cost is about the flat 5 % assumption
  (baselines move by only 0.0-0.5 pt, e.g. A TRAIL15/10 CHECK -5.2 % flat vs -5.4 % modelled; B T13/S25 -11.4 vs -11.9). Caveat: 15 tickers, 2 days, liquid names only.

**Survivors: none.** min BH q = 1.0 (cumulative and this-run-only); within the 408 small pre-specified rules (liq tiers, bar rank, portfolio) min q = 1.0.
143,515 variations met the CHECK size rule; 207 were positive in both FIT and CHECK (0.14 %), 174 of those beat control; best sign-flip p = 0.011
(B MOM1 `call_share>0.47 & entry_px<=3.68 & tight>8`, CHECK +1.0 %, n=100) -- expected by chance at this scale.
- Causal-liquidity tiers alone: **0 of 92 positive in CHECK** (best B TRAIL15/10 `cliq>=50` -0.6 %, n=472). Liquid tickers are not better; the
  illiquid-print effect is not something a pre-entry liquidity filter can harvest (and it would not be fillable anyway).
- Bar ranking: 0 of 240 positive in CHECK (best A TRAIL15/10 top-1 by fire age -2.1 %). Portfolio caps / no-duplicate: 0 of 72 positive (best -3.9 %).
- 70 Cell-37 exit scenarios by year: **0 of 70 positive in ANY single year (2024, 2025, 2026)** -- the exit grid has no year where it works.

**Exploratory only (not findings; noted so they are not re-mined).** The only conditions positive in FIT, CHECK and every year are again cheap options:
A TRAIL15/10 `[cliq>=40] fired>8 & entry_px<=2.33` (CHECK +5.2 %, win 50 % [Wilson ~40-60], n=108, 49 days, raw p=0.076; liquid-in-hold subset +2.8 %, n=99);
B TRAIL15/10 `side=CALL & entry_px<=3.68 & tight>4` (CHECK +8.3 %, n=118, but liquid-in-hold subset -3.7 %). Same cheap/OTM family as run-1's dead end;
on B it depends on illiquid contracts. Worst-10 % average loss in these sets is about -47..-64 %.

**Dead ends added (don't repeat):** causal ticker-liquidity tiers and their 1- and 2-atom refinements; within-bar top-k ranking by opp/atr/tight/fired/premium;
max-open-position caps and skip-if-already-held; triples of the best-FIT run-1 atoms. Flat 5 % spread vs quote-based spread model: not the reason results are negative.

**Next ideas**
1. Still the main blocker: split `cell37_scenario_trades.csv` and the option/stock bar pickles into < 10 MB parts (per profile/year, `.csv.gz`) so
   new exit paths (scale-out, ATR-based trails, time-of-day exits, scaled entries) and stock-bar features (gap, RVOL, SPY/QQQ alignment) can be tested.
2. Pre-register ONE hypothesis for forward data only (no more mining): A ~7 DTE, TRAIL15/10, ticker causally liquid (past bars_with_trades_pct >= 40),
   option premium <= ~$2.33, fire age > 8. Evaluate only on trades after 2026-11-18 once >= 100 trades / 30 days exist, with real logged spreads.
3. Re-export entries with rib_1h / mcol / run_dir for the full 2024-2026 history so ribbon/1H alignment and momentum-run length can be tested on option returns.
4. Grow the real-quote log (tradability_log) across more tickers/days to replace the flat spread with a per-ticker estimate.

Files: `research/results/2026-11-18_0024.csv.gz` (real-spread baselines, all liq-tier / bar-rank / portfolio rows, top rows per family, 40 lowest-p FIT+CHECK-positive rows),
script `research/scripts/run4.py` (`python -I run4.py <dl> <out> 437622`).

---

## Run 2026-11-18 03:18 PT (run 4)

**Data used** (Drive `screener_results`, read-only; no new option-result files since run 3): `multi_entries_v2.csv`, `multi_real_results.csv`
(same 180 days, fit < 2025-12-30 <= CHECK, 60 CHECK days, 11,688 entry x profile rows), and for the first time `bt_cell29_bars.csv.gz`
(stock-bar features per 15-min bar and direction: 2H/1H/15m chart agreement, 15m and 1H squeeze state, fresh/stretched, opening gap; 49 tickers,
2025-12-16 .. 2026-11-12). `multi_real_trades.csv` checked: same rows as `multi_real_results.csv` (status ok), nothing new.
Still blocked: `cell37_scenario_trades.csv` (18 MB, re-tried) and both pickles (> 10 MB connector limit). No SPY/QQQ bars in any file < 10 MB.

**What was tested (166,262 new variations; cumulative 818,090; BH uses the cumulative count)** -- new families only:
- (a) **Volatility pricing / vol regime** (full history, standard split): `ivrv` = premium per sqrt-year / daily ATR% (implied-vs-realised proxy),
  `be_atr` = premium% / (ATR% x sqrt(DTE)) (breakeven in expected-move units), `atr_rel` = ATR% / the ticker's mean ATR% on earlier signal dates
  (vol expansion/contraction, causal), `mkt_atr5` = mean signal ATR% over the 5 previous signal dates (market-vol regime, causal), `atr_vs_mkt`,
  `ivrv_rank_day` (causal rank within the day so far). Quintile singles (384), pairs among them (8,336), each x every run-1 atom (50,200), x 4 exits x 2 profiles.
- (b) **Split-position exits** (scale-out proxy, 50 % of the position on each of two stored exits, 6 combos): alone (12), x every run-1 atom (1,578),
  x every new vol atom (576), x vol atom & run-1 atom (75,300).
- (c) **Multi-timeframe alignment** (bt_cell29 features joined on ticker + side + 15-min bar end; 3,638 matched rows, 62 days, all in 2025-12..2026-11):
  27 atoms (2H/1H/15m agree/mixed/against, all-3-agree, any-against, q15m coil/fire/black/none, q1H green/coil/black, fresh/stretched, gap quintiles),
  singles, pairs and x every run-1 atom (29,868). Own split (first 2/3 of the 62 days fit, last ~20 days check), so **exploratory by construction** (< 30 check days).

**Survivors: none.** min BH q = 1.0 (cumulative, this-run-only, and within the MTF family alone).
103,186 non-MTF variations met the CHECK size rule; 47 were positive in both FIT and CHECK (0.05 %), 41 of those beat control.
- Vol-pricing singles: **0 of 352 eligible positive in CHECK.** Cheap-vs-ATR options (`ivrv`/`be_atr` low) are not better: B TRAIL15/10 `ivrv<=3.67` CHECK -2.4 %.
  Best single: A TRAIL15/10 `atr_rel<=0.92` (ATR below the ticker's own past average) CHECK -1.4 %, +7.3 pt vs control, p = 0.08 (2024 -1.6, 2025 -5.1, 2026 -0.7).
- Split exits: every 50/50 combo sits between its two parents (e.g. A MOM1+TRAIL CHECK -5.9 %, B T13/S25+TRAIL -7.9 %); with filters 6 of 1,578 positive in CHECK, none in FIT too.
  Scale-out of this kind cannot create an edge the parent exits don't have.
- MTF (exploratory, ~20 check days): overall A -3.6 % / B -5.6 % on TRAIL15/10 in the overlap. 1,179 of 18,764 (n_chk >= 60) positive in CHECK, 15 positive in both,
  best p = 0.007, q = 1.0. If anything, "against"/mixed higher-timeframe states looked better than full alignment (B TRAIL `f15m=against` +7.3 %, n=83, 19 days;
  `all3_agree` A TRAIL +1.0 %, n=111) but liquid-contract subsets are negative (-7.4 %, -2.2 %). No usable alignment filter on this sample.

**Exploratory only (not a finding; noted so it is not re-mined).** A TRAIL15/10 `atr_rel<=0.92 & stock_px<=89.8`: CHECK +12.6 % (s2.5 +13.9 %), win 49.6 %
[Wilson 40.6-58.6], be_win 33 %, worst-10 % -42 %, n=115, 38 days, sign-flip p = 0.003, BH q = 1.0; contracts mostly liquid (median bars_with_trades 84 %,
liquid subset +13.4 %, n=108). But FIT only +0.3 % (n=552), 2024 +0.7 %, 2025 -0.5 %: the CHECK gain is a 2026 effect, one of 166k tried, and overlaps the
run-1/run-3 cheap-option family (low stock price -> cheap premium).

**Dead ends added (don't repeat):** ivrv / be_atr / atr_rel / mkt_atr5 / atr_vs_mkt / ivrv_rank_day quintiles, their pairs and their pairs with run-1 atoms;
50/50 split between any two of the 4 stored exits, alone or filtered; MTF chart agreement / 15m-1H squeeze state / stretched / gap on the 62-day overlap
(re-test only when a full-history MTF export exists).

**Next ideas**
1. Unchanged main blocker: split `cell37_scenario_trades.csv` and the option/stock bar pickles into < 10 MB `.csv.gz` parts (per profile/year) so true
   path-dependent exits (partial take-profit then trail, ATR-scaled stops, time-of-day exits, scaled entries) and SPY/QQQ alignment can be tested.
2. Export bt_cell29-style MTF features for the whole 2024-03..2026-11 history so alignment can get a proper fit/CHECK test (currently only 62 days).
3. Pre-registered forward hypotheses (evaluate only on trades after 2026-11-18, >= 100 trades / 30 days, real logged spreads, no further tuning):
   H1 (run 3) A TRAIL15/10, causal ticker liq >= 40, premium <= $2.33, fire age > 8;
   H2 (this run) A TRAIL15/10, `atr_rel <= 0.92` (ATR below the ticker's own past signal-day average) and stock price <= ~$90.
4. With exits limited to the four stored ones and entry features largely exhausted (~818k variations, none surviving), the remaining value is in
   new data (paths, full MTF, SPY/QQQ, real quotes), not more mining of the same tables.

Files: `research/results/2026-11-18_0322.csv.gz` (top rows per family, all vol/split/MTF singles and MTF pairs, 200 lowest-p eligible rows),
script `research/scripts/run5.py` (`python -I run5.py <dl> <out> 651828`).

---

## Run 2026-11-18 06:17 PT (run 5)

**Data used** (Drive `screener_results`, read-only; **no new option-result files since run 4**): `multi_entries_v2.csv`, `multi_real_results.csv`
(same 180 days, fit < 2025-12-30 <= CHECK, 60 CHECK days, 11,688 entry x profile rows). Checked and set aside: `top5_history.csv` (live top-5 scans,
2 days, no outcomes) and `bt_cell16_option_trades.csv` (TOP5 straddle/leg test, 2025-12 on, different design). Still blocked: `cell37_scenario_trades.csv`
(18 MB, re-tried, same 10 MB connector error) and both pickles. No forward trades exist yet for the pre-registered hypotheses H1/H2 (they start after 2026-11-18).

**What was tested (107,669 new variations; cumulative 925,759; BH uses the cumulative count)** -- new families only, 4 stored strict-fill exits x 2 profiles:
- (a) **Calendar**: monthly-opex week (<= 4 calendar days to the 3rd Friday), days-to-opex quintiles, day-of-month quintiles, first/last 3 days of month,
  quarter, contract expiry weekday, entry Thu/Fri (hold likely crosses a weekend).
- (b) **Decision-bar breadth** (known at bar close): signals in the same 15-min bar, same-side signals in the bar, side share in the bar, bar ATR dispersion,
  lone signal / all-same-side bar; **prior signal-day breadth** (count, call share) and side with / against the prior day's majority (causal).
- (c) Pairs of (a)/(b) atoms (23,956) and each x every run-1 atom (83,048).
- (d) **Pre-registered stability selection**: any single atom (old or new) or pair that beats control in EACH of 3 fit sub-blocks and has fit avg > 0
  (17 rules qualified, all on profile B, mostly call-heavy-day / CALL filters).

**Survivors: none.** min BH q = 1.0 (cumulative, this-run-only, and within the 17 stability-selected rules alone).
58,764 variations met the CHECK size rule; 27 were positive in both FIT and CHECK (0.05 %), 23 beat control; best sign-flip p = 0.0007 -- expected by chance at this scale.
- Calendar / bar-breadth singles: **0 of 428 eligible positive in CHECK.**
- Stability selection failed hard: all 17 fit-stable rules were **negative in CHECK** (-3.3 % to -11.7 %), e.g. B TRAIL15/10 `side=CALL` FIT +0.4 % -> CHECK -3.3 %,
  `call_share>0.6 & side=CALL` FIT +3.0 % -> CHECK -8.9 %. Being consistent across 2024-2025 sub-periods did not carry into 2026: the call/put and breadth edges are regime-dependent.
- Consistent-direction but still negative (exploratory): opex week loses less than other weeks in FIT and CHECK on both profiles
  (TRAIL15/10 A: opex -1.4 / -3.0 % vs other weeks -4.1 / -6.0 %; B -1.0 / -2.5 % vs -4.3 / -5.0 %). Last 3 days of month worst (A CHECK -12.9 %).
  Against-prior-day-majority vs with: sign of the difference flips between FIT and CHECK -> no information.

**Exploratory only (not findings).** Best FIT+CHECK-positive rows are again the cheap/OTM / low-stock-price family already flagged in runs 1, 3, 4:
A TRAIL15/10 `bar_side_share>0.75 & stock_px<=89.8` CHECK +3.8 % (s2.5 +5.1 %), win 41.6 % [34.0-49.6], be_win 37 %, worst-10 % -62 %, n=149, 45 days, p=0.14,
2025 -4.9 %; A TRAIL15/10 `not_wkend_soon & mny<=-0.49` (OTM) CHECK +1.9 %, n=162, p=0.048, 2025 -4.3 %. Both have a negative year; q = 1.0.

**Dead ends added (don't repeat):** opex week / days-to-opex / day-of-month / month start-end / quarter / expiry weekday / weekend-crossing entries;
same-bar signal count, same-side count, bar side share, bar ATR dispersion, lone-signal bars; prior-day signal count / call share / with-vs-against prior majority;
their pairs and pairs with run-1 atoms; sub-period stability selection over single atoms and pairs.

**Next ideas** (unchanged in substance -- the existing tables look exhausted at ~926k variations with no survivor):
1. Main blocker: `cell37_scenario_trades.csv` and the bar pickles must be re-saved as < 10 MB parts (e.g. per profile/year `.csv.gz`) to test path-dependent exits
   (partial take-profit then trail, ATR-scaled stops, time-of-day exits, scaled entries) and SPY/QQQ alignment.
2. Full-history MTF export (bt_cell29-style features for 2024-03..2026-11).
3. Forward-only evaluation of H1/H2 (runs 3/4) once >= 100 trades / 30 days after 2026-11-18 exist, with real logged spreads. Possibly H3: opex-week-only
   entries (direction consistent so far, but still negative -- only worth tracking alongside a better exit).
4. Until new data arrives, further runs on these same tables mostly add to the multiple-testing burden; future runs should check Drive first and keep mining light.

Files: `research/results/2026-11-18_0620.csv.gz` (top rows per family, all stability-selected rows, 200 lowest-p eligible rows),
script `research/scripts/run6.py` (`python -I run6.py <dl> <out> 818090`).

---

## Run 2026-11-18 07:16 PT (run 6 -- first run with the real option-bar paths)

**Data used.** The user uploaded the three large files directly to this session (still > 10 MB for the Drive connector):
`cell37_scenario_trades.csv` (11,688 entry x profile rows, 35 Colab exit scenarios), `cell37_option_bars.pkl` (10,018 contracts of real 15-min
Alpaca option bars), `multi_stock_bars.pkl` (15-min stock bars, 49 tickers, 2023-11 .. 2026-11; **no SPY / QQQ**). The pickles were checked with
`pickletools` (only pandas / numpy / pytz / tz objects) and loaded with a restricted unpickler under `python -I`. Plus `multi_entries_v2.csv`,
`multi_real_results.csv`. Same split: 180 days, fit < 2025-12-30 <= CHECK (60 days).

**Replay engine calibrated** (`research/scripts/run7_sim.py`): entry = open of the first option bar at/after the decision bar; resting-limit target fills
only if the bar high clears target + 2.5 %; stops / trails trigger on a bar close and fill at the next 15-min slot's open (else that close) - 2.5 %;
time stop = 12:45 PT bar of trading day 2 (A) / 7 (B). Our T13/S25 replay matches the Colab `PLAN T13/S25` strict column on **99.7 % of trades**
(mean -7.53 vs -7.55). Entry cost -2.5 (5 % spread) / -1.25 (2.5 %) applied on top, as before.

**What was tested (514,216 new variations; cumulative 1,439,975; BH uses the cumulative count)**
- **466 exits** replayed per trade (`run7_exits.py`): the 35 Colab scenarios; trailing grid (activation 0/10/15/20/30/50 % x trail 10-40 % x initial stop
  none/25/40/60, 144); **partial take-profit then trail** (sell 1/3, 1/2, 2/3 at +10/13/20/30 %, trail the rest 10-30 %, stop 25/40/none, 144);
  **time-of-day / fixed-hold exits** (day 0..7 at 07:00, 09:00, 12:00, 12:45 PT, stop none/25/40, 96); **stock-ATR exits** (stop 0.5-1.5 ATR,
  target 0.5-3 ATR, 29); **delayed entry with confirmation** (enter 1/2/4 bars later only if the option rose / fell, 18).
- **New entry atoms from stock bars** (118, causal at the decision bar): gap, move since open, prior-day / 5-day / 20-day return, position in 20-day range,
  day range, relative volume (bar and cumulative), equal-weight 49-ticker market move and breadth, relative strength vs that market, gap/market with or
  against the side, and **pre-entry option liquidity** (option bars and volume over the prior 4 days, known at entry).
- Every exit alone and x every atom (run-1 + stock-bar, 250 per profile); pre-registered: the 5 exits per profile with the best FIT all-entry average x every atom pair.

**Survivors: none.** min BH q = 1.0 cumulative and this-run; within the 872 exit-alone rows min q = 0.997. Using the normal-approximation p
instead of the sign-flip, min q over the FIT+CHECK-positive rows would still be ~22. (Note: with 20,000 sign flips the smallest possible p is 5e-5,
so at 1.44M cumulative tests BH can't pass on resolution alone; the normal p shows nothing would pass anyway.)
- **Exits alone (no filter): 0 of 406 (A) and 7 of 466 (B) positive in CHECK, and every B positive one is negative on liquid contracts**
  (traded_pct >= 40: -2.6 % to -19 %). Only one exit is positive on liquid A contracts (A `DLY|s1_dn_time`, +3.1 % but FIT -1.3 %, 2025 -6.5 %).
  Representative CHECK, 5 % spread: PLAN T13/S25 A -9.6 / B -11.4; Colab TRAIL15/10 A -5.2 / B -4.4; trail act15/tr15 no stop A -2.4 / B -1.1;
  1/2 at +13 then trail 15, stop 25 A -6.6 / B -7.5; exit same day 12:45 PT stop 25 A -4.6 / B -3.7; stock 1-ATR stop / 2-ATR target A -2.5 / B -1.9.
- **Partial take-profit, stock-ATR stops, time-of-day exits and confirmation entries do not create an edge**; they move results between the plan (-10 %) and
  hold-to-time (~-1..-3 %), and the closer to "hold with no stop" an exit gets, the more it depends on illiquid prints (B liquid subsets -12..-30 %).
- 71,731 FIT+CHECK-positive rows, nearly all from the 5 FIT-selected hold-to-time exits x pairs; best sign-flip p = 0.0002; worst-10 % average loss
  in those sets -70..-94 % (they are lottery-like holds).

**Exploratory only (not a finding).** On A (~7 DTE), **calls held to the time stop with no target and no stop** are positive in FIT and CHECK:
`TOD d2 12:45 PT, no stop` & side=CALL FIT +9.0 % / CHECK +6.0 % (n=940, 57 days, liquid +1.0 %); with a 2-bar confirmation entry (`DLY|s2_up_time`)
FIT +9.8 % / CHECK +9.4 % (n=435, liquid +5.7 %, p=0.066 vs control, q=1.0); puts are strongly negative (-7 to -12 %). Win rate ~40 %, worst-10 % ~ -90 %.
This is most likely **long-call beta in a rising market plus survivor bias**: the 49-ticker universe was chosen in 2026 and is full of names that went
up a lot (PLTR, HOOD, RKLB, MSTR, NBIS, CRWV ...). On B the same idea is negative in CHECK. Do not treat it as an edge of the screener.

**Dead ends added (don't repeat):** trailing stops with activation 0-50 % / trail 10-40 % / stop none-60 %; partial take-profit (1/3-2/3 at +10..+30 %)
then trail; exit at a fixed time of day on day 0..7; stock-ATR stop/target exits; 1/2/4-bar confirmation entries; the 118 stock-bar atoms (gap, intraday,
1/5/20-day return, range position, day range, RVOL, 49-ticker market move/breadth, relative strength, pre-entry option liquidity), alone and with run-1 atoms.

**Next ideas**
1. A survivor-bias check is now the most useful step: rebuild the universe from a point-in-time list (e.g. the top-N most active optionable names as of
   each month) or at least add SPY/QQQ options, before any call-side result can be trusted.
2. SPY/QQQ stock bars for proper market alignment (the 49-ticker average is itself survivor-biased).
3. Scaled entries (add on dip / add on strength) were not implemented this run (needs per-trade second-leg timing); next run.
4. Keep the pre-registered forward hypotheses H1/H2 (runs 3/4); add H4: A, CALL only, 2-bar confirmation, hold to the 12:45 PT time stop with no stop
   -- evaluate only on forward trades after 2026-11-18 with real logged spreads.

Files: `research/results/2026-11-18_0716.csv.gz` (all 872 exit-alone rows, call/put x exit rows, top rows, 300 lowest-p eligible rows); scripts
`run7_build.py` (paths + stock features), `run7_sim.py` (replay), `run7_exits.py` (exit grid), `run7_eval.py` (`python -I run7_eval.py <dl> <out> 925759 <work> <big>`).

**Data note (2026-11-18 08:40 PT): the large files are now reachable by scheduled runs.** Drive folder `screener_results/parts/` holds
`cell37_scenario_trades.csv.gz` (1.5 MB), `cell37_option_bars_part0/1.pkl.xz` (5.0 / 5.8 MB, dict symbol -> 15-min OHLCV DataFrame, split by sorted key),
`multi_stock_bars_part0/1.pkl.xz` (4.7 / 4.8 MB, the `adj` dict ticker -> 15-min OHLCV only). Verified: download works via the connector, and the content
is plain pandas/numpy data (pickletools check). Load with `run7_build.py`-style restricted unpickler under `python -I` after `xz -d`; merge the two parts
of each. Pipeline for the next runs: run7_build.py -> run7_exits.py -> run7_eval.py (adjust paths to the merged parts).

---

## Run 2026-11-18 09:18 PT (run 7 of the schedule; script set run8_*)

**Data used** (Drive `screener_results`, read-only). Large files now pulled by the scheduled run from `parts/` (xz/gz, restricted unpickler
`research/scripts/safeload.py` under `python -I`; allows only pandas/numpy/tz objects; pytz tz objects mapped to zoneinfo): `cell37_scenario_trades.csv.gz`,
`cell37_option_bars_part0/1`, `multi_stock_bars_part0/1`; the run-6 replay pipeline (run7_build -> run7_exits) re-ran and reproduced the 466-exit grid.
**New files since run 6, used for the first time:** `multi_iv_features.csv` (Black-Scholes IV of the entry contract, 20-day realised vol, IV/RV, all 11,688 rows),
`multi_early_features.csv` (squeeze phase FIRED / COMPRESSING / other, compression bars, stretch in ATR, extension %, recomputed squeeze colour),
`multi_volume_features.csv` (average daily $ volume, RVOL on the fire bar, volume-confirmed flag). Same split: 180 days, fit < 2025-12-30 <= CHECK (60 days).
The user's own `multi_iv_tests.csv` / `multi_volume_tests.csv` / `multi_early_tests.csv` (half-split tests, none WORKS) were read for context only.

**What was tested (707,647 new variations; cumulative 2,147,622; BH uses the cumulative count)**
- **187 new exits** (`run8_exits.py`, same fill conventions as run 6): no-progress time stop (at bar 2/4/8/13/26 sell if below -10/0/+5 %, else base exit
  time / S40 / trail 15-15 / T13S25 / trail 30-25 S40; 75); breakeven stop after +5..+30 % with 6 bases (30); stock cross-back stop at 0 / 0.25 ATR with
  ATR target 1/2 and 3 bases (18); **scaled entries** (half at signal, add the other half at bar 1/2/4/8 only on a -10 / -20 % dip, a +10 % rise or any rise;
  4 exit bases; 64).
- **104 new entry atoms per profile** (fit quintiles + categories): iv, rv20, IV/RV, IV-RV, causal ticker IV rank, IV vs same-day mean, phase, compression bars,
  stretch, |stretch|, extension %, sq_calc, log $ADV, RVOL on fire, volume-confirmed, IV above/below RV.
- New exits alone; new exits x every old+stock atom (250); **every exit (466 old + 187 new) x every new atom**; pre-registered by FIT only (PLAN, Colab TRAIL15/10,
  top-3 FIT old exits, top-3 FIT new exits) x every new-atom x (old or new) atom pair.

**Survivors: none.** min BH q = 1.0 (cumulative and this-run); new-exits-alone family (374 rows) min q = 0.996.
580,260 variations met the CHECK size rule; 148,329 positive in FIT and CHECK, almost all on hold-to-time-style exits (see below); best sign-flip p = 5e-5
(resolution floor), best normal p ~ 2e-4 -- BH at 2.1M tests would need ~5e-8.
- **New exits alone: none usable.** Breakeven, no-progress and stock-cross-back exits: 0 of 246 positive in CHECK on either profile (liquid-contract medians
  A -5..-7 %, B -7..-16 %). Scaled entries: 17 of 128 positive in FIT and CHECK (best A `SCL k8 dip10, hold to time` FIT +7.3 / CHECK +4.4 %), but **every one
  is worse than the random control with the same exit** (A -2.6..-7.7 pt, B -11..-17 pt) and negative on liquid contracts (A -0.5..-4.4 %, B -10..-26 %).
  Averaging down into a hold-to-time position just adds more of the same lottery-like payoff.
- **Real IV / IV-RV / IV rank do not rescue the plan or the Colab trail:** best CHECK on PLAN T13/S25 is -7.3 % (A, rv20 low quintile), on TRAIL15/10 +1.2 % (B, low ticker
  IV rank; FIT -1.6 %, liquid -8.2 %). Consistent with the user's own half-split tests (B ivrv TRAIL looked good in fit, p_chk 0.40).
- Phase / compression bars / stretch / extension / $ADV / RVOL-on-fire / volume-confirmed: no single atom positive in FIT and CHECK on PLAN or TRAIL15/10.

**Exploratory only (not a finding).** The strongest-looking rows are A ~7 DTE, scaled-entry or delayed-entry **hold-to-time** exits on call-heavy days with IV <= RV,
e.g. `SCL k8 dip20, hold to time` & `ivrv_bs<=1.14 & call_share>0.47`: FIT +13.0 % (n=1,430) / CHECK +21.3 % (n=518, 43 days, s2.5 +22.6 %), win 46 %,
every year positive (2024 +12, 2025 +13, 2026 +23), liquid subset +14 %, p_flip 5e-4, q = 1.0. Why it is not trusted:
median trade -6 %, worst-10 % -89 %, the top 10 % of trades make 114 % of the total; dropping the 10 best tickers cuts CHECK to +6.5 %; in CHECK the
filter's puts (+34 %) carry it while its FIT puts were -2.6 %. Most importantly, **random-control CALLS with the same exit do as well or better** (A SCL k8 dip20 time:
screener calls FIT +12.9 / CHECK +10.6 %, random calls +15.2 / +12.4 %; DLY s2_up_time: screener calls +9.8 / +9.4 %, random calls +11.5 / +11.7 %).
So this is long-call beta in a rising, survivor-biased 49-name universe, not screener skill -- confirms run 6's note.

**Dead ends added (don't repeat):** no-progress time stops (k 2-26 bars, th -10..+5 %); breakeven stops after +5..+30 %; stock cross-back stops (0 / 0.25 ATR);
scaled entries (add on -10/-20 % dip or on strength at bar 1-8) with time / trail / T13S25 / S40 bases; real BS IV, RV20, IV/RV, IV-RV, causal ticker IV rank,
IV vs day; early-phase squeeze geometry (phase, compression bars, stretch, extension, sq_calc); $ADV, RVOL on fire, volume-confirmed; all with every exit and in pairs.

**Next ideas**
1. The decisive missing check is survivor bias / market beta: add SPY and QQQ (stock + options) and a point-in-time universe so that "hold calls to time"
   can be compared with simply holding SPY/QQQ calls over the same windows. Until then any call-side hold result is beta.
2. Entry-side information looks exhausted on these tables (~2.15M variations, no survivor; random entries match or beat screener entries on the best exits).
   The next useful step is forward data: evaluate H1/H2/H4 only on trades after 2026-11-18 with logged real spreads (`tradability_log`, `tradability_delta_log`).
3. Future runs should first check Drive for genuinely new data (SPY/QQQ bars, point-in-time universe, longer forward logs) and keep mining light otherwise,
   since each extra batch only raises the multiple-testing bar.

Files: `research/results/2026-11-18_0918.csv.gz` (top rows, all 374 new-exit-alone rows, 300 lowest-p rows that are positive in FIT and CHECK and on liquid
contracts and beat control in both, all new-atom rows on PLAN / TRAIL15/10); scripts `run8_merge_parts.py` + `safeload.py` (load Drive parts),
`run8_sim.py`, `run8_exits.py`, `run8_eval.py` (`python -I run8_eval.py <dl> <out> 1439975 <work> <big>`; needs `exits.pkl` from run7_exits.py).

---

## Run 2026-11-18 12:17 PT (run 8 of the schedule; script set run9_*)

**Data used** (Drive `screener_results`, read-only). **No new result/feature files since run 7** (only the live logs `tradability_log.csv`,
`tradability_delta_log.csv`, `top5_history.csv` grew). Rebuilt the replay pipeline from `parts/` (run8_merge_parts -> run7_build -> run7_exits -> run8_exits;
653 stored exits reproduced). New inputs this run: the sector map `data/sectors.csv` (main) and forward data from `origin/main`. Same split: 180 days,
fit < 2025-12-30 <= CHECK (60 days).

**Method change: side-matched control.** Besides the usual same-day `control_random` mean, every row now also reports `vs_side` = selected trades minus
random-control trades **of the same side on the same day** (day x side cells). This removes most of the long-call beta that made runs 6-7's hold-to-time
results look good. A finding must beat both controls.

**What was tested (460,685 new variations; cumulative 2,608,307; BH uses the cumulative count)** -- new families only:
- (a) **Sector atoms** (91 per profile, causal at the decision bar, `run9_build.py`): sector-peer intraday / prior-day / 5-day move with vs against the side,
  ticker relative strength vs its sector (intraday and 5-day), sector breadth with the side, sector vs 49-name market, same-sector same-side / opposite-side
  signal counts so far today, sector membership, combos (sector against & RS positive, sector with & RS negative, lone-in-sector, sector cluster >= 3, sector conflict).
  x every one of the 698 exits (121,564 rows).
- (b) **VT exits** (45): volatility-scaled option trail, unit u = daily ATR% x 0.5 x stock/option price (option % for a 1-ATR move; median ~55 %),
  trail k = 0.25-1.5 u, activation 0 / 0.5 / 1 u, initial stop none / 1 / 2 u. Alone (90) and x every old+stock atom (22,455).
- (c) All 653 stored exits alone re-scored against the side-matched control (1,246).
- (d) Pre-registered by FIT only: PLAN, Colab TRAIL15/10, top-2 FIT old exits, top-2 FIT VT exits x (sector atom & old atom | sector atom pair) (315,330).

**Survivors: none.** min BH q = 1.0 (cumulative and this-run); VT-alone family min q = 0.997. 415,114 rows met the CHECK size rule; 85,902 positive in FIT and CHECK,
5,001 of those beat both controls in FIT and CHECK (best one-sided p vs side control 6e-4, best sign-flip p 7e-4 -- far from the ~4e-8 BH needs at 2.6M tests).
- **VT exits alone: 0 of 90 positive in CHECK, 0 positive on liquid contracts.** Best A k1.5 a1.0 no stop: CHECK -1.2 % (win 36.9 %), liquid -5.7 %; B k0.25 a1.0: -0.1 %, liquid -15.8 %.
  Scaling the trail to the stock's ATR does not beat fixed-% trails.
- **Side-matched control, all exits alone: screener entries do NOT beat random same-side same-day entries.** Median CHECK `vs_side` across 653 exits: A -1.2 pt,
  B -5.8 pt; only 7 of 1,246 exit x profile rows beat the side control in both FIT and CHECK. PLAN T13/S25 vs side: A -0.9, B +1.0; TRAIL15/10: A -0.4, B -3.7.
  So the screener's timing/selection adds nothing over picking a random name of the same direction on the same day (and on B it subtracts).
- Sector atoms on PLAN / TRAIL15/10: 5 of 360 positive in CHECK, **0 positive in both FIT and CHECK**.

**Exploratory only (not a finding).** One coherent pattern on A (~7 DTE): **ticker stronger than its sector while the sector moves against the trade side**
(`sec_against_rs_pos`) helps on wide-trail / hold exits, and its mirror (`sec_with_rs_neg`, sector with the side but ticker lagging) hurts on nearly all exits.
A `VT k1.0 a0 no stop` & `sec_against_rs_pos`: FIT +1.6 % (n=1,188) / CHECK +9.6 % (n=587, 57 days), win 41 %, vs side control +1.4 / +7.3 pt (p=0.15), liquid +3.9 %;
but 2025 -3.6 %, calls +9.6 % vs puts -1.2 %, median trade -18 %, the top 10 % of trades make ~5x the total. On PLAN it is -8.6 % (CHECK). The strongest rows
(SCL hold-to-time & sector/market-against filters, CHECK +20..+30 %, beating both controls) are the same lottery-like exits as runs 6-7 (worst-10 % -83..-95 %), q = 1.0.

**Forward tally** (read-only; not used for any selection; not in the BH count). forward_start 2026-11-13; **3 forward days** (Nov 13, 16, 17 -- the 18th not yet in trades), 361 rows, 26 variants
(n = 10-15 each). Stock-move units: `control_random` n=15, win 73 %, +0.18 ATR; every screener variant is below it (-0.06 to -0.32 ATR vs control; best `dot_compressing_black`
+0.12 ATR, win 80 %, n=15). **Too early, no conclusion.**
- Live vs replay: only Nov 13 has both; replay rows that day cover only the 3 later-added variants (screener_top5, hot_fire_hiatr, control_random_hiatr). On ticker+side+decision_end:
  7 matched (identical entry price and ret_atr, diff 0), 40 forward-only / 5 replay-only -- explained by the different variant sets, no timing or look-ahead mismatch seen.
- Feature drift vs history: forward entries are higher-vol (atr_pct median 6.1 vs 3.9 %), higher opp (82 vs 76), later in the fire (fired median 18 vs 4 bars), fewer tight bars (7 vs 10),
  put-heavy (66 % vs 49 %), more setup=True (79 % vs 61 %), fewer green dots (42 vs 59 %); time of day unchanged (median 07:15 PT); all tickers in the historical universe.
  A 3-day, falling-market sample, so drift is expected; recheck weekly.
- **Real spreads are about twice the 5 % assumption.** Forward entries can't be joined to quotes yet (the repo quote log starts Nov 18, trades end Nov 17). The Nov 18 entry quotes
  (58 per profile): median spread A 10.3 %, B 9.5 %, only 17 % <= 5 %. Drive `tradability_log` (3 days, top names): median A 6.7 %, B 6.4 %; `tradability_delta_log` (delta-band strikes):
  A 13.4 %, B 11.9 %. The run-3 spread model (~5 %) looks optimistic; if this holds, every replay result above is ~2-3 pt too high.
- Pre-registered H1 / H2 / H4 (and H5 below): **0 qualifying trades after 2026-11-18 -- not yet testable.**

**Dead ends added (don't repeat):** sector peer move / breadth / relative strength vs sector / sector vs market / same-sector signal clustering / sector membership,
alone with every exit and paired with old atoms on PLAN, TRAIL15/10 and the FIT-best exits; ATR-scaled option trails (VT k 0.25-1.5, act 0-1, stop none-2).

**Next ideas**
1. Pre-register **H5** (forward only, no tuning): A ~7 DTE, `sec_against_rs_pos` (sector peers' intraday move against the side, ticker's intraday move minus sector's in the side's favour),
   exit VT k1.0 (trail = one daily-ATR-equivalent option move, active from entry, no stop). Evaluate after 2026-11-18 with real logged spreads once >= 100 trades / 30 days.
2. Use the side-matched control as the default from now on: on all historical tables the screener does not beat random same-side entries, so the remaining question is
   direction (market regime), not screener selection. A simple regime test (e.g. side = direction of SPY's 20-day trend) needs SPY/QQQ bars, still missing.
3. Replace the flat 5 % spread with the logged real spreads per ticker once the quote log has >= 2 weeks; first look says ~10 % at entry.
4. Mining of the existing tables is effectively exhausted (2.6M variations, no survivor). Future runs: check Drive for new data first; otherwise keep the run to the forward tally plus small, new families.

Files: `research/results/2026-11-18_1222.csv.gz` (tables: top_rows, exit_alone_with_side_control, sector_atoms_on_plan_trail, forward_tally); scripts `run9_build.py`
(sector features + VT exits; `python -I run9_build.py <scratch> data/sectors.csv`), `run9_eval.py` (`python -I run9_eval.py <dl> <out> 2147622 <work> <big>`),
`fwd_tally.py` (`python -I fwd_tally.py <main data dir> <dl> <out.csv>`).

---

## Pre-registration 2026-11-18 12:55 PT -- "Top-5 direction truth test" (written BEFORE any result was computed)

Question (from the user): does the stock move in the direction the top 5 says (CALL = up, PUT = down) by 1.5 % within 2-4 hours or 2 % within a day,
more often than chance? Stock prices only, no option costs.
- **Signals:** `screener_top5` (history: `multi_entries_v2.csv`, 900 signals, 180 days, 2024-03..2026-11; forward: `data/trades` kind=forward, variant screener_top5).
- **Reference price P0:** close of the 15-min signal bar (the bar ending at decision_end). Bars: `multi_stock_bars` parts (history), `data/bars` on main (forward).
- **Windows:** W4 = the next 16 bars (4 hours) after the signal bar, same session only (cut at the close). WD = the next bar through the close of the NEXT trading day.
- **Thresholds:** fixed 1.5 % (W4) and 2 % (WD) -- primary; volatility-scaled 0.4 x ATR% (W4) and 0.5 x ATR% (WD) -- secondary.
- **Outcome per signal:** right-first (the favourable level touched first, by bar high/low), wrong-first (the adverse level of the same size touched first),
  same-bar (both in one bar: counted as NOT right), neither. Also plain hit % (favourable level touched at all).
- **Edge** = right-first % - wrong-first %. **Baseline:** `control_random` entries of the same side on the same day (removes market drift); verdict metric =
  top5 edge - control edge, day-clustered (cells weighted by top-5 count).
- **Pass rule (primary, 2 tests = fixed thresholds x W4/WD):** positive in fit (< 2025-12-30) and CHECK (>= 2025-12-30), CHECK n >= 100 and >= 30 days,
  one-sided day-clustered sign-flip p, BH over the 4 tests (primary + secondary) < 0.10. Wilson 95 % CIs and per-year results reported. Nothing is tuned;
  thresholds and windows are fixed above. Forward days are reported separately and never used to change the rules.

### Result -- Top-5 direction truth test (run 2026-11-18 13:05 PT; script `top5_direction.py`)

Data: 900 historical `screener_top5` signals (180 days, all at the 07:00 PT bar) and 900 `control_random` signals on the same days; stock bars from the Drive parts.
Fit = 600 signals before 2025-12-30, CHECK = 300 signals / 60 days. Verdict metric = top-5 (right-first - wrong-first) minus random entries of the same side on the same day.

| test (pre-registered) | CHECK hit % [Wilson 95 %] | random same-side hit % | right-first / wrong-first % | vs random, fit / CHECK (pt) | p (sign-flip) | BH q (4) | 2024 / 2025 / 2026 |
|---|---|---|---|---|---|---|---|
| P1 +1.5 % within 4 h | 36.0 [30.8-41.6] | 35.7 | 31.7 / 31.7 | +3.7 / -1.5 | 0.58 | 0.58 | +0.5 / +7.1 / -2.1 |
| P2 +2 % by next-day close | 51.0 [45.4-56.6] | 53.3 | 43.7 / 40.3 | +5.1 / +11.2 | 0.07 | 0.28 | +4.6 / +5.8 / +11.0 |
| S1 0.4 ATR within 4 h | 27.7 [22.9-33.0] | 30.3 | 27.0 / 29.0 | +4.9 / +1.3 | 0.42 | 0.56 | +1.6 / +8.3 / +0.7 |
| S2 0.5 ATR by next-day close | 48.0 [42.4-53.6] | 51.0 | 42.7 / 44.0 | -0.6 / +8.8 | 0.14 | 0.28 | -3.2 / +2.7 / +8.0 |

**Verdict: direction NOT confirmed. 0 of 4 pass.**
- 1.5 % in 4 hours (the user's main rule): the top-5 stock reached +1.5 % the right way 36 % of the time, but it hit -1.5 % first just as often (31.7 % vs 31.7 %),
  and random stocks of the same direction on the same day hit 35.7 %. Over 4 hours the top 5 is a coin flip.
- 2 % by the next day's close: the best result, positive in fit, CHECK and every year (+4.6 / +5.8 / +11.0 pt vs random), but p = 0.07 alone and q = 0.28 after correcting for the 4 tests.
  A weak, consistent tilt, not proof.
- Robustness grid (672 variations: 14 thresholds (0.5-3 %, 0.2-1 ATR) x 8 windows (1 h-3 days) x 6 subsets (all, calls, puts, 3 ATR buckets); BH within the grid, never used for the verdict):
  0 with q < 0.10 (min q 0.48). 55 % of cells beat random in both fit and CHECK (cells overlap heavily, so this is one weak signal seen many times, not 370 confirmations).
  The tilt is in the 1-3 day windows and moves >= 2 %; the 1-4 hour windows are ~0. Median vs random: calls +0.4 fit / +2.8 CHECK pt, puts +8.0 / +3.3.
- Forward (Nov 16-17, 10 top-5 signals; reported only): 1.5 %/4 h hit 3 of 10 (random 9 of 15). Too early.

Interpretation: the top 5 does not reliably call the next few hours. There may be a small multi-day direction tilt (H6 below), too small to beat option costs on ~7 DTE
options and not proven. This matches the option results (the screener doesn't beat random same-side entries).

**H6 (pre-registered, forward only, rules frozen as P2 above):** top-5 signals after 2026-11-18, +2 % touched before -2 % by next-day close, vs random same-side same-day.
Evaluate at >= 100 signals and >= 30 days (~20 trading days at 5 per day).

Files: `research/results/2026-11-18_1305_top5_direction.csv.gz` (primary, grid, forward tables).

### Exploratory follow-up -- 1-hour windows, where direction works, why trends aren't caught (2026-11-18 13:35 PT; `top5_momentum.py`)
Asked after seeing the result above, so all of this is POST-HOC and EXPLORATORY (no finding possible). Data: 900 top-5 + 3,036 unique screener entries
(all non-control sets in multi_entries_v2, 180 days) and 1,396 repo replay/forward screener entries (40 days, data/bars, have mcol / rib_1h / run_dir); random = control_random, same side same day.
- **1-hour windows (3-6 bars), 1.5 %:** top-5 hits 16-22 % (random same-side 13-20 %); right-first vs wrong-first 15.1/14.0 % (3 bars), 18.1/16.4 % (4 bars), 20.4/20.0 % (6 bars);
  vs random +1.7..+2.8 pt, p 0.15-0.25. A 1.5 % move in an hour is rare and the top 5 gets it right-first about as often as wrong-first.
  Smaller moves (0.5-0.75 % in 45-90 min): top-5 +6..+9 pt vs random (p 0.01-0.05, ~20 post-hoc tests, uncorrected).
- **Follow-through:** top-5 signed stock return after 15-60 min is +0.02 % absolute, +0.05..+0.10 % vs random (p 0.01-0.07), then fades to ~0 by 2-6 h;
  right-way share 48-51 % at every horizon. All screener entries: 0 to -0.15 % vs random. The only directional information is a ~0.1 % nudge in the first hour.
- **Indicator buckets (376 tests, min BH q 0.38 -> nothing reliable).** Leans: signals already extended with the move (> +2 % since open) -6.8 pt / -0.19 %/1 h;
  ATR > 7 % -8.4 pt; opp >= 92 -6.9 pt; fired 11-25 bars +8.5 pt / +0.17 %; signals where the stock moved AGAINST the side since open (pullback) better;
  repo: 1H ribbon against the side +21 pt (n=64), mcol yellow -8 pt (n=27). Small samples.
- **Market behaviour (random entries, no indicators):** entering WITH the move since open (> +0.5 %) is right-way only 45 % over the next hour (-0.14 %), vs 49-51 % flat/against.
  Short-horizon moves in this universe mean-revert slightly after a morning push. 67 % of screener entries come after a > +0.5 % move in the signal direction
  (the indicators are built from that move), which is why they tend to arrive after the push.
- Candidate for pre-registration if the user wants it (H7): top-5 signals only when the stock has NOT already moved > +0.5 % in the signal direction since the open.

### How late are the signals? (2026-11-18 13:50 PT; `top5_lateness.py`, descriptive)
Signed stock move in the signal direction, BEFORE vs AFTER the signal bar's close (history, 180 days):
| group | open -> signal | last 1 bar before | 4 bars before | 8 bars before | next 1 bar | next 4 bars | next 8 bars |
|---|---|---|---|---|---|---|---|
| top 5 (07:00 PT bar) | +1.02 % (79 % with side) | +0.27 % (64 %) | n/a (2nd bar of day) | n/a | +0.02 % (51 %) | -0.02 % (48 %) | -0.02 % (48 %) |
| all screener entries | +1.36 % (82 %) | +0.16 % (60 %) | +0.68 % (75 %) | +1.78 % (98 %) | 0.00 % (50 %) | -0.02 % (49 %) | -0.02 % (50 %) |
| random same day | -0.01 % (49 %) | -0.02 % (48 %) | -- | -- | -0.02 % (48 %) | -0.04 % (48 %) | -0.01 % (49 %) |
**The move happens before the signal, not after it.** By the time the top 5 is printed (30 min after the open) the stock has already moved ~1 % its way in 79 % of cases;
afterwards the edge is ~0. Being "early on the drift" means predicting the move at or before the open, which needs information known before the move
(prior-day state, pre-market gap / volume, daily squeeze), not faster confirmation of the intraday move.

**H7 (pre-registered 2026-11-18 13:50 PT, forward only, frozen):** top-5 signals after 2026-11-18 where the stock has NOT moved more than +0.5 % in the signal
direction from today's open to the signal bar's close. Score with the frozen P1 (+/-1.5 % within 4 h, right-first vs wrong-first) and P2/H6 (+/-2 % by next-day close)
rules, vs random same-side same-day entries. Evaluate at >= 100 qualifying signals and >= 30 days; until then 'too early'. (Expect only ~1 of 5 top-5 signals per day to qualify.)

### Entry time 07:00 vs 08:00 vs 09:00 PT for the same top-5 picks (2026-11-18 14:15 PT; `top5_entry_times.py`, exploratory)
Same 900 top-5 picks (chosen at 07:00 PT), entered at the close of the 07:00, 08:00 or 09:00 PT bar; frozen P1/P2 scoring; random control delayed the same way.
| entry | P1 1.5 %/4 h hit | right / wrong first | vs random (pt) | P2 2 %/next day right / wrong first | vs random (pt) |
|---|---|---|---|---|---|
| 07:00 | 31.4 % | 28.0 / 27.9 | +2.0 (p 0.29) | 40.7 / 37.2 | +7.1 (p 0.04) |
| 08:00 | 23.6 % | 21.7 / 21.7 | -0.4 (p 0.54) | 38.3 / 35.8 | +1.8 (p 0.32) |
| 09:00 | 22.3 % | 20.8 / 19.2 | +5.0 (p 0.04) | 37.8 / 36.0 | +3.4 (p 0.19) |
Waiting does not help: the 4-hour hit rate falls (less session left), right-first stays about equal to wrong-first, and the next-day tilt is largest at 07:00.
"Not yet moved" subset (<= +0.5 % since the open at the entry time; H7's rule) at 07:00: P2 +10.8 pt vs random (p 0.04; CHECK +19.7, 2024 / 2025 / 2026 +6.7 / +5.2 / +20.7; n=380),
P1 +5.2 pt (p 0.15, CHECK -0.5). At 08:00 / 09:00 the subset is weaker and flips sign by year. Post-hoc, 36 cells looked at; H7 stays a forward-only test.

---

## Run 2026-11-18 14:27 PT (daily forward run; scripts `top5_fwd.py` (new, forward-only, frozen rules) and `fwd_tally.py`)

**Top-5 direction, forward (frozen P1 / P2=H6 / H7 rules; same 07:00 PT picks entered at 07:00 / 08:00 / 09:00 PT; random control delayed the same way).**
Qualifying signals (dated after 2026-11-18): **0 signals, 0 days at every entry time -- too early, no conclusion.**
Pre-start forward days (Nov 16-18, 15 top-5 signals, 3 days; reported only, not counted, P2 for Nov 18 pending):
| entry | open -> entry (top 5 / random) | P1 hit | P1 right / wrong first | random right / wrong | P2 right / wrong first (n=10) | random right / wrong |
|---|---|---|---|---|---|---|
| 07:00 | +0.3 / +0.1 % | 33 % | 33 / 40 % [right CI 15-58] | 53 / 27 % | 50 / 50 % | 50 / 40 % |
| 08:00 | -0.2 / +0.7 % | 27 % | 20 / 40 % | 27 / 47 % | 70 / 30 % | 30 / 60 % |
| 09:00 | -0.6 / +0.7 % | 47 % | 47 / 13 % | 33 / 40 % | 70 / 20 % | 30 / 50 % |
H7 subset (not moved > +0.5 % by the 07:00 bar): 8 of 15 signals; P1 right/wrong 12.5/50 % (07:00), 12.5/50 % (08:00), 50/12.5 % (09:00); P2 n=4. Far too small to read.
In these 3 days the top-5 stocks had moved only +0.3 % their way by 07:00 (history +1.0 %), i.e. less lateness than usual; nothing to conclude.

**Forward tally** (`fwd_tally.py`): 4 forward days (Nov 13-18), 483 rows, 26 variants (n 12-20). Stock-move units: `control_random` n=20, win 60 %, +0.12 ATR;
every screener variant is below it (-0.06 to -0.26 ATR vs control; screener_top5 -0.01 ATR, win 47 %, n=15). Too early.
- Live vs replay: still only Nov 13 overlaps; 7 matched rows identical (entry price and ret_atr diff 0); the rest are different variant sets. No mismatch seen.
- Drift vs history unchanged in kind: atr_pct median 6.6 vs 3.9 %, opp 84 vs 76, fired 24 vs 4 bars, tight 7 vs 10, puts 56 %, setup=True 80 %, green dot 35 vs 59 %; tod median 07:15 PT.
- **Real spreads, first join of forward entries to logged quotes (Nov 18, 16 per profile): median A 10.0 %, B 12.5 %.** All Nov 18 entry quotes: A 10.3 %, B 9.5 % (17 % <= 5 %).
  Drive `tradability_log` (3 days): A 6.7 %, B 6.4 %; `tradability_delta_log`: A 13.4 %, B 11.9 %. Spreads stay ~2x the 5 % assumption.
- H1 / H2 / H4 / H5: 0 trades after 2026-11-18 -- not yet testable.

**New data check (Drive `screener_results`).** No file modified after the last ledger entry (14:15 PT). Files added 12:34-13:38 PT today that no ledger entry had looked at:
`multi_chart_state_rows.csv.gz` (1.12M rows, 49 tickers, 748 days 2023-11..2026-11: 2H / 1H / 15m state vs the side on 15-min bars from 07:15 to 11:00 PT, outcome columns
win2/touch2/awin2/win4 undocumented, no prices), plus the user's own Colab test files `multi_chart_state_tests`, `multi_late_entry_features/_tests`,
`multi_opp_calibration_entries/_tests`, `multi_move_duration_test`. The user's own tests flag 0 CONFIRMED for chart states and 0 WORKS for late entry; opp calibration flags
"score 90+ vs 70-89 on win2", but 2-hour / 2-day moves and option returns show no difference. **No new test run:** the late-entry / opp files are the same 180-day entries
(existing tables, not re-mined), and the chart-state rows start 45 minutes after the open with undefined outcomes, so they cannot answer the priority question
(information known at or before the open). Still missing for that: pre-market / opening-gap data, prior-day / daily squeeze state, SPY/QQQ bars.

**Next:** keep the daily forward tally; first qualifying top-5 signals arrive Nov 19. A pre-open test needs daily-bar squeeze state or pre-market gap/volume exported
(ideally with the 748-day span of the chart-state file and its outcome definitions).

Files: `research/results/2026-11-18_1427_forward.csv.gz` (tables top5_direction_forward, forward_tally, new_drive_files); `python -I top5_fwd.py <main data dir> <out.csv>`.

---

## Pre-registration 2026-11-18 14:35 PT -- "Earlier squeezes" test (written BEFORE any result was computed; script `squeeze_mtf.py`)
Squeeze math = `tester/core.squeeze_calc` (the screener's own Squeeze Pro port) applied to 1-hour and daily bars built from the 15-min regular-session bars
(Drive parts, 49 tickers, 2023-11..2026-11). 1H bars: session-aligned hours (6:30, 7:30 ... PT), the hour in progress at decision time is included up to that bar's
close (as a live chart shows it). Daily bars: regular session; only days up to the PRIOR close are used (known before the open). Momentum = squeeze momentum (linreg).
Scoring is the frozen P1 (+/-1.5 % within 16 bars / 4 h, same session) and P2 (+/-2 % through the next day's close), right-first minus wrong-first.
Fit < 2025-12-30 <= CHECK. Pass rule: same sign in fit and CHECK, CHECK n >= 100 and >= 30 days, one-sided day-clustered sign-flip p, BH over the 8 primary tests < 0.10.
- **A. 1H state on screener signals** (3,036 unique historical screener entries + 900 top-5; baseline = `control_random` same side same day):
  A1 = signals whose 1H squeeze is still coiled (orange or red) [P1, P2]; A2 = signals whose 1H squeeze is green (already fired) [P1, P2] (expected worse).
- **B. Pre-open daily watchlist** (all 49 tickers x every trading day 2024-03-06..2026-11-17; baseline = ALL 49 tickers taken in the same direction the same day with
  the same entry rule): candidate CALL if at the prior close the daily squeeze is orange or red AND daily momentum rose on each of the last 2 days; PUT if it fell on each.
  B1 = enter at the 6:30 PT open price [P1, P2]; B2 = enter at the close of the first 15-min bar (6:45 PT) only if that bar closed in the candidate direction
  (baseline = all tickers whose first bar closed in that direction) [P1, P2].
Reported (not primary): per year, per side, 1H black, daily black/green, Wilson CIs, and forward days.

### Result -- "Earlier squeezes" test (run 2026-11-18 14:50 PT; `squeeze_mtf.py`)
Data: A = 3,036 historical screener signals (+ 900 random), 180 days; B = 49 tickers x 677 trading days (2024-03-06..2026-11-16), 10,710 watchlist candidates
(fit 6,914 / CHECK 3,796 ticker-day-sides, 221 CHECK days). 1H state of screener signals: green 37 %, black 28 %, red 28 %, orange 6 % (random entries about the same).
| primary test | score | CHECK n / days | right / wrong first | baseline right / wrong | vs baseline fit / CHECK (pt) | p | BH q (8) |
|---|---|---|---|---|---|---|---|
| A1 screener, 1H still coiled (orange/red) | P1 1.5 %/4 h | 391 / 58 | 31.5 / 27.9 | 30.0 / 32.3 | -2.9 / +4.1 | 0.33 | 0.73 |
| A1 | P2 2 %/next day | 391 / 58 | 40.9 / 41.2 | 43.0 / 40.0 | +1.8 / +2.1 | 0.40 | 0.73 |
| A2 screener, 1H green (fired) | P1 | 480 / 60 | 29.4 / 33.1 | 30.0 / 32.3 | +1.4 / -9.4 | 0.90 | 0.94 |
| A2 | P2 | 480 / 60 | 44.4 / 44.6 | 43.0 / 40.0 | +2.7 / -0.9 | 0.55 | 0.73 |
| B1 daily coil + 2-day momentum, enter at 6:30 PT open | P1 | 3,796 / 221 | 38.6 / 35.6 | 37.8 / 37.8 | +0.1 / +2.4 | 0.06 | 0.34 |
| B1 | P2 | 3,796 / 221 | 44.6 / 42.0 | 43.8 / 43.8 | -0.5 / +2.2 | 0.09 | 0.34 |
| B2 B1 + first 15-min bar closes with the side, enter 6:45 PT | P1 | 1,994 / 221 | 31.0 / 34.1 | 33.5 / 33.6 | +0.2 / -3.1 | 0.94 | 0.94 |
| B2 | P2 | 1,994 / 221 | 42.5 / 41.7 | 42.7 / 43.0 | +1.0 / +0.2 | 0.47 | 0.73 |
**Verdict: 0 of 8 pass.** A 1H coil on the screener signal is not reliably better than a 1H green one (sign flips between fit and CHECK); the pre-open daily
watchlist is ~0 in fit and only slightly positive in CHECK; waiting for the first 15-min bar to confirm removes even that. First-bar direction alone: 0.
**Exploratory (not primary, post-hoc subsets):**
- Top-5 signals with 1H still coiled, P2: fit +7.3 / CHECK +22.3 pt (p 0.02, n=118, 52 days), 2024 / 2025 / 2026 +8.5 / +6.4 / +22.3. Same family as H7 ("not yet moved"). Small n.
- Daily watchlist PUT side, open entry: CHECK +6.4 (P1) / +7.6 (P2) pt, p < 0.01, but fit +0.2 / +1.5 and 2024-2025 ~0 -> a 2026 effect.
**H8 (pre-registered 2026-11-18 14:50 PT, forward only, frozen):** top-5 signals after 2026-11-18 whose 1H squeeze (screener's squeeze_calc on session-aligned hours,
hour in progress included) is orange or red at the signal bar; frozen P1 / P2 scoring vs random same-side same-day; >= 100 signals and >= 30 days before any conclusion.

### 1H orange vs 1H red (2026-11-18 15:05 PT; `squeeze_orange_red.py`, EXPLORATORY: split of a group already seen)
Right-first minus wrong-first vs random same-side same-day, points (all dates; fit / CHECK; 2024 / 2025 / 2026):
| group | 1H state | n | P1 1.5 %/4 h | P2 2 %/next day |
|---|---|---|---|---|
| all screener | orange | 225 | **-10.3** (-7.2 / -17.2; -1.5 / -13.3 / -17.7) | +2.2 (+2.3 / +2.2) |
| all screener | red | 983 | +1.9 (-1.0 / +7.9) | +2.4 (+2.6 / +2.0) |
| all screener | black | 1,000 | +1.5 | +2.2 |
| all screener | green | 1,308 | -2.2 (+1.4 / -9.4) | +1.5 |
| top 5 | orange | 96 | -1.2 | +9.1 (+6.8 / +12.4; +19.1 / -11.2 / +12.1) |
| top 5 | red | 256 | +3.1 | **+12.8** (+8.9 / +20.9; +7.2 / +10.5 / +20.9; p 0.02) |
| top 5 | green | 316 | +3.6 | +11.6 (+13.0 / +8.9; p 0.03) |
Orange minus red, direct (days with both): screener P1 -3.0, P2 -5.6; top 5 P1 +1.0, P2 -12.7; all p > 0.3.
Read: a 1H ORANGE (tightest) coil is the worst state for the 4-hour test on screener signals (fewer moves, more wrong-first); RED is neutral-to-better.
For the top 5, the next-day lean is present in red, green and orange alike, so it is mainly a top-5 effect, not a squeeze-colour effect; red is the most
consistent by year. Orange vs red is not statistically different. Small samples (orange: 76 signals in CHECK). H8 (orange or red) stays as registered; no new hypothesis added.

---

## Pre-registration 2026-11-18 15:20 PT -- "Catch the drift early" trigger scan (written BEFORE any result; script `early_triggers.py`)
Universe scan: 49 tickers x every 15-min bar whose close is 06:45-10:00 PT, 2024-03-06..2026-11-16 (Drive stock-bar parts). Squeeze = `tester/core.squeeze_calc`
on the continuous 15-min series and on session-aligned 1H bars (LAST COMPLETED hour only, causal). Entry = close of the trigger bar.
Triggers (direction rule in brackets):
- **E1 15m fire inside a 1H coil:** 15m dot turns green on this bar after >= 4 orange/red dots in the coil just before (screener's MIN_TIGHT_BARS), and the last completed 1H dot is orange or red [CALL if 15m momentum > 0, PUT if < 0].
- **E2 15m fire with 1H already green:** same, 1H dot green (contrast; expected worse).
- **E3 momentum turn while still coiled (pre-fire):** 15m dot orange or red, and 15m momentum rose (fell) on each of the last 2 bars; only the FIRST such bar of a coil per direction [CALL if rising, PUT if falling].
- **E4 = E3 and the last completed 1H dot is also orange or red.**
Baseline (isolates the timing value of the squeeze): all ticker-bars of the same day, same side, same clock hour, chosen by the same direction rule alone
(E1/E2: momentum sign; E3/E4: 2-bar momentum slope) without the squeeze condition. Scoring = frozen P1 (+/-1.5 % within 16 bars, same session) and
P2 (+/-2 % through the next day's close), right-first minus wrong-first; cells = (day, side, hour), day-clustered sign-flip p (one-sided), BH over the 8 primary tests.
Pass: same sign fit (< 2025-12-30) and CHECK, CHECK n >= 100 and >= 30 days, q < 0.10. Reported, not primary: per year, per side, and the **lead time** vs the
screener: on the 180 days with screener entries, share of triggers followed later the same day by a screener signal on the same ticker and side, median bars of lead,
and the price advantage (signed % between the trigger entry and the later screener entry).

### Result -- "Catch the drift early" trigger scan (run 2026-11-18 15:30 PT; `early_triggers.py`)
580,866 ticker-bar-sides scanned (06:45-10:00 PT closes, 677 days). Triggers: E1 4,768, E2 4,635, E3 16,475, E4 5,459. Points = right-first minus wrong-first vs the plain
direction rule at the same day / side / hour.
| primary test | P1 1.5 %/4 h fit / CHECK (p) | P2 2 %/next day fit / CHECK (p) | BH q |
|---|---|---|---|
| E1 15m fire inside a 1H coil | -2.5 / +0.1 (0.48) | -1.4 / -0.7 (0.60) | 0.85 |
| E2 15m fire, 1H already green | +1.4 / -1.2 (0.73) | -3.4 / -1.9 (0.77) | 0.85 |
| E3 momentum turn while 15m still coiled | +0.2 / +0.6 (0.29) | -0.3 / -1.0 (0.80) | 0.85 |
| E4 E3 + 1H also coiled | +0.3 / -2.2 (0.85) | -0.5 / -1.8 (0.76) | 0.85 |
**Verdict: 0 of 8 pass; every trigger is within ~2 points of the plain momentum-direction baseline.** Squeeze timing (15m fire, 1H coil, pre-fire momentum turn)
adds no direction information beyond the momentum sign itself. (E3 PUT-only CHECK +3.8 / +3.2, p 0.01 / 0.05, but fit +1.0 / +0.2 -> not consistent.)
**Lead time vs the screener (180 entry days):** E1 / E2 fire about when the screener does (26 % / 24 % followed by a screener signal, median lead 1 bar, price advantage ~0.0-0.1 %).
E3 / E4 are genuinely early: when a screener signal follows, it is a median **5 bars (75 min) later and ~0.7-0.9 % further along** -- but only **6 %** of E3/E4 triggers
are followed by a screener signal; the other 94 % never become one, and overall E3 is a coin flip (right 24.6 / wrong 23.7 %).
Read: earlier squeeze-based triggers do fire before the move, but they fire before many non-moves too. The screener looks right in hindsight because it waits for the move
to show; any earlier version of the same indicators gives up that selection. Catching the drift early needs information that separates the 6 % from the 94 % at trigger time
(not in the price-based squeeze/momentum set tested here: candidates are market/sector context at the open, news/earnings, pre-market volume, options flow).

### +20 % target, 18-40 % stops on today's groups (run 2026-11-19; `target20.py`, real option bars, run8_sim fills, exploratory)
Profile A (~7 DTE), entry at the signal, all dates; avg after costs at 5 % / 10 % spread; vs random same-side same-day (pt):
| exit | group | n | win % [95 %] | avg win / avg loss | break-even win % | avg 5 % / 10 % spread | vs random |
|---|---|---|---|---|---|---|---|
| T13/S25 (plan) | top 5 | 830 | 60.8 [57.5-64.1] | +10.5 / -36.7 | 77.7 | -7.9 / -12.9 | +1.0 |
| T20/S18 | top 5 | 830 | 48.7 [45.3-52.1] | +17.4 / -30.2 | 63.5 | -7.1 / -12.1 | +1.0 |
| T20/S25 | top 5 | 830 | 53.7 [50.3-57.1] | +17.4 / -36.9 | 67.9 | -7.7 / -12.7 | +1.0 |
| T20/S18 | top 5, H7 | 348 | 45.4 | +17.3 / -30.9 | 64.1 | -9.0 / -14.0 | -0.4 |
| T20/S18 | top 5, H8 | 324 | 49.7 | +17.4 / -31.0 | 64.0 | -6.9 / -11.9 | +1.0 |
| T20/S18 | all screener | 3,220 | 47.6 | +17.4 / -30.5 | 63.7 | -7.7 / -12.7 | +0.4 |
| T20/S18 | random | 818 | 45.8 | +17.5 / -30.6 | 63.6 | -8.6 / -13.6 | -- |
Profile B: T20/S18 top 5 -9.9 % (plan -11.1 %). Entries at ~08:00 / ~09:00 PT: no better (A T20/S25 top 5 -8.7 / -8.3 %).
Every combination (T13/T20/T30 x S15-S40/none x 5 groups x 3 entry times x 2 profiles) is negative at 5 % spread and about -12..-21 % at 10 %.
A +20 % / -18 % exit loses slightly less than the plan (~0.8 pt) but wins drop to ~49 % against a 64 % break-even. Realised losses are ~-30 % for an 18 % stop
(close-triggered stop, next-bar fill, spread, overnight gaps). No exit fixes a coin-flip entry.

### Why the average loss is ~-30 % with an 18 % stop (2026-11-19; `loss_breakdown.py`)
Profile A top 5, T20/S18, 830 trades: ~99 % of losers are stop-outs. Average stopped trade = **-25.3 % at the 15-min close that triggers the stop** (the stop is checked on
closes, and 10 % of all 15-min option bars move > 18 % in a single bar; median bar move 5.4 %), then ~0 more by the next-bar fill (-25.1 %), then **-5.0 % costs**
(half of a 5 % spread on entry and on exit) = **-30.1 %**. 32 % of stops trigger beyond -25 %, 10 % beyond -35 %. Overnight gaps are rare (1.4 % of stops).
27 % of stop fills come > 15 min after the trigger (sparse option prints); illiquid contracts -32.9 % vs liquid -29.3 %. At the real ~10 % spread the cost is ~10 pt, not 5.
A resting stop order (fill at -18 % or the bar open if it gapped through) cuts the average loss to -27.2 % but also stops more trades that would have recovered:
win 46.6 %, average -6.4 % per trade (vs -7.1 %). Example: BA 6/26 222.5 put, 2026-06-18: +17 % at 07:00 PT, +6 % at 07:30, -26 % at the 07:45 close (one bar), fill -27.6 %, -30.1 % after costs.
Pre-market check: Drive stock bars and repo data/bars are regular-session only (09:30-16:00 ET; tester/collect.py uses yfinance 15m and core.regular_et), so no pre-market data exists yet.

### Hold longer / longer DTE? (2026-11-19; `hold_dte.py`, real option bars, exploratory)
**Cost of time** (option return when the stock ends flat, regression intercept, no spread; exit 12:45 PT): A (~7 DTE): day 0 -0.5 %, day 1 -4.5 %, day 2 -10.7 %.
B (~21 DTE): day 0 ~0, day 1 -1.9 %, day 2 -5.2 %, day 3 -6.4 %, day 5 -11.0 %, day 7 -17.4 %. Leverage: A ~12 % option move per 1 % stock move, B ~8 %.
So B roughly halves the daily time cost but also gives ~1/3 less leverage.
**Hold to 12:45 PT, no target / no stop, after 5 % spread (top 5; all screener; random):** A day 0 -3.9 / -4.5 / -6.3 %, day 1 -3.0 / -6.9 / -5.9 %, day 2 -7.5 / -7.8 / -8.1 %;
B day 0 -3.4 / -4.1 / -6.0 %, day 1 -4.4 / -5.7 / -6.0 %, day 2 -5.1 / -8.6 / -7.0 %, day 3 -6.0 %, day 4-7 -8 to -24 %. Every cell negative; CHECK worse than fit
(top 5 A day 1: fit -2.1 / CHECK -4.9 %). Calls ~0 to +2.5 % vs puts -6 to -18 % (market up-drift). At 10 % spread add ~-5 pt. Medians -6 to -47 %.
Read: shorter, same-day exits lose least; holding past day 2 on B gets much worse (the stock itself drifts against the signal after ~day 2). Lower theta does not make it profitable.
Pre-market export (user's Colab, Alpaca SIP): 2024 and 2025 files written; 2026 failed on 'subscription does not permit querying recent SIP data' (end date in the last 15 min).

---

## Pre-registration 2026-11-19 07:30 PT -- "Beat the coin flip": fade / opening-range / daily-trend scan (BEFORE any result; script `new_avenues.py`)
Universe scan, 49 tickers, 2024-03-06..2026-11-16 (regular-session 15-min bars). Entry = close of the decision bar. Frozen P1 / P2 scoring (right-first minus wrong-first).
Baseline = all 49 tickers taken in the same direction on the same day at the same entry bar (O1: same clock hour). Day-clustered one-sided sign-flip p, BH over the 6 primary tests,
pass = same sign fit (< 2025-12-30) and CHECK, CHECK n >= 100 and >= 30 days, q < 0.10.
- **F1 Fade the morning move (mean reversion):** at the 07:00 PT close, if the stock moved >= +0.5 x its 14-day average daily range (ATR%) since the 06:30 open -> PUT; <= -0.5 x ATR -> CALL.
- **O1 Opening-range breakout:** range = high/low of 06:30-07:00 PT; the first 15-min close above the range high (CALL) or below the low (PUT) between 07:15 and 10:00 PT; one per ticker-day.
- **T1 Daily trend:** at the 07:00 PT close, CALL if the prior close is above its 20-day average and the 20-day average is higher than 5 days earlier; PUT if below and falling.
Reported, not primary: F1 mirror (continuation), F1 by side and year, thresholds 0.3 / 1.0 ATR.
Pending (needs the 2026 pre-market + SPY/QQQ files): pre-market gap / pre-market volume / SPY-QQQ direction tests, to be pre-registered separately.

### Result -- fade / opening-range / daily-trend scan (run 2026-11-19 07:45 PT; `new_avenues.py`)
113,232 ticker-day-sides. Points vs all 49 tickers same direction same day (fit / CHECK):
| primary | P1 1.5 %/4 h | P2 2 %/next day | right-way after 1 h (CHECK) | BH q |
|---|---|---|---|---|
| F1 fade the morning move (>= 0.5 ATR), n CHECK 2,436 | -2.2 / -2.1 (p 0.85) | -0.1 / -2.2 (p 0.84) | 49.2 % | 0.98 |
| O1 opening-range breakout, n CHECK 7,933 | -0.8 / -1.7 (p 0.98) | -0.8 / -1.5 (p 0.92) | 49.2 % | 0.98 |
| T1 daily 20-day trend, n CHECK 8,047 | -1.0 / -1.3 (p 0.87) | -1.2 / -1.2 (p 0.81) | 49.0 % | 0.98 |
**Verdict: 0 of 6 pass.** Fading does not work (its mirror, continuation >= 0.5 ATR, is +2 pt, p 0.15 -- small and not significant). Opening-range breaks and the
daily trend carry no direction information at these horizons. Right-way share after 1 hour is 48-51 % in every group.
Cumulative picture: squeeze states (15m / 1H / daily), momentum, ribbon, opp, fire age, sector, market breadth, fade, continuation, ORB, daily trend, entry time --
all ~coin flip on these 49 names at 1 h - 2 day horizons. Untested and plausibly informative: pre-market gap / volume and SPY/QQQ (files arriving), earnings / news
catalysts, options flow (unusual option volume / IV change), and changing the bet so a coin flip can pay (premium selling / defined-risk spreads).

---

## Pre-registration 2026-11-19 08:30 PT -- Pre-market test (BEFORE any result; script `premarket_test.py`)
New data (user's Colab, Alpaca SIP, Drive `screener_results/premarket/`): `premarket_bars_2024/2025/2026.csv.gz` (04:00-09:30 ET = 01:00-06:30 PT, 15-min, 49 tickers + SPY + QQQ),
`index_bars_*` (SPY/QQQ regular session). All features are known at the 06:30 PT open:
gap = regular open vs prior regular close (%), in units of the 14-day average daily range (ATR%); pre-market volume ratio = today's 01:00-06:30 PT volume / average of the
prior 20 days' pre-market volume; SPY gap = SPY regular open vs prior close.
Entry = 06:30 PT regular open price; frozen P1 (+/-1.5 % within 16 bars from the open, same session) and P2 (+/-2 % through the next day's close), right-first minus wrong-first.
Baseline = all 49 tickers taken in the same direction on the same day with the same entry. Fit < 2025-12-30 <= CHECK; one-sided day-clustered sign-flip p; BH over 6; same pass rule.
- **G1 gap-and-go on heavy pre-market volume:** |gap| >= 0.5 ATR and pre-market volume ratio >= 2 -> trade in the gap direction.
- **G2 fade a quiet gap:** |gap| >= 0.5 ATR and pre-market volume ratio < 1 -> trade against the gap.
- **M1 gap with the market:** |gap| >= 0.5 ATR in the same direction as a SPY gap of >= 0.25 % -> trade in the gap direction.
Reported, not primary: by side and year; the mirrors of G1/G2/M1; pre-market volume ratio buckets for the earlier E3 early triggers (share that run).

### Result -- Pre-market test (run 2026-11-19 08:45 PT; `premarket_test.py`)
64,368 ticker-day-sides, 678 days; pre-market volume known for 97 %. Points vs all 49 tickers same direction same day, entry at the 06:30 PT open (fit / CHECK):
| primary | P1 1.5 %/4 h | P2 2 %/next day | BH q (6) |
|---|---|---|---|
| G1 gap-and-go, pre-market volume >= 2x (CHECK n 704) | -1.9 / +2.0 (p 0.32) | -1.9 / 0.0 (p 0.50) | 0.49 / 0.50 |
| G2 fade a quiet gap (pre-market volume < 1x) (n 1,011) | +1.1 / +0.4 (p 0.47) | +2.9 / +4.3 (p 0.17) | 0.50 / 0.34 |
| M1 stock gap >= 0.5 ATR with a SPY gap >= 0.25 %, go with it (n 1,518, 128 days) | **+2.3 / +7.1 (p 0.02)** | -0.7 / +4.2 (p 0.12) | **0.09** / 0.34 |
**M1 / P1 formally passes the pre-registered rule** (2024 / 2025 / 2026: +0.0 / +4.1 / +7.1). **But it is a relative result, not a tradeable edge:** in absolute terms M1 is
right-first 34.0 % vs wrong-first 37.6 % (fit) and 41.3 % vs 41.8 % (CHECK) -- a coin flip or worse. It beats the baseline because, on SPY-gap days, the average stock traded in the
SPY-gap direction does worse (CHECK 37.3 / 39.5; going AGAINST the SPY gap 39.5 / 37.3, fit 32.5 / 30.8): the market's opening gap tends to fade a little, and stocks with their own
big gap in the same direction fade less. Not a buy signal by itself; no PR. Other: pre-market volume buckets do not separate the E3 early triggers that run (edge -1..+2 pt).
**Candidate (post-hoc, forward-only) H9:** on days SPY gaps >= 0.25 % at the open, trade AGAINST the SPY gap (SPY itself, scored +/-0.5 % within 4 h right-first vs wrong-first);
evaluate only on days after 2026-11-19 once >= 60 such days exist. Not yet registered -- pending the user's go-ahead.

---

## Pre-registration 2026-11-19 09:10 PT -- VWAP and Fibonacci retest scan (BEFORE any result; script `vwap_fib.py`) + forward H9
Universe: 49 tickers, 2024-03-06..2026-11-16, regular-session 15-min bars (with volume). Session VWAP = cumulative (H+L+C)/3 x volume from 06:30 PT. Decision bars close 07:15-10:00 PT,
one trigger per ticker-day per rule, entry = trigger bar close. Frozen P1 / P2 scoring vs all 49 tickers same direction same day same clock hour; BH over the 7 primary tests below.
- **V1 VWAP reclaim:** first close above VWAP after a close below it (CALL); first close below after above (PUT).
- **V2 VWAP pullback-retest:** the stock was >= 0.5 ATR above VWAP earlier today, then a bar's low touches VWAP (<= VWAP x 1.001) and the bar closes above VWAP (CALL); mirror for PUT.
- **FR Fibonacci retest after an opening-range breakout ("let it cool, enter on the retest"):** opening range = 06:30-07:00 PT; break = first close above the range high (CALL) / below
  the low (PUT); impulse = from the day's extreme before the break (SL) to the running extreme after it (SH). Trigger = first later bar whose low (high for PUT) enters the 38.2-61.8 %
  retracement zone without crossing the 78.6 % level, and that closes in the trade direction (close > open for CALL, < for PUT).
- **FR-E Fibonacci trade expectancy (stock terms, no baseline):** for FR triggers, target = 127.2 % extension of the impulse, stop = 78.6 % retracement; R = +reward/risk if the target
  is touched first, -1 if the stop is touched first, else the 13:00 PT close in R units. Test: mean R > 0 (day-clustered sign-flip), same sign fit and CHECK.
Reported (not primary): the 'fast' entry = the breakout bar itself (O1) with the same R scoring; by side and year.

**H9 (pre-registered 2026-11-19 09:10 PT, forward only):** on days after 2026-11-19 when SPY opens with a gap >= 0.25 % vs the prior close, trade SPY AGAINST the gap at the 06:30 PT open.
Score: +/-0.5 % within 16 bars (same session), right-first vs wrong-first; also SPY's 13:00 PT close vs the open (signed). Evaluate at >= 60 qualifying days; until then 'too early'.
Data: SPY bars from the user's index export / any later SPY export. (Origin: post-hoc observation in the pre-market test that SPY-gap direction trades fade.)

### Result -- VWAP and Fibonacci retest scan (run 2026-11-19 09:25 PT; `vwap_fib.py`)
Points vs all 49 tickers same direction, same day, same hour (fit / CHECK); right-first / wrong-first is absolute (CHECK):
| primary | P1 1.5 %/4 h | P2 2 %/next day | CHECK right / wrong (P1; P2) | BH q (7) |
|---|---|---|---|---|
| V1 VWAP reclaim (n CHECK 13,541) | -1.2 / -1.2 (p 0.97) | -1.3 / -1.4 (p 0.98) | 24.7 / 23.8; 40.6 / 40.6 | 0.98 |
| **V2 VWAP pullback-retest** (n CHECK 369, 130 days) | **+5.0 / +9.5 (p 0.034)** | **+9.2 / +11.6 (p 0.030)** | **34.7 / 25.5; 49.6 / 38.8** | **0.12 / 0.12** |
| FR Fibonacci retest after a breakout (n 2,649) | +1.1 / -1.8 (p 0.90) | -0.2 / -1.8 (p 0.84) | 21.1 / 23.4; 40.1 / 41.0 | 0.98 |
| FR-E Fibonacci trade (127.2 % target, 78.6 % stop), mean R | 0.00 / -0.04 R (p 0.93), median -0.10 R | | | 0.98 |
Reference: the 'fast' breakout-bar entry (O1) -1.2 / -2.3 pt and 0.0 R. **0 of 7 pass the formal rule**, but **V2 just misses (q 0.12)** and is the strongest result so far:
positive in fit, CHECK and every year (P1 2024 / 2025 / 2026 +7.4 / +3.0 / +9.5; P2 +13.4 / +5.5 / +11.6), both sides positive, and -- unlike every earlier lead -- positive in
ABSOLUTE terms (right-first beats wrong-first by ~9-11 pt). Small n (814 fit / 369 CHECK). Fibonacci retests and extensions: no edge (expectancy ~0 R).
**H10 (pre-registered 2026-11-19 09:40 PT, forward only, frozen as V2):** universe-wide V2 triggers on days after 2026-11-19 (stock >= 0.5 ATR beyond session VWAP earlier today, then a
15-min bar touches VWAP and closes back on the trend side, bar close 07:15-10:00 PT); P1 / P2 vs all tickers same direction same day same hour; >= 100 triggers and >= 30 days.

### Deep look at M1 "stock gaps big with SPY, go with it" (2026-11-19 09:40 PT; `m1_dive.py`, exploratory)
4,260 cases, 363 days. Signed move in the gap direction from the 06:30 PT open: +1 h -0.13 % (right way 46 %), +4 h -0.16 % (47.5 %), 13:00 PT close -0.26 % (46 %), next close -0.04 % (49.5 %).
Fit: 45 / 46 / 45 % right way; CHECK (2026): 47 / 50 / 49 %. Gap filled the same day 28 % (vs 71 % for small gaps). No sub-group is clearly above 50 %
(SPY gap 0.25-0.5 / 0.5-1 / >= 1 %: close 46 / 48 / 44 %; stock gap >= 2 ATR: 4 h 53 %, n 191; pre-market volume >= 2x: 4 h 51 %; calls 49 % / puts 46 % at 4 h).
Conclusion: in absolute terms going WITH a big gap that matches SPY loses slightly (it slightly fades); it only beat the baseline because ordinary stocks fade SPY gaps more. Not tradeable.

---

## Pre-registration 2026-11-19 10:05 PT -- "Strong gapper, enter on the VWAP retest" (BEFORE any result; scripts `vwap_fib.py` (+VT tag, saves rows) and `gap_vwap.py`)
Combines the M1 set (stock gap >= 0.5 ATR in the same direction as a SPY opening gap >= 0.25 %) with a VWAP retest entry in the gap direction, bar close 07:15-10:00 PT:
- **GV-A:** M1 stock-day AND a V2 trigger in the gap direction (stock >= 0.5 ATR beyond session VWAP earlier today, then a bar touches VWAP and closes back on the gap side).
- **GV-B:** M1 stock-day AND the first bar that touches VWAP (low <= VWAP x 1.001 for an up gap; high >= VWAP x 0.999 for a down gap) and closes back on the gap side (no extension requirement).
Scoring: frozen P1 / P2 vs all 49 tickers same direction same day same hour, plus absolute right-first vs wrong-first. Because both parts were chosen after seeing their separate
results, the HISTORICAL run is labelled exploratory (a lead), BH over these 4 tests reported for information only. **H11 (forward only, frozen as GV-A and GV-B):** days after
2026-11-19; evaluate at >= 60 triggers and >= 30 days.

### Result -- strong gapper + VWAP retest (run 2026-11-19 10:20 PT; `gap_vwap.py`; historical = exploratory lead)
| rule | triggers (days) all / CHECK | P1 vs base all; fit / CHECK | P2 vs base all; fit / CHECK | CHECK right / wrong (P1; P2) |
|---|---|---|---|---|
| GV-A M1 + V2 retest | 138 (69) / 30 (21) | +6.0 (p 0.22); +1.2 / +16.9 | +19.1 (p 0.02); +12.6 / +34.0 | 40.0 / 26.7; 50.0 / 40.0 |
| GV-B M1 + first VWAP touch-and-hold | 3,394 (359) / 1,205 (126) | -1.5 (p 0.80); -0.8 / -2.8 | -3.0 (p 0.92); -1.6 / -5.5 | 36.9 / 29.9; 47.3 / 42.6 |
| ref: V2 on all stocks | 1,183 (423) / 369 (130) | **+6.4 (p 0.01)**; +5.0 / +9.5 | **+9.9 (p < 0.01)**; +9.2 / +11.6 | 34.7 / 25.5; 49.6 / 38.8 |
| ref: any VWAP touch-and-hold, all stocks | 52,353 / 17,287 | -0.3 | -0.5 | 25.9 / 26.0; 41.1 / 41.2 |
Read: the SPY-gap filter does not add to V2; it shrinks the sample to ~2 triggers a week (30 in CHECK), far below any threshold (GV-A calls look strong, puts negative -- noise-level n).
GV-B (no extension requirement) is a coin flip, and so is any VWAP touch-and-hold. **What carries the edge is V2's 'extended >= 0.5 ATR from VWAP, then pulls back to VWAP and holds'**,
on any stock, both sides, every year. H11 (GV-A/GV-B) stays registered for forward tracking, but H10 (V2 on all stocks) is the one to watch.
Rough size of V2's edge in stock terms: P2 right-first 44 % vs wrong-first 36 % on +/-2 % moves (~+0.16 % per trade before costs); whether it survives option spreads
(~10 %) needs real option prices at the V2 trigger times (not in the current option-bar files, which only cover screener entries).

### Data notes (2026-11-19 10:45 PT)
- V2 trigger list (1,183 historical VWAP pullback-retest triggers, date / ticker / side / ET trigger bar close / split-adjusted stock price) sent to the user with a Colab cell that
  exports Alpaca option bars for the ATM contract (A ~7 DTE, B ~21 DTE; strike from the RAW unadjusted price) to Drive `screener_results/v2_options/`. Next run: price V2 on real options
  after 5 % / 10 % spread.
- Schwab API (user connected it in Colab): verified per schwab-py docs -- price history for stocks/ETFs only (1-min ~48 days, 5-30-min ~9 months, daily long history);
  no historical option prices and no historical bid/ask. Real-time quotes and option chains give live bid/ask going forward -> a quote/spread ledger must be built forward.
- A Schwab credential file now sits in the shared `screener_results` folder; research runs never open it. User asked to move it out of that folder.

---

## Pre-registration 2026-11-19 18:00 PT -- V2 (VWAP pullback-retest) on REAL option prices (BEFORE any result; script `v2_options.py`)
Data: user's Colab export `screener_results/v2_options/` (Alpaca 15-min option bars; ATM contract from the RAW stock price; A = expiry nearest 7 days (5-10), B = nearest 21 (17-28)).
Entry = open of the first option bar starting at/after the trigger bar close. Fill rules = run8_sim (targets fill only if the high clears target + 2.5; stops on a 15-min close,
filled at the next bar open - 2.5; time stop A day 2 12:45 PT, B day 7 12:45 PT). Costs: 5 % spread = raw - 2.5; 10 % spread (live quotes) = raw - 7.5.
Exits (4): PLAN T13/S25; T20/S18; same-day exit at 12:45 PT, no stop; trail activate +15 % / trail 15 %, no stop. Profiles A and B -> 8 primary tests.
Pass: average after the 10 % spread > 0 in fit (< 2025-12-30) AND CHECK; CHECK n >= 100 and >= 30 days; one-sided day-clustered sign-flip p (mean > 0) BH over 8 < 0.10.
Reported: 5 % spread, win % (Wilson), avg win / loss, break-even win %, per year, calls vs puts, liquid subset (>= 40 % of hold bars with trades), and the same exits on all
historical screener entries for comparison.

### Result -- V2 on REAL option prices (run 2026-11-19 18:15 PT; `v2_options.py`)
Export: 2,365 contract rows; A 979 ok (967 with bars, median 80 % of hold bars traded), B 1,150 ok (1,104 with bars, median 26 % -> B mostly illiquid); 233 no contract, 3 errors.
| exit | A ~7 DTE: win % / avg 5 % / avg 10 % (fit; CHECK at 10 %) | B ~21 DTE: win % / avg 5 % / avg 10 % (fit; CHECK) | screener entries, same exit, A / B at 5 % |
|---|---|---|---|
| PLAN T13/S25 | 57.8 / -9.0 / -14.0 (-13.0; -16.0) | 50.7 / -11.7 / -16.7 (-15.5; -19.6) | -8.2 / -10.2 |
| T20/S18 | 45.6 / -8.2 / -13.2 (-12.3; -15.0) | 40.3 / -10.9 / -15.9 (-14.7; -18.7) | -7.7 / -9.6 |
| same-day 12:45 PT, no stop | 37.8 / -2.2 / -7.2 (-7.1; -7.3) | 32.5 / -4.5 / -9.5 (-7.0; -14.9) | -4.1 / -1.7 |
| trail +15 / 15 | 39.2 / -3.0 / -8.0 (-6.4; -11.5) | 39.7 / -3.9 / -8.9 (-6.9; -13.3) | -1.7 / -0.5 |
**Verdict: 0 of 8 pass; every exit, profile, side, year and the liquid subset is negative** (best: A same-day exit -2.2 % at 5 %, -7.2 % at 10 %). V2 entries are no better on
options than ordinary screener entries. The stock-level lean (~+0.15 % per trade) is far smaller than the option round-trip cost (5-10 % of premium) plus decay;
V2 also fires later (07:15-10:00 PT), leaving less of the session. Calls lose less than puts again (market drift).
Implication: with this size of edge, ATM options cannot be the vehicle. If V2 holds forward (H10), the instrument would have to be the stock itself (spread ~0.02-0.1 %),
which is a different strategy; option buying needs an edge roughly 10x larger.

---

## Pre-registration 2026-11-19 18:35 PT -- V2 as a STOCK trade (BEFORE any result; script `v2_stock.py`)
Trades: the 1,183 historical V2 triggers (`v2_triggers.csv`); buy (CALL side) or short (PUT side) the stock at the trigger bar close. 15-min regular-session bars; split-adjusted prices
(percent returns unaffected). Three exits, all flat by the 13:00 PT close the same day:
- **X1 fixed:** target +1.5 %, stop -1.5 % (bar high/low touches; same-bar tie counts as the stop), else exit at the close 16 bars later or at the session close, whichever is first.
- **X2 ATR:** stop 0.5 x ATR% (14-day average daily range), target 1.0 x ATR%, else the 13:00 PT close.
- **X3 VWAP stop:** exit at the close of the first 15-min bar that closes back through session VWAP against the trade, else the 13:00 PT close.
Costs: round-trip 0.05 % and 0.10 % of price (spread + slippage; no commission). Baseline: all 49 tickers entered in the same direction at the same bar on the same day with the same exit.
Primary (3 tests): mean return after 0.10 % > 0 in fit (< 2025-12-30) and CHECK, CHECK n >= 100 and >= 30 days, one-sided day-clustered sign-flip p, BH over 3 < 0.10.
Reported: vs baseline, win %, average win / loss, per year, calls vs puts.

### Result -- V2 as a STOCK trade (run 2026-11-19 18:45 PT; `v2_stock.py`)
1,183 trades (fit 814 / CHECK 369, 130 days). Average % per trade (gross; after 0.10 % round trip), win % after costs:
| exit | gross | net 0.10 % (fit / CHECK) | win % | avg win / avg loss | vs same-bar baseline (p) | BH q |
|---|---|---|---|---|---|---|
| X1 +/-1.5 %, 4 h | +0.05 | -0.05 (-0.07 / +0.01) | 49.5 | +1.02 / -1.10 | +0.02 (0.04) | 0.52 |
| X2 1.0 ATR target / 0.5 ATR stop | +0.07 | -0.03 (-0.02 / -0.06) | 44.7 | +1.47 / -1.25 | +0.01 (0.09) | 0.52 |
| X3 VWAP-close stop | -0.09 | -0.19 (-0.23 / -0.10) | 23.6 | +1.58 / -0.73 | -0.05 (0.53) | 0.80 |
**Verdict: 0 of 3 pass.** As a stock trade V2 earns ~+0.05-0.07 % gross per trade, about the size of a round-trip cost; net of 0.05 % it is ~0 and net of 0.10 % slightly negative.
The right-first lean (35 vs 25 out of 100 on +/-1.5 %) is offset because most trades hit neither level and the end-of-window returns are small. Not tradeable as stock either.
H10 stays a forward-only check.

### First Schwab quote file (2026-11-19, user's Cell 48 logger, `screener_results/schwab_quotes/`)
140 quotes, 5 tickers (BA, MS, NFLX, ORCL, TXN), 06:43-06:48 PT only (~6 snapshots). Median spread: A ~7 DTE ATM 13.0 % (90th pct 28 %), A delta ~0.26 12.8 %;
B ~21 DTE ATM 9.0 %, B delta ~0.26 12.4 %. No zero-bid quotes. Too small to conclude; consistent with the ~10 % seen in data/quotes. Schwab has no historical option
prices or historical bid/ask (price history = stocks/ETFs only, OHLCV candles), so spread data accumulates only forward.

### Planned: 5-minute bars (2026-11-19 18:40 PT)
No 5-min data exists yet (all stock and option bars so far are 15-min). Sent the user a Colab export cell: 5-min stock bars (49 tickers + SPY/QQQ, 2024-01..now, per quarter,
`screener_results/bars_5min/stock5_*.csv.gz`) and 5-min option bars for the 10,018 contracts of the historical screener entries (`contracts_5min.csv`; per month, `opt5_*.csv.gz`).
When it lands, two pre-registered tests (rules to be written in the ledger BEFORE computing):
(1) same entries, same exit families as runs 6-9 (plan T13/S25, T20/S18, trails, time / same-day exits, partial take-profit) replayed on 5-min option bars vs the 15-min replay
-> does faster checking cut the stop overshoot and raise the average return;
(2) the screener's own indicators (tester/core: squeeze, momentum, HMA-Kahlman ribbon, opp score) computed on 5-min stock bars -> earlier signals; direction scored with the frozen
P1/P2 rules vs random, and lateness (move from the open to the signal) vs the 15-min version.

---

## Pre-registration 2026-11-19 19:15 PT -- 5-minute bar tests (BEFORE any result; scripts `exits_5min.py`, `signals_5min.py`)
Data (user's Colab, Alpaca, Drive `screener_results/bars_5min/`): stock5_* (2.78M 5-min regular-session bars, 51 tickers, 2024-01-02..2026-11-19) and opt5_* (1.24M 5-min bars,
all 10,018 contracts of the historical screener entries).
**Test 1 -- same trades, exits checked every 5 min.** The 11,688 entry x profile rows of cell37_scenario_trades; entry = open of the first 5-min option bar starting at/after the signal
(same moment as the 15-min replay). Fill rules as run8_sim, on 5-min bars (stop on a 5-min close -> next 5-min open - 2.5; target fills if the high clears target + 2.5;
time stop A day 2 / B day 7 at 12:45 PT). Exits (6): PLAN T13/S25; T20/S18; T20/S25; same-day 12:45 PT; trail +15/15; trail +10/10. Groups: all screener entries, top 5, random control.
Primary per exit x profile for the screener group (12): (a) profitable = average after a 10 % spread > 0 in fit AND CHECK, CHECK n >= 100 / >= 30 days, day-clustered sign-flip p,
BH over 12 < 0.10; (b) improvement = 5-min minus 15-min on the same trades > 0 in fit and CHECK (reported, day-clustered p). Also: stop overshoot (return at the triggering close).
**Test 2 -- the screener's indicators on 5-min charts.** tester/core build_tf (squeeze state + momentum + HMA-Kahlman ribbon + price vs ribbon) on 5-min bars and on 15-min bars
resampled from the same 5-min data, with the 1H layer from to_1h, scored by core.score_panel. Signal = first bar per ticker-day-direction with setup == True (checklist >= 5 of 6),
bar close 06:45-10:00 PT; variants: (S) all setups, (F) setups with a fresh fire (fired <= 4 bars after >= 4 tight bars), (H) setups with opp >= 85.
For each variant x timeframe: lateness (signed move from the 06:30 PT open to the signal), signal time, frozen P1 / P2 right-first vs wrong-first vs all tickers same direction same
day same hour. Primary (6 = 3 variants x P1/P2, 5-min only): same pass rule as before (fit and CHECK > 0 vs baseline, n, BH over 6). 5-min vs 15-min differences reported.

### Result -- 5-minute bar tests (run 2026-11-19 19:40 PT)
**Test 1 (`exits_5min.py`) -- same 11,688 trades, exits checked every 5 min (all paths built; 5-min vs 15-min, screener entries, after 5 % spread):**
| exit | A ~7 DTE avg 15-min -> 5-min | avg loss 15 -> 5 | stop trigger close 15 -> 5 | B ~21 DTE avg 15 -> 5 |
|---|---|---|---|---|
| PLAN T13/S25 | -8.2 -> -8.1 | -37.4 -> -35.7 | -33.1 -> -32.0 | -10.2 -> -10.4 |
| T20/S18 | -7.7 -> -7.6 | -30.5 -> -29.1 | -25.6 -> -24.6 | -9.6 -> -9.7 |
| T20/S25 | -8.2 -> -8.0 | -37.6 -> -35.8 | -33.3 -> -32.2 | -9.9 -> -10.0 |
| same-day 12:45 PT | -4.1 -> -4.0 | -27.8 -> -27.4 | -- | -1.7 -> -1.6 |
| trail +15/15 | -1.7 -> -2.0 | -40.0 -> -36.3 (avg win 47.7 -> 40.2) | -- | -0.5 -> -0.6 |
| trail +10/10 | -2.1 -> -2.7 | -35.4 -> -31.5 (avg win 38.4 -> 31.5) | -- | -2.1 -> -2.6 |
**0 of 12 profitable** (all -7 to -16 % after 10 % spread, fit and CHECK, every year). 5-min checking trims the stop overshoot by only ~1 pt (S18 still triggers at ~-25 %,
S25 at ~-32 %: the option jumps past the stop within a single 5-min bar) and cuts losses ~1-4 pt, but tighter checking also cuts winners on trails; net change ~0 (-0.6..+0.2 pt).
**Test 2 (`signals_5min.py`) -- the screener's own indicators on 5-min vs 15-min charts** (first setup per ticker-day-direction, 06:45-10:00 PT, 2024-2026, ~30k signals each):
| variant | timeframe | median time PT | move from open to signal (already > 0.5 % its way) | P1 right / wrong | P1 vs base fit / CHECK | P2 vs base fit / CHECK |
|---|---|---|---|---|---|---|
| all setups | 5m | 07:30 | +1.01 % (58 %) | 22.8 / 22.2 | -1.3 / -1.6 | -1.9 / -0.7 |
| all setups | 15m | 07:30 | +1.14 % (63 %) | 23.2 / 23.1 | -0.6 / -1.5 | -1.1 / -0.7 |
| fresh fire | 5m | 07:30 | +1.39 % (72 %) | 23.7 / 23.6 | -2.4 / -0.6 | -2.9 / -0.6 |
| fresh fire | 15m | 07:30 | +1.61 % (77 %) | 24.9 / 24.0 | +0.4 / -0.4 | -0.1 / 0.0 |
| opp >= 85 | 5m | 07:45 | +1.10 % (63 %) | 26.1 / 25.2 | -1.3 / -1.8 | -1.9 / -1.0 |
| opp >= 85 | 15m | 07:30 | +1.32 % (68 %) | 26.6 / 26.5 | -0.2 / -3.0 | +0.2 / -2.4 |
**0 of 6 pass.** 5-min indicators catch the move only slightly earlier (~0.1-0.2 % less already moved; same clock time) and pick direction no better (all ~coin flip, -1 to -2 pt vs base).
Conclusion: bar size is not the bottleneck -- neither exits nor the indicators improve on 5-min bars.

---

## Pre-registration 2026-11-19 20:00 PT -- 5-min entries / resting stops / +15 % target, variation grid (BEFORE any result; script `grid_5min.py`)
User request: sell before the price runs past the stop, target +15 %, use 5-min bars for entry and exit, run thousands of variations with our indicators.
Trades: the 11,688 historical screener / control entry x profile rows (option prices only exist for these contracts, from the 15-min signal onward).
**Entries (3, on 5-min bars):** E0 = open of the first 5-min option bar at/after the 15-min signal; E1 = wait up to 30 min for a 5-min stock bar with momentum colour in the trade
direction (aqua CALL / red PUT) AND close beyond the HMA-Kahlman ribbon in that direction, enter at the next 5-min option bar open (skip if none); E2 = wait up to 30 min for the
5-min checklist (score_panel logic) to reach >= 5 of 6 in the trade direction, enter next bar (skip if none).
**Exits (~60) with RESTING stops on 5-min bars:** the stop fills when a bar's LOW touches it, at min(bar open, stop level) - 2.5 (a gap through the stop fills at the gap);
same-bar stop and target -> stop first. Targets fill at the target if the high clears target + 2.5. Grid: target {10, 13, 15, 20, 25, none} x stop {10, 15, 18, 20, 25, 30};
trailing (activate +10/15/20 %, trail 10/15/20 % of the peak high, resting) x initial stop {15, 25}; same-day 12:45 PT exit with stop {none, 15, 20} and with T15; time stop as before.
Costs: 5 % spread = raw - 2.5; 10 % = raw - 7.5. Robustness: extra 5-pt slippage on stop fills reported for survivors.
**Filters (5-min indicators at the signal bar, with-side versions):** squeeze dot, momentum colour, ribbon, price vs ribbon, 1H ribbon / price vs 1H ribbon / 1H momentum, fire age,
tight bars, checklist score, opp quintiles, momentum run length, move from open quintiles, plus side, time of day, ATR quintiles, top-5 membership. Singles x every exit x entry;
pairs x the 6 entry/exit combos with the best FIT average per profile (+ E0 T15/S18 as the user's rule).
**Finding rule (as in runs 1-9):** same sign fit (< 2025-12-30) / CHECK; CHECK n >= 100 and >= 30 days; CHECK average after the 10 % spread > 0 and > 0 at 5 %; beats the random
control (same entry + exit, same day AND same side) with day-clustered sign-flip p, BH over ALL variations in this batch < 0.10 (cumulative BH with the earlier 2.6M also reported).

### Result -- 5-min entry/exit variation grid (run 2026-11-19 20:15 PT; `grid_5min.py`)
**54,728 variations** (3 entries x 59 exits x profiles alone 354; x 69 five-min-indicator atoms 23,954; pairs on the 8 FIT-best / user combos 30,420); 31,677 met the CHECK size rule.
Entries with prices: E0 11,688, E1 (5-min momentum + ribbon confirmation) 3,732, E2 (5-min checklist >= 5) 4,077.
**Survivors: none.** Only **4** of 31,677 eligible variations are positive after a 10 % spread in both fit and CHECK (best: A E0 no target / resting S25 & 5-min black dot &
moved <= 1.98 % since open, CHECK +0.4 %, n 109); min BH q = 1.0 (batch and cumulative).
- User's rule **E0, +15 % target, 18 % resting stop:** A ~7 DTE -8.1 % per trade at 5 % spread / -13.1 % at 10 % (win 48.7 %); B -10.9 / -15.9 %. Confirmation entries E1/E2: no better.
- Best exits alone (CHECK, 10 % spread): A ~-7.5 % (tight 10 % resting stop, or trailing +10-15 % with a 15 % stop); B ~-10.6 %. Every exit x entry x profile negative.
- **Resting stops do not 'sell before the stop is passed':** on A T15/S18, 71 % of stop exits happen on a 5-min bar that OPENS below the stop (the option traded through the level
  between bars, often with no trades in between), filled at the open: average -30.3 % incl. 5 % spread; stops filled at the level -23.0 %; all stop exits -28.2 %.
  Targets +12.5 % after costs (50.2 % of trades), average trade -7.6 %.

---

## Pre-registration 2026-11-19 20:45 PT -- VWAP 5-min entries on options + indicator audit (BEFORE any result; scripts `vwap_entry_5min.py`, `indicator_audit.py`)
**A. VWAP entries (real 5-min option bars, the 11,688 screener/control trades, same resting-stop sim as grid_5min).** Session VWAP from 5-min stock bars (typical price x volume).
Entries: E0 immediate (reference); E3 VWAP pullback-hold = within 60 min after the 15-min signal, first 5-min bar whose low touches VWAP (<= VWAP x 1.001; high >= VWAP x 0.999 for
puts) and closes back on the trade side, enter at the next option bar; E4 VWAP side filter = enter immediately only if the stock is on the trade side of VWAP at the signal; E5 VWAP
reclaim = within 30 min, first 5-min close back across VWAP into the trade direction after a close on the wrong side, enter next bar. Exits (8): T15/S18, T13/S25, T20/S18, T10/S10,
trail a10/t15/S15, trail a15/t15/S15, no target/S25, same-day 12:45 PT/S15 (all resting stops). Profiles A, B. Control = control_random trades with the same entry rule.
Primary: E3/E4/E5 x 8 exits x 2 profiles = 48: average after 10 % spread > 0 in fit and CHECK, CHECK n >= 100 / 30 days, beats same-side same-day control (sign-flip), BH over 48 < 0.10.
**B. Indicator audit (stock direction, 49 tickers, 2024-2026, 5-min bars, decision times every 15 min with bar close 06:45-10:00 PT).** Each indicator alone sets the direction:
5m ribbon (lime = CALL), 5m price vs ribbon (above / below; inside = no call), 5m momentum sign, 5m momentum colour (aqua CALL / red PUT; others none), 1H ribbon, 1H price vs ribbon,
1H momentum sign, squeeze-fire direction (fired <= 4 after >= 4 tight, momentum sign), price vs session VWAP, and the full 5m checklist (>= 5 of 6). Scored with frozen P1 / P2
(right-first minus wrong-first, absolute, since the opposite direction is the natural baseline) per indicator; fit / CHECK, day-clustered sign-flip p, BH over 20.

### Result -- VWAP 5-min entries on options + indicator audit (run 2026-11-19 21:05 PT)
**A. VWAP entries (`vwap_entry_5min.py`)** -- trades with an entry: E0 11,688, E3 pullback-hold 6,707, E4 VWAP-side 7,797, E5 reclaim 2,920.
Average after 10 % spread, screener trades, ~7 DTE (A) all dates [E0 / E3 / E4 / E5]: T15/S18 -12.6 / -12.9 / -12.4 / -13.5; T10/S10 -12.2 / -12.1 / -11.9 / -12.1;
trail a10/t15/S15 -8.3 / -7.4 / -8.3 / -6.8; no target/S25 -6.8 / -6.6 / -6.8 / -4.9. B similar (-4.7 to -15.8). **0 of 48 pass**; every combination negative in CHECK
(-7.3 to -16.4 %), and VWAP entries are mostly WORSE than the random control with the same VWAP entry (vs control CHECK -15 to +8 pt). VWAP timing does not help on options.
**B. Indicator audit (`indicator_audit.py`)** -- 453,694 ticker x 15-min decision points, 684 days; each indicator alone sets the direction; P1 right-first minus wrong-first (pt):
5m ribbon +0.5 (fit +0.6 / CHECK +0.1); 5m price vs ribbon 0.0 (+0.2 / -0.5); 5m momentum sign +0.5 (+0.6 / +0.5); 5m momentum colour +0.6 (+0.8 / +0.4); 1H ribbon -0.2 (-0.3 / -0.1);
1H price vs ribbon +0.4 (+0.8 / -0.4); 1H momentum +0.2 (-0.5 / +1.4); fresh squeeze fire x momentum 0.0 (-0.4 / +0.7); **price vs session VWAP +1.0 (+1.2 / +0.4; 2024 / 2025 / 2026
+2.0 / +0.6 / +0.4)**; 5m checklist >= 5 +0.6 (+0.5 / +0.9). **0 of 20 pass (min q 0.63).** Every indicator is within about +/-1.5 pt of a coin flip (right ~20-21 % vs wrong ~20 %).
VWAP is the most consistent but still ~1 pt. No component is clearly informative or clearly harmful; replacing one with VWAP would move direction accuracy by ~1 pt at most.

---

## Pre-registration 2026-11-19 21:20 PT -- 5-min squeeze reader: coil length before the fire vs the drift after it (BEFORE any result; script `squeeze_count_5min.py`)
5-min squeeze dots from tester/core.squeeze_calc (panel5.pkl, 49 tickers, 2024-03..2026-11). A **fire** = the first green dot after a coil (a run of non-green dots).
Coil counts: tight = number of orange + red dots in that run (the screener's definition), plus orange-only count and total run length (incl. black) reported.
Direction = sign of 5-min squeeze momentum at the fire bar (aqua/blue = CALL, red/yellow = PUT). Fires whose bar closes 06:45-12:00 PT. Entry = the fire bar's close.
Buckets of tight: 0, 1-3, 4-6, 7-10, 11-15, 16-25, 26+. Drift = signed stock return after 15 / 30 / 60 / 120 min and at the 13:00 PT close; frozen P1 (+/-1.5 % within 4 h)
and P2 (+/-2 % by next day's close), right-first minus wrong-first. Baseline = all ticker 5-min bars of the same day, same direction-by-momentum-sign, same clock hour.
Primary: buckets 1-3 .. 26+ (6) x P1 / P2 = 12 tests; fit (< 2025-12-30) and CHECK same sign, CHECK n >= 100 / 30 days, day-clustered sign-flip vs baseline, BH over 12 < 0.10.

### Result -- 5-min squeeze reader: coil length before the fire (run 2026-11-19 21:35 PT; `squeeze_count_5min.py`)
47,292 fires (06:45-12:00 PT), baseline 2.07M ticker-bars. P1 right-first minus wrong-first vs baseline (pt), all dates (fit / CHECK); drift after 60 min vs baseline:
| orange + red dots before the fire | fires | right / wrong first | P1 vs base | P2 vs base fit / CHECK | 60-min drift vs base | right way at 60 min |
|---|---|---|---|---|---|---|
| 0 (only black) | 11,198 | 17.0 / 16.2 | -1.3 (-1.8 / -0.3) | -0.9 / -0.4 | -0.03 % | 48.5 % |
| 1-3 | 4,777 | 18.8 / 17.4 | -1.5 (-0.5 / -3.5) | -0.4 / -5.1 | -0.08 % | 47.9 % |
| 4-6 | 4,152 | 18.2 / 16.7 | -1.9 (-1.9 / -2.0) | -0.7 / +3.4 | -0.05 % | 50.0 % |
| 7-10 | 4,581 | 17.3 / 16.1 | -1.9 (-2.5 / -0.3) | -1.9 / -1.0 | -0.04 % | 48.9 % |
| 11-15 | 4,769 | 17.4 / 15.3 | -1.0 (-1.5 / 0.0) | -2.5 / +0.2 | -0.04 % | 48.6 % |
| 16-25 | 6,791 | 15.8 / 14.6 | -1.9 (-1.9 / -2.0) | -2.9 / -0.1 | -0.06 % | 49.4 % |
| 26+ | 11,024 | 16.5 / 15.6 | -2.1 (-2.2 / -1.8) | -2.0 / -3.7 | -0.05 % | 48.7 % |
**0 of 12 pass.** No coil length gives a drift: after any number of red/orange dots, a 5-min fire in the momentum direction does slightly WORSE (1-2 pt) than any bar taken in the
momentum direction at the same hour, and the stock goes the right way 48-50 % of the time at 60 min. Orange-only counts and total run length (incl. black): same picture.

---

## Pre-registration 2026-11-19 21:55 PT -- user rule "IV < HV for every option entry" (BEFORE any result; script `ivhv_5min.py`)
IV = Black-Scholes implied volatility of the entry contract at entry; HV = 20-day realised volatility of the stock (both from the user's `multi_iv_features.csv`).
Rule applied to the 11,688 historical trades (ATM, 5-min bars, entry E0, resting stops as grid_5min): exits T15/S18, T13/S25, T20/S18, T10/S10, trail a10/t15/S15, no target/S25,
same-day/S15. Compare IV < HV vs IV >= HV vs all; control trades filtered the same way. Primary (7 exits x 2 profiles = 14): IV<HV subset average after the 10 % spread > 0 in fit and
CHECK, CHECK n >= 100 / 30 days, beats control (same side, same day) with sign-flip p, BH over 14 < 0.10. The rule is also applied to the pending delta 0.20-0.35 test.
(Note: run 8 already tested IV/RV as one of many filters on 15-min exits -- no edge; this is the user's mandatory version on 5-min exits.)

### Result -- IV < HV rule (run 2026-11-19 22:05 PT; `ivhv_5min.py`)
44.4 % of the historical trades have IV < HV (20-day). Average after the 10 % spread, screener trades, all dates [all / IV<HV / IV>=HV], A ~7 DTE:
T15/S18 -12.6 / -12.0 / -13.1; T13/S25 -13.1 / -12.8 / -13.4; T20/S18 -12.4 / -11.4 / -13.2; T10/S10 -12.2 / -12.2 / -12.1; trail a10/t15/S15 -8.3 / -7.9 / -8.6;
no target/S25 -6.8 / -4.4 / -8.6; same-day/S15 -9.3 / -9.3 / -9.4. B: IV<HV no target/S25 -1.3 (fit +3.8 / CHECK -11.4; 2025 +8.8, 2026 -11.1), others -5 to -14.
**0 of 14 pass.** IV < HV is about 1-2 pt better than IV >= HV on most exits (cheaper options), but every IV<HV combination is negative in CHECK (-7.7 to -16.0 %), and the
random-control trades with IV < HV do as well or better (vs control CHECK -0.6 to -15 pt): the small gain comes from buying cheaper volatility, not from the screener.
Kept as a mandatory filter for the pending delta 0.20-0.35 test, as the user asked.

---

## Pre-registration 2026-11-19 22:30 PT -- CONTEXT test: earnings, macro days, news, market regime (BEFORE any result; script `context_test.py`, run when the data lands)
Data: `research/data/macro_dates.csv` (FOMC decision days 2024-2026 from federalreserve.gov; CPI / jobs release dates from Dec 2025 on from BLS + usinflationcalculator,
earlier ones to come from the user's Colab `screener_results/context/bls_dates.csv`), `context/earnings.csv` (Yahoo earnings dates + EPS surprise), `context/vix_daily.csv`,
`context/news_*.csv.gz` (Alpaca/Benzinga headlines), SPY 5-min bars (bars_5min). All tags are known at the signal time (earnings timing BMO/AMC respected; prior-close VIX).
Context tags per trade / signal:
- Earnings: reaction day (first session after the report), 1-3 sessions before a report, post-earnings drift days +1..+5 after the reaction day split by trade direction WITH vs
  AGAINST the EPS surprise sign; none within +/-5 sessions.
- Macro: FOMC day, CPI day, jobs day, the session before any of them, quiet day (none).
- News: ticker has >= 1 headline between the prior close and the 06:30 PT open; headline count today >= 2x its own 20-day average; no news.
- Regime: VIX prior close terciles (fit-period cut points); VIX change prior day (up > 5 % / down > 5 %); SPY above a rising 20-day average vs below a falling one; SPY trend day
  vs chop at the signal (efficiency ratio of SPY's 5-min closes since the open >= 0.5 vs < 0.3); trade direction WITH vs AGAINST SPY's move since the open.
Metrics per tag: (1) stock direction of the screener's 15-min signals (all non-control entries) and of the 5-min setup signals -- frozen P1 / P2 vs all tickers same direction same day
same hour; (2) real ATM option returns of the 11,688 trades (5-min, entry E0, resting stops) for T15/S18, trail a10/t15/S15, no target/S25, same-day/S15, after 10 % spread, all
trades and with the user's mandatory IV < HV rule, vs control trades with the same tag.
Primary family: every tag x {P1 on 15-min screener signals, avg after 10 % spread for T15/S18 + IV<HV} ; same pass rule (fit and CHECK > 0, CHECK n >= 100 / 30 days, sign-flip p,
BH over the whole family < 0.10). Options flow / dealer gamma: NOT testable historically (no free historical open interest or flow); proxy = entry IV vs the ticker's own
recent IV (IV jump) reported only; real flow / gamma can only be logged forward (Schwab chains include OI and gamma).

## Result 2026-11-19 23:40 PT -- CONTEXT test (earnings, macro, news, regime): 0 of 48 pass
Script `research/scripts/context_test.py`; outputs `research/results/context_direction.csv`, `context_options.csv`. Data: Yahoo earnings (2,120 rows, all 49 tickers), Yahoo VIX,
`research/data/macro_dates.csv` (FOMC 22, CPI 32, jobs 32 -- the Colab BLS fetch was blocked, so the 2024-25 CPI/jobs dates were read from the official BLS schedule pages instead),
Alpaca news only from 2026-04-29 (Alpaca returned 0 rows for 2024-25; news tags are CHECK-only and cannot pass). 3,511 screener 15-min signals, 47,292 5-min squeeze fires, 6,452 real option trades.
- Direction (P1 vs same-day same-hour baseline): no tag moves the screener off the coin flip. Best CHECK p = 0.22 (drift_with). Earnings reaction days are almost never traded (16 signals).
  Macro days have only 1-4 CHECK days each (untestable yet).
- Options T15/S18 + IV<HV (primary): negative in every tag after a 10 % spread (best: jobs -5.3, CPI -6.5, VIX low -11.7). 0 pass.
- Secondary, 5-min squeeze fires: consistently WORSE when trading with SPY's move since the open (-3.2 pts) and when SPY is in a falling 20-day trend (-5.7 pts), in both periods;
  against SPY's move ~0. These are avoid-filters, not edges.
- Lead (NOT primary, NOT a pass): no target / stop 25 + IV<HV + trade AGAINST SPY's move since the open: +2.5 % fit / +7.7 % CHECK per trade after a 10 % spread (n 1,100; CHECK 327 / 55 days),
  but control trades with the same tag did as well (vs control -1.8), p 0.21 -> the edge is the tag, not the screener. Candidate forward hypothesis only.
- Options flow / dealer gamma: not testable historically; IV-jump proxy reported only (high IV jump = worse, -14.3 vs -13.2).

## Pre-registration 2026-11-19 23:55 PT -- MULTI-TIMEFRAME drift grid (user spec; BEFORE any result; script `mtf_drift_grid.py`)
User spec: 2H = direction bias, 1H = move, 15-min = price range (buy at the low end of the range for calls / high end for puts), 5-min = entry trigger; exits decided ONLY by the
option price and the 5-min / 15-min charts; IV < HV mandatory; target +15 %, stop -20 %; spread < 5 % (cost = 5 % round trip, raw - 2.5; 10 % also reported).
Hold rule: at +15 % sell, UNLESS the 5-min trend is still firing -> hold, and sell at the next 5-min bar when it weakens or when the gain falls back to +16 % (resting floor).
Universe: the 11,688 real ATM option trades (screener + control contracts) with IV < HV at the screener decision; entry may be delayed up to 24 five-min bars (2 h, same session) on the SAME
contract (strike / expiry chosen at the decision), filled at the open of the first option bar starting at/after the confirming 5-min bar's close. Indicators from tester/core (HMA-Kahlman ribbon,
TTM squeeze + momentum) on 5-min, 15-min, 1H and 2H bars built from the 5-min SIP bars (closed bars only), plus session VWAP and volume.
Stage 1 (entry grid, user exit T15/S20 + hold rule): 2H bias {none, ribbon, price vs ribbon, mom sign, mom rising, squeeze fired x mom} x 1H move {same 6} x 15-min range {none,
close in the low third of the last 4 bars' range, low half of the last 8} x 5-min trigger {at decision, mom turns aqua/red, squeeze fire, VWAP cross, mom sign + above 5-min ribbon,
volume spike >= 1.5x 20-bar avg} x VWAP filter {none, right side, within 0.5 % of VWAP} x volume filter {none, 15-min volume >= 20-bar avg} = 3,888 rules.
Ablation: each factor level's average effect over all other factors, fit vs CHECK (descriptive).
Stage 2 (exit grid): the 25 stage-1 rules with the best FIT average (CHECK not looked at) + the no-filter rule x T {8,10,12,15,20,25,30} x S {10,15,20,25,30,40} x hold {plain target,
hold while 5-min mom strong (aqua/red) floor T+1, hold while 5-min mom sign floor T+1, hold while 15-min mom strong floor T+1, trail 10 from peak after T} x early exit on a 5-min
momentum flip against the trade {no, yes} = 420 exits per rule.
Metrics: win %, avg win, avg loss, avg per trade after 5 % and 10 % cost, vs control trades (same rule, same day and side). Pass: avg5 fit > 0 and CHECK > 0, CHECK n >= 100 and >= 30 days,
vs control CHECK > 0, BH (all stage-1 + stage-2 variants) on max(p profit, p vs control) < 0.10. Known limits: no historical bid/ask, so "< 5 % spread" is a cost assumption, not a filter.

## Pre-registration 2026-11-20 00:20 PT -- MTF drift grid stage 3 (elimination; BEFORE its result)
Stages 1-2 are done (result logged below after stage 3). Stage 3: every entry rule using AT MOST 2 of the 6 factors (single filters and pairs, incl. the no-filter rule) x the same 420 exits.
Same metrics and pass rule; BH over stages 1 + 2 + 3 together.

---

## Run 2026-11-19 14:30 PT (daily forward run; scripts `top5_fwd_h8.py` (= `top5_fwd.py` + frozen H8 subset), `fwd_tally.py`, `schwab_spreads.py` (new, descriptive))
Clock note: this entry uses the real PT clock (commit ~22:30 UTC). Several earlier 2026-11-19 entry headers (e.g. "23:40 PT", "2026-11-20 00:20 PT") are ahead of their commit times; their order in this file is still correct.

**Top-5 direction, forward (frozen rules; qualifying = after 2026-11-18): 1 day (Nov 19), 5 signals -- too early, no conclusion.** P2 all pending (needs Nov 20 close).
| entry | subset | n | open -> entry (top5 / random) | P1 hit | P1 right / wrong first [Wilson 95 % of right] | random right / wrong |
|---|---|---|---|---|---|---|
| 07:00 PT | all | 5 | +1.0 / -0.6 % | 40 % | 40 / 60 % [12-77] | 20 / 80 % |
| 08:00 PT | all | 5 | +0.5 / -1.1 % | 20 % | 20 / 80 % [4-62] | 40 / 60 % |
| 09:00 PT | all | 5 | -0.6 / -1.5 % | 80 % | 40 / 60 % [12-77] | 0 / 80 % |
| 07-09 PT | H7 (not moved > +0.5 % by 07:00) | 2 | | | 0 / 100 % at all three times | |
| 07-09 PT | H8 1H orange/red (KLAC CALL orange, INTC CALL red) | 2 | | | 0 / 100 % at all three times | |
Nov 19 was a down day after the open (random same-side entries also mostly wrong-first); 3 of 5 picks were calls. One day says nothing.

**H9 / H10 / H11:** registered for days AFTER 2026-11-19 -> 0 qualifying days so far (first possible day Nov 20). H9 will also need a SPY export covering Nov 20+ (newest `index_bars_2026.csv.gz` was written 07:17 PT today).
**H1 / H2 / H4 / H5:** 127 forward rows after 2026-11-18 (1 day), no forward option prices -> not testable.

**Forward tally** (`fwd_tally.py`): 5 forward days (Nov 13-19), 610 rows. `control_random` +0.07 ATR (win 52 %, n 25); every screener variant below it (-0.03 to -0.23 ATR vs control; screener_top5 -0.06 ATR, win 45 %, n 20). Live vs replay: Nov 13 only, 7 matched rows identical.

**Real spreads (cumulative).**
- Schwab Cell-48 logger (`schwab_quotes/`, 1 file): **1 day, 280 quotes, 6 tickers (TXN, MS, BA, NBIS, ORCL, NFLX), logged 09:43-12:xx PT only.** Median / p75 / p90 spread %:
  A ATM 9.6 / 13.4 / 25.1; A ~0.26 delta 11.3 / 24.5 / 35.0; B ATM 6.1 / 10.2 / 13.1; B ~0.26 delta 12.7 / 21.1 / 24.6. Zero-bid 0 %. By slot (all kinds): 09:00-11:00 10.2 % (n 220), 11:00-13:00 7.5 % (n 40);
  no 06:30-09:00 quotes yet. Widest: TXN 16.5 % (OI ~9, volume ~1), MS 15.7 %, BA 12.1 %. quote_age_s is ~0 or slightly negative (clock offset), so quotes look fresh.
- data/quotes (screener entries, Nov 18-19, 47 tickers): entry A 10.4 % / B 10.5 % median (p90 34 / 27 %), +1 h A 9.9 / B 8.1, next day A 8.6 / B 7.6; 06:30-07:30 PT slot widest (A 10.6, B 12.6 %, p90 45 / 29 %).
  Joined to forward entries (n 32 per profile): A 8.2 %, B 8.9 %. Drive tradability logs (4 days): ATM ~6.8 %, delta ~12-13 %.
- Implication: real median spreads sit at ~6-13 %, i.e. at or above the 10 % stress cost, and roughly 2x the 5 % base assumption; ~0.26-delta contracts and the first hour are worst. Still only 1-4 days.

**New data check.** Files modified after the last ledger commit (14:08 PT): `screener_results/delta_5min/` (`delta_targets.csv` 13:13 PT, `delta_contracts.csv`, `optd_YYYY-MM.csv.gz`) -- an export still being written (2024-03..2025-06 so far at 14:25 PT).
Not opened or tested this run: incomplete, purpose undocumented. `context/` files were already used by the context test. The Schwab credential file is still in `screener_results` (never opened).

**Next:** keep the daily tally; Nov 20 adds the first P2 scores and the first H9-H11 day. Look at `delta_5min/` once the export is complete (pre-register before any result).
Files: `research/results/2026-11-19_1430_forward.csv.gz`.
## Result 2026-11-20 00:50 PT -- MTF drift grid (stages 1-3): 0 of 89,500 pass
Script `mtf_drift_grid.py`; results `research/results/mtf_drift_grid_all.csv.gz`, `mtf_ablation.csv`. Universe after IV < HV: 3,464 real option trades (2,899 screener, 690 control). Cost 5 % spread.
Stage-2 selection added n_fit >= 100 to the pre-registered "best FIT average" (to avoid 1-trade rules); CHECK was not used for selection.
- User rule as specified (no filters, T15/S20, hold while the 5-min trend fires, floor +16): win 50.6 %, avg win +18.9 %, avg loss -30.5 %, avg -5.5 % per trade (fit -4.8, CHECK -7.1).
  The -30 % average loss on a -20 % stop is option prices gapping through the stop between 5-min bars.
- Hold rules help vs a plain target (averaged over all exits on the unfiltered set): plain -7.1 / -7.6 (fit / CHECK), hold while 5-min mom sign -3.9 / -4.0, trail 10 from peak after the target -2.5 / -3.8.
  Wider stops help slightly (S40 best); no T/S ratio is positive in both periods on the unfiltered set.
- Ablation: no factor level is better than "none" in both periods by a meaningful margin; fit-vs-CHECK correlation across sizable variants 0.22; 0.6 % of sizable variants positive in both periods.
- Best leads (not passes, q = 1.0): 5-min squeeze fire trigger + 15-min volume >= avg, trail 10 exit: fit +0.1 / CHECK +7.9 (n 101, 35 days), vs control +17, p 0.08; 2H price above ribbon +
  5-min squeeze fire: CHECK +7.6 but control did better (-38 vs control). Forward-test candidates only.

## Pre-registration 2026-11-20 01:20 PT -- LOSS-FOCUS test: shrinking the average loss (BEFORE any result; script `loss_focus.py`)
User focus: bring average losses down. Data: real 5-min option bars for ATM contracts (bars_5min opt5) and the new delta 0.35 / 0.27 / 0.20 contracts (`screener_results/delta_5min`,
same expiry as ATM, strike nearest the Black-Scholes target). IV < HV mandatory. Screener and control_random entries, entry E0 (first option bar at/after the signal), cost 5 % spread (10 % reported).
1) Loss anatomy (descriptive): share of losing trades and of total loss by exit reason; stop fills beyond the stop level; losses taken at the first bar of a new session (overnight gaps) vs intraday.
2) Loss-control grid, target +15 % (plain, and trail 10 after +15 %) x contract {ATM, d35, d27, d20} x loss rule:
   option stop {10, 15, 20, 25, 30, 40, none}; stock stop (5-min close against entry by 0.5 / 0.75 / 1.0 / 1.5 %, exit next bar open, with a 40 % option catastrophe stop);
   VWAP stop (5-min close on the wrong side of session VWAP); momentum stop (5-min momentum sign flips against); failure-to-move (option not >= +5 % after 6 / 12 / 24 bars -> exit);
   no losing overnight (a trade below entry at 12:45 PT on day 0 is closed); flat at 12:45 PT day 0; break-even stop after +8 %; and S20 + failure-to-move 12; stock 1.0 % + failure-to-move 12.
Metrics: win %, avg win, avg LOSS, avg per trade, vs control. Pass (for a recommendation): avg per trade fit > 0 and CHECK > 0 at 5 % spread, CHECK n >= 100 / 30 days,
vs control > 0, BH q < 0.10 over the whole grid. Secondary (reported, the user's goal): change in avg loss AND in avg per trade vs the S20 baseline, fit and CHECK --
a rule that cuts the avg loss but lowers the avg per trade is reported as NOT an improvement.

## Result 2026-11-20 01:50 PT -- LOSS-FOCUS test: avg loss can be halved, but 0 of 168 make money
Script `loss_focus.py` (+ `loss_focus_robust.py`); results `research/results/loss_grid.csv`, `loss_anatomy.csv`, `loss_gaps.csv`. IV < HV, 2,899 screener trades per contract type, cost 5 % spread.
Anatomy (ATM, T15/S20): 47 % of trades hit the stop and those carry 99.8 % of all losses; the average stop fill is -31.7 % (vs -25 % expected incl. cost) = ~7 pts slippage.
29 % of stop-outs happen on the first bar of a new session (overnight gap), averaging -39.8 % vs -28.4 % intraday. OTM contracts are worse: avg stop fill -32.9 / -34.0 / -35.1 % (delta 0.35 / 0.27 / 0.20),
overnight -42 / -44 / -47 %.
Loss rules (ATM, plain T15; baseline avg loss -31.5, avg -8.3): VWAP stop -14.9 / -5.9; momentum flip -14.5 / -6.6; stock stop 0.5 % -19.0 / -7.0; flat 12:45 PT day 0 -22.2 / -5.7;
S10 -20.5 / -7.6. 50 variants cut the avg loss AND raise the avg per trade in both periods, but every one stays negative; win rate falls with the loss (VWAP stop: 33.5 % win).
With the trail-10 exit, cutting losses LOWERS the average (it cuts the runners).
Apparent lead, rejected: delta 0.27 / 0.20 + trail 10 + no stop: +5.2 fit / +12.3 CHECK, but p 0.08-0.16 (q 1.0), median trade +4 %, and the mean is negative (-2.1 %) once the top 1 % of trades
are removed (one trade +10,695 %). Lottery tail, not an edge. 0 pass.

## Pre-registration 2026-11-19 19:05 PT (container clock) -- EARLY STOP-LIMIT exits at the mid (user rule; BEFORE any result; script `stoplimit_mid.py`)
User rule: when the option touches an early level (e.g. -12 %), submit a SELL LIMIT at that level at the mid (never cross to the bid/ask), assuming the next 5-min bar may gap past -20 %;
only 5 %-spread opportunities; entries also at the mid. Data: real 5-min ATM option bars (`bars_5min/opt5_*`, Alpaca trade prints; bar prices are treated as the mid), the historical
screener and control_random entries (`cell37_scenario_trades`), entry E0 = open of the first option bar at/after the signal. Target: +15 % sell limit at the mid (fills when a bar's high
is above it). Time stop as `grid_5min` (A day 2 12:45 PT, B day 7 12:45 PT).
Stop-limit: trigger when a bar's low <= entry x (1 - T); a sell limit at the trigger level. Fill models: OPT = fills at the trigger on the touching bar if that bar opened above the
trigger (price traded through the level), otherwise on any bar (incl. the touching bar) whose high >= the limit; CONS = fills only on a LATER bar whose high >= the limit (fill at
max(open, limit)). If unfilled, fallback: F20 = market sell at the bid when the low touches -20 % (fill min(open, -20 % level) minus half the spread); F30 = same at -30 %;
C1 = cancel after 1 unfilled bar and sell at the next bar's open at the bid; NONE = hold to target / time stop.
Grid: T {8, 10, 12, 15} x fallback {F20, F30, C1, NONE} x fill {OPT, CONS} x profile {A, B} = 64 primary variants. References (not counted): resting market stop S20 and S12 at the bid.
Costs: M5 = entry and limit exits at the mid, market fills pay half of a 5 % spread (2.5 pt); M10 = same with a 10 % spread (5 pt); X5 = entry pays the ask too (+2.5 pt, reported).
Note: there is no historical bid/ask, so "only 5 %-spread trades" cannot be filtered; it is a cost assumption. Mid fills on trade prints are optimistic (queue, no print at the mid).
Pass: avg per trade > 0 in fit (< 2025-12-30) AND CHECK under M5 and M10; CHECK n >= 100 and >= 30 days; beats control_random (same rule, same day and side) with a
day-clustered sign-flip p, BH over the 64 < 0.10. Also reported: win %, avg win, avg loss, share of stop-limits that never fill, avg loss of those, year by year.

### Result -- early stop-limit at the mid (run 2026-11-19 19:20 PT container clock; `stoplimit_mid.py`)
7,812 ATM trades with 5-min option paths (6,452 screener, 1,632 control); CHECK n ~1,070-1,100 per profile, > 30 days. Entry and limit exits at the mid; market fills pay half the spread.
| rule (screener, all dates, M5) | A ~7 DTE: win % / avg win / avg loss / avg (fit; CHECK) | B ~21 DTE: avg (fit; CHECK) | limit filled (of triggers), A | unfilled, A avg |
|---|---|---|---|---|
| ref: resting market stop S20 | 55.2 / +14.9 / -27.4 / **-4.1** (-3.7; -4.7) | -6.2 (-5.7; -7.1) | -- | -- |
| ref: resting market stop S12 | 44.4 / +15.0 / -19.0 / -4.0 (-3.6; -4.7) | -5.6 | -- | -- |
| stop-limit T12, fallback market at -20 (F20), OPT | 46.0 / +14.9 / -17.9 / **-2.9** (-2.5; -3.6) | -4.8 | 64 % | -30.0 |
| stop-limit T12 F20, CONS | 46.7 / +14.7 / -18.7 / -3.1 (-2.7; -3.9) | -4.9 | 53 % | -28.8 |
| stop-limit T12, no fallback | 48.1 / +14.9 / -18.8 / -2.6 (-1.9; -3.9) | -3.5 | 85 % | -62.8 |
| best of 64: T8 no fallback OPT | 43.5 / +15.0 / -15.0 / -1.9 (-1.5; -2.9) | -3.5 | 86 % | -60.3 |
**Verdict: 0 of 64 pass; all 64 are negative in fit and CHECK even with mid fills (M5); min BH q = 1.0.** At a 10 % spread (M10) and with the entry paying the ask (X5) everything is worse
(T12 F20 A CHECK -4.1 / -6.1). Early stop-limits do cut the average loss (-27 -> -18 % at T12) and add ~1-1.5 pt per trade vs a resting -20 % market stop, but the win rate falls
(55 -> 46 %) because many trades that dip 12 % later reach +15 %. 36-47 % of A triggers (CONS, F20) never fill at the limit -- the price keeps falling -- and those end at ~-29 % (F20),
~-40 % (F30) or ~-62 % with no fallback. The control_random trades improve the same way (vs control negative for most rules), so the gain is exit mechanics, not an edge.
Every year negative. Mid fills on trade prints are optimistic; real fills would be worse.

### Top-5 split of the stop-limit test + dip-and-recover count (2026-11-19 container clock; exploratory, same `stoplimit_mid.py` sim, M5 costs)
Profile A, top 5 (n 830): resting market S20 -3.6 % (fit -3.7 / CHECK -3.5); stop-limit T12 + market at -20 % -2.2 (-2.1 / -2.5); T12 no fallback -1.8 (-1.9 / -1.6).
All screener -4.1 / -2.9 / -2.6; control_random -4.7 / -3.7 / -2.0. Profile B top 5: -7.2 / -5.9 / -3.7. Top 5 is ~0.5-1 pt better than all screener, not different from control in kind; all negative.
Dip and recover (A): 54 % of top-5 trades touch -12 % before +15 %; of those, 50 % still reach +15 % later in the hold and 88 % touch -20 % at some point (all screener 55 / 48 / 88 %; control 57 / 47 / 88 %).

---

## Run 2026-11-20 14:26 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py` (new, forward-only, frozen V2 / GV-A / GV-B rules copied from `vwap_fib.py` / `gap_vwap.py`), `fwd_tally.py`, `schwab_spreads.py`)

**Top-5 direction, forward (frozen rules; qualifying = after 2026-11-18): 2 days (Nov 19-20), 10 signals -- too early, no conclusion.** P2: Nov 19 scored (5), Nov 20 pending.
| entry | subset | n | open -> entry (top5 / random) | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P2 right / wrong (n) | random P2 right / wrong |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 10 | +1.1 / -0.6 % | 40 / 40 % [17-69] | 40 / 40 % | 40 / 60 % (5) | 20 / 80 % |
| 08:00 PT | all | 10 | +1.5 / -0.1 % | 30 / 60 % [11-60] | 50 / 30 % | 40 / 60 % (5) | 20 / 80 % |
| 09:00 PT | all | 10 | +0.8 / +0.1 % | 40 / 50 % [17-69] | 50 / 40 % | 60 / 40 % (5) | 20 / 80 % |
| 07-09 PT | H7 (not moved > +0.5 % by 07:00) | 4 | -1.0 to -2.1 % | 25 / 50 % at each time | | 0-50 / 50-100 % (2) | |
| 07-09 PT | H8 1H orange/red (Nov 20: MRNA CALL red) | 3 | | 0 / 100 % at each time | | 0 / 100 % (2) | |
Lateness again: the picks had already moved +1.1 % their way by 07:00 PT (random -0.6 %). Nov 20 picks: ANET PUT, ACN CALL, MCD CALL, COIN PUT, MRNA CALL.

**H10 (V2, all tickers; needs >= 100 triggers, 30 days):** day 1 (Nov 20): 2 triggers (IBM CALL 09:00 PT bar close, NOW CALL 08:00 PT); P1 2 of 2 right-first (base 42.5 / 42.5 %); P2 pending. Too early, no conclusion.
**H11 (GV-A / GV-B; needs >= 60 triggers, 30 days):** 0 scorable -- the M1 condition needs SPY's Nov 20 opening gap, and no SPY export covers Nov 20. Candidates on the stock side
(gap >= 0.5 ATR + trigger): 0 V2, 4 VT (VT P1 0 right / 3 wrong of 4). Pending SPY.
**H9 (SPY against the gap; >= 60 days):** waiting for a fresh SPY export (newest `premarket/index_bars_2026.csv.gz` was written 2026-11-19 07:17 PT, last bar Nov 19 06:30 PT). 0 qualifying days.
**H1 / H2 / H4 / H5:** 251 forward rows after 2026-11-18 (2 days), no forward option prices -> not testable.

**Forward tally** (`fwd_tally.py`): 6 forward days (Nov 13-20), 734 rows. `control_random` +0.13 ATR (win 60 %, n 30); every screener variant except `dot_fire_after_black` (n 7) is below it
(-0.08 to -0.24 ATR vs control; screener_top5 -0.02 ATR, win 48 %, n 25). Live vs replay: Nov 13 only, 7 matched rows identical.

**Real spreads (cumulative).**
- Schwab Cell-48 logger (`schwab_quotes/`): **still 1 file (Nov 19) -- no Nov 20 file was written** (nothing in `screener_results` modified after 2026-11-19 14:32 PT). Unchanged: 280 quotes, 6 tickers,
  09:43-12:xx PT; median / p75 / p90: A ATM 9.6 / 13.4 / 25.1, A ~0.26 delta 11.3 / 24.5 / 35.0, B ATM 6.1 / 10.2 / 13.1, B ~0.26 delta 12.7 / 21.1 / 24.6; zero-bid 0 %; no 06:30-09:00 PT quotes.
- data/quotes (screener entries, Nov 18-20, 3 days, 984 quotes, 49 tickers): entry median A 10.7 % / B 11.5 % (p90 34 / 29 %); +1 h A 9.8 / B 8.0; next day A 10.8 / B 9.6. By PT slot (A / B):
  06:30-07:30 11.2 / 13.9 (p90 40 / 30); 07:30-09:00 10.4 / 9.0; 09:00-11:00 9.5 / 7.9; 11:00-13:00 10.7 / 10.5 (n 16). Zero-bid 0 %. Widest tickers (median): KLAC 31.5, TJX 30.3, MRK 29.2, GILD 28.0, ABBV 25.7 %.
  Joined to forward entries: A 9.6 % (n 46), B 11.1 % (n 48). Nov 20 alone: A 11.1 / B 10.6 %. Drive tradability logs (4 days, not updated): ATM ~6.8 %, delta 12-13 %.
- Implication: medians ~10-11 % at the screener's entries, i.e. at the 10 % stress cost and ~2x the 5 % base; the first hour and ~0.26-delta contracts are worst. Still only 1-3 days.

**New data check.** No file in `screener_results` (incl. subfolders) modified after 2026-11-19 14:32 PT; the `delta_5min/` export completed then and was already used by the loss-focus test.
No new test registered or run. The Schwab credential file is still in `screener_results` (never opened).

**Next:** keep the daily tally (Nov 23 scores Nov 20's P2). H9 / H11 need a SPY export covering Nov 20+; the Schwab logger produced no Nov 20 file -- spread stats stay at 1 day until it runs again.
Files: `research/results/2026-11-20_1426_forward.csv.gz`; `python -I h10_h11_fwd.py <main data dir> <index_bars dir> <out.csv>`.

## Pre-registration 2026-11-23 (PT) -- STOCK-LEVEL STOPS: ATR-based and support/resistance (user request; BEFORE any result; script `atr_stops.py`)
Goal (user): reduce the average loss. Stop decided on the UNDERLYING stock, not the option %. Exit = sell the option at the open of the first option 5-min bar starting at/after the close
of the 5-min stock bar that triggers. Same universe as `loss_focus.py`: IV < HV, screener + control_random entries, entry E0, contracts ATM and delta 0.35, cost 5 % spread (10 % reported).
Stop levels (call: below entry; put: mirrored above), each in two trigger modes: TOUCH (5-min low/high reaches the level) and CLOSE (5-min close beyond the level):
- ATR (daily ATR14 from prior days, known before the session): entry -/+ k x ATR, k {0.25, 0.5, 0.75, 1.0, 1.5}.
- Chandelier (trailing): best price since entry -/+ k x daily ATR, k {0.5, 1.0}.
- Intraday ATR (5-min ATR14 at entry): entry -/+ m x ATR5, m {2, 3, 4}.
- Support / resistance: session low (high) so far at entry - 0.1 ATR buffer; opening-range (first 30 min) low (high) - 0.1 ATR (only after 07:00 PT, else session low); prior-day low (high);
  1-hour swing low (low of the last 12 five-min bars) - 0.1 ATR; 2-hour swing low (last 24 bars) - 0.1 ATR.
References: option stop S20 (baseline), VWAP stop (from loss_focus).
Grid: (17 stock stops x 2 modes + 2 references) x catastrophe option stop {none, S40} x overnight {hold, no losing overnight} x target {T15, T15 + trail 10} x contract {ATM, d35}.
Metrics and pass rule as loss_focus (avg per trade fit and CHECK > 0, n >= 100 / 30 days, vs control > 0, BH q < 0.10); headline = change in avg loss AND in avg per trade vs the S20
baseline, both periods (`improves`). Also reported: stop distance in % of stock price and how often the stop is hit.

## Result 2026-11-23 (PT) -- STOCK-LEVEL STOPS (ATR / support): 0 of 512 pass; nothing beats the VWAP stop on losses
Script `atr_stops.py`; results `research/results/atr_stops.csv`. ATM, T15, no catastrophe stop, hold overnight (baseline S20: win 52.8 %, avg loss -31.5 %, avg -8.3 %).
- Daily-ATR stops: 0.25 ATR (median 1.1 % of the stock) avg loss -23.0 / avg -6.9 (improves both periods); 0.5 ATR -36.8 / -8.3; 1.0 ATR -54.4 / -8.9; 1.5 ATR -61.2 / -9.0.
  Wider than ~0.3 ATR is WORSE than the -20 % option stop: on a ~7 DTE ATM option a 0.5-1 ATR stock move against already costs 35-55 % of the premium.
- 5-min ATR x2 (1.1 %): -22.3 / -7.1; chandelier 0.5 ATR -29.3 / -7.2; session / opening-range low (2.0 %) -34.7 / -8.2; prior-day low (3.4 %) -48.9 / -8.5; 1h swing low -32.8 / -7.8.
- Reference VWAP stop -14.9 / -5.9 is still the best loss cutter. No losing overnight lowers the avg loss further on every stop (mean -37.5 -> -25.2).
- With the trail-10 target, wide ATR stops (1-1.5 ATR) give +2.5-4.4 % in fit but -2 to -4 % in CHECK and lose to control (-10). 159 variants improve loss and avg in both periods; all negative. Min q 1.0.

## Pre-registration 2026-11-23 (PT) -- CHECKLIST v2 (user edit of the direction checklist; BEFORE any result; script `checklist_v2.py`)
User edit of `score_panel`: (1) remove "1H ribbon colour"; (2) 1H price vs ribbon: CALL if price is AT or ABOVE the ribbon (pxv_1h above or inside), PUT if AT or BELOW (below or inside);
(3) 1H momentum: PUT point if 1H squeeze momentum is positive and falling (blue bars), CALL point if negative and rising (yellow bars). Checks 4-6 unchanged (15m ribbon, 15m momentum
aqua/red, fresh squeeze). v2 has 5 checks. Variants: OLD (6 checks, >= 5, as live), V2 >= 4 of 5 (primary), V2 = 5 of 5 (primary), and one-change-at-a-time ablations: remove (1) only (>= 4 of 5),
replace (2) only (>= 5 of 6), replace (3) only (>= 5 of 6). Setup = threshold met and more points than the other side.
Panels rebuilt from the 5-min SIP bars (15m and 1H via tester/core, closed bars only, full history), gap filter gap_atr <= 1.0 as live.
Selections: TOP5 = the dashboard rule at the 07:00 PT bar (setups, then checklist, then opp with checklist/ncheck, max 2 per sector from data/sectors.csv); ALL = first setup bar per ticker / day / side
between 07:00 and 10:00 PT. Scoring: frozen P1 (+/-1.5 % within 4 h, same session, right-first vs wrong-first) and P2 (+/-2 % through the next close), vs all tickers same direction same day same hour.
Primary family: {V2 >= 4, V2 = 5} x {TOP5, ALL} x {P1, P2} = 8; pass = edge vs baseline > 0 fit and CHECK, CHECK n >= 100 / 30 days, day-clustered sign-flip p, BH < 0.10.
Stock direction only; option returns for new picks need a new Colab export (contracts not yet downloaded).

### Amendment 2026-11-23 (PT) to the CHECKLIST v2 pre-registration -- locked by the user BEFORE any result
Step 6 (fresh squeeze, no direction) now reads the 5-MIN squeeze: orange/red 5-min dots now, or fired within 4 five-min bars after >= 4 orange/red dots. V2 = steps 2n, 3n, 4, 5 + 5-min step 6.
Primary unchanged: {V2 >= 4 of 5, V2 = 5 of 5} x {TOP5, ALL} x {P1, P2} = 8 tests, BH over the 8. Reported ablations (not in the family): V2 with the 5-min squeeze on 1-hour counts
(fired <= 12, tight >= 12), V2 with the 15-min squeeze, each single change alone (remove step 1; new step 2; new step 3; step 6 on 5-min), and OLD (live). opp ranking keeps the 15-min squeeze timing.

## Result 2026-11-23 (PT) -- CHECKLIST v2: 0 of 8 pass; the top-5 direction improves but is not proven
Script `checklist_v2.py`; results `research/results/checklist_v2.csv`. 2024-03 to 2026-11, 682 days (CHECK 225 days). Edge = right-first minus wrong-first (points) vs all tickers same side / day / hour.
- TOP5 at 07:00 PT, P1 (+/-1.5 % in 4 h): OLD (live) right 27.5 % / wrong 28.0 %, edge -0.3 (fit +1.0, CHECK -3.0). V2 >= 4 of 5: right 28.3 / wrong 25.9, edge +2.7 (fit +3.0, CHECK +2.0,
  p 0.21, q 0.55); positive in 2024 / 2025 / 2026 (+1.1 / +4.5 / +2.1). V2 = 5 of 5: +2.7 (fit +3.1, CHECK +2.1, p 0.38).
- TOP5, P2 (+/-2 % through the next close): OLD +3.4; V2 >= 4 +3.8 (fit +3.6, CHECK +4.3, p 0.06, q 0.42); V2 = 5 +5.1.
- ALL setups 07:00-10:00 PT: every variant within +/-1.6 points (no edge). The improvement exists only for the ranked top 5.
- Ablations (not in the family): the new step 3 (fading 1H momentum) carries most of it (TOP5 P1 +2.3, both periods > 0); remove step 1 alone and new step 2 alone are worse in CHECK (-4.1 / -5.3);
  step 6 on 5-min alone ~0. V2 with the 5-min squeeze on 1-hour counts: TOP5 P1 +3.3 (CHECK +4.7, p 0.04), P2 +4.9 (CHECK +6.3, p 0.02) -- post-hoc ablation, not a pass.
- Verdict: no pass (min q 0.42). V2 top 5 is the first direction rule positive in fit, CHECK and every year, but the edge is ~2-4 points and not significant. Candidate for a forward test.

## Pre-registration 2026-11-23 (PT) -- CHECKLIST v3: step 3 on 5-min bars (user; BEFORE any result; script `checklist_v2.py`, v3 variants)
User change to v2: step 3 reads the 5-MIN squeeze momentum instead of 1H: CALL point if 5-min momentum is negative and rising (yellow), PUT point if positive and falling (blue).
All else as v2 (steps 2n, 4, 5; step 6 on the 5-min squeeze). Primary family: {V3 >= 4 of 5, V3 = 5 of 5} x {TOP5, ALL} x {P1, P2} = 4 x 2 = 8, BH over the 8; same pass rule.
References (reported, not in the family): OLD (live), V2 >= 4 of 5. Caution logged: the fit / CHECK history has now been seen in many tests; a pass here would still need the forward test.
**WITHDRAWN (same day, before any result):** the user meant step 4, not step 3. The step-3 v3 run was stopped while building panels; no results were produced or looked at.

## Pre-registration 2026-11-23 (PT) -- CHECKLIST v3 (corrected): step 4 on 5-min bars (user; BEFORE any result; script `checklist_v2.py`, mode v3)
User change to v2: step 4 (ribbon colour) reads the 5-MIN HMA-Kahlman ribbon instead of 15-min: CALL point if the 5-min ribbon is lime, PUT point if red.
All else as v2 (step 2n = 1H price at/above or at/below the ribbon; step 3n = 1H momentum fading: yellow for CALL, blue for PUT; step 5 = 15-min momentum aqua / red; step 6 = 5-min squeeze).
Primary family: {V3 >= 4 of 5, V3 = 5 of 5} x {TOP5, ALL} x {P1, P2} = 8, BH over the 8; same pass rule. References (not in the family): OLD (live), V2 >= 4 of 5.
Caution: the fit / CHECK history has been seen in many tests; a pass would still need the forward test.

### Result -- CHECKLIST v3 (step 4 on 5-min ribbon): 0 of 8 pass; worse than v2
TOP5 P1: V3 >= 4 edge +1.3 (fit +2.9, CHECK -2.0, p 0.76); V3 = 5: +1.9 (fit +3.1, CHECK -0.6). TOP5 P2: V3 >= 4 +1.8 (CHECK -0.5); V3 = 5 +4.1 (CHECK +1.5). ALL setups: -0.9 to +0.7.
v2 (15-min ribbon) stays better: TOP5 P1 CHECK +2.0, P2 CHECK +4.3. Min q 0.93. The 5-min ribbon adds noise; keep step 4 on 15-min.

## Pre-registration 2026-11-23 (PT) -- STEP WEIGHTS on checklist v2 (user: "which step has more weight"; BEFORE any result; script `checklist_v2.py`, mode w)
Base = v2 (steps 2n, 3n, 4 = 15-min ribbon, 5, 6 = 5-min squeeze). Weighted variants: one step at a time counts DOUBLE (max 6 points), setup = >= 5 points and more than the other side;
the top-5 ranking uses the weighted score. Primary family: double step {2, 3, 4, 5, 6} x TOP5 x {P1, P2} = 10, BH over the 10; same pass rule.
Reported (not in the family): the same on ALL setups; leave-one-out (v2 without step i, >= 3 of 4); and for the v2 top-5 picks with 4 of 5, the P1 / P2 edge by WHICH step was missing.
Reference: v2 >= 4 of 5. Caution: the history has been seen in many tests; any pass still needs the forward test.

### Result -- STEP WEIGHTS on v2: 0 of 10 pass (min q 0.57); step 3 is the step that matters
TOP5 P1 edge (all / fit / CHECK): v2 +2.7 / +3.0 / +2.0. Double step 3 +3.2 / +3.8 / +2.1 (P2 +4.6); double 2 +2.8 / +3.4 / +1.5; double 4 +2.2 / +2.8 / +1.2; double 5 +2.5 / +3.0 / +1.4;
double 6 +1.4 / +1.1 / +2.0. Leave-one-out (>= 3 of 4): without step 3 -0.7 (fit -1.4, CHECK +0.7); without 5 +0.9; without 2 +2.1; without 4 +2.5; without 6 +2.9 (P2 CHECK +1.4).
v2 top-5 picks with 4 of 5, P1 edge by missing step: step 3 missing (n 799) -1.9; step 6 missing (685) +6.0; step 5 missing (161) +7.6; step 4 missing (113) +7.6; step 2 (30) n too small; 5 of 5 (1,541) +2.7.
Reading: the edge comes from step 3 (1H momentum fading); step 5 adds a little; steps 2, 4, 6 add ~nothing to direction. Doubling step 3 is the best weighting but its CHECK gain over v2 is ~0.

## Pre-registration 2026-11-23 (PT) -- FORWARD H13 / H14: the user's checklist v2, live (script `checklist_v2_fwd.py`; frozen; qualifying days 2026-11-24 onward)
Source: the repo's live 15-min bars (origin/main data/bars), scored by the daily research run. Top 5 at the 07:00 PT bar (setups, then score, then opp, max 2 per sector, gap <= 1 ATR).
- H13: v2 >= 4 of 5 (step 2 = 1H price at/above or at/below the ribbon; step 3 = 1H momentum fading, yellow CALL / blue PUT; step 4 = 15-min ribbon; step 5 = 15-min momentum aqua / red;
  step 6 = squeeze on the 15-MIN chart, because data/bars has no 5-min bars; history: TOP5 P1 +2.7, CHECK +3.4).
- H14: same with step 3 counted double, setup >= 5 of 6.
- H13b: the exact v2 (5-min squeeze) whenever a fresh 5-min stock export exists in Drive (`bars_5min/stock5_*`), reported only.
Scoring: frozen P1 (+/-1.5 % within 16 fifteen-min bars, same session) and P2 (+/-2 % through the next close) vs all tickers same side / day / hour, with Wilson intervals.
Decision rule: no conclusion before 60 forward days. At 60 days: H13 / H14 confirmed only if P1 edge > 0 with a day-clustered sign-flip p < 0.025 (Bonferroni for 2) AND P2 edge > 0; then (and only then)
an option-price test on the forward picks. Sanity run on 2026-10-01 to 11-20 (live bars; NOT forward evidence -- these days are inside the historical CHECK period already seen):
H13 37 days, P1 right 33.5 % / wrong 25.9 %, edge +8.0; H14 +10.2.
**Amendment (2026-11-23 08:06 PT, user request):** H13 / H14 qualifying days start 2026-11-23 (today). Rules were frozen at 08:04 PT; today's 07:00 PT picks' outcomes (P1 window to 11:00 PT,
P2 to the next close) were unknown and no 2026-11-23 bars had been stored or seen, so today is out-of-sample. Nothing else changes.

## Pre-registration 2026-11-23 (PT) -- OPTION-PRICE test of the checklist v2 top-5 picks (BEFORE any option data; scripts `v2_option_targets.py`, `colab_v2pick_export.py`, analysis `checklist_v2_options.py`)
Picks (historical TOP5 at 07:00 PT, 2024-03 .. 2026-11): v2 >= 4 of 5 (5-min step 6; 3,329 picks), v2 step 3 x2 (3,104), OLD live checklist (3,119, reference); 6,001 unique picks x profile
{A ~7 DTE, B ~21 DTE} x contract {ATM, delta 0.35 (strike from 20-day realized vol)} = 24,004 contract rows (`v2_targets.csv`), exported by the user's Colab to `screener_results/v2_picks_5min/`.
Entry: first 5-min option bar at/after 07:00 PT (E0). IV < HV mandatory (IV backed out of the entry price with Black-Scholes, r = 4.5 %; HV = 20-day realized vol known before the day).
Exits (fixed list, no new tuning): plain T15/S20 (user rule), T15 + hold while 5-min trend fires floor +16 (user rule), VWAP stop, momentum-flip stop, stock stop 1 %, no losing overnight,
flat 12:45 PT day 0, trail 10 after +15 with no stop, and VWAP stop + no losing overnight. Costs 5 % and 10 % spread.
Comparison: v2 picks vs OLD picks on the same days (paired by day), and vs the random-control option trades already in hand.
Pass (per rule x exit x profile x contract, BH over the whole set): avg per trade > 0 at BOTH 5 % and 10 % spread in fit (< 2025-12-30) AND CHECK, CHECK n >= 100 / 30 days,
beats OLD picks on the same days (day-clustered sign-flip), q < 0.10. Also reported: win %, avg win, avg loss, year by year. A pass here still needs the H13 / H14 forward confirmation.
**Amendment (2026-11-23 PT, user request, BEFORE any option data):** add stock-based ATR stops to the v2 option-test exit list (method as `atr_stops.py`: level on the underlying,
exit at the next option bar's open after the 5-min stock bar touches it): entry -/+ k x daily ATR14 (from prior days) for k {0.25, 0.5, 1.0}, and 2 x 5-min ATR14; each with the
T15 target, with no option stop and with a 40 % catastrophe stop, and each also combined with no losing overnight. Same pass rule and BH family.
**Amendment 2 (2026-11-23 PT, user request, BEFORE any option data):** the daily-ATR stops in the v2 option test use the 10-DAY ATR (mean true range of the 10 prior sessions) instead of 14;
multiples unchanged {0.25, 0.5, 1.0} x ATR10 plus 2 x 5-min ATR14. ATR14 versions reported only. Reference (descriptive): ATR10 on 2026-11-19 = median 5.3 % of price across the 49 tickers
(history median 3.2 %), so 0.25 / 0.5 / 1.0 x ATR10 = median 1.3 / 2.7 / 5.3 % today.

## Pre-registration 2026-11-23 (PT) -- CHECKLIST v4: step 4 = session VWAP (user; BEFORE any result; script `checklist_v2.py`, mode v4)
User change to v2: step 4 (15-min ribbon colour) is replaced by price vs session VWAP: CALL point if the 15-min close is above the session VWAP (typical price x volume from 09:30 ET,
5-min SIP bars through the same bar end), PUT point if below. All else as v2 (step 2n, step 3n = 1H momentum fading, step 5 = 15-min momentum aqua / red, step 6 = 5-min squeeze).
Primary family: {v4 >= 4 of 5, v4 = 5 of 5} x {TOP5, ALL} x {P1, P2} = 8, BH over the 8; same pass rule. Reported (not in the family): OLD, v2 >= 4 of 5, v4 with step 3 doubled (>= 5 of 6).
H13 / H14 stay frozen; if v4 clearly beats v2 in fit AND CHECK it becomes a separate forward hypothesis (H15), it does not replace v2.

### Result -- CHECKLIST v4 (step 4 = session VWAP): 0 of 8 pass (min q 0.96); worse than v2
TOP5 P1 edge (all / fit / CHECK): v4 >= 4 +1.6 / +2.2 / +0.5; v4 = 5 +1.3 / +2.5 / -1.1; v4 step 3 x2 +2.3 / +2.7 / +1.5. v2 reference +2.7 / +3.0 / +2.0.
TOP5 P2: v4 >= 4 +2.0 (CHECK +1.0); v4 = 5 +4.9 (CHECK +1.0); v2 +3.8 (CHECK +4.3). ALL setups ~0 for every variant. VWAP adds no direction information beyond steps 3 and 5. No H15.

## Pre-registration 2026-11-23 (PT) -- CHECKLIST v5 / v6: step 4 = relative strength vs SPY / not yet extended (user; BEFORE any result; script `checklist_v2.py`, mode v56)
Two replacements for v2's step 4 (everything else as v2):
- v5 relative strength: CALL point if the stock's move since the open (15-min close / day's first open - 1) is above SPY's move since its open at the same bar end; PUT point if below.
- v6 not yet extended: CALL point if the stock's move since the open is < +0.5 x daily ATR% (it has not already run up); PUT point if > -0.5 x ATR% (not already run down).
  Both can be true at once (direction-neutral when the stock is near its open).
Primary family: {v5, v6} x {>= 4 of 5, = 5 of 5} x {TOP5, ALL} x {P1, P2} = 16, BH over the 16; same pass rule. Reference: v2 >= 4 of 5, OLD.
A clear winner over v2 in fit AND CHECK becomes a separate forward hypothesis (H15); v2 / H13 / H14 stay frozen.

### Result -- CHECKLIST v5 (relative strength) / v6 (not extended): 0 of 16 pass (min q 0.74); both worse than v2
TOP5 P1 edge (all / fit / CHECK): v5 >= 4 +0.4 / +1.4 / -1.6; v5 = 5 +0.4 / +0.6 / 0.0; v6 >= 4 +1.5 / +1.3 / +1.9; v6 = 5 +2.4 / +3.3 / +0.8. v2 +2.7 / +3.0 / +2.0.
TOP5 P2: v5 +1.3 / +3.0; v6 +3.2 / +4.0; v2 +3.8. ALL setups ~0. Step-4 replacements (5-min ribbon, VWAP, relative strength, not extended) all lose to the 15-min ribbon; no H15. Step 4 stays as in v2.

## Result 2026-11-23 (PT) -- OPTION-PRICE test of the checklist v2 picks: 0 of 200 pass (min q 1.0)
Script `checklist_v2_options.py`; results `research/results/checklist_v2_options.csv`. 21,922 of 24,004 contracts found; 20,783 with 5-min paths; IV < HV kept 45.8 %.
Profile A ATM (~7 DTE), v2 picks, 5 % spread (all / fit / CHECK), vs OLD-checklist picks on the same days in CHECK:
- T15/S20 (user): win 48.6 %, avg win +12.5, avg loss -30.4, avg -9.5 (-10.4 / -7.9), vs OLD +1.5.  Hold while 5-min fires, floor +16: -6.9 (-7.8 / -5.2), vs OLD +2.8.
- VWAP stop -7.1 (CHECK -5.4); momentum flip -7.2; no losing overnight -9.2; flat 12:45 PT -7.2; VWAP + no losing overnight -7.0; trail10 no stop -7.6.
- ATR10 stock stops: 0.25x -7.3 (CHECK -5.6, avg loss -26.1, vs OLD +3.6); 0.5x -9.9; 1.0x -11.9 (avg loss -57.7); 5-min ATR x2 -7.2 (CHECK -5.4). Wider ATR = bigger losses.
- At 10 % spread every A variant is about -12 to -17 %.
v2 beats the OLD picks in CHECK on most exits (A: +1 to +3.6 points per trade) -- the direction edge shows up in option P&L, but it is ~2-3 points against ~8-10 points of cost + decay.
v2 is not better than OLD in the fit period (OLD had a strong 2024). Profile B delta 0.35 looks positive in fit (+14 %) only because of 2024 (+55 %, a few huge winners) and is -9 % in CHECK: rejected.
Verdict: no option rule is profitable for v2 picks; H13 / H14 forward tracking continues on stock direction only.

## Pre-registration 2026-11-23 (PT) -- SMARTER VWAP STOPS: keep the loss cut, avoid shake-outs (user; BEFORE any result; script `vwap_smart.py`)
Data: the checklist v2 option export (v2 / v2 step 3 x2 picks primary; OLD picks reference), IV < HV, entry E0, profiles A / B, contracts ATM / d35, 5 % and 10 % spread.
Stops act at the open of the option bar after the 5-min stock bar that triggers them; every rule keeps a -40 % option catastrophe stop.
- R0 base: one 5-min close on the wrong side of session VWAP (reference = the VWAP stop already tested).
- R1 confirm: 2 consecutive 5-min closes on the wrong side.  R3 reclaim grace: 3 consecutive (= one extra bar to reclaim after R1's second bar; on 5-min closes "one bar to reclaim" is R1).
- R2 buffer: close beyond VWAP by > 0.1 x daily ATR10.  R4 band: close beyond VWAP -/+ 1 volume-weighted std (session).  R5 grace: R0 ignored in the first 15 min after entry.
- R6 15-min momentum filter: R0 ignored while the 15-min squeeze momentum still has the trade's sign (aqua/blue for CALL, red/yellow for PUT).
- R7 volume filter: R0 ignored when the breaking bar's volume < its 20-bar average.  R8 structure filter: R0 ignored while price is still above the session opening-range (first 30 min) low (CALL; mirrored for PUT).
Targets: plain T15, and T15 + hold while the 5-min trend fires with a +16 floor (user rule) -> 9 rules x 2 targets.
Analysis per rule: win %, avg win, avg loss, loss percentiles, avg per trade (fit / CHECK / per year / 10 % spread), vs R0 and vs the OLD picks; and SHAKE-OUTS: of the trades R0 stops out,
the share whose option later reaches +15 % before the time stop; per rule: R0 stop-outs it keeps, how many of those end as winners vs worse than the R0 exit.
Pass: avg per trade > 0 at 5 % and 10 % in fit and CHECK, CHECK n >= 100 / 30 days, beats OLD picks same days, BH q < 0.10 over the primary family (v2 / v2 x2 x 9 rules x 2 targets x 4 = 144).
Descriptive improvement flag: avg loss within 3 points of R0 AND avg per trade above R0 in both fit and CHECK.

## Result 2026-11-23 (PT) -- SMARTER VWAP STOPS: 0 of 144 pass; no filter beats the plain VWAP stop; VWAP stop + hold-while-firing is the best exit so far (still negative)
Script `vwap_smart.py`; results `research/results/vwap_smart.csv`. v2 picks, profile A ATM, IV < HV (n 1,263), 5 % spread, -40 % catastrophe stop on all:
- Shake-outs are real: 54.9 % of the trades the base VWAP stop exits later touch +15 % before the time stop. But no rule can tell them apart: of the R0 stop-outs each rule keeps,
  only 12-38 % end as winners and 59-70 % end WORSE than the R0 exit (avg change per kept trade -0.6 to -3.5 points). The comebacks usually first fall further.
- Plain T15: R0 -7.1 (avg loss -17.2, win 34.9); R1 2 closes -7.4 (-19.0); R3 3 closes -7.6; R5 15-min grace -7.5; R7 low volume -7.9; R4 band -8.4; R2 buffer -8.5; R6 15m momentum -8.8;
  R8 opening range -9.2 (avg loss -33.1). Every filter raises the win rate and the avg loss and lowers the average.
- With hold-while-5m-fires: R0 -5.5 (fit -6.4 / CHECK -3.9; win 33.3 %, avg win +17.6, avg loss -17.0; vs OLD +1.7) = best A ATM exit in any test so far; filters again worse (-5.7 to -6.9).
- At 10 % spread R0 + hold = -10.5. B delta 0.35 again positive only through 2024 (CHECK -6.8). 0 pass, 0 'improves' flags, min q 1.0.

## Pre-registration 2026-11-23 (PT) -- WIN-RATE grid with the VWAP stop kept, incl. debit spreads (user: win rate ~60 % while keeping VWAP; BEFORE any result; script `winrate_vwap.py`)
Data: checklist v2 option export (v2 / v2 step 3 x2 primary, OLD reference), IV < HV (on the ATM leg), entry at the 07:00 PT signal unless stated, VWAP stop (one 5-min close on the
wrong side of session VWAP) + -40 % catastrophe stop always on.
Grid: target {T5, T8, T10, T12, T15, T15 + hold while 5-min fires (floor +16), PARTIAL = half at +8 / half T15 + hold} x break-even stop after +5 {off, on}
x entry {at signal; only if price is already >= 0.1 x ATR10 on the right side of VWAP; only if 0-0.5 x ATR10 on the right side (not extended);
delayed: first 5-min bar within 2 h, same session, where price is 0-0.1 x ATR10 on the right side of VWAP (pullback entry)}
x structure {single ATM option; DEBIT SPREAD = long ATM / short delta 0.35, same expiry} x profile {A, B}.
Debit-spread prices = ATM leg - 0.35 leg on common 5-min timestamps (last price carried forward; spread high/low = max/min of its open/close), costs = BOTH legs pay the spread:
5 % per leg -> round trip 5 % x (ATM + 0.35 premium) / net debit (10 % per leg reported), computed per trade.
Metrics: win %, avg win, avg loss, avg per trade (fit / CHECK / years), at 5 % and 10 %. Pass as before (avg > 0 at 5 % AND 10 %, fit AND CHECK, n >= 100 / 30 days, beats OLD same days,
BH q < 0.10 over the 896 primary variants). Also flagged: win >= 60 % AND avg > 0 in both periods.

## Result 2026-11-23 (PT) -- WIN-RATE grid with the VWAP stop: 0 of 448 pass; no variant reaches 60 % (max 54.6 %); debit spreads much worse
Script `winrate_vwap.py`; results `research/results/winrate_vwap.csv`. v2 picks, A ATM single option, entry at signal, 5 % spread (win % / avg win / avg loss / avg; CHECK avg):
T5 47.1 / +2.8 / -17.1 / -7.7 (CHECK -6.0); T8 42.0 / +5.6 / -17.1 / -7.6; T10 40.4 / +7.4 / -7.2; T12 38.2 / +9.1 / -7.1; T15 34.9 / +11.6 / -7.1; T15 + hold 33.3 / +17.6 / -17.0 / -5.5 (CHECK -3.9);
PARTIAL half +8 / half hold 35.0 / +11.1 / -16.1 / -6.5. Highest win rate anywhere: 54.6 % (T5, cushion entry, avg -9.0). Lower targets raise the win rate only slowly because the VWAP stop
exits ~2/3 of trades before they reach even +5 %; the needed win rate rises faster (T5 needs ~77 %). Break-even stop after +5 lowers the win rate (27.5 -> 24.5 % avg over the grid).
Entries: cushion / not-extended / pullback change little (pullback: lowest avg loss -20.5 % over the grid but fewer trades).
Debit spreads (long ATM / short 0.35): round-trip cost = 17-21 % of the net debit at 5 % per leg; win 5-30 %, avg -21 % (A) / -25 % (B). Spread highs/lows are approximated from opens/closes
(understates intrabar touches), but the cost alone rules them out at these spreads.

## Pre-registration 2026-11-23 (PT) -- NEW ENTRIES against lateness (user; BEFORE any result; script `checklist_v2.py`, mode entries)
Stock-direction test (frozen P1 / P2 vs all tickers same side / day / hour), 2024-03 .. 2026-11, v2 checklist = steps 2n, 3n, 4, 5 + 5-min step 6, gap <= 1 ATR, max 2 per sector, top 5 per day:
- E1 early scan: v2 top 5 at the 06:45 PT bar (first 15-min bar).
- E2 overnight scan: v2 top 5 on the previous session's last 15-min bar; entry at today's first 5-min bar close (06:35 PT).
- E3 coiled and quiet: v2 setups at 07:00 PT with |move since the open| < 0.25 x ATR% and the 15-min squeeze orange / red now (not fired); top 5 by score / opp.
- E4 not moved: v2 setups at 07:00 PT with |move since the open| < 0.5 x ATR%; top 5.
- E5 earnings drift: tickers 1-5 sessions after an earnings reaction day (Yahoo, BMO / AMC respected); CALL if EPS beat, PUT if miss; entry 07:00 PT; all such tickers (no cap).
- E5b: E5 where the v2 score in that direction is >= 3 of 5.
- E6 sector relative strength: at 07:00 PT, stock move since the open minus its sector's average (other tickers; SPY if the sector has < 3 tickers); top 5 by |RS| among those with
  v2 >= 3 of 5 in the RS direction; CALL for leaders, PUT for laggards.
Primary family: 7 rules x {P1, P2} = 14, BH < 0.10; same pass rule (edge > 0 fit and CHECK, CHECK n >= 100 / 30 days). Reported: lateness = move since the open in the trade direction at entry;
v2 07:00 top 5 as reference. A pass needs an option-price export before any use.

### Result -- NEW ENTRIES against lateness: 0 of 14 pass (min q 0.49); none beats the v2 07:00 top 5
P1 edge (all / fit / CHECK) [median lateness = move since the open in the trade direction, %]: REF v2 07:00 +2.7 / +3.0 / +2.0 [0.61]; E1 06:45 scan +0.7 / +1.5 / -0.7 [0.52];
E2 overnight scan +0.4 / +0.9 / -0.6 [0]; E3 coiled and quiet +1.1 / +0.9 / +1.5 [0.12]; E4 not moved +1.7 / +1.9 / +1.3 [0.45]; E5 earnings drift -1.1 / -0.8 / -1.8;
E5b drift + v2 >= 3 0.0 / -0.2 / +0.5; E6 sector RS +1.1 / +0.1 / +3.3 [2.11] (P2 CHECK +4.5, p 0.06, but fit ~0).
Reading: entering earlier or before the stock moves removes the lateness but also the edge; the v2 edge seems to need the first 30 minutes of price action. Earnings drift has no edge here.
E6 is CHECK-only (fit ~0) -- not a pass. User note logged: future option exports to use slightly OTM contracts with delta >= 0.2 (0.30-0.45 band) next to ATM.

## Registration 2026-11-23 (PT) -- PAPER TRADES with real Schwab quotes (forward, descriptive; Colab `colab_paper_trader.py`, output `screener_results/paper/`)
The user's Colab records (no orders) the full strategy each trading day: v2 top 5 at 07:00 PT (exact v2, 5-min step 6; logic verified to reproduce the research picks for 2026-11-12),
contracts ATM and delta ~0.30 (0.20-0.35), first Friday >= 4 days out; entry only if spread <= 8 % and IV < HV20, paper fill = mid + 1/4 spread; exits every 5 min at the BID:
VWAP stop, -40 % catastrophe, +15 % -> hold while the 5-min momentum is strong, sell on fade or at +16 %, time stop day 2 12:45 PT; quotes of open contracts logged every 5 min.
Purpose: real-cost P&L and real spreads. Descriptive only (no pass rule) until >= 60 trading days; it never feeds back into H13 / H14 or any rule. Days without the Colab running are missing, not zero.

## Run 2026-11-23 14:30 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`)

**Top-5 direction, forward (frozen; qualifying = after 2026-11-18): 3 days (Nov 19, 20, 23), 15 signals -- too early, no conclusion.** P2: Nov 19-20 scored (10), Nov 23 pending.
| entry | subset | n | open -> entry (top5 / random) | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P2 right / wrong (n) | random P2 right / wrong |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 15 | +1.2 / -0.5 % | 26.7 / 40.0 % [11-52] | 26.7 / 40.0 % | 40 / 60 % (10) | 50 / 40 % |
| 08:00 PT | all | 15 | +1.5 / -0.3 % | 20.0 / 46.7 % [7-45] | 40.0 / 20.0 % | 40 / 50 % (10) | 40 / 40 % |
| 09:00 PT | all | 15 | +0.9 / -0.2 % | 26.7 / 40.0 % [11-52] | 40.0 / 26.7 % | 50 / 40 % (10) | 30 / 40 % |
| 07:00 PT | H7 (not moved > +0.5 %) | 6 | -0.8 % | 16.7 / 50.0 % [3-56] | 25.0 / 41.7 % | 25 / 75 % (4) | |
| 07:00 PT | H8 (1H orange/red) | 5 | +1.2 % | 0 / 60 % [0-43] | 14.3 / 28.6 % | 0 / 100 % (3) | |
Nov 23 alone (OLD live top 5, all PUTs: TJX, CRWD, XOM, NKE, NFLX): 07:00 PT 0 right / 2 wrong first of 5. Lateness persists (+1.2 % their way by 07:00 PT vs random -0.5 %).

**H13 / H14 (checklist v2 forward; qualifying from 2026-11-23): 1 forward day -- too early, no conclusion (decision at 60 days).**
H13 (>= 4 of 5): 4 picks (CRWD PUT, TJX PUT, MRK CALL, XOM PUT); P1 right 0 % [0-49] / wrong 25 % (CRWD), edge vs baseline -29.6 pt (p n/a, 1 day); P2 pending.
H14 (step 3 x2, >= 5 of 6): 1 pick (MRK CALL), P1 neither side hit; P2 pending. Same day OLD live top 5: 0 right / 2 wrong first of 5. H13b not run (no 5-min stock export newer than 2026-11-19).

**H10 (V2, all tickers; >= 100 triggers / 30 days):** 5 triggers, 2 days; P1 60 / 20 % [23-88] vs base 32 / 32 %; P2 2 scored (1 / 1). Too early, no conclusion.
**H11:** 0 scorable (needs SPY gap; no SPY export after Nov 19). Candidates on the stock side: 2 V2, 42 VT (VT P1 45 / 17 %), pending SPY.
**H9:** waiting for a fresh SPY export (newest `premarket/index_bars_2026.csv.gz` still ends Nov 19 06:30 PT). 0 qualifying days. The new `morning/` snapshot has a SPY quote but no 15-min path -> not the registered data, not used.
**H1 / H2 / H4 / H5:** 360 forward rows after 2026-11-18 (3 days), no forward option prices -> not testable.

**Forward tally** (`fwd_tally.py`): 7 forward days (Nov 13-23), 843 rows. `control_random` +0.08 ATR (win 51 %, n 35); every variant except `dot_fire_after_black` (n 8) is below it;
screener_top5 -0.02 ATR (win 47 %, n 30, -0.10 vs control).

**Real spreads (cumulative).**
- Schwab Cell-48 logger (`schwab_quotes/`): still only the Nov 19 file (no Nov 20 or Nov 23 file). Unchanged: 280 quotes, 6 tickers, 1 day; median / p75 / p90: A ATM 9.6 / 13.4 / 25.1,
  A ~0.26 delta 11.3 / 24.5 / 35.0, B ATM 6.1 / 10.2 / 13.1, B ~0.26 delta 12.7 / 21.1 / 24.6; zero-bid 0 %.
- data/quotes (screener entries, Nov 18-23, 4 days, 1,228 quotes, 49 tickers): entry median A 11.1 % / B 11.6 % (p75 20 / 20.5, p90 37 / 30); +1 h A 10.0 / B 8.1; next day A 10.7 / B 9.9.
  By PT slot (A / B median): 06:30-07:30 11.4 / 14.2 (p90 47 / 35); 07:30-09:00 10.6 / 9.2; 09:00-11:00 9.0 / 7.9; 11:00-13:00 11.7 / 11.0 (n 17). Zero-bid 0 %.
  Widest tickers (median): TJX 36.5, KLAC 36.2, MRK 35.9, GILD 28.0, ABBV 27.3, BKNG 23.0 %. Joined to forward entries: A 10.2 % (n 62), B 11.6 % (n 64). Nov 23 alone: A 11.4 / B 11.0 %.
  Share <= 5 %: A 18 %, B 14 %. Drive tradability logs (4 days, not updated since Nov 19): ATM ~6.8 %, delta 12-13 %.
- Implication: medians stay ~10-12 % at the screener's entries = at the 10 % stress cost, ~2x the 5 % base; the first hour and ~0.26-delta contracts are worst. Still only 4 days.

**New data check.** New since the last run: `v2_picks_5min/` (optv2_*, v2_targets/contracts; already used by today's option-price test, 0 of 200), `morning/morning_2026-11-23.*`
(one Schwab stock/index quote snapshot written 14:05 PT, no option quotes, no history), notebooks. No new bars, SPY, 5-min stock, Schwab option-quote or paper-trade files. No new test registered or run.
The Schwab credential file in `screener_results` was not opened.

**Next:** keep the daily tally (Nov 24 scores Nov 23's P2 and H13/H14 day 2). H9 / H11 still need a SPY export covering Nov 20+; the Schwab logger and the paper trader have not written files yet.
Files: `research/results/2026-11-23_1430_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`.
## Descriptive 2026-11-23 (PT) -- THETA / overnight anatomy of the v2 + VWAP exit (script `theta_overnight.py`, results `research/results/theta_overnight.csv`; not a new test)
v2 picks, IV < HV, ATM, 5 % spread. Profile A (~7 DTE), VWAP stop + hold: 88.5 % of trades close on day 0 (avg -5.2 %), 8.6 % on day 1 (-5.1), 2.9 % on day 2 at the time stop (-15.4).
Held overnight: 102 of 1,263 (8 %). Up at the day-0 close (n 23): +10.1 % marked at the close -> +8.0 % final; down at the close (n 79): -6.9 % -> -16.0 % final.
Overnight option change when the stock moved < 0.25 % overnight (decay + IV): A median -11 % per night (n 18, noisy), B (~21 DTE) median -2.2 % (n 36).
Flat by 12:45 PT day 0: A -5.5 -> -5.0 (CHECK -3.9 -> -3.5); B -6.1 -> -4.7. (Without the VWAP stop, earlier loss_focus: T15 flat day 0 -5.7 vs -8.3 held.)
**Amendment (2026-11-23 PT, user request, before the first paper-trade day):** the paper trader closes every open position at 12:45 PT the SAME day (no overnight holds; the
theta / overnight anatomy above showed same-day exits better on 7-DTE). A position left open by a Colab disconnect is sold at the next run's first check and labelled as such.

## Pre-registration 2026-11-23 (PT) -- GAP FILTER level for the v2 top 5 (user: "move the ATR level to 2?"; BEFORE any result; `checklist_v2.py` mode gap)
v2 >= 4 of 5, TOP5 at 07:00 PT; the only change is the per-ticker opening-gap skip: gap <= 1.0 ATR (current) vs <= 1.5, <= 2.0, <= 3.0, no filter. Primary: {1.5, 2.0, 3.0, none} x {P1, P2} = 8,
BH < 0.10; pass = edge vs baseline > 0 fit and CHECK, n >= 100 / 30 days, AND better than the 1.0 filter in both periods. Also reported: share of days with < 5 picks; results on
SPY-gap days (|SPY open vs prior close| >= 1 %). History only; the live screener / H13 / H14 keep 1.0.

### Result -- GAP FILTER level: 0 of 8 pass (min q 0.38); the level barely matters
TOP5 P1 edge (all / fit / CHECK): 1.0 (current) +2.7 / +3.0 / +2.0; 1.5 +2.7 / +3.0 / +2.0; 2.0 +2.7 / +3.0 / +2.1; 3.0 +2.7 / +3.1 / +1.9; none +2.7 / +3.1 / +1.9. P2 +3.7 to +3.8.
Only ~12 of ~3,340 picks change between 1.0 and no filter: big-gap days (like 2026-11-23) are rare in the history, so the history cannot tell which level is better on them. No change recommended.

## Pre-registration 2026-11-23 (PT) -- SIT OUT SPY-GAP DAYS (user; BEFORE any option result; script `spy_gap_skip.py`)
Rule known at the 06:30 PT open: skip the whole day when |SPY open / prior close - 1| >= 1.0 % (primary); 0.75 % and 1.5 % reported. Strategy: v2 top 5 at 07:00 PT, ATM ~7 DTE (profile A)
and delta 0.35, IV < HV, VWAP stop + hold while the 5-min trend fires (-40 % catastrophe). Costs = the user's model: entry at mid + 1/4 spread, exits at the bid except +15 % target fills
at the limit; spreads 5 / 6.5 / 8 % (10 % market both ways as stress). Compare all days vs gap days skipped (and the gap days alone), fit / CHECK, per year.
Pass for adopting the skip: avg per trade on the kept days > all-days avg in fit AND CHECK, and the gap-day trades' avg < 0 in both, at the 8 % spread. (Stock-direction evidence that
prompted it -- v2 TOP5 on the 61 SPY-gap days: right 28 % / wrong 36 % -- was already seen, so this option test is the deciding one.)

### Result -- SIT OUT SPY-GAP DAYS: adoption rule met for the ~7-DTE ATM setup (still negative overall)
v2 + VWAP/hold, user cost model, 8 % spread, profile A ATM: all days -6.2 % per trade (fit -7.1 / CHECK -4.7); gap days skipped (>= 1 %) -5.8 (-6.7 / -4.1); the gap days alone
(96 trades, 49 days) -12.1 (-12.8 / -11.0; 2024 -23.7, 2025 -8.6, 2026 -11.0), win 24 % vs 32.6 %. Same at 5 % / 6.5 % / 10 %. Delta 0.35: kept -6.3 vs all -6.5 (fit tie, CHECK -6.4 vs -6.8);
~21 DTE (B): gap days are NOT worse (-4.9 vs -6.9) -> rule does not apply there. 0.75 % threshold similar (kept CHECK -3.5), 1.5 % catches too few days.
Pre-registered adoption criteria met for A ATM (kept > all in fit and CHECK, gap-day avg < 0 in both). Small sample (96 gap-day trades); improvement ~0.4-0.6 pt per trade, not
significance-tested. Applied to the paper trader (no entries when SPY opens >= 1 % from its prior close; picks still logged with the reason) before its first live day.
H13 / H14 unchanged (they score every day); the forward report can split gap vs non-gap days descriptively.

## Descriptive 2026-11-24 (PT) -- WIN RATE vs AVERAGE vs MONTHLY NET for the main exits (script `monthly_sweetspot.py`, results `research/results/monthly_sweetspot*.csv`)
v2 picks, IV < HV, user cost model (entry mid + 1/4 spread, exits at the bid, +15 % target at the limit), 6.5 % spread; months = 33 (2024-03 .. 2026-11); monthly = sum of trade returns.
Highest win rate: A ATM 1.0 x ATR10 stock stop 65.2 % (avg win +15.9, avg loss -57.6, avg -9.7, 4 / 33 months positive). Highest average: B d35 trail 10, no stop +16.6 % per trade
(fit +26.7, CHECK -2.9, -5.5 without the top 1 % of trades; one month +20,836 from a few lottery trades). Best balance: paper-trader rules (A ATM VWAP + hold + flat 12:45 + skip SPY-gap days)
win 33.9 %, +18.5 / -16.1, avg -4.4 (CHECK -2.6), 6 / 33 months positive; 0.25 x ATR10 + hold: 45.4 %, +20.0 / -25.4, -4.8, 4 / 33. No exit is positive month after month.
Break-even needs win % > |avg loss| / (avg win + |avg loss|): ~46 % at +18.5 / -16.1.

## Registration 2026-11-24 (PT) -- PAPER TEST BENCH: 6 rule sets on the same live picks and quotes (user: "constant testing"; frozen before its first live day)
The Colab paper trader now follows every taken contract (v2 top 5 at 07:00 PT, ATM + delta ~0.30, spread <= 8 %, IV < HV20, entry mid + 1/4 spread) under 6 rule sets at once,
exits at the real bid (targets at the limit):
P0 main = VWAP stop + hold while the 5-min trend fires (floor +16) + sell by 12:45 PT same day + skip SPY-gap days (>= 1 %), -40 % catastrophe.
P1 = P0 trading SPY-gap days too. P2 = P0 with a fixed +15 % target (no hold). P3 = P0 with a 0.25 x ATR10 stock stop instead of VWAP. P4 = P0 holding overnight (time stop day 2 12:45).
P5 = the original rule (+15 % target / -20 % option stop / day-2 time stop, trades gap days).
Each P1-P5 changes ONE parameter vs P0, on identical entries, so differences are paired by trade. Decision only at >= 60 trading days with real trades: for each P1-P5 vs P0,
mean paired difference per trade (day-clustered sign-flip), BH over the 5 comparisons, q < 0.10; plus P0's own average after real costs. Until then descriptive only.
New rule sets (from the weekly improvement agent or the user) may be ADDED later with their own start date; existing ones are never changed.
**Addition (2026-11-24 PT, user request, before the first paper-trade day):** P6 "late scan" = a SEPARATE entry stream: at each 15-min bar close from 07:15 to 09:30 PT the v2 checklist is
re-run and up to 2 NEW top setups (tickers not already picked that day) are paper-entered with the same contract, spread <= 8 %, IV < HV, SPY-gap-day and P0 exit rules.
Not paired with P0-P5 (different trades); evaluated at >= 60 trading days on its own average / monthly net after real costs, and vs P0 per day. History context: all v2 setups
07:00-10:00 PT had no direction edge (TOP5 07:00 +2.7 vs ALL -0.4), so P6 is expected to be weaker; it is tracked because late movers are not covered by P0.

## Pre-registration 2026-11-24 (PT) -- DAILY LOSS LIMIT on the P0 strategy (user; BEFORE any result; script `daily_loss_limit.py`)
Strategy P0: v2 top 5 at 07:00 PT, IV < HV, VWAP stop + hold while the 5-min trend fires + sell by 12:45 PT + skip SPY-gap days (>= 1 %), -40 % catastrophe; contracts ATM (primary)
and delta 0.35, ~7 DTE. User cost model (entry mid + 1/4 spread, exits at the bid, +15 % target at the limit), 6.5 % and 8 % spread. Equal premium per trade.
Limit: every 5 minutes, day P&L = realized + open positions marked at the bid, as % of the day's total premium; when it reaches -L %, all open positions are sold at that mark
(no further entries exist in P0). L in {20, 30, 40} %; reference = no limit.
Adoption (descriptive, not a profitability pass): average per trade AND monthly net better than no limit in fit AND CHECK at 8 %, worst day and worst month not worse. Also reported: days
the limit triggers, what those trades would have done without it (recoveries vs further losses).

### Result -- DAILY LOSS LIMIT: tiny help at -20 %, nothing at -30 / -40 % (the VWAP stop already does the work)
P0, ~7 DTE, 8 % spread, ATM (1,167 trades): no limit -5.6 % per trade (fit -6.44 / CHECK -3.945), worst month -558, worst day -56 %; -20 % limit: -5.4 (fit -6.17 / CHECK -3.940),
worst month -536, worst day -56 (unchanged), triggered on 34 of ~525 days; the 45 trades it closed were at -18.7 % on average vs -23.3 % without the limit (33 % of them would have
recovered). -30 %: 6 days, ~no change; -40 %: never triggers. Delta 0.35: -20 % improves fit (-5.85 -> -5.70) and the worst month (-732 -> -683), CHECK unchanged (-6.34).
Adoption criteria technically met for ATM -20 % (CHECK better by 0.005 pt only) -- effectively neutral on profit, a modest cut of the worst months. 3 / 33 months positive either way.
**Addition (2026-11-24 PT, user request, before the first paper-trade day):** P7 = P0 + a daily loss limit: every 5 minutes, today's P7 contracts (closed at their result, open ones
marked at the bid, equal weight) are averaged; at -20 % all open P7 contracts are sold at the bid. Same entries as P0 (paired); evaluated like P1-P5 vs P0 at >= 60 trading days.

## Run 2026-11-24 14:26 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`)

**Top-5 direction, forward (frozen; qualifying = after 2026-11-18): 4 days (Nov 19, 20, 23, 24), 20 signals -- too early, no conclusion.** P2: 15 scored, Nov 24 pending.
| entry | subset | n | open -> entry (top5 / random) | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P2 right / wrong (n) | random P2 right / wrong |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 20 | +1.8 / -0.9 % | 25.0 / 35.0 % [11-47] | 20.0 / 50.0 % | 33 / 60 % (15) | 33 / 40 % |
| 08:00 PT | all | 20 | +1.9 / -1.5 % | 25.0 / 35.0 % [11-47] | 40.0 / 20.0 % | 27 / 60 % (15) | 40 / 33 % |
| 09:00 PT | all | 20 | +1.6 / -1.4 % | 25.0 / 30.0 % [11-47] | 45.0 / 20.0 % | 33 / 53 % (15) | 33 / 33 % |
| 07:00 PT | H7 (not moved > +0.5 %) | 7 | -0.7 % | 14.3 / 42.9 % [3-51] | 17.6 / 52.9 % | 17 / 67 % (6) | 33 / 50 % |
| 07:00 PT | H8 (1H orange/red) | 7 | +2.3 % | 0 / 42.9 % [0-35] | 14.3 / 28.6 % | 0 / 80 % (5) | 14 / 43 % |
Nov 24 alone (OLD live top 5, all CALLs: CRM, ADBE, MCD, MRNA, BA): 07:00 PT 1 right / 1 wrong first of 5 (random same-side 0 / 4). Lateness persists (+1.8 % their way by 07:00 PT vs random -0.9 %).

**H13 / H14 (checklist v2 forward; qualifying from 2026-11-23): 2 forward days -- too early, no conclusion (decision at 60 days).**
H13 (>= 4 of 5): 9 picks; P1 right 33.3 % [12-65] / wrong 22.2 %, edge vs baseline +14.9 pt (p n/a, 2 days); P2 edge +18.1 (n 4, Nov 24 pending).
Nov 24 H13 picks: NKE CALL (right), MRNA CALL (wrong), ANET PUT (right), ACN CALL, BA CALL (right) = 3 right / 1 wrong of 5.
H14 (step 3 x2, >= 5 of 6): 5 picks; P1 right 20 % [4-62] / wrong 40 %, edge -4.3 pt; P2 n 1. Nov 24: NKE right, BKNG and MS wrong, NFLX neither.
Same 2 days OLD live top 5: 1 right / 3 wrong first of 10. H13b not run (no 5-min stock export newer than 2026-11-19).

**H10 (V2, all tickers; >= 100 triggers / 30 days):** 7 triggers, 3 days; P1 42.9 / 14.3 % [16-75] vs base 30.3 / 30.3 %; P2 5 scored (80 / 20 %). Too early, no conclusion.
**H11:** 0 scorable (no SPY export after Nov 19). Stock-side candidates pending SPY: 3 V2, 51 VT (VT P1 41 / 28 %).
**H9:** waiting for a fresh SPY export (newest `premarket/index_bars_*` still ends Nov 19). 0 qualifying days.
**H1 / H2 / H4 / H5:** 486 forward rows after 2026-11-18 (4 days), no forward option prices -> not testable.

**Forward tally** (`fwd_tally.py`): 8 forward days (Nov 13-24), 969 rows. `control_random` +0.03 ATR (win 45 %, n 40); screener_top5 -0.02 ATR (win 46 %, n 35, -0.05 vs control);
only `dot_fire_after_hot` (+0.003) and `dot_fire_after_black` (n 9) are above control. Live vs replay: 1 overlap day, matched rows identical.

**Real spreads (cumulative).**
- Schwab Cell-48 logger (`schwab_quotes/`): Nov 19 + Nov 24 files = 2 days, 3,120 quotes, 10 tickers (Nov 24: ADBE, BA, DIS, QCOM, VRT from 06:30 PT on). Median / p75 / p90:
  A ATM 8.8 / 12.5 / 18.2, A ~0.26 delta 12.6 / 16.4 / 22.0, B ATM 6.1 / 9.3 / 12.8, B ~0.26 delta 9.7 / 12.7 / 18.6. Zero-bid 0 %. Share <= 5 %: A ATM 4 %, B ATM 30 %, delta < 1 %.
  By PT slot (all kinds, median / p90): 06:30-07:30 14.2 / 31.8 (Nov 24 only); 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Widest: TXN 16.5, MS 15.7, DIS 15.4 %.
- data/quotes (screener entries, Nov 18-24, 5 days, ~1,570 quotes, 49 tickers): entry median A 10.7 % / B 10.0 % (p75 18.9 / 18.4, p90 36 / 29); +1 h A 8.8 / B 7.4; next day A 11.4 / B 10.7.
  By PT slot (A / B median): 06:30-07:30 11.8 / 12.6 (p90 46 / 33); 07:30-09:00 10.5 / 8.6; 09:00-11:00 8.6 / 7.2; 11:00-13:00 10.7 / 10.5 (n 18). Zero-bid 0 %.
  Widest tickers (median): TJX 34.5, KLAC 33.4, MRK 31.2, BKNG 27.0, ABBV 26.5, GILD 25.5 %. Joined to forward entries: A 9.8 % (n 86), B 10.0 % (n 88).
  Drive tradability logs (updated today, 5 days): ATM A 6.9 / B 6.8 %, delta A 13.3 / B 12.0 %.
- Paper trader (first live day, descriptive): 1 entry, RKLB PUT at 10:25 PT (ATM spread 2.2 %, d30 4.4 %; logged spreads ATM median 3.2 %, d30 6.5 % through 12:50 PT); SPY gap -0.99 % (below the 1 % skip).
  P0/P1/P2/P4 VWAP-stopped at the entry bar (ATM -1.6 %, d30 -3.3 %); P3 (ATR stop) held to 12:45 PT: +12.1 / +12.3 %. P5-P7 rows not in `trades.csv`. One day = anecdote.
- Implication: medians stay ~9-12 % at the screener's ~7-DTE and delta entries (= the 10 % stress cost, ~2x the 5 % base); ~21-DTE ATM ~6 %; the first hour is worst. Still 2 Schwab days / 5 quote days.

**New data check.** New since the last run in `screener_results`: the user's own Colab analyses `cell50_*` (5-min stock / option bar pickles 123 / 86 MB, scenario tables: best A combo -2.8 % per trade after costs,
PROFITABLE = False everywhere), `multi_direction49_tests` (no WORKS), `multi_ivrv51_tests` (B low IV/RV filters "WORKS" on a difference, but every average is negative), `multi_spread49`, `multi_daily_limit49`;
these cover the same 2024-2026 history already tested -> re-mining, no new test registered. Also `morning_2026-11-24`, `paper/` files, today's Schwab quote file, updated tradability logs (used above).
No new bars, SPY or 5-min stock export. The Schwab credential file in `screener_results` was not opened.

**Next:** keep the daily tally (Nov 25 scores Nov 24's P2 and H13/H14 day 3). H9 / H11 still need a SPY export covering Nov 20+. No PR (nothing passes).
Files: `research/results/2026-11-24_1426_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`.

## Registration 2026-11-24 (PT) -- WINNERS CATALOG, day by day (user request; descriptive only, script `daily_winners.py`)
Each daily run now rebuilds `research/WINNERS.md` (leaderboard + day-by-day table) and `research/results/winners_catalog.csv` from all forward days:
direction streams (OLD top5 all / H7 / H8, random same-side control, H13, H14, H10) scored as (P1 right-first - wrong-first) / n at the 07:00 PT entry, P2 the same where
complete; paper-trader rule sets (P0..P7) as mean option return % at real bid/ask (`research/data/paper_trades.csv` = read-only copy of Drive `paper/trades.csv`).
Day winner = best score in its category (ties share). This is a scoreboard, NOT a test: daily winners on 1-5 signals are mostly noise, nothing is adopted from it,
no frozen rule changes, and the pre-registered 60-day decisions remain the only verdicts. `top5_fwd_h8.py` now also writes per-signal P1/P2 outcomes to its
`_signals.csv` (additive; summary output verified identical). First build (4 forward days): days won H10 2, H13 1, H14 1, H8 1, OLD top5 1, random 0; P1 net per signal
H10 +0.29 (n 7), H13 +0.11 (n 9), OLD top5 -0.10 (n 20), random -0.30 (n 20). Paper (1 day): P3 +12.2 %, P0/P1/P2/P4 -2.4 %.

## Pre-registration 2026-11-25 (PT) -- ULTIMATE TEST of the research agent (user request; BEFORE any computation; stages A, B, C)
**Stage A -- AUDIT of the agent's daily pipeline (no outcomes are optimised; pass = all checks exact).**
A1 independent re-scoring: a separate implementation (`audit_independent.py`, written without reusing the scoring code) recomputes P1 / P2 right-first / wrong-first for every forward
top-5 and random-control signal from raw data/bars; must match `top5_fwd_h8.py` per signal 100 % (pending = pending).
A2 planted signals: synthetic ticker(s) with hand-built bar paths of known outcome (right-first, wrong-first, neither, both in one bar = neither, P2 next-day, incomplete = pending),
injected into a COPY of the forward data; both implementations must return exactly the planted answers.
A3 look-ahead: re-run `checklist_v2_fwd.py` (H13 / H14 picks) and the H8 1H-squeeze state with all bars after each day's 07:00 PT signal removed; picks and states must be identical.
Any mismatch is reported and fixed in the open (old numbers kept in the ledger, corrected ones labelled).
**Stage B -- ONE final combined strategy on history (single primary; no tuning; run by the Opus task once the inputs are in hand).**
U1 = P0 (v2 top 5 at 07:00 PT, ~7-DTE ATM, IV < HV, VWAP stop + hold while the 5-min trend fires, sell by 12:45 PT, skip SPY-gap days >= 1 %, -40 % catastrophe)
+ the -20 % daily loss limit (P7) + LIQUIDITY: the top 5 is re-ranked among tickers whose median ATM ~7-DTE option-bar volume over the prior 20 trading days is >= that day's
universe median (known before the open; fills up to 5). User cost model (entry mid + 1/4 spread, exits at the bid, targets at the limit). Primary = 8 % spread, ATM.
Pass (all required): avg per trade > 0 AND monthly net > 0 at 8 % in fit (< 2025-12-30) AND CHECK (2025-12-30 .. 2026-11-20); CHECK n >= 100 trades / >= 30 days;
>= half of CHECK months positive; beats P0 on the same days (day-clustered sign-flip p < 0.10); still > 0 without the top 1 % of trades. Reported, not part of the pass:
delta 0.35, 5 / 6.5 % and 10 % stress, year by year. Even a pass is only a candidate: it must then hold on the paper bench (>= 60 trading days) before any claim.
B2 vendor cross-check (data integrity, not a strategy test): v2 top-5 picks and P1 / P2 outcomes recomputed on the user's fresh Schwab 5-min pull (~9 months, about 2026-02 .. 2026-11)
vs the existing bars on the same days; agreement of P1 outcomes must be >= 95 %. NOTE: the Schwab pull overlaps the CHECK period -- it is NOT a new holdout.
**Stage C -- FORWARD TOURNAMENT (verdict once, at 60 qualifying forward days of H13 / H14, i.e. counted from 2026-11-23).** Streams: OLD top 5, H7, H8, H10, H13, H14 (+ H9 / H11
once scorable) vs the random same-side control, and the paper rule sets P0-P7 (P6 alone). Direction: P1 net per signal vs random, day-clustered sign-flip, BH over all direction
streams, q < 0.05, AND P2 net > 0. Paper: each Pn vs P0 paired (as registered 2026-11-24) and P0's own average after real costs > 0. The winners catalog is the running
scoreboard; only this one-time verdict counts. If nothing passes, the ledger says so plainly.

### Result 2026-11-25 (PT) -- Stage A audit of the daily pipeline: all checks PASS (no bug found)
- A1 independent re-scoring (`audit_independent.py`, written from the rule text): 40 of 40 forward top-5 / random-control signals (Nov 19-24) identical to `top5_fwd_h8.py`
  on all four outcomes (P1 right / wrong, P2 right / wrong, pending = pending).
- A2 planted signals (7 synthetic tickers ZZZA-ZZZG, Nov 23-24: right-first, wrong-first, neither, both sides in one bar, a hit after the 16-bar window (PUT), P2 decided next day,
  P2 pending on an incomplete next day, P1 + P2 pending on an incomplete signal day): frozen script 7 / 7 and independent script 7 / 7 exactly as planted.
- A3 look-ahead: with every bar after each day's 07:00 PT signal bar removed (and later days dropped), the H13 / H14 picks are identical (Nov 23: 5 / 5, Nov 24: 9 / 9, incl. checklist
  counts) and the H8 1H-squeeze state is identical for all 40 signals (Nov 19, 20, 23, 24). No future data enters the picks.
- Observation (not a bug): the frozen P2 stays pending until the next trading day's bars exist even if +/-2 % was already hit on the signal day; it only delays scoring.
Results: `research/results/audit_stageA.csv`.

### Amendment 2026-11-25 (PT) to Stage B -- user: "all signals for entry must use the 5-min chart", keep the 15-min if it helps, "try all the indicators and strategies separately or together ... thousands of variations ... the goal is just net profit" (BEFORE any Stage B computation; U1 above is replaced by the grand grid G5 and kept inside it as one variant)
**Objective:** monthly NET profit after the user's cost model (entry mid + 1/4 spread, exits at the bid, targets at the limit), equal premium per trade; primary spread 8 %.
**Grid G5 (every combination; expected ~20-40k variants):**
- Entry TRIGGER, always on the 5-MIN chart (each alone and every pair / triple): squeeze fired after >= 4 orange/red dots; squeeze coiled (orange/red now); momentum aqua (CALL) / red (PUT);
  momentum turning (yellow -> CALL, blue -> PUT); HMA-Kahlman ribbon colour; price vs ribbon; VWAP side; VWAP pullback-retest (V2 rule); opening-range (06:30-07:00 PT) breakout;
  relative strength vs SPY since the open; volume >= 20-bar average; checklist v2 score >= 4 of 5 (5-min step 6).
- CONFIRMATION filter (same indicator families, including the trigger's own): none / 15-min / 1H / 15-min AND 1H -- the 15-min is NOT dropped; the data decide whether it adds.
- Entry time: (a) fixed 07:00 PT ranking, top 5; (b) first qualifying 5-min bar 07:00-09:30 PT, max 5 trades per day, first come first served. (User did not choose; both run.)
- Selection: top 5 / top 3 / top 1 by opp; liquidity filter (prior-20-day option volume >= universe median) on / off; per-ticker gap filter <= 1 ATR (as live).
- Day filter: none / skip SPY-gap days (>= 1 %).
- Contract: ~7-DTE ATM / ~7-DTE delta 0.30 / ~21-DTE ATM; IV < HV20 on / off.
- Exit: VWAP stop + hold while the 5-min trend fires (floor +16); T15/S20; T20/S25; trail 10 after +15; 0.25 x ATR10 stock stop + hold; each with flat 12:45 PT same day vs time stop day 2 12:45 PT; -40 % catastrophe stop always.
**Protocol (multiple-testing safe):** discovery = FIT only (2024-03 .. 2025-12-29). Keep variants with fit n >= 150 trades / >= 40 days; select the 25 with the highest fit monthly net at 8 %
(max 3 per entry-trigger family, so one idea cannot fill the list). Only those 25 are opened on CHECK (2025-12-30 .. 2026-11-20). PASS = CHECK avg per trade > 0 AND monthly net > 0 at 8 %,
>= half of CHECK months positive, CHECK n >= 100 / 30 days, > 0 without the top 1 % of trades, beats the random same-side control on the same days (day-clustered sign-flip), BH over the 25, q < 0.10.
Selection-bias check: the same pipeline is run on the random control with shuffled signal dates (200 permutations) to show what the best-of-grid looks like by luck; a pass must beat the
95th percentile of that null in CHECK. Reported for every variant (no pass role): 5 / 6.5 / 10 % spread, win %, avg win / loss, months positive, worst month, year by year.
**Honesty notes:** CHECK has been looked at in earlier tests, so it is no longer a clean holdout; forward days (>= 2026-11-23) are never used here. Any pass is only a candidate for
the paper bench (one rule set per survivor, >= 60 trading days) -- the forward result is the real test. Earlier grids (~2.6M variations, 89,500 in the MTF grid) found no survivor.
**Data needed:** (1) a universal 5-min OPTION panel (all 49 tickers, every day, ATM + delta 0.30 calls and puts, ~7 and ~21 DTE, Alpaca) because the existing option exports only cover
contracts the old picks chose -- cell `colab_option_panel_export.py`; (2) the user's fresh Schwab 5-min stock pull (~9 months incl. SPY / QQQ) for the vendor cross-check B2 and to
extend the 5-min stock history -- cell `colab_schwab_5min_pull.py`. Stage B runs when both exist.

### Amendment 2 (2026-11-25 PT) to Stage B / G5 -- user: "only go as far back as we are allowed on Charles Schwab, about 9 months ... use all the timeframes from them ... for transparency" (BEFORE any Stage B computation)
- STOCK DATA = Schwab only: 5-min, 15-min and 30-min bars as Schwab serves them (regular session), 1H built from Schwab 30-min bars (Schwab has no 1H frequency), daily from Schwab daily bars.
  No Alpaca / SIP stock bars in G5. Cell `colab_schwab_5min_pull.py` saves them to Drive `screener_results/bars_5min_schwab/`; the saved files are the frozen dataset (Schwab's window rolls).
- PERIOD = the first day every ticker has Schwab 5-min bars .. 2026-11-20 (about 2026-02 .. 2026-11, ~180 trading days); forward days (>= 2026-11-23) stay excluded.
  FIT = first 2/3 of those trading days, CHECK = last 1/3 (~60 days). All other G5 rules unchanged (FIT n >= 150 / 40 days, 25 opened on CHECK, CHECK n >= 100 / 30 days, BH q < 0.10, permutation null).
- OPTION PRICES: Schwab has no option price history, so the option panel stays Alpaca 5-min bars (`colab_option_panel_export.py`), now restricted to the same Schwab window.
  This is the one non-Schwab input and is stated in every result.
- B2 becomes: Schwab vs the older Alpaca/SIP stock5 bars on overlapping days (P1 agreement >= 95 %) -- a data check only.
- Honesty notes: ~180 days is a short sample for thousands of variants -- expect more luck at the top of the grid, which the permutation null measures; the window overlaps
  the CHECK period of earlier tests.

### Amendment 3 (2026-11-25 PT) to Stage B / G5 -- user: "more tickers for more variety", choice "49 + most-liquid options (~150)" (BEFORE any Stage B computation)
- UNIVERSE = the 49 live tickers + 100 extra names chosen by a fixed RULE (no hand-picking): from a candidate pool of ~200 large / high option-volume US stocks (S&P 100 + large Nasdaq and
  popular optionable names, listed in `colab_schwab_5min_pull.py`), the 100 with the highest median daily dollar volume (Schwab daily close x volume) over the 60 trading days BEFORE the
  window start, price >= $10, >= 60 days of history. Saved as Drive `bars_5min_schwab/universe_g5.csv` (group core49 / extra100). SPY / QQQ are index references only.
- Every G5 result is reported for ALL ~149 names AND for the core 49 alone (the live screener scans only the 49; a winner that needs the extra names would need the live scan widened -- the user's call).
- Strike targets for the option panel use Schwab daily opens / HV20 (Alpaca only for option prices). Caveat: the candidate pool was written in 2026-11, so it leans toward names that are big today
  (survivorship bias); the dollar-volume rule only uses data from before the window.

### Amendment 4 (2026-11-25 PT) to Stage B / G5 -- period start (BEFORE any Stage B computation; found while checking the first data pull)
Schwab 5-min bars start 2026-03-10 for 48 of the 49 core tickers and SPY / QQQ; SPCX starts 2026-06-12 (later listing). "First day EVERY ticker has bars" would have dropped
Mar-Jun for everyone, so the PERIOD now starts at the date MOST tickers have bars (median first bar, ~2026-03-10); a ticker with a later first bar enters on its own first bar
(and only after enough history for its indicators). Period end 2026-11-20 unchanged; FIT / CHECK = first 2/3 / last 1/3 of trading days.

## Run 2026-11-25 14:29 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py` (new, frozen H9 rule text), `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`)
**Stage B data / run status: exports NOT complete -> Stage B not run.** Schwab: core-49 + SPY / QQQ month files `schwab5_/15_/30_` 2026-03..11 + `schwab_daily` present (coverage 48 tickers from 2026-03-10, SPCX 2026-06-12),
but the Amendment-3 pull of the 100 extra names was still writing `_parts/` at 14:24 PT (month files not rebuilt yet). Option panel (`option_panel/`, Alpaca = the one non-Schwab input): months 2026-06..10 only,
dates 2026-06-12..11-24, 49 tickers, contracts found 97.5 % -- missing 2026-03-10..06-11 (Amendment 4 start) and the 100 extra names. B2 not run. Nothing of Stage B was computed.

**Top-5 direction, forward (frozen; qualifying = after 2026-11-18): 5 days (Nov 19-25), 25 signals -- too early, no conclusion.** P2: 20 scored (Nov 25 pending).
| entry | subset | n | open -> entry (top5 / random) | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P2 right / wrong (n) | random P2 right / wrong |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 25 | +1.4 / -1.0 % | 40.0 / 28.0 % [23-59] | 28.0 / 44.0 % | 30 / 65 % (20) | 25 / 55 % |
| 08:00 PT | all | 25 | +1.9 / -1.2 % | 24.0 / 44.0 % [12-43] | 36.0 / 28.0 % | 35 / 55 % (20) | 40 / 40 % |
| 09:00 PT | all | 25 | +1.4 / -1.2 % | 20.0 / 44.0 % [9-39] | 44.0 / 28.0 % | 25 / 55 % (20) | 35 / 40 % |
| 07:00 PT | H7 (not moved > +0.5 %) | 12 | -0.5 % | 50.0 / 25.0 % [25-75] | 23.8 / 47.6 % | 29 / 57 % (7) | 24 / 65 % |
| 07:00 PT | H8 (1H orange/red) | 7 | +2.3 % | 0 / 42.9 % [0-35] | 14.3 / 28.6 % | 0 / 86 % (7) | 14 / 43 % |
Nov 25 alone (OLD live top 5, all PUTs: NBIS, ANET, SPCX, PLTR, NFLX; all 5 in H7, none H8): 07:00 PT 5 right / 0 wrong first (random same-side 3 / 1) -- one strong down morning, not evidence.
Nov 24's P2 now scored: 1 right (MCD) / 4 wrong. At 08:00 / 09:00 PT entries the top 5 is still behind random (right-first 24 / 20 % vs 36 / 44 %).

**H13 / H14 (checklist v2 forward; qualifying from 2026-11-23): 3 forward days -- too early, no conclusion (decision at 60 days).**
H13 (>= 4 of 5): 14 picks; P1 right 42.9 % [21-67] / wrong 21.4 %, edge vs baseline +27.7 pt (p n/a, 3 days); P2 edge +28.3 (n 9).
H14 (step 3 x2, >= 5 of 6): 8 picks; P1 right 50.0 % [22-78] / wrong 25.0 %, edge +41.5 pt; P2 edge +4.8 (n 5).
H13b (exact v2, 5-min squeeze; first run, Schwab 5-min bars copied as stock5 schema): 12 picks; P1 right 41.7 % [19-68] / wrong 8.3 %, edge +40.6 pt; P2 edge +7.9 (n 7).
Nov 25 H13 picks: COHR, CRWV, BE PUT (right), XOM CALL (neither), MCD PUT (wrong) = 3 / 1; H14 = COHR, CRWV, BE (3 / 0). Same 3 days OLD live top 5: 6 right / 2 wrong first of 15.

**H9 (SPY against the gap; >= 60 days; first scoring, Schwab SPY 5-min bars grouped to 15-min):** 4 qualifying days (Nov 20 / 23 / 24 / 25: gaps -0.31 / +4.86 / -1.00 / -2.17 %), right-first 3 / wrong-first 1;
13:00 PT close vs open, signed: -3.20 / +0.27 / +0.51 / +1.93 % (mean -0.12 %). Too early, no conclusion.
**H10 (V2, all tickers; >= 100 / 30 days):** 7 triggers, 3 days (none Nov 25); P1 42.9 / 14.3 % [16-75] vs base 33.3 / 33.3 %; P2 71 / 29 % (7). Too early, no conclusion.
**H11 (now scorable with the Schwab SPY bars):** GV-A (M1 + V2) 2 triggers, 0 / 0; GV-B (M1 + VT) 80 triggers / 4 days, P1 63.8 / 18.8 % [53-73] but -20.3 pt vs the same-day same-side baseline
(32 of the 80 are Nov 25 PUTs on a gap-down morning -- one market move, heavily clustered); P2 62.5 / 31.2 % (48). Too early, no conclusion.
**H1 / H2 / H4 / H5:** 605 forward rows after 2026-11-18 (5 days), no forward option prices -> not testable.

**Forward tally** (`fwd_tally.py`): 9 forward days (Nov 13-25), 1,088 rows. `control_random` +0.04 ATR (win 47 %, n 45); screener_top5 -0.01 ATR (win 48 %, n 40, -0.05 vs control);
only `dot_fire_after_black` (n 10, +0.15) is above control. Live vs replay: 1 overlap day, matched rows identical.

**Real spreads (cumulative).**
- Schwab Cell-48 logger: no new file today (still Nov 19 + Nov 24 = 2 days, 3,120 quotes, 10 tickers). Median / p75 / p90: A ATM 8.8 / 12.5 / 18.2, A ~0.26 delta 12.6 / 16.4 / 22.0,
  B ATM 6.1 / 9.3 / 12.8, B delta 9.7 / 12.7 / 18.6 %. Zero-bid 0 %. By PT slot (all kinds, median / p90): 06:30-07:30 14.2 / 31.8; 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Widest: TXN 16.5, MS 15.7, DIS 15.4 %.
- data/quotes (screener entries, 6 days to Nov 25, ~690 entry quotes, 49 tickers): entry median A 10.6 % / B 9.5 % (p75 19.6 / 17.7, p90 36 / 29); +1 h A 8.8 / B 7.1; next day A 10.7 / B 9.0.
  By PT slot (A / B median): 06:30-07:30 10.9 / 11.0 (p90 42 / 30); 07:30-09:00 10.5 / 8.5; 09:00-11:00 8.7 / 6.6; 11:00-13:00 8.8 / 7.4 (n 25). Zero-bid 0 %. Joined to forward entries: A 9.7 % (n 107), B 9.8 % (n 109).
  Drive tradability logs (not updated since Nov 24, 5 days): ATM A 6.9 / B 6.8 %, delta A 13.3 / B 12.0 %.
- Paper trader: `paper/trades.csv` unchanged since Nov 24 (no Nov 25 trades; only `paper/test/` wrote today, ignored).
- Implication: unchanged -- ~9-11 % at the screener's ~7-DTE / delta entries (= the 10 % stress, ~2x the 5 % base); ~21-DTE ATM ~6 %; the first hour is worst. Still few days.

**Day winners (descriptive only, `research/WINNERS.md`):** Nov 25 direction: OLD top 5 = H7 (5 / 0, +1.00) and H14 (3 / 0, +1.00); H13 / H13b 3 / 1; random 3 / 1; H9 0 / 1. No paper rows today.
Bookkeeping fix in `daily_winners.py`: H13b was being merged into H13 (rows doubled on Nov 24 / 25); now its own stream; H9 and H11 GV-A / GV-B added as streams. No rule changed.
Leaderboard so far (P1 net per signal): H11 GV-B +0.45 (n 80), H9 +0.50 (n 4), H13b +0.33 (12), H10 +0.29 (7), H14 +0.25 (8), H7 +0.25 (12), H13 +0.21 (14), OLD top5 +0.12 (25), random -0.16 (25), H8 -0.43 (7).

**New data check.** New in `screener_results` since the last run: the Stage B exports (own registered test, not used here); the user's own Colab analyses `cell56_band_exit_*`, `cell57_stop_*`, `cell58_limit_*`
(limit / stop-limit orders: help vs market orders, but every after-cost average is still negative, e.g. best A -1.3 % per trade), `multi_rsibands52-55_*`, refreshed `multi_*` tables, `top5_history.csv`, `morning_2026-11-25`,
`paper/test/` files -- all on the same 2024-2026 history -> re-mining, no new test registered. The Schwab credential file was not opened.

**Next:** Stage B runs once the 100-name Schwab pull finishes and the option panel is re-run for 2026-03-10..2026-11-20 on all ~149 names (then: write `grid_g5.py`, slice test, run, B2). Keep the daily tally.
No PR (nothing passes). Files: `research/results/2026-11-25_1429_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`.

### Stage B implementation notes (2026-11-25 23:25 PT; written BEFORE any Stage B outcome was computed; script `research/scripts/grid_g5.py`, B2 `grid_g5_b2.py`)
Inputs complete: Schwab 5 / 15 / 30-min + daily for 149 names + SPY / QQQ (150 from 2026-03-10, SPCX from 06-12); option panel (Alpaca, the one non-Schwab input) 2026-03-10..11-25, 151 names,
9 month files. PERIOD 2026-03-10..2026-11-20 = 179 trading days; FIT = first 119 (to 2026-08-27), CHECK = last 60 (2026-08-28..11-20). The text of the pre-registration needed
these concrete readings (fixed now, never changed after a number is seen):
- Triggers (12 families, closed 5-min bars, signal bar ends 07:00..09:30 PT): squeeze fired (<= 4 bars ago after >= 4 orange/red), squeeze coiled (orange/red now), momentum aqua / red,
  momentum turning (yellow -> CALL, blue -> PUT), ribbon colour, price vs ribbon, VWAP side, V2 pullback-retest (vwap_fib.py rule on 5-min bars, extension 0.5 x 14-day (H-L)/C %),
  opening-range (06:30-07:00 PT) breakout side, relative strength vs SPY since the open, volume >= prior 20-bar average, checklist v2 >= 4 of 5 (5-min step 6).
  Fired / coiled / volume have no direction: in a combo they must be true and the direction comes from the directional members (which must all agree); a combo of only
  non-directional members takes the sign of the 5-min squeeze momentum. 12 singles + 66 pairs + 220 triples = 298 triggers.
- Confirmation 15m / 1H = the same families on the last CLOSED 15m / 1H bar (1H from Schwab 30-min bars); V2 there = price on the trade side of VWAP; the checklist is already
  multi-timeframe, so its confirmation is always true.
- Ranking = v2 opp in the trade direction (checklist_v2_fwd.py formula, 5-min step 6, atr rank per day). Gap filter gap_atr <= 1 (Schwab daily ATR14 %) always.
  Entry (a) = the 07:00 PT bar, top N by opp; (b) = each ticker's first qualifying bar 07:00-09:30 PT, then the day's first N by time (ties by opp). N in {5, 3, 1}.
- Liquidity on = median A-ATM (call + put) option volume over the prior 20 trading days (>= 10 known) >= that day's universe median.
- Contracts = the panel's picks at the open (A ~7 DTE ATM, A delta 0.30, B ~21 DTE ATM). Fill = first traded option bar at / after the signal bar close, same day before 12:45 PT,
  at its open (no fill -> no trade). IV < HV20 at the fill (Black-Scholes, r 4.5 %), HV20 from Schwab daily closes.
- Exits = checklist_v2_options.sim ported (stock signals from the last closed 5-min stock bar), -40 % catastrophe where no tighter stop; 'time stop day 2 12:45 PT' = next trading day.
  Net = raw - 0.25 x spread - (0 if target limit fill else 0.5 x spread). Monthly net = total net % / (trading days / 21); months positive = calendar months of CHECK (4, two partial).
- Selection: FIT n >= 150 / >= 40 days; top 25 by FIT monthly net at 8 %, max 3 per trigger combination. Random control = per CHECK trade one random ticker of the same universe,
  same day, same entry bar, same side, same filters / contract / exit; per-day mean difference, one-sided sign-flip (10,000), BH over the 25.
  Permutation null = 200 date permutations (within FIT and within CHECK) of every selection set's picks, the same FIT selection, statistic = the best CHECK monthly net of
  its 25; a pass must exceed the 95th percentile of that statistic. Universes: all 149 names and core 49 run as separate, complete pipelines.
- Indicator warmup: the 1H panel needs ~9 trading days of Schwab bars, so the checklist / opp exist from 2026-03-23; earlier FIT days have no picks (rule unchanged).

## Run 2026-11-26 14:40 PT (Thanksgiving, US market closed -- no new forward day; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `checklist_v2_fwd.py`, `daily_winners.py` re-run, outputs identical to Nov 25)
**Stage B data / run status: exports present on Drive but 2 files NOT downloadable here -> Stage B (grid G5) not run; nothing of the grid was computed.** Schwab 5 / 15 / 30-min 2026-03..11 + daily + universe_g5 (150 names)
+ coverage downloaded complete (sizes match Drive). Option panel (Alpaca, the one non-Schwab input): months 2026-03..11 present on Drive, but `optpanel_2026-10.csv.gz` (10.9 MB, CHECK period) and
`panel_contracts.csv` (13.0 MB) exceed the Drive connector's 10 MB download limit, so contracts-found share cannot be checked and the options step cannot run. Not worked around (no reconstructed
contract table, no partial-October run: that would not be the registered data). Needed from the user: re-save `panel_contracts.csv` gzipped (e.g. `panel_contracts_all.csv.gz`) and split
`optpanel_2026-10.csv.gz` into two files under 10 MB (e.g. `optpanel_2026-10a` / `-10b` by entry_date); `grid_g5.py` reads `panel_contracts_*.csv.gz` and `optpanel_*.csv.gz`, so no rule changes. B2 already PASSED (Nov 25: P1 agreement 99.8 %).

**Forward (all unchanged; no session today):** top-5 direction 5 days / 25 signals -- 07:00 PT P1 right 40.0 % [23-59] / wrong 28.0 % vs random 28 / 44; 08:00 24 / 44 vs 36 / 28; 09:00 20 / 44 vs 44 / 28;
H7 (n 12) 50.0 / 25.0 %; H8 (n 7) 0 / 42.9 %. H13 3 days / 14 picks P1 42.9 / 21.4 % (edge +27.7 pt), H14 8 picks 50.0 / 25.0 % (+41.5), H13b 12 picks 41.7 / 8.3 % (+40.6). H9 4 days 3 / 1; H10 7 triggers; H11 GV-B 80 triggers (clustered).
All too early, no conclusion. Nov 25 P2 stays pending until Nov 27 (half day) bars exist.
**Real spreads:** no new Schwab logger, tradability or paper file since Nov 25 (Drive search: nothing modified after the last entry) -> cumulative figures as on Nov 25 (~9-11 % at ~7-DTE entries, first hour worst).
**Day winners:** none (holiday); catalog unchanged. **New data check:** nothing new in `screener_results` -> no new test.
**Next:** once the two files are re-saved under 10 MB: download, slice test, run `grid_g5.py` (features -> options -> grid all / core49 -> null), append the result here. No PR (nothing passes).
## Result 2026-11-26 16:15 PT -- Stage B grand grid G5 (under the ULTIMATE TEST pre-registration above): 0 of 25 pass (all 149 names) and 0 of 25 pass (core 49). Nothing holds.
Data: Schwab stock bars only; **option prices = Alpaca 5-min panel (the one non-Schwab input)**. PERIOD 2026-03-10..11-20 (179 days; FIT 119 to 08-27, CHECK 60 from 08-28).
Grid: 298 triggers x 4 confirmations x 2 entry times x 3 sizes x liquidity on/off x day filter x 3 contracts x IV on/off x 10 exits = 1,716,480 variants per universe.
B2 vendor check (data only): **PASS**, Schwab vs Alpaca/SIP stock5 on 163 overlapping days, P1 agreement 99.8 % (pick overlap 94 %), `grid_g5_b2.csv`.
**Data bug found and fixed in the open (after the first run's numbers were seen; old numbers kept):** for CRWD, KLAC, BKNG, APH (later stock splits) and a few days of
SMCI / CVNA / ASTS / SNOW / ORCL, the panel's strike targets came from split-adjusted Schwab prices while listed strikes are real, so "ATM" contracts were far OTM
(e.g. CRWD 2026-05-13: target 131, picked strike 380; a $0.01 print made one trade +7,600 % and it alone carried the top of the first-run grid). Fix rule (objective,
independent of outcomes): a ticker-day with any contract strike > 10 % from its target has no valid option data -> no trade (248 ticker-days, 1,068 contract rows,
0.7 %). First run (superseded, `grid_g5_run1_prefix_selected_*.csv.gz`): also 0 of 25 pass in both universes (all 25 negative in CHECK except none / one).
Corrected run (`grid_g5_selected_{all,core49}.csv.gz`, FIT top 5000 `grid_g5_fit_top5000_*.csv.gz`, null `grid_g5_null_*.csv.gz`):
| universe | variants meeting FIT size | FIT best monthly net @8 % | CHECK > 0 (of 25) | CHECK median avg @5 / 8 / 10 % | best CHECK monthly | null 95th pct (best of 25) | PASS |
|---|---|---|---|---|---|---|---|
| all 149 | 372k | +232 (avg +6.2 %, +1.1 % without top 1 %) | 8 | -4.1 / -6.3 / -7.8 % per trade | +202 (q 0.61) | +384 | **0** |
| core 49 | 306k | +1,001 (avg +10 %, -3.7 % without top 1 %) | 1 | -3.0 / -5.3 / -6.8 % | +256 (q 0.94) | +490 | **0** |
- The 25 FIT winners are almost all ~7-DTE delta-0.30 calls / puts with the trailing exit held to day 2 (lottery-like payoffs); their FIT edge sits in a few big trades.
- Closest misses (each fails at least the BH q < 0.10 and the null): all-149 'coiled + price-vs-ribbon + checklist, 1H confirm, first bar, liquidity on, top 3, skip SPY-gap,
  d30, trail, day 2': CHECK 168 trades / 57 days, +3.4 % per trade, +202 monthly, 2 of 4 months positive, +0.45 % without the top 1 %, +11.5 pt vs random (p 0.02, q 0.61);
  core-49 'coiled + ribbon + price-vs-ribbon, 1H confirm, first bar, top 3, skip SPY-gap, d30, trail, day 2': 155 trades, +4.7 %, +256 monthly, +10.7 pt vs random (p 0.09, q 0.94).
  Both are below the date-shuffled null's 95th percentile (+384 / +490): the best CHECK number of a real grid is what shuffled dates produce about 1 time in 4 (p 0.23).
- Luck check: with signal dates shuffled, the grid's best FIT monthly net is larger than the real one (null median best FIT +657 vs real +232 for all 149) -- the triggers
  carry no information beyond what random dates give a 1.7M-variant search.
- Reference inside the grid (the original U1 / P0 rule, v2 top 5 at 07:00 PT, ATM, IV < HV, VWAP + hold, flat 12:45, skip SPY-gap days): P0 CHECK -4.7 % per trade
  (all) / -4.4 % (core) at 8 %, -2.5 / -2.2 % at 5 %; U1 (+ liquidity filter) worse, -7.5 / -5.2 %. Win rate 26-33 %.
- Honesty notes: ~180 days is short for 1.7M variants; CHECK overlaps earlier tests' CHECK. A pass would only have been a paper-bench candidate. Nothing is adopted.
**Stage C** (forward tournament, verdict at 60 qualifying forward days from 2026-11-23) continues unchanged; the winners catalog stays a scoreboard.

### Note 2026-11-26 17:20 PT -- independent replication of Stage B (uncorrected data) by the scheduled-task session: also 0 of 50 pass
A second session ran `grid_g5.py` separately on its own Drive download (contracts from `option_panel/_split/`, without the split-mismatch fix above). It got the same as the first run above:
311k variants met the FIT size rule; FIT top 25 carried by the same extreme prints (median FIT avg +20 % per trade, -5.4 % without the top 1 %); CHECK median -5.0 % per trade at 8 %;
2 of 50 > 0 (q >= 0.72); below the 200-permutation null p95 (+359 / +373 vs real best +142 / -109). **PASS 0 of 25 + 0 of 25.** Agrees with the result above; nothing adopted.
Table: `research/results/grid_g5_replication_uncorrected_selected.csv.gz`. The corrected run above stays the Stage B result of record.

## Run 2026-11-27 14:27 PT (daily forward run; half day, NYSE closed 10:00 PT; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`)
**Stage B data / run status: DONE (2026-11-26 16:15 PT result of record: 0 of 25 + 0 of 25 pass; exports were complete, incl. `option_panel/_split/`). Nothing re-run; Stage C (forward, verdict at 60 qualifying days from 2026-11-23) continues.**
**Bookkeeping fixes before scoring today (calendar / data validity only; no frozen rule, threshold or window changed):**
(1) `top5_fwd_h8.py` and `h10_h11_fwd.py` treated 15:45 ET as every session's last bar, so on half days (13:00 ET close) the windows would stay 'pending' forever and H10 / H11 would skip the day.
Added the NYSE early-close dates (2026-11-27, 2026-12-24, 2027-11-26, 2027-12-24; last 15-min bar 12:45 ET), so 'cut at the close' applies. Side effect: H11 GV-B's Nov 25 P2 (next day = Nov 27) is now scored.
(2) `checklist_v2_fwd.py` H13b: the 5-min as-of merge had no tolerance, so Nov 27 (no Schwab 5-min export yet; the file ends Nov 25) got Nov 25's last 5-min squeeze state. Added a 10-minute tolerance.
H13b Nov 27 is now pending, and its Nov 23-25 rows are unchanged (12 picks, as before).
Nov 27 P1 windows are short (07:00 PT entry -> 12 bars to the 10:00 PT close), as the frozen 'same session' rule implies. Fewer hits are expected on that day.

**Top-5 direction, forward (frozen; qualifying = after 2026-11-18): 6 days (Nov 19-27), 30 signals -- too early, no conclusion.** P2: 25 scored (Nov 27 pending).
| entry | subset | n | open -> entry (top5 / random) | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P2 right / wrong (n) | random P2 right / wrong |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 30 | +1.2 / -1.2 % | 33.3 / 26.7 % [19-51] | 33.3 / 36.7 % | 36 / 60 % (25) | 32 / 48 % |
| 08:00 PT | all | 30 | +1.6 / -1.2 % | 20.0 / 36.7 % [10-37] | 36.7 / 23.3 % | 28 / 64 % (25) | 36 / 44 % |
| 09:00 PT | all | 30 | +1.1 / -1.2 % | 16.7 / 36.7 % [7-34] | 43.3 / 23.3 % | 20 / 64 % (25) | 32 / 44 % |
| 07:00 PT | H7 (not moved > +0.5 %) | 15 | -0.5 % | 40.0 / 26.7 % [20-64] | 30.8 / 38.5 % | 42 / 50 % (12) | 29 / 57 % |
| 07:00 PT | H8 (1H orange/red) | 7 | +2.3 % | 0 / 42.9 % [0-35] | 12.5 / 25.0 % | 0 / 86 % (7) | 14 / 43 % |
Nov 27 alone (OLD live top 5, all PUTs on an up half day: TJX, ACN, ADBE, ABBV, GILD; none H8; H7 = ACN, ADBE, GILD): 07:00 PT 0 right / 1 wrong (GILD), 4 neither; random 3 / 0.
Nov 25 P2 now scored: 3 right (NBIS, ANET, SPCX) / 2 wrong (PLTR, NFLX). At 08:00 / 09:00 PT entries the top 5 is still clearly behind random.

**H13 / H14 (checklist v2 forward; qualifying from 2026-11-23): 4 forward days -- too early, no conclusion (decision at 60 days; sign-flip p needs >= 5 days).**
H13 (>= 4 of 5): 19 picks; P1 right 31.6 % [15-54] / wrong 21.1 %, edge vs baseline +28.4 pt; P2 edge +41.6 (n 14).
H14 (step 3 x2, >= 5 of 6): 13 picks; P1 right 30.8 % [13-58] / wrong 23.1 %, edge +37.3 pt; P2 edge +56.4 (n 8).
H13b (exact v2, 5-min squeeze): 3 days / 12 picks (Nov 27 pending a Schwab 5-min export); P1 right 41.7 % [19-68] / wrong 8.3 %, edge +40.6 pt; P2 edge +31.8 (n 12).
Nov 27: H13 and H14 picked exactly the OLD top 5 (all PUTs), 0 right / 1 wrong. The large 'edge vs baseline' partly reflects a baseline that was strongly against the side on Nov 27 (-0.51). Same 4 days OLD live top 5: 6 right / 3 wrong first of 20.

**H9:** 4 qualifying days (Nov 20-25), right-first 3 / wrong-first 1, 13:00 PT close signed mean -0.12 %. **Nov 27 not scorable: waiting for a fresh SPY export** (the Schwab 5-min file ends Nov 25).
Open bookkeeping question for half days: the 13:00 PT close does not exist on a half day. No reading is chosen here. It is asked when the SPY bars arrive, before scoring.
**H10 (V2, all tickers; >= 100 / 30 days):** 7 triggers, 3 days (none on Nov 27); P1 42.9 / 14.3 % vs base 29.6 / 29.6 %; P2 71 / 29 %. Too early, no conclusion.
**H11:** GV-A 2 triggers 0 / 0; GV-B 80 triggers / 4 days, P1 63.8 / 18.8 % [53-73], -20.3 pt vs the same-day same-side baseline. P2 now 77.5 / 18.8 % (80), dominated by the Nov 25 gap-down cluster (32 PUTs).
Nov 27: 27 GV-B candidates wait for SPY's gap (pending). Too early, no conclusion.
**H1 / H2 / H4 / H5:** 711 forward rows after 2026-11-18 (6 days), no forward option prices -> not testable.

**Forward tally** (`fwd_tally.py`): 10 forward days (Nov 13-27), 1,194 rows. `control_random` +0.05 ATR (win 50 %, n 50); screener_top5 -0.03 ATR (win 42 %, n 45, -0.09 vs control).
Only `dot_fire_after_black` (n 13, +0.13) is above control. Live vs replay: 1 overlap day, matched rows identical.

**Real spreads (cumulative).**
- Schwab Cell-48 logger: no new file (still Nov 19 + Nov 24 = 2 days, 3,120 quotes, 10 tickers). Median / p75 / p90: A ATM 8.8 / 12.5 / 18.2, A delta 12.6 / 16.4 / 22.0, B ATM 6.1 / 9.3 / 12.8, B delta 9.7 / 12.7 / 18.6 %.
  Zero-bid 0 %. By PT slot (median / p90): 06:30-07:30 14.2 / 31.8; 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Widest: TXN 16.5, MS 15.7, DIS 15.4 %.
- data/quotes (screener entries, 7 days to Nov 27, ~790 entry quotes, 49 tickers): entry median A 10.3 % / B 8.9 % (p75 20.0 / 17.6, p90 37.6 / 28.6); +1 h A 8.6 / B 6.9; next day A 11.4 / B 8.9.
  By PT slot (A / B median): 06:30-07:30 11.0 / 11.0; 07:30-09:00 10.3 / 8.0; 09:00-11:00 8.7 / 6.7; 11:00-13:00 8.7 / 7.7 (n 26). Zero-bid 0 %. Joined to forward entries: A 10.3 % (n 117), B 10.0 % (n 119).
  Drive tradability logs: not updated since Nov 24.
- Paper trader: `paper/trades.csv` unchanged since Nov 24.
- Implication unchanged: ~9-11 % at the screener's ~7-DTE / delta entries, which equals the 10 % stress case and is ~2x the 5 % base; ~21-DTE ATM ~6 %; the first hour is worst. Still few days.

**Day winners (descriptive only, `research/WINNERS.md`):** Nov 27: random same-side control (3 / 0, +0.60). OLD top 5 = H13 = H14 0 / 1 (-0.20); H7 0 / 1; H8 none; H13b / H9 / H11 pending SPY or 5-min bars; no H10 trigger; no paper rows.
Leaderboard (P1 net per signal): H9 +0.50 (n 4), H11 GV-B +0.45 (80), H13b +0.33 (12), H10 +0.29 (7), H7 +0.13 (15), H13 +0.11 (19), H14 +0.08 (13), OLD top5 +0.07 (30), random -0.03 (30), H8 -0.43 (7).

**New data check.** Drive files modified since the last entry: only `option_panel/_split/` (the Stage B exports, already used by Stage B) and the Colab notebook 'premarket export'. No new Schwab quotes, SPY / 5-min bars, tradability or paper data -> no new test.
No credential file was opened.
**Next:** keep the daily tally. H9 / H11 / H13b for Nov 27 are scored once a Schwab SPY + 5-min export covering Nov 27 appears. No PR (nothing passes).
Files: `research/results/2026-11-27_1427_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`.

## Registration 2026-11-30 (PT) -- PAPER RULE SET P8: limit orders only (user: "buying spreads under 8 %, bids to cut costs to 4-5 %, NO market orders"; frozen before its first live day)
Added to `colab_paper_trader.py` as a new rule set; P0-P7 are unchanged (their exits still go through `close_var` at the bid, as frozen).
P8 = P0's entries, filters and exit decisions (v2 top 5 at 07:00 PT, spread <= 8 %, IV < HV20, skip SPY-gap days, VWAP stop + hold, -40 % catastrophe, sell by 12:45 PT), with LIMIT ORDERS ONLY:
- Entry: buy limit at mid + 1/4 spread (from the 07:00 PT quote). Filled ONLY when a later real quote (5-min checks) has ask <= the limit within 15 min; otherwise no trade
  ('entry limit not filled', ret empty). Conservative: fills between checks or price improvement are not counted.
- Exits (every P0 exit except the +15 % target, which is already a limit at +15 %): sell limit at mid - 1/4 spread from the trigger quote. Filled at the next check if bid >= limit;
  otherwise the limit is moved to the bid (user choice 2026-11-30: "step down, then bid") and filled there. Never a market order.
- Cost if both limits fill: 0.5 x spread round trip (~4 % at an 8 % spread). Context from Stage B's P0 reference: CHECK gross ~+1.3 % per trade -> ~-2.7 % at 4 % cost; break-even needs ~1.3 %.
Decision only at >= 60 trading days with real P8 trades: (1) entry fill rate; (2) P8 mean ret per filled trade at real quotes; (3) paired P8 - P0 on contracts both filled
(day-clustered sign-flip, one-sided, alpha 0.10), and whether filled entries are adversely selected (P0 ret of P8-filled vs P8-unfilled contracts). Descriptive until then; the winners
catalog shows it as 'paper P8'. Live orders remain the user's decision; this records only what the rule would have done.

## Pre-registration 2026-11-30 (PT) -- SWING family SW1: daily signals held 5 / 10 / 20 days as SHARE trades (user: "test different methods we haven't tried"; BEFORE any computation; script `research/scripts/swing_sw1.py`)
Why new: every earlier test used 15-min / 1H / daily signals at 1 h - 2 day horizons with options. This tests multi-day holds, traded as shares (cost ~0.1 % instead of ~10 %).
Data: 49 core tickers, daily bars built from the Alpaca 5-min files (`bars_5min/stock5_2024Q1..2026Q4`, regular session; split-adjusted, matches Schwab daily within dividend adjustment).
PERIOD = signal dates 2024-01-02..2026-11-18 (no forward day >= 2026-11-19 is used). Each ticker's first day is dropped (IPO day). SPY / QQQ are not traded.
Signals (all known at day t's close; entry = day t+1 open; exit = close of day t+N; N in {5, 10, 20}; no new trade for the same ticker / signal / side while one is open):
- S1 short-term reversal: 5-day return in the universe's bottom 10 % that day -> LONG, top 10 % -> SHORT.
- S2 52-week extreme: close >= 0.98 x the 252-day high -> LONG; close <= 1.02 x the 252-day low -> SHORT (needs 252 days of history).
- S3 60-day momentum: 60-day return in the top 20 % -> LONG, bottom 20 % -> SHORT.
- S4 DAILY TTM squeeze fire (the user's squeeze, `tester/core.squeeze_calc` on daily bars): today green after >= 4 orange / red bars -> side = sign of the squeeze momentum.
- S5 DAILY HMA-Kahlman ribbon flip (`tester/core.ribbon` on daily bars): ribbon turns lime -> LONG, turns red -> SHORT.
- S6 RSI(2) pullback in trend: close > SMA50 and RSI(2) < 10 -> LONG; close < SMA50 and RSI(2) > 90 -> SHORT.
- S7 gap continuation: |open / prior close - 1| >= 1 x ATR14 % (mean of the prior 14 (H-L)/C) and the close in the gap direction's best 25 % of the day range -> side = gap sign.
7 signals x 3 holds = 21 variants (both sides together; each side reported descriptively).
Measures per trade: net = side x (exit / entry - 1) - 0.10 % (round-trip share cost); excess = side x (stock return - equal-weight mean return of all 49 tickers over the same entry / exit window).
Excess removes plain market beta (2024-26 rose strongly, so longs win by default).
Split: FIT = signal dates in the first 2/3 of PERIOD's trading days, CHECK = last 1/3; FIT trades whose exit falls in CHECK are dropped (embargo).
Inference: block sign-flip (one-sided, 20,000 flips) on per-signal-date mean EXCESS, blocks = consecutive runs of N trading days (overlapping holds are not independent).
PASS (all of): CHECK n >= 100 trades and >= 30 signal dates; FIT and CHECK mean net > 0 AND mean excess > 0; CHECK BH q < 0.10 over the 21 (block sign-flip on excess).
Reported for every variant: n, dates, mean net, mean excess, win %, per year (2024 / 2025 / 2026), long vs short. A pass would mean an edge in SHARES over days, not an option strategy.
It would then need its own options pre-registration (30-60 DTE). Nothing here changes any frozen forward rule.

## Result 2026-11-30 (PT) -- SWING family SW1: 0 of 21 pass (script `swing_sw1.py`, results `research/results/swing_sw1.csv`, trades `swing_sw1_trades.csv.gz`)
49 tickers, signal dates 2024-01-03..2026-11-18 (723 days; CHECK from 2025-12-04), 26,387 share trades. Slice test (6 tickers) ran first; rules unchanged after it.
| signal | hold | FIT net / excess % | CHECK n (dates) | CHECK net / excess % | CHECK win % | p | q |
|---|---|---|---|---|---|---|---|
| S6 RSI(2) pullback in trend | 5 | +0.75 / +0.78 | 380 (169) | +0.97 / +0.87 | 52.9 | 0.009 | 0.19 |
| S6 RSI(2) pullback in trend | 10 | +1.02 / +0.90 | 333 (157) | +0.55 / +0.54 | 51.1 | 0.061 | 0.61 |
| S3 60d momentum | 10 | +0.38 / +0.39 | 569 (211) | +0.68 / +0.86 | 50.8 | 0.30 | 0.61 |
| S2 52-week extreme | 20 | +3.06 / +1.50 | 148 (98) | +1.81 / +1.48 | 54.7 | 0.32 | 0.61 |
| S4 daily squeeze fire | 5 / 10 / 20 | -0.49 / -0.57 / +0.02 net | ~200 each | -0.15 / +0.50 / +0.96 net | 52-58 | >= 0.18 | 0.61 |
| S5 daily ribbon flip | 5 / 10 / 20 | +0.07 / +0.15 / -0.06 net | 700-1,350 | -0.81 / -0.03 / +0.67 net | 46-50 | >= 0.32 | >= 0.61 |
| S1 reversal, S7 gap continuation | all | mixed, mostly < 0 | | mixed, mostly < 0 | | >= 0.18 | >= 0.61 |
- **No variant passes** (BH q < 0.10 not met by any; the best q is 0.19).
- Closest miss: **S6 RSI(2) pullback, 5-day hold**: positive net AND excess in FIT, CHECK and every year (net 2024 / 25 / 26 = +0.33 / +1.11 / +1.01 %; excess +0.66 / +0.79 / +1.00).
  It is a published short-term mean-reversion rule (Connors), not something mined here. Its long side carries the net (+1.04 %); its short side is +1.21 % excess but +0.56 % net (the market rose).
- Daily versions of the user's own indicators (S4 squeeze fire, S5 ribbon flip) show no edge at 5-20 days either (excess about 0, mixed signs by year).
- Longs in 2024-26 'win' in net terms by market drift alone; excess vs the equal-weight universe is the honest number, and it is small everywhere (<= ~1.5 %).
- Options note: a ~+1 % stock edge over 5 days is roughly what 5 days of theta plus a ~6 % spread cost on a 30-DTE option, so even S6 would not survive as an option trade. Shares are the only vehicle where it could.
Nothing adopted.

## Pre-registration 2026-11-30 (PT) -- OPTIONS-MARKET forward family F1-F4 (user: "test methods we haven't tried"; BEFORE any data exists; logger `research/scripts/colab_options_flow_logger.py`)
Data: the user's Schwab chains, logged once per trading day after the close to Drive `screener_results/options_flow/flow_YYYY-MM-DD.csv.gz`. Per contract: 3-60 DTE, 30 strikes, calls and puts,
with bid / ask / volume / open interest / IV / delta / gamma; 49 tickers + SPY / QQQ. Forward only: first logged day onward. Nothing exists yet; no feature has been looked at.
Features from day t's file (known after day t's close), signal for day t+1 (49 tickers):
- F1 unusual call-vs-put activity: U = sum(call volume) / sum(call OI) - sum(put volume) / sum(put OI); universe top 20 % -> LONG, bottom 20 % -> SHORT.
- F2 put / call volume ratio vs the ticker's own prior 20 logged days: z <= -1.5 -> LONG, z >= +1.5 -> SHORT (first 20 days are warm-up).
- F3 skew change: IV of the put nearest |delta| 0.25 minus IV of the call nearest delta 0.25, nearest expiration >= 20 DTE; change vs the prior logged day;
  universe top 20 % (skew rising = puts bid) -> SHORT, bottom 20 % -> LONG.
- F4 dealer-gamma proxy (not directional): net = sum(call gamma x OI) - sum(put gamma x OI) x 100 x spot. Test: tickers with net < 0 have a higher P1 'either side hit' rate than net > 0.
Scoring (frozen as elsewhere): P1 = +/-1.5 % within 16 fifteen-min bars from the close of the 15-min bar ending 07:00 PT on day t+1 (repo data/bars), right-first vs wrong-first,
vs all tickers same day same side. S5 = 5-day share excess: day t+1 open to the close of day t+5, side x (return - equal-weight universe return).
Decision only at >= 60 signal days AND >= 100 signals per feature: day-clustered sign-flip (one-sided) for F1-F3 x {P1 edge, S5 excess} = 6 tests, BH q < 0.10.
A pass also needs right-first > wrong-first in absolute terms (P1) or mean S5 net > 0.10 % (shares). F4: two-proportion test, reported alongside.
'Too early, no conclusion' before that. If the logger misses days, those days are simply absent (no backfill). Any option-trade use needs its own pre-registration.

## Pre-registration 2026-11-30 (PT) -- FORWARD H15: checklist v2 picks traded as SHARES (user: "forward tests I want going"; frozen BEFORE its first qualifying day; qualifying days 2026-12-01 onward; script `stock_fwd.py`, to be written from this text by the daily run before any H15 day is scored)
Purpose: separate DIRECTION from OPTION COST. Same picks as H13 (checklist_v2_fwd.py, >= 4 of 5, top 5 at 07:00 PT, its CALL = long / PUT = short).
- Data: forward 15-min stock bars from origin/main data/bars (regular session 06:30-13:00 PT). Entry = close of the 15-min bar ending 07:00 PT (as top5_fwd_h8.py).
- Session VWAP = cumulative (H+L+C)/3 x volume / cumulative volume from the 06:30 PT bar, on 15-min bars.
- Exit: the first 15-min bar AFTER entry whose CLOSE is on the wrong side of VWAP (long: close < VWAP; short: close > VWAP) -> exit at that close; otherwise exit at the close of the bar ending 12:45 PT. No target, no overnight.
- Return = signed % (exit / entry - 1) x side; net = return - 0.05 % round-trip cost (stress 0.10 % reported). Equal dollar size per trade.
- Control: for each pick, one random ticker of the same 49 on the same day, same side, same entry bar and the same exit rule (seed fixed in the script); paired per-day mean difference.
- Decision ONCE at 60 qualifying forward days: PASS = average net per trade > 0 AND beats the random control with a one-sided day-clustered sign-flip p < 0.05 (10,000 flips) AND >= 100 trades.
  Reported, not part of the pass: win %, avg win / loss, exit-reason shares, by month, the same rule on the H14 picks and on the OLD live top 5 (descriptive).
- Until 60 days: 'too early, no conclusion'. H15 joins the Stage C tournament as a direction stream; nothing is adopted from interim numbers.

## Note 2026-11-30 (PT) -- research focus change (user decision)
Stage B is complete (0 pass). History testing is PAUSED (user: "lets pause the history since we cant change it with our parameters"): the Wed + Sat improvement agent is disabled and the daily run
runs no history tests. Any new idea needs a new user decision and its own forward-only pre-registration. All forward tests (top-5 / H7 / H8, H9-H11, H13 / H14 / H13b, H15, paper bench, Stage C) keep running unchanged.

## Descriptive 2026-11-30 (PT) -- anatomy of the checklist v2 top 5 after 07:00 PT (user questions; NOT a test, nothing adopted; scripts `top5_paths_build.py` / `top5_paths_an.py`)
Data: Schwab 5-min bars, 49 tickers, 2026-03-10..11-20 (170 days); picks = 5-min checklist v2 >= 4 of 5 at the 07:00 PT bar, gap <= 1 ATR, top 5 by opp (850); control = random ticker same day / side (850).
- Initially right? First 5-min bar right 47 % / wrong 52 % (random 50 / 50). First touch +/-0.5 %: 48.0 / 46.7 (random 48.4 / 47.2); +/-1.5 % (P1): 38.7 / 35.6 (random 33.5 / 34.5). ~coin flip.
- The move is BEFORE the signal: open -> 07:00 PT +1.00 % in the pick's direction (random +0.14; difference +0.86 %, day-bootstrap 95 % CI 0.70..1.03); entry -> 12:45 PT -0.035 % (random +0.047; diff -0.08, CI -0.29..+0.12).
- Turning point: favourable peak median 08:30 PT (IQR 07:20-11:15), 33 % peak within 30 min; median max favourable +1.29 % vs max adverse -1.24 % (symmetric). Once +x reached, +2x before back to entry: 43-50 % (random 40-47 %).
  33 % of picks are already on the wrong side of VWAP at 07:00. No reversal marker found beyond "the move was already spent".
- Wave length predictors (Spearman vs max favourable move, time to peak, 12:45 result; fit 2/3 vs chk 1/3): all |rho| <= 0.17 and sign-unstable between halves (lateness, ATR, gap, squeeze fired / coiled, 15m / 1H momentum, VWAP side, RS, momentum turn).
- Faster stops on the stock: a -0.5 % touch stop hits 78 % of picks (median 10 min; 37 % of stopped trades end the day in favour); none of 6 stop types turns the average positive in both halves (all within +/-0.2 %, before costs).

## Descriptive 2026-11-30 (PT) -- can 06:30-06:45 PT bars catch the move earlier? (user question; NOT a test, nothing adopted; script `early_0645_desc.py`)
Same 49 tickers / 170 days, raw Schwab 5-min bars, gap <= 1 ATR, top 5 per day, vs random same day / side (day-bootstrap 95 % CI of the per-day difference):
06:45 momentum (open -> 06:45 / ATR) -> 07:00 -0.06 % [-0.17, +0.04], -> 12:45 +0.03 [-0.19, +0.25]; + volume >= 1.5x: +0.09 / +0.11 (CIs span 0); prior-day high / low break: +0.07 / +0.01;
fade of the 06:45 move: -0.05 / -0.17; 06:35 first-bar direction: +0.14 [-0.01, +0.29] to 07:00, -0.02 to 12:45. Fit vs chk signs flip in most rows. The 06:45 momentum picks
overlap the 07:00 v2 top 5 only 9 % of the time. No early signal visible; 5 looks, uncorrected.

## Pre-registration 2026-11-30 (PT) -- FORWARD H16 (pullback limit) and H17 (compression at a level), SHARES, 5-min bars (user: "both, more testing on new methods"; frozen BEFORE their first qualifying day; forward-only, no history run; qualifying days 2026-12-01 onward; scripts `pullback_fwd.py` / `compress_fwd.py`, written by the daily run from this text before any day is scored)
Common: DATA = Schwab 5-min stock bars (regular session) from the user's `colab_schwab_5min_pull.py` (Drive `screener_results/bars_5min_schwab/schwab5_YYYY-MM.csv.gz`; re-run weekly or more
often -- days are scored once their bars exist, pending until then), 1H = tester/core `to_1h` of Schwab 30-min bars, daily ATR14 % and prior-day high / low from Schwab daily bars
(known before the day). Indicators = tester/core `build_tf` on CLOSED bars only. 49 live tickers. Shares, equal dollar size, cost 0.05 % round trip (0.10 % stress reported).
Intrabar rules (conservative): limit / target fills at the limit price; a stop fills at the stop or at the bar open if the bar opens beyond it; if a stop and a target are both inside one bar
-> stop; if the fill bar itself reaches the stop -> stopped in that bar. Unfilled orders = no trade. Flat at the close of the 5-min bar ending 12:45 PT. One trade per ticker per day.
Control: for every trade (H17) / every pick (H16), one random other ticker of the 49, same day, same side, same rule mechanics on its own bars (seed fixed in the script).
Decision ONCE at 60 qualifying forward days AND >= 100 filled trades per test: PASS = average net per filled trade > 0 AND beats the random control (per-day mean difference, one-sided
day-clustered sign-flip, 10,000 flips) with p < 0.05 after Benjamini-Hochberg over {H15, H16, H17}. Reported, not part of the pass: fill rate, win %, avg win / loss (in R and %), exit-reason
shares, by month. 'Too early, no conclusion' until then; nothing is adopted from interim numbers. Any option version needs its own registration.
**H16 PULLBACK LIMIT (ideas 2 + 3: regime from the checklist, execution at a value level).** Picks = the H13 picks (checklist v2 >= 4 of 5, top 5 at 07:00 PT; CALL = long, PUT = short).
Level = session VWAP (5-min bars 06:30-07:00 PT) at the close of the bar ending 07:00 PT. If that close is already on the wrong side of the level -> no order. Otherwise a resting limit
at the level (long buy / short sell), live for bars ending 07:05-09:30 PT; filled when a bar's low <= level (long) / high >= level (short). Stop = 0.25 x ATR14 % beyond the fill;
target = 2R (0.50 x ATR14 %) in the trade direction; otherwise flat at 12:45 PT. Reported per filled trade and per pick (unfilled = 0).
**H17 COMPRESSION AT A LEVEL (ideas 1 + 3 + 4).** Scan bars ending 07:00-11:00 PT on all 49 tickers. Setup at the close of bar t: 5-min squeeze ON (orange or red dot) for >= 4 consecutive
closed bars; bias = sign of the last CLOSED 1H squeeze momentum (> 0 long, < 0 short; 0 = none); a level within 0.15 x ATR14 % of the close on the supporting side -- long: a level L with
close - 0.15 x ATR <= L <= close; short: close <= L <= close + 0.15 x ATR; levels = prior-day high, prior-day low, opening-range (06:30-07:00 PT) high and low (the OR levels from 07:00 on).
Entry = close of bar t (before the squeeze fires). Stop = L -/+ 0.10 x ATR14 % (beyond the level); R = |entry - stop|; target = entry +/- 2R; otherwise flat at 12:45 PT. First setup per ticker
per day; at most 5 trades per day, first come first served (ties: smaller distance to the level). Control uses the same R as a multiple of its own ATR.

## Pre-registration 2026-11-30 (PT) -- FORWARD H18: RSI(2) pullback in trend, 5-day hold, SHARES (user: "yes register this"; = SW1 rule S6, 5-day hold, frozen BEFORE its first signal date; forward-only; script `rsi2_fwd.py`, written by the daily run from this text before any date is scored)
Why: the only SW1 rule positive in FIT, CHECK and every year (2024 / 25 / 26), but it missed (q 0.19) and was picked as the best of 21 -> stricter forward bar (p < 0.025).
- Daily bars per ticker from the repo's forward 15-min bars (origin/main data/bars, regular session): open = first bar open, high / low = max / min, close = last bar close
  (history in data/bars from 2026-08-25 gives the SMA50). Split guard: a close-to-open or close-to-close move > 35 % is treated as a data break -> no signal for that ticker for 50 trading days.
- Signal at day t's close (49 live tickers, not SPY / QQQ): RSI(2) (Wilder, as `swing_sw1.py`) and SMA50 of closes. LONG if close > SMA50 and RSI(2) < 10; SHORT if close < SMA50 and RSI(2) > 90.
  No new trade for the same ticker / side while one is open. Qualifying signal dates: 2026-12-01 onward.
- Entry = day t+1 open; exit = close of day t+5 (trading days). net = side x (exit / entry - 1) - 0.10 %; excess = side x (stock return - equal-weight return of the 49 over the same entry / exit window).
- Decision ONCE at the later of 60 qualifying signal dates (trading days) and 100 closed trades (cap: 120 trading days, then decide with what exists and say so).
  PASS = mean net > 0 AND mean excess > 0 AND one-sided block sign-flip on per-signal-date mean excess (blocks of 5 trading days, 20,000 flips) p < 0.025, AND long and short sides not both <= 0 in excess.
  Reported: n, signal dates, win %, avg win / loss, long vs short, by month. 'Too early, no conclusion' until then; nothing adopted from interim numbers. Any option version needs its own registration.

## Descriptive 2026-11-30 (PT) -- what drives intraday direction, and when is it decided? (user: "what are we missing / timing"; NOT a test; script `direction_drivers_desc.py`)
49 tickers + SPY, Schwab 5-min, 2026-03-10..11-20 (~175 days).
- Continuation: the rest of the day follows the early sign 50.0 % (open -> 06:35 / 07:00 / 07:30 / 08:00 / 09:00 PT; corr -0.004..+0.05). (The early part matches the full-day sign 64-83 % only because it is part of it.)
- Market share: SPY explains ~15-17 % of a stock's 5-min / day variance; a stock's day sign = SPY's on 61 % of stock-days.
- SPY itself: gap -> day 55 % same sign (corr +0.09); first 30 min -> rest 50 %; first 30 min -> last 30 min 46 % (corr -0.09); ~179 days, all within noise.
- Relative strength vs SPY (open -> 07:00) -> rest of day: 49.5 % same sign, corr +0.008; no monotone pattern by quintile.
- 15-min -> next 15-min autocorrelation by PT time: -0.09..+0.08 everywhere (mostly slightly negative after 10:30).
Reading: on these 49 liquid names the intraday path after any time point is ~uncorrelated with everything before it in price -- consistent with all ~4M failed price-rule variants.
- Addendum (`size_vs_direction_desc.py`): SIZE is predictable, DIRECTION is not. Open -> 07:00 vs 07:00 -> close: signed-move corr +0.013; |move| corr +0.25; high-low range corr +0.60.
  By 06:30-07:00 range quintile the rest-of-day range rises 1.85 -> 2.55 -> 3.23 -> 4.08 -> 5.63 %, while the rest-of-day sign continues the early sign 50.1 / 50.0 / 48.9 / 49.9 / 51.4 %.
  The screener's inputs (squeeze, ATR rank, opp) find stocks that will MOVE a lot, not which WAY.
- Addendum 2 (`range_vs_atr_desc.py`, 8,691 stock-days): explained share (log scale) of the 07:00 -> close RANGE: ATR14 alone 0.51, + gap 0.52, + 06:30-07:00 range 0.57;
  of the 07:00 -> close |move|: ATR 0.10, + early range 0.11. Rest-of-day range by early-range/ATR quintile: 0.60 / 0.66 / 0.69 / 0.73 / 0.87 x ATR. Most of the range forecast is ordinary volatility
  that option prices already contain; the early range adds a little (wide first half hour -> ~45 % more range later).

## Pre-registration 2026-11-30 (PT) -- FORWARD H19: do the 07:00 PT picks MOVE more than their options price in? (user: "it can predict range ... how can we use this"; frozen BEFORE its first day; no trade, a pricing check; qualifying days 2026-12-01 onward; script `implied_fwd.py`, written by the daily run from this text before any day is scored)
- Picks and implied vol: the paper trader's Drive file `screener_results/paper/picks_YYYY-MM-DD.csv` (NOT paper/test/): every ticker with a kind = ATM row; sigma = its `iv` (annualised, ~7-DTE ATM, logged ~07:01 PT),
  S = `stock_entry`. Rows with missing / non-positive iv or stock_entry are excluded (counted).
- Expected |move| from 07:00 to 12:45 PT under that IV (frozen convention, trading time): E = S x sigma x sqrt((345 / 390) / 252) x sqrt(2 / pi).
- Realized: |close of the 15-min bar ending 12:45 PT (origin/main data/bars) - S|. Ratio = realized / E. Also reported: realized 07:00-12:45 high-low range / (S x sigma x sqrt((345/390)/252)),
  and the ratio by the pick's 06:30-07:00 range / ATR (descriptive).
- Known bias, accepted in advance: a ~7-DTE IV also prices overnight / event variance, so a fairly priced stock should show a ratio somewhat BELOW 1 intraday; the pass therefore requires beating 1.
- Decision ONCE at 60 qualifying days AND >= 200 pick-rows: PASS = mean ratio > 1.0 AND one-sided day-clustered sign-flip on per-day mean (ratio - 1), 10,000 flips, p < 0.05.
  A pass only says the picks' intraday moves beat what the option price implied (a possible long-volatility / straddle idea); it would then need its own option P&L test with real spreads.
  A mean ratio clearly < 1 says the options over-price the picks' intraday moves (reported, no action). 'Too early, no conclusion' until then.

## Descriptive 2026-11-30 (PT) -- Heikin-Ashi candles on 5-min / 15-min bars (user question; NOT a test; script `heikin_ashi_desc.py`, table `results/descriptive/heikin_ashi_2026-11-30.csv`)
49 tickers, Schwab bars 2026-03-10..11-20, signals 07:00-12:00 PT, traded in the new HA colour's direction. 5-min colour flip (n 129,716): next 5 / 15 / 30 min -0.07 / +0.27 / +0.19 bp (0.01 % = 1 bp),
right 48.6-49.4 %; strong flip (no opposite wick, n 24,308): +0.30 / +0.99 / +1.85 bp, right 49.3-50.5 %; 15-min flips: -0.58..+2.2 bp with fit / chk signs flipping. All far below a 5 bp share
round trip and ~600-800 bp option spreads. HA is a smoothed re-drawing of the same OHLC: cleaner-looking trends, later signals, no new information.

## Descriptive 2026-11-30 (PT) -- "top of the Bollinger Band -> drop?" base rates (user example INTC ~$59; NOT a test, no advice; script `bollinger_top_desc.py`)
Daily BB(20, 2), 149 stocks, Schwab daily 2025-09-11..2026-11-25 + repo bars to 11-30. All 42,523 stock-days: next 5 days +0.18 % avg, -6.8 % hit first 42.0 % vs +6.8 % first 43.6 % (20 days).
Closed at / above the upper band (2,539): +5d -0.12 %, down 51.0 %, drop-first 40.8 % vs rise-first 43.4 %; %B >= 1.1 (908): -0.18 %, 41.2 / 43.7 %. Lower band (2,075): +5d +0.90 %, 37.2 / 48.7 %.
INTC at the upper band (29 days, clustered in its rally): +5d +6.4 %, rise-first 66 %. INTC on 2026-11-30 (close 59.12): %B daily 0.65, 1H 0.78, 15-min 0.62 (standard BB(20,2)) -- not at the upper band on these settings.

## Run 2026-11-30 14:26 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`)
No script or rule changed today. H15-H19 qualify from 2026-12-01: `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py` and `implied_fwd.py` will be written from the frozen texts (planted-day tests, committed before scoring) on the first run after that date. Nothing was scored for them today.
Inputs: origin/main data (bars / trades / quotes / live through Nov 30 15:45 ET), Drive Schwab 5-min `schwab5_2026-11` (still ends Nov 25; SPY rows used as the index file for H9 / H11), `paper/trades.csv`, Cell-48 quotes, tradability logs.

**Top-5 direction, forward (frozen; qualifying = after 2026-11-18): 7 days (Nov 19-30), 35 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 p (sign-flip) | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 35 | 37.1 / 25.7 % [23-54] | 31.4 / 34.3 % | 0.049 | 40 / 50 % (30) | 40 / 40 % |
| 08:00 PT | all | 35 | 25.7 / 31.4 % [14-42] | 34.3 / 20.0 % | 0.43 | 33 / 53 % (30) | 40 / 40 % |
| 09:00 PT | all | 35 | 17.1 / 37.1 % [8-33] | 40.0 / 20.0 % | 0.94 | 27 / 53 % (30) | 37 / 40 % |
| 07:00 PT | H7 | 16 | 43.8 / 25.0 % [23-67] | 30.0 / 36.7 % | 0.08 | 47 / 40 % (15) | 38 / 46 % |
| 07:00 PT | H8 | 7 | 0 / 42.9 % [0-35] | 11.1 / 22.2 % | n/a | 0 / 86 % (7) | 25 / 38 % |
Nov 30 alone (OLD live top 5: NBIS, CRWV, NVDA, GOOG CALL; ABBV PUT; none H8; H7 = NVDA): 07:00 PT 3 right (NBIS, NVDA, GOOG) / 1 wrong (CRWV), 1 neither; random 1 / 1.
At 08:00 / 09:00 PT the top 5 is still behind random. The 07:00 p of 0.049 after 7 days is an interim number with no decision attached. It is not a result.

**H13 / H14 (checklist v2; qualifying from 2026-11-23): 5 forward days. Too early, no conclusion (decision at 60 days, i.e. 55 to go).**
H13: 24 picks; P1 right 33.3 % [18-53] / wrong 25.0 %; edge vs baseline +14.9 pt (sign-flip p 0.25); P2 edge +59.7 (n 19).
H14: 18 picks; P1 right 33.3 % [16-56] / wrong 27.8 %; edge +16.9 pt (p 0.28); P2 edge +77.2 (n 13).
H13b (exact v2, 5-min squeeze): still 3 days / 12 picks (41.7 / 8.3 %). **Nov 27 and Nov 30 are pending** because the Schwab 5-min file ends Nov 25.
Nov 30: H13 = H14 = NBIS, CRWV, VRT, ORCL, GOOG (all CALL): 2 right / 2 wrong; same-day baseline +0.36 (an up day).

**H15-H19:** start 2026-12-01 (0 days). **F1-F4: no logger files yet** (`options_flow/` exists, but it is empty).
**H9:** 4 days (Nov 20-25), 3 right-first / 1 wrong-first, 13:00 PT signed mean -0.12 %. **Nov 27 and Nov 30 are waiting for SPY bars** (the newest SPY data is Nov 25). The half-day reading question for Nov 27 is still open.
**H10:** 7 triggers / 3 days (none Nov 27 or Nov 30); P1 42.9 / 14.3 % vs base 28.0 / 28.0. **H11:** GV-A 2 triggers 0 / 0; GV-B 80 / 4 days, P1 63.8 / 18.8 % (-20.3 pt vs same-day same-side base).
35 GV-B candidates (Nov 27 + 30) are waiting for SPY's gap. Too early, no conclusion.

**Forward tally:** 11 forward days (Nov 13-30), 1,318 rows. control_random +0.05 ATR (win 51 %, n 55); screener_top5 -0.00 ATR (win 48 %, n 50; -0.06 vs control).
Only `dot_fire_after_black` (n 15, +0.12) is above control. H1 / H2 / H4: 835 rows, no forward option prices, so they are not testable.

**Real spreads (cumulative).** Cell-48 logger: no new file (Nov 19 + Nov 24 = 2 days, 3,120 quotes, 10 tickers). A ATM 8.8 / 12.5 / 18.2, A delta 12.6 / 16.4 / 22.0, B ATM 6.1 / 9.3 / 12.8, B delta 9.7 / 12.7 / 18.6 % (median / p75 / p90).
By PT slot (median / p90): 06:30-07:30 14.2 / 31.8; 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Zero-bid 0 %.
data/quotes (8 days to Nov 30, 47-49 tickers): entry median A 10.1 % / B 8.6 % (p75 20.2 / 17.3, p90 38.5 / 28.6); +1 h A 8.3 / B 6.6; next day A 10.7 / B 8.6. Joined to forward entries: A 9.7 % (n 129), B 9.3 % (n 131).
Drive tradability logs: not updated since Nov 24. Implication unchanged: ~9-10 % at the ~7-DTE entries, which is the 10 % stress case and about 2x the 5 % base. 8 % covers B (~21 DTE) only after 09:00 PT.

**Paper bench:** `paper/trades.csv` has no new entries since Nov 24 (`picks_2026-11-30.csv` exists; no P0-P8 trade was logged today). New exits: the two Nov 24 RKLB P5 rows closed 2026-11-30 07:01 PT, 'option stop -20 %', at -87.3 % / -92.6 %.
Caveat (bookkeeping, not changed): the paper trader did not run Nov 25-27, so P5's day-2 time stop (Nov 25) was never checked. Its stop filled 4 trading days late. The P5 number is an artifact of the data gap and does not measure the rule. No P8 rows yet.

**Day winners (descriptive only, `research/WINNERS.md`):** Nov 30: H7 (NVDA 1 / 0, +1.00). OLD top 5 3 / 1 (+0.40); H13 = H14 2 / 2 (0); random 1 / 1 (0); no H8, H10 or H9 row; H13b / H11 pending.
Leaderboard (P1 net per signal): H9 +0.50 (4), H11 GV-B +0.45 (80), H13b +0.33 (12), H10 +0.29 (7), H7 +0.19 (16), OLD top5 +0.11 (35), H13 +0.08 (24), H14 +0.06 (18), random -0.03 (35), H8 -0.43 (7). This is a scoreboard only.

**New-data check** (Drive since Nov 27):
- The user's own Colab work: a 'DIRECTIONAL EDGE' notebook writing `directional/` (dir2-dir10 result csvs, `daily_universe.csv.gz`, `earnings_universe.csv`) and `audit/inventory_2026-11-30.csv`. These are not forward streams, so they were not used or tested here.
- Paper `picks_2026-11-30.csv` / `quotes_2026-11-30.csv`; an empty `options_flow/` folder; `bars_5min_schwab/_parts/run.json`. No new 5-min / SPY export.
No credential file was opened.
**Next:** from Dec 1, write and test the H15-H19 scripts and commit them before scoring. H16 / H17 / H13b and H9 / H11 need a fresh Schwab 5-min pull (`colab_schwab_5min_pull.py`; the newest bar is Nov 25, 2 trading days old today) and SPY rows. No PR (nothing is at a decision point).
Files: `research/results/2026-11-30_1426_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Run 2026-12-01 14:32 PT (daily forward run; first H15-H19 day; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`, NEW `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py`, `implied_fwd.py`)
**New scripts (commit 063fc75, pushed BEFORE any H15-H19 day was scored):** `stock_fwd.py` (H15), `pullback_fwd.py` (H16), `compress_fwd.py` (H17), `rsi2_fwd.py` (H18), `implied_fwd.py` (H19), each written from its frozen 2026-11-30 text, each with a `--selftest` on planted synthetic days (H15: 12:45 exit / VWAP-close exit long + short / no 07:00 bar / half day / deterministic control; H16: fill + target, no fill, wrong side at 07:00 = no order, stop in the fill bar, stop + target same bar -> stop, gap through stop -> bar open, 12:45 exit, short mirror; H17: level band long / short, squeeze run < 4, no bias, target, stop + target same bar, gap through stop, 12:45 exit, build_tf on 5-min input; H18: planted RSI(2) dip LONG / spike SHORT, entry t+1 open / exit t+5 close / net / excess arithmetic, 35 % split guard blocks 50 days, pending; H19: E formula, ratio, excluded row, missing day). All pass.
Readings written into the code where the frozen text is silent (documented in the docstrings, none changes a rule): H15 control drawn from all 49 with bars that day (the pick itself can be drawn, as the text says "one random ticker of the same 49"); H16 the target is not credited inside the fill bar (bar order unknown -> conservative, per the "conservative" intrabar heading); H17 if several levels qualify, the nearest; H15 / H16 / H17 half days exit at the last session bar.
`daily_winners.py`: share streams H15-H18 added as a 'shares net %' category (optional trade-file arguments). Bookkeeping only, no rule change.
Inputs: origin/main data (bars / trades / quotes / live through Dec 1 15:45 ET); Drive Schwab `schwab5_2026-11` / `schwab30_2026-11` / `schwab_daily` (refreshed Nov 30 18:45 PT, **newest bar Nov 30; no December 5-min file**; SPY rows used as the index file for H9 / H11); `paper/trades.csv`; Cell-48 quotes (no new file); tradability logs (unchanged since Nov 24).

**Top-5 direction, forward (frozen; qualifying = after 2026-11-18): 8 days (Nov 19-Dec 1), 40 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 p (sign-flip vs same-day same-side random) | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 40 | 32.5 / 30.0 % [20-48] | 32.5 / 37.5 % | 0.24 | 46 / 46 % (35) | 43 / 40 % |
| 08:00 PT | all | 40 | 25.0 / 32.5 % [14-40] | 30.0 / 22.5 % | 0.44 | 40 / 49 % (35) | 46 / 37 % |
| 09:00 PT | all | 40 | 17.5 / 35.0 % [9-32] | 40.0 / 22.5 % | 0.94 | 29 / 51 % (35) | 43 / 37 % |
| 07:00 PT | H7 | 16 | 43.8 / 25.0 % [23-67] | 31.4 / 40.0 % | 0.06 | 50 / 38 % (16) | 40 / 47 % |
| 07:00 PT | H8 | 8 | 0 / 50.0 % [0-32] | 11.1 / 22.2 % | 0.62 | 0 / 86 % (7) | 33 / 33 % |
Dec 1 alone (OLD live top 5: NVDA, BE, MRK CALL; ADBE, XOM PUT; H8 = MRK; no H7): 07:00 PT 0 right / 3 wrong (NVDA, BE, MRK), 2 neither; random 2 / 3. The Nov 30 P1 p of 0.049 is now 0.24.

**H13 / H14 / H13b (checklist v2; qualifying from 2026-11-23): 6 forward days. Too early, no conclusion (decision at 60 days, 54 to go).**
H13: 29 picks; P1 right 27.6 % [15-46] / wrong 27.6 %; edge vs baseline +6.2 pt (p 0.39); P2 edge +36.0 (n 24). Dec 1: QCOM, NKE, XOM PUT; MSTR, BE CALL -> 0 right / 2 wrong (MSTR, BE).
H14: 22 picks; P1 right 31.8 % [16-53] / wrong 22.7 %; edge +22.4 pt (p 0.14); P2 edge +40.7 (n 18). Dec 1: SHOP replaces MSTR / BE -> 1 right (SHOP) / 0 wrong.
H13b (exact v2, 5-min squeeze): Nov 27 + Nov 30 now scored with the refreshed Schwab file -> 5 days / 22 picks, P1 36.4 % [20-57] / 13.6 %, edge +33.2 pt (p 0.06), P2 edge +51.5 (n 22). **Dec 1 pending** (no December 5-min bars).

**H15 (v2 picks as SHARES, VWAP-close exit; from Dec 1): 1 day, 5 trades. Too early, no conclusion (59 days to go).** Avg net -1.04 % per trade (stress -1.09), 1 win / 4 losses, all 5 exited on a VWAP close
(MSTR -2.6 % and BE -2.0 % at 07:15; NKE +0.10 %); random same-side control -0.71 %; per-day difference -0.33 pt. Descriptive, same rule: H14 picks -0.01 %, OLD top 5 -1.05 % (control -1.07).
**H16 / H17 (5-min shares): 0 days scored; Dec 1 PENDING** (5 H16 picks waiting; H17 scan waiting). The newest Schwab 5-min bar is Nov 30 (1 trading day old), so it is not yet stale under the 5-day rule.
**H18 (RSI(2) 5-day shares): 1 signal date, 16 signals (14 SHORT: INTC, GOOG, MRVL, CRWV, XOM, CSCO, KLAC, HOOD, BA, VRT, RKLB, C, SMCI, GLW; 2 LONG: MCD, ABBV), all PENDING until the Dec 8 close.** 0 closed.
**H19 (realized vs implied): 0 qualifying days; Dec 1 MISSING** -- no `paper/picks_2026-12-01.csv` (the paper trader wrote only a 293-byte `quotes_2026-12-01.csv` and closed the Nov 30 position; it made no 07:00 picks).
**F1-F4: no logger files yet** (`options_flow/` is still empty).
**H9:** 5 qualifying days (Nov 20-27; Nov 30 gap +0.11 % = no trade), 4 right-first / 1 wrong-first, 13:00 PT signed mean -0.24 %. **Dec 1 waits for SPY bars.** Nov 27 (half day) is scored by the script's rule (16 bars cut at the 10:00 PT close; 13:00 column = last bar). The reading question stays open, as noted on Nov 27.
**H10:** 7 triggers / 3 days (none Nov 27-Dec 1); P1 42.9 [16-75] / 14.3 % vs base 27.7 / 27.7. **H11:** GV-A 2 triggers 0 / 0; GV-B 107 / 5 days (Nov 27 + 30 added), P1 47.7 [38-57] / 29.9 % (-19.3 pt vs same-day same-side base), P2 61.7 / 34.6 (n 107).
8 Dec 1 GV-B candidates are waiting for SPY's gap. Too early, no conclusion.

**Forward tally:** 12 forward days (Nov 13-Dec 1), 1,443 rows. control_random +0.05 ATR (win 52 %, n 60); screener_top5 -0.01 ATR (win 45 %, n 55; -0.06 vs control). Only `dot_fire_after_black` (n 16, +0.11) is above control. H1 / H2 / H4: 960 rows, no forward option prices, so they are not testable.

**Real spreads (cumulative).** Cell-48 logger: no new file (Nov 19 + Nov 24 = 2 days, 3,120 quotes, 10 tickers). A ATM 8.8 / 12.5 / 18.2, A delta 12.6 / 16.4 / 22.0, B ATM 6.1 / 9.3 / 12.8, B delta 9.7 / 12.7 / 18.6 % (median / p75 / p90).
By PT slot (median / p90): 06:30-07:30 14.2 / 31.8; 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Zero-bid 0 %.
data/quotes (9 days to Dec 1, 47-49 tickers): entry median A 9.8 % / B 8.9 % (p75 20.1 / 17.4, p90 37.6 / 28.3); +1 h A 8.1 / B 7.0; next day A 10.6 / B 8.4. Joined to forward entries: A 9.0 % (n 150), B 9.1 % (n 152).
Drive tradability logs: still not updated since Nov 24. Implication unchanged: ~9-10 % at the ~7-DTE entries. That matches the 10 % stress case and is about 2x the 5 % base; 8 % covers B (~21 DTE) only after 09:00 PT. The share streams (H15-H18) avoid this cost; their 0.05-0.10 % assumption is untested against real fills.

**Paper bench:** new exits for the Nov 30 ORCL entry (07:01 PT). The Colab session missed the 12:45 close, so the position was sold Dec 1 06:39 PT: ATM -26.8 %, d30 -40.0 % for P0 / P1 / P2 / P3 / P7 ('left open overnight'), P4 / P5 (stops).
**P8's first rows** (limit orders, mid-1/4 fills): -26.2 % / -38.5 %. **Caveat (bookkeeping):** an overnight hold the rules did not intend. These rows measure a Colab outage, not the rule sets. No Dec 1 entries (no picks).

**Day winners (descriptive only, `research/WINNERS.md`):** Dec 1: direction H14 (1 / 0, +0.25 per signal); shares H14 picks (-0.01 %). OLD top 5 0 / 3 (-0.60), H13 0 / 2 (-0.40), H8 0 / 1, random 2 / 3 (-0.20); H15 shares -1.04 %.
Leaderboard (P1 net per signal): H9 +0.60 (5), H10 +0.29 (7), H13b +0.23 (22), H7 +0.19 (16), H11 GV-B +0.18 (107), H14 +0.09 (22), OLD top5 +0.03 (40), H13 0.00 (29), random -0.05 (40), H8 -0.50 (8). This is a scoreboard only.

**New-data check** (Drive since Nov 30 14:26 PT), none of it used or tested here:
- The user's 'DIRECTIONAL EDGE' notebook added `directional/` dir11-dir17 results (news, move sizes, levels, pair trades, `dir17_option_days.pkl` 38 MB).
- A new 'others' harness (`others_harness_code/`, `others_data/others_decisions_2026-11-23..30.csv`, `others_volume_results.csv`, `others_hist_results.csv`).
- `cell60_entry_trades.csv` / `cell60_entry_summary.csv`, an option-panel export (`optpanel_2026-07..11`, `panel_contracts_*`), `morning_2026-12-01`, `inventory_2026-12-01.csv`.
- Refreshed Schwab 5 / 15 / 30-min and daily bars through Nov 30.
No credential file was opened.
**Next:** H13b, H16 and H17 need December Schwab 5-min bars, and H9 / H11 need SPY rows for Dec 1. Please re-run `colab_schwab_5min_pull.py` (it should write `schwab5_2026-12` / `schwab30_2026-12`). H19 needs the paper trader to write `picks_YYYY-MM-DD.csv` each morning. H18's first trades close Dec 8. No PR (nothing is at a decision point).
Files: `research/results/2026-12-01_1432_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Registration 2026-12-01 (PT) -- PAPER RULE SET P9: limits AT THE MID (user: "reduce entry spreads by buying a limit buy at the mid point! reduce our costs per trade!!"; frozen before its first live day, 2026-12-02)
Added to `colab_paper_trader.py` as a new rule set. P0-P8 are unchanged: their entry price, limits and exits are byte-for-byte the same paths. The only shared-code change is that a variant may carry its own entry price, which only P9 sets.
A mock test on planted quote paths checked this: P0 exits at the bid, P8 at mid-1/4, P9 at mid or the bid, with P9's entry at the mid.
P9 = P8 with both limits at the mid:
- Entry: buy limit = mid of the 07:00 PT quote. It counts as filled ONLY if a later real quote (5-min checks) shows ask <= that mid within 15 min. Otherwise there is no trade.
  This is conservative: a real mid order can fill without the ask moving (someone sells at mid), but the logger cannot see that, so such fills are not counted.
- Exits: every P0 exit except the +15 % target (already a limit) = sell limit at the mid of the trigger quote. It fills at the next check if bid >= it; otherwise the limit moves to the bid and fills there.
  The option stop (-40 %), +15 % target and +16 % floor are measured from P9's own (mid) entry.
- Cost if both limits fill: ~0 round trip (vs ~0.5 x spread for P8 and ~0.75 x spread for P0). The price: fewer fills, and the fills that happen are likely the ones where the option moved AGAINST us
  (the ask only drops to the old mid when the underlying moves the wrong way). That trade-off is what P9 measures.
Decision only at >= 60 trading days with real P9 trades. Measured: (1) entry fill rate; (2) mean ret per filled trade; (3) paired P9 - P0 on contracts both took
(day-clustered sign-flip, one-sided, alpha 0.10); (4) adverse selection = P0's ret on P9-filled vs P9-unfilled contracts. Descriptive until then ('paper P9' in the winners catalog).
Context: the forward direction tests are still ~coin flip, so a cheaper fill lowers the cost of a trade, but it cannot create an edge that the picks do not have. Live orders remain the user's decision.
Note (Dec 1): the paper trader's Colab session stopped at 06:40 PT (`quotes_2026-12-01.csv` ends 06:40), before the 07:00 picks. That is why Dec 1 has no `picks_` file and H19 has a missing day.

## Registration 2026-12-02 (PT) -- PAPER RULE SET P10: buy at the mid, SELL ONLY AT THE ASK (user: "buy around mid, sell at ask ONLY"; fallback chosen by the user: "bid at 12:45"; frozen before its first live day, 2026-12-02 -- no paper session had started today when it was added)
Added to `colab_paper_trader.py` next to P9 (P9 stays frozen as registered; P0-P9 unchanged, re-checked with the mock test: identical outputs).
- Entry = P9: buy limit at the 07:00 PT mid, filled only if a later real quote's ask is <= it within 15 min; otherwise no trade.
- Exits: P0's triggers (VWAP stop, -40 % option stop, faded hold, +16 % floor, same-day 12:45 close) and the +15 % target (when not held) all post a SELL LIMIT AT THE CURRENT ASK.
  It is filled at a later 5-min check only if the bid has risen to the limit (a buyer paid our price); otherwise it is re-posted at the new ask. If it is still unfilled at 12:45 PT
  (or it was posted at/after 12:45 and is unfilled at the next check, or after a Colab outage at the 12:45 deadline), it is sold at the bid. Nothing is held overnight on purpose.
- Measured at >= 60 trading days with real P10 trades: entry fill rate; share of exits filled at the ask vs forced to the bid; mean ret per filled trade; paired P10 - P9 and P10 - P0
  (day-clustered sign-flip, one-sided, alpha 0.10); the time an exit waits for its ask fill. Descriptive until then ('paper P10').
- Expected trade-off (stated before any data): an ask exit fills only after the option rises about a spread between checks, so stops will usually wait and sell later at a lower price,
  while winners get the extra spread. The test shows which effect is bigger. Live orders remain the user's decision.

## Registration 2026-12-02 (PT) -- PAPER RULE SETS P1m-P7m: P10's execution (buy at the mid, sell only at the ask, bid at 12:45 if unfilled) on every rule set (user: "make that rule apply to all P's"; frozen before their first live day)
Added to `colab_paper_trader.py` as twins. P1m ... P7m = P1 ... P7 with the same picks, filters and exit TRIGGERS, but P10's order handling: buy limit at the 07:00 PT mid (filled only if a later ask <= it
within 15 min), every exit a sell limit at the current ask (filled only when the bid rises to it, re-posted every 5 min, sold at the bid if unfilled at 12:45 PT). P0's twin is P10.
P6m's late-scan entries also wait 15 min for the ask to reach the mid. P7m's daily loss limit counts only filled contracts, marks them against the mid entry, and its forced sale also goes through the ask limit.
P4m / P5m (overnight rule sets) use the same 12:45 bid fallback on whichever day the exit fires.
The originals P0-P9 are NOT changed: their rules were frozen and they already hold live rows. Overwriting them would mix two execution rules inside one record.
Running both lets each rule set be compared with its own mid/ask twin on the same contracts. The mock test re-run on planted quotes gives identical P0 / P8 / P9 / P10 / P7 outputs, and P7m works as described.
Decision for each twin as registered for P10 (>= 60 trading days with real trades; fill rates, ask-fill vs bid-fallback shares, paired twin - original, day-clustered sign-flip, one-sided, alpha 0.10).

## Registration 2026-12-02 (PT) -- PAPER '...g' TWINS: the user's SPY + QQQ opening-gap WINDOW (user: "change this to the other rule i proposed" -> the stated rule "sit out the whole day when SPY or QQQ opens (vs prior close) under 0.5 % or over 5 %"; user chose: add as twins; frozen before their first live day, 2026-12-03)
Every rule set that skips SPY-gap days (>= 1 %) gets a twin with that skip REPLACED by the user's window. The twins are P0g, P2g, P3g, P4g, P6g, P7g, P8g, P9g, P10g, P2mg, P3mg, P4mg, P6mg, P7mg (32 rule sets in total).
A twin enters ONLY when BOTH SPY and QQQ open 0.5-5 % (absolute, either direction) from their prior close, using the Schwab quote's openPrice / closePrice at the 07:00 PT picks and at each late scan.
A missing SPY or QQQ quote means no entry. Everything else is identical to the original.
Originals unchanged: P0-P10 / P1m-P7m keep the frozen 1 % SPY skip (P1, P5 and their twins trade every day), as before. The late scan now runs whenever any of P6 / P6m / P6g / P6mg may enter that day, and only those enter.
Picks files gain a `qqq_gap` column. Mock tests re-run: P0 / P7-P10 / P7m outputs identical; the day filter checked on planted gaps (-0.15 / -0.2: originals trade, twins sit out; 0.7 / 0.6: both; 1.2 / 1.5: twins only; 6 / 1 and a missing quote: twins sit out).
Context stated before any data: the 2026-11-23 history test found SPY-gap days (>= 1 %) the WORST for this setup (-12.1 % per trade vs -5.8 % on other days).
This window keeps those days and drops the calm ones, and it will skip most days, so the twins will collect trades slowly.
Decision per twin: >= 60 trading days with real trades; paired twin vs original on the days both trade, plus each one's mean ret on its own days. Descriptive until then.

## Run 2026-12-02 14:28 PT (daily forward run; first F1-F4 logger day; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`, `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py`, `implied_fwd.py`, NEW `flow_fwd.py`)
**New script (commit 9e2cf24, pushed BEFORE any F signal was scored):** `flow_fwd.py` (F1-F4), written from the frozen 2026-11-30 text when the first logger file (`options_flow/flow_2026-12-02.csv.gz`, 19,220 contracts, 49 tickers + SPY / QQQ) appeared.
Its `--selftest` uses planted synthetic days and checks: F1 top / bottom 20 %, F2 20-day warm-up and a planted put/call spike -> SHORT, F3 needs a prior day and ignores the far expiry, F4 sign and arithmetic, P1 right / wrong-first and the same-day same-side baseline, S5 return and excess, pending without day t+1, and BH. All pass.
Readings written into the code where the frozen text is silent (none changes a rule): 'top / bottom 20 %' = round(0.2 x N) tickers by rank (ties by name; a ticker in both = no signal); a zero OI / zero call volume / flat 20-day history gives no feature; 'mean S5 net > 0.10 %' is read as mean S5 excess > 0.10 %.
Inputs: origin/main data (bars / trades / quotes / live through Dec 2 15:45 ET). Drive Schwab `schwab5_2026-11` / `schwab30_2026-11` / `schwab_daily` were re-saved Dec 2 14:06 PT, but they **still end Nov 30**: there is no December 5-min file. SPY rows were used as the index file. Also used: `paper/trades.csv`, `paper/picks_2026-12-02.csv`, Cell-48 quotes (no new file) and the tradability logs (unchanged since Nov 24).

**Top-5 direction, forward (frozen; qualifying = after 2026-11-18): 9 days (Nov 19-Dec 2), 45 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 p | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 45 | 31.1 / 31.1 % [20-46] | 28.9 / 40.0 % | 0.22 | 40 / 48 % (40) | 45 / 40 % |
| 08:00 PT | all | 45 | 22.2 / 31.1 % [13-36] | 26.7 / 20.0 % | 0.51 | 38 / 48 % (40) | 48 / 38 % |
| 09:00 PT | all | 45 | 17.8 / 33.3 % [9-31] | 37.8 / 20.0 % | 0.94 | 28 / 50 % (40) | 45 / 38 % |
| 07:00 PT | H7 | 20 | 40.0 / 25.0 % [22-61] | 29.7 / 37.8 % | 0.08 | 50 / 38 % (16) | 43 / 46 % |
| 07:00 PT | H8 | 8 | 0 / 50.0 % [0-32] | 10.0 / 20.0 % | n/a | 0 / 88 % (8) | 33 / 33 % |
Dec 2 (OLD live top 5: AMZN, ADBE CALL; NVDA, HOOD, NBIS PUT; no H8): at 07:00 PT, 1 right (NBIS) / 2 wrong (NVDA, HOOD); H7 (AMZN, ADBE, HOOD, NBIS) 1 / 1; random 0 / 3.

**H13 / H14 / H13b (checklist v2; qualifying from 2026-11-23): 7 forward days. Too early, no conclusion (decision at 60 days, 53 to go).**
H13: 34 picks; P1 right 26.5 % [15-43] / wrong 26.5 %; edge vs baseline +5.0 pt (p 0.39); P2 edge +27.1 (n 29). Dec 2: SMCI, HOOD PUT; ADBE, GILD, AMZN CALL -> 1 right (SMCI) / 1 wrong (HOOD).
H14: 27 picks; P1 right 33.3 % [19-52] / wrong 22.2 %; edge +22.4 pt (p 0.10); P2 edge +37.1 (n 22). Dec 2: NBIS replaces AMZN -> 2 right (SMCI, NBIS) / 1 wrong (HOOD).
H13b: unchanged at 5 days / 22 picks, P1 36.4 % [20-57] / 13.6 %, edge +33.2 pt (p 0.06). **Dec 1 and Dec 2 pending** (no December Schwab 5-min bars).

**H15 (v2 picks as SHARES, VWAP-close exit): 2 days, 10 trades. Too early, no conclusion (58 days to go).** Avg net -0.51 % per trade (stress -0.56), 3 wins / 7 losses, 100 % VWAP-close exits; random control -0.44 %; per-day difference -0.08 pt (p 0.75).
Dec 2: +0.02 % avg (SMCI +0.89, HOOD +0.16, GILD -0.14, AMZN -0.27, ADBE -0.57). Descriptive, same rule: H14 picks +0.13 % (9 trades), OLD top 5 -0.54 % (control -0.61).
**H16 / H17 (5-min shares): 0 days scored; Dec 1 + Dec 2 PENDING (2 days).** The newest Schwab 5-min bar is Nov 30 (2 trading days old, so not yet stale under the 5-day rule). The pull re-saved the November files today but wrote no `schwab5_2026-12`.
**H18 (RSI(2) 5-day shares): 2 signal dates, 16 signals (all from Dec 1; Dec 2 gave none new), all PENDING until the Dec 8 close.** 0 closed.
**H19 (realized vs implied): 1 qualifying day (Dec 2), 5 pick rows (SMCI, ADBE, GOOG, MCD, ABBV); Dec 1 missing (no picks file).** Mean ratio 0.71, median 0.45 (realized |12:45 - entry| / IV-expected move). MCD 1.64 and ABBV 1.01; SMCI 0.30, ADBE 0.17, GOOG 0.45. Too early, no conclusion (59 days and >= 195 rows to go).
**F1-F4: 1 logged day (Dec 2).** F1: 20 signals for Dec 3 (LONG NFLX, ACN, MRVL, NVDA, CRWD, APH, ORCL, NBIS, NOW, CRWV; SHORT MRNA, SHOP, BA, MSTR, COIN, BE, ANET, VRT, ADBE, NXPI), all pending. F2 is in warm-up (needs 20 logged days). F3 needs a prior day. F4: 20 tickers net < 0 / 29 net > 0, pending. Too early, no conclusion.
**H9:** 5 qualifying days (unchanged), 4 right-first / 1 wrong-first, 13:00 PT signed mean -0.24 %. **Dec 1 + Dec 2 wait for SPY bars.**
**H10:** 7 triggers / 3 days (none since Nov 24); P1 42.9 [16-75] / 14.3 % vs base 26.8 / 26.8. **H11:** GV-A 2 triggers 0 / 0; GV-B 107 / 5 days, P1 47.7 [38-57] / 29.9 % (-19.3 pt vs same-day same-side base), P2 61.7 / 34.6.
11 Dec 1-2 GV-B candidates (0 GV-A) are waiting for SPY's gap. Too early, no conclusion.

**Forward tally:** 13 forward days (Nov 13-Dec 2), 1,569 rows. control_random +0.04 ATR (win 49 %, n 65); screener_top5 -0.01 ATR (win 43 %, n 60; -0.05 vs control). Only `dot_fire_after_black` (n 20, +0.06) is above control. H1 / H2 / H4: 1,086 rows, no forward option prices, so they are not testable.

**Real spreads (cumulative).** Cell-48 logger: still no new file (Nov 19 + Nov 24 = 2 days, 3,120 quotes). By PT slot (median / p90): 06:30-07:30 14.2 / 31.8; 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Zero-bid 0 %.
data/quotes (10 days to Dec 2): entry median A 9.8 % / B 9.7 % (p75 20.1 / 18.0, p90 37.6 / 27.5); +1 h A 8.0 / B 7.2; next day A 9.8 / B 8.7.
By slot (A / B median): 06:30-07:30 10.6 / 11.5; 07:30-09:00 9.3 / 8.2; 09:00-11:00 8.3 / 7.5; 11:00-13:00 7.3 / 6.6. Joined to forward entries: A 9.4 % (n 170), B 10.0 % (n 173).
Drive tradability logs: unchanged since Nov 24. Implication unchanged: ~9-10 % at the ~7-DTE entries. That is at the 10 % stress case and about 2x the 5 % base; 8 % is reached only after ~09:00 PT.
Today the paper trader also blocked every 07:00 PT pick for 'spread > 8 %' (all 10 pick rows).

**Paper bench:** Dec 2 had no 07:00 entries (all picks had spread > 8 %). P6's late scan entered RKLB at 07:46 PT and was stopped on VWAP at 07:50 PT: ATM -7.2 %, d30 -8.3 %.
The P9 / P10 / P1m-P7m rule sets show no trade rows yet, and the '...g' twins start Dec 3. Bookkeeping only.

**Day winners (descriptive only, `research/WINNERS.md`):** Dec 2: direction H14 (2 / 1, +0.20 per signal); shares H14 picks (+0.23 %); paper P6 (-7.7 %, the only paper rows). H13 and H7 1 / 1, OLD top 5 1 / 2 (-0.20), random 0 / 3 (-0.60); H15 shares +0.02 %.
Leaderboard (P1 net per signal): H9 +0.60 (5), H10 +0.29 (7), H13b +0.23 (22), H11 GV-B +0.18 (107), H7 +0.15 (20), H14 +0.11 (27), OLD top5 0.00 (45), H13 0.00 (34), random -0.11 (45), H8 -0.50 (8). This is a scoreboard only.

**New-data check** (Drive since Dec 1 14:32 PT), none of it used or tested here except the files named above:
- First `options_flow/flow_2026-12-02.csv.gz` (scored above as F1-F4 day 1).
- 'DIRECTIONAL EDGE' notebook outputs: `dir18_orderflow_events` / `dir18_orderflow_direction` / `dir18_trade_summaries.pkl`, `dir19_surge_signals.csv`, and refreshed dir11 / dir16 tables.
- `others_harness_code/` re-saved (adds `others_replay.py`); `morning_2026-12-02`; paper `late_picks_2026-12-02.csv`.
- On main, `data/bars5/` (the repo's own 5-min bars, 58 days through Dec 2). It is not the registered Schwab source for H13b / H16 / H17, so it was not used.
No credential file was opened.
**Next:** H13b, H16 and H17 have 2 pending days, and H9 / H11 need SPY rows for Dec 1-2. The Schwab pull ran today but wrote only November; please re-run `colab_schwab_5min_pull.py` so that it writes `schwab5_2026-12` / `schwab30_2026-12` (check that December is in its month list).
F1 scores from Dec 3; F3 from the Dec 3 file; F2 after 20 logged days. H18's first trades close Dec 8. No PR (nothing is at a decision point).
Files: `research/results/2026-12-02_1428_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Note 2026-12-03 (PT) -- paper test moves to GitHub Actions (user: "I need it to start automatically every day before market open. It cant rely on me"; user chose: GitHub, repo public again)
PR #9 (branch `paper-auto` -> main, the user merges) adds `.github/workflows/paper.yml` + `paper/run_daily.py` + `paper/schwab_client.py` (read-only REST adapter; repo secrets).
The workflow runs the frozen Colab cells from research-log UNCHANGED (patches: no Drive, output to branch `paper-data`, 5 h 35 min cap per job with resume from positions.json).
It runs the snapshot before 06:25 PT, the paper trader 05:50-13:05 PT, and the options logger after 13:05 PT, on NYSE trading days. No rule changed.
**Data location from the first Actions run on:** branch `paper-data` (`paper/trades.csv`, `positions.json`, `picks_*.csv`, `quotes_*.csv`; `morning/`; `options_flow/flow_*.csv.gz`).
It was seeded with Drive's trades.csv / positions.json as of Dec 2 (4 positions open: CRWV / RKLB late-scan puts). Earlier per-day files stay on Drive.
The daily forward run should read `paper/` and `options_flow/` from `paper-data` (`git fetch origin paper-data`), and fall back to Drive for days before the switch.
Dec 3: no paper session (in the new notebook the trader cell sat below the logger, and the weekly-pull guard stopped 'Run all'). Bookkeeping: Dec 3 is a missing paper / H19 day, not a zero.
Weekly Schwab re-login remains manual (Schwab expires the refresh token after 7 days): update the repo secret SCHWAB_REFRESH_TOKEN.

## Note 2026-12-03 (PT) -- data source for H9 / H11 / H13b / H16 / H17 and F1-F4 moves from the Colab pulls to an automatic GitHub pull (user: "I need pulls and runs done automatically"; recorded BEFORE any pending Dec 1-2 day of these streams was scored)
New workflow `research_pull.yml` + `tester/research_pull.py` (PR #10 to main, the user merges it) pulls the same Schwab data after every close: 5-min / 30-min / daily bars for the 49 + SPY / QQQ and the option chains. It uses the same API, the same regular-session filter and the same columns as `colab_schwab_5min_pull.py` / `colab_options_flow_logger.py`.
Its output is in origin/main `data/research/`. `python -I tester/research_pull.py assemble data/research <dir>` rebuilds the Drive-style files the forward scripts read, so no frozen rule or script changes.
Offline check: with a mocked API fed from the real Colab files, the assembled 5-min and daily rows equal the Colab rows, the flow rows equal `flow_2026-12-02`'s rows, and H9 / H13b / H16 / H17 run unchanged.
Use: forward days from 2026-12-01 are scored from the repo files once they exist. Drive `bars_5min_schwab/` and `options_flow/` are used only to fill a day the repo lacks; the two sources are never mixed for one day.
Not automated: the paper trader and the morning snapshot stay in Colab. Schwab's 7-day refresh token still needs a weekly re-authorisation (secret `SCHWAB_REFRESH_TOKEN`).

## Registration 2026-12-03 (PT) -- FORWARD OPTIMIZATION (FO): a self-tuning, walk-forward model over every screener-lab tester (user: "build your own test model ... correlations within the winners and the losers ... keep automatically optimizing ... weed out testers that keep failing ... all Charles Schwab data ... 5 min entries on all the testers"; plus "a daily win rate metric with an avg profit metric")
FO is a separate track. The frozen forward streams (top 5, H7-H19, F1-F4, Stage C) and the paper bench are unchanged.
- **Data, Schwab only:** 5-min regular-session bars (Drive archive 2026-03-10 .. 2026-12-02 from the user's Schwab pull; from 2026-12-03 the repo's automatic Schwab pull).
  15-min and 1-hour bars are built from them; this is exact, and checked: all 39,108 November 30-min bars built from 5-min equal Schwab's own 30-min bars.
- **Testers:** `research/fo/fo_build.py` replays all 26 testers in `tester/variants.py` (unchanged rules) on those bars. It also reads the 5-min chart at each entry:
  squeeze / fired / coil, momentum colour and run, ribbon, price vs ribbon, VWAP distance, move since the open, last 30 min, relative volume, SPY / QQQ gap and move.
  Outcomes use a **5-min entry** (the next 5-min open after the 15-min signal) on shares: drift at +30 / 60 / 120 min, the 12:45 PT close, first-touch of +/-0.3 ATR, and the 2-hour net after a 0.05 % cost.
- **Model:** `research/fo/fo_model.py`, gradient-boosted trees on those reads plus which testers picked the trade. It may be re-tuned every day, but **the model that decides day d is trained only on days before d**.
  Its threshold is chosen on the last 25 % of the training days. History is replayed walk-forward (refit every 5 days, first decision after 40 days). From 2026-12-03 it is refit every day.
- **Daily metric (user request):** `research/fo/out/fo_live_ledger.csv`, append-only. Per day: all tester trades (n, win %, avg net %) vs the FO-selected trades (n, win %, avg net %), the trades taken and the model version.
  Rows already written are never rewritten. `fo_daily.csv` holds the replayed walk-forward days with running and 20-day win % / avg net.
- **Weeding rule (set now, before any live FO day):** on out-of-sample trades, a tester with >= 60 trades whose upper 95 % bound of avg net is < 0 = RETIRE candidate; avg net < 0 = WATCH; else KEEP.
  Removing a tester from the live scan stays the user's decision (a PR to main).
- **Goal and caveat:** the target is net profit per trade, not win rate alone. A win rate can be raised by taking tiny wins and big losses, so both numbers are shown together.
  All results are shares on real Schwab prices; option trades add ~9-10 % spreads at ~7 DTE.

### First result (walk-forward replay, 126 out-of-sample days 2026-06-04 .. 2026-12-02; 6,490 unique tester trades)
- **All tester trades:** win 46.2 %, avg -0.075 % per trade (2 h, shares, after cost); +/-0.3 ATR right-first 25.8 % vs wrong-first 26.0 % = coin flip.
- **FO-selected:** 1,663 trades on 100 days, win 47.7 %, avg -0.014 %. Per day it is +0.06 pt better than all trades (sign-flip p 0.33, not significant).
  First half -0.06 % (win 45.1 %), second half +0.01 % (49.1 %). **Not profitable yet, no edge proven.**
- **Testers** (out-of-sample, raw):
  - Best: hot_fire_hiatr +0.11 % (win 50.1 %, n 547), mom_run_3plus +0.03 %, dot_fire_after_hot +0.02 %. None is significant.
  - RETIRE candidates: time_0945-1030 -0.18 %, score_70 -0.17 %, mom_run_2 -0.17 %, dot_compressing_hot -0.16 %, time_1300-1500 -0.09 %.
  - **dot_fire_after_black: -0.18 %, win 38.3 % (n 167) on six months of Schwab bars.** Its positive forward tally (n 20) was one lucky day.
  - The 7 exit_* testers and score_setup_70 share the same entries, so they are identical on this 2-hour measure.
- **Winners vs losers** (stable in both halves; descriptive, not yet a rule):
  - Mild SPY up-gap (+0.17 to +0.44 %): +0.19 % per trade, win 51.8 %.
  - SPY down-gap <= -0.35 %: -0.23 %, win 42.8 %.
  - QQQ down-gap <= -0.72 %: -0.19 %.
  - 15-min squeeze orange at entry: -0.21 %, win 42.8 %.
  - A 2-bar momentum run: -0.17 %.
  - A fresh fire (1-4 bars): +0.02 %.
  - Entries in the 06:30-07:00 PT slot are worst (-0.15 %, wrong-first 39.9 % vs right-first 32.9 %).
Files: `research/fo/fo_rows.csv.gz` (20,647 tester entries with 5-min reads), `research/fo/out/` (fo_daily, fo_trades, fo_testers, fo_insights, fo_timeslots).

## Run 2026-12-03 14:40 PT (daily forward run; first day on the automatic Schwab pull; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`, `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py`, `implied_fwd.py`, `flow_fwd.py`)
**Data.** No research_pull run had happened after 13:05 PT (only a 09:09 PT backfill), so this run started one by workflow_dispatch at 14:24 PT. It succeeded at 14:27 PT: `schwab5_2026-12-03` (3,978 bars, 51 tickers, 06:30-12:55 PT), `schwab30_`, `daily_`, and `options_flow/flow_2026-12-03` (22,038 contracts, 51 tickers).
`research_pull.py assemble` gave Schwab 5-min days 2026-09-29 .. 2026-12-03 from the repo. Dec 1-3 were scored from the repo only. Flow: Dec 2 from Drive (the only copy), Dec 3 from the repo; one source per day.
Other inputs: origin/main data through the Dec 3 settle; `paper/trades.csv` (paper-data = Drive copy, unchanged since Dec 2); `picks_2026-12-02` (no Dec 3 picks file); Cell-48 quotes (still Nov 19 + Nov 24); tradability logs (unchanged since Nov 24). All selftests pass.
Bookkeeping only: `daily_winners.py` now also reads `flow_fwd.py`'s signals csv and lists F1-F3 as their own category, 'direction (options flow)'. No rule changed.

**Top-5 direction, forward (frozen; qualifying after 2026-11-18): 10 days, 50 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 p | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 50 | 28.0 / 30.0 % [17-42] | 28.0 / 42.0 % | 0.15 | 42 / 47 % (45) | 44 / 42 % |
| 08:00 PT | all | 50 | 20.0 / 32.0 % [11-33] | 28.0 / 22.0 % | 0.56 | 38 / 49 % (45) | 47 / 38 % |
| 09:00 PT | all | 50 | 18.0 / 32.0 % [10-31] | 40.0 / 18.0 % | 0.97 | 29 / 51 % (45) | 44 / 38 % |
| 07:00 PT | H7 | 24 | 33.3 / 25.0 % [18-53] | 28.6 / 40.5 % | 0.05 | 50 / 40 % (20) | 43 / 46 % |
| 07:00 PT | H8 | 10 | 0 / 40.0 % [0-28] | 16.7 / 16.7 % | n/a | 0 / 88 % (8) | 40 / 30 % |
Dec 3 (all PUT: C, UBER, MS, GILD, CRWV): at 07:00 PT, 0 right / 1 wrong (CRWV); H7 (C, MS, GILD, CRWV) 0 / 1; H8 (UBER, GILD) 0 / 0; random 1 / 3.

**H13 / H14 / H13b (checklist v2; qualifying from 2026-11-23): 8 forward days. Too early, no conclusion (decision at 60 days, 52 to go).**
- H13: 39 picks; P1 right 25.6 % [15-41] / wrong 25.6 %; edge vs baseline +8.7 pt (p 0.29); P2 edge +20.2 (n 34). Dec 3: C, BKNG, MS, CRWV PUT; HPE CALL -> 1 right (HPE) / 1 wrong (CRWV).
- H14: 32 picks; P1 right 28.1 % [16-45] / wrong 25.0 %; edge +21.5 pt (p 0.07); P2 edge +33.9 (n 27). Dec 3: C, BKNG, MS, CRWV, BE PUT -> 0 / 2.
- H13b: Dec 1-3 now scored from the repo bars (3 pending days cleared). 37 picks; P1 right 29.7 % [17-46] / wrong 16.2 %; edge +29.0 pt (p 0.02); P2 edge +40.5 (n 32). Dec 3: GOOG, C, CRWV, BE, BKNG PUT -> 0 / 2.
- H13b's p is below 0.025, but on 8 of 60 days. That is not a decision and not a pass.

**H15-H18 shares.** All are too early, no conclusion (57 days to the decision).
- **H15** (v2 picks, VWAP-close exit): 3 days, 15 trades. Avg net -0.41 % (stress -0.46), win 27 %; random -0.21 %; per-day difference -0.20 pt (p 0.88). Dec 3: -0.21 %.
  Descriptive, same rule: H14 picks -0.00 % (14 trades); OLD top 5 -0.41 % (control -0.55).
- **H16** (pullback limit), first scoring of Dec 1-3: 15 picks, 4 filled (27 %), 9 with no order (wrong side at 07:00). Filled avg +1.12 % (stress +1.07), win 2 / 4; per pick +0.30 %; control fills +1.52 %; per-day difference +0.25 pt (p 0.50). 4 of the >= 100 fills needed.
- **H17** (compression at a level), first scoring: 3 days, 15 trades. Avg +0.46 % (stress +0.41), win 53 %, target 33 % / stop 47 %; control +0.32 %; per-day difference +0.14 pt (p 0.37).
- H16 / H17: 0 pending days. The newest Schwab 5-min bar is today.
- **H18** (RSI(2), 5 days): 3 signal dates, 17 signals (16 on Dec 1, GILD LONG on Dec 3), all pending. The first trades close at the Dec 8 close.
**H19** (realized vs implied): unchanged at 1 qualifying day (Dec 2), 5 rows; mean ratio 0.71, median 0.45. Dec 1 and Dec 3 are missing (no picks file; no paper session ran Dec 3). Too early, no conclusion (59 days and >= 195 rows to go).
**F1-F4: 2 logged days (Dec 2 Drive, Dec 3 repo).**
- F1: 40 signals; 20 scored (Dec 2 flow -> Dec 3): P1 right 35 % / wrong 45 %, edge -10 pt. 20 pending for Dec 4 (LONG MSTR, COIN, NFLX, IBM, NBIS, ...).
- F2: warm-up (needs 20 logged days).
- F3: first 20 signals (Dec 2 -> Dec 3 change), pending.
- F4: Dec 2 net < 0 20 tickers (hit 75 %) vs net > 0 29 (hit 55 %), two-proportion p 0.08. Dec 3's 49 are pending.
- Too early, no conclusion (58 signal days to go).
**H9:** 7 qualifying days, 5 right-first / 2 wrong-first; 13:00 PT signed mean -0.12 %.
- Dec 1 (gap +0.47 %, SHORT) was wrong-first. Dec 2 (gap -0.16 %) did not qualify. Dec 3 (gap -0.77 %, LONG) was right-first, +0.81 % at 13:00 PT. SPY rows now come from the repo pull.
**H10:** 7 triggers / 3 days (none since Nov 24); P1 42.9 [16-75] / 14.3 %. **H11:** GV-A 2 triggers 0 / 0. GV-B 122 / 7 days: P1 45.1 [37-54] / 29.5 %, -15.5 pt vs base; P2 61.4 / 32.5. No candidates are waiting for SPY. Too early, no conclusion.

**Forward tally:** 14 forward days (Nov 13-Dec 3).
- control_random +0.03 ATR (win 47 %, n 70); screener_top5 -0.02 ATR (win 43 %, n 65; -0.05 vs control).
- Only `dot_fire_after_black` (n 21, +0.05, +0.02 vs control) is above control.
- H1 / H2 / H4: 1,212 rows, no forward option prices, so they are not testable.

**Real spreads (cumulative).**
- Cell-48 logger: no new file (Nov 19 + Nov 24 = 2 days, 3,120 quotes). By PT slot (median / p90): 06:30-07:30 14.2 / 31.8; 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Zero-bid 0 %.
- data/quotes (11 days to Dec 3): entry median A 9.7 % / B 9.8 % (p75 19.8 / 18.2, p90 37.6 / 28.1); +1 h A 7.9 / B 7.3; next day A 9.8 / B 9.0.
- By slot (A / B median): 06:30-07:30 10.3 / 12.0; 07:30-09:00 9.3 / 8.5; 09:00-11:00 8.2 / 7.9; 11:00-13:00 7.3 / 6.6. Joined to forward entries: A 9.3 % (n 190), B 10.3 % (n 193).
- Tradability logs unchanged.
- Implication unchanged: ~9-10 % at the ~7-DTE entries, at the 10 % stress case and ~2x the 5 % base. 8 % is reached only after ~09:00 PT.

**Paper bench:** no Dec 3 session (missing day, not zero). PR #9 (Actions paper trader) is still open and unmerged, so `paper.yml` is not active. trades.csv is unchanged, and P9 / P10 / P1m-P7m / '...g' have no rows. Bookkeeping only.
**Day winners (descriptive only, `research/WINNERS.md`):**
- Dec 3: direction H9 (SPY LONG, 1 / 0); shares H16 (HPE CALL fill, +1.45 %), then H17 +1.08 % (5 trades); no paper.
- H13 1 / 1, H11 GV-B 2 / 2, H13b / H14 0 / 2, OLD top 5 0 / 1, random 1 / 3; F1 7 / 9 (own category).
- Leaderboard (P1 net per signal): H9 +0.43 (7), H10 +0.29 (7), H11 GV-B +0.16 (122), H13b +0.14 (37), H7 +0.08 (24), H14 +0.03 (32), H13 0.00 (39), OLD top 5 -0.02 (50), random -0.14 (50), H8 -0.40 (10). This is a scoreboard only.
**New-data check** (Drive since Dec 2 14:28 PT; not used or tested):
- 'DIRECTIONAL EDGE' notebook re-run 08:04-08:29 PT: dir2-dir19 tables re-saved, incl. `daily_universe.csv.gz`, dir17 pair trades and dir18 / dir19.
- `inventory_2026-12-03.csv`; `paper_trader_daily.ipynb` edited.
- Drive Schwab monthly files `schwab5_2026-12` / `schwab30_2026-12` / `schwab15_2026-12` appeared Dec 2 15:45 PT. Not needed: the repo pull covers Dec 1-3, and the two sources were not mixed.
No credential file was opened.
**Automatic pull:** OK today after a manual dispatch. The scheduled post-close run had not fired by 14:24 PT; the cron may have been late, or it may not run on its own yet. Check tomorrow.
**Next:** F1 Dec 3 signals and F3 score on Dec 4; H18's first trades close on Dec 8; H19 needs the paper trader to run (merge PR #9 or run Colab). No PR (nothing is at a decision point).
Files: `research/results/2026-12-03_1440_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/scripts/daily_winners.py`.

## Run 2026-12-04 14:30 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`, `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py`, `implied_fwd.py`, `flow_fwd.py`; same arguments as Dec 3)
**Data.** Again no scheduled research_pull had run after the close by 14:24 PT. The cron slots are 12:40 / 13:40 / 14:40 PT. The only scheduled run in the last day fired at 02:25 PT and was gated off, so GitHub is firing the schedule hours late.
This run started one by workflow_dispatch at 14:24 PT, and it succeeded at 14:27 PT: `schwab5_2026-12-04` (3,978 bars, 51 tickers, 06:30-12:55 PT), `schwab30_`, `daily_`, and `options_flow/flow_2026-12-04` (22,386 contracts, 51 tickers).
`assemble` gave 48 Schwab 5-min days through Dec 4. Flow: Dec 2 from Drive (the only copy), Dec 3-4 from the repo, one source per day.
Other inputs: origin/main data through Dec 4; paper `trades.csv` (Drive = paper-data, unchanged since Dec 2); `picks_2026-12-02` only; Cell-48 quotes (Nov 19 + Nov 24); tradability logs (unchanged since Nov 24). All selftests pass.

**Top-5 direction, forward (frozen; qualifying after 2026-11-18): 11 days, 55 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 p | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 55 | 30.9 / 27.3 % [20-44] | 30.9 / 38.2 % | 0.14 | 40 / 46 % (50) | 44 / 44 % |
| 08:00 PT | all | 55 | 18.2 / 36.4 % [10-30] | 29.1 / 21.8 % | 0.77 | 36 / 48 % (50) | 50 / 36 % |
| 09:00 PT | all | 55 | 20.0 / 29.1 % [12-32] | 41.8 / 16.4 % | 0.97 | 32 / 50 % (50) | 50 / 34 % |
| 07:00 PT | H7 | 26 | 38.5 / 23.1 % [22-58] | 31.1 / 37.8 % | 0.03 | 46 / 38 % (24) | 43 / 48 % |
| 07:00 PT | H8 | 13 | 15.4 / 30.8 % [4-42] | 21.4 / 14.3 % | n/a | 0 / 80 % (10) | 50 / 25 % |
Dec 4 (SPCX, BE, MRVL, SMCI PUT; TJX CALL): at 07:00 PT, 3 right (BE, MRVL, SMCI) / 0 wrong. H7 (BE, MRVL) 2 / 0; H8 (SPCX, BE, SMCI) 2 / 0; random 3 / 0. Puts broadly worked on a down day, and the random control did just as well.

**H13 / H14 / H13b (checklist v2; qualifying from 2026-11-23): 9 forward days. Too early, no conclusion (decision at 60 days, 51 to go).**
- H13: 44 picks; P1 right 29.5 % [18-44] / wrong 27.3 %; edge vs baseline +10.4 pt (p 0.22); P2 edge +21.2 (n 39). Dec 4: COHR, BE, MRVL, RKLB PUT; NFLX CALL -> 3 / 2.
- H14: 37 picks; P1 right 32.4 % [20-49] / wrong 27.0 %; edge +21.7 pt (p 0.05); P2 edge +29.6 (n 32). Dec 4: same five names -> 3 / 2.
- H13b: 42 picks; P1 right 33.3 % [21-48] / wrong 19.0 %; edge +28.3 pt (p 0.01); P2 edge +35.9 (n 37). Dec 4: RKLB, HPE, PLTR, BE PUT; NFLX CALL -> 3 / 2.
- H13b's p is below 0.025 on 9 of 60 days. That is not a decision and not a pass.

**H15-H18 shares.** All are too early, no conclusion (56 days to the decision).
- **H15** (v2 picks, VWAP-close exit): 4 days, 20 trades. Avg net -0.31 % (stress -0.36), win 35 %; random -0.27 %; per-day difference -0.04 pt (p 0.57). Dec 4: +0.00 % (BE +0.74, MRVL +0.37, COHR -0.83).
  Descriptive, same rule: H14 picks -0.00 % (19 trades); OLD top 5 -0.22 % (control -0.53, per-day difference +0.31, p 0.06).
- **H16** (pullback limit): 4 days, 20 picks, 7 filled (35 %), 11 with no order. Filled avg +0.87 % (stress +0.82), win 4 / 7; per pick +0.31 %; control fills +1.79 %; per-day difference -0.00 pt (p 0.56). 7 of the >= 100 fills needed.
  Dec 4: RKLB hit the target (+3.92 %), MRVL +0.09 % (12:45 close), COHR stopped (-2.38 %).
- **H17** (compression at a level): 4 days, 20 trades. Avg +0.31 % (stress +0.26), win 50 %, target 35 % / stop 50 %; control +0.18 %; per-day difference +0.13 pt (p 0.31).
  Dec 4: -0.16 % (BA and IBM targets, CRWD / XOM / NOW stops).
- H16 / H17: 0 pending days. The newest Schwab 5-min bar is today.
- **H18** (RSI(2)): 4 signal dates, 17 signals, all pending (no new signal on Dec 4). The first trades close at the Dec 8 close.
**H19** (realized vs implied): unchanged at 1 qualifying day (Dec 2), 5 rows; mean ratio 0.71, median 0.45. Dec 1, 3 and 4 are missing (no picks file; no paper session ran). Too early, no conclusion (59 days and >= 195 rows to go).
**F1-F4: 3 logged days (Dec 2 Drive, Dec 3-4 repo).**
- F1: 60 signals; 40 scored. P1 right 40 % / wrong 45 %, edge -5 pt (p 1.0). Dec 3 -> Dec 4: 9 / 9. 20 pending for Dec 7.
- F2: warm-up (needs 20 logged days).
- F3: first 20 scored (Dec 2 -> 3 change, Dec 4 outcome): right 65 % / wrong 25 %, edge +40 pt. 20 pending.
- F4: 98 scored. Net < 0: 39 tickers, hit 76.9 %. Net > 0: 59 tickers, hit 61.0 %. Two-proportion p 0.05. Dec 4's 49 are pending.
- Too early, no conclusion (57 signal days to go).
**H9:** 8 qualifying days, 5 right-first / 3 wrong-first; 13:00 PT signed mean -0.21 %. Dec 4 (gap -0.67 %, LONG) was wrong-first, -0.82 % at 13:00 PT.
**H10:** 7 triggers / 3 days (none since Nov 24); P1 42.9 [16-75] / 14.3 %.
**H11:** GV-A 2 triggers, 0 / 0. GV-B 140 / 8 days: P1 50.7 [43-59] / 27.1 %, -5.3 pt vs base; P2 59.0 / 33.6 (n 122). Dec 4: 18 PUT triggers, 16 / 2. Too early, no conclusion.

**Forward tally:** 15 forward days (Nov 13-Dec 4).
- control_random +0.03 ATR (win 48 %, n 75); screener_top5 -0.03 ATR (win 41 %, n 70; -0.06 vs control).
- Only `dot_fire_after_black` (n 22, +0.05, +0.02 vs control) is above control.
- H1 / H2 / H4: 1,333 rows, no forward option prices, so they are not testable.

**Real spreads (cumulative).**
- Cell-48 logger: no new file (2 days, 3,120 quotes). By PT slot (median / p90): 06:30-07:30 14.2 / 31.8; 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Zero-bid 0 %.
- data/quotes (12 days to Dec 4): entry median A 9.5 % / B 9.9 % (p75 18.8 / 18.4, p90 36.8 / 28.6); +1 h A 7.7 / B 7.5; next day A 9.7 / B 9.3.
- By slot (A / B median): 06:30-07:30 9.9 / 12.3; 07:30-09:00 9.2 / 8.6; 09:00-11:00 8.0 / 8.2; 11:00-13:00 7.7 / 6.7. Joined to forward entries: A 9.3 % (n 206), B 10.4 % (n 210).
- Implication unchanged: ~9-10 % at the ~7-DTE entries, at the 10 % stress case and ~2x the 5 % base. 8 % is reached only after ~09:00 PT.

**Paper bench:** no Dec 4 session (missing day, not zero). There is no new picks file, trades.csv is unchanged, and PR #9 (Actions paper trader) is still open, so `paper.yml` is not active. P9 / P10 / P1m-P7m / '...g' have no rows.
**Day winners (descriptive only, `research/WINNERS.md`):**
- Dec 4 direction: H7 (BE / MRVL PUT, 2 / 0). Next were H11 GV-B (+0.78, 16 / 2) and H8 (+0.67), then OLD top 5 and random (both 3 / 0). H13 / H14 / H13b were 3 / 2 each, and H9 0 / 1.
- Dec 4 shares: H16 +0.54 % (3 fills); F3 13 / 5 (own category).
- Leaderboard (P1 net per signal): H10 +0.29 (7), H9 +0.25 (8), H11 GV-B +0.24 (140), H7 +0.15 (26), H13b +0.14 (42), H14 +0.05 (37), OLD top 5 +0.04 (55), H13 +0.02 (44), random -0.07 (55), H8 -0.15 (13). This is a scoreboard only.
**New-data check** (Drive since Dec 3 14:40 PT; not used or tested):
- 'DIRECTIONAL EDGE' notebook re-run 08:17-08:30 PT: dir2-dir17 tables and `daily_universe.csv.gz` re-saved.
- `inventory_2026-12-04.csv`.
- Nothing new under paper/, schwab_quotes/ or options_flow/.
No credential file was opened.
**Automatic pull:** OK after a manual dispatch for the second day running. Scheduled post-close runs are not arriving in time, so each daily run still has to dispatch.
**Next:** F1 Dec 4 signals and F3 score on Dec 7; H18's first trades close on Dec 8; H19 needs the paper trader to run (merge PR #9 or run Colab). No PR (nothing is at a decision point).
Files: `research/results/2026-12-04_1430_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`.

## Note 2026-12-07 07:52 PT -- first unattended paper run (GitHub Actions run 47859371119, started by hand after PR #9 was merged at 07:51 PT; the repo is public)
The live Schwab check passed: quotes, chains and 5-min history all answered, and the first push to `paper-data` came at 08:02 PT. From Dec 8 the scheduled triggers (05:05-06:45 PT) start it before the 07:00 picks.
Dec 7 picks were logged but NOT entered ('started too late', by design). Paper days Dec 3 and Dec 4 are missing (the trader did not run), not zeros.
**Outage artifacts (bookkeeping, not rule results):** the Dec 2 late-scan positions were closed only on Dec 7 at 07:54 PT, after 5 days without a session.
P6 CRWV PUT ATM +50.2 % / d30 +60.7 % ('left open overnight'). P6m RKLB PUT -8.0 % / -8.8 % (its Dec 2 ask limit filled). P6m CRWV was still closing at the next check.
These rows measure the outage, not P6 / P6m. The daily run should report them separately, or flag them, when it scores the paper bench.

## Registration 2026-12-07 (PT) -- PAPER '...w' TWINS: entries until 10:00 PT (user: "i would like all strategies to look and execute trades to their likeliness and stop entries at 10am"; twins as before; frozen before their first live day, 2026-12-08)
Every rule set that enters at 07:00 PT gets a twin, 28 in all: P0w-P5w, P7w-P10w, P1mw-P5mw, P7mw, and the g twins' w versions. That makes 60 rule sets.
- At 07:00 PT the twin takes the same top-5 picks as its original. If the session starts after 07:15, the twin still enters the current top 5 until 10:00; the originals do not.
- At every 15-min bar close from 07:15 to 10:00 PT the twin enters each ticker in the current v2 top 5 that the w family has not entered that day. A 07:00 pick rejected then (e.g. spread > 8 %) is re-checked at each scan.
- The twin uses the same contract filters (spread <= 8 %, IV < HV20, its own day filter), the same execution and the same exits as its original. No entries after 10:00 PT; exits unchanged.
- The originals are unchanged: they enter at 07:00 only. P6 keeps its frozen late scan (07:15-09:30, at most 2 new tickers not picked that day).
The late scan now runs to 10:00 for the twins only; the session's idle break moved from 09:35 to 10:05, which changes no entry or exit.
Checked on a simulated clock: at 07:00, originals + twins enter; at 07:30, P6 takes 2 new names and the twins all new names; at 09:45 the twins only; at 10:15 none; a 07:53 start lets the twins only enter.
The earlier mock tests (P0 / P7-P10 / P7m) give identical outputs.
Context stated before any data: forward top-5 right-first so far falls with later entry (07:00 31 %, 08:00 22 %, 09:00 18 %), so later entries are not expected to help. The twins measure that directly.
H19 uses only picks logged by 07:15 PT (later-start picks files are excluded, as registered: the 07:00 entry).

## Registration 2026-12-07 (PT) -- PAPER '...f' TWINS: FAST entries, checklist on 5-min bars rescanned every 5 min (user: "our entries and using the 15 min chart is what is making us lose on trades ... this has to change", "15 min is too slow for entries"; frozen before their first live day, 2026-12-08)
Every 07:00 rule set gets a twin, 28 in all (originals, m twins, g twins: P0f-P5f, P7f-P10f, P1mf-P5mf, P7mf, P0gf ... P7mgf). That makes 88 rule sets.
**Entry signal:** checklist v2 one timeframe faster.
- The signal chart is 5-min (ribbon, momentum, squeeze / fire, compression; was 15-min), and the trend chart is 15-min (price vs ribbon, momentum; was 1H). The squeeze step stays 5-min.
- Scored and ranked exactly like v2: >= 4 of 5, gap <= 1 ATR, opp, at most 2 per sector, top 5. Only CLOSED 5-min bars are used.
**Scans:** at every 5-min bar close from 06:45 to 10:00 PT, the twin enters each ticker in that 5-min top 5 that the f family has not entered that day. A rejected contract (spread / IV) is re-checked at the next scan.
Contract filters, day filter, execution and exits are the same as its original. No entries after 10:00 PT. The originals and all earlier twins are unchanged; f twins never enter through the 07:00 picks or the late scan.
Checked: the real indicator code ran on synthetic 5-min data (~16 s per rescan of 49 tickers, inside the 5-min loop). On a simulated clock, f entries happen only through the fast scan and each ticker is entered once per day.
The earlier mock tests (P0 / P7-P10 / P7m) give identical outputs.
Context stated before any data (from the 2026-11-19 history tests): the same indicators on 5-min bars fired at the same median time and caught ~0.1-0.2 % more of the move, with direction no better (0 of 6 passed).
The forward twin pair (f vs original, on the same days) is the deciding comparison. Report per pair: trades / day, mean ret per trade, total ret per day, and the move from the open to entry ('lateness').

## Registration 2026-12-07 (PT) -- PAPER '...c1 / c2 / c3': MULTI-TIMEFRAME entries (5-min first, 15-min + 1H "barely forming" confirm) (user: "for entry, i want the 5 min timeframe looked at first, then the 15min and 1h to confirm that a move is potentially arising ... the 15min and 1hr trends are barely forming ... find the right combinations of signals"; then "our strategies with the most failures, i would like this entry implemented onto them"; frozen before their first live entries)
**Scan:** at every 5-min bar close from 06:45 to 10:00 PT, all 49 tickers, CLOSED bars only (the 15-min and 1H bars still forming are excluded).
**5-min first:** squeeze ON (orange / red) on each of the last 3 closed bars, AND 5-min momentum turning. CALL = yellow or aqua; PUT = blue or red. That momentum sets the side.
**15-min and 1H, last closed bar of each:**
- coiled = dot orange / red / black, or fired <= 2 bars ago;
- turning = CALL: yellow, or aqua for <= 2 bars; PUT: blue, or red for <= 2 bars.
**Combinations:** c1 = 5-min + both coiled; c2 = 5-min + both turning; c3 = 5-min + both coiled AND turning. Also gap <= 1 ATR.
**Entry:** at that 5-min close; one entry per ticker per day and at most 5 tickers per day per combination (first come; ties: longer 5-min squeeze). Contract filters (spread <= 8 %, IV < HV20) as everywhere.
**Rule sets:** each combination runs with the execution / exits / day filter of P0, P10, P4 and P5: 12 rule sets, P0c1 ... P5c3.
P4 and P5 were added because they had the most losing trades so far: 4 / 4 each, a tiny sample, and P5's is partly an outage artifact. That makes 100 rule sets. Originals unchanged.
**Logging:** every scan's per-ticker states go to `mtf_states_<day>.csv` (paper-data). That is for describing other combinations later; any new combination needs its own registration before it is scored.
**Checked:** planted states (each rule edge: run < 3, fired 2 vs 5 bars ago, 1H aqua for 3 bars = established, side mismatch, gap filter). The real indicator code ran on synthetic 5-min data (~17 s per rescan of 49 tickers).
A simulated clock confirmed the 5-per-day cap, once per ticker, no entry via the 07:00 picks, and that P5c* trade gap days. The earlier mock tests give identical outputs.
**Context stated before any data:** H17 (forward, shares) already tests a related idea (a 5-min compression at a level with the 1H bias). The decisive comparison is c1 / c2 / c3 vs P0 / P10 / P4 / P5 on the same days.

## Run 2026-12-07 14:45 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`, `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py`, `implied_fwd.py`, `flow_fwd.py`; same arguments as Dec 3)
**Data.** No scheduled research_pull had run since Dec 4 18:39 PT, so this run dispatched one at 14:23 PT; it succeeded at 14:27 PT: `schwab5_2026-12-07` (3,978 bars, 51 tickers, 06:30-12:55 PT), `schwab30_`, `daily_`, `options_flow/flow_2026-12-07` (22,002 contracts, 51 tickers).
`assemble` gave 49 Schwab 5-min days through Dec 7. Flow: Dec 2 from Drive (only copy), Dec 3-7 from the repo; one source per day.
Paper inputs now come from the `paper-data` branch (GitHub Actions paper trader, PR #9 merged this morning): `trades.csv` (164 rows), `picks_2026-12-02`, `picks_2026-12-07`.
Cell-48 quotes (Nov 19 + Nov 24) and tradability logs / multi_entries_v2 re-downloaded from Drive, unchanged since Nov 24-25. All scripts ran without error.

**Top-5 direction, forward (frozen; qualifying after 2026-11-18): 12 days, 60 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 p | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 60 | 30.0 / 30.0 % [20-43] | 28.3 / 36.7 % | 0.18 | 44 / 44 % (55) | 45 / 42 % |
| 08:00 PT | all | 60 | 21.7 / 33.3 % [13-34] | 30.0 / 21.7 % | 0.73 | 35 / 51 % (55) | 53 / 35 % |
| 09:00 PT | all | 60 | 18.3 / 28.3 % [11-30] | 41.7 / 15.0 % | 0.99 | 36 / 47 % (55) | 51 / 33 % |
| 07:00 PT | H7 | 28 | 35.7 / 28.6 % [21-54] | 29.8 / 36.2 % | 0.14 | 50 / 35 % (26) | 44 / 44 % |
| 07:00 PT | H8 | 14 | 21.4 / 28.6 % [8-48] | 21.4 / 14.3 % | n/a | 23 / 62 % (13) | 50 / 21 % |
Dec 7 (QCOM, BE, MRVL, RKLB PUT; XOM CALL): at 07:00 PT 1 right (QCOM) / 3 wrong (BE, MRVL, RKLB). H7 (MRVL, RKLB) 0 / 2; H8 (QCOM) 1 / 0; random 0 / 1. P2 for Dec 7 pending.

**H13 / H14 / H13b (checklist v2; qualifying from 2026-11-23): 10 forward days. Too early, no conclusion (decision at 60 days, 50 to go).**
- H13: 49 picks; P1 right 30.6 % [20-45] / wrong 28.6 %; edge vs baseline +8.0 pt (p 0.25); P2 edge +19.6 (n 44). Dec 7: NXPI, MRVL, MRNA, RKLB PUT; XOM CALL -> 2 (NXPI, MRNA) / 2.
- H14: 42 picks; P1 right 35.7 % [23-51] / wrong 23.8 %; edge +27.8 pt (p 0.02); P2 edge +26.6 (n 37). Dec 7: NXPI PUT; XOM, AMZN, MSTR, COIN CALL -> 3 / 0.
- H13b: 47 picks; P1 right 34.0 % [22-48] / wrong 19.1 %; edge +27.9 pt (p < 0.01); P2 edge +37.2 (n 42). Dec 7: CRWD, NXPI PUT; XOM, COIN, GOOG CALL -> 2 / 1.
- H14 and H13b are below p 0.025 on 10 of 60 days. That is not a decision and not a pass.

**H15-H18 shares.** All too early, no conclusion (55 days to the decision).
- **H15** (v2 picks, VWAP-close exit): 5 days, 25 trades. Avg net -0.40 % (stress -0.45), win 32 %; random -0.17 %; per-day difference -0.23 pt (p 0.78). Dec 7: -0.79 % (4 of 5 hit the VWAP close at 07:15; MRNA +0.55).
  Descriptive, same rule: H14 picks +0.11 % (24 trades; COIN +4.31 % Dec 7); OLD top 5 -0.30 % (control -0.49, per-day difference +0.19, p 0.19).
- **H16** (pullback limit): 5 days, 25 picks, 9 filled (36 %), 14 with no order. Filled avg +0.83 % (stress +0.78), win 5 / 9; per pick +0.30 %; control fills +1.36 %; per-day difference +0.17 pt (p 0.37). 9 of the >= 100 fills.
  Dec 7: NXPI +1.97 % (12:45 close), XOM stopped -0.57 %.
- **H17** (compression at a level): 5 days, 25 trades. Avg -0.05 % (stress -0.10), win 40 %, target 28 % / stop 60 %; control +0.14 %; per-day difference -0.19 pt (p 0.66).
  Dec 7: all 5 stopped (C, MRK, COIN, PLTR, MSTR), -1.50 % avg.
- H16 / H17: 0 pending days; newest Schwab 5-min bar is today.
- **H18** (RSI(2)): 5 signal dates, 18 signals (new: SHOP SHORT on Dec 7), all pending. The Dec 1 trades close at the Dec 8 close.
**H19** (realized vs implied): unchanged at 1 qualifying day (Dec 2), 5 rows; mean ratio 0.71, median 0.45.
- Dec 7's picks file was logged at 07:54 PT (the Actions session started late), so it is excluded as registered (picks logged by 07:15 PT only). Dec 1, 3, 4 missing. Too early, no conclusion (59 days and >= 195 rows to go).
**F1-F4: 4 logged days (Dec 2 Drive, Dec 3-7 repo).**
- F1: 80 signals; 60 scored. P1 right 38.3 % / wrong 40.0 %, edge -1.7 pt (p 0.75). Dec 4 -> Dec 7: 7 / 6. 20 pending.
- F2: warm-up (needs 20 logged days).
- F3: 60 signals, 40 scored: right 50 % / wrong 30 %, edge +20 pt (p 0.50). Dec 7 outcome: 7 / 7. 20 pending.
- F4: 147 scored. Net < 0: 66 tickers, hit 75.8 %. Net > 0: 81, hit 61.7 %. Two-proportion p 0.035. Dec 7's 49 pending.
- Too early, no conclusion (56 signal days to go).
**H9:** 9 qualifying days, 5 right-first / 4 wrong-first; 13:00 PT signed mean -0.25 %. Dec 7 (gap -0.45 %, LONG) was wrong-first, -0.53 % at 13:00 PT.
**H10:** 7 triggers / 3 days (none since Nov 24); P1 42.9 [16-75] / 14.3 %.
**H11:** GV-A 2 triggers, 0 / 0. GV-B 150 / 9 days: P1 47.3 [40-55] / 26.7 %, -5.2 pt vs base; P2 51.4 / 42.1 (n 140). Dec 7: 10 PUT triggers, 0 / 2. Too early, no conclusion.

**Forward tally:** 16 forward days (Nov 13-Dec 7).
- control_random +0.02 ATR (win 46 %, n 80); screener_top5 -0.03 ATR (win 41 %, n 75; -0.05 vs control).
- Only `dot_fire_after_black` (n 22, +0.05, +0.03 vs control) is above control.
- H1 / H2 / H4: 1,458 rows, no forward option prices, not testable.

**Real spreads (cumulative).**
- Cell-48 logger: no new file (2 days, 3,120 quotes). By PT slot (median / p90): 06:30-07:30 14.2 / 31.8; 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Zero-bid 0 %.
- data/quotes (13 days to Dec 7): entry median A 9.7 % / B 10.0 % (p75 18.9 / 18.6, p90 37.0 / 28.6); +1 h A 7.8 / B 7.8; next day A 10.0 / B 9.5.
- By slot (A / B median): 06:30-07:30 10.3 / 12.6; 07:30-09:00 9.4 / 8.7; 09:00-11:00 8.0 / 8.2; 11:00-13:00 8.0 / 7.2. Joined to forward entries: A 9.4 % (n 222), B 10.7 % (n 225).
- Tradability logs unchanged.
- Implication unchanged: ~9-11 % at the ~7-DTE entries, at or above the 10 % stress case and ~2x the 5 % base. 8 % only after ~09:00 PT.

**Paper bench** (paper-data `trades.csv`; bookkeeping only):
- The 07:00 originals did not enter on Dec 7 (session started 07:52 PT, 'started too late' by design).
- 82 filled rows on Dec 7 came from the new '...f' / '...mf' twins (fast 5-min scan) and two c1 sets. The f twins are registered from their first live day **Dec 8**, so Dec 7 is a pre-start shakedown and is not counted.
  Descriptive only: f twins (P0f / P1f / P7f) -3.8 % per trade, P2f -3.1 %, P3f -8.9 %, P5f -8.6 %, mid-limit twins (P1mf ... P7mf, P10f) -20.0 %, P0c1 / P4c1 ANET -15.1 %. Mean -9.6 % per filled row.
- The 6 outage rows (Dec 2 entries closed Dec 7: P6 CRWV +50 / +61 %, P6m CRWV +62 / +70 %, P6m RKLB -8 / -9 %) measure the 5-day outage, not P6 / P6m. They were left out of the winners-catalog input (raw file copied unchanged to `research/data/paper_trades.csv`).
**Day winners (descriptive only, `research/WINNERS.md`):**
- Dec 7 direction: H8 (QCOM PUT, 1 / 0), then H14 (3 / 0). H13b 2 / 1, H13 2 / 2, OLD top 5 1 / 3, random 0 / 1, H7 0 / 2, H9 0 / 1, H11 GV-B 0 / 2.
- Dec 7 shares: H16 +0.70 % (2 fills); F1 7 / 6 (own category); paper (pre-start twins) best P2f -3.1 %.
- Leaderboard (P1 net per signal): H10 +0.29 (7), H11 GV-B +0.21 (150), F3 +0.20 (40), H13b +0.15 (47), H14 +0.12 (42), H9 +0.11 (9), H7 +0.07 (28), H13 +0.02 (49), OLD top 5 0.00 (60), F1 -0.02 (60), H8 -0.07 (14), random -0.08 (60). Scoreboard only.
**New-data check** (since Dec 4 14:30 PT; not used or tested):
- Drive: 'DIRECTIONAL EDGE', 'Colab premarket export' and `paper_trader_daily.ipynb` edited; the Schwab token on Drive was re-issued at 07:06 PT (not opened).
- paper-data branch: new `quotes_2026-12-07` (paper trader's live option quotes), `fast_picks_`, `late_picks_`, `mtf_picks_`, `mtf_states_2026-12-07`, and its own `options_flow/flow_2026-12-07` (not used; the repo pull is the one flow source for Dec 7).
No credential file was opened.
**Automatic pull:** OK after a manual dispatch, the third run in a row. No scheduled post-close run fired on Dec 7 by 14:23 PT (last scheduled run Dec 4 18:39 PT), so the schedule still does not arrive in time.
**Next:** H18's Dec 1 trades close on Dec 8; f / w twins go live Dec 8 (paper trader scheduled from 05:05 PT, so H19 should get its first on-time picks file). No PR (nothing at a decision point).
Files: `research/results/2026-12-07_1445_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Run 2026-12-08 14:40 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`, `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py`, `implied_fwd.py`, `flow_fwd.py`; same arguments as Dec 3)
**Data.** No research_pull run after 13:05 PT (the last scheduled one started at 22:53 PT on Dec 7, hours after its 12:40-14:40 PT slots), so this run dispatched one at 14:23 PT; it succeeded within ~1 min: `schwab5_2026-12-08` (3,978 bars, 51 tickers), `schwab30_`, `daily_`, `options_flow/flow_2026-12-08` (22,074 contracts, 51 tickers).
`assemble` gave 50 Schwab 5-min days through Dec 8. Flow: Dec 2 from Drive (only copy), Dec 3-8 from the repo; one source per day. data/bars Dec 8 complete (last bar 12:45-13:00 PT, 49 tickers).
Paper inputs from `paper-data` (`trades.csv` 520 rows, `picks_2026-12-08`). Cell-48 quotes, tradability logs and multi_entries_v2 re-downloaded from Drive, unchanged since Nov 24-25. All scripts ran without error.
**Paper session started late again:** the paper.yml scheduled triggers (05:05-06:45 PT) did not arrive in time (GitHub delivered scheduled runs at 22:14-22:45 PT on Dec 7, off-hours, which exit at once); the session ran only from a manual dispatch at 08:39 PT (picks logged 08:41 PT). So the 07:00 originals did not enter again, and the f / c scans ran 08:41-10:00 PT instead of from 06:45.

**Top-5 direction, forward (frozen; qualifying after 2026-11-18): 13 days, 65 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 p | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 65 | 29.2 / 30.8 % [20-41] | 26.2 / 38.5 % | 0.13 | 42 / 45 % (60) | 47 / 40 % |
| 08:00 PT | all | 65 | 24.6 / 30.8 % [16-36] | 29.2 / 21.5 % | 0.53 | 37 / 48 % (60) | 53 / 32 % |
| 09:00 PT | all | 65 | 20.0 / 27.7 % [12-31] | 41.5 / 13.8 % | 0.99 | 35 / 47 % (60) | 53 / 30 % |
| 07:00 PT | H7 | 31 | 32.3 / 32.3 % [19-50] | 26.9 / 38.5 % | 0.14 | 46 / 39 % (28) | 47 / 43 % |
| 07:00 PT | H8 | 15 | 20.0 / 26.7 % [7-45] | 18.8 / 12.5 % | n/a | 29 / 57 % (14) | 50 / 21 % |
Dec 8 (NVDA, ANET, SPCX CALL; GOOG, MCD PUT): at 07:00 PT 1 right (SPCX) / 2 wrong (NVDA, ANET). H7 (NVDA, ANET, MCD) 0 / 2; H8 (GOOG) 0 / 0; random 0 / 3. P2 for Dec 8 pending.

**H13 / H14 / H13b (checklist v2; qualifying from 2026-11-23): 11 forward days. Too early, no conclusion (decision at 60 days, 49 to go).**
- H13: 54 picks; P1 right 31.5 % [21-45] / wrong 27.8 %; edge vs baseline +9.4 pt (p 0.19); P2 edge +15.9 (n 49). Dec 8: SPCX, NVDA, PLTR, RKLB CALL; MCD PUT -> 2 (SPCX, RKLB) / 1 (NVDA).
- H14: 47 picks; P1 right 36.2 % [24-50] / wrong 23.4 %; edge +27.3 pt (p 0.01); P2 edge +34.8 (n 42). Dec 8: same five names -> 2 / 1.
- H13b: 52 picks; P1 right 32.7 % [22-46] / wrong 21.2 %; edge +23.8 pt (p 0.01); P2 edge +40.2 (n 47). Dec 8: PLTR, NFLX, AMZN, RKLB, NOW CALL -> 1 / 2.
- H14 and H13b are below p 0.025 on 11 of 60 days. That is not a decision and not a pass.

**H15-H18 shares.** All too early, no conclusion (54 days to the decision).
- **H15** (v2 picks, VWAP-close exit): 6 days, 30 trades. Avg net -0.39 % (stress -0.44), win 30 %; random -0.16 %; per-day difference -0.24 pt (p 0.85). Dec 8: -0.35 % (SPCX, PLTR VWAP close at 07:15).
  Descriptive, same rule: H14 picks +0.03 % (29 trades); OLD top 5 -0.32 % (control -0.46, per-day difference +0.14, p 0.21).
- **H16** (pullback limit): 6 days, 30 picks, 12 filled (40 %), 16 with no order. Filled avg +0.92 % (stress +0.87), win 58 %; per pick +0.37 %; control fills +1.13 %; per-day difference +0.37 pt (p 0.20). 12 of the >= 100 fills.
  Dec 8: SPCX target +3.12 %, PLTR +0.69 % (12:45 close), MCD -0.27 %.
- **H17** (compression at a level): 6 days, 30 trades. Avg +0.01 % (stress -0.04), win 43 %, target 30 % / stop 57 %; control +0.09 %; per-day difference -0.08 pt (p 0.58).
  Dec 8: SMCI, BA target; VRT, ARM stopped; LRCX 12:45 close; avg +0.31 %.
- H16 / H17: 0 pending days; newest Schwab 5-min bar is today.
- **H18** (RSI(2)): first trades closed. 6 signal dates, 18 signals; 16 closed (all from Dec 1: 14 SHORT, 2 LONG), 2 pending (GILD LONG Dec 3, SHOP SHORT Dec 7).
  Closed: mean net +3.83 %, mean excess vs the equal-weight 49 +1.63 pt, win 81 % (CSCO SHORT -15.7 % the big loss). One signal date only, so no p yet; decision at the later of 60 signal dates and 100 trades.
**H19** (realized vs implied): still 1 qualifying day (Dec 2), 5 rows; mean ratio 0.71, median 0.45.
- Dec 8's picks file was logged at 08:41 PT (late session), so it is excluded as registered (picks logged by 07:15 PT only), like Dec 7. Dec 1, 3, 4 missing. Too early, no conclusion (59 days and >= 195 rows to go).
- Note: `implied_fwd.py` itself does not drop late files; the run passes only on-time picks files (Dec 2), as on Dec 7.
**F1-F4: 5 logged days (Dec 2 Drive, Dec 3-8 repo).**
- F1: 100 signals; 80 scored. P1 right 36.3 % / wrong 38.8 %, edge -2.5 pt (p 0.87). Dec 7 -> Dec 8: 6 / 7. 20 pending.
- F2: warm-up (needs 20 logged days).
- F3: 80 signals, 60 scored: right 43.3 % / wrong 35.0 %, edge +8.3 pt (p 0.51). Dec 8 outcome: 6 / 9. 20 pending.
- F4: 196 scored. Net < 0: 93 tickers, hit 77.4 %. Net > 0: 103, hit 57.3 %. Two-proportion p 0.001. Dec 8's 49 pending.
- Too early, no conclusion (55 signal days to go).
**H9:** 9 qualifying days, 5 right-first / 4 wrong-first; 13:00 PT signed mean -0.25 %. Dec 8 (gap +0.24 %) did not qualify.
**H10:** 8 triggers / 4 days; P1 37.5 [14-69] / 25.0 %. Dec 8: C PUT, wrong-first.
**H11:** GV-A 2 triggers, 0 / 0. GV-B 150 / 9 days (no Dec 8 trigger): P1 47.3 [40-55] / 26.7 %, -5.2 pt vs base; P2 50.7 / 43.3 (n 150). Too early, no conclusion.

**Forward tally:** 17 forward days (Nov 13-Dec 8).
- control_random +0.01 ATR (win 45 %, n 85); screener_top5 -0.02 ATR (win 43 %, n 80; -0.03 vs control).
- Only `dot_fire_after_black` (n 22, +0.05, +0.04 vs control) is clearly above control.
- H1 / H2 / H4: 1,581 rows, no forward option prices, not testable.

**Real spreads (cumulative).**
- Cell-48 logger: no new file (2 days, 3,120 quotes). By PT slot (median / p90): 06:30-07:30 14.2 / 31.8; 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Zero-bid 0 %.
- data/quotes (14 days to Dec 8): entry median A 9.8 % / B 10.0 % (p75 18.7 / 18.2, p90 36.1 / 28.6); +1 h A 8.0 / B 7.9; next day A 10.1 / B 9.4.
- By slot (A / B median): 06:30-07:30 10.6 / 13.1; 07:30-09:00 9.4 / 8.7; 09:00-11:00 8.2 / 8.5; 11:00-13:00 7.5 / 7.2. Joined to forward entries: A 9.4 % (n 244), B 10.4 % (n 246).
- Tradability logs unchanged.
- Implication unchanged: ~9-10 % at the ~7-DTE entries, at the 10 % stress case and ~2x the 5 % base. 8 % only after ~09:00 PT.

**Paper bench** (paper-data `trades.csv`; bookkeeping only). Dec 8 is the first registered live day for the f / w / c sets, but the session started at 08:41 PT, so every Dec 8 entry is a late-start entry (08:41-09:58 PT).
- 353 Dec 8 rows: 233 filled, 120 'entry limit not filled in 15 min'.
- Mean per filled row: f twins +0.84 % (137 rows, 8 tickers); c2 +0.98 % (22); w twins -9.04 % (72); P6 late scan -2.58 % (2). No c1 / c3 entries. The 07:00 originals did not enter.
- Best: P5mf +15.2 %, P5c2 +15.2 %, P3mf +9.1 %. Worst: P3mw -21.6 %, P5mw -19.2 %.
- The 6 Dec 2 -> Dec 7 outage rows stay out of the winners input (raw file copied unchanged to `research/data/paper_trades.csv`).
**Day winners (descriptive only, `research/WINNERS.md`):**
- Dec 8 direction: H13 and H14 (2 / 1 each, +0.20). OLD top 5 1 / 2, H13b 1 / 2, H7 0 / 2, random 0 / 3, H10 0 / 1.
- Dec 8 shares: H16 +1.18 % (3 fills); F1 6 / 7 (own category); paper P5mf +15.2 %.
- Leaderboard (P1 net per signal): H11 GV-B +0.21 (150), H14 +0.13 (47), H10 +0.12 (8), H13b +0.12 (52), H9 +0.11 (9), F3 +0.08 (60), H13 +0.04 (54), H7 0.00 (31), OLD top 5 -0.02 (65), F1 -0.03 (80), H8 -0.07 (15), random -0.12 (65). Scoreboard only.
**New-data check** (since Dec 7 14:45 PT; not used or tested):
- Drive: `morning_2026-12-08.json` / `.csv` (morning snapshot) and the 'morning snapshot' / 'Colab premarket export' notebooks edited; the Schwab token on Drive was re-issued at 06:40 PT (not opened).
- paper-data: Dec 8 `picks_`, `fast_picks_`, `late_picks_`, `mtf_picks_`, `mtf_states_`, `quotes_`, and its own `options_flow/flow_2026-12-08` (not used; the repo pull is the one flow source).
No credential file was opened.
**Automatic pull:** OK after a manual dispatch, the fourth run in a row. The scheduled research_pull and paper.yml runs are arriving hours late (GitHub schedule delays), so the daily run keeps dispatching the pull, and the paper trader missed its 07:00 PT entries on Dec 7 and Dec 8.
**Next:** H18 GILD (Dec 3 signal) closes Dec 10; F1 / F3 Dec 8 signals score on Dec 9. H19 and the 07:00 originals need a paper session running before 07:00 PT. No PR (nothing at a decision point).
Files: `research/results/2026-12-08_1440_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Run 2026-12-09 14:25 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`, `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py`, `implied_fwd.py`, `flow_fwd.py`; same arguments as Dec 3)
**Data.** No research_pull run after 13:05 PT (the last scheduled one ran at 21:00 PT on Dec 8), so this run dispatched one at 14:23 PT; it succeeded in ~3.5 min: `schwab5_2026-12-09` (3,978 bars, 51 tickers, 06:30-12:55 PT), `schwab30_`, `daily_`, `options_flow/flow_2026-12-09` (19,274 contracts, 51 tickers).
`assemble`: 51 Schwab 5-min days through Dec 9. Flow: Dec 2 from Drive (only copy), Dec 3-9 from the repo; one source per day. data/bars Dec 9 complete; data/live/runs.csv last scan 12:45 PT.
Paper inputs from `paper-data` (`trades.csv` 922 rows, `picks_2026-12-09`). Cell-48 quotes, tradability logs and multi_entries_v2 re-downloaded from Drive, unchanged since Nov 24-25. All scripts ran without error.
**Paper session ran on time today** (first commit 06:09 PT; 07:00 picks logged 07:04 PT; entries 06:48-09:51 PT), so Dec 9 is the first day the 07:00 originals and the f / c scans ran from their registered start.

**Top-5 direction, forward (frozen; qualifying after 2026-11-18): 14 days, 70 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 p | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 70 | 28.6 / 30.0 % [19-40] | 25.7 / 40.0 % | 0.10 | 43 / 42 % (65) | 45 / 42 % |
| 08:00 PT | all | 70 | 24.3 / 32.9 % [16-36] | 28.6 / 22.9 % | 0.52 | 40 / 45 % (65) | 52 / 32 % |
| 09:00 PT | all | 70 | 21.4 / 27.1 % [13-32] | 38.6 / 17.1 % | 0.93 | 37 / 45 % (65) | 52 / 32 % |
| 07:00 PT | H7 | 31 | 32.3 / 32.3 % [19-50] | 25.9 / 38.9 % | 0.14 | 45 / 35 % (31) | 44 / 44 % |
| 07:00 PT | H8 | 17 | 17.6 / 29.4 % [6-41] | 17.6 / 11.8 % | 0.63 | 33 / 53 % (15) | 44 / 25 % |
Dec 9 (all CALL: SMCI, KLAC, NKE, BKNG, NFLX; every name already up 1.1-4.0 % from the open at 07:00): 1 right (SMCI) / 1 wrong (NFLX). H7: none (all moved > +0.5 %). H8 (BKNG, NFLX): 0 / 1. Random 1 / 3. P2 for Dec 9 is pending.

**H13 / H14 / H13b (checklist v2; qualifying from 2026-11-23): 12 forward days. Too early, no conclusion (decision at 60 days, 48 to go).**
- H13: 59 picks; P1 right 32.2 % [22-45] / wrong 25.4 %; edge vs baseline +15.2 pt (p 0.10); P2 edge +21.0 (n 54). Dec 9: COHR, SMCI, BKNG, NKE, MS CALL -> 2 right (COHR, SMCI) / 0 wrong.
- H14: 52 picks; P1 right 36.5 % [25-50] / wrong 21.2 %; edge +32.2 pt (p 0.01); P2 edge +38.7 (n 47). Dec 9: same five -> 2 / 0.
- H13b: 57 picks; P1 right 31.6 % [21-44] / wrong 19.3 %; edge +26.8 pt (p < 0.01); P2 edge +34.9 (n 52). Dec 9: KLAC, CRWV, BKNG, NBIS, NKE CALL -> 1 (NBIS) / 0.
- H14 and H13b are below p 0.025 on 12 of 60 days. That is not a decision and not a pass.

**H15-H18 shares.** All too early, no conclusion (53 days to the decision).
- **H15** (v2 picks, VWAP-close exit): 7 days, 35 trades. Avg net -0.36 % (stress -0.41), win 29 %; random -0.21 %; per-day difference -0.15 pt (p 0.74). Dec 9: COHR +1.46 %, the other four VWAP-closed 07:30-09:00 PT (-0.24 to -0.78 %).
  Descriptive, same rule: H14 picks +0.01 % (34 trades; control 0.00); OLD top 5 -0.36 % (control -0.40, per-day difference +0.04, p 0.40).
- **H16** (pullback limit): 7 days, 35 picks, 16 filled (46 %), 17 with no order. Filled avg +0.54 % (stress +0.49), win 56 %, target 12.5 % / stop 25 %; per pick +0.24 %; control fills +0.32 %; per-day difference +0.45 pt (p 0.12). 16 of the >= 100 fills.
  Dec 9: SMCI stopped -2.27 %, MS stopped -0.82 %, BKNG +0.39 % and NKE +0.42 % (12:45 close); COHR no order.
- **H17** (compression at a level): 7 days, 35 trades. Avg +0.06 % (stress +0.01), win 49 %, target 31 % / stop 51 %; control +0.05 %; per-day difference +0.02 pt (p 0.46).
  Dec 9: UBER, C target; KLAC, LRCX 12:45 close (+); AMZN stopped; avg +0.41 %.
- H16 / H17: 0 pending days; newest Schwab 5-min bar is today.
- **H18** (RSI(2)): 7 signal dates, 18 signals; 16 closed (all Dec 1), 2 pending (GILD LONG Dec 3 closes Dec 10; SHOP SHORT Dec 7). Closed: mean net +3.83 %, excess +1.63 pt, win 81 %. One signal date with closed trades, so no p yet; decision at the later of 60 signal dates and 100 trades. No new signals Dec 8-9.
**H19** (realized vs implied): 2 qualifying days (Dec 2, Dec 9; Dec 9 picks logged 07:04 PT, on time), 10 rows. Mean ratio 0.45, median 0.30 (Dec 9 alone: 0.03-0.36, i.e. the 12:45 PT move was far smaller than the ATM IV implied). Dec 1, 3, 4 missing; Dec 7, 8 excluded (late picks). Too early, no conclusion (58 days and >= 190 rows to go).
**F1-F4: 6 logged days (Dec 2 Drive, Dec 3-9 repo).**
- F1: 120 signals; 100 scored. P1 right 35.0 % / wrong 37.0 %, edge -2.0 pt (p 0.87). Dec 8 -> Dec 9: 6 / 6. 20 pending.
- F2: warm-up (needs 20 logged days).
- F3: 100 signals, 80 scored: right 42.5 % / wrong 31.3 %, edge +11.3 pt (p 0.26). Dec 9 outcome: 8 / 4. 20 pending.
- F4: 245 scored. Net < 0: 119 tickers, hit 73.1 %. Net > 0: 126, hit 56.3 %. Two-proportion p 0.003. Dec 9's 49 pending.
- Too early, no conclusion (54 signal days to go).
**H9:** 10 qualifying days, 6 right-first / 4 wrong-first; 13:00 PT signed mean -0.19 %. Dec 9 (gap -0.30 %, LONG) right-first, +0.34 % at 13:00 PT.
**H10:** 9 triggers / 5 days; P1 33.3 [12-65] / 33.3 %. Dec 9: SPCX CALL, wrong-first.
**H11:** GV-A 2 triggers, 0 / 0. GV-B 151 / 10 days (Dec 9: 1 trigger, right-first): P1 47.7 [40-56] / 26.5 %, +9.9 pt vs base; P2 50.7 / 43.3 (n 150). Too early, no conclusion.

**Forward tally:** 18 forward days (Nov 13-Dec 9).
- control_random +0.00 ATR (win 43 %, n 90); screener_top5 -0.03 ATR (win 40 %, n 85; -0.03 vs control).
- Only `dot_fire_after_black` (n 24, +0.04 vs control) and `dot_compressing_black` (n 90, +0.01) are above control.
- H1 / H2 / H4: 1,708 rows, no forward option prices, not testable.

**Real spreads (cumulative).**
- Cell-48 logger: no new file (2 days, 3,120 quotes). By PT slot (median / p90): 06:30-07:30 14.2 / 31.8; 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Zero-bid 0 %.
- data/quotes (15 days to Dec 9): entry median A 9.9 % / B 10.2 % (p75 18.2 / 18.3, p90 35.4 / 28.5); +1 h A 8.0 / B 8.0; next day A 10.0 / B 9.5.
- By slot (A / B median): 06:30-07:30 10.7 / 13.1; 07:30-09:00 9.5 / 8.8; 09:00-11:00 8.2 / 8.4; 11:00-13:00 8.6 / 7.5. Joined to forward entries: A 9.7 % (n 264), B 10.7 % (n 265).
- Tradability logs unchanged.
- Implication unchanged: ~10 % at the ~7-DTE entries, at the 10 % stress case and ~2x the 5 % base. 8 % is reached only after ~09:00 PT.

**Paper bench** (paper-data `trades.csv`; bookkeeping only). Dec 9 is the first on-time session for the originals and the f / c sets.
- 382 Dec 9 rows: 237 filled, 145 'entry limit not filled in 15 min'.
- Mean per filled row: originals -7.19 % (12 rows; CRWV at 07:04 PT VWAP-stopped -8.91 % in P0/P1/P2/P4/P7, P5 -20.8 %; P6 late scan TJX +15 %, NVDA -12 to -15 %); f twins -4.38 % (132 rows, 13 tickers); w twins -6.39 % (57); c1 -8.85 % (16); c2 -2.77 % (13); c3 -6.14 % (7).
- Best: P10c2 CSCO +20.9 %, P0c2 / P4c2 CSCO +18.6 %, P3mf / P5mf +15.1 %. Worst: P5f / P5c1 / P5c3 ANET -25.5 %.
**Day winners (descriptive only, `research/WINNERS.md`):**
- Dec 9 direction: H9 (SPY LONG, 1 / 0) and H11 GV-B (1 / 0); H13 and H14 2 / 0 each; H13b 1 / 0; OLD top 5 1 / 1; random 1 / 3; H8 0 / 1; H10 0 / 1. F3 8 / 4 (own category).
- Dec 9 shares: H17 +0.41 % (5 trades); paper P3mf / P5mf +15.1 %.
- Leaderboard (P1 net per signal): H11 GV-B +0.21 (151), H9 +0.20 (10), H14 +0.15 (52), H13b +0.12 (57), F3 +0.11 (80), H13 +0.07 (59), H7 0.00 (31), H10 0.00 (9), OLD top 5 -0.01 (70), F1 -0.02 (100), H8 -0.12 (17), random -0.14 (70). Scoreboard only.
**New-data check** (Drive since Dec 8 14:40 PT; not used or tested): only `morning_2026-12-09.json` / `.csv` and the 'morning snapshot' notebook (06:40 PT), and the Schwab token re-issued on Drive (not opened). paper-data: Dec 9 `picks_`, `fast_picks_`, `late_picks_`, `mtf_picks_`, `mtf_states_`, `quotes_`, `morning/`.
No credential file was opened.
**Automatic pull:** OK after a manual dispatch, the fifth run in a row. The scheduled research_pull keeps arriving hours late (last scheduled run 21:00 PT Dec 8), so the daily run keeps dispatching it. The paper session itself ran on time today.
**Next:** H18 GILD closes Dec 10; F1 / F3 Dec 9 signals score Dec 10; Dec 9 P2 for top 5 / H13-H14 scores Dec 10. No PR (nothing at a decision point).
Files: `research/results/2026-12-09_1425_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Run 2026-12-10 14:24 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`, `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py`, `implied_fwd.py`, `flow_fwd.py`; same arguments as Dec 3)
**Data.** No research_pull run after 13:05 PT (last scheduled run 00:59 PT), so this run dispatched one at 14:24 PT. It succeeded in ~3.5 min: `schwab5_2026-12-10` (3,978 bars, 51 tickers, 06:30-12:55 PT), `schwab30_`, `daily_`, `options_flow/flow_2026-12-10` (22,262 contracts, 51 tickers).
`assemble`: 52 Schwab 5-min days through Dec 10. Flow: Dec 2 from Drive (only copy), Dec 3-10 from the repo; one source per day (Drive's Colab `flow_2026-12-10` not used). data/bars Dec 10 complete; data/live/runs.csv last scan 12:45 PT.
Paper inputs from `paper-data` (`trades.csv` 2,091 rows, `picks_2026-12-10` logged 07:04 PT). Cell-48 quotes, tradability logs and multi_entries_v2 re-downloaded from Drive, unchanged since Nov 24-25. All scripts ran without error.
H19 bookkeeping: `implied_fwd.py` itself counts Dec 7 / Dec 8 (picks logged 07:54 / 08:41 PT); as in the Dec 9 entry they stay excluded as late picks (stock_entry not at 07:00 PT). Both figures below.

**Top-5 direction, forward (frozen; qualifying after 2026-11-18): 15 days, 75 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 edge vs random (pt) | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 75 | 26.7 / 34.7 % [18-38] | 26.7 / 41.3 % | +16.4 | 41 / 44 % (70) | 43 / 44 % |
| 08:00 PT | all | 75 | 24.0 / 34.7 % [16-35] | 26.7 / 22.7 % | -0.7 | 40 / 46 % (70) | 51 / 34 % |
| 09:00 PT | all | 75 | 20.0 / 32.0 % [13-30] | 38.7 / 20.0 % | -15.1 | 37 / 43 % (70) | 51 / 34 % |
| 07:00 PT | H7 | 32 | 31.2 / 34.4 % [18-49] | 28.6 / 37.5 % | +20.8 | 45 / 35 % (31) | 43 / 46 % |
| 07:00 PT | H8 | 18 | 16.7 / 33.3 % [6-39] | 15.8 / 21.1 % | 0.0 | 29 / 59 % (17) | 41 / 29 % |
(Edge = (right - wrong) minus random's (right - wrong). The p column of earlier entries is not produced by the script and was not recomputed.)
Dec 10 (all CALL: NBIS, COHR, ARM, VRT, BKNG; all but BKNG already up 1.4-3.1 % from the open at 07:00): 0 right / 5 wrong. H7 (BKNG) 0 / 1. H8 (COHR) 0 / 1. Random 2 / 3. P2 for Dec 10 is pending.

**H13 / H14 / H13b (checklist v2; qualifying from 2026-11-23): 13 forward days. Too early, no conclusion (decision at 60 days, 47 to go).**
- H13: 64 picks; P1 right 29.7 % [20-42] / wrong 29.7 %; edge vs baseline +13.3 pt (p 0.12); P2 edge +22.6 (n 59). Dec 10: GOOG, LRCX, C, UBER, NBIS CALL -> 0 / 4.
- H14: 57 picks; P1 right 35.1 % [24-48] / wrong 24.6 %; edge +29.6 pt (p 0.01); P2 edge +38.7 (n 52). Dec 10: GOOG, LRCX, C, UBER CALL, COIN PUT -> 1 (COIN) / 3.
- H13b: 62 picks; P1 right 32.3 % [22-45] / wrong 22.6 %; edge +24.2 pt (p 0.01); P2 edge +31.7 (n 57). Dec 10: GOOG, LRCX, NBIS CALL, NOW, COIN PUT -> 2 / 3.
- H14 and H13b are below p 0.025 on 13 of 60 days. That is not a decision and not a pass.

**H15-H18 shares.** All too early, no conclusion (52 days to the decision).
- **H15** (v2 picks, VWAP-close exit): 8 days, 40 trades. Avg net -0.48 % (stress -0.53), win 25 %; random -0.35 %; per-day difference -0.13 pt (p 0.75). Dec 10: all five VWAP-closed at 07:15 PT, avg -1.33 %.
  Descriptive, same rule: H14 picks +0.02 % (39 trades; control -0.09; COIN PUT +4.28 % Dec 10); OLD top 5 -0.52 % (control -0.52, per-day difference -0.01, p 0.53).
- **H16** (pullback limit): 8 days, 40 picks, 20 filled (50 %), 18 with no order. Filled avg +0.07 % (stress +0.02), win 45 %, target 10 % / stop 40 %; per pick +0.03 %; control fills +0.07 %; per-day difference +0.26 pt (p 0.24). 20 of the >= 100 fills.
  Dec 10: GOOG, LRCX, C, NBIS filled 07:05 PT and all stopped 07:10-07:35 PT (-0.81 to -3.20 %); UBER no order.
- **H17** (compression at a level): 8 days, 40 trades. Avg +0.05 % (stress -0.00), win 48 %, target 33 % / stop 53 %; control +0.05 %; per-day difference +0.00 pt (p 0.50).
  Dec 10: CRM, LRCX SHORT target; GILD SHORT, GLW, NVDA LONG stopped; avg -0.06 %.
- H16 / H17: 0 pending days; newest Schwab 5-min bar is today.
- **H18** (RSI(2)): 8 signal dates, 20 signals; 17 closed, 3 pending (SHOP SHORT Dec 7; MRNA, GILD LONG Dec 10 -- new). GILD LONG (Dec 3) closed today: net -2.57 %, excess +2.83 pt. Closed: mean net +3.45 %, excess +1.70 pt, win 76 %; block sign-flip p 0.25 on 2 signal dates with closed trades. Decision at the later of 60 signal dates and 100 trades.
**H19** (realized vs implied): 3 qualifying days (Dec 2, 9, 10), 15 rows. Mean ratio 0.75, median 0.45; day sign-flip p (ratio > 1) 0.75. Dec 10 alone 1.11-1.66 (GOOG, LRCX, NOW, NBIS, COIN: moved more than the ATM IV implied). Script count incl. the late Dec 7-8 picks: 5 days, 25 rows, mean 0.69, median 0.63. Dec 1, 3, 4 missing. Too early, no conclusion (57 days and >= 185 rows to go).
**F1-F4: 7 logged days (Dec 2 Drive, Dec 3-10 repo).**
- F1: 140 signals; 120 scored. P1 right 36.7 % / wrong 38.3 %, edge -1.7 pt (p 0.87); S5 excess +0.18 (n 40, p 0.50). Dec 9 -> Dec 10: 9 / 9. 20 pending.
- F2: warm-up (needs 20 logged days).
- F3: 120 signals, 100 scored: right 40.0 % / wrong 35.0 %, edge +5.0 pt (p 0.37). Dec 10 outcome: 6 / 10. 20 pending.
- F4: 294 scored. Net < 0: 145 tickers, hit 75.9 %. Net > 0: 149, hit 60.4 %. Two-proportion p 0.002. Dec 10's 49 pending.
- Too early, no conclusion (53 signal days to go).
**H9:** 11 qualifying days, 7 right-first / 4 wrong-first; 13:00 PT signed mean -0.35 %. Dec 10 (gap -0.92 %, LONG) right-first, but -2.03 % at 13:00 PT.
**H10:** 9 triggers / 5 days (none Dec 10); P1 33.3 [12-65] / 33.3 %.
**H11:** GV-A 2 triggers, 0 / 0. GV-B 156 / 11 days (Dec 10: ADBE, C, INTC, LRCX, QCOM PUT, 0 right / 5 wrong): P1 46.2 [38-54] / 28.8 %, +6.7 pt vs base; P2 50.3 / 43.7 (n 151). Too early, no conclusion.

**Forward tally:** 19 forward days (Nov 13-Dec 10).
- control_random -0.01 ATR (win 43 %, n 95); screener_top5 -0.05 ATR (win 38 %, n 90; -0.04 vs control).
- Above control: `dot_fire_after_black` (n 24, +0.05), `time_1300-1500` (n 90, +0.02), `dot_fire_after_hot` (+0.02), `dot_compressing_black` (+0.01).
- H1 / H2 / H4: 1,833 rows, no forward option prices, not testable.

**Real spreads (cumulative).**
- Cell-48 logger: no new file (2 days, 3,120 quotes). By PT slot (median / p90): 06:30-07:30 14.2 / 31.8; 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Zero-bid 0 %.
- data/quotes (16 days to Dec 10): entry median A 9.9 % / B 10.4 % (p75 18.2 / 18.5, p90 34.9 / 28.6); +1 h A 8.1 / B 8.0; next day A 10.4 / B 9.6.
- By slot (A / B median): 06:30-07:30 10.8 / 13.7; 07:30-09:00 9.6 / 8.9; 09:00-11:00 8.2 / 8.6; 11:00-13:00 8.6 / 7.5. Joined to forward entries: A 10.1 % (n 282), B 10.9 % (n 283).
- Tradability logs unchanged.
- Implication unchanged: ~10 % at the ~7-DTE entries, at the 10 % stress case and ~2x the 5 % base. 8 % is reached only after ~09:00 PT.

**Paper bench** (paper-data `trades.csv`; bookkeeping only). Session on time (picks 07:04 PT; entries 06:46-10:01 PT; every position closed by 10:40 PT). SPY gap -0.94 %, so the '...g' twins traded.
- 1,075 Dec 10 rows: 814 filled, 261 'entry limit not filled in 15 min'.
- Mean per filled row: originals ~-10 to -12 % (GOOG / NBIS 07:04 PT CALLs VWAP-stopped; the P6 late scan VRT / INTC +15-17 %); f twins -7.97 % (360 rows, 14 tickers); w twins +1.92 % (308, 9); c1 -8.90 % (17); c2 -16.71 % (29); c3 -8.39 % (18).
- Best: P6m / P6mg +16.1 %, P6 / P6g +15.9 %. Worst: P10c1 -35.8 %, P10c2 -35.2 % (GOOG d30 -44.6 %).
**Day winners (descriptive only, `research/WINNERS.md`):**
- Dec 10 direction: H9 (SPY LONG, 1 / 0); H13b 2 / 3 and random 2 / 3; H14 1 / 3; H13 0 / 4; OLD top 5 0 / 5; H11 GV-B 0 / 5; H7 / H8 0 / 1. F1 9 / 9, F3 6 / 10 (own category).
- Dec 10 shares: H14 picks (descriptive) +0.07 %; registered H17 -0.06 %, H15 -1.33 %, H16 -1.80 % (4 fills). Paper: P6m / P6mg +16.1 %.
- Leaderboard (P1 net per signal): H9 +0.27 (11), H11 GV-B +0.17 (156), H14 +0.11 (57), H13b +0.10 (62), F3 +0.05 (100), H10 0.00 (9), H13 0.00 (64), F1 -0.02 (120), H7 -0.03 (32), OLD top 5 -0.08 (75), random -0.15 (75), H8 -0.17 (18). Scoreboard only.
**New-data check** (Drive since Dec 9 14:25 PT; not used or tested): `morning_2026-12-10.json` / `.csv` (06:40 PT), the 'morning snapshot' notebook edited 13:07 PT, a Colab `options_flow/flow_2026-12-10` (13:07 PT; the repo copy was used), and the Schwab token re-issued on Drive at 13:06 PT (not opened). paper-data: Dec 10 `picks_`, `fast_picks_`, `late_picks_`, `mtf_picks_`, `mtf_states_`, `quotes_`.
No credential file was opened.
**Automatic pull:** OK after a manual dispatch, the sixth run in a row. The scheduled research_pull still fires hours late (last scheduled run 00:59 PT Dec 10), so the daily run keeps dispatching it.
**Next:** F1 / F3 Dec 10 signals and Dec 10 P2 (top 5 / H13-H14 / H11) score Dec 11; H18 SHOP closes Dec 14. No PR (nothing at a decision point).
Files: `research/results/2026-12-10_1424_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Run 2026-12-11 14:23 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`, `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py`, `implied_fwd.py`, `flow_fwd.py`; same arguments as Dec 3)
**Data.** No research_pull run after 13:05 PT (last scheduled run 02:36 PT), so this run dispatched one at 14:24 PT. It succeeded in ~3 min: `schwab5_2026-12-11` (3,978 bars, 51 tickers, 06:30-12:55 PT), `schwab30_`, `daily_`, `options_flow/flow_2026-12-11` (22,428 contracts, 51 tickers).
`assemble`: 53 Schwab 5-min days through Dec 11. Flow: Dec 2 from Drive (only copy), Dec 3-11 from the repo; one source per day (Drive's Colab `flow_2026-12-11` not used). data/bars Dec 11 complete; data/live/runs.csv last scan 12:45 PT.
Paper inputs from `paper-data` (`trades.csv` 2,767 rows, `picks_2026-12-11` logged 07:04 PT) plus Drive `picks_2026-12-02`. Cell-48 quotes, tradability logs and multi_entries_v2 re-downloaded from Drive, unchanged since Nov 24-25. All scripts ran without error.
H19 bookkeeping as before: Dec 7 / Dec 8 (late picks, stock_entry not at 07:00 PT) excluded; script figure also given.

**Top-5 direction, forward (frozen; qualifying after 2026-11-18): 16 days, 80 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 edge vs random (pt) | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 80 | 25.0 / 37.5 % [17-36] | 26.2 / 42.5 % | +12.9 | 39 / 48 % (75) | 43 / 45 % |
| 08:00 PT | all | 80 | 23.8 / 36.2 % [16-34] | 25.0 / 26.2 % | +1.9 | 39 / 48 % (75) | 51 / 36 % |
| 09:00 PT | all | 80 | 21.2 / 30.0 % [14-31] | 37.5 / 18.8 % | -12.9 | 36 / 45 % (75) | 51 / 36 % |
| 07:00 PT | H7 | 32 | 31.2 / 34.4 % [18-49] | 28.6 / 37.5 % | +20.8 | 44 / 38 % (32) | 45 / 45 % |
| 07:00 PT | H8 | 19 | 15.8 / 36.8 % [6-38] | 20.0 / 20.0 % | -28.6 | 28 / 61 % (18) | 37 / 37 % |
Dec 11 (INTC, QCOM, BE, HOOD PUT, BA CALL; a broad up morning): 0 right / 4 wrong (BA neither). H7: none (HOOD had moved 0.50 %, just over). H8 (QCOM) 0 / 1. Random 1 / 3 (ARM right; VRT, INTC, BE wrong). Dec 10 P2 scored: 0 / 5.

**H13 / H14 / H13b (checklist v2; qualifying from 2026-11-23): 14 forward days. Too early, no conclusion (decision at 60 days, 46 to go).**
- H13: 69 picks; P1 right 29.0 % [20-41] / wrong 31.9 %; edge vs baseline +10.2 pt (p 0.19); P2 edge +20.4 (n 64). Dec 11: HOOD, NXPI, MSTR, BE PUT, BA CALL -> 0 / 4.
- H14: 62 picks; P1 right 32.3 % [22-45] / wrong 30.6 %; edge +23.5 pt (p 0.03); P2 edge +33.9 (n 57). Dec 11: HOOD, NXPI, MSTR, SPCX, RKLB PUT -> 0 / 5.
- H13b: 67 picks; P1 right 29.9 % [20-42] / wrong 26.9 %; edge +18.8 pt (p 0.03); P2 edge +28.8 (n 62). Dec 11: NXPI, RKLB, MSTR, NBIS PUT, MCD CALL -> 0 / 4.
- One all-puts-into-a-rally day moved H14 / H13b from p 0.01 back to 0.03: a reminder of how fragile 14 of 60 days are.

**H15-H18 shares.** All too early, no conclusion (51 days to the decision).
- **H15** (v2 picks, VWAP-close exit): 9 days, 45 trades. Avg net -0.57 % (stress -0.62), win 22 %; random -0.40 %; per-day difference -0.17 pt (p 0.84). Dec 11: four puts VWAP-closed 07:15-07:30 PT, BA 08:15 PT; avg -1.18 %.
  Descriptive, same rule: H14 picks -0.13 % (44 trades; control -0.15); OLD top 5 -0.60 % (control -0.47, per-day difference -0.13, p 0.76).
- **H16** (pullback limit): 9 days, 45 picks, 26 filled (58 %), 17 with no order. Filled avg -0.02 % (stress -0.07), win 42 %, target 8 % / stop 38 %; per pick -0.01 %; control fills -0.25 %; per-day difference +0.21 pt (p 0.24). 26 of the >= 100 fills.
  Dec 11: all 5 filled (07:05-09:25 PT); HOOD +1.23 % and MSTR +2.10 % at the 12:45 close, NXPI / BE stopped (-1.63 / -2.93 %), BA -0.07 %; avg -0.26 %.
- **H17** (compression at a level): 9 days, 45 trades. Avg +0.06 % (stress +0.01), win 47 %, target 33 % / stop 53 %; control +0.01 %; per-day difference +0.05 pt (p 0.44).
  Dec 11: UBER SHORT, NXPI LONG target; ADBE, MRNA, GILD SHORT stopped; avg +0.12 %.
- H16 / H17: 0 pending days; newest Schwab 5-min bar is today.
- **H18** (RSI(2)): 9 signal dates, 21 signals; 17 closed, 4 pending (SHOP SHORT Dec 7; MRNA, GILD LONG Dec 10; NFLX SHORT Dec 11 -- new). Closed unchanged: mean net +3.45 %, excess +1.70 pt, win 76 %; block sign-flip p 0.25 on 2 signal dates. Decision at the later of 60 signal dates and 100 trades.
**H19** (realized vs implied): 4 qualifying days (Dec 2, 9, 10, 11), 20 rows. Mean ratio 0.69, median 0.53; day sign-flip p (ratio > 1) 0.88. Dec 11: 0.07-0.86 (NXPI, MSTR, RKLB, MCD, NBIS all moved less than the ATM IV implied by 12:45 PT). Script count incl. the late Dec 7-8 picks: 6 days, 30 rows, mean 0.66, median 0.63, p 0.96. Dec 1, 3, 4 missing. Too early, no conclusion (56 days and >= 180 rows to go).
**F1-F4: 8 logged days (Dec 2 Drive, Dec 3-11 repo).**
- F1: 160 signals; 140 scored. P1 right 36.4 % / wrong 37.9 %, edge -1.4 pt (p 0.75); S5 excess +0.68 (n 60, p 0.25). Dec 10 -> Dec 11: 7 / 7. 20 pending.
- F2: warm-up (needs 20 logged days).
- F3: 140 signals, 120 scored: right 41.7 % / wrong 35.8 %, edge +5.8 pt (p 0.31); S5 excess +1.15 (n 40, p 0.25). Dec 11 outcome: 10 / 8. 20 pending.
- F4: 343 scored. Net < 0: 176 tickers, hit 76.1 %. Net > 0: 167, hit 61.1 %. Two-proportion p 0.001. Dec 11's 49 pending.
- Too early, no conclusion (52 signal days to go).
**H9:** 11 qualifying days of 15 (Dec 11 gap -0.08 %, no signal), 7 right-first / 4 wrong-first; 13:00 PT signed mean -0.35 %.
**H10:** 9 triggers / 5 days (none Dec 11); P1 33.3 [12-65] / 33.3 %.
**H11:** GV-A 2 triggers, 0 / 0. GV-B 156 / 11 days (none Dec 11, SPY gap too small): P1 46.2 [38-54] / 28.8 %, +6.7 pt vs base; P2 49.4 / 44.9 (n 156). Too early, no conclusion.

**Forward tally:** 20 forward days (Nov 13-Dec 11).
- control_random -0.02 ATR (win 42 %, n 100); screener_top5 -0.06 ATR (win 37 %, n 95; -0.04 vs control).
- Above control: `time_1300-1500` (n 95, +0.03), `dot_fire_after_black` (n 27, +0.03), `dot_fire_after_hot` (+0.02), `dot_compressing_black` (+0.01).
- H1 / H2 / H4: 1,961 rows, no forward option prices, not testable.

**Real spreads (cumulative).**
- Cell-48 logger: no new file (2 days, 3,120 quotes). Profile x kind median / p75 / p90: A ATM 8.8 / 12.5 / 18.2; A delta 12.6 / 16.4 / 22.0; B ATM 6.1 / 9.3 / 12.8; B delta 9.7 / 12.7 / 18.6. By PT slot (median / p90): 06:30-07:30 14.2 / 31.8; 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Zero-bid 0 %.
- data/quotes (17 days to Dec 11): entry median A 10.0 % / B 10.6 % (p75 18.0 / 18.4, p90 33.8 / 28.6); +1 h A 8.2 / B 8.2; next day A 10.5 / B 9.7.
- By slot (A / B median): 06:30-07:30 10.9 / 13.6; 07:30-09:00 9.8 / 9.0; 09:00-11:00 8.4 / 8.7; 11:00-13:00 8.6 / 7.6. Joined to forward entries: A 10.1 % (n 304), B 10.9 % (n 304).
- Tradability logs unchanged.
- Implication unchanged: ~10 % at the ~7-DTE entries, at the 10 % stress case and ~2x the 5 % base. 8 % is reached only after ~09:00 PT.

**Paper bench** (paper-data `trades.csv`; bookkeeping only). Session on time (picks 07:04 PT; entries 06:48-09:48 PT; last exit 13:00 PT). SPY gap -0.09 % (not a gap day).
- 567 Dec 11 rows: 397 filled, 170 'entry limit not filled in 15 min'.
- Every family lost on the day: f twins about -4 to -19 %, w twins -9 to -22 %, c1 -3.9 to -14.9 %, c2 -9 to -25 %; originals 1 filled row (late scan, -12.0 %).
- Best: P0c1 / P4c1 -3.87 %. Worst: P10c2 -25.4 %, P10w / P2mw -21.6 %. By ticker, the puts into the rally (HPE, AMZN, INTC, CRWD, RKLB) lost most.
**Day winners (descriptive only, `research/WINNERS.md`):**
- Dec 11 direction: every stream lost; random control 'won' at -0.40 (1 / 3). OLD top 5, H13, H13b 0 / 4; H14 0 / 5; H8 0 / 1. F3 10 / 8, F1 7 / 7 (own category).
- Dec 11 shares: registered H17 +0.12 %; H16 -0.26 %; H15 -1.18 %. Paper: P0c1 / P4c1 -3.87 %.
- Leaderboard (P1 net per signal): H9 +0.27 (11), H11 GV-B +0.17 (156), F3 +0.06 (120), H13b +0.03 (67), H14 +0.02 (62), H10 0.00 (9), F1 -0.01 (140), H7 -0.03 (32), H13 -0.03 (69), OLD top 5 -0.12 (80), random -0.16 (80), H8 -0.21 (19). Scoreboard only.
**New-data check** (Drive since Dec 10 14:24 PT; not used or tested): `morning_2026-12-11.json` / `.csv` (06:37 PT); a Colab Schwab pull at 13:06-14:13 PT that rewrote `schwab5_ / schwab15_ / schwab30_2026-12`, `schwab_daily`, `schwab5_coverage.csv` and added a `_parts/` folder (per-ticker `30_*.csv.gz`, `daily.csv.gz`, `run.json`); a Colab `options_flow/flow_2026-12-11` (13:06 PT; the repo copy was used); the 'morning snapshot' notebook edited 14:13 PT; the Schwab token re-issued on Drive at 13:56 PT (not opened). paper-data: Dec 11 `picks_`, `fast_picks_`, `late_picks_`, `mtf_picks_`, `mtf_states_`, `quotes_`.
No credential file was opened.
**Automatic pull:** OK after a manual dispatch, the seventh run in a row. The scheduled research_pull still fires hours late (last scheduled run 02:36 PT Dec 11), so the daily run keeps dispatching it.
**Next:** F1 / F3 Dec 11 signals and Dec 11 P2 (top 5 / H13-H14) score Monday Dec 14; H18 SHOP closes Dec 14. No PR (nothing at a decision point).
Files: `research/results/2026-12-11_1423_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Run 2026-12-14 14:24 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`, `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py`, `implied_fwd.py`, `flow_fwd.py`; same arguments as Dec 3)
**Data.** No research_pull run after 13:05 PT (last scheduled run Sat 02:43 PT), so this run dispatched one at 14:24 PT. It succeeded in ~3 min: `schwab5_2026-12-14` (3,978 bars, 51 tickers, 06:30-12:55 PT), `schwab30_`, `daily_`, `options_flow/flow_2026-12-14` (22,026 contracts, 51 tickers).
**Weekend prints (new; input hygiene only, no rule change).** The repo now holds files for Sat Dec 12 / Sun Dec 13: `data/bars/2026-12-12` (11 rows: INTC, ORCL, CRWV, NFLX), `data/bars/2026-12-13` (1 BE row), and Schwab `schwab5_ / schwab30_` for both days (17 and 5 one-lot prints) plus one SPY row in the index bars. These are not NYSE sessions; left in, they would be read as the "next day" for Dec 11's P2 and as trading days by H16-H18. They were set aside in the scratch copy only (repo untouched); every stream was scored on NYSE days. Earlier weekends had no such files. Future runs should do the same.
`assemble`: 54 Schwab 5-min NYSE days through Dec 14. Flow: Dec 2 from Drive (only copy), Dec 3-14 from the repo; one source per day. data/bars Dec 14 complete; data/live/runs.csv last scan 12:45 PT.
Paper inputs from `paper-data` (`trades.csv` 3,013 rows; `picks_2026-12-14` is EMPTY: no 07:00 PT v2 picks today) plus Drive `picks_2026-12-02`. Cell-48 quotes, tradability logs and multi_entries_v2 re-downloaded from Drive, unchanged since Nov 24-25. All selftests pass; all scripts ran. `implied_fwd.py` crashes on an empty picks file (EmptyDataError), so the empty Dec 14 file was set aside: it counts as a day with 0 pick rows (script shows it as 'missing'). Script not edited.

**Top-5 direction, forward (frozen; qualifying after 2026-11-18): 17 days, 85 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 edge vs random (pt) | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 85 | 24.7 / 38.8 % [17-35] | 24.7 / 45.9 % | +15.7 (p 0.10) | 36 / 50 % (80) | 40 / 49 % |
| 08:00 PT | all | 85 | 23.5 / 36.5 % [16-34] | 24.7 / 29.4 % | +4.1 | 38 / 50 % (80) | 48 / 40 % |
| 09:00 PT | all | 85 | 21.2 / 30.6 % [14-31] | 35.3 / 23.5 % | -7.5 | 38 / 44 % (80) | 48 / 40 % |
| 07:00 PT | H7 | 33 | 33.3 / 33.3 % [20-50] | 27.1 / 40.7 % | +34.6 (p 0.07) | 44 / 38 % (32) | 45 / 45 % |
| 07:00 PT | H8 | 20 | 15.0 / 40.0 % [5-36] | 19.0 / 23.8 % | -25.0 | 26 / 63 % (19) | 35 / 40 % |
Dec 14 (SPCX, SHOP, MRVL, GOOG CALL; MRNA PUT): 1 right (MRNA) / 3 wrong (SPCX neither). H7 (MRNA) 1 / 0. H8 (MRVL) 0 / 1. Random 0 / 5. Dec 11 P2 scored: 0 / 4 (HOOD neither).

**H13 / H14 / H13b (checklist v2; qualifying from 2026-11-23): 15 forward days. Too early, no conclusion (decision at 60 days, 45 to go).**
- H13: 74 picks; P1 right 29.7 % [21-41] / wrong 33.8 %; edge vs baseline +9.0 pt (p 0.20); P2 edge +14.9 (n 69). Dec 14: MRVL, GLW, GOOG CALL; BKNG, MRNA PUT -> 2 / 3.
- H14: 67 picks; P1 right 31.3 % [22-43] / wrong 34.3 %; edge +20.0 pt (p 0.04); P2 edge +28.0 (n 62). Dec 14: MRVL, GLW, GOOG, BE CALL; BKNG PUT -> 1 / 4.
- H13b: 72 picks; P1 right 29.2 % [20-41] / wrong 30.6 %; edge +15.9 pt (p 0.04); P2 edge +22.4 (n 67). Dec 14: GLW, APH, VRT, GOOG CALL; MRNA PUT -> 1 / 4.
- Dec 11 P2 for all three: 0 right / 4 wrong. Right-first is now below wrong-first in all three; the "edge" is only vs the baseline.

**H15-H18 shares.** All too early, no conclusion (50 days to the decision).
- **H15** (v2 picks, VWAP-close exit): 10 days, 50 trades. Avg net -0.47 % (stress -0.52), win 26 %; random -0.35 %; per-day difference -0.13 pt (p 0.79). Dec 14: +0.39 % (BKNG PUT +1.89 % held to 12:45; MRVL / GLW / GOOG VWAP-closed 07:15 PT; MRNA 08:15 PT).
  Descriptive, same rule: H14 picks -0.10 % (49; control -0.15); OLD top 5 -0.55 % (control -0.44; per-day difference -0.11, p 0.74).
- **H16** (pullback limit): 10 days, 50 picks, 28 filled (56 %), 20 with no order. Filled avg +0.09 % (stress +0.04), win 46 %, target 11 % / stop 36 %; per pick +0.05 %; control fills -0.24 %; per-day difference +0.28 pt (p 0.16). 28 of the >= 100 fills.
  Dec 14: BKNG PUT target 07:55 PT (+1.61 %), MRNA PUT +1.50 % at 12:45; MRVL / GLW / GOOG no order (wrong side at 07:00).
- **H17** (compression at a level): 10 days, 50 trades. Avg +0.19 % (stress +0.14), win 50 %, target 34 % / stop 50 %; control +0.27 %; per-day difference -0.08 pt (p 0.63).
  Dec 14: all SHORT; LRCX, MRNA target; IBM, NVDA +1.08 / +1.79 % at 12:45; PLTR stopped; avg +1.37 %.
- H16 / H17: 0 pending days; newest Schwab 5-min bar is today.
- **H18** (RSI(2)): 10 signal dates, 21 signals; 18 closed, 3 pending (MRNA, GILD LONG Dec 10; NFLX SHORT Dec 11). SHOP SHORT (Dec 7) closed today: -11.29 % net, excess -14.92 pt. Closed: mean net +2.63 %, excess +0.78 pt, win 72 %; block sign-flip p 0.75 on 3 signal dates. No new signal Dec 14. Decision at the later of 60 signal dates and 100 trades.
**H19** (realized vs implied): unchanged at 4 qualifying days (Dec 2, 9, 10, 11), 20 rows; mean ratio 0.69, median 0.53. Dec 14: picks file empty (paper trader ran, no 07:00 PT picks) -> 0 rows. Script count incl. the late Dec 7-8 picks: 6 days, 30 rows, mean 0.66, median 0.63, p 0.96. Too early, no conclusion (56 days and >= 180 rows to go).
**F1-F4: 9 logged days (Dec 2 Drive, Dec 3-14 repo).**
- F1: 180 signals; 160 scored. P1 right 36.3 % / wrong 39.4 %, edge -3.1 pt (p 0.92); S5 excess +0.76 (n 80, p 0.13). Dec 11 -> Dec 14: 7 / 10. 20 pending.
- F2: warm-up (needs 20 logged days).
- F3: 160 signals, 140 scored: right 40.7 % / wrong 37.9 %, edge +2.9 pt (p 0.41); S5 excess +0.62 (n 60, p 0.38). Dec 14 outcome: 7 / 10. 20 pending.
- F4: 392 scored. Net < 0: 206 tickers, hit 78.6 %. Net > 0: 186, hit 62.9 %. Two-proportion p 0.0003. Dec 14's 49 pending.
- Too early, no conclusion (51 signal days to go).
**H9:** 12 qualifying days of 16 (Dec 14 gap +0.31 %, SHORT -> wrong-first; SPY +1.43 % against the short by 13:00 PT), 7 right-first / 5 wrong-first; 13:00 PT signed mean -0.21 %.
**H10:** 9 triggers / 5 days (none Dec 14); P1 33.3 [12-65] / 33.3 %.
**H11:** GV-A 2 triggers, 0 / 0. GV-B 159 / 12 days (Dec 14: MCD, ORCL, RKLB CALL -> 1 / 1): P1 45.9 [38-54] / 28.9 %, +0.6 pt vs base; P2 49.4 / 44.9 (n 156). Too early, no conclusion.

**Forward tally:** 21 forward days (Nov 13-Dec 14).
- control_random -0.03 ATR (win 40 %, n 105); screener_top5 -0.07 ATR (win 36 %, n 100; -0.03 vs control).
- Above control: `time_1300-1500` (n 100, +0.03), `time_1130-1300` (+0.02), `dot_fire_after_hot`, `dot_compressing_black`, `dot_fire_after_black` (n 29) (each +0.02), `exit_x4` (+0.01).
- H1 / H2 / H4: 2,087 rows, no forward option prices, not testable.

**Real spreads (cumulative).**
- Cell-48 logger: no new file (2 days, 3,120 quotes). Profile x kind median / p75 / p90: A ATM 8.8 / 12.5 / 18.2; A delta 12.6 / 16.4 / 22.0; B ATM 6.1 / 9.3 / 12.8; B delta 9.7 / 12.7 / 18.6. By PT slot (median / p90): 06:30-07:30 14.2 / 31.8; 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Zero-bid 0 %.
- data/quotes (18 days to Dec 14): entry median A 10.1 % / B 10.8 % (p75 18.1 / 18.8, p90 33.3 / 28.9); +1 h A 8.2 / B 8.2; next day A 10.5 / B 10.0.
- By slot (A / B median): 06:30-07:30 11.0 / 13.8; 07:30-09:00 9.8 / 9.1; 09:00-11:00 8.5 / 9.0; 11:00-13:00 8.6 / 7.6. Joined to forward entries: A 9.7 % (n 321), B 10.9 % (n 320).
- Tradability logs unchanged.
- Implication unchanged: ~10 % at the ~7-DTE entries, at the 10 % stress case and ~2x the 5 % base. 8 % is reached only after ~09:00 PT.

**Paper bench** (paper-data `trades.csv`; bookkeeping only). No 07:00 PT picks (empty picks file); entries came from the 5-min / later scans, 08:35-10:03 PT; last exit 12:55 PT. SPY gap +0.31 %.
- 239 Dec 14 rows: 169 filled, 70 'entry limit not filled in 15 min'. Rule sets with rows: 38 (f twins, w twins, c1, ST1 / ST2; no originals, no c2 / c3).
- By family (filled): f twins +7.7 % avg (107 fills); c1 -4.5 % (20); ST1 / ST2 -7.4 % (4); w twins -19.9 % (38).
- Best P4f +19.6 % (7 rows), P4mf +16.2 %; worst P4w -23.9 %, P8w / P5w -23.5 %. By ticker: MRVL, PLTR, VRT, ARM PUT won; BE and IBM PUT lost most.
**Day winners (descriptive only, `research/WINNERS.md`):**
- Dec 14 direction: H7 (MRNA PUT, 1 / 0). H11 GV-B 1 / 1; H13 2 / 3; OLD top 5 1 / 3; H14, H13b 1 / 4; H8 0 / 1; H9 0 / 1; random 0 / 5. F1, F3 7 / 10 each (own category).
- Dec 14 shares: H16 +1.55 % (2 fills); H17 +1.37 %; H15 +0.39 %. Paper: P4f +19.6 %.
- Leaderboard (P1 net per signal): H9 +0.17 (12), H11 GV-B +0.17 (159), F3 +0.03 (140), H7 0.00 (33), H10 0.00 (9), H13b -0.01 (72), F1 -0.03 (160), H14 -0.03 (67), H13 -0.04 (74), OLD top 5 -0.14 (85), random -0.21 (85), H8 -0.25 (20). Scoreboard only.
**New-data check** (Drive since Dec 11 14:23 PT; not used or tested): `morning_2026-12-14.json` / `.csv` (06:39 PT); 'morning snapshot' notebook edited 08:33 PT; Schwab token re-issued on Drive 06:39 / 08:32 PT and the old one renamed `.expired` (not opened). paper-data: new `alpaca_dryrun_2026-12-14.csv`, `alpaca_dryrun_summary.csv`, `st_picks_ / st_status_2026-12-14`, plus Dec 14 `fast_ / late_ / mtf_picks_`, `mtf_states_`, `quotes_`. research-log: three paper-trader commits today (empty-picks fix; no Friday entries, Friday 12:45 sell-all, 1-day max hold for P4 / P5; `retired.json` rule sets stop opening positions). These are paper rule changes made outside this run; frozen forward streams are unaffected.
No credential file was opened.
**Automatic pull:** OK after a manual dispatch, the eighth run in a row. The scheduled research_pull still doesn't fire after the close (last scheduled run Sat 02:43 PT). It also now writes weekend files (see above).
**Next:** F1 / F3 Dec 14 signals and Dec 14 P2 (top 5 / H13-H14) score Tue Dec 15; H18 MRNA / GILD close Dec 17, NFLX Dec 18. No PR (nothing at a decision point).
Files: `research/results/2026-12-14_1424_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Run 2026-12-15 14:23 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`, `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py`, `implied_fwd.py`, `flow_fwd.py`; same arguments as Dec 3)
**Data.** No research_pull run after 13:05 PT (only the 07:06 PT scheduled run), so this run dispatched one at 14:24 PT; it succeeded in ~3 min: `schwab5_2026-12-15`, `schwab30_`, `daily_`, `options_flow/flow_2026-12-15`. The Dec 12 / 13 weekend files were again set aside in the scratch copy only (repo untouched). `assemble`: 55 Schwab 5-min NYSE days through Dec 15. Flow: Dec 2 from Drive (only copy), Dec 3-15 from the repo; one source per day. data/bars Dec 15 complete.
Paper inputs from `paper-data` (`trades.csv` 3,713 rows; `picks_2026-12-15` has 5 picks) plus Drive `picks_2026-12-02`; the empty `picks_2026-12-14` was set aside as yesterday (`implied_fwd.py` crashes on it; script not edited). Cell-48 quotes, tradability logs and multi_entries_v2 re-downloaded from Drive, unchanged since Nov 24-25. All selftests pass; all scripts ran.

**Top-5 direction, forward (frozen; qualifying after 2026-11-18): 18 days, 90 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 edge vs random (pt) | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 90 | 25.6 / 37.8 % [18-35] | 25.6 / 44.4 % | +13.1 (p 0.13) | 36 / 51 % (85) | 38 / 52 % |
| 08:00 PT | all | 90 | 22.2 / 35.6 % [15-32] | 24.4 / 27.8 % | +2.8 | 39 / 49 % (85) | 46 / 42 % |
| 09:00 PT | all | 90 | 21.1 / 28.9 % [14-31] | 36.7 / 22.2 % | -8.7 | 38 / 45 % (85) | 48 / 40 % |
| 07:00 PT | H7 | 36 | 33.3 / 33.3 % [20-50] | 27.4 / 40.3 % | +28.6 (p 0.10) | 45 / 36 % (33) | 42 / 48 % |
| 07:00 PT | H8 | 22 | 13.6 / 40.9 % [5-33] | 18.2 / 27.3 % | -25.0 | 25 / 65 % (20) | 33 / 43 % |
Dec 15 (all PUT: IBM, GLW, C, BKNG, TJX): 2 right (BKNG, TJX) / 1 wrong (GLW). H7 (GLW, C, TJX) 1 / 1. H8 (IBM, GLW) 0 / 1. Random 2 / 1. Dec 14 P2 scored: 2 / 3 (SPCX, MRNA right).

**H13 / H14 / H13b (checklist v2; qualifying from 2026-11-23): 16 forward days. Too early, no conclusion (decision at 60 days, 44 to go).**
- H13: 79 picks; P1 right 31.6 % [22-43] / wrong 31.6 %; edge vs baseline +12.4 pt (p 0.12); P2 edge +13.5 (n 74). Dec 15: HPE, RKLB CALL; MCD, IBM, BKNG PUT -> 3 / 0.
- H14: 71 picks; P1 right 32.4 % [23-44] / wrong 33.8 %; edge +20.3 pt (p 0.03); P2 edge +24.6 (n 67). Dec 15: HPE, RKLB CALL; MCD, MRVL PUT -> 2 / 1.
- H13b: 77 picks; P1 right 29.9 % [21-41] / wrong 29.9 %; edge +17.0 pt (p 0.03); P2 edge +19.7 (n 72). Dec 15: CSCO, ADBE, TJX, MCD, MRNA PUT -> 2 / 1.
- Dec 14 P2: H13 2 / 3, H14 1 / 4, H13b 1 / 4. Right-first still only equals wrong-first; the "edge" is vs the baseline, and p 0.03 on 16 of 60 days is not a decision.

**H15-H18 shares.** All too early, no conclusion (49 days to the H15-H17 decision).
- **H15** (v2 picks, VWAP-close exit): 11 days, 55 trades. Avg net -0.41 % (stress -0.46), win 29 %; random -0.37 %; per-day difference -0.04 pt (p 0.59). Dec 15: +0.28 % (BKNG PUT +1.55 %, MCD PUT +0.53 % held to 12:45; HPE +0.65 %; IBM -0.71 %, RKLB -0.64 % VWAP-closed).
  Descriptive, same rule: H14 picks -0.09 % (53; control -0.18; diff +0.10, p 0.26); OLD top 5 -0.48 % (control -0.50; diff +0.02, p 0.45).
- **H16** (pullback limit): 11 days, 55 picks, 30 filled (55 %), 21 no order. Filled avg +0.18 % (stress +0.13), win 47 %, target 13 % / stop 33 %; per pick +0.10 %; control fills -0.18 %; per-day difference +0.33 pt (p 0.10). 30 of the >= 100 fills.
  Dec 15: RKLB CALL filled 07:05, target 07:55 PT (+3.41 % net); IBM PUT filled 08:15, -0.61 % at 12:45; MCD / BKNG unfilled; HPE no order.
- **H17** (compression at a level): 11 days, 55 trades. Avg +0.10 % (stress +0.05), win 45 %, target 31 % / stop 53 %; control +0.21 %; per-day difference -0.11 pt (p 0.69). Dec 15: INTC, CRWD, ANET SHORT and TJX LONG stopped, LRCX -0.61 % at 12:45; avg net -0.82 % (control -0.35 %).
- H16 / H17: 0 pending days; newest Schwab 5-min bar is today.
- **H18** (RSI(2)): 11 signal dates, 23 signals; 18 closed (unchanged: mean net +2.63 %, excess +0.78 pt, win 72 %, block p 0.75 on 3 signal dates), 5 pending (MRNA, GILD LONG Dec 10; NFLX SHORT Dec 11; new Dec 15: ORCL SHORT, IBM LONG).
**H19** (realized vs implied): Dec 15 picks scored (CSCO 1.42, TJX 0.70, MCD 0.58, ADBE 0.41, MRNA 0.32; day mean 0.68). Qualifying 07:00 PT days: 5 (Dec 2, 9, 10, 11, 15), 25 rows; mean ratio 0.69, median 0.58. Script count incl. the late Dec 7-8 picks: 7 days, 35 rows, mean 0.66, median 0.62, p 0.97. Too early, no conclusion (>= 175 rows to go).
**F1-F4: 10 logged days (Dec 2 Drive, Dec 3-15 repo).**
- F1: 200 signals, 180 scored: P1 right 35.6 % / wrong 37.2 %, edge -1.7 pt (p 0.77); S5 excess +1.17 (n 100, p 0.06). Dec 14 -> Dec 15: 6 / 4. 20 pending.
- F2: warm-up (needs 20 logged days).
- F3: 180 signals, 160 scored: right 40.0 % / wrong 36.9 %, edge +3.1 pt (p 0.38); S5 excess +0.65 (n 80, p 0.19). Dec 15 outcome: 7 / 6. 20 pending.
- F4: 441 scored. Net < 0: 238 tickers, hit 77.3 %; net > 0: 203, hit 62.1 %; two-proportion p 0.0002. Dec 15's 49 pending.
- Too early, no conclusion (50 signal days to go).
**H9:** 13 qualifying days of 17 (Dec 15 gap +0.53 %, SHORT -> right-first; SPY +1.80 % in the short's favour by 13:00 PT), 8 right-first / 5 wrong-first; 13:00 PT signed mean -0.05 %.
**H10:** 9 triggers / 5 days (none Dec 15); P1 33.3 [12-65] / 33.3 %.
**H11:** GV-A 2 triggers, 0 / 0. GV-B 160 / 13 days (Dec 15: ORCL CALL -> wrong-first): P1 45.6 [38-53] / 29.4 %, -6.0 pt vs base; P2 48.4 / 45.3 (n 159). Too early, no conclusion.

**Forward tally:** 22 forward days (Nov 13-Dec 15).
- control_random -0.02 ATR (win 42 %, n 110); screener_top5 -0.06 ATR (win 37 %, n 105; -0.03 vs control).
- Above control: `time_1300-1500` (+0.03), `dot_compressing_black` (+0.02), `time_1130-1300` (+0.01), `dot_fire_after_black` (n 32), `exit_x4`, `dot_fire_after_hot` (each +0.01).
- H1 / H2 / H4: 2,214 rows, no forward option prices, not testable.

**Real spreads (cumulative).**
- Cell-48 logger: no new file (2 days, 3,120 quotes). Profile x kind median / p75 / p90 unchanged: A ATM 8.8 / 12.5 / 18.2; A delta 12.6 / 16.4 / 22.0; B ATM 6.1 / 9.3 / 12.8; B delta 9.7 / 12.7 / 18.6. By PT slot (median / p90): 06:30-07:30 14.2 / 31.8; 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Zero-bid 0 %.
- data/quotes (19 days to Dec 15): entry median A 10.3 % / B 10.9 % (p75 18.2 / 18.8, p90 33.3 / 29.6); +1 h A 8.3 / B 8.2; next day A 10.6 / B 10.0.
- By slot (A / B median): 06:30-07:30 11.4 / 13.7; 07:30-09:00 9.9 / 9.2; 09:00-11:00 8.6 / 8.9; 11:00-13:00 8.3 / 7.5. Joined to forward entries: A 10.3 % (n 336), B 11.0 % (n 335).
- Tradability logs unchanged.
- Implication unchanged: ~10-11 % at the ~7-DTE entries, at or above the 10 % stress case and ~2x the 5 % base. 8 % is reached only after ~09:00 PT.

**Paper bench** (paper-data `trades.csv`; bookkeeping only). 07:00 PT picks today (CSCO, ADBE, TJX, MCD, MRNA PUT); entries 06:47-10:04 PT; last exit 13:00 PT. SPY gap +0.53 %.
- 691 Dec 15 rows across 70 rule sets: 575 filled, 116 'entry limit not filled in 15 min'.
- By family (filled, mean ret): w twins 0.0 % (127); originals -4.9 % (7); c1 -5.2 % (19); c2 -6.3 % (18); c3 -9.0 % (17); f twins -9.4 % (387).
- Best P4mw / P4mgw +9.1 %, P5c1 +3.9 %; worst P5c3 -16.1 %, P5mf -15.7 %, P5f -15.3 %. By ticker: AMZN PUT, PLTR CALL, VRT PUT won; CRWD CALL, SPCX PUT, COHR PUT lost most.
- Dec 14 now has 248 rows (was 239 at yesterday's run); the catalog is rebuilt from the full file.
**Day winners (descriptive only, `research/WINNERS.md`):**
- Dec 15 direction: H9 (SPY SHORT, 1 / 0); H13 3 / 0; H14, H13b, OLD top 5, random 2 / 1; H7 1 / 1; H8 0 / 1; H11 GV-B 0 / 1. F1 6 / 4, F3 7 / 6 (own category).
- Dec 15 shares: H16 +1.40 % (2 fills); H15 +0.28 %; H17 -0.82 %. Paper: P4mw / P4mgw +9.1 %.
- Leaderboard (P1 net per signal): H9 +0.23 (13), H11 GV-B +0.16 (160), F3 +0.03 (160), H7 0.00 (36), H10 0.00 (9), H13 0.00 (79), H13b 0.00 (77), H14 -0.01 (71), F1 -0.02 (180), OLD top 5 -0.12 (90), random -0.19 (90), H8 -0.27 (22). Scoreboard only.
**New-data check** (Drive since Dec 14 14:24 PT; not used or tested): 'DIRECTIONAL EDGE' notebook re-run ~10:16 PT, with a new `others_regime_by_day.csv` and a re-saved `daily_universe.csv.gz`; `morning_2026-12-15.json` / `.csv` (06:35 PT); 'morning snapshot' notebook edited; Schwab token file re-saved 06:35 PT (not opened). paper-data: new `selector_board.csv`, `selector_chosen.json`, `selector_track.csv`, `alpaca_state.json` (from 06:29 PT), `alpaca_exec_2026-12-15.csv` and `rc_picks_2026-12-15.csv` (new file types), plus the usual Dec 15 picks / quotes / states files. main: Alpaca sender commits (13:18-13:35 PT). These are paper-side changes made outside this run; frozen forward streams are unaffected.
No credential file was opened.
**Automatic pull:** OK after a manual dispatch, the ninth run in a row. The scheduled research_pull still doesn't fire after the close (today's only scheduled run was 07:06 PT).
**Next:** F1 / F3 Dec 15 signals and Dec 15 P2 (top 5 / H13-H14) score Wed Dec 16; H18 MRNA / GILD close Dec 17, NFLX Dec 18, ORCL / IBM Dec 22. No PR (nothing at a decision point).
Files: `research/results/2026-12-15_1423_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Run 2026-12-16 14:23 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`, `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py`, `implied_fwd.py`, `flow_fwd.py`; same arguments as Dec 3)
**Data.** No research_pull run after 13:05 PT (only the 01:20 PT scheduled run), so this run dispatched one at 14:24 PT; it succeeded in ~3 min: `schwab5_2026-12-16`, `schwab30_`, `options_flow/flow_2026-12-16`. The Dec 12 / 13 weekend files (in `bars_schwab/`, `data/bars/`, `data/bars5/`) were set aside in the scratch copy only (repo untouched); a first pass that left the `data/bars` ones in added a phantom Dec 12 day to the checklist count and was discarded. `assemble`: 56 Schwab 5-min NYSE days through Dec 16. Flow: Dec 2 from Drive (only copy), Dec 3-16 from the repo; one source per day. data/bars Dec 16 complete.
Paper inputs from `paper-data` (`trades.csv` 4,087 rows; `picks_2026-12-16` has 4 tickers); the empty `picks_2026-12-14` set aside as before. Cell-48 quotes, tradability logs and multi_entries_v2 re-downloaded from Drive, unchanged since Nov 24-25. All selftests pass; all scripts ran.

**Top-5 direction, forward (frozen; qualifying after 2026-11-18): 19 days, 95 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 edge vs random (pt) | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 95 | 24.2 / 41.1 % [17-34] | 25.3 / 45.3 % | +9.3 (p 0.21) | 36 / 50 % (90) | 37 / 52 % |
| 08:00 PT | all | 95 | 24.2 / 34.7 % [17-34] | 27.4 / 27.4 % | +0.8 | 37 / 50 % (90) | 44 / 43 % |
| 09:00 PT | all | 95 | 23.2 / 29.5 % [16-33] | 35.8 / 25.3 % | -5.1 | 36 / 44 % (90) | 48 / 40 % |
| 07:00 PT | H7 | 37 | 32.4 / 35.1 % [20-49] | 28.6 / 39.7 % | +28.6 (p 0.10) | 42 / 36 % (36) | 40 / 48 % |
| 07:00 PT | H8 | 24 | 12.5 / 45.8 % [4-31] | 16.7 / 33.3 % | -22.2 | 23 / 68 % (22) | 32 / 45 % |
Dec 16 (AMZN, RKLB, MRNA, SHOP PUT; HPE CALL; SPY gap +0.49 % and the market rose): 0 right / 5 wrong. H7 (HPE) 0 / 1. H8 (AMZN, HPE) 0 / 2. Random 1 / 3. Dec 15 P2 scored: 1 / 2 (BKNG right; IBM, GLW wrong).

**H13 / H14 / H13b (checklist v2; qualifying from 2026-11-23): 17 forward days. Too early, no conclusion (decision at 60 days, 43 to go).**
- H13: 84 picks; P1 right 29.8 % [21-40] / wrong 35.7 %; edge vs baseline +6.5 pt (p 0.29); P2 edge +16.5 (n 79). Dec 16: RKLB, SHOP, PLTR, MRNA, AMZN PUT -> 0 / 5.
- H14: 74 picks; P1 right 31.1 % [22-42] / wrong 36.5 %; edge +16.0 pt (p 0.10); P2 edge +26.1 (n 71). Dec 16: RKLB, SHOP, PLTR PUT -> 0 / 3.
- H13b: 81 picks; P1 right 28.4 % [20-39] / wrong 32.1 %; edge +12.8 pt (p 0.11); P2 edge +21.2 (n 77). Dec 16: RKLB, PLTR, CRWD PUT, NFLX CALL -> 0 / 3.
- Dec 15 P2: H13 4 / 1, H14 3 / 1, H13b 3 / 1. Wrong-first now exceeds right-first in all three; yesterday's p 0.03 (H14, H13b) is gone after one day, which is why nothing is read before day 60.

**H15-H18 shares.** All too early, no conclusion (48 days to the H15-H17 decision).
- **H15** (v2 picks, VWAP-close exit): 12 days, 60 trades. Avg net -0.53 % (stress -0.58), win 27 %; random -0.38 %; per-day difference -0.14 pt (p 0.78). Dec 16: -1.87 % (all five puts VWAP-closed at 07:15 PT; RKLB -3.54 %).
  Descriptive, same rule: H14 picks -0.22 % (56; control -0.21; diff -0.06, p 0.61); OLD top 5 -0.57 % (control -0.56; diff -0.01, p 0.53).
- **H16** (pullback limit): 12 days, 60 picks, 35 filled (58 %), 21 no order. Filled avg +0.14 % (stress +0.09), win 46 %, target 14 % / stop 37 %; per pick +0.08 %; control fills -0.37 %; per-day difference +0.39 pt (p 0.06). 35 of the >= 100 fills.
  Dec 16: all 5 filled 07:05-07:15 PT; RKLB target 07:30 (+3.34 % net), SHOP +0.28 % at 12:45; PLTR, MRNA, AMZN stopped. Day avg -0.08 %.
- **H17** (compression at a level): 12 days, 60 trades. Avg -0.01 % (stress -0.06), win 42 %, target 28 % / stop 57 %; control +0.20 %; per-day difference -0.20 pt (p 0.81). Dec 16: BKNG, HOOD, NKE SHORT and NBIS, CRWD LONG all stopped; avg -1.15 %.
- H16 / H17: 0 pending days; newest Schwab 5-min bar is today.
- **H18** (RSI(2)): 12 signal dates, 24 signals; 18 closed (unchanged: mean net +2.63 %, excess +0.78 pt, win 72 %, block p 0.75 on 3 signal dates), 6 pending (MRNA, GILD LONG Dec 10; NFLX SHORT Dec 11; ORCL SHORT, IBM LONG Dec 15; new Dec 16: MRVL SHORT).
**H19** (realized vs implied): Dec 16 picks scored (RKLB 0.85, PLTR 0.84, NFLX 0.60, CRWD 0.25; day mean 0.64). Script count: 8 days with a picks file (4 of 12 trading days missing), 39 rows; mean ratio 0.66, median 0.62, p 0.985. Realized is still ~2/3 of the IV-implied move. Too early, no conclusion (>= 161 rows to go).
**F1-F4: 11 logged days (Dec 2 Drive, Dec 3-16 repo).**
- F1: 220 signals, 200 scored: P1 right 35.0 % / wrong 39.0 %, edge -4.0 pt (p 0.91); S5 excess +0.72 (n 120, p 0.15). Dec 15 -> Dec 16: 6 / 11. 20 pending.
- F2: warm-up (needs 20 logged days).
- F3: 200 signals, 180 scored: right 39.4 % / wrong 38.3 %, edge +1.1 pt (p 0.47); S5 excess +0.32 (n 100, p 0.31). Dec 16 outcome: 7 / 10. 20 pending.
- F4: 490 scored. Net < 0: 271 tickers, hit 76.8 %; net > 0: 219, hit 63.9 %; two-proportion p 0.0009. Dec 16's 49 pending.
- No BH pass. Too early, no conclusion (49 signal days to go).
**H9:** 14 qualifying days of 18 (Dec 16 gap +0.49 %, SHORT -> right-first, but SPY closed the 13:00 PT mark -0.61 % against the short), 9 right-first / 5 wrong-first; 13:00 PT signed mean -0.09 %.
**H10:** 9 triggers / 5 days (none Dec 16); P1 33.3 [12-65] / 33.3 %.
**H11:** GV-A 2 triggers, 0 / 0. GV-B 175 / 14 days (Dec 16: 15 CALL triggers, 6 right / 9 wrong): P1 45.1 [38-52] / 32.0 %, -4.7 pt vs base; P2 48.1 / 45.6 (n 160). Too early, no conclusion.

**Forward tally:** 23 forward days (Nov 13-Dec 16).
- control_random -0.03 ATR (win 41 %, n 115); screener_top5 -0.06 ATR (win 36 %, n 110; -0.03 vs control).
- Above control: `time_1300-1500` (+0.04), `dot_fire_after_black` (+0.03, n 34), `dot_compressing_black` (+0.02), `time_1130-1300`, `dot_fire_after_hot` (each +0.01), `exit_x4` (+0.01).
- H1 / H2 / H4: 2,341 rows, no forward option prices, not testable.

**Real spreads (cumulative).**
- Cell-48 logger: no new file (2 days, 3,120 quotes). Profile x kind median / p75 / p90 unchanged: A ATM 8.8 / 12.5 / 18.2; A delta 12.6 / 16.4 / 22.0; B ATM 6.1 / 9.3 / 12.8; B delta 9.7 / 12.7 / 18.6. By PT slot (median / p90): 06:30-07:30 14.2 / 31.8; 07:30-09:00 11.1 / 18.9; 09:00-11:00 9.1 / 17.7; 11:00-13:00 8.1 / 15.5. Zero-bid 0 %.
- data/quotes (20 days to Dec 16): entry median A 10.4 % / B 11.0 % (p75 18.7 / 18.9, p90 34.1 / 29.7); +1 h A 8.4 / B 8.2; next day A 10.9 / B 10.0.
- By slot (A / B median): 06:30-07:30 11.7 / 13.8; 07:30-09:00 10.2 / 9.2; 09:00-11:00 8.7 / 8.8; 11:00-13:00 8.3 / 7.6. Joined to forward entries: A 10.6 % (n 354), B 11.5 % (n 353).
- Tradability logs unchanged.
- Implication unchanged: ~10-11 % at the ~7-DTE entries, at or above the 10 % stress case and ~2x the 5 % base. 8 % is reached only after ~09:00 PT.

**Paper bench** (paper-data `trades.csv`; bookkeeping only). 07:00 PT picks today (RKLB, PLTR, CRWD PUT; NFLX CALL); entries 06:46-10:04 PT; last exit 12:50 PT. SPY gap +0.48 %.
- 346 Dec 16 rows across 66 rule sets: 305 filled, 41 'entry limit not filled in 15 min'.
- By family (filled, mean ret): RC +7.5 % (2); ST -4.3 % (9); c3 -7.9 % (7); c2 -8.1 % (16); f twins -13.7 % (149); originals / other -14.3 % (23); w twins -15.3 % (87); c1 -17.9 % (12).
- Best RC +7.5 %, P6m +0.6 %; worst P3mf / P5mf -23.6 %, P5c1 -22.0 %. By ticker: GOOG CALL, ANET CALL, SPCX PUT won; NBIS PUT, ORCL PUT, SHOP PUT lost most.
- Dec 15 now has 719 rows (was 691 at yesterday's run); the catalog is rebuilt from the full file.
**Day winners (descriptive only, `research/WINNERS.md`):**
- Dec 16 direction: H9 (SPY SHORT, 1 / 0); random 1 / 3; H11 GV-B 6 / 9; OLD top 5 0 / 5, H13 0 / 5, H14 0 / 3, H13b 0 / 3, H7 0 / 1, H8 0 / 2. F3 7 / 10, F1 6 / 11 (own category).
- Dec 16 shares: H16 -0.08 % (5 fills); H17 -1.15 %; H15 -1.87 %. Paper: RC +7.5 %.
- Leaderboard (P1 net per signal): H9 +0.29 (14), H11 GV-B +0.13 (175), F3 +0.01 (180), H10 0.00 (9), H7 -0.03 (37), F1 -0.04 (200), H13b -0.04 (81), H14 -0.05 (74), H13 -0.06 (84), OLD top 5 -0.17 (95), random -0.20 (95), H8 -0.33 (24). Scoreboard only.
**New-data check** (Drive since Dec 15 14:23 PT; not used or tested): `morning_2026-12-16.json` / `.csv` and the 'morning snapshot' notebook (06:47 PT); Schwab token file re-saved 06:47 PT (not opened). paper-data: the usual Dec 16 picks / states / Alpaca files. main: new `dash/PROTOCOL.md` (paper-side strategy protocol, day 0 = Dec 15, automatic promotion on the Alpaca paper account), Alpaca sender cap changes and a trade-autopsy script. These are paper-side changes; frozen forward streams are unaffected.
No credential file was opened.
**Automatic pull:** OK after a manual dispatch, the tenth run in a row. The scheduled research_pull still doesn't fire after the close (today's only scheduled run was 01:20 PT).
**Next:** F1 / F3 Dec 16 signals and Dec 16 P2 (top 5 / H13-H14) score Thu Dec 17; H18 MRNA / GILD close Dec 17, NFLX Dec 18, ORCL / IBM Dec 22, MRVL Dec 23. No PR (nothing at a decision point).
Files: `research/results/2026-12-16_1423_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Run 2026-12-17 14:23 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`, `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py`, `implied_fwd.py`, `flow_fwd.py`; same arguments as Dec 3)
**Data.** No research_pull run after 13:05 PT (only the 17:35 PT Dec 16 scheduled run), so this run dispatched one at 14:24 PT; it succeeded in ~3 min: `schwab5_2026-12-17` (3,978 bars, 51 tickers), `schwab30_`, `options_flow/flow_2026-12-17` (19,524 contracts, 51 tickers). Dec 12 / 13 weekend files set aside in the scratch copy only, as before. `assemble`: 57 Schwab 5-min NYSE days through Dec 17. Flow: Dec 2 from Drive (only copy), Dec 3-17 repo; one source per day. data/bars Dec 17 complete.
Paper inputs from `paper-data` (`trades.csv` 4,135 rows; `picks_2026-12-17` 5 tickers; empty `picks_2026-12-14` set aside). Cell-48 quotes, tradability logs, multi_entries_v2 re-downloaded from Drive, unchanged since Nov 24-25. All selftests pass; all scripts ran.

**Top-5 direction, forward (frozen; qualifying after 2026-11-18): 20 days, 100 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 edge vs random (pt) | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 100 | 26.0 / 40.0 % [18-35] | 27.0 / 43.0 % | +7.8 (p 0.24) | 34 / 53 % (95) | 36 / 54 % |
| 08:00 PT | all | 100 | 26.0 / 33.0 % [18-35] | 28.0 / 28.0 % | +3.8 | 38 / 49 % (95) | 44 / 44 % |
| 09:00 PT | all | 100 | 25.0 / 28.0 % [18-34] | 36.0 / 25.0 % | -2.8 | 37 / 44 % (95) | 46 / 42 % |
| 07:00 PT | H7 | 38 | 31.6 / 34.2 % [19-47] | 28.8 / 37.9 % | +26.7 (p 0.10) | 41 / 38 % (37) | 41 / 48 % |
| 07:00 PT | H8 | 24 | 12.5 / 45.8 % [4-31] | 16.0 / 32.0 % | -22.2 | 21 / 71 % (24) | 29 / 50 % |
Dec 17 (MCD PUT; PLTR, MSTR, COIN, HOOD CALL; SPY gap +1.26 %, market rose): 3 right (PLTR, COIN, HOOD) / 1 wrong (MSTR). H7 (MCD) 0 / 0. H8: no signal. Random 3 / 0. Dec 16 P2 scored: 0 / 5.

**H13 / H14 / H13b (checklist v2; qualifying from 2026-11-23): 18 forward days. Too early, no conclusion (decision at 60 days, 42 to go).**
- H13: 89 picks; P1 right 30.3 % [22-41] / wrong 34.8 %; edge vs baseline +5.6 pt (p 0.31); P2 edge +11.6 (n 84). Dec 17: MSTR, COIN, HOOD, BA, XOM CALL -> 2 / 1.
- H14: 79 picks; P1 right 31.6 % [22-43] / wrong 35.4 %; edge +14.3 pt (p 0.11); P2 edge +22.4 (n 74). Dec 17: same five -> 2 / 1.
- H13b: 86 picks; P1 right 31.4 % [23-42] / wrong 30.2 %; edge +15.0 pt (p 0.07); P2 edge +21.0 (n 81). Dec 17: COIN, BA, COHR, C, CSCO CALL -> 4 / 0.
- Dec 16 P2: H13 0 / 5, H14 0 / 3, H13b 2 / 2.

**H15-H18 shares.** All too early, no conclusion (47 days to the H15-H17 decision).
- **H15** (v2 picks, VWAP-close exit): 13 days, 65 trades. Avg net -0.44 % (stress -0.49), win 28 %; random -0.37 %; per-day difference -0.07 pt (p 0.65). Dec 17: +0.66 % (HOOD +3.32, COIN +1.83 held to 12:45; MSTR -1.60).
  Descriptive, same rule: H14 picks -0.15 % (61; control -0.12; diff -0.08, p 0.63); OLD top 5 -0.48 % (control -0.55; diff +0.08, p 0.35).
- **H16** (pullback limit): 13 days, 65 picks, 37 filled (57 %), 21 no order. Filled avg +0.22 % (stress +0.17), win 49 %, target 14 % / stop 35 %; per pick +0.12 %; control fills -0.44 %; per-day difference +0.50 pt (p 0.027). 37 of the >= 100 fills, 13 of 60 days.
  Dec 17: MSTR filled 07:25 (+2.56 % at 12:45), XOM 07:05 (+0.44 %); COIN, HOOD, BA unfilled. p is near the 0.025 line on 13 days; that is not a decision (and BH over H15-H17 applies at day 60).
- **H17** (compression at a level): 13 days, 65 trades. Avg -0.04 % (stress -0.09), win 40 %, target 28 % / stop 58 %; control +0.17 %; per-day difference -0.21 pt (p 0.83). Dec 17: GILD SHORT target (+1.03 %); NFLX, CRM, BKNG, NKE SHORT stopped.
- H16 / H17: 0 pending days; newest Schwab 5-min bar is today.
- **H18** (RSI(2)): 13 signal dates, 34 signals; 20 closed (MRNA +0.76 %, GILD -8.72 % closed today): mean net +1.97 %, excess -0.25 pt, win 70 %, block p 0.88 on 4 signal dates. 14 pending (NFLX Dec 11; ORCL, IBM Dec 15; MRVL Dec 16; new Dec 17: 10 SHORTs NVDA, INTC, CRWV, LRCX, QCOM, VRT, SMCI, GLW, ARM, HPE).
**H19** (realized vs implied): Dec 17 picks scored (COIN 0.46, BA 0.05, COHR 0.98, C 0.67, CSCO 0.85; day mean 0.60). 9 days with a picks file (4 of 13 missing), 44 rows; mean ratio 0.65, median 0.63, p 0.991. Too early, no conclusion (>= 156 rows to go).
**F1-F4: 12 logged days (Dec 2 Drive, Dec 3-17 repo).**
- F1: 240 signals, 220 scored: P1 right 34.5 % / wrong 38.2 %, edge -3.6 pt (p 0.91); S5 excess +0.40 (n 140, p 0.27). Dec 16 -> Dec 17: 6 / 6. 20 pending.
- F2: warm-up (needs 20 logged days).
- F3: 220 signals, 200 scored: 38.5 / 38.5 %, edge 0.0 (p 0.50); S5 excess +0.47 (n 120, p 0.17). Dec 17 outcome: 6 / 8. 20 pending.
- F4: 539 scored. Net < 0: 299, hit 74.6 %; net > 0: 240, hit 64.6 %; p 0.006. Dec 17's 49 pending.
- No BH pass. Too early, no conclusion (48 signal days to go).
**H9:** 15 qualifying days of 19 (Dec 17 gap +1.26 %, SHORT -> wrong-first; SPY 13:00 PT -2.01 % against the short), 9 right-first / 6 wrong-first; 13:00 PT signed mean -0.22 %.
**H10:** 9 triggers / 5 days (none Dec 17); P1 33.3 [12-65] / 33.3 %.
**H11:** GV-A 2 triggers, 0 / 0. GV-B 201 / 15 days (Dec 17: 26 CALL triggers, 6 right / 7 wrong): P1 42.3 [36-49] / 31.3 %, -2.9 pt vs base; P2 44.0 / 50.3 (n 175). Too early, no conclusion.

**Forward tally:** 24 forward days (Nov 13-Dec 17).
- control_random -0.02 ATR (win 43 %, n 120); screener_top5 -0.05 ATR (win 38 %, n 115; -0.03 vs control).
- Above control: `time_1300-1500` (+0.03), `dot_fire_after_black` (+0.02, n 34), `dot_compressing_black` (+0.01), `time_1130-1300`, `dot_fire_after_hot` (each +0.01), `exit_x4` (+0.00).
- H1 / H2 / H4: 2,462 rows, no forward option prices, not testable.

**Real spreads (cumulative).**
- Cell-48 logger: no new file (2 days, 3,120 quotes); profile x kind and slot figures unchanged (A ATM 8.8 / 12.5 / 18.2; B ATM 6.1 / 9.3 / 12.8; slot medians 14.2 / 11.1 / 9.1 / 8.1). Zero-bid 0 %.
- data/quotes (21 days to Dec 17): entry median A 10.5 % / B 11.1 % (p75 18.9 / 18.9, p90 34.8 / 29.7); +1 h A 8.5 / B 8.2; next day A 10.9 / B 9.8.
- By slot (A / B median): 06:30-07:30 11.8 / 13.7; 07:30-09:00 10.3 / 9.2; 09:00-11:00 8.8 / 8.7; 11:00-13:00 8.3 / 7.6. Joined to forward entries: A 10.7 % (n 361), B 11.6 % (n 360).
- Tradability logs unchanged. Implication unchanged: ~10-11 % at the ~7-DTE entries, at or above the 10 % stress case and ~2x the 5 % base; 8 % only after ~09:00 PT. (All five Dec 17 paper picks were skipped 'spread > 8%'.)

**Paper bench** (paper-data `trades.csv`; bookkeeping only). 07:00 PT picks (COIN, BA, COHR, C, CSCO CALL) all gated out 'spread > 8%'. 48 Dec 17 rows across 24 rule sets, all filled (RKLB PUT, SMCI CALL, COIN / HOOD / BE CALL); entries 07:10-10:21 PT, last exit 12:55 PT. Mean ret -9.5 %; by ticker SMCI +7.9, HOOD +6.7, RKLB -23.0, COIN -25.1, BE -26.9. Best P4mgf +17.8 % (SMCI, holds overnight), worst ST1 -31.3 % (BE). Dec 16 unchanged at 346 rows.
**Day winners (descriptive only, `research/WINNERS.md`):**
- Dec 17 direction: H13b 4 / 0 (+0.80); random 3 / 0; OLD top 5 3 / 1; H13 / H14 2 / 1; H11 GV-B 6 / 7; H9 0 / 1; H7 0 / 0. F1 6 / 6, F3 6 / 8 (own category).
- Dec 17 shares: H16 +1.50 % (2 fills); H15 +0.66 %; H17 -0.35 %. Paper: P4gf -2.07 % (best mean of a rule set).
- Leaderboard (P1 net per signal): H9 +0.20 (15), H11 GV-B +0.11 (201), H13b +0.01 (86), F3 0.00 (200), H10 0.00 (9), H7 -0.03 (38), H13 -0.04 (89), H14 -0.04 (79), F1 -0.04 (220), OLD top 5 -0.14 (100), random -0.16 (100), H8 -0.33 (24). Scoreboard only.
**New-data check** (Drive since Dec 16 14:23 PT; not used or tested): `morning_2026-12-17.json` / `.csv` and the 'morning snapshot' notebook (06:42 PT); Schwab token file re-saved 06:42 PT (not opened). main: paper-side selector / Live Paper changes ('early winners' on Live Paper, whole-S&P 500 rule), a sender 'no-comeback stop', a rule-revisions log, and a 1-minute bars backfill mode. Paper-side only; frozen forward streams unaffected.
No credential file was opened.
**Automatic pull:** OK after a manual dispatch, the eleventh run in a row. The scheduled research_pull still doesn't fire after the close (last scheduled run 17:35 PT Dec 16).
**Next:** F1 / F3 Dec 17 signals and Dec 17 P2 score Fri Dec 18; H18 NFLX closes Dec 18, ORCL / IBM Dec 22, MRVL Dec 23, the ten Dec 17 shorts Dec 24 (half day). No PR (nothing at a decision point).
Files: `research/results/2026-12-17_1423_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Run 2026-12-21 14:24 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`, `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py`, `implied_fwd.py`, `flow_fwd.py`; same arguments as Dec 3)
**Data.** No forward run on Fri Dec 18 (no session that day), so Dec 18 and Dec 21 were both scored today. The scheduled research_pull did fire after the close on Dec 17 (15:51 PT) and Dec 18 (15:52 PT), so `schwab5_ / schwab30_ / flow_2026-12-18` were already there (3,978 bars; 19,382 contracts). For today, no run after 13:05 PT, so this run dispatched one at 14:24 PT; it succeeded in ~4 min: `schwab5_2026-12-21` (3,900 bars, **50 tickers: NFLX missing**), `schwab30_`, `daily_`, `options_flow/flow_2026-12-21` (21,916 contracts, 51 tickers).
Input hygiene (scratch copy only, repo untouched; same rule as Dec 14): weekend files for Sat Dec 19 / Sun Dec 20 set aside in `bars_schwab/`, `data/bars/`, `data/bars5/` and, **new**, `data/trades/2026-12-19.csv` / `2026-12-20.csv` (91 / 106 phantom forward rows built from the weekend prints); Dec 12 / 13 likewise. `assemble`: 59 Schwab 5-min NYSE days through Dec 21. Flow: Dec 2 from Drive (only copy), Dec 3-21 repo; one source per day. data/bars Dec 21 complete (1,274 rows).
Paper inputs from `paper-data` (`trades.csv` 4,303 rows; `picks_2026-12-18`, `picks_2026-12-21`; empty `picks_2026-12-14` set aside). Cell-48 quotes, tradability logs, multi_entries_v2 re-downloaded from Drive, unchanged since Nov 24-25. All selftests pass; all scripts ran.

**Top-5 direction, forward (frozen; qualifying after 2026-11-18): 22 days, 110 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 edge vs random (pt) | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 110 | 26.4 / 40.9 % [19-35] | 30.0 / 41.8 % | +4.2 (p 0.35) | 36 / 51 % (105) | 39 / 50 % |
| 08:00 PT | all | 110 | 23.6 / 32.7 % [17-32] | 28.2 / 25.5 % | -2.3 | 38 / 50 % (105) | 45 / 43 % |
| 09:00 PT | all | 110 | 22.7 / 29.1 % [16-31] | 32.7 / 23.6 % | -5.5 | 36 / 45 % (105) | 47 / 42 % |
| 07:00 PT | H7 | 43 | 32.6 / 34.9 % [21-48] | 30.0 / 37.1 % | +23.5 (p 0.13) | 41 / 39 % (41) | 41 / 46 % |
| 07:00 PT | H8 | 24 | 12.5 / 45.8 % [4-31] | 19.2 / 30.8 % | -22.2 | 21 / 71 % (24) | 27 / 50 % |
Dec 18 (VRT PUT; TJX, CRWD, XOM, AMZN CALL): 3 right (CRWD, XOM, AMZN) / 1 wrong (VRT); H7 (VRT, XOM, AMZN) 2 / 1; H8 none; random 4 / 1.
Dec 21 (ARM, CRWD, HOOD, NKE PUT; GOOG CALL; SPY gap +0.55 %, market rose): 0 right / 4 wrong; H7 (GOOG, NKE) 0 / 1; H8 none; random 2 / 2. P2: Dec 17 3 / 2, Dec 18 3 / 2.

**H13 / H14 / H13b (checklist v2; qualifying from 2026-11-23): 20 forward days. Too early, no conclusion (decision at 60 days, 40 to go).**
- H13: 99 picks; P1 right 30.3 % [22-40] / wrong 36.4 %; edge vs baseline +3.3 pt (p 0.38); P2 edge +8.2 (n 94). Dec 18: ACN, MCD, TJX CALL; ORCL, VRT PUT -> 2 / 2. Dec 21: NBIS, HOOD, BE, MRVL, MRNA PUT -> 1 / 3.
- H14: 89 picks; P1 right 32.6 % [24-43] / wrong 37.1 %; edge +11.9 pt (p 0.13); P2 edge +19.6 (n 84). Dec 18: ACN, MCD, RKLB CALL; ORCL, MRNA PUT -> 3 / 2. Dec 21: same five as H13 -> 1 / 3.
- H13b: 96 picks; P1 right 32.3 % [24-42] / wrong 30.2 %; edge +13.5 pt (p 0.07); P2 edge +19.2 (n 91). Dec 18: ACN, TJX, ABBV CALL; ORCL, VRT PUT -> 1 / 2. Dec 21: HOOD, MRNA, CSCO, COHR, MS PUT -> 2 / 2.
- P2: Dec 17 H13 4 / 1, H14 4 / 1, H13b 5 / 0; Dec 18 H13 1 / 3, H14 2 / 2, H13b 1 / 3.

**H15-H18 shares.** All too early, no conclusion (45 days to the H15-H17 decision).
- **H15** (v2 picks, VWAP-close exit): 15 days, 75 trades. Avg net -0.44 % (stress -0.49), win 28 %; random -0.37 %; per-day difference -0.07 pt (p 0.66). Dec 18 +0.08 % (ACN +1.64, TJX +0.73 held to 12:45; VRT -1.02, ORCL -0.87); Dec 21 -0.95 % (only MRNA +0.60; BE -1.85, NBIS -1.49).
  Descriptive, same rule: H14 picks -0.23 % (71; control -0.15; diff -0.11, p 0.73); OLD top 5 -0.42 % (control -0.56; diff +0.14, p 0.22).
- **H16** (pullback limit): 15 days, 75 picks, 43 filled (57 %), 24 no order. Filled avg +0.19 % (stress +0.14), win 49 %, target 12 % / stop 33 %; per pick +0.11 %; control fills -0.43 %; per-day difference +0.46 pt (p 0.023). 43 of the >= 100 fills, 15 of 60 days.
  Dec 18: ORCL -0.22 %, VRT -0.98 % (both held to 12:45). Dec 21: NBIS +2.04 %, BE +0.65 %, MRVL +0.06 %, HOOD stopped -1.49 %. p is under 0.025 on 15 of 60 days; that is not a decision (thresholds are 60 days AND >= 100 fills, then BH over H15-H17).
- **H17** (compression at a level): 15 days, 75 trades. Avg -0.04 % (stress -0.09), win 40 %, target 28 % / stop 59 %; control +0.08 %; per-day difference -0.12 pt (p 0.74). Dec 18: CRM SHORT target (+1.29 %), four LONGs stopped (-0.34 % day); Dec 21: NOW, SMCI target, HPE +0.63 at 12:45, CRM, CRWV stopped (+0.30 % day).
- H16 / H17: 0 pending days; newest Schwab 5-min bar is today (NFLX has no Dec 21 5-min bars from the pull; not in any H16 / H17 trade today).
- **H18** (RSI(2)): 15 signal dates, 40 signals; 21 closed (new: NFLX SHORT Dec 11, net +0.98 %, excess +8.05 pt): mean net +1.92 %, excess +0.14 pt, win 71 %, block p 0.75 on 5 signal dates. 19 pending (ORCL, IBM Dec 15; MRVL Dec 16; ten Dec 17 shorts; new Dec 18: GOOG, HOOD, MS SHORT; new Dec 21: XOM, BA, C SHORT).
**H19** (realized vs implied): Dec 18 (ACN 1.20, ORCL 0.38, VRT 0.51, TJX 0.68, ABBV 0.02; day 0.56) and Dec 21 (ARM 0.42, HOOD 1.02, CRWV 0.29, MS 0.16, SPCX 0.41; day 0.46) scored. 11 days with a picks file (4 of 15 missing), 54 rows; mean ratio 0.63, median 0.59, p 0.998. Too early, no conclusion (>= 146 rows to go).
**F1-F4: 14 logged days (Dec 2 Drive, Dec 3-21 repo).**
- F1: 280 signals, 260 scored: P1 right 35.4 % / wrong 37.3 %, edge -1.9 pt (p 0.78); S5 excess +0.86 (n 180, p 0.09). Dec 17 -> 18: 10 / 8; Dec 18 -> 21: 6 / 5. 20 pending.
- F2: warm-up (needs 20 logged days).
- F3: 260 signals, 240 scored: 37.9 / 38.8 %, edge -0.8 (p 0.58); S5 excess +0.36 (n 160, p 0.29). Outcomes Dec 18: 9 / 8; Dec 21: 5 / 8. 20 pending.
- F4: 637 scored. Net < 0: 331, hit 72.5 %; net > 0: 306, hit 64.7 %; p 0.017. Dec 21's 49 pending.
- No BH pass. Too early, no conclusion (46 signal days to go).
**H9:** 17 qualifying days of 21, 10 right-first / 6 wrong-first; 13:00 PT signed mean -0.11 %. Dec 18 gap -0.30 % LONG, right-first, +1.44 % at 13:00 PT; Dec 21 gap +0.55 % SHORT, neither side hit, -0.03 %.
**H10:** 10 triggers / 6 days (Dec 18 GILD CALL, 0 / 0); P1 30.0 [11-60] / 30.0 %.
**H11:** GV-A 2 triggers, 0 / 0. GV-B 209 / 17 days (Dec 18: 3 PUT triggers, 3 / 0; Dec 21: 5 CALL, 2 / 0): P1 43.1 [37-50] / 30.1 %, +4.4 pt vs base; P2 42.2 / 52.9 (n 204). Too early, no conclusion.

**Forward tally:** 26 forward days (Nov 13-Dec 21, NYSE days only).
- control_random -0.01 ATR (win 46 %, n 130); screener_top5 -0.05 ATR (win 38 %, n 125; -0.04 vs control).
- Above control: `dot_compressing_black` (+0.02), `time_1300-1500` (+0.02), `dot_fire_after_hot` (+0.01); `dot_fire_after_black` level (0.00, n 37).
- H1 / H2 / H4: 2,709 rows, no forward option prices, not testable.

**Real spreads (cumulative).**
- Cell-48 logger: no new file (2 days, 3,120 quotes); profile x kind and slot figures unchanged (A ATM 8.8 / 12.5 / 18.2; B ATM 6.1 / 9.3 / 12.8; slot medians 14.2 / 11.1 / 9.1 / 8.1). Zero-bid 0 %.
- data/quotes (23 days to Dec 21): entry median A 10.5 % / B 11.3 % (p75 19.0 / 19.0, p90 34.8 / 30.0); +1 h A 8.6 / B 8.3; next day A 11.1 / B 10.0.
- By slot (A / B median): 06:30-07:30 11.9 / 13.9; 07:30-09:00 10.4 / 9.4; 09:00-11:00 8.8 / 8.8; 11:00-13:00 8.1 / 7.5. Joined to forward entries: A 10.7 % (n 395), B 11.9 % (n 394).
- Tradability logs unchanged. Implication unchanged: ~10.5-12 % at the ~7-DTE entries, above the 10 % stress case and ~2x the 5 % base; 8 % only after ~11:00 PT. (Paper 07:00 picks: Dec 18 ACN, TJX, VRT, ABBV and Dec 21 ARM, HOOD, MS skipped 'spread > 8%'; the rest failed the VWAP gate.)

**Paper bench** (paper-data `trades.csv`; bookkeeping only). Dec 18: only 7 rows across 3 rule sets (STC, ST_dfb, ...; BE, NFLX, OXY, SPCX), mean -17.9 %; best STC +16.5 % (OXY), worst ST_dfb -36.4 % (NFLX). Dec 21: 161 rows across 62 rule sets (36 still open), entries 07:07-10:18 PT, last exit 13:00 PT; mean +6.6 %; by ticker NKE +17.1 (78 rows), NVDA +7.1, CRM -9.1, HOOD -11.3, SPCX -13.9, META -24.0; best P9f / P10f +19.5 % (NKE), worst STC -27.9 % (META). The owner changed paper entry gates today (VWAP band 1.0-1.5 %, run cap 0.5 ATR, 1-hour fade check, ST spread cap 9 %, S&P 500 STP* twins; research-log commits 'owner authority 2026-12-21'), so Dec 21 rows are under the revised paper rules; the frozen forward streams are unaffected.
**Day winners (descriptive only, `research/WINNERS.md`):**
- Dec 18 direction: H11 GV-B 3 / 0 and H9 1 / 0 (+1.00); random 4 / 1; OLD top 5 3 / 1; H7 2 / 1; H14 3 / 2; H13 2 / 2; H13b 1 / 2; H10 0 / 0. F1 10 / 8, F3 9 / 8 (own category). Shares: OLD top 5 desc. +0.77 %, H15 +0.08 %, H17 -0.34 %, H16 -0.60 %. Paper: STC -4.3 % (best mean).
- Dec 21 direction: H11 GV-B 2 / 0 (+0.40); H13b 2 / 2; random 2 / 2; H9 0 / 0; H13 / H14 1 / 3; H7 0 / 1; OLD top 5 0 / 4. F1 6 / 5, F3 5 / 8. Shares: H16 +0.32 %, H17 +0.30 %, H15 -0.95 %. Paper: P10f +19.5 % (best mean).
- Leaderboard (P1 net per signal): H9 +0.24 (17), H11 GV-B +0.13 (209), H13b +0.02 (96), H10 0.00 (10), F3 -0.01 (240), H7 -0.02 (43), F1 -0.02 (260), H14 -0.04 (89), H13 -0.06 (99), random -0.12 (110), OLD top 5 -0.15 (110), H8 -0.33 (24). Scoreboard only.
**New-data check** (Drive since Dec 17 14:23 PT; not used or tested): `morning_2026-12-18` / `morning_2026-12-21` json + csv and the 'morning snapshot' notebook (07:05 PT); 'TbotNGR' doc edited 09:07 PT; Schwab token file renewed 06:45 PT Dec 21 (old one renamed '.expired'; not opened). main: Alpaca sender / Live Paper changes (spread cap 8 -> 9 %, $10-220 price guard, S&P 500-only selector v4, near-real-time stream rule), data-push fix, timing report. Paper-side only; frozen forward streams unaffected.
No credential file was opened.
**Automatic pull:** OK today after a manual dispatch (14:24 PT). The scheduled post-close run did fire on Dec 17 and Dec 18 (~15:51 PT, after this run's usual time); today's NFLX 5-min bars are missing from the pull (flow has NFLX).
**Next:** F1 / F3 Dec 21 signals and Dec 21 P2 score Tue Dec 22; H18 ORCL / IBM close Dec 22, MRVL Dec 23, the ten Dec 17 shorts Dec 24 (half day), the Dec 18 shorts Dec 28. No PR (nothing at a decision point).
Files: `research/results/2026-12-21_1424_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Note 2026-12-22 (PT) -- live-paper comparison, winners vs losers and best vs worst rule sets (user: "what would not work ... use those tips on our worst strategy performers ... comparison between the two and see if something correlates"). DESCRIPTIVE ONLY: in-sample, 15 paper days; no rule changed; anything adopted must be registered as a new paper twin and scored forward.
Script `research/scripts/paper_compare.py` (paper-data `trades.csv` + `bars/m1_*` 1-minute bars; features measured on bars completed before the entry minute). 3,324 filled rows = 901 unique trades (twins copy the same trade), 15 days; unique-trade mean -10.7 %, win 21 %. p = day-clustered bootstrap of the Spearman correlation.
- **Selling only at the ask ('m' sets) is the biggest single loser:** worse than its plain twin in 29 of 32 pairs, median -9.6 pt per trade (e.g. P1f -2.2 vs P1mf -11.7; P5f -7.1 vs P5mf -15.6); the f-family is worse on 9 of 11 days. The 10 worst rule sets with n >= 20 are all 'm' sets, the 0.25 ATR stock stop (P3) or the +15 / -20 rule (P5). The 10 best are plain P0-P4 'f' and the 'gw' sets; their entry features are almost identical to the worst sets', so the gap comes from exits and execution, not from which stocks were picked.
- **Chasing hurts (p 0.004):** stock already moved with the trade from the open by +1.5 to +6.5 % at entry -> mean -13.9 %, win 17 %; flat or against (-8 to 0 %) -> -6.2 %, win 27 %. This agrees with the history work (move comes before the signal), forward H7 and H16; the owner's new 0.5 ATR run cap points the same way.
- **SPY gap in the trade's direction (p 0.008, but only 15 days, so mostly a day effect):** against -14.3 % (win 14 %) vs with -7.5 % (win 27 %).
- **More days to expiry (p 0.08):** 4-8 DTE -12.9 % vs 9-17 DTE -8.2 %; agrees with H19 (options price ~1.6x the move the stocks deliver).
- No relation: spread 0.7-8 % inside the gate (p 0.95), IV, IV / HV, delta, entry time, 15-min momentum, VWAP distance (p 0.42).
- **Being right isn't enough:** trades whose stock was on the right side at 12:45 PT (36 %) still average -1.3 % (win 48 %, stock +1.26 %); the wrong side averages -16.1 %. Exits: the -20 % option stop realises -27 % (n 141), the 0.25 ATR stop -23.5 % (56), the VWAP stop -12.7 % (426); the +15 % profit lock gives +18.6 % (124).
Files: `research/results/paper_compare_2026-12-22/`.

## Registration 2026-12-22 (PT) -- paper changes after the paper comparison (user: "yes. lets tackle this.", answering: register the longer-expiry twin of P0f and the H16 share rule set, retire the 'm' sets). Frozen before the first live day, Wed 2026-12-23.
Code: `research/scripts/colab_paper_trader.py` (research-log; the Actions paper trader runs it unchanged).
1. **Ask-only sets retired.** Every rule set with `sell_at_ask` (53 sets: P10, P10c1-c3, P10f/g/gf/gw/w, P1m-P7m and their g / w / f twins, STP10, STP10g, STP1m, STP2m, STP2mg, STP3m, STP3mg, STP4m, STP4mg, STP5m, STP7m, STP7mg) opens no NEW positions from 2026-12-23; open positions are still managed and closed. 13 of them (the STP...m / STP10 sets) were on the Alpaca selector's list, so the Alpaca account stops mirroring them too. Note: P6m / P6mg were the exceptions (better than their plain twins, n 11 / 2); they are retired with the rest, as a rule about execution, not results.
2. **P0f9** (new): P0f's FAST 5-min entries, gates (VWAP band, run cap, 1-hour fade, no-chase), filters (spread <= 8 %, IV < HV20, SPY-gap skip), mid + 1/4 fill and P0 exits; the ONLY change: contracts on the nearest expiry at least 9 calendar days out (P0f: 4+ days, ~7 DTE). Own positions, no twins. Comparison: P0f9 vs P0f per day, mean ret_pct, day-clustered sign-flip; reported in the daily run as bookkeeping; a verdict needs >= 20 common days and >= 60 P0f9 trades, and it is the only comparison registered for it.
3. **'No chase' twin: not added.** The owner's run cap (no entry after the stock ran 0.5 ATR from the open, all rule sets, from 2026-12-22's session) already is that filter; a second near-identical filter would only duplicate it. Its effect is visible as P0f from 2026-12-22 on.
4. **H16 on Alpaca as shares: handed off, not built here.** The Alpaca sender lives on main (`paper/alpaca_*.py`), which this research session may not change. Spec for the session that owns the sender: `research/H16_ALPACA_SPEC.md`. H16 keeps being scored daily as the frozen forward simulation on the live Schwab 5-min bars either way.

## Registration 2026-12-22 (b) (PT) -- faster retiring, exit replay, logging (user: "yes. except number 2 and 3. I wont be selling options or buying stock shares")
- **Withdrawn:** selling options (credit spreads) and shares as the vehicle; the H16 Alpaca share spec is marked withdrawn. H15-H17 stay forward SIMULATIONS (they still say whether the entries have direction; nothing is traded).
- **Paired retirement rule (live from 2026-12-23):** in `colab_paper_trader.py` at start-up, reference copy `research/scripts/paired_retire.py`. A set changing ONE parameter of P0 is compared with its P0 sibling under the same suffix (P<k><suffix> vs P0<suffix>, k 1-5 and 7-11; P12a/b/c vs P2f; STP<k><suffix> vs STP0<suffix>). Retired (no new entries; open positions managed) when, on >= 10 common days, its daily mean is below the sibling's on >= 70 % of days AND one-sided day sign-flip p < 0.01. Sticky (`paper/paired_retired.json`). Never: P0 sets, controls, ST_* sets. Caveat: the rule was written today, so its first check uses the same days that motivated it. First check on today's data retires **P8f** (limit buy at mid + 1/4: -6.0 % vs P0f -1.6 % per day, worse on 9 of 10 days, p 0.002) and **P9f** (limit buy at the mid: -6.0 %, 9 of 10, p 0.005) -- the same adverse-fill pattern as the ask-only sets.
- **Exit replay (descriptive, `research/scripts/exit_replay.py`, grid fixed before results: option stop {none, -10, -20, -30, -40 %} x target {none, +10, +15, +20, +30 %} x VWAP stop {off, on}, all fills at the bid):** 255 plain-set contracts, but the quote log stops once every paper set has exited, so only 91 contracts on 9 days have quotes to 12:40 PT. On those, **all 50 exits lose (-6.9 % to -10.4 % per trade) and no exit is positive on any of the 9 days**; best = +10 % target with VWAP stop (-6.9 %), worst = -20 % stop without VWAP stop (-10.4 %). Spread between exits ~3.5 pt, vs ~10 pt for the ask-only penalty: exits trim losses, they don't create an edge. Coverage is biased (contracts somebody still held at 12:40), so this is a first look only.
- **Logging added (no decision changes):** `paper/quotes_after_<day>.csv` keeps the option quote and stock price for every contract entered today after its rule sets exit, until 12:50 PT (one batched quote call per 5-min check); the session no longer ends before 12:50 PT while it has same-day contracts. Re-run the exit replay on full coverage after ~10 days of it.
- **Daily run additions (bookkeeping):** `paired_retire.py <trades.csv> P0f9:P0f` each run (pair table, P0f9 vs P0f line, sets the rule would retire).

## Run 2026-12-22 14:24 PT (daily forward run; scripts `top5_fwd_h8.py`, `h10_h11_fwd.py`, `h9_fwd.py`, `fwd_tally.py`, `schwab_spreads.py`, `checklist_v2_fwd.py`, `daily_winners.py`, `stock_fwd.py`, `pullback_fwd.py`, `compress_fwd.py`, `rsi2_fwd.py`, `implied_fwd.py`, `flow_fwd.py`, new `paired_retire.py P0f9:P0f`; same arguments as Dec 3)
**Data.** No research_pull run after 13:05 PT, so this run dispatched one at 14:24 PT; it succeeded in ~4 min: `schwab5_2026-12-22` (3,900 bars, **50 tickers: NFLX missing again**, second day running), `schwab30_`, `daily_`, `options_flow/flow_2026-12-22` (19,254 contracts). Input hygiene (scratch only, repo untouched): weekend files Dec 12 / 13 / 19 / 20 set aside (18 files in `bars_schwab/`, `data/bars5/`, `data/trades/`); empty `picks_2026-12-14` set aside. `assemble`: 60 Schwab 5-min NYSE days through Dec 22. Flow: Dec 2 from Drive (only copy), Dec 3-22 repo. data/bars Dec 22 complete (1,274 rows). Paper inputs from `paper-data` (`trades.csv` 4,382 rows; `picks_2026-12-22`; first `quotes_after_2026-12-22.csv`, 8 rows; `paired_retired.json`). Cell-48 quotes, tradability logs, multi_entries_v2 re-downloaded from Drive, unchanged since Nov 24-25. All selftests pass; all scripts ran.

**Top-5 direction, forward (qualifying after 2026-11-18): 23 days, 115 signals. Too early, no conclusion.**
| entry | subset | n | P1 right / wrong first [Wilson 95 % of right] | random right / wrong | P1 edge vs random (pt) | P2 right / wrong (n) | random P2 |
|---|---|---|---|---|---|---|---|
| 07:00 PT | all | 115 | 27.0 / 40.0 % [20-36] | 29.6 / 40.0 % | +3.7 (p 0.37) | 35 / 54 % (110) | 39 / 49 % |
| 08:00 PT | all | 115 | 23.5 / 31.3 % [17-32] | 27.8 / 25.2 % | -0.6 | 38 / 49 % (110) | 44 / 41 % |
| 09:00 PT | all | 115 | 21.7 / 27.8 % [15-30] | 31.3 / 23.5 % | -4.1 | 36 / 44 % (110) | 45 / 40 % |
| 07:00 PT | H7 | 46 | 32.6 / 32.6 % [21-47] | 28.8 / 35.6 % | +24.1 (p 0.10) | 40 / 42 % (43) | 41 / 44 % |
| 07:00 PT | H8 | 27 | 14.8 / 40.7 % [6-33] | 22.2 / 29.6 % | -25.0 | 21 / 71 % (24) | 27 / 50 % |
Dec 22 (NVDA, ORCL, NBIS, RKLB PUT; ABBV CALL): 2 right (NVDA, NBIS) / 1 wrong (RKLB, which had already fallen 3.8 % before the signal); H7 (NVDA, ORCL, ABBV) 1 / 0; H8 (same three) 1 / 0; random 1 / 0. P2 Dec 21: top 5 0 / 5, random 2 / 2.

**H13 / H14 / H13b (checklist v2; qualifying from 2026-11-23): 21 forward days. Too early, no conclusion (39 to go).**
- H13: 104 picks; P1 right 30.8 % [23-40] / wrong 36.5 %; edge vs baseline +2.8 pt (p 0.39); P2 edge +4.1 (n 99). Dec 22: SMCI, RKLB, VRT, ORCL, NBIS PUT -> 2 / 2.
- H14: 94 picks; 33.0 % [24-43] / 37.2 %; edge +11.0 (p 0.13); P2 edge +14.4 (n 89). Dec 22: SMCI, RKLB, VRT, ORCL PUT, MRNA CALL -> 2 / 2.
- H13b: 101 picks; 32.7 % [24-42] / 28.7 %; edge +14.4 (p 0.05); P2 edge +15.4 (n 96). Dec 22: APH, COIN, HPE, HOOD, SPCX PUT -> 2 / 0.
- P2 Dec 21: H13 1 / 4, H14 1 / 4, H13b 1 / 3.

**H15-H18 shares (simulation only; owner trades no shares).** All too early, no conclusion (44 days to the H15-H17 decision).
- **H15:** 16 days, 80 trades. Avg net -0.40 % (stress -0.45), win 30 %; random -0.36 %; per-day difference -0.03 pt (p 0.58). Dec 22 +0.16 % (NBIS +1.77 to 12:45; RKLB -1.39). Descriptive: H14 picks -0.22 % (diff -0.10, p 0.71); OLD top 5 -0.39 % (diff +0.12, p 0.24).
- **H16:** 16 days, 80 picks, 44 filled (55 %), 27 no order. Filled avg +0.23 % (stress +0.18), win 50 %, target 11 % / stop 32 %; per pick +0.13 %; control fills -0.42 %; per-day difference +0.56 pt (p 0.014). Dec 22: only RKLB filled, +2.01 % at 12:45; SMCI, ORCL, NBIS no order, VRT unfilled. 44 of >= 100 fills, 16 of 60 days: p < 0.025 is NOT a decision (thresholds, then BH over H15-H17).
- **H17:** 16 days, 80 trades. Avg -0.03 % (stress -0.08), win 41 %, target 28 % / stop 56 %; control +0.05 %; per-day difference -0.08 pt (p 0.67). Dec 22 +0.12 % (UBER target; CRM, BKNG, IBM held to 12:45; C stopped).
- H16 / H17: 0 pending days; newest Schwab 5-min bar today (NFLX absent Dec 21-22; not in any H16 / H17 trade).
- **H18:** 16 signal dates, 41 signals; 23 closed (new: ORCL SHORT Dec 15 net -4.94 %, excess +1.42; IBM LONG Dec 15 net +5.43 %, excess -0.73): mean net +1.78 %, excess +0.16 pt, win 70 %, block p 0.75 (6 signal dates with closed trades). 18 pending (new Dec 22: UBER SHORT).
**H19:** Dec 22 scored (APH 0.21, COIN 0.07, HPE 0.69, RKLB 0.48, MCD 0.23; day 0.33). 12 days with a picks file (4 of 16 missing), 59 rows; mean ratio 0.60, median 0.51, p 0.998. Too early, no conclusion (>= 141 rows to go).
**F1-F4: 15 logged days.** F1: 300 signals, 280 scored: 33.9 / 36.4 %, edge -2.5 pt (p 0.85); S5 excess +0.80 (n 200, p 0.08). Dec 21 -> 22: 3 / 5. F2: warm-up. F3: 280 / 260 scored: 36.2 / 38.1 %, edge -1.9 (p 0.67); S5 +0.18 (n 180, p 0.38). Dec 21 -> 22: 3 / 6. F4: 686 scored; net < 0 hit 70.6 % (344) vs net > 0 62.9 % (342), p 0.015 (Dec 21 rows hit 41 %). No BH pass. Too early, no conclusion (45 signal days to go).
**H9:** 18 qualifying days of 22, 10 right / 7 wrong; 13:00 PT signed mean -0.11 %. Dec 22 gap -0.37 % LONG, wrong-first, -0.03 % at 13:00 PT.
**H10:** 10 triggers / 6 days, none new; P1 30.0 [11-60] / 30.0 %. **H11:** GV-A 2, 0 / 0. GV-B 224 / 18 days (Dec 22: 15 PUT triggers, 8 / 1; P2 Dec 21 5 / 0): P1 43.8 [37-50] / 28.6 %, +7.1 pt vs base; P2 43.5 / 51.7 (n 209). Too early, no conclusion.

**Forward tally:** 27 forward days (NYSE only). control_random -0.00 ATR (win 47 %, n 135); screener_top5 -0.04 (win 40 %, n 130). Above control: `dot_compressing_black` +0.02, `dot_fire_after_hot` +0.01, `time_1300-1500` +0.01. H1 / H2 / H4: 2,836 rows, no forward option prices.

**Real spreads.** Cell-48 logger: no new file (2 days, 3,120 quotes; A ATM 8.8 / 12.5 / 18.2, B ATM 6.1 / 9.3 / 12.8; slot medians 14.2 / 11.1 / 9.1 / 8.1; zero-bid 0 %). data/quotes (24 days): entry median A 10.5 % / B 11.1 % (p75 19.1 / 18.9, p90 34.8 / 29.7); +1 h 8.6 / 8.2; next day 11.0 / 10.0. By slot (A / B): 06:30-07:30 12.1 / 13.7; 07:30-09:00 10.4 / 9.4; 09:00-11:00 8.8 / 8.7; 11:00-13:00 8.3 / 7.4. Joined to forward entries: A 11.1 % (n 415), B 11.4 % (n 414). Implication unchanged: ~10.5-11.5 % at entry, above the 10 % stress case, ~2x the 5 % base; ~8 % only after ~11:00 PT.

**Paper bench** (bookkeeping): Dec 22: 72 rows across 47 sets (14 'entry limit not filled'), entries 07:00-08:56 PT, last exit 12:45 PT; filled mean -8.5 %; COIN -11.9 % (37 rows), SMCI -2.4 % (19); exits mostly VWAP stop (35), profit lock +15 % (8). Best ST_dcb +17.3 % (COIN), worst P5f / P8f -20.0 % (SMCI). On SMCI the ask-only twins (P1mf ... P7mf +16.1 %) beat the plain f sets (-17.6 %); one day, they are retired from Dec 23 regardless (rule about execution, registered).
**P0f9 / paired rule:** P0f9 vs P0f: no common days yet (P0f9 starts Dec 23), too early. Paired rule: retired P8f, P9f (unchanged, no new set today); closest next: P8w (p 0.023, 8 days), P5f (p 0.031, worse on 70 % of 10 days).
**Day winners (descriptive only):** Dec 22 direction: H11 GV-B 8 / 1 (+0.47); H13b 2 / 0 (+0.40); H7 / H8 1 / 0; OLD top 5 2 / 1 and random 1 / 0 (+0.20); H13 / H14 2 / 2; H9 0 / 1. F1 3 / 5, F3 3 / 6. Shares: H16 +2.01 %, H15 +0.16 %, OLD top 5 desc. +0.13 %, H17 +0.12 %. Paper: ST_dcb +17.3 %. Leaderboard (P1 net / signal): H9 +0.17 (18), H11 GV-B +0.15 (224), H13b +0.04 (101), H7 0.00 (46), H10 0.00 (10), F3 -0.02, F1 -0.03, H14 -0.04, H13 -0.06, random -0.10, OLD top 5 -0.13, H8 -0.26. Scoreboard only.
**New-data check** (Drive since Dec 21 14:24 PT; not used or tested): `morning_2026-12-22` json + csv and the 'morning snapshot' notebook (06:36 PT); Schwab token file renewed 06:36 PT (not opened). main: Alpaca sender / Live Paper changes (orphan handling, overnight STP4 / STP5 twins, early-close Dec 24, holdings scanner, carry positions across days). Paper-side only; frozen forward streams unaffected. No credential file was opened.
**Automatic pull:** OK today after a manual dispatch (14:24 PT); NFLX 5-min bars missing from the pull two days running (flow has NFLX) -- worth a look by the session that owns `tester/research_pull.py`.
**Next:** F1 / F3 Dec 22 signals and Dec 22 P2 score Wed Dec 23; P0f9 first live day Dec 23; H18 MRVL closes Dec 23, the ten Dec 17 shorts Dec 24 (half day). Exit replay re-run Thu Dec 24 (last trading day of the week). No PR (nothing at a decision point).
Files: `research/results/2026-12-22_1424_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Note 2026-12-23 (PT) -- first look at the real Alpaca paper account vs the paper trader (user: "shift over to analyze alpaca or any trades that go into alpaca"). DESCRIPTIVE ONLY; nothing changed.
Inputs: paper-data `alpaca_state.json`, `alpaca_fills_*.json`, `alpaca_exec_*.csv`, `alpaca_equity.csv` (Dec 15-22), joined to `trades.csv` on day + contract + leading rule set.
- **Account:** 16 closed positions; cash P&L from the fills -$841 (equity $100,000 -> $99,132 incl. fees, about -0.9 %). 51 candidates: 15 bot trades done, 27 skipped (mostly Alpaca's 5 % spread cap; also premium > $1,000, overnight sets not mirrored), 9 not bought.
- **The simulation matches the real fills.** On the 15 bot trades matched to the paper trader: entry price within -2.2 / +0.8 % (median -0.1 %), exit price median 0.0 %, return gap median -0.2 pt (mean +1.2; outliers NFLX Dec 18 where Alpaca sold earlier than the paper sim, +8 / +20 pt, and CRM Dec 21, -8 pt). Real mean -11.3 % vs paper -12.5 % on the same trades. So the losses come from the strategy, not from simulated execution, and the paper trader's trades are a valid (much larger) stand-in for what the live account would do under the same rules.
- **Execution bug, Dec 15 AMZN 255 put:** sold at 12:36 PT at 6.95 (not by the sender's logged order), then the sender's 12:46 PT sale at 7.00 opened a SHORT put, bought back 12:55 PT at 8.45: -$145. The sender's ledger shows +10.24 %; the account lost $85 on the contract. Later main commits (orphan handling, position check) may cover this; the account, not the sender's ledger, is the truth.
- 1 bot winner of 15 (AMZN, before the mishap); the hand / overnight CRM 155 put (3.15 -> 3.70, +$55) was the only other gain.

## Registration 2026-12-23 (PT) -- the daily run shifts to Alpaca / live paper (owner: "shift over to analyze alpaca or any trades that go into alpaca ... extensive testing and ... ways of improvement on our strategies on live paper"; owner chose: frozen forward tests kept as ONE line a day, and improvements go "straight to Alpaca" without a forward twin first)
- New script `research/scripts/alpaca_review.py` (selftest passes): account vs fills reconciliation, real positions and anomalies, real-vs-simulated slippage, candidate funnel, the paper rule sets that feed Alpaca (selector_chosen + sender leaders), and an in-sample lever study (buckets of entry-time features; candidate = n >= 30, >= 8 days, day-clustered 95 % interval excluding 0). Run daily; levers in depth on Fridays.
- Process for "straight to Alpaca": the run writes the change as a ready-to-apply proposal with its evidence; the owner's word in a live conversation applies it (rule sets: `colab_paper_trader.py` on research-log; selector / sender on main: its owning session). Owner accepted that with 6-15 days of live data many such changes will be luck; each adopted change is then tracked live against the days before it.
- First run (12 days, 192 unique feeder trades, mean -3.8 %, win 31 %): one weak candidate, IV / HV20 < 0.8 entries -7.9 % vs -2.6 % for 0.8-1.0 (interval -12.6 to -0.1; 44 trades, 9 days) -- barely excludes 0 out of 26 buckets tried, so likely noise; not proposed yet. Exits: the +15 % profit lock (47 trades, +18.4 %) is the only winning exit; VWAP stop (100, -11.2 %) and option stop (20, -21.9 %) carry the losses. Files: `research/results/alpaca_review_2026-12-23/`.

## Registration 2026-12-23 (b) (PT) -- improvements adopted AUTOMATICALLY (owner: "i'd like it to be automatic, i would just like to be informed/updated that the action took place")
- Mechanism: `AUTO_CHANGES` block in `research/scripts/colab_paper_trader.py` (empty today), applied at the start of every paper session; the Actions paper trader runs that file from research-log, and the Alpaca sender mirrors the chosen rule sets, so a change reaches Alpaca at the next session. Gate: `research/scripts/auto_change_check.py` (selftest passes; must print OK before any push).
- What the daily run may adopt by itself (Fridays / last trading day of the week, at most ONE change per week, Alpaca-feeding sets only, never controls): run-time settings cat (option stop %), stop ('vwap' / 'none'), vbuf, lock (profit lock), hold, gapskip, daywin, daylimit, max_day, tries, or retiring a feeding set. Evidence bar: the alpaca_review candidate rule (n >= 30 unique trades, >= 8 days, day-clustered 95 % interval excluding 0) on the feeding sets' paper trades, or for a retirement: >= 10 days, >= 30 trades, mean < 0 and its interval below 0.
- Auto-revert: 10 trading days after a settings change, if the changed sets' mean ret per trade since adoption is below their mean over the 10 trading days before it, the run removes the entry (reverts) and says so. Retirements stay until the owner reverses them.
- Not automatic: anything needing new code (e.g. a new filter such as an IV / HV floor, a new contract rule), selector or sender changes on main, selling options, shares. Those stay proposals; the owner's word applies them.
- Every adoption or revert is announced by push notification and in the ledger. Caveat accepted by the owner: changes chosen on a few weeks of data will often be luck.

## Note 2026-12-23 (b) (PT) -- the review now studies the real Alpaca trades themselves (owner: "its very important to study the trades we are making on live paper itself"; asked for time-of-day patterns, average winner vs loser, holding past the planned stop, sizing after a loss, theta burn, Vega / IV risk, timing and IV environment, support / resistance of the day and week vs the entry, and the sunk-cost question for losing trades). DESCRIPTIVE ONLY; nothing changed.
`alpaca_review.py` sections G (real round trips), H (entry quality), I (more time for losers), J (open positions: 'if we were in cash today, would we buy this exact contract?'); optional 4th argument = options_flow dir. Files: `research/results/alpaca_review_2026-12-23/`.
- **Real Alpaca round trips (17, 5 days, -$841):** 2 winners (avg +$58, +13.5 %) vs 15 losers (avg -$64, -13.2 %): payoff 0.90, so break-even needs a 53 % win rate; actual 12 %. By entry time: before 07:15 PT 5 trades, 0 won, -$478 (57 % of the loss); 07:15-07:45 1 / 0 won, -$140; 07:45-08:45 6 / 1, -$35; 08:45-10:00 4 / 1, -$43; after 10:00 1 / 0, -$145 (the unintended AMZN short).
- **Planned exit vs actual:** the sender followed the rule's exit (median 0 min); never held past it. 4 exits came earlier than the paper rule (NFLX x2, CRM, AMZN), net -$6; total timing effect -$30.
- **Sizing:** always 1 contract (no size-up after a loss), but $ at risk ranged $37-1,020 because the contract's price sets it; the 3 biggest premiums (BE 215C, PLTR 177.5C, PLTR 182.5C) produced -$470 of the -$841.
- **Entry quality (192 unique feeder trades, medians):** theta 6.6 % of the premium per day (~-$35 / contract / day) at ~7 DTE; IV / HV 0.88 and IV vs its own 10-day level 1.01 (IV was NOT inflated); front / back IV 1.14. **Entries sit at the edge of the day: median room to the next level in the trade's direction 0.08 ATR** (calls bought at the day's high so far, puts at the low); all 17 Alpaca trades had <= 0.33 ATR of room, 10 of them <= 0.05 ATR. Because nearly every entry is there, this cannot be tested against the alternative inside this data; it agrees with the earlier 'chasing hurts' finding. One weak in-sample bucket: front / back IV < 1.10 -8.0 % vs 1.10-1.25 -1.9 % (2 of 19 buckets; interval -10.3 to -1.0) -- likely noise, not adopted.
- **More time for losers (sunk cost):** once a contract's bid first hit -10 / -15 / -20 %, holding to the rule's exit gave +0.9 / +1.7 / +3.8 pt vs selling right then (98 / 54 / 38 trades; all intervals include 0); 13 of 98 ended positive. Neither cutting faster nor waiting longer changes the result: the losses are made at entry.

## Run 2026-12-23 14:23 PT (first daily ALPACA / LIVE-PAPER review run; `alpaca_review.py <paper> <bars> <out> <flow>`, `paired_retire.py <trades.csv> P0f9:P0f`; forward scripts with the same arguments as Dec 3)
**Alpaca account.** No Alpaca order was sent today: 7 candidates, all stopped by the sender's own guards -- BE 205C (ST1, 07:00 PT: 'before 07:15 PT' block), CRWD 260C / 265C (ST_dch, 07:35 PT) and four TSLA calls (ST_mom1 / ST_mom2, 09:45 PT), all 'stock price outside the $10-220 range'. 0 fills, today's real P&L $0; no open positions at 12:51 PT (alpaca_holdings empty, no unmanaged). Equity last logged 99,131.79 (Dec 22; Dec 23 row not written yet). Dec 22 reconciles: +$79 vs Dec 21 = the hand / overnight CRM 155P sold 3.70 (bought 3.15, +$55) plus Dec 21's mark on it; Dec 22's 4 ST1 / ST_t1130 COIN put orders were never filled (cancelled after the 4-step ladder). Cumulative: -$841 cash from fills (-0.87 %).
- **What the blocked trades did on paper:** all 7 lost -- BE -17.1 % (VWAP stop 07:40), CRWD -25.9 / -31.9 % (VWAP stop 09:45), TSLA -0.9 / -1.5 / -1.7 / -5.1 % (12:45 close). At 1 contract each that is about **-$564 the guards kept out of the account** today (one day; the 07:15 block agrees with the cumulative time-of-day table below).
- **Anomalies:** none new. Standing: Dec 15 AMZN 255P sold with nothing held (short put, bought back, -$145); Dec 21 CRM 155P not opened by the sender (closed Dec 22, +$55). No short option open; no ALERT file for Dec 23.
- **G, real round trips (17, 5 days, unchanged today):** by entry slot PT: < 07:15 5 / 0 won / -12.6 % / -$478; 07:15-07:45 1 / 0 / -30.8 % / -$140; 07:45-08:45 6 / 1 / -7.3 % / -$35; 08:45-10:00 4 / 1 / -4.0 % / -$43; >= 10:00 1 / 0 / -$145 (the AMZN short). Winners 2, avg +$58 (+13.5 %) vs losers 15, avg -$64 (-13.2 %): payoff 0.90 -> break-even win rate 53 %, actual 12 %. Exits followed the rule (median 0 min; never held past the stop; 4 early exits, -$30 total). Always 1 contract, no size-up after a loss; $ at risk $37-1,020 (median $455), the 3 biggest premiums = -$470 of -$841.
- **H, entry quality:** no Alpaca entry today. Today's blocked BE 205C (Dec 31, 8 DTE, delta 0.59, bid / ask 10.30 / 11.20 = 8.4 % spread): IV 0.67 vs HV20 0.91 (IV / HV 0.73, the weak IV / HV < 0.8 bucket below), bought at 07:00 PT in the first 30 min; it would have been the 6th pre-07:15 entry. Cumulative 17 Alpaca entries: theta 5-18 %/day of premium, IV / HV 0.51-1.00, IV vs own 10-day 0.79-1.06 (IV not inflated); room to the next level in the trade's direction <= 0.33 ATR on all 17, <= 0.05 ATR on 10 -- calls bought at the day's high so far, puts at the low: chased into the level, not a good location. Feeder trades (208 unique): theta 6.6 %/day (-$35 / contract / day at ~7 DTE), IV / HV 0.88, front / back IV 1.14, room 0.08 ATR, level behind 0.13 ATR.
- **I, more time for losers (sunk-cost test: 'if you were in cash today, would you buy this exact contract at its current bid / ask and DTE?'):** feeder trades once the bid first hit -10 / -15 / -20 %: holding to the rule's exit +1.3 / +1.2 / +3.1 pt vs selling then (113 / 61 / 42 trades; all intervals include 0); 15 / 5 / 4 ended positive. Neither cutting nor waiting changes the result; the loss is made at entry.
- **J, open positions:** none, nothing to test.
- **Real vs simulated (15 matched, unchanged):** real -11.3 % vs paper -12.5 %; return gap median -0.2 pt; entry slip median -0.11 %, exit 0.00 %. **Funnel (58 candidates, Dec 15-23):** done 15, skipped 34 (spread over the cap 21; overnight set not mirrored 3; premium > $1,000 2; today 6 price-range + 1 time block), not bought 9.
**Feeder sets (paper, selector v5 chosen list, 47 sets).** Today: 10 unique feeder trades, mean -11.4 %, 0 won (BE, CRWD, TSLA as above; ST_dcb TSLA -5.5 / -6.9 %). Cumulative 208 unique trades / 13 days: mean -4.2 %, win 29 %. Whole paper book today: 72 filled rows / 26 sets, mean -4.8 %; MSTR +16.6 % (17 rows) the only winner ticker, RKLB -34.5 % (8). No feeder set meets the retirement bar (>= 10 days and >= 30 trades: only P2f, 132 trades / 11 days, -2.2 %, not in today's chosen list).
**P0f9 / paired rule:** P0f9 first live day: 2 trades (-14.5, +5.8 %), 1 common day with P0f, daily diff -1.15 pt -- too early (need >= 20 common days and >= 60 P0f9 trades). Paired rule: retired P8f, P9f (unchanged); no new set retired; closest next P5f (p 0.031, worse on 70 % of 10 days).
**Levers (in-sample, 208 unique feeder trades):** F: 30 buckets tried, candidate pair IV / HV20 < 0.8 -7.6 % (n 59, 10 days) vs 0.8-1.0 -2.8 % (n 149; difference +4.8 [+0.3, +10.9]); H: 19 buckets, front / back IV < 1.10 -8.0 % (n 66, 11 d) vs 1.10-1.25 -1.9 % (n 108, 8 d; +5.7 [+1.7, +9.5]). 2 complementary pairs out of ~49 buckets is about what chance gives; both need new code (filters), so neither is auto-adoptable; not proposed.
**AUTO_CHANGES:** empty; nothing to track or revert. Weekly adoption check runs tomorrow, Thu Dec 24 (last trading day of the week, half day) with exit_replay + paper_compare. No proposal file today.
**Frozen forward tests (one line):** top-5 24 qualifying days (07:00 PT all: P1 edge vs random +2.5 pt, n 120); H13 / H14 / H13b / Stage C 22 of 60 days (38 to go; H13b edge +14.9 pt, p 0.04, not a decision); H15-H19 17 of 60 (43 to go; H16 filled +0.23 %, per-day diff vs control +0.56 pt, p 0.009, 47 of >= 100 fills); F1-F4 16 of 60 signal days (44 to go; F1 P1 edge -2.3 pt, p 0.85) -- too early, no conclusion. No PR.
**Real spreads:** data/quotes entry median A 10.7 % / B 11.0 % (joined to forward entries A 11.0 / B 11.4 %); Cell-48 logger no new file.
**Automatic pull:** no run after 13:05 PT, dispatched 14:24 PT, succeeded: schwab5_2026-12-23 (3,900 bars, 50 tickers -- **NFLX missing third day running**), flow_2026-12-23. Input hygiene (scratch only): 18 weekend files and empty picks_2026-12-14 set aside; assemble 61 five-min days. Flow Dec 2 from Drive. paper-data last pushed 12:51 PT (no m1_2026-12-23 bars yet; quotes_2026-12-23 present).
Files: `research/results/alpaca_review_2026-12-23/` (overwritten with today's run), `research/results/2026-12-23_1424_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Run 2026-12-24 14:23 PT (daily ALPACA / LIVE-PAPER review; half day, NYSE closed 10:00 PT; last trading day of the week, so the weekly study ran: `alpaca_review.py <paper> <bars> <out> <flow>`, `paired_retire.py <trades.csv> P0f9:P0f`, `exit_replay.py <paper> <out>`, `paper_compare.py <trades.csv> <bars> <out>`; forward scripts with the same arguments as Dec 3)
**Alpaca account.** 0 fills today, real P&L $0; no open positions at 10:29 PT (alpaca_holdings empty, no unmanaged). Equity last logged 99,131.73 (Dec 23; no Dec 24 row yet). Cumulative cash from fills -$841 (-0.87 %).
- **Orders:** 4 candidates. ST1 COIN Dec 31 100C and 105C sent 07:05 PT at the mid (4.40 / 2.15), laddered to 4.45 / 2.20, **cancelled unfilled 07:15 PT** (Alpaca asks 4.55 / 2.21). ST1 BE Dec 31 220P and 202.5P (09:45 PT) skipped by the early-close guard (no buys after 08:45 PT). On paper the COIN pair lost -2.5 / -5.1 % (ST1 / P0 exits, flat at the 09:40 PT early close) -- about -$19 at 1 contract each, so not filling cost nothing.
- **Owner change on main noted (not by this run):** the sender's earliest buy moved 07:15 -> 07:00 PT on 2026-12-23 (`paper/alpaca_exec.py`, owner decision); that is why the 07:05 COIN orders could be sent. In the real Alpaca trades the < 07:15 slot is the worst one (5 trades, 0 won, -$478); one week, small sample. (The skip message still says 'first 45 minutes'; cosmetic.)
- **Anomalies:** none new; no short option open; no ALERT file for Dec 23-24. Standing: Dec 15 AMZN 255P sold with nothing held (-$145); Dec 21 CRM 155P not opened by the sender (+$55).
- **G, real round trips (17, 5 days; unchanged, no fill today):** by entry slot PT < 07:15 5 / 0 won / -12.6 % / -$478; 07:15-07:45 1 / 0 / -30.8 % / -$140; 07:45-08:45 6 / 1 / -7.3 % / -$35; 08:45-10:00 4 / 1 / -4.0 % / -$43; >= 10:00 1 / 0 / -$145. Winners avg +$58 (+13.5 %) vs losers -$64 (-13.2 %): payoff 0.90 -> break-even win rate 53 %, actual 12 %. Exits followed the rule (median 0 min, never past the stop; 4 early exits, -$30). Always 1 contract, no size-up after a loss; $ at risk $37-1,020 (median $455).
- **H, entry quality of today's (unfilled) COIN orders:** COIN gapped +3.0 % (open 101.20 vs 98.23) above its week high (98.50); the 07:05 entry at ~101.8 came 2 min after a new day high (101.87): position in the day's range ~0.97, room to the next level ~0 ATR (at the high so far, nothing above within the week), level behind = the 07:00 high 101.42 (~0.06 ATR; ATR14 ~6). It went on to 102.96 at 07:14 and faded to 101.61 by 09:40. IV 0.62 vs HV20 0.80 (IV / HV 0.78, the weak < 0.8 bucket); theta 5.5 %/day (-$25 / contract) on the 100C and 11.0 %/day (-$24) on the 105C at 7 DTE; spread 3.4 / 5.0 %. **Chased into the day's high again -- not a good location**, the same pattern as all 17 filled entries (room <= 0.33 ATR on all, <= 0.05 on 10). Feeder trades (212 unique, medians): theta 6.8 %/day (-$36), IV / HV 0.87, IV vs own 10-day 1.00, front / back IV 1.13, room 0.08 ATR, behind 0.13 ATR. (Today's rows have no bar context in alpaca_review: m1_2026-12-24 is not on paper-data yet; computed above from minute_bars_2026-12-24.)
- **I, more time for losers (sunk-cost test: 'if you were in cash today, would you buy this exact contract at its current bid / ask and DTE?'):** feeder trades once the bid first hit -10 / -15 / -20 %: holding to the rule's exit +1.3 / +1.2 / +3.1 pt vs selling then (113 / 61 / 42 trades; all intervals include 0); 15 / 5 / 4 ended positive. Unchanged: cutting or waiting does not change the result; the loss is made at entry.
- **J, open positions:** none.
- **Real vs simulated (15 matched, unchanged):** real -11.3 % vs paper -12.5 %, return gap median -0.2 pt; entry slip median -0.11 %, exit 0.00 %. **Funnel (62 candidates, Dec 15-24):** done 15, skipped 36 (spread cap 21, overnight not mirrored 3, premium > $1,000 2, price range 6, before-07:15 2, early close 2), not bought 11 (today's 2 COIN).
**Feeder sets (paper, selector v5, 47 chosen).** Today 4 unique feeder trades, 0 won: COIN 100C / 105C -2.5 / -5.1 % (P0-exit sets; STP11's -8 % option stop -8.1 / -9.6 %), BE 220P / 202.5P 0.0 / -0.6 % (entered 09:45 and closed at once by the early-close rule). Cumulative 212 unique / 14 days: mean -4.2 %, win 29 %. Whole book today: 69 filled rows / 21 sets, mean -1.9 % (62 closed at 09:40 PT by the early-close rule); only winner RC MSTR +21.8 / +32.4 % (profit lock; a control, not traded on Alpaca).
**P0f9 / paired rule:** P0f9 no trade today; still 1 common day with P0f, 2 P0f9 trades -- too early (need >= 20 days and >= 60 trades). Paired rule: retired P8f, P9f (unchanged), no new set; closest next P8w (p 0.012, worse on 78 % of 9 days -- needs 10 days), P5f (p 0.031).
**Levers (in-sample, 212 unique feeder trades; 30 F + 19 H buckets tried):** candidates: move from the open with the trade > 1.5 % -8.3 % (n 71, 12 days; vs rest -6.3 [-12.6, -0.1], new today); IV / HV20 < 0.8 -7.7 % (n 61, 11 d) vs 0.8-1.0 -2.8 % (n 151; +4.9 [+0.4, +11.1]); front / back IV < 1.10 -8.4 % (n 76, 12 d) vs 1.10-1.25 -1.9 % (n 108, 8 d; +6.1 [+2.4, +10.0]). Three complementary pairs out of 49 buckets, two of them barely excluding 0: about what chance gives. The 'move from open' bucket repeats the chasing pattern, but the owner's run cap (0.5 ATR, live since Dec 22) already targets it; since Dec 22 entries that had run > 1.5 % still did -12.0 % vs -7.3 % (whole book, 22 vs 20 unique trades -- too few). All need new code; **no proposal written**.
**Weekly study (paper_compare, whole book 949 unique trades / 17 days, -10.6 %, win 20 %):** with SPY's gap +0.31 Spearman (day-boot p 0.004); move from open -0.18 (p 0.010); DTE +0.15 (p 0.09). Descriptive, in-sample. **Exit replay:** 284 contracts, 116 covered to 12:40 PT on 11 days; 86 of them are feeder contracts (11 days). Versus the current exit (VWAP stop + 15 % lock, -8.5 %), the best of 50 grid exits is +0.16 pt (+10 % target with VWAP stop, [-0.43, +0.84]); none of 50 excludes 0 on the improving side; every exit loses (-8.3 to -10.1 %).
**AUTO_CHANGES:** empty; nothing to track or revert. **Weekly adoption (ISO week 52): no change adopted** -- no exit setting meets the bar (0 of 50, above), and no feeding set meets the retirement bar: P2f 132 trades / 11 days -2.2 % [-5.1, +1.4] (interval includes 0; not on the current chosen list); ST1 -5.6 % [-10.0, -1.0] but only 28 trades / 8 days (needs >= 30 / >= 10; closest to qualifying); ST2 -6.6 % [-10.5, -4.0] with 15 / 7; P5c1 29 / 7. Gate `auto_change_check.py` prints OK on the unchanged file. No proposal file.
**Frozen forward tests (one line):** top-5 25 qualifying days (07:00 PT all: P1 edge vs random +3.4 pt, n 125); H13 / H14 / H13b / Stage C 23 of 60 days (37 to go; H13b edge +13.2 pt, p 0.05); H15-H19 18 of 60 (42 to go; H16 filled +0.23 %, per-day diff vs control +0.72 pt, p 0.001, 48 of >= 100 fills -- not a decision); F1-F4 17 of 60 signal days (43 to go; F1 P1 edge -1.9 pt, p 0.77) -- too early, no conclusion. H9 19 qualifying of 24 (10 / 8). No PR.
**Real spreads:** data/quotes (26 days) entry median A 10.7 % / B 10.9 % (p90 34.4 / 28.8), +1 h 8.8 / 8.2, next day 11.1 / 9.6; by slot 06:30-07:30 12.0 / 13.3, 11:00-13:00 8.6 / 7.4. Cell-48 logger no new file.
**Automatic pull:** no run after 13:05 PT, dispatched 14:24 PT, succeeded in ~3 min: schwab5_2026-12-24 (3,312 bars, 50 tickers -- **NFLX missing fourth day running**), flow_2026-12-24. Input hygiene (scratch only): 18 weekend files and empty picks_2026-12-14 set aside; assemble 62 five-min days. Flow Dec 2 from Drive; multi_entries_v2, tradability logs, Cell-48 quotes re-downloaded (unchanged since Nov 24-25). paper-data last pushed 10:30 PT.
**Next:** Dec 25 market closed (no run note unless something changes); next session Mon Dec 28. Auto-adoption check again Thu/Fri of next week; ST1 reaches the retirement sample at >= 30 trades / >= 10 days.
Files: `research/results/alpaca_review_2026-12-24/` (incl. `exit_replay_feeders_vs_base.csv`), `research/results/2026-12-24_1423_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Run 2026-12-28 14:23 PT (daily ALPACA / LIVE-PAPER review; Monday, no weekly study; `alpaca_review.py <paper> <bars> <out> <flow>`, `paired_retire.py <trades.csv> P0f9:P0f`; forward scripts with the arguments listed at the end of this entry)
**SCHWAB LOGIN BROKEN: today's paper session ended early and the research pull failed.** `ALERT_2026-12-28.txt` (07:20 PT): Schwab rejected the login 293 times starting 07:00 PT with `HTTP 400 unsupported_token_type` ("the SCHWAB_REFRESH_TOKEN value is not accepted as a refresh token; it is length 140, had surrounding spaces/newline. Copy the refresh_token field, not access_token or id_token"). The paper workflow run (started 05:38 PT) exited with code 1 at 07:20 PT. The research_pull run dispatched at 14:24 PT failed on the same Schwab login. **Owner action:** re-authorise Schwab, then paste only the `refresh_token` value, with no spaces or newline, into the GitHub secret SCHWAB_REFRESH_TOKEN. Dec 28 Schwab data (schwab5 / flow) is PENDING. Notification sent.
**Alpaca account.** No order today: no candidate passed the entry gate before the session stopped (18 gate checks 06:52-07:12 PT, all 'stock not between 1.0 and 1.5 % on the right side of VWAP'), and after 07:20 PT nothing ran. 0 fills; real P&L $0. No open positions (holdings 07:20 PT empty, no unmanaged). Equity 99,131.73 (last row Dec 25; no Dec 28 row because the session stopped). Cumulative cash from fills -$841 (-0.87 %).
- **Anomalies:** no new trading anomaly, no short option open. The only ALERT is the Schwab login above. Still on record: Dec 15 AMZN 255P sold with nothing held (-$145); Dec 21 CRM 155P not opened by the sender (+$55).
- **G, real round trips (17, 5 days; unchanged):** by entry slot PT < 07:15 5 / 0 won / -12.6 % / -$478; 07:15-07:45 1 / 0 / -30.8 % / -$140; 07:45-08:45 6 / 1 / -7.3 % / -$35; 08:45-10:00 4 / 1 / -4.0 % / -$43; >= 10:00 1 / 0 / -17.2 % / -$145. Winners avg +$58 (+13.5 %), losers avg -$64 (-13.2 %); payoff 0.90, so break-even needs a 53 % win rate; actual 12 %. Exits followed the rule (median 0 min, never past the stop; 4 early exits, -$30). Always 1 contract, no size-up after a loss; $ at risk $37-1,020 (median $455).
- **H, entry quality:** no Alpaca entry today. Cumulative, unchanged: on all 17 filled entries the room to the next level in the trade's direction was <= 0.33 ATR, and <= 0.05 ATR on 10 of them (chased into the day's high or low). Feeder trades (212 unique, medians): theta 6.8 %/day (-$36 / contract / day), IV / HV 0.86, IV vs its own 10-day level 1.00, front / back IV 1.12, room 0.08 ATR, level behind 0.13 ATR.
- **I, more time for losers (sunk-cost test: "If you were in cash today, would you buy this exact contract at its current bid / ask and DTE?"):** feeder trades, once the bid first hit -10 / -15 / -20 %, holding to the rule's exit instead of selling then: +1.3 / +1.2 / +3.1 pt (113 / 61 / 42 trades; every interval includes 0); 15 / 5 / 4 of them ended positive. Unchanged: the loss is made at entry.
- **J, open positions:** none.
- **Real vs simulated (15 matched, unchanged):** real -11.3 % vs paper -12.5 %; return gap median -0.2 pt. **Funnel (62 candidates, Dec 15-24; nothing new):** done 15, skipped 36, not bought 11.
**Feeder sets (paper).** The paper book made 1 trade today, before the stop: STC SMCI 27P -7.1 % (VWAP stop 07:05 PT). STC is a control and not traded on Alpaca. 0 feeder trades. Cumulative 212 unique feeder trades / 14 days: mean -4.2 %, win 29 %.
**P0f9 / paired rule:** P0f9 had no trade; still 1 common day with P0f and 2 P0f9 trades, so too early (needs >= 20 common days and >= 60 trades). Retired sets unchanged: P8f, P9f; no new retirement. Closest next: P8w (p 0.012, 9 days), P5f (p 0.031).
**Levers (in-sample, 212 unique feeder trades; 30 F + 19 H buckets tried):** IV / HV20 < 0.8 -7.7 % (n 61, 11 d) vs 0.8-1.0 -2.8 % (+4.9 [+0.4, +11.1]); front / back IV < 1.10 -8.2 % (n 80, 13 d) vs 1.10-1.25 -1.9 % (+5.9 [+2.4, +9.7]). Dec 24's 'move from open > 1.5 %' bucket no longer qualifies: with m1_2026-12-24 bars now on paper-data its interval is -6.2 [-12.4, +0.1], which includes 0. Two complementary pairs out of 49 buckets is about what chance gives. Both would need new code; no proposal.
**AUTO_CHANGES:** empty; nothing to track or revert. Not a Friday, so no adoption check. The next one is Thu Dec 31, the last trading day of ISO week 53 (Jan 1 is a holiday). No proposal file.
**Frozen forward tests (one line):** top-5 26 qualifying days (07:00 PT all: P1 edge vs random +3.0 pt, p 0.38, n 130); H13 / H14 24 of 60 days (36 to go); H13b / Stage C 23 of 60 (Dec 28 pending; H13b edge +13.2 pt, p 0.05); H15 / H18 19 of 60 (41 to go); H16 / H17 18 of 60 (Dec 28 pending; H16 filled +0.23 %, per-day diff vs control +0.72 pt, p 0.001, 48 of >= 100 fills); F1-F4 17 of 60 signal days (43 to go; F1 P1 edge -1.8 pt, p 0.80). H9 19 qualifying of 24, unchanged (needs Schwab SPY). Too early, no conclusion. No PR.
**Real spreads:** data/quotes (27 days) entry median A 10.7 % / B 10.9 % (p90 34.7 / 28.8), +1 h 8.8 / 8.1, next day 11.2 / 9.6. Cell-48 logger: no new file.
**Automatic pull:** FAILED (Schwab refresh token rejected; see top). Input hygiene (scratch only): 24 weekend files and 74 weekend SPY/QQQ rows set aside, plus empty picks_2026-12-14; assemble gave 66 five-min days. Flow Dec 2 from Drive. paper-data last pushed 07:20 PT (end of the aborted run; m1_2026-12-28 not written).
Forward script arguments (S = scratch, R = repo, F = S/fwd): `top5_fwd_h8.py S/main/data R F/top5_fwd_h8.csv`; `h9_fwd.py S/sw F/h9_fwd.csv`; `h10_h11_fwd.py S/main/data S/sw F/h10_h11_fwd.csv`; `checklist_v2_fwd.py R S/main/data F/checklist_v2_fwd.csv S/sw`; `stock_fwd.py S/main/data F/checklist_v2_fwd.csv F/top5_fwd_h8_signals.csv F/stock_fwd.csv`; `pullback_fwd.py R S/sw F/checklist_v2_fwd.csv F/pullback_fwd.csv`; `compress_fwd.py R S/sw F/compress_fwd.csv`; `rsi2_fwd.py S/main/data R/universe.txt F/rsi2_fwd.csv`; `implied_fwd.py S/paper S/main/data F/implied_fwd.csv`; `flow_fwd.py S/flow S/main/data F/flow_fwd.csv`; `fwd_tally.py S/main/data S/dl F/fwd_tally.csv`; `schwab_spreads.py S/dl/schwab_quotes S/main/data F/schwab_spreads.csv`; `daily_winners.py F/top5_fwd_h8_signals.csv F/checklist_v2_fwd.csv F/h10_h11_fwd_triggers.csv R/research/results/winners_catalog.csv R/research/WINNERS.md R/research/data/paper_trades.csv F/h9_fwd.csv F/{stock,pullback,compress,rsi2}_fwd_trades.csv F/flow_fwd_signals.csv`.
**Next:** once the Schwab secret is fixed, the next research pull backfills Dec 28 (or it stays PENDING). Next session Tue Dec 29.
Files: `research/results/alpaca_review_2026-12-28/`, `research/results/2026-12-28_1423_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Run 2026-12-29 14:23 PT (daily ALPACA / LIVE-PAPER review; Tuesday, no weekly study; `alpaca_review.py <paper> <bars> <out> <flow>` (re-run with m1 bars for Dec 28-29 built from paper/minute_bars_*, scratch only, because paper-data has no m1 file for them), `paired_retire.py <trades.csv> P0f9:P0f`; forward scripts with the arguments listed in the 2026-12-28 entry)
**Schwab login works again** (paper session ran the full day to 12:51 PT; research pull OK, see bottom). No new ALERT file.
**Alpaca account.** 1 real round trip, **+$36** from fills (bought HOOD Jan 8 72P at 2.17, sold at 2.53, +16.6 %). Cumulative cash from fills -$841 -> **-$805** (-0.81 %). Equity last logged 99,131.73 (Dec 28); no Dec 29 equity row yet, so today's fills cannot be reconciled with the equity change. No open positions at 12:51 PT (holdings empty, no unmanaged).
- **Orders (5 contracts sent, all HOOD puts, ladder from the mid capped at about mid + 2 %):** ST_dch 72P (08:20 PT) filled 08:29 at 2.17, sold 10:07 at 2.53 by the +15 % profit lock (rule exit 10:05, filled 2 min later one step lower). Not bought (cancelled unfilled after ~10 min; Alpaca ask 2-4 % above our cap): ST_dch 69P (cap 1.05, ask 1.06), ST_t1030 73P (cap 2.65, ask 2.66), ST_hiatr 75P / 70P (09:51; caps 4.85 / 2.30, asks 4.90 / 2.31). On paper these four won +23.6 / +15.7 / +3.0 / +6.1 % -- about **+$97 missed** at 1 contract each. (On Dec 23-24 the unfilled ones all lost on paper; one day each way, no conclusion.)
- **Anomalies:** none new; no short option open. Still on record: Dec 15 AMZN 255P sold with nothing held (-$145); Dec 21 CRM 155P not opened by the sender (+$55).
- **New file noted (not by this run):** `alpaca_dryrun_2026-12-29.csv` -- 92 'would_send' rows for 24 chosen sets, all flagged 'shared_contract (another chosen rule set holds it too: Alpaca would net them)'. Descriptive only.
- **G, real round trips (18, 6 days):** by entry slot PT < 07:15 5 / 0 won / -12.6 % / -$478; 07:15-07:45 1 / 0 / -30.8 % / -$140; **07:45-08:45 7 / 2 / -3.9 % / +$1** (today's trade); 08:45-10:00 4 / 1 / -4.0 % / -$43; >= 10:00 1 / 0 / -17.2 % / -$145. Winners 3, avg +$50 (+14.5 %); losers 15, avg -$64 (-13.2 %): payoff 0.79 -> break-even needs 56 % wins, actual 17 %. Exits followed the rule (median 0 min late, never > 5 min past the stop; 4 early exits, -$38 vs plan). Always 1 contract, no size-up after a loss; $ at risk $37-1,020 (median $395). Small sample.
- **H, entry quality of today's HOOD 72P (10 DTE):** entry 08:20 PT with HOOD at 72.77 = the day's low so far (72.73 at 08:13) and on the prior week's low (72.75, Dec 21): room to the next level 0.01 ATR, level behind (30-min opening-range low) 0.15 ATR, position in the day's range 0.98 toward the trade. **Chased into the day low / week support again -- not a good location**, same as all 17 earlier entries; this time support broke (low 71.71 at 11:41) and it won. Theta 5.5 %/day (-$12 / contract / day); IV / HV 0.87, IV vs its own 10-day 0.88, front / back IV 0.89 (no event premium); spread 4.1 %. Feeder trades (218 unique, medians): theta 6.7 %/day (-$35), IV / HV 0.87, IV vs own 0.99, front / back 1.12, room 0.07 ATR, behind 0.13 ATR.
- **I, more time for losers (sunk-cost test: "If you were in cash today, would you buy this exact contract at its current bid / ask and DTE?"):** feeder trades once the bid first hit -10 / -15 / -20 %: holding to the rule's exit +1.3 / +1.2 / +3.1 pt vs selling then (113 / 61 / 42 trades; every interval includes 0); 15 / 5 / 4 ended positive. Unchanged: the loss is made at entry.
- **J, open positions:** none.
- **Real vs simulated (16 matched):** real -9.6 % vs paper -10.6 %, return gap median -0.2 pt; today -1.5 pt (real buy 2.17 vs sim 2.21, real sell 2.53 vs sim 2.61). **Funnel (67 candidates, Dec 15-29):** done 16, skipped 36 (spread cap 21, overnight not mirrored 3, premium > $1,000 2, ...), not bought 15 (today 4).
**Feeder sets (paper).** Best day so far: 8 unique feeder trades (HOOD puts; 44 rows over 23 sets), all won, mean +16.4 % (profit lock +15 % at 10:05 PT for the 08:20-08:21 entries; ST_hiatr / ST1 / ST2 / ST_t1130 09:51 entries +3.0 / +6.1 % at the 12:45 close; STP11 +26.9 / +13.8 %). STP8 / STP9 entries not filled in 15 min. Controls: STC COST / AMD -2.8 / -4.8 % (VWAP stops). Cumulative 218 unique feeder trades / 15 days: mean -3.7 %, win 31 % (was -4.2 % / 29 %). One good day; does not change the picture.
**P0f9 / paired rule:** P0f9 no trade; 1 common day with P0f, 2 P0f9 trades -- too early (needs >= 20 days and >= 60 trades). Retired unchanged: P8f, P9f; no new retirement. Closest: P8w (p 0.012, 9 days), P5f (p 0.031).
**Levers (in-sample, 218 unique feeder trades; 30 F + 19 H buckets tried):** F candidates: move from open with the trade > 1.5 % -8.3 % (n 71, 12 d; vs rest -6.9 [-13.6, -0.7], back with the Dec 29 bars); IV / HV20 < 0.8 -7.7 % (n 61, 11 d) vs 0.8-1.0 -2.1 % (n 157; +5.6 [+1.1, +11.9]). H: 0 of 19 (the front / back IV < 1.10 bucket dropped out with today's winners at 0.89). Three of 49 is about chance level; all need new code; no proposal.
**AUTO_CHANGES:** empty; nothing to track or revert. Gate `auto_change_check.py` prints OK on the unchanged file. Next adoption check Thu Dec 31 (last trading day of ISO week 53); ST1 now 30 trades / 9 days (mean -4.9 %, after today's +3.0 / +6.1 %): needs >= 10 days before the retirement bar applies. No proposal file.
**Frozen forward tests (one line):** top-5 27 qualifying days (07:00 PT all: P1 edge vs random +2.4 pt, n 135); H13 / H14 / H13b / Stage C 25 of 60 days (35 to go; H13b edge +12.5 pt, p 0.04); H15-H19 20 of 60 (40 to go; H16 filled +0.23 %, diff vs control +0.72 pt/day, p 0.001, 48 of >= 100 fills, 2 days pending); F1-F4 18 of 60 signal days (42 to go; F1 P1 edge -1.8 pt, p 0.80; Dec 28 flow lost to the Schwab outage). H9 19 qualifying of 24 (10 / 8). Too early, no conclusion. No PR.
**Real spreads:** data/quotes (28 days) entry median A 10.8 % / B 10.8 %, +1 h 8.8 / 8.0, next day 11.0 / 9.5; by slot 06:30-07:30 12.4 / 13.3, 11:00-13:00 8.3 / 7.3. Cell-48 logger: no new file.
**Automatic pull:** no run after 13:05 PT; dispatched 14:24 PT, succeeded: schwab5 / schwab30 / daily for Dec 28 (backfilled) and Dec 29, flow_2026-12-29. flow_2026-12-28 cannot be backfilled (snapshot). Input hygiene (scratch only): 28 weekend files and empty picks_2026-12-14 set aside; assemble 64 five-min days. Flow Dec 2, multi_entries_v2, tradability logs, Cell-48 quotes from Drive (unchanged since Nov 24-25). paper-data last pushed 12:51 PT.
**Next:** Wed Dec 30 daily run; Thu Dec 31 weekly study + adoption check.
Files: `research/results/alpaca_review_2026-12-29/`, `research/results/2026-12-29_1423_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Run 2026-12-30 14:23 PT (daily ALPACA / LIVE-PAPER review; Wednesday, no weekly study; `alpaca_review.py <paper> <bars> <out> <flow>` (m1 bars for Dec 28 and Dec 30 built from paper/minute_bars_*, scratch only, as on Dec 29), `paired_retire.py <trades.csv> P0f9:P0f`; forward scripts with the arguments listed in the 2026-12-28 entry)
**Alpaca account.** 1 trade idea, 2 contracts (ST1 leader, TER Jan 15 puts), both lost: **-$230 real from fills** (230P bought 20.40, sold 18.70, -8.3 %, -$170; 195P bought 4.50, sold 3.90, -13.3 %, -$60). Cumulative cash from fills -$805 -> **-$1,035** (-1.04 %). Equity last logged 99,167.68 (Dec 29; the Dec 28 -> 29 change +$35.95 reconciles with Dec 29's +$36 HOOD fill); no Dec 30 equity row yet. No open positions at 12:51 PT (holdings empty, no unmanaged).
- **Orders today:** TER 230P / 195P sent 10:15 PT at the mid (19.95 / 4.45), laddered up 3 steps, filled 10:21 at 20.40 / 4.50; both sold at the 12:45 PT same-day close (rule exit). Skipped 4 by the $10-$220 stock-price rule: ETN 330P (ST_dch, 07:47), COHR 250P (ST_mom1, 07:51), AMD 485P / 460P (ST1, 09:56). On paper those made -6.3 / +2.3 / -4.6 / -2.1 % (about -$135 at 1 contract), so the skips saved money today. Not bought: 0.
- **Anomalies:** none new; no short option open; no new ALERT. Note (not an anomaly): both exit limits were set below Alpaca's bid (230P limit 18.70 vs bid 19.05; 195P 3.90 vs 3.95) and filled at the limit, about $40 below the quoted bid; the paper trader's simulated exits are the same prices, so the return gap is unaffected. Still on record: Dec 15 AMZN 255P sold with nothing held (-$145); Dec 21 CRM 155P not opened by the sender (+$55).
- **G, real round trips (20, 7 days):** by entry slot PT < 07:15 5 / 0 won / -12.6 % / -$478; 07:15-07:45 1 / 0 / -30.8 % / -$140; 07:45-08:45 7 / 2 / -3.9 % / +$1; 08:45-10:00 4 / 1 / -4.0 % / -$43; **>= 10:00 3 / 0 / -12.9 % / -$375** (today's 2). Winners 3, avg +$50 (+14.5 %); losers 17, avg -$70 (-12.9 %): payoff 0.72 -> break-even needs 58 % wins, actual 15 %. Exits followed the rule (median 0 min late, none > 5 min past; 4 early exits, -$38 vs plan). Always 1 contract, no size-up after a loss; $ at risk $37-2,040 (median $452; today's 230P at $2,040 is the largest so far); the 3 biggest premiums account for -$495 of -$1,035. Small sample.
- **H, entry quality of today's TER puts (16 DTE):** entry 10:15 PT with TER at 216.34, a cent-level above the day's low so far (216.20): room to the next level 0.01 ATR, level behind (30-min opening-range low) 0.08 ATR, position in the day's range 0.98 toward the trade. **Chased into the day low again -- not a good location**; TER dipped to 214.93 at 12:09 then bounced to 217.01 by 12:44, so the puts lost. Theta 230P 1.7 %/day (-$34 / contract / day), 195P 6.5 %/day (-$29); IV / HV 0.85 / 0.90; IV vs its own level and front / back IV not available (TER not in the logged chains); spreads 8.5 % / 6.7 %. All 20 Alpaca entries so far have had <= 0.33 ATR room, 12 of them <= 0.05 ATR. Feeder trades (227 unique, medians): theta 6.5 %/day (-$35), IV / HV 0.87, IV vs own 0.99, front / back 1.12, room 0.07 ATR, behind 0.13 ATR.
- **I, more time for losers (sunk-cost test: "If you were in cash today, would you buy this exact contract at its current bid / ask and DTE?"):** feeder trades once the bid first hit -10 / -15 / -20 %: holding to the rule's exit +1.3 / +1.2 / +3.1 pt vs selling then (117 / 61 / 42 trades; every interval includes 0); 15 / 5 / 4 ended positive. Unchanged: the loss is made at entry.
- **J, open positions:** none.
- **Real vs simulated (18 matched):** real -9.7 % vs paper -10.6 %, return gap median -0.1 pt; today -0.1 / +0.5 pt (buys 20.40 / 4.50 vs sim 20.375 / 4.525, sells equal). **Funnel (73 candidates, Dec 15-30):** done 18, skipped 40 (spread cap 21, today 4 by the $10-$220 price rule, overnight not mirrored 3, premium > $1,000 2, ...), not bought 15.
**Feeder sets (paper).** 9 unique feeder trades today, mean -4.3 %: TER 230P / 195P -8.2 / -13.8 % (ST1, ST_t1130, ST_dch, ST_s70, ST_s85; 12:45 close), AMD 485P / 460P -4.6 / -2.1 % (ST1, ST_dch), ETN 330P -6.3 % (ST_dch / ST_mom1, VWAP stop 12:30), COHR 250P +2.3 % (ST_mom1), INTC 57P +16.1 % (P0f family incl. P2f; profit lock 10:15). Controls: STC AAPL / ANET / NEE / META -4.7 / -5.7 / -3.0 / -11.0 / -13.5 %, RC NVDA -1.8 / -1.0 % (VWAP stops). Cumulative 227 unique feeder trades / 16 days: mean -3.7 %, win 30 %.
**P0f9 / paired rule:** P0f9 had 1 trade today (INTC 57P +16.2 %, same as P0f); 2 common days with P0f, 3 P0f9 trades, daily diff -0.5 pt, p 0.50 -- too early (needs >= 20 days and >= 60 trades). Retired unchanged: P8f, P9f; no new retirement. Closest: P8w (p 0.012, 9 days), P5f (p 0.031).
**Levers (in-sample, 227 unique feeder trades; 30 F + 19 H buckets tried):** F: move from open with the trade > 1.5 % -8.5 % (n 75, 13 d; vs rest -7.2 [-13.3, -1.3]); IV / HV20 < 0.8 -7.7 % (n 61, 11 d) vs 0.8-1.0 -2.2 % (n 166; +5.5 [+1.0, +11.3]). H: 0 of 19. Three of 49 (two of them one complementary pair) is about chance level; all need new code; no proposal.
**AUTO_CHANGES:** empty; nothing to track or revert. Gate `auto_change_check.py` prints OK on the unchanged file. Not the last trading day of the week, so no adoption today. **Preview for tomorrow's check (Thu Dec 31, last trading day of ISO week 53):** ST1 now meets the retirement bar on its paper trades -- 34 trades, 10 days, mean -5.2 %, day-clustered 95 % interval [-8.9, -1.1] (in-sample, small sample); the real Alpaca trades it led (TER today) do not point the other way. ST2 (17 trades / 8 days, -5.3 %) does not yet meet n / days. To be decided with the full weekly study tomorrow.
**Frozen forward tests (one line):** top-5 28 qualifying days (07:00 PT all: P1 edge vs random +0.9 pt, n 140); H13 / H14 / H13b / Stage C 26 of 60 days (34 to go; H13b edge +11.7 pt, p 0.05); H15-H19 21 of 60 (39 to go; H16 filled +0.24 %, diff vs control +0.70 pt/day, p 0.001, 49 of >= 100 fills, 3 days pending); F1-F4 19 of 60 signal days (41 to go; F1 P1 edge -3.1 pt). H9 19 qualifying of 24 (10 / 8). Too early, no conclusion. No PR.
**Real spreads:** data/quotes (29 days) entry median A 10.7 % / B 10.8 %, +1 h 8.8 / 8.0, next day 11.0 / 9.4; by slot 06:30-07:30 12.3 / 13.4, 11:00-13:00 8.3 / 7.3. Cell-48 logger: no new file.
**Automatic pull:** no run after 13:05 PT; dispatched 14:24 PT, succeeded: schwab5 / schwab30 / daily and flow for Dec 30. Input hygiene (scratch only): 28 weekend files and empty picks_2026-12-14 set aside; assemble 65 five-min days. Flow Dec 2, multi_entries_v2, tradability logs, Cell-48 quotes from Drive (unchanged since Nov 24-25). paper-data last pushed 12:51 PT.
**Next:** Thu Dec 31 weekly study + adoption check (ST1 retirement is the leading candidate); NYSE closed Fri Jan 1.
Files: `research/results/alpaca_review_2026-12-30/`, `research/results/2026-12-30_1423_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`.

## Run 2026-12-31 14:23 PT (daily ALPACA / LIVE-PAPER review; Thursday = last trading day of ISO week 53 (NYSE closed Fri Jan 1), so the weekly study and adoption check ran: `alpaca_review.py <paper> <bars> <out> <flow>` (m1 bars for Dec 28 and Dec 31 built from paper/minute_bars_*, scratch only), `paired_retire.py <trades.csv> P0f9:P0f`, `exit_replay.py <paper> <out>`, `paper_compare.py <trades.csv> <bars> <out>`; forward scripts with the arguments listed in the 2026-12-28 entry)
**AUTO-ADOPTED A1: ST1 RETIRED** (no new ST1 entries from the next paper session, Mon Jan 4; Alpaca follows because the sender mirrors the paper leaders). Evidence on ST1's paper trades: 36 trades, 11 days, mean -5.6 %, win 22 %, day-clustered 95 % interval of the mean [-9.2, -1.6] (bar: >= 10 days, >= 30 trades, mean < 0, interval below 0; in-sample, small sample). The real Alpaca trades it led point the same way: 4 round trips, all lost, -$595 (BE 215C / 230C Dec 17 -$365, TER 230P / 195P Dec 30 -$230); today's ST1 QCOM order went unfilled (on paper it lost -14.1 %). Why this change: it is the only one that meets its bar. No exit setting does (exit_replay, 315 contracts / 145 covered on 14 days: every grid cell's covered mean is between -5.7 and -7.3 %, against -6.4 % for no stop and no target), and every lever needs new code. Gate `auto_change_check.py`: OK. Retirements are not auto-reverted; the owner can undo it by removing entry A1. Notification sent.
**Alpaca account.** No fill today: **real P&L $0**. Cumulative cash from fills -$1,035 (-1.04 %). Equity 98,937.51 (Dec 30 row; the Dec 29 -> 30 change -$230.17 reconciles with Dec 30's -$230 TER fills; no Dec 31 row yet, and none is needed because nothing filled). No open positions at 12:51 PT (holdings empty, no unmanaged).
- **Orders today (2 candidates):** QCOM Jan 15 157.5P (ST1 leader) sent 09:45 PT at the mid 6.25 (Alpaca bid 6.10 / ask 6.45), stepped up to 6.40, not filled, cancelled 09:55: **not bought** -- lucky: on paper it lost -14.1 % (about -$90 at 1 contract). NXPI Jan 8 265P (ST1, 08:45) **skipped** by the $10-$220 stock-price rule (NXPI 261.05); it lost -11.1 % on paper (about -$100), so the skip saved money.
- **Anomalies:** none new; no short option open; no new ALERT. Still on record: Dec 15 AMZN 255P sold with nothing held (-$145); Dec 21 CRM 155P not opened by the sender (+$55).
- **G, real round trips (20, 7 days; unchanged):** by entry slot PT < 07:15 5 / 0 won / -12.6 % / -$478; 07:15-07:45 1 / 0 / -30.8 % / -$140; 07:45-08:45 7 / 2 / -3.9 % / +$1; 08:45-10:00 4 / 1 / -4.0 % / -$43; >= 10:00 3 / 0 / -12.9 % / -$375. Winners 3, avg +$50 (+14.5 %); losers 17, avg -$70 (-12.9 %): payoff 0.72, so break-even needs 58 % wins; actual 15 %. Exits followed the rule (median 0 min late, none > 5 min past the plan; 4 early exits, -$38 vs plan). Always 1 contract, no size-up after a loss; $ at risk $37-2,040 (median $452); the 3 biggest premiums account for -$495 of -$1,035. Small sample.
- **H, entry quality:** no Alpaca fill. The unfilled QCOM 157.5P (15 DTE) was signalled at 09:45 PT with QCOM at 156.67, **at the day's low, which was also a new week low** (position in the day's range 1.00, level behind 0.00 ATR) -- chased again, the same pattern as all 20 filled entries (room <= 0.33 ATR on all of them, <= 0.05 ATR on 12). Theta 3.2 %/day (-$20 / contract / day), IV / HV 0.92, IV vs its own 10-day level 1.10, front / back IV 0.93. NXPI 265P (8 DTE): room 0.30 ATR to the week low, but at the day low (range position 1.00); theta 4.3 %/day (-$40), IV / HV 0.73. Feeder trades (232 unique, medians): theta 6.5 %/day (-$35), IV / HV 0.87, IV vs own 1.00, front / back 1.12, room 0.07 ATR, behind 0.13 ATR. (Script note: the H table lists Dec 30's two TER contracts twice -- 22 rows for 20 trades; the summaries above count each trade once.)
- **I, more time for losers (sunk-cost test: "If you were in cash today, would you buy this exact contract at its current bid / ask and DTE?"):** feeder trades once the bid first hit -10 / -15 / -20 %: holding to the rule's exit +1.2 / +1.2 / +3.1 pt vs selling then (121 / 61 / 42 trades; every interval includes 0); 15 / 5 / 4 ended positive. Unchanged: the loss is made at entry.
- **J, open positions:** none.
- **Real vs simulated (18 matched, unchanged):** real -9.7 % vs paper -10.6 %; return gap median -0.1 pt. **Funnel (75 candidates, Dec 15-31):** done 18, skipped 41 (spread cap 21, $10-$220 price rule 5, overnight not mirrored 3, premium > $1,000 2, ...), not bought 16.
**Feeder sets (paper).** Today the S&P sets took 2 contracts, both puts, both lost: NXPI 265P -11.1 % (ST1, ST2, ST_t1130, ST_s70 / s85 / s92 / su70, ST_hiatr, STP0-3 / 7 / 12a-c; 12:45 close; STP11's -8 % stop also -11.1 %) and QCOM 157.5P -14.1 % (ST1, ST_dcb, ST2, ST_t1130, the STP twins; STP11 -8.7 % on its stop; STP8 / STP9 -24.4 %: exit limit moved to the bid). New unique feeder trades 5, mean -13.2 %. Controls: RC HOOD 68P / 71P +17.7 / +16.1 % (profit lock), STC MU 692.5C / 725C -10.7 / -12.8 % (VWAP stop). Non-feeding P sets: CRWV 49P +17.4 %, CRWV 52P -6.7 %, ARM 170P -3.8 %. Cumulative 232 unique feeder trades / 17 days: mean -3.8 %, win 30 %. Other feeding sets vs the retirement bar: ST2 -6.1 % (19 trades, 9 days; interval [-9.9, -2.8]) and ST_hiatr -6.5 % (12 / 6) fall below it on n and days; everything else has an interval that includes 0.
**P0f9 / paired rule:** P0f9 had no trade today; 2 common days with P0f, 3 P0f9 trades, daily diff -0.5 pt, p 0.50 -- too early (needs >= 20 days and >= 60 trades). Paired-rule retirements unchanged: P8f, P9f; none new. Closest: P8w (p 0.012, 9 days), P5f (p 0.031).
**Levers (in-sample, 232 unique feeder trades; 30 F + 19 H buckets tried):** 4 F candidates: move from open with the trade > 1.5 % -8.7 % (n 80, 14 d; vs rest -7.3 [-13.4, -1.7]; a candidate on Dec 24, 30 and 31); days to expiry 6-8 -6.1 % (n 107, 8 d; -4.1 [-10.0, -0.1], new, barely excludes 0); IV / HV20 < 0.8 -7.8 % (n 64, 12 d) and its complement 0.8-1.0 -2.3 % (n 168; +5.5 [+1.2, +11.4]). H: 0 of 19. 4 of 49, with two of them a complementary pair, is close to what chance gives (~2.5). All would need new code; no proposal. paper_compare (all paper trades): the +15 % profit lock (136 exits, +18.7 %) is still the only winning exit; direction right at 12:45 PT 381 trades -1.1 % vs wrong 612 -15.9 %.
**AUTO_CHANGES tracking:** A1 (ST1 retired) adopted today, 0 days, 0 trades since. Baseline for tracking: ST1's 10 trading days before adoption (Dec 16-30) 27 trades, mean -5.3 %. It is a retirement, so there is no automatic revert. No other entries.
**Frozen forward tests (one line):** top-5 29 qualifying days (07:00 PT all: P1 edge vs random +1.4 pt, p 0.44, n 145); H13 / H14 / H13b / Stage C 27 of 60 days (33 to go; H13b edge +10.1 pt, p 0.07); H15-H19 22 of 60 (38 to go; H16 filled +0.23 %, diff vs control +0.73 pt/day, p 0.002, 50 of >= 100 fills, 4 days pending); F1-F4 20 of 60 signal days (40 to go; F1 P1 edge -3.7 pt, p 0.94). H9 19 qualifying of 24 (10 / 8). Too early, no conclusion. No PR.
**Real spreads:** data/quotes entry median A 10.7 % / B 10.8 % (q75 19.1 / 18.4; 20 % / 19 % of quotes <= 5 %). Cell-48 logger: no new file (Drive still Nov 19 / Nov 24).
**Automatic pull:** no run after 13:05 PT; dispatched 14:24 PT, succeeded: schwab5 / schwab30 / daily and flow for Dec 31. Input hygiene (scratch only): 28 weekend files and empty paper picks_2026-12-14 set aside; assemble 66 five-min days. Flow Dec 2, multi_entries_v2, tradability logs and Cell-48 quotes from Drive (unchanged since Nov 24-25). paper-data last pushed 12:51 PT.
**Next:** NYSE closed Fri Jan 1. Mon Jan 4 is the first session without ST1; the next adoption check is the last trading day of ISO week 1 (Fri Jan 8).
Files: `research/results/alpaca_review_2026-12-31/` (incl. exit_replay_summary.csv, paper_compare_rulesets.csv), `research/results/2026-12-31_1423_forward.csv.gz`, `research/results/checklist_v2_fwd_latest.csv`, `research/WINNERS.md`, `research/results/winners_catalog.csv`, `research/data/paper_trades.csv`, `research/scripts/colab_paper_trader.py` (AUTO_CHANGES: A1).
