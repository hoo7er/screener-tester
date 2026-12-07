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
| screener top-5, liquid and volatile names only | `screener_top5_liquid_volatile`: the dashboard top 5 taken only from tickers whose real option spread is tight (median logged entry spread <= 5%, from `data/quotes`, using only earlier days) and whose daily ATR is above the median that day. Compared with `control_random_liquid_volatile` (random picks in the same pool) and with plain `screener_top5`. Forward from 2026-11-25. |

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

## Five-minute confirmation (`tester/confirm5.py`)

The 15-minute chart gives the signal; the 5-minute chart then decides whether and when to enter. After every settle the job also stores the day's 5-minute bars (`data/bars5/`, ~58 days are fetched the first time)
and re-scores **every** settled 15-minute entry of **every** tester three ways, on 5-minute bars: **immediate** (enter at the signal), **confirm** (enter at the open after the first of the next two 5-minute bars after the signal, the bars ending at
T+5 and T+10 minutes, whose ribbon, momentum bar and fresh squeeze all agree with the trade direction) and **not_confirmed** (the 5-minute chart never agreed: enter at T+10 anyway = the matched control).
The question is `confirm` versus `not_confirmed` on the same signals and the same plan (paired by day, forward days only). Two plans are scored: `plan13` (the plan above) and `plan15` (+15% target, -25% stop, 1 day max).
Results: `reports/confirm5.md`, `data/confirm5_summary.csv`, every trade in `data/confirm5.csv.gz`. Run only this part with `python -m tester.collect settle5`.
Not modelled (needs real quotes): limit-only exits, the 6% spread filter, a fill that can fail.

## Real-time bars from Schwab (`tester/schwab.py`)

Yahoo's bars are delayed. When the three secrets `SCHWAB_APP_KEY`, `SCHWAB_APP_SECRET` and `SCHWAB_REFRESH_TOKEN` exist (GitHub: Settings -> Secrets and variables -> Actions), every download of 5- and 15-minute bars reads the Schwab
market-data price history first and uses Yahoo only for tickers Schwab did not answer (or answered with bars that fail a sanity check). Without the secrets nothing changes. Schwab expires the refresh token after 7 days: re-authorise
weekly and update `SCHWAB_REFRESH_TOKEN`; the log line `Schwab: token request failed ... invalid_grant` means it is time. Schwab bars are not dividend-adjusted like Yahoo's `auto_adjust` bars (a difference of well under 1% in a bar).
The option quote logger (`tester/quotes.py`) also reads Schwab's option chains first (real-time bid/ask; one call per ticker covers every expiry up to 30 days, 21 strikes either side of the money) and falls back to Yahoo, which is delayed about 15 minutes, per ticker. Each logged quote carries `source` (schwab / yahoo) and `quote_age_min` (how old Schwab's bid/ask stamp is: near 0 means real-time).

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

## Plan v2: 6% spread rule + mid-limit entry (`tester/plan2.py`)

Scores your actual entry rules on the real option quotes the logger saves: skip the signal when the spread is above 6%, otherwise rest a buy limit at the mid for 3 five-minute bars. The limit is paid only if the option dips by half its spread first, so the fastest winners are the ones you miss (adverse selection); an unfilled signal counts 0. Exits are limit-only with the real half-spread. Primary result uses Schwab (real-time) quotes; Yahoo-quote rows are shown separately because they are delayed and wide.

Results: `reports/plan2.md`, `data/plan2_summary.csv`, every signal in `data/plan2.csv.gz`. Run only this part with `python -m tester.collect settle2`. Returns are plan-model option %, not real fills; treat any row marked `too thin` (under 30 fills or 8 days) as no answer yet.

## Schwab first, Yahoo last resort

- Stock bars and option chains are read from Schwab (real-time) first. A ticker Schwab misses gets one retry; only then is Yahoo (delayed about 15 minutes) used, and the source is recorded.
- `data/sources.csv`: per run and interval, how many tickers came from Schwab and from Yahoo. Live signal rows carry `bar_source`.
- `meta.json` `schwab_start` is set at the first settle whose 15-minute bars were at least 90% Schwab. From that day on, trades are also scored as kind `forward_schwab` (the primary result) in `summary.csv`, `confirm5_summary.csv` and the reports. Kind `forward` still holds all forward days, which before that were scored on delayed Yahoo data.
- If Schwab answers less than half of the tickers (dead or missing token) the live job ends with an error once a day, after saving its data, so GitHub emails you. Re-authorise Schwab (about every 7 days) and update the `SCHWAB_REFRESH_TOKEN` secret.
- The live job now runs 4 minutes after each 15-minute bar closes (was 7).
