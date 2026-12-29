# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-12-29** | 59 entry days (Mon-Thu only) | 19 variants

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
| control_random_hiatr | 134 | 1 | 29 | 61.19 | 52.74 | 69.02 | 74.68 | -6.93 | 0.00 | 61.19 | 38.81 | 0.00 | 0.25 |  | control |
| control_random | 129 | 4 | 28 | 54.26 | 45.67 | 62.61 | 72.54 | -8.65 | 0.00 | 54.26 | 43.41 | 2.33 | 0.51 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 127 | 6 | 29 | 63.78 | 55.13 | 71.62 | 73.65 | -4.87 | 3.78 | 63.78 | 33.86 | 2.36 | 0.60 | 0.05 | no edge |
| dot_fire_after_hot | 125 | 5 | 29 | 61.60 | 52.85 | 69.66 | 73.87 | -6.11 | 2.54 | 61.60 | 37.60 | 0.80 | 0.40 | 0.12 | no edge |
| dot_fire_after_black | 33 | 2 | 20 | 51.52 | 35.22 | 67.50 | 74.22 | -11.45 | -2.80 | 51.52 | 48.48 | 0.00 | 0.37 | 0.53 | no edge |
| dot_compressing_hot | 126 | 3 | 28 | 48.41 | 39.86 | 57.06 | 75.18 | -13.36 | -4.72 | 46.03 | 50.79 | 3.17 | 0.62 | 0.85 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 108 | 2 | 27 | 57.41 | 47.99 | 66.32 | 74.28 | -8.53 | -1.60 | 57.41 | 42.59 | 0.00 | 0.18 | 0.57 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 133 | 4 | 29 | 55.64 | 47.16 | 63.81 | 73.08 | -8.42 | 0.23 | 55.64 | 42.86 | 1.50 | 0.52 | 0.52 | no edge |
| mom_run_2 | 123 | 7 | 28 | 52.85 | 44.07 | 61.45 | 71.72 | -8.94 | -0.29 | 52.03 | 46.34 | 1.63 | 0.49 | 0.58 | no edge |
| mom_run_1 | 117 | 5 | 26 | 52.99 | 44.00 | 61.80 | 74.83 | -11.33 | -2.68 | 50.43 | 47.01 | 2.56 | 0.61 | 0.61 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 127 | 4 | 29 | 59.06 | 50.36 | 67.22 | 74.73 | -8.28 | 0.37 | 58.27 | 41.73 | 0.00 | 0.40 | 0.37 | no edge |
| score_92 | 104 | 2 | 26 | 56.73 | 47.14 | 65.85 | 73.46 | -8.47 | 0.18 | 55.77 | 43.27 | 0.96 | 0.26 | 0.31 | no edge |
| score_70 | 134 | 3 | 29 | 52.99 | 44.57 | 61.23 | 74.18 | -10.67 | -2.02 | 52.99 | 47.01 | 0.00 | 0.39 | 0.63 | no edge |
| score_setup_70 | 134 | 3 | 29 | 51.49 | 43.11 | 59.79 | 74.16 | -11.40 | -2.75 | 51.49 | 47.76 | 0.75 | 0.42 | 0.70 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 132 | 4 | 28 | 55.30 | 46.79 | 63.52 | 73.69 | -9.09 | -0.44 | 55.30 | 42.42 | 2.27 | 0.51 | 0.55 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 123 | 6 | 26 | 70.73 | 62.16 | 78.05 | 76.96 | -3.53 | 5.12 | 67.48 | 30.89 | 1.63 | 0.71 | 0.08 | no edge |
| time_1130-1300 | 127 | 3 | 28 | 58.27 | 49.57 | 66.48 | 70.20 | -5.61 | 3.04 | 56.69 | 40.16 | 3.15 | 0.61 | 0.14 | no edge |
| time_1030-1130 | 132 | 5 | 29 | 59.85 | 51.32 | 67.82 | 73.50 | -7.08 | 1.56 | 58.33 | 40.91 | 0.76 | 0.38 | 0.25 | no edge |
| time_0945-1030 | 130 | 2 | 29 | 55.38 | 46.81 | 63.65 | 73.60 | -8.97 | -0.32 | 55.38 | 43.08 | 1.54 | 0.42 | 0.55 | no edge |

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
| control_random | 120 | 13 | 28 | 59.17 | 50.22 | 67.54 | 71.42 | -5.58 | 0.00 | 59.17 | 40.83 | 0.00 | 0.83 |  | control |
| control_random_hiatr | 130 | 5 | 29 | 57.69 | 49.10 | 65.84 | 72.55 | -7.04 | 0.00 | 57.69 | 42.31 | 0.00 | 0.45 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 122 | 8 | 29 | 60.66 | 51.79 | 68.87 | 72.07 | -5.31 | 0.27 | 60.66 | 39.34 | 0.00 | 0.83 | 0.54 | no edge |
| dot_compressing_black | 121 | 12 | 29 | 61.16 | 52.26 | 69.37 | 73.43 | -6.00 | -0.43 | 61.16 | 38.84 | 0.00 | 0.96 | 0.38 | no edge |
| dot_compressing_hot | 118 | 11 | 28 | 51.69 | 42.77 | 60.51 | 73.51 | -10.59 | -5.02 | 50.85 | 48.31 | 0.85 | 1.28 | 0.84 | no edge |
| dot_fire_after_black | 31 | 4 | 19 | 45.16 | 29.16 | 62.23 | 73.14 | -13.54 | -7.97 | 45.16 | 51.61 | 3.23 | 1.32 | 0.86 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 105 | 5 | 27 | 55.24 | 45.71 | 64.40 | 74.14 | -9.50 | -2.47 | 55.24 | 44.76 | 0.00 | 0.39 | 0.78 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 126 | 11 | 29 | 55.56 | 46.84 | 63.94 | 71.34 | -7.16 | -1.58 | 55.56 | 44.44 | 0.00 | 0.89 | 0.68 | no edge |
| mom_run_2 | 117 | 13 | 27 | 58.12 | 49.06 | 66.66 | 73.21 | -7.32 | -1.75 | 58.12 | 41.88 | 0.00 | 1.03 | 0.49 | no edge |
| mom_run_1 | 113 | 9 | 26 | 54.87 | 45.68 | 63.73 | 74.21 | -9.67 | -4.09 | 53.98 | 45.13 | 0.88 | 1.09 | 0.79 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 130 | 7 | 29 | 54.62 | 46.05 | 62.92 | 72.05 | -8.11 | -2.54 | 54.62 | 45.38 | 0.00 | 0.83 | 0.68 | no edge |
| score_92 | 99 | 7 | 25 | 54.55 | 44.75 | 64.00 | 73.00 | -8.89 | -3.31 | 54.55 | 45.45 | 0.00 | 0.57 | 0.63 | no edge |
| score_85 | 123 | 8 | 29 | 53.66 | 44.87 | 62.23 | 72.52 | -8.92 | -3.35 | 53.66 | 46.34 | 0.00 | 0.71 | 0.75 | no edge |
| score_setup_70 | 130 | 7 | 29 | 52.31 | 43.78 | 60.70 | 71.97 | -9.12 | -3.54 | 52.31 | 47.69 | 0.00 | 0.93 | 0.77 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 125 | 11 | 28 | 56.80 | 48.04 | 65.15 | 72.19 | -7.20 | -1.62 | 56.80 | 43.20 | 0.00 | 1.11 | 0.66 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 121 | 8 | 26 | 66.94 | 58.15 | 74.69 | 75.13 | -4.28 | 1.29 | 66.94 | 33.06 | 0.00 | 1.25 | 0.32 | no edge |
| time_1030-1130 | 131 | 6 | 29 | 60.31 | 51.75 | 68.28 | 72.39 | -5.69 | -0.11 | 60.31 | 39.69 | 0.00 | 0.68 | 0.27 | no edge |
| time_1130-1300 | 116 | 14 | 27 | 58.62 | 49.52 | 67.17 | 73.87 | -7.58 | -2.01 | 58.62 | 40.52 | 0.86 | 1.00 | 0.70 | no edge |
| time_0945-1030 | 125 | 7 | 29 | 51.20 | 42.53 | 59.80 | 72.45 | -10.03 | -4.45 | 51.20 | 48.80 | 0.00 | 0.88 | 0.86 | no edge |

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
| 2026-12-15 | 689 | 689 | 689 | 0 |
| 2026-12-16 | 713 | 713 | 713 | 0 |
| 2026-12-17 | 643 | 643 | 643 | 0 |
| 2026-12-18 | 657 | 657 | 657 | 0 |
| 2026-12-21 | 685 | 683 | 683 | 0 |
| 2026-12-22 | 573 | 573 | 573 | 0 |
| 2026-12-23 | 751 | 751 | 751 | 0 |
| 2026-12-24 | 683 | 683 | 683 | 0 |
| 2026-12-28 | 701 | 701 | 701 | 0 |
| 2026-12-29 | 717 | 717 | 717 | 0 |
