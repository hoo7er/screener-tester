# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-11-17** | 32 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test (real time)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 10 | 0 | 2.00 | 70.00 | 39.68 | 89.22 | 71.15 | -0.52 | 0.00 | 70.00 | 30.00 | 0.00 | 0.13 |  | control |
| control_random_hiatr | 10 | 0 | 2.00 | 10.00 | 1.79 | 40.42 | 71.75 | -28.41 | 0.00 | 10.00 | 90.00 | 0.00 | 0.03 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 1 | 0 | 1.00 | 100.00 | 20.65 | 100.00 |  | 13.00 | 13.52 | 100.00 | 0.00 | 0.00 | 0.03 |  | too thin |
| dot_compressing_black | 10 | 0 | 2.00 | 70.00 | 39.68 | 89.22 | 72.46 | -1.16 | -0.64 | 70.00 | 30.00 | 0.00 | 0.04 |  | too thin |
| dot_fire_after_hot | 10 | 0 | 2.00 | 60.00 | 31.27 | 83.18 | 73.26 | -6.45 | -5.93 | 60.00 | 40.00 | 0.00 | 0.16 |  | too thin |
| dot_compressing_hot | 10 | 0 | 2.00 | 40.00 | 16.82 | 68.73 | 76.45 | -20.13 | -19.61 | 40.00 | 60.00 | 0.00 | 0.16 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 10 | 0 | 2.00 | 60.00 | 31.27 | 83.18 | 70.37 | -4.55 | 23.86 | 60.00 | 40.00 | 0.00 | 0.04 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_1 | 8 | 2 | 2.00 | 62.50 | 30.57 | 86.32 | 74.96 | -6.47 | -5.95 | 62.50 | 37.50 | 0.00 | 0.08 |  | too thin |
| mom_run_2 | 8 | 2 | 2.00 | 50.00 | 21.52 | 78.48 | 74.94 | -12.94 | -12.42 | 50.00 | 50.00 | 0.00 | 0.07 |  | too thin |
| mom_run_3plus | 10 | 0 | 2.00 | 40.00 | 16.82 | 68.73 | 77.50 | -21.66 | -21.14 | 40.00 | 60.00 | 0.00 | 0.33 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 10 | 0 | 2.00 | 40.00 | 16.82 | 68.73 | 76.65 | -20.41 | -19.89 | 40.00 | 60.00 | 0.00 | 0.17 |  | too thin |
| score_92 | 10 | 0 | 2.00 | 40.00 | 16.82 | 68.73 | 76.68 | -20.45 | -19.93 | 40.00 | 60.00 | 0.00 | 0.16 |  | too thin |
| score_70 | 10 | 0 | 2.00 | 30.00 | 10.78 | 60.32 | 75.80 | -24.61 | -24.09 | 30.00 | 70.00 | 0.00 | 0.14 |  | too thin |
| score_setup_70 | 10 | 0 | 2.00 | 30.00 | 10.78 | 60.32 | 75.95 | -24.83 | -24.31 | 30.00 | 70.00 | 0.00 | 0.25 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 9 | 1 | 2.00 | 44.44 | 18.88 | 73.34 | 75.63 | -16.63 | -16.11 | 44.44 | 55.56 | 0.00 | 0.27 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 8 | 2 | 2.00 | 100.00 | 67.56 | 100.00 |  | 13.00 | 13.52 | 100.00 | 0.00 | 0.00 | 0.51 |  | too thin |
| time_1130-1300 | 8 | 2 | 2.00 | 62.50 | 30.57 | 86.32 | 78.51 | -9.69 | -9.17 | 62.50 | 37.50 | 0.00 | 0.18 |  | too thin |
| time_0945-1030 | 10 | 0 | 2.00 | 40.00 | 16.82 | 68.73 | 75.26 | -18.53 | -18.01 | 40.00 | 60.00 | 0.00 | 0.16 |  | too thin |
| time_1030-1130 | 10 | 0 | 2.00 | 30.00 | 10.78 | 60.32 | 77.59 | -27.61 | -27.09 | 30.00 | 70.00 | 0.00 | 0.14 |  | too thin |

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
| control_random | 9 | 1 | 2.00 | 66.67 | 35.42 | 87.94 | 72.83 | -2.95 | 0.00 | 66.67 | 33.33 | 0.00 | 0.25 |  | control |
| control_random_hiatr | 8 | 2 | 2.00 | 12.50 | 2.24 | 47.09 | 74.72 | -31.99 | 0.00 | 12.50 | 87.50 | 0.00 | 0.29 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 8 | 2 | 2.00 | 75.00 | 40.93 | 92.85 | 73.02 | 0.95 | 3.90 | 75.00 | 25.00 | 0.00 | 0.31 |  | too thin |
| dot_compressing_black | 10 | 0 | 2.00 | 60.00 | 31.27 | 83.18 | 74.16 | -7.13 | -4.18 | 60.00 | 40.00 | 0.00 | 0.23 |  | too thin |
| dot_compressing_hot | 8 | 2 | 2.00 | 50.00 | 21.52 | 78.48 | 73.59 | -11.61 | -8.66 | 50.00 | 50.00 | 0.00 | 0.33 |  | too thin |
| dot_fire_after_black | 0 | 1 |  |  |  |  |  |  |  |  |  |  |  |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 8 | 2 | 2.00 | 62.50 | 30.57 | 86.32 | 74.06 | -5.79 | 26.20 | 62.50 | 37.50 | 0.00 | 0.15 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_1 | 8 | 2 | 2.00 | 75.00 | 40.93 | 92.85 | 74.31 | 0.35 | 3.30 | 75.00 | 25.00 | 0.00 | 0.23 |  | too thin |
| mom_run_2 | 7 | 3 | 2.00 | 57.14 | 25.05 | 84.18 | 74.76 | -9.07 | -6.12 | 57.14 | 42.86 | 0.00 | 0.37 |  | too thin |
| mom_run_3plus | 8 | 2 | 2.00 | 50.00 | 21.52 | 78.48 | 71.70 | -9.96 | -7.02 | 50.00 | 50.00 | 0.00 | 0.42 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 8 | 2 | 2.00 | 50.00 | 21.52 | 78.48 | 74.26 | -12.25 | -9.30 | 50.00 | 50.00 | 0.00 | 0.31 |  | too thin |
| score_92 | 10 | 0 | 2.00 | 40.00 | 16.82 | 68.73 | 72.72 | -15.59 | -12.64 | 40.00 | 60.00 | 0.00 | 0.33 |  | too thin |
| score_70 | 8 | 2 | 2.00 | 37.50 | 13.68 | 69.43 | 73.33 | -17.47 | -14.52 | 37.50 | 62.50 | 0.00 | 0.07 |  | too thin |
| score_setup_70 | 8 | 2 | 2.00 | 37.50 | 13.68 | 69.43 | 74.13 | -18.40 | -15.45 | 37.50 | 62.50 | 0.00 | 0.21 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 8 | 2 | 2.00 | 50.00 | 21.52 | 78.48 | 74.90 | -12.90 | -9.95 | 50.00 | 50.00 | 0.00 | 0.21 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 5 | 5 | 2.00 | 100.00 | 56.55 | 100.00 |  | 13.00 | 15.95 | 100.00 | 0.00 | 0.00 | 0.72 |  | too thin |
| time_1130-1300 | 6 | 4 | 2.00 | 50.00 | 18.76 | 81.24 | 74.22 | -12.21 | -9.26 | 50.00 | 50.00 | 0.00 | 0.50 |  | too thin |
| time_1030-1130 | 9 | 1 | 2.00 | 33.33 | 12.06 | 64.58 | 72.76 | -18.81 | -15.86 | 33.33 | 66.67 | 0.00 | 0.45 |  | too thin |
| time_0945-1030 | 9 | 1 | 2.00 | 22.22 | 6.32 | 54.74 | 72.55 | -23.84 | -20.89 | 22.22 | 77.78 | 0.00 | 0.36 |  | too thin |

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
