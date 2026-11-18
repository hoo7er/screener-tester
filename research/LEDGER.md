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
