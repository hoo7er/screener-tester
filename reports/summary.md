# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-12-17** | 49 entry days (Mon-Thu only) | 19 variants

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
| control_random | 34 | 1 | 7 | 58.82 | 42.22 | 73.63 | 72.70 | -6.61 | 0.00 | 58.82 | 41.18 | 0.00 | 0.23 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 32 | 1 | 7 | 75.00 | 57.89 | 86.75 | 70.84 | 1.86 | 8.46 | 75.00 | 25.00 | 0.00 | 0.25 |  | too thin |
| dot_fire_after_hot | 34 | 1 | 7 | 67.65 | 50.84 | 80.87 | 71.66 | -1.84 | 4.76 | 67.65 | 29.41 | 2.94 | 0.23 |  | too thin |
| dot_fire_after_black | 8 | 0 | 4 | 50.00 | 21.52 | 78.48 | 73.35 | -11.39 | -4.79 | 50.00 | 50.00 | 0.00 | 0.30 |  | too thin |
| dot_compressing_hot | 32 | 3 | 7 | 50.00 | 33.63 | 66.37 | 74.38 | -12.37 | -5.76 | 50.00 | 50.00 | 0.00 | 0.27 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 34 | 0 | 7 | 70.59 | 53.83 | 83.17 | 73.48 | -1.42 | -0.97 | 70.59 | 29.41 | 0.00 | 0.08 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_2 | 34 | 1 | 7 | 55.88 | 39.45 | 71.12 | 70.51 | -6.45 | 0.16 | 55.88 | 44.12 | 0.00 | 0.27 |  | too thin |
| mom_run_3plus | 34 | 1 | 7 | 58.82 | 42.22 | 73.63 | 72.83 | -6.70 | -0.10 | 58.82 | 38.24 | 2.94 | 0.32 |  | too thin |
| mom_run_1 | 31 | 4 | 7 | 48.39 | 31.97 | 65.16 | 72.46 | -11.36 | -4.76 | 48.39 | 51.61 | 0.00 | 0.27 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 30 | 1 | 7 | 60.00 | 42.32 | 75.41 | 72.66 | -6.02 | 0.58 | 60.00 | 40.00 | 0.00 | 0.19 |  | too thin |
| score_85 | 34 | 1 | 7 | 64.71 | 47.91 | 78.51 | 76.07 | -6.17 | 0.43 | 64.71 | 35.29 | 0.00 | 0.15 |  | too thin |
| score_70 | 34 | 1 | 7 | 52.94 | 36.74 | 68.55 | 73.37 | -9.97 | -3.37 | 52.94 | 47.06 | 0.00 | 0.18 |  | too thin |
| score_setup_70 | 34 | 1 | 7 | 50.00 | 34.07 | 65.93 | 73.33 | -11.37 | -4.76 | 50.00 | 47.06 | 2.94 | 0.24 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 34 | 1 | 7 | 55.88 | 39.45 | 71.12 | 71.85 | -7.37 | -0.77 | 55.88 | 41.18 | 2.94 | 0.22 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 30 | 5 | 6 | 73.33 | 55.55 | 85.82 | 71.17 | 0.98 | 7.58 | 66.67 | 30.00 | 3.33 | 0.46 |  | too thin |
| time_1030-1130 | 34 | 1 | 7 | 67.65 | 50.84 | 80.87 | 72.11 | -2.08 | 4.53 | 67.65 | 32.35 | 0.00 | 0.17 |  | too thin |
| time_0945-1030 | 34 | 1 | 7 | 64.71 | 47.91 | 78.51 | 70.78 | -2.70 | 3.90 | 64.71 | 29.41 | 5.88 | 0.34 |  | too thin |
| time_1130-1300 | 32 | 3 | 7 | 56.25 | 39.33 | 71.83 | 70.14 | -6.05 | 0.56 | 56.25 | 43.75 | 0.00 | 0.15 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random_hiatr | 92 | 0 | 19 | 60.87 | 50.65 | 70.21 | 74.40 | -6.87 | 0.00 | 60.87 | 39.13 | 0.00 | 0.07 |  | control |
| control_random | 94 | 1 | 19 | 53.19 | 43.18 | 62.95 | 72.12 | -8.82 | 0.00 | 53.19 | 45.74 | 1.06 | 0.29 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 92 | 1 | 19 | 66.30 | 56.17 | 75.14 | 73.21 | -3.35 | 5.47 | 66.30 | 32.61 | 1.09 | 0.38 | 0.05 | no edge |
| dot_fire_after_black | 23 | 0 | 13 | 60.87 | 40.79 | 77.84 | 72.86 | -5.75 | 3.08 | 60.87 | 39.13 | 0.00 | 0.27 | 0.13 | too thin |
| dot_fire_after_hot | 92 | 1 | 19 | 61.96 | 51.75 | 71.21 | 73.80 | -5.87 | 2.95 | 61.96 | 36.96 | 1.09 | 0.23 | 0.18 | no edge |
| dot_compressing_hot | 90 | 3 | 19 | 46.67 | 36.71 | 56.90 | 74.99 | -14.06 | -5.24 | 44.44 | 53.33 | 2.22 | 0.41 | 0.84 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 83 | 0 | 19 | 57.83 | 47.09 | 67.88 | 73.24 | -7.49 | -0.61 | 57.83 | 42.17 | 0.00 | 0.06 | 0.54 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 94 | 1 | 19 | 59.57 | 49.47 | 68.93 | 73.74 | -7.02 | 1.81 | 59.57 | 39.36 | 1.06 | 0.29 | 0.34 | no edge |
| mom_run_2 | 94 | 1 | 19 | 53.19 | 43.18 | 62.95 | 72.42 | -9.06 | -0.24 | 53.19 | 46.81 | 0.00 | 0.29 | 0.51 | no edge |
| mom_run_1 | 88 | 4 | 19 | 54.55 | 44.17 | 64.54 | 74.84 | -10.10 | -1.28 | 52.27 | 45.45 | 2.27 | 0.39 | 0.50 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 93 | 1 | 19 | 59.14 | 48.98 | 68.57 | 75.40 | -8.59 | 0.23 | 59.14 | 40.86 | 0.00 | 0.22 | 0.48 | no edge |
| score_70 | 94 | 1 | 19 | 53.19 | 43.18 | 62.95 | 74.15 | -10.54 | -1.72 | 53.19 | 46.81 | 0.00 | 0.21 | 0.62 | no edge |
| score_92 | 79 | 1 | 18 | 53.16 | 42.27 | 63.76 | 74.65 | -11.02 | -2.20 | 53.16 | 46.84 | 0.00 | 0.15 | 0.59 | no edge |
| score_setup_70 | 94 | 1 | 19 | 52.13 | 42.15 | 61.94 | 74.14 | -11.07 | -2.25 | 52.13 | 46.81 | 1.06 | 0.26 | 0.67 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 94 | 1 | 19 | 55.32 | 45.26 | 64.96 | 73.52 | -8.94 | -0.11 | 55.32 | 43.62 | 1.06 | 0.25 | 0.50 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 90 | 5 | 18 | 73.33 | 63.38 | 81.38 | 75.38 | -1.08 | 7.74 | 68.89 | 28.89 | 2.22 | 0.62 | 0.02 | no edge |
| time_1130-1300 | 92 | 3 | 19 | 61.96 | 51.75 | 71.21 | 73.22 | -5.47 | 3.36 | 61.96 | 36.96 | 1.09 | 0.37 | 0.19 | no edge |
| time_1030-1130 | 94 | 1 | 19 | 60.64 | 50.53 | 69.91 | 74.67 | -7.20 | 1.62 | 60.64 | 39.36 | 0.00 | 0.19 | 0.36 | no edge |
| time_0945-1030 | 92 | 1 | 19 | 59.78 | 49.57 | 69.22 | 74.50 | -7.51 | 1.32 | 59.78 | 38.04 | 2.17 | 0.25 | 0.40 | no edge |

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
| control_random | 34 | 1 | 7 | 61.76 | 45.04 | 76.10 | 69.53 | -3.31 | 0.00 | 61.76 | 38.24 | 0.00 | 0.40 |  | control |
| control_random_hiatr | 34 | 1 | 7 | 55.88 | 39.45 | 71.12 | 73.42 | -8.58 | 0.00 | 55.88 | 44.12 | 0.00 | 0.21 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 31 | 2 | 7 | 70.97 | 53.41 | 83.90 | 77.29 | -3.62 | -0.30 | 70.97 | 29.03 | 0.00 | 0.87 |  | too thin |
| dot_fire_after_hot | 34 | 1 | 7 | 61.76 | 45.04 | 76.10 | 72.14 | -4.84 | -1.53 | 61.76 | 38.24 | 0.00 | 0.93 |  | too thin |
| dot_fire_after_black | 8 | 0 | 4 | 62.50 | 30.57 | 86.32 | 79.44 | -10.71 | -7.40 | 62.50 | 37.50 | 0.00 | 0.68 |  | too thin |
| dot_compressing_hot | 30 | 5 | 6 | 46.67 | 30.23 | 63.86 | 74.71 | -14.42 | -11.11 | 46.67 | 53.33 | 0.00 | 0.98 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 34 | 0 | 7 | 67.65 | 50.84 | 80.87 | 74.48 | -3.48 | 5.10 | 67.65 | 32.35 | 0.00 | 0.29 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 34 | 1 | 7 | 58.82 | 42.22 | 73.63 | 72.76 | -6.65 | -3.34 | 58.82 | 41.18 | 0.00 | 0.87 |  | too thin |
| mom_run_2 | 31 | 4 | 7 | 54.84 | 37.77 | 70.84 | 75.27 | -10.74 | -7.42 | 54.84 | 45.16 | 0.00 | 0.96 |  | too thin |
| mom_run_1 | 30 | 5 | 6 | 40.00 | 24.59 | 57.68 | 75.04 | -18.25 | -14.93 | 40.00 | 60.00 | 0.00 | 0.91 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 30 | 1 | 7 | 53.33 | 36.14 | 69.77 | 72.25 | -8.86 | -5.55 | 53.33 | 46.67 | 0.00 | 0.40 |  | too thin |
| score_70 | 34 | 1 | 7 | 52.94 | 36.74 | 68.55 | 73.47 | -10.06 | -6.75 | 52.94 | 47.06 | 0.00 | 0.74 |  | too thin |
| score_setup_70 | 34 | 1 | 7 | 47.06 | 31.45 | 63.26 | 72.61 | -12.13 | -8.82 | 47.06 | 52.94 | 0.00 | 0.88 |  | too thin |
| score_85 | 34 | 1 | 7 | 47.06 | 31.45 | 63.26 | 74.07 | -13.55 | -10.23 | 47.06 | 52.94 | 0.00 | 0.42 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 34 | 1 | 7 | 55.88 | 39.45 | 71.12 | 71.64 | -7.23 | -3.91 | 55.88 | 44.12 | 0.00 | 1.15 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 33 | 2 | 7 | 69.70 | 52.66 | 82.62 | 73.29 | -1.75 | 1.57 | 69.70 | 30.30 | 0.00 | 0.50 |  | too thin |
| time_0945-1030 | 34 | 1 | 7 | 58.82 | 42.22 | 73.63 | 71.54 | -5.81 | -2.50 | 58.82 | 41.18 | 0.00 | 0.76 |  | too thin |
| time_1300-1500 | 30 | 5 | 6 | 63.33 | 45.51 | 78.13 | 76.42 | -7.21 | -3.90 | 63.33 | 36.67 | 0.00 | 1.07 |  | too thin |
| time_1130-1300 | 32 | 3 | 7 | 53.12 | 36.45 | 69.13 | 74.82 | -11.20 | -7.88 | 53.12 | 46.88 | 0.00 | 0.40 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 94 | 1 | 19 | 58.51 | 48.41 | 67.95 | 71.30 | -5.79 | 0.00 | 58.51 | 41.49 | 0.00 | 0.64 |  | control |
| control_random_hiatr | 91 | 1 | 19 | 53.85 | 43.66 | 63.72 | 72.86 | -9.11 | 0.00 | 53.85 | 46.15 | 0.00 | 0.21 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 92 | 1 | 19 | 60.87 | 50.65 | 70.21 | 71.88 | -5.09 | 0.70 | 60.87 | 39.13 | 0.00 | 0.76 | 0.44 | no edge |
| dot_compressing_black | 91 | 2 | 19 | 59.34 | 49.07 | 68.86 | 73.95 | -7.29 | -1.50 | 59.34 | 40.66 | 0.00 | 0.85 | 0.61 | no edge |
| dot_fire_after_black | 23 | 0 | 13 | 56.52 | 36.81 | 74.37 | 74.81 | -9.44 | -3.65 | 56.52 | 39.13 | 4.35 | 1.30 | 0.74 | too thin |
| dot_compressing_hot | 88 | 5 | 18 | 50.00 | 39.77 | 60.23 | 73.53 | -11.38 | -5.59 | 48.86 | 50.00 | 1.14 | 1.04 | 0.82 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 83 | 0 | 19 | 56.63 | 45.91 | 66.76 | 73.62 | -8.37 | 0.74 | 56.63 | 43.37 | 0.00 | 0.25 | 0.51 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 94 | 1 | 19 | 57.45 | 47.35 | 66.96 | 71.72 | -6.56 | -0.77 | 57.45 | 42.55 | 0.00 | 0.72 | 0.57 | no edge |
| mom_run_2 | 91 | 4 | 19 | 56.04 | 45.81 | 65.79 | 72.79 | -8.00 | -2.21 | 56.04 | 43.96 | 0.00 | 0.81 | 0.65 | no edge |
| mom_run_1 | 87 | 5 | 18 | 54.02 | 43.60 | 64.10 | 74.47 | -10.29 | -4.50 | 52.87 | 45.98 | 1.15 | 0.98 | 0.75 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 94 | 1 | 19 | 55.32 | 45.26 | 64.96 | 72.01 | -7.75 | -1.96 | 55.32 | 44.68 | 0.00 | 0.63 | 0.65 | no edge |
| score_setup_70 | 94 | 1 | 19 | 53.19 | 43.18 | 62.95 | 71.80 | -8.58 | -2.79 | 53.19 | 46.81 | 0.00 | 0.71 | 0.72 | no edge |
| score_92 | 79 | 1 | 18 | 51.90 | 41.05 | 62.57 | 72.00 | -9.33 | -3.54 | 51.90 | 48.10 | 0.00 | 0.39 | 0.73 | no edge |
| score_85 | 93 | 1 | 19 | 51.61 | 41.60 | 61.50 | 72.56 | -9.92 | -4.13 | 51.61 | 48.39 | 0.00 | 0.55 | 0.78 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 94 | 1 | 19 | 56.38 | 46.30 | 65.96 | 72.16 | -7.37 | -1.58 | 56.38 | 43.62 | 0.00 | 0.94 | 0.64 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 90 | 5 | 18 | 68.89 | 58.72 | 77.51 | 75.42 | -3.45 | 2.34 | 68.89 | 31.11 | 0.00 | 1.14 | 0.24 | no edge |
| time_1030-1130 | 93 | 2 | 19 | 61.29 | 51.13 | 70.55 | 72.65 | -5.40 | 0.39 | 61.29 | 38.71 | 0.00 | 0.41 | 0.42 | no edge |
| time_1130-1300 | 92 | 3 | 19 | 57.61 | 47.41 | 67.20 | 73.96 | -8.16 | -2.37 | 57.61 | 41.30 | 1.09 | 0.83 | 0.63 | no edge |
| time_0945-1030 | 92 | 1 | 19 | 52.17 | 42.09 | 62.09 | 73.17 | -10.17 | -4.38 | 52.17 | 47.83 | 0.00 | 0.58 | 0.80 | no edge |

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
| 2026-12-04 | 680 | 680 | 680 | 0 |
| 2026-12-07 | 690 | 690 | 690 | 0 |
| 2026-12-08 | 718 | 718 | 718 | 0 |
| 2026-12-09 | 696 | 696 | 696 | 0 |
| 2026-12-10 | 719 | 719 | 719 | 0 |
| 2026-12-11 | 675 | 675 | 675 | 0 |
| 2026-12-14 | 671 | 670 | 670 | 0 |
| 2026-12-15 | 689 | 689 | 689 | 0 |
| 2026-12-16 | 713 | 713 | 713 | 0 |
| 2026-12-17 | 643 | 643 | 643 | 0 |
