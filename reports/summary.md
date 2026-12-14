# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-12-14** | 46 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test, real-time Schwab data only (primary)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random_hiatr | 20 | 0 | 4 | 60.00 | 38.66 | 78.12 | 73.22 | -6.42 | 0.00 | 60.00 | 40.00 | 0.00 | 0.07 |  | control |
| control_random | 20 | 0 | 4 | 50.00 | 29.93 | 70.07 | 72.43 | -10.58 | 0.00 | 50.00 | 50.00 | 0.00 | 0.33 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 20 | 0 | 4 | 70.00 | 48.10 | 85.45 | 70.06 | -0.03 | 10.55 | 70.00 | 25.00 | 5.00 | 0.34 |  | too thin |
| dot_compressing_black | 20 | 0 | 4 | 70.00 | 48.10 | 85.45 | 70.55 | -0.24 | 10.34 | 70.00 | 30.00 | 0.00 | 0.31 |  | too thin |
| dot_fire_after_black | 3 | 0 | 2 | 33.33 | 6.15 | 79.23 | 68.99 | -14.94 | -4.36 | 33.33 | 66.67 | 0.00 | 0.10 |  | too thin |
| dot_compressing_hot | 20 | 0 | 4 | 40.00 | 21.88 | 61.34 | 73.75 | -16.72 | -6.14 | 40.00 | 60.00 | 0.00 | 0.33 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 20 | 0 | 4 | 65.00 | 43.29 | 81.88 | 72.03 | -3.27 | 3.15 | 65.00 | 35.00 | 0.00 | 0.11 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 20 | 0 | 4 | 60.00 | 38.66 | 78.12 | 72.14 | -5.67 | 4.91 | 60.00 | 35.00 | 5.00 | 0.46 |  | too thin |
| mom_run_2 | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 70.81 | -11.49 | -0.91 | 45.00 | 55.00 | 0.00 | 0.33 |  | too thin |
| mom_run_1 | 20 | 0 | 4 | 40.00 | 21.88 | 61.34 | 71.35 | -14.22 | -3.64 | 40.00 | 60.00 | 0.00 | 0.30 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 20 | 0 | 4 | 60.00 | 38.66 | 78.12 | 73.11 | -6.34 | 4.24 | 60.00 | 40.00 | 0.00 | 0.15 |  | too thin |
| score_92 | 18 | 0 | 4 | 55.56 | 33.72 | 75.44 | 73.19 | -8.55 | 2.03 | 55.56 | 44.44 | 0.00 | 0.20 |  | too thin |
| score_70 | 20 | 0 | 4 | 50.00 | 29.93 | 70.07 | 71.58 | -9.87 | 0.71 | 50.00 | 50.00 | 0.00 | 0.20 |  | too thin |
| score_setup_70 | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 71.68 | -12.25 | -1.67 | 45.00 | 50.00 | 5.00 | 0.31 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 20 | 0 | 4 | 50.00 | 29.93 | 70.07 | 71.20 | -9.57 | 1.01 | 50.00 | 45.00 | 5.00 | 0.32 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 20 | 0 | 4 | 65.00 | 43.29 | 81.88 | 72.37 | -3.26 | 7.32 | 60.00 | 35.00 | 5.00 | 0.62 |  | too thin |
| time_1030-1130 | 20 | 0 | 4 | 60.00 | 38.66 | 78.12 | 70.21 | -4.45 | 6.13 | 60.00 | 40.00 | 0.00 | 0.15 |  | too thin |
| time_1130-1300 | 20 | 0 | 4 | 50.00 | 29.93 | 70.07 | 70.27 | -8.86 | 1.72 | 50.00 | 50.00 | 0.00 | 0.12 |  | too thin |
| time_0945-1030 | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 70.94 | -11.61 | -1.03 | 45.00 | 45.00 | 10.00 | 0.51 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random_hiatr | 77 | 0 | 16 | 54.55 | 43.47 | 65.19 | 73.94 | -9.68 | 0.00 | 54.55 | 45.45 | 0.00 | 0.06 |  | control |
| control_random | 80 | 0 | 16 | 50.00 | 39.30 | 60.70 | 71.99 | -10.20 | 0.00 | 50.00 | 48.75 | 1.25 | 0.33 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 17 | 1 | 11 | 64.71 | 41.30 | 82.69 | 71.48 | -3.09 | 7.12 | 64.71 | 35.29 | 0.00 | 0.18 | 0.11 | too thin |
| dot_compressing_black | 79 | 1 | 16 | 64.56 | 53.56 | 74.20 | 73.47 | -4.37 | 5.84 | 64.56 | 34.18 | 1.27 | 0.41 | 0.08 | no edge |
| dot_fire_after_hot | 77 | 1 | 16 | 61.04 | 49.87 | 71.16 | 73.87 | -6.38 | 3.82 | 61.04 | 37.66 | 1.30 | 0.25 | 0.16 | no edge |
| dot_compressing_hot | 78 | 0 | 16 | 43.59 | 33.14 | 54.64 | 75.01 | -15.44 | -5.23 | 41.03 | 56.41 | 2.56 | 0.44 | 0.82 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 69 | 0 | 16 | 53.62 | 41.98 | 64.89 | 72.91 | -9.25 | 0.42 | 53.62 | 46.38 | 0.00 | 0.07 | 0.42 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 79 | 1 | 16 | 59.49 | 48.47 | 69.63 | 73.75 | -7.06 | 3.14 | 59.49 | 39.24 | 1.27 | 0.31 | 0.27 | no edge |
| mom_run_1 | 77 | 0 | 16 | 53.25 | 42.21 | 63.97 | 74.82 | -10.67 | -0.46 | 50.65 | 46.75 | 2.60 | 0.41 | 0.49 | no edge |
| mom_run_2 | 80 | 0 | 16 | 50.00 | 39.30 | 60.70 | 72.67 | -10.78 | -0.58 | 50.00 | 50.00 | 0.00 | 0.31 | 0.55 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 78 | 1 | 16 | 56.41 | 45.36 | 66.86 | 74.64 | -9.34 | 0.86 | 56.41 | 43.59 | 0.00 | 0.22 | 0.43 | no edge |
| score_70 | 79 | 1 | 16 | 51.90 | 41.05 | 62.57 | 73.85 | -10.91 | -0.71 | 51.90 | 48.10 | 0.00 | 0.22 | 0.53 | no edge |
| score_setup_70 | 79 | 1 | 16 | 50.63 | 39.84 | 61.37 | 73.85 | -11.54 | -1.34 | 50.63 | 48.10 | 1.27 | 0.27 | 0.57 | no edge |
| score_92 | 67 | 0 | 15 | 50.75 | 39.06 | 62.35 | 74.98 | -12.59 | -2.39 | 50.75 | 49.25 | 0.00 | 0.14 | 0.60 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 79 | 1 | 16 | 53.16 | 42.27 | 63.76 | 73.58 | -10.05 | 0.16 | 53.16 | 45.57 | 1.27 | 0.28 | 0.48 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 77 | 3 | 16 | 70.13 | 59.15 | 79.20 | 75.78 | -3.00 | 7.20 | 66.23 | 31.17 | 2.60 | 0.67 | 0.04 | no edge |
| time_1130-1300 | 80 | 0 | 16 | 61.25 | 50.29 | 71.18 | 73.60 | -6.08 | 4.12 | 61.25 | 37.50 | 1.25 | 0.39 | 0.21 | no edge |
| time_1030-1130 | 80 | 0 | 16 | 57.50 | 46.57 | 67.74 | 74.53 | -8.69 | 1.51 | 57.50 | 42.50 | 0.00 | 0.19 | 0.38 | no edge |
| time_0945-1030 | 78 | 0 | 16 | 53.85 | 42.86 | 64.47 | 74.63 | -10.65 | -0.45 | 53.85 | 43.59 | 2.56 | 0.27 | 0.51 | no edge |

