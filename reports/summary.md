# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-12-01** | 39 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test (real time)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 45 | 0 | 9 | 53.33 | 39.08 | 67.07 | 71.60 | -8.36 | 0.00 | 53.33 | 44.44 | 2.22 | 0.34 |  | control |
| control_random_hiatr | 42 | 0 | 9 | 52.38 | 37.72 | 66.64 | 73.77 | -10.60 | 0.00 | 52.38 | 47.62 | 0.00 | 0.03 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 9 | 0 | 7 | 88.89 | 56.50 | 98.01 | 75.93 | 7.00 | 15.36 | 88.89 | 11.11 | 0.00 | 0.16 |  | too thin |
| dot_compressing_black | 43 | 2 | 9 | 67.44 | 52.52 | 79.51 | 74.59 | -3.65 | 4.71 | 67.44 | 32.56 | 0.00 | 0.36 | 0.21 | no edge |
| dot_fire_after_hot | 42 | 1 | 9 | 57.14 | 42.21 | 70.88 | 74.88 | -9.18 | -0.82 | 57.14 | 42.86 | 0.00 | 0.16 | 0.55 | no edge |
| dot_compressing_hot | 39 | 4 | 9 | 48.72 | 33.86 | 63.80 | 75.13 | -13.12 | -4.76 | 46.15 | 51.28 | 2.56 | 0.41 | 0.74 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 36 | 0 | 9 | 55.56 | 39.58 | 70.46 | 72.56 | -8.05 | 2.55 | 55.56 | 44.44 | 0.00 | 0.03 | 0.31 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_1 | 39 | 3 | 9 | 66.67 | 50.98 | 79.37 | 76.87 | -5.53 | 2.83 | 64.10 | 33.33 | 2.56 | 0.43 | 0.45 | no edge |
| mom_run_3plus | 44 | 1 | 9 | 59.09 | 44.41 | 72.31 | 74.08 | -7.52 | 0.85 | 59.09 | 40.91 | 0.00 | 0.24 | 0.46 | no edge |
| mom_run_2 | 43 | 2 | 9 | 58.14 | 43.33 | 71.62 | 74.37 | -8.24 | 0.13 | 58.14 | 41.86 | 0.00 | 0.28 | 0.47 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 43 | 1 | 9 | 51.16 | 36.75 | 65.38 | 75.10 | -12.50 | -4.14 | 51.16 | 48.84 | 0.00 | 0.22 | 0.66 | no edge |
| score_70 | 44 | 1 | 9 | 47.73 | 33.75 | 62.06 | 74.50 | -13.64 | -5.28 | 47.73 | 52.27 | 0.00 | 0.21 | 0.71 | no edge |
| score_setup_70 | 44 | 1 | 9 | 47.73 | 33.75 | 62.06 | 74.54 | -13.69 | -5.33 | 47.73 | 52.27 | 0.00 | 0.23 | 0.71 | no edge |
| score_92 | 36 | 0 | 8 | 50.00 | 34.47 | 65.53 | 75.88 | -13.95 | -5.59 | 50.00 | 50.00 | 0.00 | 0.12 | 0.73 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 43 | 2 | 9 | 55.81 | 41.11 | 69.57 | 74.83 | -9.82 | -1.46 | 55.81 | 44.19 | 0.00 | 0.23 | 0.61 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 40 | 5 | 9 | 75.00 | 59.81 | 85.81 | 78.35 | -2.02 | 6.34 | 70.00 | 27.50 | 2.50 | 0.64 | 0.29 | no edge |
| time_1130-1300 | 42 | 3 | 9 | 71.43 | 56.43 | 82.83 | 76.37 | -2.72 | 5.64 | 71.43 | 28.57 | 0.00 | 0.45 | 0.15 | no edge |
| time_1030-1130 | 45 | 0 | 9 | 62.22 | 47.63 | 74.89 | 76.18 | -7.62 | 0.75 | 62.22 | 37.78 | 0.00 | 0.21 | 0.44 | no edge |
| time_0945-1030 | 42 | 1 | 9 | 54.76 | 39.95 | 68.78 | 75.51 | -11.01 | -2.65 | 54.76 | 45.24 | 0.00 | 0.16 | 0.53 | no edge |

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

