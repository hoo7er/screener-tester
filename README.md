# Strategy tester

Runs your screener's strategy on real Yahoo Finance data for testing, automatically, all through market hours, and keeps score.

- **live** (every 15 min, market hours): logs which testers would enter on the newest closed 15m bars -> `data/live/`
- **settle** (after the close): stores the day's bars, simulates every tester's exits, rewrites `reports/summary.md`
- **seed** (once): downloads ~58 days of 15m bars and replays them through every tester so you have a baseline on day one

The indicators are the same ports you use in the Colab screener (REDACTED INFO CUZ).
Every hypothetical entry is scored with **your own exit plan** (no fixed 2-hour hold): take profit at +13% on the option, stop at -25%, time stop at 2 trading days (7 DTE) or 7 trading days (21 DTE). Option returns are modelled from the stock move (see "How trades are scored").

## The testers (edit `tester/variants.py`)

| group | what it compares |
|---|---|
| time of day | entries at 09:45-10:30, 10:30-11:30, 11:30-13:00, 13:00-15:00 ET |
| squeeze dot | fire after orange/red vs after black; entering while compressing (orange/red vs black) |
| momentum bars | enter on the 1st, 2nd, or 3rd+ consecutive aqua (call) / red (put) bar |
| opp score | opp >= 70, 85, 92, and setup + 70 |
| exit rule | legacy: fixed 1h/2h/close/trail/tp-sl/momentum/ribbon exits on the same entries. Still recorded in `data/trades` and `data/summary_legacy.csv`, but not part of the scoreboard |
| control | random picks in the 1H ribbon direction. Everything must beat this. |
| volatility candidate | `hot_fire_hiatr`: a hot squeeze fire in a stock whose daily ATR is in the top third that day. Compared with `control_random_hiatr` (random picks in the same high-ATR stocks). Forward from 2026-11-16. One candidate out of 12 subgroup tests, so only Forward counts. |

Each variant makes up to 5 hypothetical entries a day (one per ticker) between 10:00 and 13:00 ET (07:00-10:00 PT) unless its window says otherwise.
Entry = next 15m bar's open after the signal bar closes. No entries on Fridays (scans still run on Fridays).

## How trades are scored (`tester/plan.py`)

For each entry and each profile (**A** = 7 DTE, 2-day max; **B** = 21 DTE, 7-day max) the 15m bars after entry are walked:

`option % = leverage x stock move % (in your direction) - theta % per calendar day x days held`

- **Target:** a resting sell limit at +13%. It fills once the bid gets there, so the option's mid must get half a spread above +13% inside a bar. Sold at exactly +13%.
- **Stop:** the option is at or below -25% at a bar's close (your alert) -> sold at the next open, less half a spread.
- **Time stop:** neither happened by the last day -> sold at the open of the 12:45 PT bar, less half a spread.
- A trade stays `pending` (not counted) until one of those happens.

Settings live in `tester/variants.py` (`TARGET_PCT`, `STOP_PCT`, `PLAN`, `EXIT_SPREAD_PCT`). Leverage and theta come from your Cell 23 option quotes
(`delta x stock price / option mid`, `theta / mid`) and are only as good as those quotes. This is a **model**: it ignores gamma, implied-volatility
changes and fills that are not at the mid, and it assumes you buy at the mid with a limit order. It is a fair way to compare entries against the random
control with the same exits, but it is not real option P&L. Per-trade detail for both profiles is in `data/plan.csv.gz`.

## One-time setup

1. Put these files in a GitHub repo (keep the folder layout, including the hidden `.github/workflows` folder).
2. **Settings -> Actions -> General -> Workflow permissions -> Read and write permissions -> Save.**
3. Edit `universe.txt` (one ticker per line). To use your screener's survivors, run this in Colab after cell 3 and paste the output:
   ```python
   print("\n".join(TICKERS))
   ```
4. **Actions tab -> `seed` -> Run workflow.** Wait for it to finish (a few minutes). Open `reports/summary.md`.
5. That's it. `live` and `settle` then run on their own on weekdays. To test them off-hours: Actions -> `live` -> Run workflow -> tick "force".

**Never put API keys or passwords in this repo.** It doesn't need any: Yahoo data needs no key.

## Reading the results

`reports/summary.md` is rewritten after every close. Two sections:

- **Forward** - real-time days after the repo was set up. This is the honest scoreboard.
- **Replay** - the seeded history re-run through the rules. Useful for a first look, but variants were chosen with this history in mind.