### Replay (history re-run through the same rules)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 150 | 0 | 30 | 60.00 | 52.00 | 67.50 | 71.52 | -5.26 | 0.00 | 60.00 | 38.00 | 2.00 | 0.36 |  | control |
| control_random_hiatr | 150 | 0 | 30 | 62.67 | 54.70 | 70.00 | 73.62 | -5.40 | 0.00 | 62.67 | 37.33 | 0.00 | 0.10 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_hot | 149 | 0 | 30 | 66.44 | 58.53 | 73.53 | 73.61 | -3.52 | 1.73 | 65.77 | 33.56 | 0.67 | 0.34 | 0.28 | no edge |
| dot_fire_after_hot | 150 | 0 | 30 | 61.33 | 53.35 | 68.75 | 73.60 | -6.04 | -0.79 | 61.33 | 38.67 | 0.00 | 0.31 | 0.60 | no edge |
| dot_compressing_black | 150 | 0 | 30 | 58.67 | 50.67 | 66.23 | 73.18 | -7.04 | -1.78 | 58.67 | 41.33 | 0.00 | 0.39 | 0.78 | no edge |
| dot_fire_after_black | 29 | 0 | 22 | 55.17 | 37.55 | 71.59 | 75.01 | -10.32 | -5.07 | 55.17 | 44.83 | 0.00 | 0.47 | 0.88 | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 131 | 0 | 30 | 65.65 | 57.18 | 73.23 | 74.74 | -4.68 | 0.72 | 65.65 | 34.35 | 0.00 | 0.13 | 0.60 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 150 | 0 | 30 | 69.33 | 61.55 | 76.15 | 75.11 | -3.01 | 2.24 | 69.33 | 30.00 | 0.67 | 0.37 | 0.28 | no edge |
| mom_run_1 | 143 | 0 | 30 | 59.44 | 51.25 | 67.14 | 74.13 | -7.38 | -2.13 | 59.44 | 40.56 | 0.00 | 0.43 | 0.79 | no edge |
| mom_run_2 | 149 | 0 | 30 | 57.05 | 49.02 | 64.72 | 74.40 | -8.81 | -3.56 | 57.05 | 42.28 | 0.67 | 0.39 | 0.88 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 109 | 0 | 28 | 70.64 | 61.51 | 78.37 | 74.25 | -1.82 | 3.43 | 70.64 | 29.36 | 0.00 | 0.21 | 0.20 | no edge |
| score_85 | 150 | 0 | 30 | 66.00 | 58.10 | 73.10 | 73.63 | -3.76 | 1.50 | 66.00 | 34.00 | 0.00 | 0.20 | 0.34 | no edge |
| score_70 | 150 | 0 | 30 | 66.00 | 58.10 | 73.10 | 74.03 | -4.02 | 1.24 | 66.00 | 34.00 | 0.00 | 0.27 | 0.35 | no edge |
| score_setup_70 | 150 | 0 | 30 | 65.33 | 57.42 | 72.48 | 74.30 | -4.53 | 0.72 | 65.33 | 34.67 | 0.00 | 0.27 | 0.41 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 150 | 0 | 30 | 71.33 | 63.63 | 77.97 | 72.18 | -0.39 | 4.86 | 71.33 | 28.67 | 0.00 | 0.28 | 0.02 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_0945-1030 | 150 | 0 | 30 | 66.00 | 58.10 | 73.10 | 74.46 | -4.29 | 0.97 | 65.33 | 34.00 | 0.67 | 0.36 | 0.41 | no edge |
| time_1030-1130 | 150 | 0 | 30 | 62.67 | 54.70 | 70.00 | 75.06 | -6.46 | -1.21 | 62.67 | 37.33 | 0.00 | 0.27 | 0.63 | no edge |
| time_1130-1300 | 150 | 0 | 30 | 54.67 | 46.68 | 62.42 | 74.94 | -10.42 | -5.17 | 54.00 | 46.00 | 0.00 | 0.42 | 0.90 | no edge |
| time_1300-1500 | 149 | 0 | 30 | 55.03 | 47.02 | 62.79 | 75.75 | -11.11 | -5.85 | 55.03 | 43.62 | 1.34 | 0.75 | 0.90 | no edge |

