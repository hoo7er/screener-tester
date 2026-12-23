# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-12-23** | 54 entry days (Mon-Thu only) | 19 variants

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
| control_random_hiatr | 113 | 1 | 24 | 64.60 | 55.44 | 72.81 | 74.25 | -4.87 | 0.00 | 64.60 | 35.40 | 0.00 | 0.12 |  | control |
| control_random | 109 | 4 | 23 | 55.05 | 45.69 | 64.05 | 71.98 | -7.85 | 0.00 | 55.05 | 44.04 | 0.92 | 0.31 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 108 | 4 | 24 | 66.67 | 57.34 | 74.85 | 72.97 | -3.03 | 4.83 | 66.67 | 32.41 | 0.93 | 0.42 | 0.06 | no edge |
| dot_fire_after_hot | 109 | 3 | 24 | 63.30 | 53.95 | 71.75 | 73.41 | -4.94 | 2.92 | 63.30 | 35.78 | 0.92 | 0.27 | 0.10 | no edge |
| dot_fire_after_black | 28 | 1 | 16 | 53.57 | 35.81 | 70.47 | 72.73 | -9.14 | -1.28 | 53.57 | 46.43 | 0.00 | 0.33 | 0.33 | too thin |
| dot_compressing_hot | 106 | 5 | 23 | 47.17 | 37.93 | 56.60 | 75.09 | -14.02 | -6.16 | 45.28 | 52.83 | 1.89 | 0.43 | 0.91 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 96 | 0 | 24 | 60.42 | 50.41 | 69.62 | 74.17 | -6.92 | -2.05 | 60.42 | 39.58 | 0.00 | 0.09 | 0.73 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 112 | 4 | 24 | 59.82 | 50.56 | 68.43 | 73.25 | -6.53 | 1.33 | 59.82 | 39.29 | 0.89 | 0.32 | 0.31 | no edge |
| mom_run_2 | 107 | 5 | 22 | 54.21 | 44.78 | 63.34 | 71.64 | -8.26 | -0.41 | 53.27 | 46.73 | 0.00 | 0.29 | 0.65 | no edge |
| mom_run_1 | 105 | 3 | 23 | 55.24 | 45.71 | 64.40 | 74.41 | -9.78 | -1.93 | 52.38 | 45.71 | 1.90 | 0.40 | 0.63 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 111 | 2 | 24 | 60.36 | 51.06 | 68.97 | 74.27 | -7.23 | 0.62 | 59.46 | 40.54 | 0.00 | 0.24 | 0.45 | no edge |
| score_92 | 93 | 0 | 23 | 56.99 | 46.85 | 66.58 | 73.69 | -8.56 | -0.70 | 55.91 | 44.09 | 0.00 | 0.17 | 0.44 | no edge |
| score_70 | 112 | 3 | 24 | 52.68 | 43.50 | 61.68 | 73.70 | -10.39 | -2.54 | 52.68 | 47.32 | 0.00 | 0.23 | 0.69 | no edge |
| score_setup_70 | 113 | 3 | 24 | 51.33 | 42.22 | 60.35 | 73.69 | -11.05 | -3.19 | 51.33 | 47.79 | 0.88 | 0.28 | 0.76 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 110 | 4 | 23 | 56.36 | 47.04 | 65.26 | 73.34 | -8.28 | -0.42 | 56.36 | 42.73 | 0.91 | 0.26 | 0.51 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 111 | 3 | 24 | 72.07 | 63.10 | 79.57 | 75.99 | -2.13 | 5.72 | 68.47 | 29.73 | 1.80 | 0.64 | 0.15 | no edge |
| time_1130-1300 | 110 | 4 | 24 | 60.91 | 51.57 | 69.51 | 70.59 | -4.65 | 3.20 | 59.09 | 39.09 | 1.82 | 0.42 | 0.26 | no edge |
| time_1030-1130 | 115 | 1 | 24 | 60.87 | 51.74 | 69.30 | 72.70 | -6.00 | 1.85 | 59.13 | 40.87 | 0.00 | 0.25 | 0.32 | no edge |
| time_0945-1030 | 110 | 3 | 24 | 57.27 | 47.94 | 66.12 | 73.52 | -7.98 | -0.12 | 57.27 | 40.91 | 1.82 | 0.30 | 0.51 | no edge |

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
| control_random | 106 | 7 | 23 | 59.43 | 49.92 | 68.29 | 71.42 | -5.45 | 0.00 | 59.43 | 40.57 | 0.00 | 0.65 |  | control |
| control_random_hiatr | 112 | 2 | 24 | 59.82 | 50.56 | 68.43 | 72.69 | -6.13 | 0.00 | 59.82 | 40.18 | 0.00 | 0.27 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 108 | 4 | 24 | 62.96 | 53.56 | 71.48 | 71.93 | -4.15 | 1.29 | 62.96 | 37.04 | 0.00 | 0.75 | 0.26 | no edge |
| dot_compressing_black | 104 | 8 | 24 | 63.46 | 53.88 | 72.08 | 73.85 | -5.16 | 0.29 | 63.46 | 36.54 | 0.00 | 0.84 | 0.30 | no edge |
| dot_compressing_hot | 101 | 10 | 22 | 51.49 | 41.86 | 61.00 | 73.67 | -10.82 | -5.37 | 50.50 | 48.51 | 0.99 | 1.07 | 0.84 | no edge |
| dot_fire_after_black | 25 | 4 | 15 | 52.00 | 33.50 | 69.97 | 74.13 | -11.12 | -5.67 | 52.00 | 44.00 | 4.00 | 1.28 | 0.86 | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 95 | 1 | 24 | 58.95 | 48.90 | 68.30 | 74.03 | -7.55 | -1.42 | 58.95 | 41.05 | 0.00 | 0.27 | 0.72 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 109 | 7 | 24 | 58.72 | 49.33 | 67.51 | 71.61 | -5.90 | -0.45 | 58.72 | 41.28 | 0.00 | 0.73 | 0.43 | no edge |
| mom_run_2 | 105 | 7 | 22 | 58.10 | 48.54 | 67.08 | 73.04 | -7.20 | -1.75 | 58.10 | 41.90 | 0.00 | 0.81 | 0.75 | no edge |
| mom_run_1 | 102 | 6 | 23 | 55.88 | 46.21 | 65.13 | 74.50 | -9.40 | -3.95 | 54.90 | 44.12 | 0.98 | 0.98 | 0.77 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 91 | 2 | 23 | 57.14 | 46.89 | 66.82 | 71.96 | -6.87 | -1.42 | 57.14 | 42.86 | 0.00 | 0.40 | 0.41 | no edge |
| score_70 | 110 | 5 | 24 | 55.45 | 46.14 | 64.40 | 71.95 | -7.65 | -2.20 | 55.45 | 44.55 | 0.00 | 0.66 | 0.64 | no edge |
| score_85 | 109 | 4 | 24 | 55.05 | 45.69 | 64.05 | 72.50 | -8.25 | -2.80 | 55.05 | 44.95 | 0.00 | 0.57 | 0.68 | no edge |
| score_setup_70 | 110 | 6 | 24 | 53.64 | 44.35 | 62.68 | 71.77 | -8.35 | -2.90 | 53.64 | 46.36 | 0.00 | 0.74 | 0.72 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 108 | 6 | 23 | 57.41 | 47.99 | 66.32 | 71.94 | -6.73 | -1.28 | 57.41 | 42.59 | 0.00 | 0.92 | 0.60 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 110 | 4 | 24 | 69.09 | 59.93 | 76.96 | 75.24 | -3.23 | 2.22 | 69.09 | 30.91 | 0.00 | 1.13 | 0.35 | no edge |
| time_1030-1130 | 114 | 2 | 24 | 61.40 | 52.23 | 69.83 | 72.21 | -5.06 | 0.39 | 61.40 | 38.60 | 0.00 | 0.51 | 0.39 | no edge |
| time_1130-1300 | 108 | 6 | 23 | 59.26 | 49.83 | 68.05 | 73.69 | -7.13 | -1.68 | 59.26 | 39.81 | 0.93 | 0.88 | 0.62 | no edge |
| time_0945-1030 | 107 | 6 | 24 | 52.34 | 42.96 | 61.55 | 72.80 | -9.78 | -4.33 | 52.34 | 47.66 | 0.00 | 0.62 | 0.83 | no edge |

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
| 2026-12-10 | 719 | 719 | 719 | 0 |
| 2026-12-11 | 675 | 675 | 675 | 0 |
| 2026-12-14 | 671 | 670 | 670 | 0 |
| 2026-12-15 | 689 | 689 | 689 | 0 |
| 2026-12-16 | 713 | 713 | 713 | 0 |
| 2026-12-17 | 643 | 643 | 643 | 0 |
| 2026-12-18 | 657 | 657 | 657 | 0 |
| 2026-12-21 | 685 | 683 | 683 | 0 |
| 2026-12-22 | 573 | 573 | 573 | 0 |
| 2026-12-23 | 751 | 751 | 751 | 0 |
