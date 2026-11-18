# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-11-18** | 33 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test (real time)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 14 | 1 | 3.00 | 64.29 | 38.76 | 83.66 | 70.69 | -2.84 | 0.00 | 64.29 | 35.71 | 0.00 | 0.11 |  | control |
| control_random_hiatr | 15 | 0 | 3.00 | 33.33 | 15.18 | 58.29 | 72.54 | -18.56 | 0.00 | 33.33 | 66.67 | 0.00 | 0.03 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 1 | 0 | 1.00 | 100.00 | 20.65 | 100.00 |  | 13.00 | 15.84 | 100.00 | 0.00 | 0.00 | 0.03 |  | too thin |
| dot_fire_after_hot | 14 | 1 | 3.00 | 71.43 | 45.35 | 88.28 | 73.26 | -0.89 | 1.95 | 71.43 | 28.57 | 0.00 | 0.13 |  | too thin |
| dot_compressing_black | 14 | 1 | 3.00 | 64.29 | 38.76 | 83.66 | 73.61 | -4.59 | -1.75 | 64.29 | 35.71 | 0.00 | 0.05 |  | too thin |
| dot_compressing_hot | 15 | 0 | 3.00 | 33.33 | 15.18 | 58.29 | 74.63 | -21.16 | -18.32 | 33.33 | 66.67 | 0.00 | 0.12 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 12 | 0 | 3.00 | 66.67 | 39.06 | 86.19 | 70.37 | -1.63 | 16.93 | 66.67 | 33.33 | 0.00 | 0.04 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_2 | 15 | 0 | 3.00 | 53.33 | 30.12 | 75.19 | 73.95 | -10.29 | -7.45 | 53.33 | 46.67 | 0.00 | 0.20 |  | too thin |
| mom_run_1 | 15 | 0 | 3.00 | 46.67 | 24.81 | 69.88 | 72.50 | -12.22 | -9.37 | 46.67 | 53.33 | 0.00 | 0.20 |  | too thin |
| mom_run_3plus | 15 | 0 | 3.00 | 46.67 | 24.81 | 69.88 | 75.81 | -15.67 | -12.82 | 46.67 | 53.33 | 0.00 | 0.25 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 15 | 0 | 3.00 | 33.33 | 15.18 | 58.29 | 74.77 | -21.35 | -18.51 | 33.33 | 66.67 | 0.00 | 0.12 |  | too thin |
| score_92 | 15 | 0 | 3.00 | 33.33 | 15.18 | 58.29 | 74.83 | -21.44 | -18.59 | 33.33 | 66.67 | 0.00 | 0.11 |  | too thin |
| score_70 | 15 | 0 | 3.00 | 26.67 | 10.90 | 51.95 | 74.34 | -24.15 | -21.31 | 26.67 | 73.33 | 0.00 | 0.11 |  | too thin |
| score_setup_70 | 15 | 0 | 3.00 | 26.67 | 10.90 | 51.95 | 74.44 | -24.30 | -21.46 | 26.67 | 73.33 | 0.00 | 0.17 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 15 | 0 | 3.00 | 53.33 | 30.12 | 75.19 | 75.09 | -11.35 | -8.51 | 53.33 | 46.67 | 0.00 | 0.24 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 12 | 3 | 3.00 | 91.67 | 64.61 | 98.51 | 68.26 | 9.59 | 12.43 | 91.67 | 8.33 | 0.00 | 0.49 |  | too thin |
| time_1130-1300 | 14 | 1 | 3.00 | 64.29 | 38.76 | 83.66 | 77.73 | -7.84 | -5.00 | 64.29 | 35.71 | 0.00 | 0.25 |  | too thin |
| time_0945-1030 | 14 | 1 | 3.00 | 42.86 | 21.38 | 67.41 | 73.86 | -15.42 | -12.58 | 42.86 | 57.14 | 0.00 | 0.13 |  | too thin |
| time_1030-1130 | 13 | 2 | 3.00 | 38.46 | 17.71 | 64.48 | 76.76 | -21.43 | -18.58 | 38.46 | 61.54 | 0.00 | 0.11 |  | too thin |

