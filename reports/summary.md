# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-12-07** | 42 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test, real-time Schwab data only (primary)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 5 | 0 | 1 | 60.00 | 23.07 | 88.24 | 73.59 | -6.69 | 0.00 | 60.00 | 40.00 | 0.00 | 0.44 |  | control |
| control_random_hiatr | 5 | 0 | 1 | 20.00 | 3.62 | 62.45 | 73.32 | -25.97 | 0.00 | 20.00 | 80.00 | 0.00 | 0.03 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 5 | 0 | 1 | 80.00 | 37.55 | 96.38 | 76.36 | 2.00 | 8.69 | 80.00 | 20.00 | 0.00 | 0.41 |  | too thin |
| dot_fire_after_hot | 5 | 0 | 1 | 60.00 | 23.07 | 88.24 | 73.03 | -6.28 | 0.41 | 60.00 | 40.00 | 0.00 | 0.42 |  | too thin |
| dot_compressing_hot | 5 | 0 | 1 | 60.00 | 23.07 | 88.24 | 80.01 | -13.01 | -6.32 | 60.00 | 40.00 | 0.00 | 0.58 |  | too thin |
| dot_fire_after_black | 1 | 0 | 1 | 0.00 | 0.00 | 79.35 |  | -29.37 | -22.68 | 0.00 | 100.00 | 0.00 | 0.09 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 5 | 0 | 1 | 20.00 | 3.62 | 62.45 | 72.22 | -24.43 | 1.54 | 20.00 | 80.00 | 0.00 | 0.08 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 5 | 0 | 1 | 80.00 | 37.55 | 96.38 | 76.45 | 1.96 | 8.65 | 80.00 | 20.00 | 0.00 | 0.80 |  | too thin |
| mom_run_1 | 5 | 0 | 1 | 40.00 | 11.76 | 76.93 | 73.06 | -15.95 | -9.26 | 40.00 | 60.00 | 0.00 | 0.40 |  | too thin |
| mom_run_2 | 5 | 0 | 1 | 20.00 | 3.62 | 62.45 | 70.05 | -21.73 | -15.04 | 20.00 | 80.00 | 0.00 | 0.39 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 5 | 0 | 1 | 80.00 | 37.55 | 96.38 | 75.01 | 2.60 | 9.29 | 80.00 | 20.00 | 0.00 | 0.03 |  | too thin |
| score_70 | 5 | 0 | 1 | 60.00 | 23.07 | 88.24 | 68.33 | -3.42 | 3.27 | 60.00 | 40.00 | 0.00 | 0.43 |  | too thin |
| score_85 | 5 | 0 | 1 | 60.00 | 23.07 | 88.24 | 73.03 | -6.28 | 0.41 | 60.00 | 40.00 | 0.00 | 0.22 |  | too thin |
| score_setup_70 | 5 | 0 | 1 | 60.00 | 23.07 | 88.24 | 73.03 | -6.28 | 0.41 | 60.00 | 40.00 | 0.00 | 0.42 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 5 | 0 | 1 | 80.00 | 37.55 | 96.38 | 67.43 | 5.02 | 11.71 | 80.00 | 20.00 | 0.00 | 0.43 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1130-1300 | 5 | 0 | 1 | 60.00 | 23.07 | 88.24 | 70.08 | -4.38 | 2.32 | 60.00 | 40.00 | 0.00 | 0.06 |  | too thin |
| time_0945-1030 | 5 | 0 | 1 | 40.00 | 11.76 | 76.93 | 67.09 | -10.70 | -4.01 | 40.00 | 40.00 | 20.00 | 1.47 |  | too thin |
| time_1030-1130 | 5 | 0 | 1 | 40.00 | 11.76 | 76.93 | 69.34 | -12.44 | -5.75 | 40.00 | 60.00 | 0.00 | 0.03 |  | too thin |
| time_1300-1500 | 5 | 0 | 1 | 40.00 | 11.76 | 76.93 | 70.19 | -13.16 | -6.47 | 40.00 | 60.00 | 0.00 | 0.55 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 59 | 1 | 12 | 55.93 | 43.29 | 67.85 | 72.15 | -7.57 | 0.00 | 55.93 | 42.37 | 1.69 | 0.35 |  | control |
| control_random_hiatr | 56 | 1 | 12 | 51.79 | 39.01 | 64.33 | 73.93 | -11.04 | 0.00 | 51.79 | 48.21 | 0.00 | 0.04 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 14 | 0 | 9 | 71.43 | 45.35 | 88.28 | 71.78 | -0.16 | 7.40 | 71.43 | 28.57 | 0.00 | 0.20 | 0.13 | too thin |
| dot_compressing_black | 57 | 3 | 12 | 66.67 | 53.72 | 77.51 | 75.55 | -4.72 | 2.84 | 66.67 | 33.33 | 0.00 | 0.38 | 0.29 | no edge |
| dot_fire_after_hot | 58 | 0 | 12 | 60.34 | 47.49 | 71.91 | 75.10 | -7.70 | -0.14 | 60.34 | 39.66 | 0.00 | 0.25 | 0.51 | no edge |
| dot_compressing_hot | 55 | 3 | 12 | 47.27 | 34.69 | 60.21 | 76.14 | -14.58 | -7.02 | 43.64 | 52.73 | 3.64 | 0.48 | 0.82 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 48 | 1 | 12 | 50.00 | 36.39 | 63.61 | 72.78 | -10.88 | 0.16 | 50.00 | 50.00 | 0.00 | 0.04 | 0.44 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 59 | 1 | 12 | 64.41 | 51.66 | 75.40 | 74.30 | -5.00 | 2.56 | 64.41 | 35.59 | 0.00 | 0.31 | 0.33 | no edge |
| mom_run_1 | 55 | 2 | 12 | 60.00 | 46.81 | 71.88 | 76.49 | -8.64 | -1.07 | 56.36 | 40.00 | 3.64 | 0.46 | 0.51 | no edge |
| mom_run_2 | 60 | 0 | 12 | 50.00 | 37.73 | 62.27 | 73.18 | -11.23 | -3.67 | 50.00 | 50.00 | 0.00 | 0.32 | 0.75 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 59 | 0 | 12 | 55.93 | 43.29 | 67.85 | 75.25 | -10.15 | -2.58 | 55.93 | 44.07 | 0.00 | 0.25 | 0.65 | no edge |
| score_70 | 60 | 0 | 12 | 53.33 | 40.89 | 65.37 | 74.50 | -10.79 | -3.22 | 53.33 | 46.67 | 0.00 | 0.25 | 0.67 | no edge |
| score_setup_70 | 60 | 0 | 12 | 53.33 | 40.89 | 65.37 | 74.79 | -11.06 | -3.50 | 53.33 | 46.67 | 0.00 | 0.28 | 0.69 | no edge |
| score_92 | 50 | 0 | 11 | 52.00 | 38.51 | 65.20 | 75.79 | -12.78 | -5.21 | 52.00 | 48.00 | 0.00 | 0.12 | 0.79 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 59 | 1 | 12 | 59.32 | 46.59 | 70.91 | 74.76 | -7.95 | -0.38 | 59.32 | 40.68 | 0.00 | 0.28 | 0.53 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 55 | 5 | 11 | 69.09 | 55.97 | 79.72 | 76.53 | -4.14 | 3.43 | 65.45 | 32.73 | 1.82 | 0.68 | 0.20 | no edge |
| time_1130-1300 | 59 | 1 | 12 | 62.71 | 49.95 | 73.92 | 74.64 | -6.12 | 1.45 | 62.71 | 35.59 | 1.69 | 0.47 | 0.39 | no edge |
| time_1030-1130 | 60 | 0 | 12 | 58.33 | 45.73 | 69.94 | 75.40 | -9.02 | -1.45 | 58.33 | 41.67 | 0.00 | 0.20 | 0.58 | no edge |
| time_0945-1030 | 58 | 0 | 12 | 53.45 | 40.80 | 65.67 | 75.31 | -11.51 | -3.94 | 53.45 | 44.83 | 1.72 | 0.32 | 0.66 | no edge |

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
| control_random | 5 | 0 | 1 | 80.00 | 37.55 | 96.38 | 69.13 | 4.58 | 0.00 | 80.00 | 20.00 | 0.00 | 0.63 |  | control |
| control_random_hiatr | 5 | 0 | 1 | 0.00 | -0.00 | 43.45 |  | -35.79 | 0.00 | 0.00 | 100.00 | 0.00 | 0.05 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 5 | 0 | 1 | 80.00 | 37.55 | 96.38 | 89.32 | -11.35 | -15.93 | 80.00 | 20.00 | 0.00 | 1.26 |  | too thin |
| dot_compressing_hot | 4 | 1 | 1 | 50.00 | 15.00 | 85.00 | 74.88 | -12.87 | -17.45 | 50.00 | 50.00 | 0.00 | 1.46 |  | too thin |
| dot_fire_after_hot | 4 | 1 | 1 | 25.00 | 4.56 | 69.94 | 69.54 | -19.01 | -23.59 | 25.00 | 75.00 | 0.00 | 0.60 |  | too thin |
| dot_fire_after_black | 1 | 0 | 1 | 0.00 | 0.00 | 79.35 |  | -93.74 | -98.32 | 0.00 | 100.00 | 0.00 | 0.90 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 5 | 0 | 1 | 40.00 | 11.76 | 76.93 | 77.72 | -22.01 | 13.78 | 40.00 | 60.00 | 0.00 | 0.63 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 4 | 1 | 1 | 75.00 | 30.06 | 95.44 | 70.71 | 1.90 | -2.67 | 75.00 | 25.00 | 0.00 | 1.12 |  | too thin |
| mom_run_2 | 4 | 1 | 1 | 50.00 | 15.00 | 85.00 | 71.59 | -9.88 | -14.45 | 50.00 | 50.00 | 0.00 | 0.50 |  | too thin |
| mom_run_1 | 4 | 1 | 1 | 50.00 | 15.00 | 85.00 | 79.23 | -18.30 | -22.88 | 50.00 | 50.00 | 0.00 | 0.49 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 5 | 0 | 1 | 60.00 | 23.07 | 88.24 | 68.92 | -3.73 | -8.31 | 60.00 | 40.00 | 0.00 | 0.25 |  | too thin |
| score_92 | 5 | 0 | 1 | 60.00 | 23.07 | 88.24 | 69.82 | -4.23 | -8.81 | 60.00 | 40.00 | 0.00 | 0.05 |  | too thin |
| score_70 | 4 | 1 | 1 | 50.00 | 15.00 | 85.00 | 75.01 | -13.01 | -17.59 | 50.00 | 50.00 | 0.00 | 0.82 |  | too thin |
| score_setup_70 | 4 | 1 | 1 | 25.00 | 4.56 | 69.94 | 69.54 | -19.01 | -23.59 | 25.00 | 75.00 | 0.00 | 0.60 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 3 | 2 | 1 | 33.33 | 6.15 | 79.23 | 75.01 | -21.68 | -26.26 | 33.33 | 66.67 | 0.00 | 0.76 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_0945-1030 | 3 | 2 | 1 | 66.67 | 20.77 | 93.85 | 69.61 | -1.26 | -5.84 | 66.67 | 33.33 | 0.00 | 1.09 |  | too thin |
| time_1030-1130 | 5 | 0 | 1 | 60.00 | 23.07 | 88.24 | 71.28 | -5.11 | -9.68 | 60.00 | 40.00 | 0.00 | 0.23 |  | too thin |
| time_1300-1500 | 5 | 0 | 1 | 40.00 | 11.76 | 76.93 | 81.30 | -28.70 | -33.28 | 40.00 | 60.00 | 0.00 | 1.46 |  | too thin |
| time_1130-1300 | 5 | 0 | 1 | 20.00 | 3.62 | 62.45 | 79.86 | -38.65 | -43.23 | 20.00 | 80.00 | 0.00 | 0.60 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 58 | 2 | 12 | 62.07 | 49.20 | 73.44 | 71.33 | -4.20 | 0.00 | 62.07 | 37.93 | 0.00 | 0.73 |  | control |
| control_random_hiatr | 55 | 2 | 12 | 52.73 | 39.79 | 65.31 | 72.94 | -9.71 | 0.00 | 52.73 | 47.27 | 0.00 | 0.17 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 57 | 1 | 12 | 59.65 | 46.70 | 71.38 | 71.66 | -5.51 | -1.31 | 59.65 | 40.35 | 0.00 | 0.66 | 0.64 | no edge |
| dot_compressing_black | 57 | 3 | 12 | 59.65 | 46.70 | 71.38 | 74.99 | -7.97 | -3.77 | 59.65 | 40.35 | 0.00 | 0.73 | 0.86 | no edge |
| dot_compressing_hot | 53 | 5 | 12 | 52.83 | 39.66 | 65.62 | 73.04 | -9.75 | -5.55 | 52.83 | 47.17 | 0.00 | 0.93 | 0.81 | no edge |
| dot_fire_after_black | 13 | 1 | 9 | 61.54 | 35.52 | 82.29 | 80.04 | -12.05 | -7.85 | 61.54 | 38.46 | 0.00 | 1.16 | 0.77 | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 48 | 1 | 12 | 52.08 | 38.33 | 65.53 | 74.36 | -11.30 | -1.59 | 52.08 | 47.92 | 0.00 | 0.26 | 0.66 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_2 | 57 | 3 | 12 | 61.40 | 48.43 | 72.94 | 71.41 | -4.55 | -0.35 | 61.40 | 38.60 | 0.00 | 0.75 | 0.58 | no edge |
| mom_run_3plus | 57 | 3 | 12 | 59.65 | 46.70 | 71.38 | 71.30 | -5.28 | -1.08 | 59.65 | 40.35 | 0.00 | 0.65 | 0.53 | no edge |
| mom_run_1 | 53 | 4 | 12 | 64.15 | 50.69 | 75.70 | 74.62 | -5.36 | -1.16 | 64.15 | 35.85 | 0.00 | 0.84 | 0.58 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 59 | 1 | 12 | 57.63 | 44.93 | 69.39 | 71.48 | -6.31 | -2.11 | 57.63 | 42.37 | 0.00 | 0.60 | 0.66 | no edge |
| score_setup_70 | 59 | 1 | 12 | 55.93 | 43.29 | 67.85 | 71.14 | -6.85 | -2.65 | 55.93 | 44.07 | 0.00 | 0.62 | 0.69 | no edge |
| score_85 | 59 | 0 | 12 | 55.93 | 43.29 | 67.85 | 71.40 | -7.03 | -2.83 | 55.93 | 44.07 | 0.00 | 0.60 | 0.71 | no edge |
| score_92 | 50 | 0 | 11 | 52.00 | 38.51 | 65.20 | 71.87 | -9.18 | -4.98 | 52.00 | 48.00 | 0.00 | 0.38 | 0.79 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 57 | 3 | 12 | 56.14 | 43.28 | 68.23 | 73.05 | -8.15 | -3.95 | 56.14 | 43.86 | 0.00 | 0.79 | 0.81 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 55 | 5 | 11 | 67.27 | 54.10 | 78.19 | 75.75 | -4.55 | -0.35 | 67.27 | 32.73 | 0.00 | 1.21 | 0.51 | no edge |
| time_1030-1130 | 60 | 0 | 12 | 60.00 | 47.37 | 71.43 | 72.77 | -6.09 | -1.89 | 60.00 | 40.00 | 0.00 | 0.38 | 0.68 | no edge |
| time_1130-1300 | 55 | 5 | 12 | 58.18 | 45.03 | 70.26 | 75.57 | -9.25 | -5.05 | 58.18 | 41.82 | 0.00 | 0.86 | 0.71 | no edge |
| time_0945-1030 | 55 | 3 | 12 | 50.91 | 38.08 | 63.62 | 74.14 | -11.68 | -7.48 | 50.91 | 49.09 | 0.00 | 0.53 | 0.81 | no edge |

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
| 2026-11-23 | 266 | 265 | 265 | 0 |
| 2026-11-24 | 650 | 650 | 650 | 0 |
| 2026-11-25 | 662 | 661 | 661 | 0 |
| 2026-11-27 | 639 | 639 | 639 | 0 |
| 2026-11-30 | 679 | 679 | 679 | 0 |
| 2026-12-01 | 685 | 685 | 685 | 0 |
| 2026-12-02 | 699 | 699 | 699 | 0 |
| 2026-12-03 | 582 | 582 | 582 | 0 |
| 2026-12-04 | 680 | 680 | 680 | 0 |
| 2026-12-07 | 690 | 690 | 690 | 0 |
