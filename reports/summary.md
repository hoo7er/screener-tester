# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-12-08** | 43 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test, real-time Schwab data only (primary)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 8 | 2 | 2 | 62.50 | 30.57 | 86.32 | 72.28 | -4.59 | 0.00 | 62.50 | 37.50 | 0.00 | 0.30 |  | control |
| control_random_hiatr | 9 | 1 | 2 | 44.44 | 18.88 | 73.34 | 72.59 | -13.35 | 0.00 | 44.44 | 55.56 | 0.00 | 0.02 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 8 | 2 | 2 | 75.00 | 40.93 | 92.85 | 72.95 | 0.99 | 5.58 | 75.00 | 25.00 | 0.00 | 0.29 |  | too thin |
| dot_fire_after_hot | 8 | 2 | 2 | 75.00 | 40.93 | 92.85 | 73.03 | 0.95 | 5.54 | 75.00 | 25.00 | 0.00 | 0.29 |  | too thin |
| dot_compressing_hot | 9 | 1 | 2 | 55.56 | 26.66 | 81.12 | 76.53 | -11.62 | -7.03 | 55.56 | 44.44 | 0.00 | 0.37 |  | too thin |
| dot_fire_after_black | 1 | 0 | 1 | 0.00 | 0.00 | 79.35 |  | -29.37 | -24.78 | 0.00 | 100.00 | 0.00 | 0.09 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 9 | 1 | 2 | 55.56 | 26.66 | 81.12 | 72.22 | -7.80 | 5.55 | 55.56 | 44.44 | 0.00 | 0.07 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 7 | 3 | 2 | 85.71 | 48.69 | 97.43 | 76.45 | 5.11 | 9.70 | 85.71 | 14.29 | 0.00 | 0.60 |  | too thin |
| mom_run_1 | 9 | 1 | 2 | 55.56 | 26.66 | 81.12 | 72.89 | -8.32 | -3.73 | 55.56 | 44.44 | 0.00 | 0.27 |  | too thin |
| mom_run_2 | 8 | 2 | 2 | 37.50 | 13.68 | 69.43 | 70.19 | -14.25 | -9.67 | 37.50 | 62.50 | 0.00 | 0.25 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 6 | 2 | 2 | 83.33 | 43.65 | 96.99 | 75.01 | 4.33 | 8.92 | 83.33 | 16.67 | 0.00 | 0.03 |  | too thin |
| score_85 | 9 | 1 | 2 | 77.78 | 45.26 | 93.68 | 73.03 | 2.29 | 6.88 | 77.78 | 22.22 | 0.00 | 0.15 |  | too thin |
| score_70 | 9 | 1 | 2 | 66.67 | 35.42 | 87.94 | 69.17 | -1.06 | 3.53 | 66.67 | 33.33 | 0.00 | 0.26 |  | too thin |
| score_setup_70 | 8 | 2 | 2 | 62.50 | 30.57 | 86.32 | 72.30 | -4.60 | -0.01 | 62.50 | 37.50 | 0.00 | 0.29 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 8 | 2 | 2 | 75.00 | 40.93 | 92.85 | 69.16 | 2.46 | 7.05 | 75.00 | 25.00 | 0.00 | 0.29 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 9 | 1 | 2 | 55.56 | 26.66 | 81.12 | 69.42 | -5.89 | -1.30 | 55.56 | 44.44 | 0.00 | 0.03 |  | too thin |
| time_0945-1030 | 9 | 1 | 2 | 44.44 | 18.88 | 73.34 | 68.30 | -9.79 | -5.20 | 44.44 | 44.44 | 11.11 | 0.83 |  | too thin |
| time_1130-1300 | 9 | 1 | 2 | 44.44 | 18.88 | 73.34 | 70.98 | -11.88 | -7.29 | 44.44 | 55.56 | 0.00 | 0.05 |  | too thin |
| time_1300-1500 | 5 | 5 | 1 | 40.00 | 11.76 | 76.93 | 70.19 | -13.16 | -8.57 | 40.00 | 60.00 | 0.00 | 0.55 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 63 | 2 | 13 | 55.56 | 43.32 | 67.15 | 72.04 | -7.66 | 0.00 | 55.56 | 42.86 | 1.59 | 0.35 |  | control |
| control_random_hiatr | 61 | 1 | 13 | 52.46 | 40.16 | 64.47 | 74.16 | -10.92 | 0.00 | 52.46 | 47.54 | 0.00 | 0.06 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 14 | 0 | 9 | 71.43 | 45.35 | 88.28 | 71.78 | -0.16 | 7.50 | 71.43 | 28.57 | 0.00 | 0.20 | 0.13 | too thin |
| dot_compressing_black | 60 | 5 | 13 | 66.67 | 54.06 | 77.27 | 75.27 | -4.52 | 3.14 | 66.67 | 33.33 | 0.00 | 0.37 | 0.25 | no edge |
| dot_fire_after_hot | 61 | 2 | 13 | 62.30 | 49.75 | 73.39 | 75.10 | -6.69 | 0.98 | 62.30 | 37.70 | 0.00 | 0.24 | 0.34 | no edge |
| dot_compressing_hot | 61 | 2 | 13 | 49.18 | 37.06 | 61.40 | 75.77 | -13.37 | -5.71 | 45.90 | 50.82 | 3.28 | 0.47 | 0.79 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 53 | 1 | 13 | 52.83 | 39.66 | 65.62 | 73.29 | -9.96 | 0.96 | 52.83 | 47.17 | 0.00 | 0.06 | 0.38 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 62 | 3 | 13 | 64.52 | 52.08 | 75.26 | 74.75 | -5.27 | 2.40 | 64.52 | 35.48 | 0.00 | 0.31 | 0.31 | no edge |
| mom_run_1 | 61 | 1 | 13 | 62.30 | 49.75 | 73.39 | 76.24 | -7.28 | 0.38 | 59.02 | 37.70 | 3.28 | 0.46 | 0.44 | no edge |
| mom_run_2 | 63 | 2 | 13 | 50.79 | 38.76 | 62.73 | 73.10 | -10.78 | -3.12 | 50.79 | 49.21 | 0.00 | 0.31 | 0.72 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 63 | 1 | 13 | 58.73 | 46.42 | 70.04 | 75.25 | -8.68 | -1.02 | 58.73 | 41.27 | 0.00 | 0.24 | 0.57 | no edge |
| score_70 | 64 | 1 | 13 | 54.69 | 42.57 | 66.27 | 74.38 | -10.00 | -2.33 | 54.69 | 45.31 | 0.00 | 0.24 | 0.64 | no edge |
| score_setup_70 | 63 | 2 | 13 | 53.97 | 41.79 | 65.69 | 74.67 | -10.62 | -2.96 | 53.97 | 46.03 | 0.00 | 0.27 | 0.67 | no edge |
| score_92 | 51 | 2 | 12 | 52.94 | 39.52 | 65.95 | 75.79 | -12.27 | -4.61 | 52.94 | 47.06 | 0.00 | 0.12 | 0.69 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 63 | 2 | 13 | 58.73 | 46.42 | 70.04 | 74.52 | -8.05 | -0.39 | 58.73 | 41.27 | 0.00 | 0.28 | 0.52 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 60 | 5 | 12 | 68.33 | 55.77 | 78.69 | 76.16 | -4.29 | 3.37 | 65.00 | 33.33 | 1.67 | 0.70 | 0.20 | no edge |
| time_1130-1300 | 64 | 1 | 13 | 60.94 | 48.69 | 71.94 | 74.31 | -6.77 | 0.90 | 60.94 | 37.50 | 1.56 | 0.45 | 0.46 | no edge |
| time_1030-1130 | 64 | 1 | 13 | 59.38 | 47.14 | 70.54 | 75.22 | -8.31 | -0.65 | 59.38 | 40.62 | 0.00 | 0.19 | 0.54 | no edge |
| time_0945-1030 | 62 | 1 | 13 | 53.23 | 40.98 | 65.09 | 75.00 | -11.32 | -3.66 | 53.23 | 45.16 | 1.61 | 0.30 | 0.67 | no edge |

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
| control_random | 7 | 3 | 2 | 57.14 | 25.05 | 84.18 | 71.05 | -6.25 | 0.00 | 57.14 | 42.86 | 0.00 | 0.47 |  | control |
| control_random_hiatr | 9 | 1 | 2 | 33.33 | 12.06 | 64.58 | 72.73 | -18.78 | 0.00 | 33.33 | 66.67 | 0.00 | 0.06 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_hot | 6 | 4 | 2 | 66.67 | 30.00 | 90.32 | 74.88 | -4.25 | 2.00 | 66.67 | 33.33 | 0.00 | 1.00 |  | too thin |
| dot_fire_after_hot | 7 | 3 | 2 | 57.14 | 25.05 | 84.18 | 69.54 | -5.29 | 0.95 | 57.14 | 42.86 | 0.00 | 1.10 |  | too thin |
| dot_compressing_black | 5 | 5 | 1 | 80.00 | 37.55 | 96.38 | 89.32 | -11.35 | -5.10 | 80.00 | 20.00 | 0.00 | 1.26 |  | too thin |
| dot_fire_after_black | 1 | 0 | 1 | 0.00 | 0.00 | 79.35 |  | -93.74 | -87.49 | 0.00 | 100.00 | 0.00 | 0.90 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 8 | 2 | 2 | 50.00 | 21.52 | 78.48 | 76.20 | -14.31 | 4.47 | 50.00 | 50.00 | 0.00 | 0.44 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 6 | 4 | 2 | 83.33 | 43.65 | 96.99 | 70.71 | 5.60 | 11.85 | 83.33 | 16.67 | 0.00 | 1.62 |  | too thin |
| mom_run_2 | 6 | 4 | 2 | 66.67 | 30.00 | 90.32 | 71.59 | -2.25 | 4.00 | 66.67 | 33.33 | 0.00 | 0.36 |  | too thin |
| mom_run_1 | 7 | 3 | 2 | 71.43 | 35.89 | 91.78 | 79.23 | -4.88 | 1.36 | 71.43 | 28.57 | 0.00 | 0.31 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 7 | 3 | 2 | 71.43 | 35.89 | 91.78 | 68.92 | 1.05 | 7.30 | 71.43 | 28.57 | 0.00 | 0.21 |  | too thin |
| score_70 | 7 | 3 | 2 | 71.43 | 35.89 | 91.78 | 75.01 | -1.86 | 4.39 | 71.43 | 28.57 | 0.00 | 1.21 |  | too thin |
| score_92 | 5 | 3 | 1 | 60.00 | 23.07 | 88.24 | 69.82 | -4.23 | 2.02 | 60.00 | 40.00 | 0.00 | 0.05 |  | too thin |
| score_setup_70 | 6 | 4 | 2 | 50.00 | 18.76 | 81.24 | 69.54 | -8.34 | -2.09 | 50.00 | 50.00 | 0.00 | 1.26 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 5 | 5 | 2 | 60.00 | 23.07 | 88.24 | 75.01 | -7.81 | -1.56 | 60.00 | 40.00 | 0.00 | 1.49 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 7 | 3 | 2 | 71.43 | 35.89 | 91.78 | 71.28 | 0.07 | 6.32 | 71.43 | 28.57 | 0.00 | 0.18 |  | too thin |
| time_0945-1030 | 8 | 2 | 2 | 50.00 | 21.52 | 78.48 | 69.30 | -8.17 | -1.92 | 50.00 | 50.00 | 0.00 | 1.69 |  | too thin |
| time_1300-1500 | 5 | 5 | 1 | 40.00 | 11.76 | 76.93 | 81.30 | -28.70 | -22.46 | 40.00 | 60.00 | 0.00 | 1.46 |  | too thin |
| time_1130-1300 | 9 | 1 | 2 | 22.22 | 6.32 | 54.74 | 77.73 | -32.40 | -26.15 | 22.22 | 77.78 | 0.00 | 0.36 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 61 | 4 | 13 | 60.66 | 48.12 | 71.93 | 71.38 | -4.87 | 0.00 | 60.66 | 39.34 | 0.00 | 0.71 |  | control |
| control_random_hiatr | 61 | 1 | 13 | 54.10 | 41.72 | 65.99 | 72.82 | -8.96 | 0.00 | 54.10 | 45.90 | 0.00 | 0.19 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 60 | 3 | 13 | 61.67 | 49.02 | 72.91 | 71.66 | -4.58 | 0.29 | 61.67 | 38.33 | 0.00 | 0.71 | 0.38 | no edge |
| dot_compressing_black | 57 | 8 | 12 | 59.65 | 46.70 | 71.38 | 74.99 | -7.97 | -3.10 | 59.65 | 40.35 | 0.00 | 0.73 | 0.88 | no edge |
| dot_compressing_hot | 57 | 6 | 13 | 56.14 | 43.28 | 68.23 | 73.04 | -8.15 | -3.28 | 56.14 | 43.86 | 0.00 | 0.91 | 0.57 | no edge |
| dot_fire_after_black | 13 | 1 | 9 | 61.54 | 35.52 | 82.29 | 80.04 | -12.05 | -7.18 | 61.54 | 38.46 | 0.00 | 1.16 | 0.77 | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 52 | 2 | 13 | 51.92 | 38.69 | 64.90 | 74.16 | -11.19 | -2.23 | 51.92 | 48.08 | 0.00 | 0.27 | 0.74 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_1 | 57 | 5 | 13 | 66.67 | 53.72 | 77.51 | 74.62 | -4.07 | 0.80 | 66.67 | 33.33 | 0.00 | 0.81 | 0.34 | no edge |
| mom_run_2 | 61 | 4 | 13 | 62.30 | 49.75 | 73.39 | 71.45 | -4.17 | 0.70 | 62.30 | 37.70 | 0.00 | 0.73 | 0.33 | no edge |
| mom_run_3plus | 61 | 4 | 13 | 60.66 | 48.12 | 71.93 | 71.37 | -4.87 | 0.01 | 60.66 | 39.34 | 0.00 | 0.73 | 0.36 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 62 | 3 | 13 | 59.68 | 47.25 | 70.98 | 71.48 | -5.38 | -0.51 | 59.68 | 40.32 | 0.00 | 0.65 | 0.41 | no edge |
| score_setup_70 | 61 | 4 | 13 | 57.38 | 44.90 | 68.98 | 71.14 | -6.20 | -1.32 | 57.38 | 42.62 | 0.00 | 0.69 | 0.43 | no edge |
| score_85 | 61 | 3 | 13 | 57.38 | 44.90 | 68.98 | 71.40 | -6.37 | -1.50 | 57.38 | 42.62 | 0.00 | 0.58 | 0.48 | no edge |
| score_92 | 50 | 3 | 11 | 52.00 | 38.51 | 65.20 | 71.87 | -9.18 | -4.31 | 52.00 | 48.00 | 0.00 | 0.38 | 0.81 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 59 | 6 | 13 | 57.63 | 44.93 | 69.39 | 73.05 | -7.44 | -2.56 | 57.63 | 42.37 | 0.00 | 0.85 | 0.51 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 58 | 7 | 12 | 67.24 | 54.42 | 77.92 | 75.45 | -4.34 | 0.53 | 67.24 | 32.76 | 0.00 | 1.20 | 0.53 | no edge |
| time_1030-1130 | 62 | 3 | 13 | 61.29 | 48.85 | 72.42 | 72.77 | -5.48 | -0.60 | 61.29 | 38.71 | 0.00 | 0.37 | 0.41 | no edge |
| time_1130-1300 | 63 | 2 | 13 | 55.56 | 43.32 | 67.15 | 75.23 | -10.32 | -5.45 | 55.56 | 44.44 | 0.00 | 0.90 | 0.72 | no edge |
| time_0945-1030 | 61 | 2 | 13 | 49.18 | 37.06 | 61.40 | 73.61 | -12.04 | -7.16 | 49.18 | 50.82 | 0.00 | 0.66 | 0.80 | no edge |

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
| 2026-11-24 | 650 | 650 | 650 | 0 |
| 2026-11-25 | 662 | 661 | 661 | 0 |
| 2026-11-27 | 639 | 639 | 639 | 0 |
| 2026-11-30 | 679 | 679 | 679 | 0 |
| 2026-12-01 | 685 | 685 | 685 | 0 |
| 2026-12-02 | 699 | 699 | 699 | 0 |
| 2026-12-03 | 582 | 582 | 582 | 0 |
| 2026-12-04 | 680 | 680 | 680 | 0 |
| 2026-12-07 | 690 | 690 | 690 | 0 |
| 2026-12-08 | 718 | 718 | 718 | 0 |