### Replay (history re-run through the same rules)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 150 | 0 | 30.00 | 60.00 | 52.00 | 67.50 | 71.52 | -5.26 | 0.00 | 60.00 | 38.00 | 2.00 | 0.36 |  | control |
| control_random_hiatr | 150 | 0 | 30.00 | 62.67 | 54.70 | 70.00 | 73.62 | -5.40 | 0.00 | 62.67 | 37.33 | 0.00 | 0.10 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_hot | 149 | 0 | 30.00 | 66.44 | 58.53 | 73.53 | 73.61 | -3.52 | 1.73 | 65.77 | 33.56 | 0.67 | 0.34 | 0.28 | no edge |
| dot_fire_after_hot | 150 | 0 | 30.00 | 61.33 | 53.35 | 68.75 | 73.60 | -6.04 | -0.79 | 61.33 | 38.67 | 0.00 | 0.31 | 0.60 | no edge |
| dot_compressing_black | 150 | 0 | 30.00 | 58.67 | 50.67 | 66.23 | 73.18 | -7.04 | -1.78 | 58.67 | 41.33 | 0.00 | 0.39 | 0.78 | no edge |
| dot_fire_after_black | 29 | 0 | 22.00 | 55.17 | 37.55 | 71.59 | 75.01 | -10.32 | -5.07 | 55.17 | 44.83 | 0.00 | 0.47 | 0.88 | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 131 | 0 | 30.00 | 65.65 | 57.18 | 73.23 | 74.74 | -4.68 | 0.72 | 65.65 | 34.35 | 0.00 | 0.13 | 0.60 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 150 | 0 | 30.00 | 69.33 | 61.55 | 76.15 | 75.11 | -3.01 | 2.24 | 69.33 | 30.00 | 0.67 | 0.37 | 0.28 | no edge |
| mom_run_1 | 143 | 0 | 30.00 | 59.44 | 51.25 | 67.14 | 74.13 | -7.38 | -2.13 | 59.44 | 40.56 | 0.00 | 0.43 | 0.79 | no edge |
| mom_run_2 | 149 | 0 | 30.00 | 57.05 | 49.02 | 64.72 | 74.40 | -8.81 | -3.56 | 57.05 | 42.28 | 0.67 | 0.39 | 0.88 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 109 | 0 | 28.00 | 70.64 | 61.51 | 78.37 | 74.25 | -1.82 | 3.43 | 70.64 | 29.36 | 0.00 | 0.21 | 0.20 | no edge |
| score_85 | 150 | 0 | 30.00 | 66.00 | 58.10 | 73.10 | 73.63 | -3.76 | 1.50 | 66.00 | 34.00 | 0.00 | 0.20 | 0.34 | no edge |
| score_70 | 150 | 0 | 30.00 | 66.00 | 58.10 | 73.10 | 74.03 | -4.02 | 1.24 | 66.00 | 34.00 | 0.00 | 0.27 | 0.35 | no edge |
| score_setup_70 | 150 | 0 | 30.00 | 65.33 | 57.42 | 72.48 | 74.30 | -4.53 | 0.72 | 65.33 | 34.67 | 0.00 | 0.27 | 0.41 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 150 | 0 | 30.00 | 71.33 | 63.63 | 77.97 | 72.18 | -0.39 | 4.86 | 71.33 | 28.67 | 0.00 | 0.28 | 0.02 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_0945-1030 | 150 | 0 | 30.00 | 66.00 | 58.10 | 73.10 | 74.46 | -4.29 | 0.97 | 65.33 | 34.00 | 0.67 | 0.36 | 0.41 | no edge |
| time_1030-1130 | 150 | 0 | 30.00 | 62.67 | 54.70 | 70.00 | 75.06 | -6.46 | -1.21 | 62.67 | 37.33 | 0.00 | 0.27 | 0.63 | no edge |
| time_1130-1300 | 150 | 0 | 30.00 | 54.67 | 46.68 | 62.42 | 74.94 | -10.42 | -5.17 | 54.00 | 46.00 | 0.00 | 0.42 | 0.90 | no edge |
| time_1300-1500 | 149 | 0 | 30.00 | 55.03 | 47.02 | 62.79 | 75.75 | -11.11 | -5.85 | 55.03 | 43.62 | 1.34 | 0.75 | 0.90 | no edge |

## Profile B: 21 DTE, 7-day max (leverage 10x, theta 2.3%/day)