## Profile B: 21 DTE, 7-day max (leverage 10x, theta 2.3%/day)

### Forward test, real-time Schwab data only (primary)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 69.72 | -10.61 | 0.00 | 45.00 | 55.00 | 0.00 | 0.50 |  | control |
| control_random_hiatr | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 72.01 | -12.54 | 0.00 | 45.00 | 55.00 | 0.00 | 0.16 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 20 | 0 | 4 | 70.00 | 48.10 | 85.45 | 78.54 | -5.18 | 5.44 | 70.00 | 30.00 | 0.00 | 1.11 |  | too thin |
| dot_fire_after_hot | 20 | 0 | 4 | 60.00 | 38.66 | 78.12 | 72.06 | -5.61 | 5.00 | 60.00 | 40.00 | 0.00 | 1.25 |  | too thin |
| dot_compressing_hot | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 74.51 | -15.05 | -4.44 | 45.00 | 55.00 | 0.00 | 1.10 |  | too thin |
| dot_fire_after_black | 3 | 0 | 2 | 66.67 | 20.77 | 93.85 | 87.82 | -22.58 | -11.97 | 66.67 | 33.33 | 0.00 | 0.68 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 20 | 0 | 4 | 60.00 | 38.66 | 78.12 | 75.39 | -8.13 | 4.41 | 60.00 | 40.00 | 0.00 | 0.37 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_2 | 20 | 0 | 4 | 60.00 | 38.66 | 78.12 | 74.16 | -7.13 | 3.49 | 60.00 | 40.00 | 0.00 | 1.10 |  | too thin |
| mom_run_3plus | 20 | 0 | 4 | 55.00 | 34.21 | 74.18 | 72.94 | -8.62 | 2.00 | 55.00 | 45.00 | 0.00 | 1.19 |  | too thin |
| mom_run_1 | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 72.90 | -13.38 | -2.77 | 45.00 | 55.00 | 0.00 | 0.96 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 20 | 0 | 4 | 55.00 | 34.21 | 74.18 | 71.65 | -7.64 | 2.98 | 55.00 | 45.00 | 0.00 | 0.88 |  | too thin |
| score_85 | 20 | 0 | 4 | 50.00 | 29.93 | 70.07 | 72.08 | -10.28 | 0.34 | 50.00 | 50.00 | 0.00 | 0.38 |  | too thin |
| score_92 | 18 | 0 | 4 | 50.00 | 29.03 | 70.97 | 72.58 | -10.71 | -0.09 | 50.00 | 50.00 | 0.00 | 0.34 |  | too thin |
| score_setup_70 | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 70.40 | -11.15 | -0.54 | 45.00 | 55.00 | 0.00 | 1.13 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 20 | 0 | 4 | 55.00 | 34.21 | 74.18 | 71.52 | -7.54 | 3.07 | 55.00 | 45.00 | 0.00 | 1.58 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 20 | 0 | 4 | 65.00 | 43.29 | 81.88 | 73.97 | -4.48 | 6.13 | 65.00 | 35.00 | 0.00 | 0.58 |  | too thin |
| time_1300-1500 | 20 | 0 | 4 | 65.00 | 43.29 | 81.88 | 78.16 | -7.84 | 2.78 | 65.00 | 35.00 | 0.00 | 1.34 |  | too thin |
| time_1130-1300 | 20 | 0 | 4 | 50.00 | 29.93 | 70.07 | 76.21 | -14.33 | -3.71 | 50.00 | 50.00 | 0.00 | 0.39 |  | too thin |
| time_0945-1030 | 20 | 0 | 4 | 40.00 | 21.88 | 61.34 | 72.02 | -14.88 | -4.26 | 40.00 | 60.00 | 0.00 | 1.17 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 77 | 3 | 16 | 54.55 | 43.47 | 65.19 | 70.76 | -7.21 | 0.00 | 54.55 | 45.45 | 0.00 | 0.69 |  | control |
| control_random_hiatr | 76 | 1 | 16 | 51.32 | 40.29 | 62.22 | 72.41 | -9.94 | 0.00 | 51.32 | 48.68 | 0.00 | 0.19 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 75 | 3 | 16 | 60.00 | 48.69 | 70.34 | 71.93 | -5.53 | 1.68 | 60.00 | 40.00 | 0.00 | 0.80 | 0.36 | no edge |
| dot_compressing_black | 78 | 2 | 16 | 58.97 | 47.89 | 69.22 | 74.13 | -7.62 | -0.41 | 58.97 | 41.03 | 0.00 | 0.91 | 0.47 | no edge |
| dot_fire_after_black | 17 | 1 | 11 | 58.82 | 36.01 | 78.39 | 76.75 | -10.02 | -2.81 | 58.82 | 35.29 | 5.88 | 1.50 | 0.72 | too thin |
| dot_compressing_hot | 78 | 0 | 16 | 50.00 | 39.17 | 60.83 | 73.30 | -11.16 | -3.95 | 48.72 | 50.00 | 1.28 | 1.08 | 0.73 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 69 | 0 | 16 | 52.17 | 40.59 | 63.53 | 73.78 | -10.71 | -0.77 | 52.17 | 47.83 | 0.00 | 0.26 | 0.62 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_2 | 79 | 1 | 16 | 58.23 | 47.22 | 68.47 | 72.09 | -6.45 | 0.76 | 58.23 | 41.77 | 0.00 | 0.82 | 0.36 | no edge |
| mom_run_3plus | 77 | 3 | 16 | 55.84 | 44.74 | 66.39 | 71.69 | -7.28 | -0.07 | 55.84 | 44.16 | 0.00 | 0.76 | 0.48 | no edge |
| mom_run_1 | 76 | 1 | 16 | 57.89 | 46.68 | 68.35 | 73.40 | -7.48 | -0.27 | 56.58 | 42.11 | 1.32 | 1.00 | 0.41 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 78 | 2 | 16 | 56.41 | 45.36 | 66.86 | 71.27 | -6.73 | 0.48 | 56.41 | 43.59 | 0.00 | 0.64 | 0.39 | no edge |
| score_setup_70 | 78 | 2 | 16 | 53.85 | 42.86 | 64.47 | 71.05 | -7.72 | -0.51 | 53.85 | 46.15 | 0.00 | 0.73 | 0.48 | no edge |
| score_85 | 77 | 2 | 16 | 53.25 | 42.21 | 63.97 | 71.71 | -8.48 | -1.27 | 53.25 | 46.75 | 0.00 | 0.55 | 0.55 | no edge |
| score_92 | 67 | 0 | 15 | 50.75 | 39.06 | 62.35 | 72.05 | -9.91 | -2.70 | 50.75 | 49.25 | 0.00 | 0.37 | 0.56 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 77 | 3 | 16 | 55.84 | 44.74 | 66.39 | 72.33 | -7.74 | -0.53 | 55.84 | 44.16 | 0.00 | 1.00 | 0.47 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 75 | 5 | 15 | 68.00 | 56.79 | 77.46 | 75.83 | -4.21 | 3.00 | 68.00 | 32.00 | 0.00 | 1.23 | 0.28 | no edge |
| time_1030-1130 | 80 | 0 | 16 | 58.75 | 47.80 | 68.89 | 72.75 | -6.68 | 0.53 | 58.75 | 41.25 | 0.00 | 0.42 | 0.34 | no edge |
| time_1130-1300 | 79 | 1 | 16 | 58.23 | 47.22 | 68.47 | 74.22 | -8.06 | -0.85 | 58.23 | 40.51 | 1.27 | 0.89 | 0.48 | no edge |
| time_0945-1030 | 78 | 0 | 16 | 46.15 | 35.53 | 57.14 | 73.36 | -13.28 | -6.07 | 46.15 | 53.85 | 0.00 | 0.65 | 0.80 | no edge |

