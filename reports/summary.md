# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-12-16** | 48 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test, real-time Schwab data only (primary)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random_hiatr | 30 | 0 | 6 | 70.00 | 52.12 | 83.34 | 75.14 | -2.69 | 0.00 | 70.00 | 30.00 | 0.00 | 0.11 |  | control |
| control_random | 30 | 0 | 6 | 53.33 | 36.14 | 69.77 | 72.70 | -9.22 | 0.00 | 53.33 | 46.67 | 0.00 | 0.25 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 29 | 1 | 6 | 72.41 | 54.28 | 85.30 | 70.84 | 0.70 | 9.92 | 72.41 | 27.59 | 0.00 | 0.23 |  | too thin |
| dot_fire_after_hot | 30 | 0 | 6 | 63.33 | 45.51 | 78.13 | 71.66 | -3.82 | 5.40 | 63.33 | 33.33 | 3.33 | 0.26 |  | too thin |
| dot_fire_after_black | 7 | 1 | 4 | 57.14 | 25.05 | 84.18 | 72.36 | -7.15 | 2.07 | 57.14 | 42.86 | 0.00 | 0.20 |  | too thin |
| dot_compressing_hot | 30 | 0 | 6 | 50.00 | 33.15 | 66.85 | 74.56 | -12.55 | -3.33 | 50.00 | 50.00 | 0.00 | 0.28 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 29 | 0 | 6 | 65.52 | 47.34 | 80.06 | 73.48 | -3.90 | -1.22 | 65.52 | 34.48 | 0.00 | 0.10 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_2 | 30 | 0 | 6 | 50.00 | 33.15 | 66.85 | 70.51 | -9.04 | 0.18 | 50.00 | 50.00 | 0.00 | 0.29 |  | too thin |
| mom_run_3plus | 30 | 0 | 6 | 53.33 | 36.14 | 69.77 | 72.83 | -9.33 | -0.11 | 53.33 | 43.33 | 3.33 | 0.36 |  | too thin |
| mom_run_1 | 30 | 0 | 6 | 46.67 | 30.23 | 63.86 | 72.46 | -12.18 | -2.96 | 46.67 | 53.33 | 0.00 | 0.27 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 28 | 0 | 6 | 57.14 | 39.07 | 73.49 | 72.66 | -7.38 | 1.84 | 57.14 | 42.86 | 0.00 | 0.20 |  | too thin |
| score_85 | 30 | 0 | 6 | 60.00 | 42.32 | 75.41 | 76.07 | -8.73 | 0.49 | 60.00 | 40.00 | 0.00 | 0.17 |  | too thin |
| score_70 | 30 | 0 | 6 | 46.67 | 30.23 | 63.86 | 73.37 | -13.03 | -3.81 | 46.67 | 53.33 | 0.00 | 0.20 |  | too thin |
| score_setup_70 | 30 | 0 | 6 | 43.33 | 27.38 | 60.80 | 73.33 | -14.62 | -5.40 | 43.33 | 53.33 | 3.33 | 0.27 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 30 | 0 | 6 | 50.00 | 33.15 | 66.85 | 71.85 | -10.09 | -0.87 | 50.00 | 46.67 | 3.33 | 0.24 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 30 | 0 | 6 | 73.33 | 55.55 | 85.82 | 71.17 | 0.98 | 10.20 | 66.67 | 30.00 | 3.33 | 0.46 |  | too thin |
| time_1030-1130 | 29 | 1 | 6 | 65.52 | 47.34 | 80.06 | 70.17 | -2.03 | 7.19 | 65.52 | 34.48 | 0.00 | 0.17 |  | too thin |
| time_0945-1030 | 30 | 0 | 6 | 60.00 | 42.32 | 75.41 | 70.78 | -4.79 | 4.43 | 60.00 | 33.33 | 6.67 | 0.38 |  | too thin |
| time_1130-1300 | 30 | 0 | 6 | 53.33 | 36.14 | 69.77 | 70.14 | -7.32 | 1.90 | 53.33 | 46.67 | 0.00 | 0.16 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random_hiatr | 87 | 0 | 18 | 58.62 | 48.12 | 68.39 | 74.40 | -8.02 | 0.00 | 58.62 | 41.38 | 0.00 | 0.08 |  | control |
| control_random | 90 | 0 | 18 | 51.11 | 40.95 | 61.18 | 72.12 | -9.79 | 0.00 | 51.11 | 47.78 | 1.11 | 0.30 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 89 | 1 | 18 | 65.17 | 54.83 | 74.25 | 73.21 | -3.90 | 5.89 | 65.17 | 33.71 | 1.12 | 0.38 | 0.06 | no edge |
| dot_fire_after_black | 22 | 1 | 13 | 63.64 | 42.95 | 80.27 | 72.42 | -4.14 | 5.65 | 63.64 | 36.36 | 0.00 | 0.23 | 0.09 | too thin |
| dot_fire_after_hot | 88 | 0 | 18 | 60.23 | 49.78 | 69.82 | 73.80 | -6.73 | 3.06 | 60.23 | 38.64 | 1.14 | 0.24 | 0.17 | no edge |
| dot_compressing_hot | 88 | 0 | 18 | 46.59 | 36.53 | 56.94 | 75.07 | -14.16 | -4.37 | 44.32 | 53.41 | 2.27 | 0.41 | 0.79 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 78 | 0 | 18 | 55.13 | 44.11 | 65.67 | 73.24 | -8.80 | -0.78 | 55.13 | 44.87 | 0.00 | 0.07 | 0.56 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 90 | 0 | 18 | 57.78 | 47.46 | 67.46 | 73.74 | -7.91 | 1.89 | 57.78 | 41.11 | 1.11 | 0.30 | 0.33 | no edge |
| mom_run_2 | 90 | 0 | 18 | 51.11 | 40.95 | 61.18 | 72.42 | -10.04 | -0.25 | 51.11 | 48.89 | 0.00 | 0.30 | 0.52 | no edge |
| mom_run_1 | 87 | 0 | 18 | 54.02 | 43.60 | 64.10 | 74.85 | -10.37 | -0.58 | 51.72 | 45.98 | 2.30 | 0.39 | 0.50 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 89 | 0 | 18 | 57.30 | 46.93 | 67.07 | 75.40 | -9.56 | 0.23 | 57.30 | 42.70 | 0.00 | 0.23 | 0.49 | no edge |
| score_70 | 90 | 0 | 18 | 51.11 | 40.95 | 61.18 | 74.15 | -11.59 | -1.79 | 51.11 | 48.89 | 0.00 | 0.22 | 0.63 | no edge |
| score_92 | 77 | 0 | 17 | 51.95 | 40.96 | 62.75 | 74.65 | -11.64 | -1.85 | 51.95 | 48.05 | 0.00 | 0.15 | 0.59 | no edge |
| score_setup_70 | 90 | 0 | 18 | 50.00 | 39.88 | 60.12 | 74.14 | -12.14 | -2.35 | 50.00 | 48.89 | 1.11 | 0.27 | 0.67 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 90 | 0 | 18 | 53.33 | 43.10 | 63.29 | 73.52 | -9.91 | -0.12 | 53.33 | 45.56 | 1.11 | 0.26 | 0.51 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 90 | 0 | 18 | 73.33 | 63.38 | 81.38 | 75.38 | -1.08 | 8.71 | 68.89 | 28.89 | 2.22 | 0.62 | 0.02 | no edge |
| time_1130-1300 | 90 | 0 | 18 | 61.11 | 50.78 | 70.53 | 73.22 | -5.88 | 3.92 | 61.11 | 37.78 | 1.11 | 0.37 | 0.18 | no edge |
| time_1030-1130 | 89 | 1 | 18 | 59.55 | 49.16 | 69.15 | 74.32 | -7.47 | 2.32 | 59.55 | 40.45 | 0.00 | 0.19 | 0.30 | no edge |
| time_0945-1030 | 88 | 0 | 18 | 57.95 | 47.52 | 67.72 | 74.50 | -8.44 | 1.35 | 57.95 | 39.77 | 2.27 | 0.26 | 0.40 | no edge |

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
| control_random | 28 | 2 | 6 | 57.14 | 39.07 | 73.49 | 69.66 | -5.36 | 0.00 | 57.14 | 42.86 | 0.00 | 0.39 |  | control |
| control_random_hiatr | 30 | 0 | 6 | 53.33 | 36.14 | 69.77 | 73.66 | -10.03 | 0.00 | 53.33 | 46.67 | 0.00 | 0.22 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 26 | 4 | 6 | 73.08 | 53.92 | 86.30 | 77.59 | -2.62 | 2.75 | 73.08 | 26.92 | 0.00 | 0.88 |  | too thin |
| dot_fire_after_hot | 28 | 2 | 6 | 60.71 | 42.41 | 76.43 | 71.90 | -5.18 | 0.19 | 60.71 | 39.29 | 0.00 | 1.04 |  | too thin |
| dot_fire_after_black | 7 | 1 | 4 | 71.43 | 35.89 | 91.78 | 82.45 | -8.17 | -2.80 | 71.43 | 28.57 | 0.00 | 0.64 |  | too thin |
| dot_compressing_hot | 26 | 4 | 6 | 42.31 | 25.54 | 61.05 | 75.00 | -17.01 | -11.64 | 42.31 | 57.69 | 0.00 | 0.97 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 29 | 0 | 6 | 62.07 | 44.00 | 77.31 | 74.48 | -6.32 | 3.71 | 62.07 | 37.93 | 0.00 | 0.33 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 27 | 3 | 6 | 55.56 | 37.31 | 72.41 | 72.50 | -8.01 | -2.65 | 55.56 | 44.44 | 0.00 | 0.94 |  | too thin |
| mom_run_2 | 27 | 3 | 6 | 55.56 | 37.31 | 72.41 | 74.88 | -10.00 | -4.63 | 55.56 | 44.44 | 0.00 | 0.99 |  | too thin |
| mom_run_1 | 27 | 3 | 6 | 44.44 | 27.59 | 62.69 | 74.02 | -14.80 | -9.44 | 44.44 | 55.56 | 0.00 | 0.87 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 28 | 0 | 6 | 50.00 | 32.63 | 67.37 | 72.25 | -10.42 | -5.06 | 50.00 | 50.00 | 0.00 | 0.42 |  | too thin |
| score_70 | 27 | 3 | 6 | 44.44 | 27.59 | 62.69 | 73.18 | -13.93 | -8.56 | 44.44 | 55.56 | 0.00 | 0.81 |  | too thin |
| score_85 | 29 | 1 | 6 | 41.38 | 25.51 | 59.26 | 74.11 | -16.44 | -11.07 | 41.38 | 58.62 | 0.00 | 0.45 |  | too thin |
| score_setup_70 | 27 | 3 | 6 | 37.04 | 21.53 | 55.77 | 72.28 | -16.53 | -11.17 | 37.04 | 62.96 | 0.00 | 0.99 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 26 | 4 | 6 | 50.00 | 32.06 | 67.94 | 71.33 | -9.67 | -4.31 | 50.00 | 50.00 | 0.00 | 1.31 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 29 | 1 | 6 | 68.97 | 50.77 | 82.72 | 73.07 | -1.98 | 3.38 | 68.97 | 31.03 | 0.00 | 0.53 |  | too thin |
| time_1300-1500 | 29 | 1 | 6 | 62.07 | 44.00 | 77.31 | 76.42 | -7.91 | -2.54 | 62.07 | 37.93 | 0.00 | 1.08 |  | too thin |
| time_0945-1030 | 30 | 0 | 6 | 53.33 | 36.14 | 69.77 | 71.54 | -8.32 | -2.96 | 53.33 | 46.67 | 0.00 | 0.86 |  | too thin |
| time_1130-1300 | 29 | 1 | 6 | 48.28 | 31.39 | 65.57 | 74.82 | -13.70 | -8.34 | 48.28 | 51.72 | 0.00 | 0.36 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 88 | 2 | 18 | 56.82 | 46.40 | 66.67 | 71.38 | -6.61 | 0.00 | 56.82 | 43.18 | 0.00 | 0.65 |  | control |
| control_random_hiatr | 87 | 0 | 18 | 52.87 | 42.49 | 63.02 | 72.93 | -9.63 | 0.00 | 52.87 | 47.13 | 0.00 | 0.22 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 86 | 2 | 18 | 60.47 | 49.90 | 70.14 | 71.79 | -5.22 | 1.39 | 60.47 | 39.53 | 0.00 | 0.79 | 0.42 | no edge |
| dot_compressing_black | 86 | 4 | 18 | 59.30 | 48.74 | 69.07 | 73.81 | -7.20 | -0.59 | 59.30 | 40.70 | 0.00 | 0.86 | 0.70 | no edge |
| dot_fire_after_black | 22 | 1 | 13 | 59.09 | 38.73 | 76.74 | 75.35 | -8.57 | -1.96 | 59.09 | 36.36 | 4.55 | 1.32 | 0.71 | too thin |
| dot_compressing_hot | 84 | 4 | 18 | 48.81 | 38.41 | 59.32 | 73.63 | -12.04 | -5.43 | 47.62 | 51.19 | 1.19 | 1.04 | 0.88 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 78 | 0 | 18 | 53.85 | 42.86 | 64.47 | 73.62 | -9.74 | -0.11 | 53.85 | 46.15 | 0.00 | 0.26 | 0.58 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 87 | 3 | 18 | 56.32 | 45.85 | 66.26 | 71.58 | -6.98 | -0.36 | 56.32 | 43.68 | 0.00 | 0.73 | 0.59 | no edge |
| mom_run_2 | 87 | 3 | 18 | 56.32 | 45.85 | 66.26 | 72.49 | -7.64 | -1.03 | 56.32 | 43.68 | 0.00 | 0.81 | 0.62 | no edge |
| mom_run_1 | 84 | 3 | 18 | 55.95 | 45.31 | 66.08 | 73.98 | -8.90 | -2.29 | 54.76 | 44.05 | 1.19 | 0.96 | 0.67 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 87 | 3 | 18 | 52.87 | 42.49 | 63.02 | 71.85 | -8.77 | -2.15 | 52.87 | 47.13 | 0.00 | 0.65 | 0.73 | no edge |
| score_setup_70 | 87 | 3 | 18 | 50.57 | 40.27 | 60.83 | 71.64 | -9.66 | -3.05 | 50.57 | 49.43 | 0.00 | 0.73 | 0.79 | no edge |
| score_92 | 77 | 0 | 17 | 50.65 | 39.72 | 61.52 | 72.00 | -9.91 | -3.30 | 50.65 | 49.35 | 0.00 | 0.40 | 0.74 | no edge |
| score_85 | 88 | 1 | 18 | 50.00 | 39.77 | 60.23 | 72.54 | -10.67 | -4.05 | 50.00 | 50.00 | 0.00 | 0.56 | 0.79 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 86 | 4 | 18 | 54.65 | 44.16 | 64.75 | 72.09 | -8.12 | -1.51 | 54.65 | 45.35 | 0.00 | 0.96 | 0.72 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 89 | 1 | 18 | 68.54 | 58.30 | 77.25 | 75.42 | -3.64 | 2.98 | 68.54 | 31.46 | 0.00 | 1.14 | 0.25 | no edge |
| time_1030-1130 | 89 | 1 | 18 | 60.67 | 50.29 | 70.18 | 72.58 | -5.64 | 0.97 | 60.67 | 39.33 | 0.00 | 0.42 | 0.37 | no edge |
| time_1130-1300 | 89 | 1 | 18 | 56.18 | 45.83 | 66.02 | 73.96 | -8.87 | -2.26 | 56.18 | 42.70 | 1.12 | 0.83 | 0.65 | no edge |
| time_0945-1030 | 88 | 0 | 18 | 50.00 | 39.77 | 60.23 | 73.17 | -11.22 | -4.61 | 50.00 | 50.00 | 0.00 | 0.60 | 0.82 | no edge |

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
| 2026-12-03 | 582 | 582 | 582 | 0 |
| 2026-12-04 | 680 | 680 | 680 | 0 |
| 2026-12-07 | 690 | 690 | 690 | 0 |
| 2026-12-08 | 718 | 718 | 718 | 0 |
| 2026-12-09 | 696 | 696 | 696 | 0 |
| 2026-12-10 | 719 | 719 | 719 | 0 |
| 2026-12-11 | 675 | 675 | 675 | 0 |
| 2026-12-14 | 671 | 670 | 670 | 0 |
| 2026-12-15 | 689 | 689 | 689 | 0 |
| 2026-12-16 | 713 | 713 | 713 | 0 |