### Forward test (real time)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 12 | 3 | 3.00 | 75.00 | 46.77 | 91.11 | 72.83 | 1.04 | 0.00 | 75.00 | 25.00 | 0.00 | 0.28 |  | control |
| control_random_hiatr | 15 | 0 | 3.00 | 40.00 | 19.82 | 64.25 | 73.77 | -16.73 | 0.00 | 40.00 | 60.00 | 0.00 | 0.30 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 13 | 2 | 3.00 | 76.92 | 49.74 | 91.82 | 72.95 | 1.91 | 0.87 | 76.92 | 23.08 | 0.00 | 0.39 |  | too thin |
| dot_compressing_black | 13 | 2 | 3.00 | 61.54 | 35.52 | 82.29 | 73.39 | -5.79 | -6.82 | 61.54 | 38.46 | 0.00 | 0.20 |  | too thin |
| dot_compressing_hot | 12 | 3 | 3.00 | 41.67 | 19.33 | 68.05 | 72.32 | -14.40 | -15.44 | 41.67 | 58.33 | 0.00 | 0.40 |  | too thin |
| dot_fire_after_black | 0 | 1 |  |  |  |  |  |  |  |  |  |  |  |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 10 | 2 | 3.00 | 60.00 | 31.27 | 83.18 | 78.54 | -11.23 | 5.51 | 60.00 | 40.00 | 0.00 | 0.22 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_2 | 13 | 2 | 3.00 | 69.23 | 42.37 | 87.32 | 73.64 | -2.18 | -3.21 | 69.23 | 30.77 | 0.00 | 0.46 |  | too thin |
| mom_run_1 | 10 | 5 | 3.00 | 60.00 | 31.27 | 83.18 | 71.80 | -5.44 | -6.48 | 60.00 | 40.00 | 0.00 | 0.19 |  | too thin |
| mom_run_3plus | 12 | 3 | 3.00 | 41.67 | 19.33 | 68.05 | 71.67 | -13.77 | -14.80 | 41.67 | 58.33 | 0.00 | 0.56 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 12 | 3 | 3.00 | 41.67 | 19.33 | 68.05 | 72.67 | -14.75 | -15.79 | 41.67 | 58.33 | 0.00 | 0.47 |  | too thin |
| score_92 | 13 | 2 | 3.00 | 38.46 | 17.71 | 64.48 | 71.82 | -15.39 | -16.43 | 38.46 | 61.54 | 0.00 | 0.27 |  | too thin |
| score_70 | 12 | 3 | 3.00 | 33.33 | 13.81 | 60.94 | 71.92 | -17.87 | -18.90 | 33.33 | 66.67 | 0.00 | 0.30 |  | too thin |
| score_setup_70 | 12 | 3 | 3.00 | 33.33 | 13.81 | 60.94 | 72.48 | -18.49 | -19.53 | 33.33 | 66.67 | 0.00 | 0.40 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 14 | 1 | 3.00 | 50.00 | 26.80 | 73.20 | 72.74 | -10.84 | -11.88 | 50.00 | 50.00 | 0.00 | 0.35 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 10 | 5 | 3.00 | 90.00 | 59.58 | 98.21 | 85.57 | 3.99 | 2.95 | 90.00 | 10.00 | 0.00 | 0.81 |  | too thin |
| time_1030-1130 | 13 | 2 | 3.00 | 53.85 | 29.14 | 76.79 | 72.76 | -9.02 | -10.06 | 53.85 | 46.15 | 0.00 | 0.40 |  | too thin |
| time_1130-1300 | 11 | 4 | 3.00 | 54.55 | 28.01 | 78.73 | 77.14 | -12.85 | -13.88 | 54.55 | 45.45 | 0.00 | 0.54 |  | too thin |
| time_0945-1030 | 12 | 3 | 3.00 | 33.33 | 13.81 | 60.94 | 72.10 | -18.06 | -19.10 | 33.33 | 66.67 | 0.00 | 0.31 |  | too thin |

