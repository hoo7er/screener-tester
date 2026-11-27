# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-11-27** | 37 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test (real time)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 34 | 1 | 7 | 44.12 | 28.88 | 60.55 | 72.22 | -13.15 | 0.00 | 44.12 | 55.88 | 0.00 | 0.25 |  | control |
| control_random_hiatr | 32 | 0 | 7 | 40.62 | 25.52 | 57.74 | 73.80 | -16.46 | 0.00 | 40.62 | 59.38 | 0.00 | 0.02 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 6 | 0 | 5 | 100.00 | 60.97 | 100.00 |  | 13.00 | 26.15 | 100.00 | 0.00 | 0.00 | 0.20 |  | too thin |
| dot_compressing_black | 34 | 1 | 7 | 61.76 | 45.04 | 76.10 | 74.92 | -6.82 | 6.33 | 61.76 | 38.24 | 0.00 | 0.20 |  | too thin |
| dot_fire_after_hot | 33 | 0 | 7 | 60.61 | 43.68 | 75.32 | 75.87 | -8.23 | 4.93 | 60.61 | 39.39 | 0.00 | 0.16 |  | too thin |
| dot_compressing_hot | 32 | 1 | 7 | 43.75 | 28.17 | 60.67 | 74.48 | -15.65 | -2.50 | 43.75 | 56.25 | 0.00 | 0.26 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 28 | 0 | 7 | 57.14 | 39.07 | 73.49 | 72.76 | -7.46 | 9.01 | 57.14 | 42.86 | 0.00 | 0.03 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_1 | 32 | 1 | 7 | 62.50 | 45.25 | 77.07 | 76.51 | -7.76 | 5.40 | 62.50 | 37.50 | 0.00 | 0.32 |  | too thin |
| mom_run_3plus | 35 | 0 | 7 | 57.14 | 40.86 | 72.02 | 74.50 | -8.85 | 4.30 | 57.14 | 42.86 | 0.00 | 0.26 |  | too thin |
| mom_run_2 | 35 | 0 | 7 | 54.29 | 38.19 | 69.53 | 74.63 | -10.43 | 2.72 | 54.29 | 45.71 | 0.00 | 0.26 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 35 | 0 | 7 | 45.71 | 30.47 | 61.81 | 74.95 | -15.17 | -2.02 | 45.71 | 54.29 | 0.00 | 0.23 |  | too thin |
| score_setup_70 | 35 | 0 | 7 | 45.71 | 30.47 | 61.81 | 75.00 | -15.23 | -2.08 | 45.71 | 54.29 | 0.00 | 0.26 |  | too thin |
| score_85 | 34 | 0 | 7 | 44.12 | 28.88 | 60.55 | 75.33 | -16.45 | -3.30 | 44.12 | 55.88 | 0.00 | 0.24 |  | too thin |
| score_92 | 27 | 0 | 6 | 44.44 | 27.59 | 62.69 | 76.63 | -17.91 | -4.76 | 44.44 | 55.56 | 0.00 | 0.14 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 35 | 0 | 7 | 57.14 | 40.86 | 72.02 | 75.47 | -9.71 | 3.44 | 57.14 | 42.86 | 0.00 | 0.24 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 34 | 1 | 7 | 76.47 | 60.00 | 87.56 | 79.33 | -1.87 | 11.28 | 73.53 | 26.47 | 0.00 | 0.54 |  | too thin |
| time_1130-1300 | 35 | 0 | 7 | 65.71 | 49.15 | 79.17 | 76.37 | -5.86 | 7.29 | 65.71 | 34.29 | 0.00 | 0.46 |  | too thin |
| time_1030-1130 | 35 | 0 | 7 | 57.14 | 40.86 | 72.02 | 76.93 | -11.15 | 2.00 | 57.14 | 42.86 | 0.00 | 0.22 |  | too thin |
| time_0945-1030 | 33 | 0 | 7 | 42.42 | 27.24 | 59.19 | 75.51 | -17.56 | -4.41 | 42.42 | 57.58 | 0.00 | 0.19 |  | too thin |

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