### Forward test (real time)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 43 | 2 | 9 | 62.79 | 47.86 | 75.62 | 71.39 | -3.91 | 0.00 | 62.79 | 37.21 | 0.00 | 0.73 |  | control |
| control_random_hiatr | 42 | 0 | 9 | 57.14 | 42.21 | 70.88 | 73.29 | -7.86 | 0.00 | 57.14 | 42.86 | 0.00 | 0.15 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 8 | 1 | 6 | 75.00 | 40.93 | 92.85 | 80.75 | -3.88 | 0.03 | 75.00 | 25.00 | 0.00 | 0.76 |  | too thin |
| dot_compressing_hot | 37 | 6 | 8 | 62.16 | 46.10 | 75.94 | 72.74 | -5.04 | -1.13 | 62.16 | 37.84 | 0.00 | 0.74 | 0.54 | no edge |
| dot_fire_after_hot | 39 | 4 | 9 | 61.54 | 45.90 | 75.11 | 72.77 | -5.36 | -1.45 | 61.54 | 38.46 | 0.00 | 0.57 | 0.61 | no edge |
| dot_compressing_black | 40 | 5 | 8 | 57.50 | 42.19 | 71.49 | 73.36 | -7.74 | -3.83 | 57.50 | 42.50 | 0.00 | 0.63 | 0.78 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 36 | 0 | 9 | 55.56 | 39.58 | 70.46 | 74.64 | -9.78 | -1.92 | 55.56 | 44.44 | 0.00 | 0.20 | 0.70 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_1 | 37 | 5 | 8 | 75.68 | 59.88 | 86.64 | 74.12 | 0.78 | 4.69 | 75.68 | 24.32 | 0.00 | 0.77 | 0.17 | beats control, could be luck |
| mom_run_2 | 42 | 3 | 9 | 69.05 | 53.97 | 80.93 | 72.07 | -1.41 | 2.50 | 69.05 | 30.95 | 0.00 | 0.59 | 0.34 | no edge |
| mom_run_3plus | 41 | 4 | 9 | 56.10 | 41.04 | 70.11 | 71.42 | -6.97 | -3.06 | 56.10 | 43.90 | 0.00 | 0.52 | 0.59 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 41 | 4 | 9 | 58.54 | 43.37 | 72.24 | 71.45 | -5.88 | -1.97 | 58.54 | 41.46 | 0.00 | 0.53 | 0.61 | no edge |
| score_setup_70 | 41 | 4 | 9 | 58.54 | 43.37 | 72.24 | 71.73 | -6.06 | -2.16 | 58.54 | 41.46 | 0.00 | 0.56 | 0.62 | no edge |
| score_85 | 40 | 4 | 9 | 52.50 | 37.50 | 67.06 | 71.53 | -8.69 | -4.78 | 52.50 | 47.50 | 0.00 | 0.55 | 0.75 | no edge |
| score_92 | 34 | 2 | 8 | 52.94 | 36.74 | 68.55 | 72.71 | -9.42 | -5.51 | 52.94 | 47.06 | 0.00 | 0.40 | 0.68 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 42 | 3 | 9 | 59.52 | 44.49 | 72.96 | 74.07 | -7.29 | -3.39 | 59.52 | 40.48 | 0.00 | 0.70 | 0.72 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 39 | 6 | 8 | 76.92 | 61.66 | 87.35 | 75.94 | 0.53 | 4.44 | 76.92 | 23.08 | 0.00 | 1.07 | 0.20 | beats control, could be luck |
| time_1030-1130 | 42 | 3 | 9 | 61.90 | 46.81 | 75.00 | 72.22 | -4.83 | -0.92 | 61.90 | 38.10 | 0.00 | 0.32 | 0.49 | no edge |
| time_1130-1300 | 40 | 5 | 9 | 65.00 | 49.51 | 77.87 | 74.96 | -5.17 | -1.26 | 65.00 | 35.00 | 0.00 | 0.82 | 0.49 | no edge |
| time_0945-1030 | 40 | 3 | 9 | 47.50 | 32.94 | 62.50 | 72.05 | -11.42 | -7.51 | 47.50 | 52.50 | 0.00 | 0.41 | 0.70 | no edge |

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
| 2026-11-17 | 669 | 669 | 669 | 0 |
| 2026-11-18 | 686 | 686 | 686 | 0 |
| 2026-11-19 | 679 | 679 | 679 | 0 |
| 2026-11-20 | 656 | 656 | 656 | 0 |
| 2026-11-23 | 266 | 265 | 265 | 0 |
| 2026-11-24 | 650 | 650 | 650 | 0 |
| 2026-11-25 | 662 | 661 | 661 | 0 |
| 2026-11-27 | 639 | 639 | 639 | 0 |
| 2026-11-30 | 679 | 679 | 679 | 0 |
| 2026-12-01 | 685 | 685 | 685 | 0 |
