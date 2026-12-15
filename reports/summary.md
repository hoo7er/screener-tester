# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-12-15** | 47 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test, real-time Schwab data only (primary)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random_hiatr | 24 | 1 | 5 | 66.67 | 46.71 | 82.03 | 73.22 | -3.18 | 0.00 | 66.67 | 33.33 | 0.00 | 0.08 |  | control |
| control_random | 25 | 0 | 5 | 60.00 | 40.74 | 76.60 | 72.43 | -5.86 | 0.00 | 60.00 | 40.00 | 0.00 | 0.29 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 25 | 0 | 5 | 76.00 | 56.57 | 88.50 | 70.55 | 2.41 | 8.27 | 76.00 | 24.00 | 0.00 | 0.26 |  | too thin |
| dot_fire_after_hot | 25 | 0 | 5 | 72.00 | 52.42 | 85.72 | 69.86 | 0.92 | 6.79 | 72.00 | 24.00 | 4.00 | 0.30 |  | too thin |
| dot_fire_after_black | 5 | 1 | 3 | 60.00 | 23.07 | 88.24 | 68.99 | -3.77 | 2.10 | 60.00 | 40.00 | 0.00 | 0.07 |  | too thin |
| dot_compressing_hot | 24 | 1 | 5 | 50.00 | 31.43 | 68.57 | 73.75 | -11.76 | -5.90 | 50.00 | 50.00 | 0.00 | 0.30 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 24 | 0 | 5 | 66.67 | 46.71 | 82.03 | 72.21 | -2.59 | 0.59 | 66.67 | 33.33 | 0.00 | 0.11 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 24 | 1 | 5 | 66.67 | 46.71 | 82.03 | 72.14 | -2.56 | 3.31 | 66.67 | 29.17 | 4.17 | 0.40 |  | too thin |
| mom_run_1 | 24 | 1 | 5 | 50.00 | 31.43 | 68.57 | 71.35 | -9.69 | -3.82 | 50.00 | 50.00 | 0.00 | 0.29 |  | too thin |
| mom_run_2 | 24 | 1 | 5 | 45.83 | 27.89 | 64.93 | 70.43 | -10.82 | -4.95 | 45.83 | 54.17 | 0.00 | 0.30 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 24 | 1 | 5 | 62.50 | 42.71 | 78.84 | 72.67 | -4.84 | 1.03 | 62.50 | 37.50 | 0.00 | 0.16 |  | too thin |
| score_92 | 22 | 1 | 5 | 59.09 | 38.73 | 76.74 | 72.75 | -6.52 | -0.65 | 59.09 | 40.91 | 0.00 | 0.20 |  | too thin |
| score_70 | 24 | 1 | 5 | 54.17 | 35.07 | 72.11 | 71.33 | -7.78 | -1.92 | 54.17 | 45.83 | 0.00 | 0.20 |  | too thin |
| score_setup_70 | 24 | 1 | 5 | 50.00 | 31.43 | 68.57 | 71.44 | -9.76 | -3.90 | 50.00 | 45.83 | 4.17 | 0.29 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 25 | 0 | 5 | 56.00 | 37.07 | 73.33 | 70.98 | -6.71 | -0.84 | 56.00 | 40.00 | 4.00 | 0.28 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 24 | 1 | 5 | 70.83 | 50.83 | 85.09 | 72.08 | -0.55 | 5.31 | 66.67 | 29.17 | 4.17 | 0.53 |  | too thin |
| time_1030-1130 | 24 | 1 | 5 | 66.67 | 46.71 | 82.03 | 70.21 | -1.54 | 4.32 | 66.67 | 33.33 | 0.00 | 0.15 |  | too thin |
| time_1130-1300 | 23 | 2 | 5 | 56.52 | 36.81 | 74.37 | 70.27 | -6.01 | -0.15 | 56.52 | 43.48 | 0.00 | 0.12 |  | too thin |
| time_0945-1030 | 24 | 1 | 5 | 54.17 | 35.07 | 72.11 | 70.94 | -7.51 | -1.64 | 54.17 | 37.50 | 8.33 | 0.43 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random_hiatr | 81 | 1 | 17 | 56.79 | 45.94 | 67.03 | 73.94 | -8.56 | 0.00 | 56.79 | 43.21 | 0.00 | 0.07 |  | control |
| control_random | 85 | 0 | 17 | 52.94 | 42.43 | 63.19 | 71.99 | -8.84 | 0.00 | 52.94 | 45.88 | 1.18 | 0.32 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 20 | 1 | 12 | 65.00 | 43.29 | 81.88 | 71.55 | -2.99 | 5.85 | 65.00 | 35.00 | 0.00 | 0.21 | 0.10 | too thin |
| dot_compressing_black | 85 | 0 | 17 | 65.88 | 55.31 | 75.08 | 73.31 | -3.62 | 5.22 | 65.88 | 32.94 | 1.18 | 0.40 | 0.08 | no edge |
| dot_fire_after_hot | 83 | 0 | 17 | 62.65 | 51.90 | 72.28 | 73.72 | -5.48 | 3.36 | 62.65 | 36.14 | 1.20 | 0.25 | 0.17 | no edge |
| dot_compressing_hot | 82 | 1 | 17 | 46.34 | 35.95 | 57.06 | 74.90 | -14.05 | -5.21 | 43.90 | 53.66 | 2.44 | 0.43 | 0.81 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 73 | 0 | 17 | 54.79 | 43.42 | 65.69 | 72.92 | -8.70 | -0.15 | 54.79 | 45.21 | 0.00 | 0.07 | 0.51 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 84 | 1 | 17 | 61.90 | 51.22 | 71.55 | 73.75 | -5.87 | 2.97 | 61.90 | 36.90 | 1.19 | 0.31 | 0.24 | no edge |
| mom_run_1 | 81 | 1 | 17 | 55.56 | 44.73 | 65.88 | 74.75 | -9.50 | -0.66 | 53.09 | 44.44 | 2.47 | 0.40 | 0.49 | no edge |
| mom_run_2 | 84 | 1 | 17 | 50.00 | 39.54 | 60.46 | 72.48 | -10.62 | -1.78 | 50.00 | 50.00 | 0.00 | 0.30 | 0.65 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 83 | 1 | 17 | 57.83 | 47.09 | 67.88 | 74.50 | -8.50 | 0.34 | 57.83 | 42.17 | 0.00 | 0.23 | 0.47 | no edge |
| score_70 | 84 | 1 | 17 | 53.57 | 42.98 | 63.85 | 73.74 | -9.98 | -1.14 | 53.57 | 46.43 | 0.00 | 0.22 | 0.57 | no edge |
| score_setup_70 | 84 | 1 | 17 | 52.38 | 41.83 | 62.72 | 73.74 | -10.58 | -1.74 | 52.38 | 46.43 | 1.19 | 0.27 | 0.61 | no edge |
| score_92 | 71 | 1 | 16 | 52.11 | 40.69 | 63.32 | 74.83 | -11.74 | -2.90 | 52.11 | 47.89 | 0.00 | 0.14 | 0.64 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 85 | 0 | 17 | 55.29 | 44.72 | 65.41 | 73.47 | -8.91 | -0.07 | 55.29 | 43.53 | 1.18 | 0.28 | 0.50 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 84 | 1 | 17 | 72.62 | 62.25 | 81.01 | 75.76 | -1.67 | 7.17 | 69.05 | 28.57 | 2.38 | 0.65 | 0.05 | no edge |
| time_1130-1300 | 83 | 2 | 17 | 62.65 | 51.90 | 72.28 | 73.60 | -5.39 | 3.45 | 62.65 | 36.14 | 1.20 | 0.38 | 0.20 | no edge |
| time_1030-1130 | 84 | 1 | 17 | 59.52 | 48.83 | 69.38 | 74.53 | -7.66 | 1.18 | 59.52 | 40.48 | 0.00 | 0.18 | 0.37 | no edge |
| time_0945-1030 | 82 | 1 | 17 | 56.10 | 45.32 | 66.33 | 74.63 | -9.50 | -0.66 | 56.10 | 41.46 | 2.44 | 0.26 | 0.50 | no edge |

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
| control_random | 25 | 0 | 5 | 56.00 | 37.07 | 73.33 | 69.72 | -5.89 | 0.00 | 56.00 | 44.00 | 0.00 | 0.43 |  | control |
| control_random_hiatr | 22 | 3 | 5 | 50.00 | 30.72 | 69.28 | 72.01 | -10.22 | 0.00 | 50.00 | 50.00 | 0.00 | 0.16 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 25 | 0 | 5 | 76.00 | 56.57 | 88.50 | 78.54 | -1.54 | 4.35 | 76.00 | 24.00 | 0.00 | 0.91 |  | too thin |
| dot_fire_after_hot | 21 | 4 | 5 | 61.90 | 40.88 | 79.25 | 72.06 | -4.73 | 1.17 | 61.90 | 38.10 | 0.00 | 1.19 |  | too thin |
| dot_compressing_hot | 22 | 3 | 5 | 50.00 | 30.72 | 69.28 | 74.51 | -12.50 | -6.61 | 50.00 | 50.00 | 0.00 | 1.01 |  | too thin |
| dot_fire_after_black | 4 | 2 | 3 | 75.00 | 30.06 | 95.44 | 87.82 | -13.68 | -7.79 | 75.00 | 25.00 | 0.00 | 0.55 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 22 | 2 | 5 | 59.09 | 38.73 | 76.74 | 74.94 | -8.22 | 2.00 | 59.09 | 40.91 | 0.00 | 0.34 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 23 | 2 | 5 | 60.87 | 40.79 | 77.84 | 72.94 | -5.80 | 0.09 | 60.87 | 39.13 | 0.00 | 1.04 |  | too thin |
| mom_run_2 | 21 | 4 | 5 | 61.90 | 40.88 | 79.25 | 74.16 | -6.17 | -0.28 | 61.90 | 38.10 | 0.00 | 1.06 |  | too thin |
| mom_run_1 | 20 | 5 | 4 | 45.00 | 25.82 | 65.79 | 72.90 | -13.38 | -7.49 | 45.00 | 55.00 | 0.00 | 0.96 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 21 | 4 | 5 | 57.14 | 36.55 | 75.53 | 71.65 | -6.65 | -0.76 | 57.14 | 42.86 | 0.00 | 0.84 |  | too thin |
| score_setup_70 | 21 | 4 | 5 | 47.62 | 28.34 | 67.63 | 70.40 | -10.00 | -4.11 | 47.62 | 52.38 | 0.00 | 1.08 |  | too thin |
| score_85 | 20 | 5 | 4 | 50.00 | 29.93 | 70.07 | 72.08 | -10.28 | -4.39 | 50.00 | 50.00 | 0.00 | 0.38 |  | too thin |
| score_92 | 18 | 5 | 4 | 50.00 | 29.03 | 70.97 | 72.58 | -10.71 | -4.81 | 50.00 | 50.00 | 0.00 | 0.34 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 22 | 3 | 5 | 59.09 | 38.73 | 76.74 | 71.52 | -5.67 | 0.22 | 59.09 | 40.91 | 0.00 | 1.45 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 22 | 3 | 5 | 68.18 | 47.32 | 83.64 | 73.97 | -2.89 | 3.00 | 68.18 | 31.82 | 0.00 | 0.54 |  | too thin |
| time_1300-1500 | 20 | 5 | 4 | 65.00 | 43.29 | 81.88 | 78.16 | -7.84 | -1.95 | 65.00 | 35.00 | 0.00 | 1.34 |  | too thin |
| time_0945-1030 | 23 | 2 | 5 | 47.83 | 29.24 | 67.04 | 72.02 | -11.24 | -5.35 | 47.83 | 52.17 | 0.00 | 1.02 |  | too thin |
| time_1130-1300 | 22 | 3 | 5 | 54.55 | 34.66 | 73.08 | 76.21 | -11.84 | -5.95 | 54.55 | 45.45 | 0.00 | 0.37 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 85 | 0 | 17 | 56.47 | 45.88 | 66.50 | 71.44 | -6.81 | 0.00 | 56.47 | 43.53 | 0.00 | 0.67 |  | control |
| control_random_hiatr | 79 | 3 | 17 | 51.90 | 41.05 | 62.57 | 72.39 | -9.65 | 0.00 | 51.90 | 48.10 | 0.00 | 0.20 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 79 | 4 | 17 | 60.76 | 49.73 | 70.79 | 71.82 | -5.10 | 1.71 | 60.76 | 39.24 | 0.00 | 0.80 | 0.26 | no edge |
| dot_compressing_black | 85 | 0 | 17 | 60.00 | 49.37 | 69.76 | 73.92 | -6.94 | -0.13 | 60.00 | 40.00 | 0.00 | 0.86 | 0.50 | no edge |
| dot_fire_after_black | 19 | 2 | 12 | 57.89 | 36.28 | 76.86 | 75.99 | -9.80 | -2.98 | 57.89 | 36.84 | 5.26 | 1.41 | 0.71 | too thin |
| dot_compressing_hot | 80 | 3 | 17 | 51.25 | 40.49 | 61.89 | 73.28 | -10.55 | -3.74 | 50.00 | 48.75 | 1.25 | 1.06 | 0.71 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 71 | 2 | 17 | 52.11 | 40.69 | 63.32 | 73.70 | -10.67 | -1.02 | 52.11 | 47.89 | 0.00 | 0.26 | 0.72 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 83 | 2 | 17 | 57.83 | 47.09 | 67.88 | 71.62 | -6.31 | 0.50 | 57.83 | 42.17 | 0.00 | 0.75 | 0.39 | no edge |
| mom_run_2 | 81 | 4 | 17 | 58.02 | 47.15 | 68.17 | 71.98 | -6.48 | 0.34 | 58.02 | 41.98 | 0.00 | 0.82 | 0.34 | no edge |
| mom_run_1 | 77 | 5 | 16 | 57.14 | 46.01 | 67.60 | 73.59 | -7.99 | -1.18 | 55.84 | 42.86 | 1.30 | 1.00 | 0.44 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 81 | 4 | 17 | 56.79 | 45.94 | 67.03 | 71.19 | -6.50 | 0.31 | 56.79 | 43.21 | 0.00 | 0.64 | 0.38 | no edge |
| score_setup_70 | 81 | 4 | 17 | 54.32 | 43.52 | 64.73 | 70.97 | -7.46 | -0.65 | 54.32 | 45.68 | 0.00 | 0.74 | 0.46 | no edge |
| score_85 | 79 | 5 | 16 | 53.16 | 42.27 | 63.76 | 71.62 | -8.45 | -1.64 | 53.16 | 46.84 | 0.00 | 0.56 | 0.53 | no edge |
| score_92 | 67 | 5 | 15 | 50.75 | 39.06 | 62.35 | 72.05 | -9.91 | -3.10 | 50.75 | 49.25 | 0.00 | 0.37 | 0.57 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 82 | 3 | 17 | 57.32 | 46.52 | 67.46 | 72.22 | -6.97 | -0.16 | 57.32 | 42.68 | 0.00 | 0.98 | 0.44 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 80 | 5 | 16 | 70.00 | 59.23 | 78.94 | 75.83 | -3.14 | 3.68 | 70.00 | 30.00 | 0.00 | 1.22 | 0.15 | no edge |
| time_1030-1130 | 82 | 3 | 17 | 59.76 | 48.94 | 69.70 | 72.75 | -6.20 | 0.62 | 59.76 | 40.24 | 0.00 | 0.41 | 0.33 | no edge |
| time_1130-1300 | 82 | 3 | 17 | 58.54 | 47.73 | 68.58 | 74.29 | -7.96 | -1.15 | 58.54 | 40.24 | 1.22 | 0.87 | 0.51 | no edge |
| time_0945-1030 | 81 | 2 | 17 | 48.15 | 37.60 | 58.86 | 73.36 | -12.30 | -5.49 | 48.15 | 51.85 | 0.00 | 0.63 | 0.81 | no edge |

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
| 2026-12-02 | 699 | 699 | 699 | 0 |
| 2026-12-03 | 582 | 582 | 582 | 0 |
| 2026-12-04 | 680 | 680 | 680 | 0 |
| 2026-12-07 | 690 | 690 | 690 | 0 |
| 2026-12-08 | 718 | 718 | 718 | 0 |
| 2026-12-09 | 696 | 696 | 696 | 0 |
| 2026-12-10 | 719 | 719 | 719 | 0 |
| 2026-12-11 | 675 | 675 | 675 | 0 |
| 2026-12-14 | 671 | 670 | 670 | 0 |
| 2026-12-15 | 689 | 689 | 689 | 0 |