### Forward test (real time)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 33 | 2 | 7 | 54.55 | 37.99 | 70.16 | 71.54 | -7.76 | 0.00 | 54.55 | 45.45 | 0.00 | 0.43 |  | control |
| control_random_hiatr | 32 | 0 | 7 | 43.75 | 28.17 | 60.67 | 73.29 | -14.38 | 0.00 | 43.75 | 56.25 | 0.00 | 0.18 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 32 | 1 | 7 | 59.38 | 42.26 | 74.48 | 73.04 | -6.59 | 1.17 | 59.38 | 40.62 | 0.00 | 0.46 |  | too thin |
| dot_compressing_hot | 32 | 1 | 7 | 56.25 | 39.33 | 71.83 | 72.74 | -7.86 | -0.10 | 56.25 | 43.75 | 0.00 | 0.60 |  | too thin |
| dot_fire_after_black | 6 | 0 | 5 | 66.67 | 30.00 | 90.32 | 80.75 | -9.51 | -1.75 | 66.67 | 33.33 | 0.00 | 0.84 |  | too thin |
| dot_compressing_black | 34 | 1 | 7 | 50.00 | 34.07 | 65.93 | 73.36 | -11.40 | -3.64 | 50.00 | 50.00 | 0.00 | 0.47 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 28 | 0 | 7 | 46.43 | 29.53 | 64.19 | 74.97 | -14.82 | -0.44 | 46.43 | 53.57 | 0.00 | 0.21 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_1 | 32 | 1 | 7 | 71.88 | 54.63 | 84.44 | 74.12 | -1.13 | 6.63 | 71.88 | 28.12 | 0.00 | 0.66 |  | too thin |
| mom_run_2 | 34 | 1 | 7 | 67.65 | 50.84 | 80.87 | 72.28 | -2.17 | 5.59 | 67.65 | 32.35 | 0.00 | 0.43 |  | too thin |
| mom_run_3plus | 34 | 1 | 7 | 50.00 | 34.07 | 65.93 | 71.34 | -9.68 | -1.92 | 50.00 | 50.00 | 0.00 | 0.43 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 34 | 1 | 7 | 55.88 | 39.45 | 71.12 | 71.53 | -7.15 | 0.61 | 55.88 | 44.12 | 0.00 | 0.45 |  | too thin |
| score_setup_70 | 34 | 1 | 7 | 55.88 | 39.45 | 71.12 | 71.84 | -7.37 | 0.39 | 55.88 | 44.12 | 0.00 | 0.48 |  | too thin |
| score_85 | 33 | 1 | 7 | 48.48 | 32.50 | 64.78 | 71.60 | -10.58 | -2.82 | 48.48 | 51.52 | 0.00 | 0.47 |  | too thin |
| score_92 | 26 | 1 | 6 | 46.15 | 28.76 | 64.54 | 72.96 | -12.89 | -5.13 | 46.15 | 53.85 | 0.00 | 0.27 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 33 | 2 | 7 | 57.58 | 40.81 | 72.76 | 74.21 | -8.38 | -0.62 | 57.58 | 42.42 | 0.00 | 0.44 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 34 | 1 | 7 | 73.53 | 56.88 | 85.40 | 75.94 | -1.30 | 6.46 | 73.53 | 26.47 | 0.00 | 0.98 |  | too thin |
| time_1130-1300 | 34 | 1 | 7 | 64.71 | 47.91 | 78.51 | 75.44 | -5.68 | 2.08 | 64.71 | 35.29 | 0.00 | 0.75 |  | too thin |
| time_1030-1130 | 35 | 0 | 7 | 57.14 | 40.86 | 72.02 | 72.46 | -7.23 | 0.53 | 57.14 | 42.86 | 0.00 | 0.35 |  | too thin |
| time_0945-1030 | 33 | 0 | 7 | 39.39 | 24.68 | 56.32 | 72.22 | -15.36 | -7.60 | 39.39 | 60.61 | 0.00 | 0.44 |  | too thin |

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
| 2026-11-13 | 685 | 683 | 683 | 0 |
| 2026-11-16 | 670 | 670 | 670 | 0 |
| 2026-11-17 | 669 | 669 | 669 | 0 |
| 2026-11-18 | 686 | 686 | 686 | 0 |
| 2026-11-19 | 679 | 679 | 679 | 0 |
| 2026-11-20 | 656 | 656 | 656 | 0 |
| 2026-11-23 | 266 | 265 | 265 | 0 |
| 2026-11-24 | 650 | 650 | 650 | 0 |
| 2026-11-25 | 662 | 661 | 661 | 0 |
| 2026-11-27 | 639 | 639 | 639 | 0 |
