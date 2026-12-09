# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-12-09** | 44 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test, real-time Schwab data only (primary)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random_hiatr | 15 | 0 | 3 | 60.00 | 35.75 | 80.18 | 72.21 | -5.71 | 0.00 | 60.00 | 40.00 | 0.00 | 0.10 |  | control |
| control_random | 13 | 2 | 3 | 53.85 | 29.14 | 76.79 | 72.67 | -8.95 | 0.00 | 53.85 | 46.15 | 0.00 | 0.35 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 15 | 0 | 3 | 73.33 | 48.05 | 89.10 | 70.80 | 1.13 | 10.08 | 73.33 | 26.67 | 0.00 | 0.31 |  | too thin |
| dot_fire_after_hot | 14 | 1 | 3 | 64.29 | 38.76 | 83.66 | 71.41 | -3.24 | 5.71 | 64.29 | 35.71 | 0.00 | 0.29 |  | too thin |
| dot_compressing_hot | 13 | 2 | 3 | 53.85 | 29.14 | 76.79 | 74.67 | -10.69 | -1.74 | 53.85 | 46.15 | 0.00 | 0.35 |  | too thin |
| dot_fire_after_black | 3 | 0 | 2 | 33.33 | 6.15 | 79.23 | 68.99 | -14.94 | -5.99 | 33.33 | 66.67 | 0.00 | 0.10 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 15 | 0 | 3 | 53.33 | 30.12 | 75.19 | 72.03 | -8.69 | -2.97 | 53.33 | 46.67 | 0.00 | 0.13 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 14 | 1 | 3 | 78.57 | 52.41 | 92.43 | 71.72 | 3.15 | 12.10 | 78.57 | 21.43 | 0.00 | 0.48 |  | too thin |
| mom_run_2 | 13 | 2 | 3 | 46.15 | 23.21 | 70.86 | 70.85 | -11.02 | -2.06 | 46.15 | 53.85 | 0.00 | 0.35 |  | too thin |
| mom_run_1 | 13 | 2 | 3 | 46.15 | 23.21 | 70.86 | 72.58 | -12.53 | -3.58 | 46.15 | 53.85 | 0.00 | 0.29 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 15 | 0 | 3 | 80.00 | 54.81 | 92.95 | 71.84 | 3.77 | 12.72 | 80.00 | 20.00 | 0.00 | 0.19 |  | too thin |
| score_92 | 12 | 1 | 3 | 75.00 | 46.77 | 91.11 | 73.81 | 0.59 | 9.54 | 75.00 | 25.00 | 0.00 | 0.20 |  | too thin |
| score_70 | 15 | 0 | 3 | 66.67 | 41.71 | 84.82 | 68.93 | -0.95 | 8.00 | 66.67 | 33.33 | 0.00 | 0.26 |  | too thin |
| score_setup_70 | 14 | 1 | 3 | 64.29 | 38.76 | 83.66 | 70.92 | -2.96 | 5.99 | 64.29 | 35.71 | 0.00 | 0.28 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 14 | 1 | 3 | 71.43 | 45.35 | 88.28 | 68.86 | 1.07 | 10.02 | 71.43 | 28.57 | 0.00 | 0.28 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 10 | 5 | 3 | 60.00 | 31.27 | 83.18 | 70.99 | -4.92 | 4.03 | 60.00 | 40.00 | 0.00 | 0.57 |  | too thin |
| time_1030-1130 | 14 | 1 | 3 | 57.14 | 32.59 | 78.62 | 70.27 | -5.74 | 3.21 | 57.14 | 42.86 | 0.00 | 0.12 |  | too thin |
| time_0945-1030 | 14 | 1 | 3 | 42.86 | 21.38 | 67.41 | 68.74 | -10.76 | -1.81 | 42.86 | 50.00 | 7.14 | 0.56 |  | too thin |
| time_1130-1300 | 15 | 0 | 3 | 40.00 | 19.82 | 64.25 | 70.19 | -13.16 | -4.21 | 40.00 | 60.00 | 0.00 | 0.14 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 68 | 2 | 14 | 54.41 | 42.66 | 65.70 | 72.14 | -8.27 | 0.00 | 54.41 | 44.12 | 1.47 | 0.35 |  | control |
| control_random_hiatr | 67 | 0 | 14 | 55.22 | 43.36 | 66.52 | 74.05 | -9.43 | 0.00 | 55.22 | 44.78 | 0.00 | 0.07 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 16 | 0 | 10 | 68.75 | 44.40 | 85.84 | 71.21 | -1.11 | 7.16 | 68.75 | 31.25 | 0.00 | 0.19 | 0.10 | too thin |
| dot_compressing_black | 70 | 0 | 14 | 64.29 | 52.59 | 74.50 | 73.69 | -4.65 | 3.62 | 64.29 | 34.29 | 1.43 | 0.44 | 0.18 | no edge |
| dot_fire_after_hot | 67 | 1 | 14 | 61.19 | 49.22 | 71.95 | 74.62 | -6.88 | 1.39 | 61.19 | 38.81 | 0.00 | 0.24 | 0.29 | no edge |
| dot_compressing_hot | 66 | 2 | 14 | 48.48 | 36.85 | 60.29 | 75.33 | -13.31 | -5.03 | 45.45 | 51.52 | 3.03 | 0.49 | 0.77 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 59 | 0 | 14 | 52.54 | 40.04 | 64.73 | 73.13 | -9.96 | -0.54 | 52.54 | 47.46 | 0.00 | 0.07 | 0.51 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 69 | 1 | 14 | 65.22 | 53.45 | 75.38 | 74.33 | -4.61 | 3.66 | 65.22 | 34.78 | 0.00 | 0.32 | 0.22 | no edge |
| mom_run_1 | 65 | 2 | 14 | 60.00 | 47.86 | 71.03 | 75.89 | -8.19 | 0.09 | 56.92 | 40.00 | 3.08 | 0.45 | 0.49 | no edge |
| mom_run_2 | 68 | 2 | 14 | 51.47 | 39.83 | 62.95 | 73.06 | -10.42 | -2.15 | 51.47 | 48.53 | 0.00 | 0.32 | 0.67 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 69 | 0 | 14 | 60.87 | 49.07 | 71.52 | 75.07 | -7.40 | 0.87 | 60.87 | 39.13 | 0.00 | 0.24 | 0.42 | no edge |
| score_70 | 70 | 0 | 14 | 55.71 | 44.08 | 66.75 | 74.07 | -9.21 | -0.93 | 55.71 | 44.29 | 0.00 | 0.24 | 0.53 | no edge |
| score_setup_70 | 69 | 1 | 14 | 55.07 | 43.38 | 66.23 | 74.35 | -9.77 | -1.50 | 55.07 | 44.93 | 0.00 | 0.27 | 0.56 | no edge |
| score_92 | 57 | 1 | 13 | 54.39 | 41.59 | 66.63 | 75.61 | -11.31 | -3.04 | 54.39 | 45.61 | 0.00 | 0.14 | 0.64 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 69 | 1 | 14 | 59.42 | 47.64 | 70.21 | 74.17 | -7.42 | 0.85 | 59.42 | 40.58 | 0.00 | 0.28 | 0.39 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 65 | 5 | 14 | 69.23 | 57.20 | 79.11 | 76.03 | -3.71 | 4.56 | 66.15 | 32.31 | 1.54 | 0.69 | 0.10 | no edge |
| time_1130-1300 | 70 | 0 | 14 | 58.57 | 46.88 | 69.37 | 73.70 | -7.48 | 0.79 | 58.57 | 40.00 | 1.43 | 0.44 | 0.41 | no edge |
| time_1030-1130 | 69 | 1 | 14 | 59.42 | 47.64 | 70.21 | 75.01 | -8.11 | 0.16 | 59.42 | 40.58 | 0.00 | 0.19 | 0.47 | no edge |
| time_0945-1030 | 67 | 1 | 14 | 52.24 | 40.48 | 63.75 | 74.57 | -11.41 | -3.14 | 52.24 | 46.27 | 1.49 | 0.28 | 0.64 | no edge |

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
| control_random | 12 | 3 | 3 | 50.00 | 25.38 | 74.62 | 69.94 | -8.62 | 0.00 | 50.00 | 50.00 | 0.00 | 0.47 |  | control |
| control_random_hiatr | 14 | 1 | 3 | 42.86 | 21.38 | 67.41 | 71.96 | -13.50 | 0.00 | 42.86 | 57.14 | 0.00 | 0.15 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 11 | 4 | 3 | 90.91 | 62.26 | 98.38 | 89.32 | 1.93 | 10.56 | 90.91 | 9.09 | 0.00 | 0.90 |  | too thin |
| dot_compressing_hot | 11 | 4 | 3 | 54.55 | 28.01 | 78.73 | 73.18 | -9.03 | -0.41 | 54.55 | 45.45 | 0.00 | 0.78 |  | too thin |
| dot_fire_after_hot | 11 | 4 | 3 | 54.55 | 28.01 | 78.73 | 73.30 | -9.13 | -0.50 | 54.55 | 45.45 | 0.00 | 0.90 |  | too thin |
| dot_fire_after_black | 2 | 1 | 2 | 50.00 | 9.45 | 90.55 | 87.82 | -40.37 | -31.74 | 50.00 | 50.00 | 0.00 | 0.55 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 15 | 0 | 3 | 46.67 | 24.81 | 69.88 | 75.39 | -15.17 | -1.68 | 46.67 | 53.33 | 0.00 | 0.41 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 11 | 4 | 3 | 81.82 | 52.30 | 94.86 | 77.89 | 2.31 | 10.93 | 81.82 | 18.18 | 0.00 | 1.18 |  | too thin |
| mom_run_2 | 11 | 4 | 3 | 63.64 | 35.38 | 84.83 | 71.60 | -3.65 | 4.98 | 63.64 | 36.36 | 0.00 | 0.43 |  | too thin |
| mom_run_1 | 10 | 5 | 3 | 60.00 | 31.27 | 83.18 | 76.62 | -9.24 | -0.61 | 60.00 | 40.00 | 0.00 | 0.46 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 11 | 4 | 3 | 81.82 | 52.30 | 94.86 | 75.01 | 3.54 | 12.17 | 81.82 | 18.18 | 0.00 | 0.98 |  | too thin |
| score_85 | 13 | 2 | 3 | 76.92 | 49.74 | 91.82 | 75.14 | 0.93 | 9.56 | 76.92 | 23.08 | 0.00 | 0.38 |  | too thin |
| score_setup_70 | 10 | 5 | 3 | 70.00 | 39.68 | 89.22 | 69.54 | 0.19 | 8.82 | 70.00 | 30.00 | 0.00 | 0.99 |  | too thin |
| score_92 | 12 | 1 | 3 | 58.33 | 31.95 | 80.67 | 73.33 | -7.31 | 1.31 | 58.33 | 41.67 | 0.00 | 0.32 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 9 | 6 | 3 | 77.78 | 45.26 | 93.68 | 75.01 | 1.44 | 10.07 | 77.78 | 22.22 | 0.00 | 1.08 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_0945-1030 | 12 | 3 | 3 | 58.33 | 31.95 | 80.67 | 70.06 | -5.09 | 3.53 | 58.33 | 41.67 | 0.00 | 1.26 |  | too thin |
| time_1030-1130 | 14 | 1 | 3 | 57.14 | 32.59 | 78.62 | 73.98 | -8.41 | 0.22 | 57.14 | 42.86 | 0.00 | 0.37 |  | too thin |
| time_1300-1500 | 8 | 7 | 3 | 62.50 | 30.57 | 86.32 | 81.30 | -13.06 | -4.44 | 62.50 | 37.50 | 0.00 | 1.15 |  | too thin |
| time_1130-1300 | 13 | 2 | 3 | 38.46 | 17.71 | 64.48 | 76.87 | -21.59 | -12.96 | 38.46 | 61.54 | 0.00 | 0.37 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 66 | 4 | 14 | 59.09 | 47.05 | 70.13 | 71.11 | -5.41 | 0.00 | 59.09 | 40.91 | 0.00 | 0.69 |  | control |
| control_random_hiatr | 66 | 1 | 14 | 54.55 | 42.61 | 65.98 | 72.62 | -8.58 | 0.00 | 54.55 | 45.45 | 0.00 | 0.20 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 64 | 4 | 14 | 60.94 | 48.69 | 71.94 | 72.23 | -5.29 | 0.12 | 60.94 | 39.06 | 0.00 | 0.70 | 0.49 | no edge |
| dot_compressing_black | 63 | 7 | 14 | 63.49 | 51.15 | 74.28 | 74.99 | -5.98 | -0.57 | 63.49 | 36.51 | 0.00 | 0.72 | 0.43 | no edge |
| dot_compressing_hot | 62 | 6 | 14 | 54.84 | 42.53 | 66.58 | 72.93 | -8.68 | -3.28 | 54.84 | 45.16 | 0.00 | 0.88 | 0.70 | no edge |
| dot_fire_after_black | 14 | 2 | 10 | 64.29 | 38.76 | 83.66 | 80.04 | -10.27 | -4.86 | 64.29 | 35.71 | 0.00 | 1.09 | 0.71 | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 59 | 0 | 14 | 50.85 | 38.43 | 63.16 | 74.21 | -11.78 | -3.20 | 50.85 | 49.15 | 0.00 | 0.28 | 0.83 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_2 | 66 | 4 | 14 | 62.12 | 50.06 | 72.85 | 71.46 | -4.26 | 1.15 | 62.12 | 37.88 | 0.00 | 0.72 | 0.38 | no edge |
| mom_run_3plus | 66 | 4 | 14 | 62.12 | 50.06 | 72.85 | 72.06 | -4.62 | 0.79 | 62.12 | 37.88 | 0.00 | 0.72 | 0.34 | no edge |
| mom_run_1 | 60 | 7 | 14 | 65.00 | 52.36 | 75.83 | 74.50 | -4.84 | 0.57 | 65.00 | 35.00 | 0.00 | 0.81 | 0.56 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 66 | 4 | 14 | 62.12 | 50.06 | 72.85 | 71.48 | -4.27 | 1.14 | 62.12 | 37.88 | 0.00 | 0.65 | 0.31 | no edge |
| score_setup_70 | 65 | 5 | 14 | 60.00 | 47.86 | 71.03 | 71.14 | -5.02 | 0.39 | 60.00 | 40.00 | 0.00 | 0.68 | 0.34 | no edge |
| score_85 | 67 | 2 | 14 | 59.70 | 47.74 | 70.61 | 72.03 | -5.73 | -0.32 | 59.70 | 40.30 | 0.00 | 0.58 | 0.45 | no edge |
| score_92 | 57 | 1 | 13 | 52.63 | 39.92 | 65.01 | 72.29 | -9.22 | -3.81 | 52.63 | 47.37 | 0.00 | 0.40 | 0.71 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 63 | 7 | 14 | 60.32 | 47.98 | 71.47 | 73.05 | -6.14 | -0.73 | 60.32 | 39.68 | 0.00 | 0.83 | 0.42 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 63 | 7 | 14 | 68.25 | 56.00 | 78.41 | 75.99 | -4.19 | 1.22 | 68.25 | 31.75 | 0.00 | 1.19 | 0.26 | no edge |
| time_1030-1130 | 69 | 1 | 14 | 59.42 | 47.64 | 70.21 | 73.13 | -6.63 | -1.23 | 59.42 | 40.58 | 0.00 | 0.39 | 0.60 | no edge |
| time_1130-1300 | 68 | 2 | 14 | 55.88 | 44.08 | 67.05 | 74.42 | -9.42 | -4.01 | 55.88 | 42.65 | 1.47 | 0.99 | 0.69 | no edge |
| time_0945-1030 | 65 | 3 | 14 | 50.77 | 38.92 | 62.54 | 73.59 | -11.23 | -5.82 | 50.77 | 49.23 | 0.00 | 0.65 | 0.79 | no edge |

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
| 2026-11-25 | 662 | 661 | 661 | 0 |
| 2026-11-27 | 639 | 639 | 639 | 0 |
| 2026-11-30 | 679 | 679 | 679 | 0 |
| 2026-12-01 | 685 | 685 | 685 | 0 |
| 2026-12-02 | 699 | 699 | 699 | 0 |
| 2026-12-03 | 582 | 582 | 582 | 0 |
| 2026-12-04 | 680 | 680 | 680 | 0 |
| 2026-12-07 | 690 | 690 | 690 | 0 |
| 2026-12-08 | 718 | 718 | 718 | 0 |
| 2026-12-09 | 696 | 696 | 696 | 0 |
