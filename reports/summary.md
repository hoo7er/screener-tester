# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-12-31** | 61 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test, real-time Schwab data only (primary)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random_hiatr | 35 | 0 | 7 | 74.29 | 57.93 | 85.84 | 75.14 | -0.45 | 0.00 | 74.29 | 25.71 | 0.00 | 0.10 |  | control |
| control_random | 35 | 0 | 7 | 60.00 | 43.57 | 74.45 | 72.70 | -6.05 | 0.00 | 60.00 | 40.00 | 0.00 | 0.25 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 33 | 0 | 7 | 75.76 | 58.98 | 87.17 | 70.84 | 2.19 | 8.24 | 75.76 | 24.24 | 0.00 | 0.27 |  | too thin |
| dot_fire_after_hot | 35 | 0 | 7 | 65.71 | 49.15 | 79.17 | 71.61 | -2.70 | 3.35 | 65.71 | 31.43 | 2.86 | 0.26 |  | too thin |
| dot_fire_after_black | 8 | 0 | 4 | 50.00 | 21.52 | 78.48 | 73.35 | -11.39 | -5.35 | 50.00 | 50.00 | 0.00 | 0.30 |  | too thin |
| dot_compressing_hot | 35 | 0 | 7 | 51.43 | 35.57 | 67.01 | 75.89 | -13.19 | -7.14 | 51.43 | 48.57 | 0.00 | 0.33 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 34 | 0 | 7 | 70.59 | 53.83 | 83.17 | 73.48 | -1.42 | -0.97 | 70.59 | 29.41 | 0.00 | 0.08 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_2 | 35 | 0 | 7 | 57.14 | 40.86 | 72.02 | 70.51 | -5.89 | 0.15 | 57.14 | 42.86 | 0.00 | 0.29 |  | too thin |
| mom_run_3plus | 35 | 0 | 7 | 57.14 | 40.86 | 72.02 | 72.72 | -7.42 | -1.37 | 57.14 | 40.00 | 2.86 | 0.34 |  | too thin |
| mom_run_1 | 35 | 0 | 7 | 51.43 | 35.57 | 67.01 | 74.30 | -11.57 | -5.53 | 51.43 | 48.57 | 0.00 | 0.34 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 31 | 0 | 7 | 61.29 | 43.82 | 76.27 | 72.66 | -5.41 | 0.64 | 61.29 | 38.71 | 0.00 | 0.21 |  | too thin |
| score_85 | 35 | 0 | 7 | 62.86 | 46.34 | 76.83 | 75.74 | -6.90 | -0.86 | 62.86 | 37.14 | 0.00 | 0.18 |  | too thin |
| score_70 | 35 | 0 | 7 | 51.43 | 35.57 | 67.01 | 73.24 | -10.60 | -4.55 | 51.43 | 48.57 | 0.00 | 0.20 |  | too thin |
| score_setup_70 | 35 | 0 | 7 | 48.57 | 32.99 | 64.43 | 73.21 | -11.95 | -5.91 | 48.57 | 48.57 | 2.86 | 0.26 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 35 | 0 | 7 | 54.29 | 38.19 | 69.53 | 71.80 | -8.07 | -2.03 | 54.29 | 42.86 | 2.86 | 0.24 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 35 | 0 | 7 | 71.43 | 54.94 | 83.67 | 75.07 | -1.90 | 4.14 | 65.71 | 31.43 | 2.86 | 0.59 |  | too thin |
| time_1030-1130 | 35 | 0 | 7 | 65.71 | 49.15 | 79.17 | 71.97 | -2.90 | 3.15 | 65.71 | 34.29 | 0.00 | 0.20 |  | too thin |
| time_0945-1030 | 35 | 0 | 7 | 62.86 | 46.34 | 76.83 | 70.59 | -3.42 | 2.63 | 62.86 | 31.43 | 5.71 | 0.35 |  | too thin |
| time_1130-1300 | 35 | 0 | 7 | 57.14 | 40.86 | 72.02 | 70.13 | -5.65 | 0.39 | 57.14 | 42.86 | 0.00 | 0.22 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random_hiatr | 145 | 0 | 31 | 62.07 | 53.96 | 69.56 | 74.60 | -6.41 | 0.00 | 62.07 | 37.93 | 0.00 | 0.24 |  | control |
| control_random | 141 | 2 | 30 | 54.61 | 46.38 | 62.60 | 72.67 | -8.59 | 0.00 | 54.61 | 43.26 | 2.13 | 0.51 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 139 | 4 | 31 | 63.31 | 55.04 | 70.86 | 73.27 | -4.85 | 3.74 | 63.31 | 33.81 | 2.88 | 0.61 | 0.04 | no edge |
| dot_fire_after_hot | 135 | 5 | 31 | 59.26 | 50.83 | 67.18 | 73.36 | -6.88 | 1.71 | 59.26 | 38.52 | 2.22 | 0.43 | 0.14 | no edge |
| dot_fire_after_black | 39 | 3 | 22 | 51.28 | 36.20 | 66.14 | 73.78 | -11.16 | -2.57 | 51.28 | 48.72 | 0.00 | 0.40 | 0.59 | no edge |
| dot_compressing_hot | 138 | 1 | 30 | 48.55 | 40.36 | 56.82 | 74.67 | -12.83 | -4.24 | 46.38 | 50.00 | 3.62 | 0.62 | 0.84 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 117 | 3 | 29 | 58.12 | 49.06 | 66.66 | 74.08 | -8.01 | -1.59 | 58.12 | 41.88 | 0.00 | 0.18 | 0.56 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 145 | 2 | 31 | 54.48 | 46.37 | 62.37 | 72.54 | -8.55 | 0.04 | 54.48 | 42.76 | 2.76 | 0.52 | 0.46 | no edge |
| mom_run_2 | 138 | 2 | 30 | 52.17 | 43.89 | 60.34 | 71.20 | -8.82 | -0.23 | 51.45 | 45.65 | 2.90 | 0.52 | 0.65 | no edge |
| mom_run_1 | 130 | 2 | 28 | 54.62 | 46.05 | 62.92 | 74.09 | -9.81 | -1.22 | 52.31 | 43.08 | 4.62 | 0.64 | 0.54 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 115 | 1 | 28 | 59.13 | 49.99 | 67.68 | 73.17 | -7.00 | 1.59 | 58.26 | 40.00 | 1.74 | 0.28 | 0.21 | no edge |
| score_85 | 139 | 2 | 31 | 57.55 | 49.24 | 65.46 | 74.15 | -8.55 | 0.04 | 56.83 | 41.73 | 1.44 | 0.41 | 0.41 | no edge |
| score_70 | 145 | 2 | 31 | 52.41 | 44.33 | 60.38 | 73.97 | -10.76 | -2.17 | 52.41 | 46.90 | 0.69 | 0.40 | 0.65 | no edge |
| score_setup_70 | 145 | 2 | 31 | 51.03 | 42.98 | 59.04 | 73.95 | -11.43 | -2.85 | 51.03 | 47.59 | 1.38 | 0.42 | 0.72 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 144 | 2 | 30 | 55.56 | 47.40 | 63.42 | 73.26 | -8.60 | -0.02 | 55.56 | 40.97 | 3.47 | 0.52 | 0.47 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 136 | 3 | 29 | 69.12 | 60.92 | 76.27 | 76.22 | -3.90 | 4.69 | 66.18 | 31.62 | 2.21 | 0.72 | 0.13 | no edge |
| time_1130-1300 | 138 | 2 | 30 | 60.87 | 52.54 | 68.61 | 70.65 | -4.63 | 3.96 | 59.42 | 37.68 | 2.90 | 0.60 | 0.09 | no edge |
| time_1030-1130 | 145 | 2 | 31 | 60.69 | 52.56 | 68.27 | 72.84 | -6.12 | 2.47 | 59.31 | 37.93 | 2.76 | 0.41 | 0.19 | no edge |
| time_0945-1030 | 141 | 1 | 31 | 55.32 | 47.08 | 63.28 | 73.35 | -8.80 | -0.21 | 55.32 | 43.26 | 1.42 | 0.41 | 0.50 | no edge |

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
| score_92 | 111 | 0 | 30 | 70.27 | 61.21 | 77.98 | 74.17 | -1.96 | 3.29 | 70.27 | 29.73 | 0.00 | 0.21 | 0.16 | no edge |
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
| control_random | 35 | 0 | 7 | 60.00 | 43.57 | 74.45 | 70.50 | -4.63 | 0.00 | 60.00 | 40.00 | 0.00 | 0.45 |  | control |
| control_random_hiatr | 35 | 0 | 7 | 57.14 | 40.86 | 72.02 | 73.42 | -7.96 | 0.00 | 57.14 | 42.86 | 0.00 | 0.23 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 33 | 0 | 7 | 72.73 | 55.78 | 84.93 | 77.29 | -2.61 | 2.01 | 72.73 | 27.27 | 0.00 | 0.87 |  | too thin |
| dot_fire_after_hot | 35 | 0 | 7 | 60.00 | 43.57 | 74.45 | 71.97 | -5.55 | -0.93 | 60.00 | 40.00 | 0.00 | 0.93 |  | too thin |
| dot_fire_after_black | 8 | 0 | 4 | 62.50 | 30.57 | 86.32 | 79.44 | -10.71 | -6.09 | 62.50 | 37.50 | 0.00 | 0.68 |  | too thin |
| dot_compressing_hot | 35 | 0 | 7 | 48.57 | 32.99 | 64.43 | 75.38 | -14.16 | -9.53 | 48.57 | 51.43 | 0.00 | 1.06 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 34 | 0 | 7 | 67.65 | 50.84 | 80.87 | 74.48 | -3.48 | 4.48 | 67.65 | 32.35 | 0.00 | 0.29 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 35 | 0 | 7 | 57.14 | 40.86 | 72.02 | 72.57 | -7.31 | -2.69 | 57.14 | 42.86 | 0.00 | 0.87 |  | too thin |
| mom_run_2 | 35 | 0 | 7 | 57.14 | 40.86 | 72.02 | 75.78 | -10.01 | -5.38 | 57.14 | 42.86 | 0.00 | 0.96 |  | too thin |
| mom_run_1 | 35 | 0 | 7 | 45.71 | 30.47 | 61.81 | 75.47 | -15.77 | -11.15 | 45.71 | 54.29 | 0.00 | 1.00 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 31 | 0 | 7 | 54.84 | 37.77 | 70.84 | 72.25 | -8.16 | -3.53 | 54.84 | 45.16 | 0.00 | 0.42 |  | too thin |
| score_70 | 35 | 0 | 7 | 51.43 | 35.57 | 67.01 | 73.27 | -10.63 | -6.00 | 51.43 | 48.57 | 0.00 | 0.74 |  | too thin |
| score_setup_70 | 35 | 0 | 7 | 45.71 | 30.47 | 61.81 | 72.47 | -12.63 | -8.01 | 45.71 | 54.29 | 0.00 | 0.89 |  | too thin |
| score_85 | 35 | 0 | 7 | 45.71 | 30.47 | 61.81 | 73.87 | -14.01 | -9.38 | 45.71 | 54.29 | 0.00 | 0.44 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 35 | 0 | 7 | 54.29 | 38.19 | 69.53 | 71.52 | -7.87 | -3.24 | 54.29 | 45.71 | 0.00 | 1.15 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 35 | 0 | 7 | 65.71 | 49.15 | 79.17 | 72.72 | -3.34 | 1.29 | 65.71 | 34.29 | 0.00 | 0.61 |  | too thin |
| time_0945-1030 | 35 | 0 | 7 | 57.14 | 40.86 | 72.02 | 71.41 | -6.49 | -1.86 | 57.14 | 42.86 | 0.00 | 0.77 |  | too thin |
| time_1300-1500 | 35 | 0 | 7 | 62.86 | 46.34 | 76.83 | 76.62 | -7.65 | -3.02 | 62.86 | 37.14 | 0.00 | 1.22 |  | too thin |
| time_1130-1300 | 35 | 0 | 7 | 54.29 | 38.19 | 69.53 | 74.15 | -9.99 | -5.36 | 54.29 | 45.71 | 0.00 | 0.50 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 139 | 4 | 30 | 58.27 | 49.96 | 66.14 | 71.27 | -5.88 | 0.00 | 58.27 | 41.73 | 0.00 | 0.99 |  | control |
| control_random_hiatr | 145 | 0 | 31 | 58.62 | 50.48 | 66.31 | 72.30 | -6.42 | 0.00 | 58.62 | 41.38 | 0.00 | 0.46 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 133 | 7 | 31 | 59.40 | 50.90 | 67.37 | 71.78 | -5.70 | 0.17 | 59.40 | 40.60 | 0.00 | 0.88 | 0.30 | no edge |
| dot_compressing_black | 135 | 8 | 31 | 59.26 | 50.83 | 67.18 | 73.03 | -6.60 | -0.72 | 58.52 | 40.00 | 1.48 | 1.23 | 0.34 | no edge |
| dot_compressing_hot | 135 | 4 | 30 | 51.11 | 42.77 | 59.40 | 73.10 | -10.47 | -4.60 | 49.63 | 48.89 | 1.48 | 1.47 | 0.80 | no edge |
| dot_fire_after_black | 37 | 5 | 22 | 43.24 | 28.67 | 59.09 | 72.40 | -13.73 | -7.85 | 43.24 | 54.05 | 2.70 | 1.42 | 0.93 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 116 | 4 | 29 | 56.90 | 47.81 | 65.54 | 73.96 | -8.51 | -2.10 | 56.90 | 43.10 | 0.00 | 0.45 | 0.68 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 141 | 6 | 31 | 54.61 | 46.38 | 62.60 | 71.19 | -7.44 | -1.56 | 53.90 | 45.39 | 0.71 | 1.02 | 0.57 | no edge |
| mom_run_2 | 131 | 9 | 30 | 57.25 | 48.69 | 65.40 | 72.82 | -7.44 | -1.57 | 57.25 | 42.75 | 0.00 | 1.09 | 0.49 | no edge |
| mom_run_1 | 124 | 8 | 28 | 56.45 | 47.66 | 64.85 | 73.96 | -8.68 | -2.80 | 55.65 | 43.55 | 0.81 | 1.18 | 0.63 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 111 | 5 | 28 | 56.76 | 47.47 | 65.59 | 72.87 | -7.72 | -1.84 | 56.76 | 43.24 | 0.00 | 0.64 | 0.41 | no edge |
| score_70 | 144 | 3 | 31 | 54.17 | 46.03 | 62.09 | 71.76 | -8.10 | -2.22 | 54.17 | 45.83 | 0.00 | 0.89 | 0.63 | no edge |
| score_85 | 136 | 5 | 31 | 53.68 | 45.31 | 61.84 | 72.24 | -8.70 | -2.82 | 53.68 | 46.32 | 0.00 | 0.74 | 0.66 | no edge |
| score_setup_70 | 144 | 3 | 31 | 52.08 | 43.98 | 60.08 | 71.70 | -9.01 | -3.13 | 52.08 | 47.92 | 0.00 | 0.98 | 0.72 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 139 | 7 | 30 | 57.55 | 49.24 | 65.46 | 71.96 | -6.68 | -0.80 | 57.55 | 42.45 | 0.00 | 1.15 | 0.48 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 132 | 7 | 28 | 66.67 | 58.25 | 74.14 | 74.91 | -4.27 | 1.60 | 66.67 | 33.33 | 0.00 | 1.29 | 0.25 | no edge |
| time_1030-1130 | 139 | 8 | 31 | 62.59 | 54.31 | 70.19 | 72.39 | -4.61 | 1.27 | 62.59 | 37.41 | 0.00 | 0.67 | 0.12 | no edge |
| time_1130-1300 | 134 | 6 | 30 | 59.70 | 51.24 | 67.62 | 73.56 | -6.81 | -0.93 | 59.70 | 39.55 | 0.75 | 1.23 | 0.47 | no edge |
| time_0945-1030 | 138 | 4 | 31 | 50.72 | 42.48 | 58.93 | 72.26 | -10.09 | -4.21 | 50.72 | 49.28 | 0.00 | 0.99 | 0.79 | no edge |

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
| score_92 | 111 | 0 | 30 | 70.27 | 61.21 | 77.98 | 73.82 | -1.77 | 2.89 | 70.27 | 29.73 | 0.00 | 0.53 | 0.21 | no edge |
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
| 2026-12-17 | 643 | 643 | 643 | 0 |
| 2026-12-18 | 657 | 657 | 657 | 0 |
| 2026-12-21 | 685 | 683 | 683 | 0 |
| 2026-12-22 | 573 | 573 | 573 | 0 |
| 2026-12-23 | 751 | 751 | 751 | 0 |
| 2026-12-24 | 683 | 683 | 683 | 0 |
| 2026-12-28 | 701 | 701 | 701 | 0 |
| 2026-12-29 | 717 | 717 | 717 | 0 |
| 2026-12-30 | 697 | 697 | 697 | 0 |
| 2026-12-31 | 668 | 668 | 668 | 0 |
