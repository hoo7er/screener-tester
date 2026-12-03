# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-12-03** | 41 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 53 | 2 | 11 | 52.83 | 39.66 | 65.62 | 72.23 | -9.08 | 0.00 | 52.83 | 45.28 | 1.89 | 0.34 |  | control |
| control_random_hiatr | 52 | 0 | 11 | 51.92 | 38.69 | 64.90 | 74.02 | -11.06 | 0.00 | 51.92 | 48.08 | 0.00 | 0.04 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 14 | 0 | 9 | 71.43 | 45.35 | 88.28 | 71.78 | -0.16 | 8.92 | 71.43 | 28.57 | 0.00 | 0.20 | 0.08 | too thin |
| dot_compressing_black | 53 | 2 | 11 | 67.92 | 54.52 | 78.91 | 75.76 | -4.20 | 4.88 | 67.92 | 32.08 | 0.00 | 0.37 | 0.15 | no edge |
| dot_fire_after_hot | 51 | 2 | 11 | 58.82 | 45.17 | 71.25 | 75.00 | -8.41 | 0.67 | 58.82 | 41.18 | 0.00 | 0.24 | 0.42 | no edge |
| dot_compressing_hot | 50 | 3 | 11 | 48.00 | 34.80 | 61.49 | 75.82 | -13.78 | -4.70 | 44.00 | 52.00 | 4.00 | 0.47 | 0.62 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 44 | 0 | 11 | 50.00 | 35.83 | 64.17 | 72.44 | -10.58 | 0.47 | 50.00 | 50.00 | 0.00 | 0.04 | 0.42 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 51 | 4 | 11 | 60.78 | 47.08 | 72.97 | 74.18 | -6.75 | 2.34 | 60.78 | 39.22 | 0.00 | 0.27 | 0.28 | no edge |
| mom_run_1 | 50 | 2 | 11 | 60.00 | 46.18 | 72.39 | 76.87 | -8.93 | 0.15 | 56.00 | 40.00 | 4.00 | 0.47 | 0.46 | no edge |
| mom_run_2 | 53 | 2 | 11 | 50.94 | 37.88 | 63.88 | 73.11 | -10.71 | -1.63 | 50.94 | 49.06 | 0.00 | 0.32 | 0.63 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 53 | 1 | 11 | 54.72 | 41.45 | 67.34 | 75.18 | -10.72 | -1.64 | 54.72 | 45.28 | 0.00 | 0.26 | 0.55 | no edge |
| score_70 | 53 | 2 | 11 | 50.94 | 37.88 | 63.88 | 74.36 | -11.88 | -2.80 | 50.94 | 49.06 | 0.00 | 0.24 | 0.62 | no edge |
| score_setup_70 | 53 | 2 | 11 | 50.94 | 37.88 | 63.88 | 74.68 | -12.19 | -3.11 | 50.94 | 49.06 | 0.00 | 0.28 | 0.65 | no edge |
| score_92 | 45 | 0 | 10 | 48.89 | 34.96 | 63.00 | 75.75 | -14.40 | -5.32 | 48.89 | 51.11 | 0.00 | 0.13 | 0.72 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 53 | 2 | 11 | 58.49 | 45.09 | 70.74 | 74.62 | -8.27 | 0.82 | 58.49 | 41.51 | 0.00 | 0.27 | 0.40 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 51 | 4 | 11 | 70.59 | 57.00 | 81.29 | 76.88 | -3.56 | 5.53 | 66.67 | 31.37 | 1.96 | 0.65 | 0.18 | no edge |
| time_1130-1300 | 55 | 0 | 11 | 61.82 | 48.61 | 73.48 | 74.88 | -6.76 | 2.32 | 61.82 | 36.36 | 1.82 | 0.50 | 0.32 | no edge |
| time_1030-1130 | 55 | 0 | 11 | 54.55 | 41.52 | 66.97 | 75.40 | -11.02 | -1.94 | 54.55 | 45.45 | 0.00 | 0.21 | 0.56 | no edge |
| time_0945-1030 | 49 | 4 | 11 | 51.02 | 37.47 | 64.43 | 75.91 | -13.44 | -4.35 | 51.02 | 48.98 | 0.00 | 0.22 | 0.68 | no edge |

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

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 52 | 3 | 11 | 59.62 | 46.07 | 71.84 | 71.40 | -5.35 | 0.00 | 59.62 | 40.38 | 0.00 | 0.74 |  | control |
| control_random_hiatr | 52 | 0 | 11 | 53.85 | 40.50 | 66.66 | 73.25 | -9.43 | 0.00 | 53.85 | 46.15 | 0.00 | 0.17 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 11 | 3 | 7 | 72.73 | 43.43 | 90.25 | 77.86 | -3.01 | 2.34 | 72.73 | 27.27 | 0.00 | 0.75 |  | too thin |
| dot_fire_after_hot | 48 | 5 | 11 | 58.33 | 44.28 | 71.15 | 71.98 | -6.33 | -0.98 | 58.33 | 41.67 | 0.00 | 0.64 | 0.64 | no edge |
| dot_compressing_black | 51 | 4 | 11 | 58.82 | 45.17 | 71.25 | 73.43 | -7.14 | -1.79 | 58.82 | 41.18 | 0.00 | 0.65 | 0.55 | no edge |
| dot_compressing_hot | 46 | 7 | 11 | 56.52 | 42.25 | 69.79 | 72.95 | -7.90 | -2.54 | 56.52 | 43.48 | 0.00 | 0.77 | 0.57 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 41 | 3 | 11 | 51.22 | 36.48 | 65.75 | 73.86 | -11.26 | -1.83 | 51.22 | 48.78 | 0.00 | 0.23 | 0.79 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_1 | 46 | 6 | 11 | 67.39 | 52.97 | 79.13 | 73.96 | -3.28 | 2.07 | 67.39 | 32.61 | 0.00 | 0.76 | 0.36 | no edge |
| mom_run_2 | 49 | 6 | 11 | 63.27 | 49.27 | 75.34 | 71.50 | -3.76 | 1.60 | 63.27 | 36.73 | 0.00 | 0.62 | 0.52 | no edge |
| mom_run_3plus | 49 | 6 | 10 | 55.10 | 41.31 | 68.15 | 71.33 | -7.36 | -2.00 | 55.10 | 44.90 | 0.00 | 0.62 | 0.65 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 51 | 4 | 11 | 56.86 | 43.27 | 69.50 | 71.75 | -6.85 | -1.50 | 56.86 | 43.14 | 0.00 | 0.62 | 0.73 | no edge |
| score_setup_70 | 51 | 4 | 11 | 54.90 | 41.38 | 67.73 | 71.36 | -7.47 | -2.12 | 54.90 | 45.10 | 0.00 | 0.63 | 0.69 | no edge |
| score_85 | 52 | 2 | 11 | 53.85 | 40.50 | 66.66 | 71.61 | -8.14 | -2.78 | 53.85 | 46.15 | 0.00 | 0.62 | 0.68 | no edge |
| score_92 | 45 | 0 | 10 | 48.89 | 34.96 | 63.00 | 72.01 | -10.74 | -5.39 | 48.89 | 51.11 | 0.00 | 0.42 | 0.75 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 50 | 5 | 11 | 58.00 | 44.23 | 70.63 | 73.69 | -7.75 | -2.39 | 58.00 | 42.00 | 0.00 | 0.72 | 0.78 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 48 | 7 | 10 | 72.92 | 59.00 | 83.43 | 74.50 | -0.81 | 4.55 | 72.92 | 27.08 | 0.00 | 1.07 | 0.19 | no edge |
| time_1130-1300 | 49 | 6 | 11 | 61.22 | 47.25 | 73.57 | 74.27 | -6.59 | -1.24 | 61.22 | 38.78 | 0.00 | 0.85 | 0.56 | no edge |
| time_1030-1130 | 53 | 2 | 11 | 56.60 | 43.27 | 69.05 | 72.56 | -7.56 | -2.21 | 56.60 | 43.40 | 0.00 | 0.37 | 0.72 | no edge |
| time_0945-1030 | 48 | 5 | 10 | 45.83 | 32.58 | 59.71 | 74.29 | -14.39 | -9.03 | 45.83 | 54.17 | 0.00 | 0.53 | 0.84 | no edge |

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
| 2026-11-19 | 679 | 679 | 679 | 0 |
| 2026-11-20 | 656 | 656 | 656 | 0 |
| 2026-11-23 | 266 | 265 | 265 | 0 |
| 2026-11-24 | 650 | 650 | 650 | 0 |
| 2026-11-25 | 662 | 661 | 661 | 0 |
| 2026-11-27 | 639 | 639 | 639 | 0 |
| 2026-11-30 | 679 | 679 | 679 | 0 |
| 2026-12-01 | 685 | 685 | 685 | 0 |
| 2026-12-02 | 699 | 699 | 699 | 0 |
| 2026-12-03 | 582 | 582 | 582 | 0 |