### Replay (history re-run through the same rules)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 149 | 1 | 30.00 | 61.74 | 53.74 | 69.16 | 71.58 | -4.50 | 0.00 | 61.74 | 38.26 | 0.00 | 0.96 |  | control |
| control_random_hiatr | 150 | 0 | 30.00 | 57.33 | 49.33 | 64.97 | 73.10 | -7.62 | 0.00 | 57.33 | 42.67 | 0.00 | 0.31 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_hot | 149 | 0 | 30.00 | 61.74 | 53.74 | 69.16 | 73.33 | -5.65 | -1.14 | 61.74 | 38.26 | 0.00 | 1.00 | 0.65 | no edge |
| dot_compressing_black | 150 | 0 | 30.00 | 60.00 | 52.00 | 67.50 | 73.07 | -6.31 | -1.81 | 60.00 | 40.00 | 0.00 | 0.90 | 0.74 | no edge |
| dot_fire_after_hot | 150 | 0 | 30.00 | 60.00 | 52.00 | 67.50 | 73.73 | -6.79 | -2.29 | 60.00 | 40.00 | 0.00 | 0.91 | 0.74 | no edge |
| dot_fire_after_black | 29 | 0 | 22.00 | 55.17 | 37.55 | 71.59 | 75.01 | -10.32 | -5.82 | 55.17 | 44.83 | 0.00 | 1.12 | 0.92 | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 131 | 0 | 30.00 | 62.60 | 54.06 | 70.41 | 73.18 | -5.13 | 2.49 | 62.60 | 37.40 | 0.00 | 0.32 | 0.44 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 150 | 0 | 30.00 | 66.00 | 58.10 | 73.10 | 74.44 | -4.29 | 0.21 | 66.00 | 33.33 | 0.67 | 0.91 | 0.49 | no edge |
| mom_run_1 | 142 | 1 | 30.00 | 60.56 | 52.35 | 68.22 | 74.13 | -6.82 | -2.32 | 60.56 | 39.44 | 0.00 | 1.18 | 0.71 | no edge |
| mom_run_2 | 148 | 1 | 30.00 | 55.41 | 47.36 | 63.18 | 73.39 | -8.79 | -4.29 | 55.41 | 44.59 | 0.00 | 1.21 | 0.91 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 109 | 0 | 28.00 | 70.64 | 61.51 | 78.37 | 73.94 | -1.65 | 2.85 | 70.64 | 29.36 | 0.00 | 0.54 | 0.26 | no edge |
| score_85 | 150 | 0 | 30.00 | 66.00 | 58.10 | 73.10 | 74.71 | -4.48 | 0.02 | 66.00 | 34.00 | 0.00 | 0.68 | 0.51 | no edge |
| score_70 | 150 | 0 | 30.00 | 62.00 | 54.02 | 69.38 | 74.87 | -6.66 | -2.16 | 62.00 | 38.00 | 0.00 | 0.69 | 0.73 | no edge |
| score_setup_70 | 150 | 0 | 30.00 | 61.33 | 53.35 | 68.75 | 74.83 | -6.97 | -2.47 | 61.33 | 38.67 | 0.00 | 0.71 | 0.76 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 149 | 1 | 30.00 | 65.77 | 57.84 | 72.91 | 73.02 | -3.49 | 1.01 | 65.77 | 34.23 | 0.00 | 0.86 | 0.37 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_0945-1030 | 150 | 0 | 30.00 | 65.33 | 57.42 | 72.48 | 77.11 | -6.69 | -2.19 | 65.33 | 34.67 | 0.00 | 0.87 | 0.70 | no edge |
| time_1030-1130 | 150 | 0 | 30.00 | 57.33 | 49.33 | 64.97 | 73.39 | -7.85 | -3.35 | 57.33 | 42.67 | 0.00 | 0.71 | 0.81 | no edge |
| time_1130-1300 | 149 | 1 | 30.00 | 57.72 | 49.69 | 65.36 | 74.55 | -8.60 | -4.10 | 57.72 | 42.28 | 0.00 | 0.94 | 0.85 | no edge |
| time_1300-1500 | 149 | 0 | 30.00 | 51.01 | 43.06 | 58.91 | 75.00 | -12.48 | -7.97 | 51.01 | 48.99 | 0.00 | 1.55 | 0.97 | no edge |

## Live vs recomputed (data quality)

| date | live_rows | recomputed_rows | matched | missed_live |
|---|---|---|---|---|
| 2026-11-13 | 685 | 683 | 683 | 0 |
| 2026-11-16 | 670 | 670 | 670 | 0 |
| 2026-11-17 | 669 | 669 | 669 | 0 |
| 2026-11-18 | 686 | 686 | 686 | 0 |
