# Unattended paper test

`.github/workflows/paper.yml` runs `paper/run_daily.py` on GitHub every trading day; no browser tab is needed. It places **no orders**: it records what each rule set would have done at real Schwab bid / ask.

| Pacific time | What runs | Output (branch `paper-data`) |
|---|---|---|
| before 06:25 | morning snapshot | `morning/` |
| 05:50-13:05 | paper trader: 07:00 picks, all rule sets, exits every 5 min | `paper/` (`trades.csv`, `positions.json`, `picks_*.csv`, `quotes_*.csv`) |
| after 13:05 | options-market logger | `options_flow/` |

- **Code:** the frozen Colab cells from branch `research-log` (`research/scripts/colab_*.py`), run unchanged except for three things: no Google Drive, output to `paper-data`, and a 5 h 35 min cap per job (GitHub stops jobs at 6 h).
- **Resuming:** later triggers continue the day from `positions.json`.
- **Saving:** results are pushed every 10 minutes.
- **Login:** the repo secrets `SCHWAB_APP_KEY`, `SCHWAB_APP_SECRET` and `SCHWAB_REFRESH_TOKEN`, the same ones the live screener uses. **Schwab expires the refresh token after 7 days.** Re-authorise weekly and update `SCHWAB_REFRESH_TOKEN`. If it has expired, the run stops at its first step and shows red in the Actions tab.
- **Alpaca (log-only):** after 12:50 PT `paper/alpaca_bridge.py` writes `paper/alpaca_dryrun_<day>.csv` and `alpaca_dryrun_summary.csv` into `paper-data`: the Alpaca *paper* orders it WOULD send for ST1, ST2 and STC (1 contract each, limit orders, OCC symbols, caps). It has no network code and needs no keys; nothing is sent.
- **Manual run:** Actions -> paper -> Run workflow. It does whatever fits the current time.
- **Do not also run the paper trader in Colab** on the same day, or the trades will be logged twice in two places.