Columns: `avg_ret` average option return per trade (%, modelled) | `be_win` win rate needed to break even | `vs_control` minus the random control with the same exits |
`p_luck` chance noise alone matches the difference (paired by day) | `win_lo/win_hi` 95% range of the win rate | `target_pct/stop_pct/time_pct` how trades ended.
"too thin" means fewer than 30 trades or 8 days. With ~22 variants some will look good by luck; trust one only if it shows up in Forward too.

Other files: `data/trades/DATE.csv` (every hypothetical trade, incl. the move at +1...+16 bars), `data/live/DATE.csv` (what was flagged
live, with `lag_min` = how old the bar was when logged), `data/live/runs.csv` (heartbeat: proves each run happened),
`data/quality.csv` (live log vs recomputed after the close), `data/bars/` (one file per finished day, so history keeps growing past Yahoo's 60-day limit).

## Real option quotes (`tester/quotes.py`)

The scoring model assumes a 5% bid/ask spread (2.5 points each way). To check that with data, every live run also logs real Yahoo option quotes
(no keys needed) for the names it flags: the at-the-money contract for both profiles at **entry**, the same contract about an hour later (**plus1h**) and at the first run after
10:30 ET the next day (**nextday**) -> `data/quotes/DATE.csv`. After each close `reports/spreads.csv` shows the real spread (median, 90th percentile, share without a bid)
and a real round trip "buy at the ask, sell at the later bid". Run `python -m tester.quotes summary` any time. Limits: Yahoo option quotes are delayed about 15 minutes and
can be stale (`last_trade_age_min`), three snapshots per signal only, at most 12 new signals per run (best opp score first). A failed Yahoo call is skipped; it cannot stop the live job.

## Limits worth knowing

- GitHub scheduled runs can start a few minutes late or be skipped when GitHub is busy. Missed bars are recomputed after the close (see `data/quality.csv`).
- Yahoo's free intraday feed can lag slightly and differs a little from TradingView's bars, so borderline squeeze colors can differ.
- Free minutes: public repos are free. Private repos on the Free plan have a monthly allowance (check Settings -> Billing); this uses roughly 700-900 minutes a month.
- GitHub may pause scheduled workflows in a public repo after ~60 days with no repository activity. The daily data commits normally count as activity; if runs stop, re-enable under the Actions tab.

## Schwab data and the 5-minute layer (optional, off until you switch it on)

**Switching the bar source to Schwab** (read-only market data; no account access, no orders):
1. Make the repo **private** first (Schwab's market-data terms probably do not allow publishing their bars; this repo commits bars to `data/bars*`).
2. Settings -> Secrets and variables -> Actions -> **Secrets**: add `SCHWAB_APP_KEY`, `SCHWAB_APP_SECRET`, `SCHWAB_REFRESH_TOKEN` (get the refresh token with the same OAuth login you used in Colab). Never put these in a file.
3. Same page -> **Variables**: add `DATA_SOURCE` = `schwab`. Remove it (or empty it) to go back to Yahoo at any time.
4. The refresh token **expires about every 7 days**. When it does, the run still finishes using Yahoo, then fails on purpose so GitHub e-mails you. Re-authorize and update the secret.
5. Switching sources changes the bars the forward record is scored on (Yahoo is split/dividend adjusted, Schwab is not; timestamps and volume can differ slightly). Treat the switch date as a seam and note it. Confirm Schwab's current minute-bar lookback (`SCHWAB_MAX_DAYS` in `tester/schwab.py`) before running `seed`.

**The 5-minute layer** (`tester/fivemin.py`, workflow `live5`, extra step in `settle`): separate testers `m5_parent_15m`, `m5_confirm`, `m5_opp85`, `m5_fire` and a random control. They add two 5m checks (ribbon, momentum bar) to the six existing ones, score with the same opp weights on 5m timing, enter at the next 5m bar's open and exit with your plan walked on 5m bars. Outputs: `data/bars5`, `data/live5`, `data/trades5`, `reports/summary_5m.md`. Forward clock: `forward_start_5m` in `data/meta.json` (set at the first settle). The 15m scoreboard is untouched.
`m5_parent_15m` is the old 15m rule entered on 5m bars: a 5m variant only counts if it beats it and `control_random` over a real forward sample (>= 20 days). Results are the stock's move converted to a modelled option return, not real option P&L.
GitHub's 5-minute cron is best-effort (late or skipped runs happen) and private repos have a monthly free-minutes limit; check `data/live5/runs5.csv` and Settings -> Billing.