### Replay (history re-run through the same rules)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 150 | 0 | 30 | 61.33 | 53.35 | 68.75 | 71.52 | -4.65 | 0.00 | 61.33 | 38.67 | 0.00 | 1.03 |  | control |
| control_random_hiatr | 150 | 0 | 30 | 57.33 | 49.33 | 64.97 | 73.10 | -7.62 | 0.00 | 57.33 | 42.67 | 0.00 | 0.31 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_hot | 149 | 0 | 30 | 61.74 | 53.74 | 69.16 | 73.33 | -5.65 | -1.00 | 61.74 | 38.26 | 0.00 | 1.00 | 0.64 | no edge |
| dot_compressing_black | 150 | 0 | 30 | 60.00 | 52.00 | 67.50 | 73.07 | -6.31 | -1.66 | 60.00 | 40.00 | 0.00 | 0.90 | 0.73 | no edge |
| dot_fire_after_hot | 150 | 0 | 30 | 60.00 | 52.00 | 67.50 | 73.73 | -6.79 | -2.14 | 60.00 | 40.00 | 0.00 | 0.91 | 0.73 | no edge |
| dot_fire_after_black | 29 | 0 | 22 | 55.17 | 37.55 | 71.59 | 75.01 | -10.32 | -5.67 | 55.17 | 44.83 | 0.00 | 1.12 | 0.91 | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 131 | 0 | 30 | 62.60 | 54.06 | 70.41 | 73.18 | -5.13 | 2.49 | 62.60 | 37.40 | 0.00 | 0.32 | 0.44 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 150 | 0 | 30 | 66.00 | 58.10 | 73.10 | 74.44 | -4.29 | 0.36 | 66.00 | 33.33 | 0.67 | 0.91 | 0.48 | no edge |
| mom_run_1 | 143 | 0 | 30 | 60.14 | 51.95 | 67.80 | 74.07 | -6.98 | -2.33 | 60.14 | 39.86 | 0.00 | 1.23 | 0.72 | no edge |
| mom_run_2 | 149 | 0 | 30 | 55.03 | 47.02 | 62.79 | 73.35 | -8.94 | -4.28 | 55.03 | 44.97 | 0.00 | 1.26 | 0.91 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 109 | 0 | 28 | 70.64 | 61.51 | 78.37 | 73.94 | -1.65 | 3.00 | 70.64 | 29.36 | 0.00 | 0.54 | 0.25 | no edge |
| score_85 | 150 | 0 | 30 | 66.00 | 58.10 | 73.10 | 74.71 | -4.48 | 0.17 | 66.00 | 34.00 | 0.00 | 0.68 | 0.49 | no edge |
| score_70 | 150 | 0 | 30 | 62.00 | 54.02 | 69.38 | 74.87 | -6.66 | -2.01 | 62.00 | 38.00 | 0.00 | 0.69 | 0.72 | no edge |
| score_setup_70 | 150 | 0 | 30 | 61.33 | 53.35 | 68.75 | 74.83 | -6.97 | -2.32 | 61.33 | 38.67 | 0.00 | 0.71 | 0.75 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 150 | 0 | 30 | 65.33 | 57.42 | 72.48 | 72.93 | -3.65 | 1.00 | 65.33 | 34.67 | 0.00 | 0.93 | 0.38 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_0945-1030 | 150 | 0 | 30 | 65.33 | 57.42 | 72.48 | 77.11 | -6.69 | -2.04 | 65.33 | 34.67 | 0.00 | 0.87 | 0.69 | no edge |
| time_1030-1130 | 150 | 0 | 30 | 57.33 | 49.33 | 64.97 | 73.39 | -7.85 | -3.20 | 57.33 | 42.67 | 0.00 | 0.71 | 0.80 | no edge |
| time_1130-1300 | 150 | 0 | 30 | 57.33 | 49.33 | 64.97 | 74.49 | -8.74 | -4.09 | 57.33 | 42.67 | 0.00 | 0.99 | 0.85 | no edge |
| time_1300-1500 | 149 | 0 | 30 | 51.01 | 43.06 | 58.91 | 75.00 | -12.48 | -7.82 | 51.01 | 48.99 | 0.00 | 1.55 | 0.96 | no edge |

## Live vs recomputed (data quality)

| date | live_rows | recomputed_rows | matched | missed_live |
|---|---|---|---|---|
| 2026-12-01 | 685 | 685 | 685 | 0 |
| 2026-12-02 | 699 | 699 | 699 | 0 |
| 2026-12-03 | 582 | 582 | 582 | 0 |
| 2026-12-04 | 680 | 680 | 680 | 0 |
| 2026-12-07 | 690 | 690 | 690 | 0 |
| 2026-12-08 | 718 | 718 | 718 | 0 |
| 2026-12-09 | 696 | 696 | 696 | 0 |
| 2026-12-10 | 719 | 719 | 719 | 0 |
| 2026-12-11 | 675 | 675 | 675 | 0 |
| 2026-12-14 | 671 | 670 | 670 | 0 |
