# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-12-04** | 41 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 55 | 0 | 11 | 54.55 | 41.52 | 66.97 | 72.23 | -8.28 | 0.00 | 54.55 | 43.64 | 1.82 | 0.36 |  | control |
| control_random_hiatr | 52 | 0 | 11 | 51.92 | 38.69 | 64.90 | 74.02 | -11.06 | 0.00 | 51.92 | 48.08 | 0.00 | 0.04 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 14 | 0 | 9 | 71.43 | 45.35 | 88.28 | 71.78 | -0.16 | 8.11 | 71.43 | 28.57 | 0.00 | 0.20 | 0.13 | too thin |
| dot_compressing_black | 55 | 0 | 11 | 67.27 | 54.10 | 78.19 | 75.79 | -4.58 | 3.70 | 67.27 | 32.73 | 0.00 | 0.39 | 0.22 | no edge |
| dot_fire_after_hot | 53 | 0 | 11 | 60.38 | 46.94 | 72.41 | 75.00 | -7.61 | 0.67 | 60.38 | 39.62 | 0.00 | 0.26 | 0.42 | no edge |
| dot_compressing_hot | 53 | 0 | 11 | 47.17 | 34.38 | 60.34 | 76.25 | -14.72 | -6.44 | 43.40 | 52.83 | 3.77 | 0.50 | 0.78 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 44 | 0 | 11 | 50.00 | 35.83 | 64.17 | 72.44 | -10.58 | 0.47 | 50.00 | 50.00 | 0.00 | 0.04 | 0.42 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 55 | 0 | 11 | 61.82 | 48.61 | 73.48 | 74.30 | -6.31 | 1.97 | 61.82 | 38.18 | 0.00 | 0.33 | 0.38 | no edge |
| mom_run_1 | 52 | 0 | 11 | 59.62 | 46.07 | 71.84 | 76.66 | -8.96 | -0.68 | 55.77 | 40.38 | 3.85 | 0.49 | 0.51 | no edge |
| mom_run_2 | 55 | 0 | 11 | 50.91 | 38.08 | 63.62 | 73.03 | -10.67 | -2.39 | 50.91 | 49.09 | 0.00 | 0.34 | 0.65 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 54 | 0 | 11 | 55.56 | 42.38 | 68.00 | 75.18 | -10.28 | -2.00 | 55.56 | 44.44 | 0.00 | 0.27 | 0.59 | no edge |
| score_70 | 55 | 0 | 11 | 52.73 | 39.79 | 65.31 | 74.36 | -10.97 | -2.69 | 52.73 | 47.27 | 0.00 | 0.27 | 0.63 | no edge |
| score_setup_70 | 55 | 0 | 11 | 52.73 | 39.79 | 65.31 | 74.68 | -11.27 | -2.99 | 52.73 | 47.27 | 0.00 | 0.30 | 0.65 | no edge |
| score_92 | 45 | 0 | 10 | 48.89 | 34.96 | 63.00 | 75.75 | -14.40 | -6.12 | 48.89 | 51.11 | 0.00 | 0.13 | 0.78 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 55 | 0 | 11 | 60.00 | 46.81 | 71.88 | 74.62 | -7.49 | 0.79 | 60.00 | 40.00 | 0.00 | 0.30 | 0.44 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 55 | 0 | 11 | 69.09 | 55.97 | 79.72 | 76.53 | -4.14 | 4.14 | 65.45 | 32.73 | 1.82 | 0.68 | 0.20 | no edge |
| time_1130-1300 | 55 | 0 | 11 | 61.82 | 48.61 | 73.48 | 74.88 | -6.76 | 1.52 | 61.82 | 36.36 | 1.82 | 0.50 | 0.39 | no edge |
| time_1030-1130 | 55 | 0 | 11 | 54.55 | 41.52 | 66.97 | 75.40 | -11.02 | -2.74 | 54.55 | 45.45 | 0.00 | 0.21 | 0.63 | no edge |
| time_0945-1030 | 52 | 1 | 11 | 51.92 | 38.69 | 64.90 | 75.95 | -12.99 | -4.71 | 51.92 | 48.08 | 0.00 | 0.27 | 0.66 | no edge |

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
| control_random | 55 | 0 | 11 | 61.82 | 48.61 | 73.48 | 71.40 | -4.35 | 0.00 | 61.82 | 38.18 | 0.00 | 0.76 |  | control |
| control_random_hiatr | 52 | 0 | 11 | 53.85 | 40.50 | 66.66 | 73.25 | -9.43 | 0.00 | 53.85 | 46.15 | 0.00 | 0.17 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 52 | 1 | 11 | 59.62 | 46.07 | 71.84 | 71.92 | -5.70 | -1.34 | 59.62 | 40.38 | 0.00 | 0.71 | 0.62 | no edge |
| dot_compressing_black | 54 | 1 | 11 | 61.11 | 47.79 | 72.96 | 73.43 | -6.02 | -1.67 | 61.11 | 38.89 | 0.00 | 0.69 | 0.63 | no edge |
| dot_compressing_hot | 49 | 4 | 11 | 55.10 | 41.31 | 68.15 | 73.40 | -8.94 | -4.59 | 55.10 | 44.90 | 0.00 | 0.81 | 0.74 | no edge |
| dot_fire_after_black | 12 | 2 | 8 | 66.67 | 39.06 | 86.19 | 81.62 | -10.57 | -6.22 | 66.67 | 33.33 | 0.00 | 0.76 | 0.73 | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 44 | 0 | 11 | 52.27 | 37.94 | 66.25 | 74.81 | -11.63 | -2.20 | 52.27 | 47.73 | 0.00 | 0.28 | 0.72 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_2 | 53 | 2 | 11 | 64.15 | 50.69 | 75.70 | 71.83 | -3.55 | 0.81 | 64.15 | 35.85 | 0.00 | 0.69 | 0.43 | no edge |
| mom_run_1 | 49 | 3 | 11 | 65.31 | 51.31 | 77.08 | 75.10 | -5.12 | -0.76 | 65.31 | 34.69 | 0.00 | 0.79 | 0.55 | no edge |
| mom_run_3plus | 54 | 1 | 11 | 57.41 | 44.16 | 69.67 | 71.30 | -6.29 | -1.94 | 57.41 | 42.59 | 0.00 | 0.68 | 0.62 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 54 | 1 | 11 | 57.41 | 44.16 | 69.67 | 71.71 | -6.57 | -2.22 | 57.41 | 42.59 | 0.00 | 0.65 | 0.64 | no edge |
| score_setup_70 | 54 | 1 | 11 | 55.56 | 42.38 | 68.00 | 71.33 | -7.15 | -2.80 | 55.56 | 44.44 | 0.00 | 0.68 | 0.68 | no edge |
| score_85 | 54 | 0 | 11 | 55.56 | 42.38 | 68.00 | 71.61 | -7.35 | -3.00 | 55.56 | 44.44 | 0.00 | 0.65 | 0.70 | no edge |
| score_92 | 45 | 0 | 10 | 48.89 | 34.96 | 63.00 | 72.01 | -10.74 | -6.39 | 48.89 | 51.11 | 0.00 | 0.42 | 0.81 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 52 | 3 | 11 | 57.69 | 44.19 | 70.13 | 73.56 | -7.80 | -3.45 | 57.69 | 42.31 | 0.00 | 0.74 | 0.75 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 53 | 2 | 11 | 69.81 | 56.46 | 80.48 | 76.26 | -3.53 | 0.82 | 69.81 | 30.19 | 0.00 | 1.07 | 0.45 | no edge |
| time_1030-1130 | 55 | 0 | 11 | 56.36 | 43.27 | 68.63 | 72.77 | -7.83 | -3.48 | 56.36 | 43.64 | 0.00 | 0.41 | 0.77 | no edge |
| time_1130-1300 | 53 | 2 | 11 | 56.60 | 43.27 | 69.05 | 75.57 | -10.09 | -5.74 | 56.60 | 43.40 | 0.00 | 0.89 | 0.75 | no edge |
| time_0945-1030 | 51 | 2 | 11 | 47.06 | 34.05 | 60.48 | 74.14 | -13.62 | -9.26 | 47.06 | 52.94 | 0.00 | 0.57 | 0.85 | no edge |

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
| 2026-11-20 | 656 | 656 | 656 | 0 |
| 2026-11-23 | 266 | 265 | 265 | 0 |
| 2026-11-24 | 650 | 650 | 650 | 0 |
| 2026-11-25 | 662 | 661 | 661 | 0 |
| 2026-11-27 | 639 | 639 | 639 | 0 |
| 2026-11-30 | 679 | 679 | 679 | 0 |
| 2026-12-01 | 685 | 685 | 685 | 0 |
| 2026-12-02 | 699 | 699 | 699 | 0 |
| 2026-12-03 | 582 | 582 | 582 | 0 |
| 2026-12-04 | 680 | 680 | 680 | 0 |
