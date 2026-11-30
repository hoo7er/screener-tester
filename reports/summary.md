# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-11-30** | 38 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test (real time)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 39 | 1 | 8 | 46.15 | 31.57 | 61.43 | 71.60 | -11.65 | 0.00 | 46.15 | 51.28 | 2.56 | 0.36 |  | control |
| control_random_hiatr | 37 | 0 | 8 | 45.95 | 31.04 | 61.62 | 73.77 | -13.79 | 0.00 | 45.95 | 54.05 | 0.00 | 0.03 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 8 | 0 | 6 | 87.50 | 52.91 | 97.76 | 75.93 | 6.25 | 17.90 | 87.50 | 12.50 | 0.00 | 0.17 |  | too thin |
| dot_compressing_black | 38 | 2 | 8 | 65.79 | 49.89 | 78.79 | 74.92 | -4.74 | 6.91 | 65.79 | 34.21 | 0.00 | 0.19 | 0.15 | no edge |
| dot_fire_after_hot | 37 | 1 | 8 | 59.46 | 43.49 | 73.65 | 75.38 | -8.41 | 3.24 | 59.46 | 40.54 | 0.00 | 0.15 | 0.26 | no edge |
| dot_compressing_hot | 36 | 2 | 8 | 47.22 | 31.99 | 62.99 | 75.35 | -14.01 | -2.36 | 44.44 | 52.78 | 2.78 | 0.39 | 0.57 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 31 | 0 | 8 | 54.84 | 37.77 | 70.84 | 72.55 | -8.39 | 5.40 | 54.84 | 45.16 | 0.00 | 0.03 | 0.15 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_1 | 37 | 1 | 8 | 67.57 | 51.46 | 80.37 | 77.19 | -5.28 | 6.37 | 64.86 | 32.43 | 2.70 | 0.43 | 0.17 | no edge |
| mom_run_3plus | 39 | 1 | 8 | 58.97 | 43.42 | 72.92 | 74.37 | -7.81 | 3.84 | 58.97 | 41.03 | 0.00 | 0.24 | 0.32 | no edge |
| mom_run_2 | 38 | 2 | 8 | 55.26 | 39.71 | 69.85 | 74.44 | -9.76 | 1.89 | 55.26 | 44.74 | 0.00 | 0.25 | 0.40 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 39 | 1 | 8 | 48.72 | 33.86 | 63.80 | 74.83 | -13.48 | -1.83 | 48.72 | 51.28 | 0.00 | 0.21 | 0.55 | no edge |
| score_setup_70 | 39 | 1 | 8 | 48.72 | 33.86 | 63.80 | 74.88 | -13.54 | -1.89 | 48.72 | 51.28 | 0.00 | 0.23 | 0.55 | no edge |
| score_85 | 38 | 1 | 8 | 47.37 | 32.48 | 62.74 | 75.19 | -14.58 | -2.93 | 47.37 | 52.63 | 0.00 | 0.21 | 0.61 | no edge |
| score_92 | 31 | 0 | 7 | 48.39 | 31.97 | 65.16 | 76.40 | -15.43 | -3.78 | 48.39 | 51.61 | 0.00 | 0.13 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 39 | 1 | 8 | 58.97 | 43.42 | 72.92 | 75.29 | -8.59 | 3.06 | 58.97 | 41.03 | 0.00 | 0.22 | 0.30 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 37 | 3 | 8 | 75.68 | 59.88 | 86.64 | 79.06 | -2.12 | 9.53 | 70.27 | 27.03 | 2.70 | 0.64 | 0.08 | no edge |
| time_1130-1300 | 36 | 4 | 8 | 66.67 | 50.33 | 79.79 | 76.37 | -5.34 | 6.31 | 66.67 | 33.33 | 0.00 | 0.45 | 0.15 | no edge |
| time_1030-1130 | 39 | 1 | 8 | 58.97 | 43.42 | 72.92 | 76.56 | -9.75 | 1.90 | 58.97 | 41.03 | 0.00 | 0.20 | 0.38 | no edge |
| time_0945-1030 | 38 | 0 | 8 | 50.00 | 34.85 | 65.15 | 75.51 | -13.54 | -1.89 | 50.00 | 50.00 | 0.00 | 0.17 | 0.53 | no edge |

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
| control_random | 35 | 5 | 8 | 57.14 | 40.86 | 72.02 | 71.54 | -6.57 | 0.00 | 57.14 | 42.86 | 0.00 | 0.41 |  | control |
| control_random_hiatr | 37 | 0 | 8 | 51.35 | 35.89 | 66.55 | 73.29 | -10.68 | 0.00 | 51.35 | 48.65 | 0.00 | 0.17 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 36 | 2 | 8 | 61.11 | 44.86 | 75.22 | 73.04 | -5.75 | 0.82 | 61.11 | 38.89 | 0.00 | 0.58 | 0.54 | no edge |
| dot_fire_after_black | 7 | 1 | 6 | 71.43 | 35.89 | 91.78 | 80.75 | -6.29 | 0.28 | 71.43 | 28.57 | 0.00 | 0.72 |  | too thin |
| dot_compressing_hot | 34 | 4 | 8 | 58.82 | 42.22 | 73.63 | 72.74 | -6.64 | -0.06 | 58.82 | 41.18 | 0.00 | 0.71 | 0.50 | no edge |
| dot_compressing_black | 37 | 3 | 8 | 54.05 | 38.38 | 68.96 | 73.36 | -9.42 | -2.85 | 54.05 | 45.95 | 0.00 | 0.60 | 0.72 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 30 | 1 | 8 | 50.00 | 33.15 | 66.85 | 74.97 | -12.97 | -2.29 | 50.00 | 50.00 | 0.00 | 0.20 | 0.65 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_1 | 35 | 3 | 8 | 74.29 | 57.93 | 85.84 | 74.12 | 0.08 | 6.66 | 74.29 | 25.71 | 0.00 | 0.75 | 0.14 | beats control, could be luck |
| mom_run_2 | 36 | 4 | 8 | 66.67 | 50.33 | 79.79 | 72.34 | -2.67 | 3.91 | 66.67 | 33.33 | 0.00 | 0.57 | 0.26 | no edge |
| mom_run_3plus | 39 | 1 | 8 | 53.85 | 38.57 | 68.43 | 71.42 | -7.99 | -1.42 | 53.85 | 46.15 | 0.00 | 0.54 | 0.65 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 39 | 1 | 8 | 58.97 | 43.42 | 72.92 | 71.63 | -5.80 | 0.78 | 58.97 | 41.03 | 0.00 | 0.55 | 0.51 | no edge |
| score_setup_70 | 39 | 1 | 8 | 58.97 | 43.42 | 72.92 | 71.91 | -5.99 | 0.58 | 58.97 | 41.03 | 0.00 | 0.58 | 0.51 | no edge |
| score_85 | 38 | 1 | 8 | 52.63 | 37.26 | 67.52 | 71.68 | -8.75 | -2.17 | 52.63 | 47.37 | 0.00 | 0.57 | 0.67 | no edge |
| score_92 | 31 | 0 | 7 | 51.61 | 34.84 | 68.03 | 72.96 | -10.27 | -3.69 | 51.61 | 48.39 | 0.00 | 0.43 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 39 | 1 | 8 | 58.97 | 43.42 | 72.92 | 74.36 | -7.80 | -1.23 | 58.97 | 41.03 | 0.00 | 0.71 | 0.63 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 35 | 5 | 7 | 74.29 | 57.93 | 85.84 | 75.94 | -0.89 | 5.68 | 74.29 | 25.71 | 0.00 | 1.09 |  | too thin |
| time_1030-1130 | 39 | 1 | 8 | 58.97 | 43.42 | 72.92 | 72.22 | -6.20 | 0.38 | 58.97 | 41.03 | 0.00 | 0.31 | 0.55 | no edge |
| time_1130-1300 | 36 | 4 | 8 | 61.11 | 44.86 | 75.22 | 74.96 | -7.19 | -0.62 | 61.11 | 38.89 | 0.00 | 0.85 | 0.63 | no edge |
| time_0945-1030 | 35 | 3 | 8 | 42.86 | 27.98 | 59.14 | 72.22 | -13.74 | -7.17 | 42.86 | 57.14 | 0.00 | 0.41 | 0.72 | no edge |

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
| 2026-11-16 | 670 | 670 | 670 | 0 |
| 2026-11-17 | 669 | 669 | 669 | 0 |
| 2026-11-18 | 686 | 686 | 686 | 0 |
| 2026-11-19 | 679 | 679 | 679 | 0 |
| 2026-11-20 | 656 | 656 | 656 | 0 |
| 2026-11-23 | 266 | 265 | 265 | 0 |
| 2026-11-24 | 650 | 650 | 650 | 0 |
| 2026-11-25 | 662 | 661 | 661 | 0 |
| 2026-11-27 | 639 | 639 | 639 | 0 |
| 2026-11-30 | 679 | 679 | 679 | 0 |
