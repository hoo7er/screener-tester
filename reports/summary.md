# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-11-20** | 34 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test (real time)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 20 | 0 | 4 | 55.00 | 34.21 | 74.18 | 71.04 | -7.20 | 0.00 | 55.00 | 45.00 | 0.00 | 0.14 |  | control |
| control_random_hiatr | 20 | 0 | 4 | 40.00 | 21.88 | 61.34 | 72.99 | -15.88 | 0.00 | 40.00 | 60.00 | 0.00 | 0.03 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 3 | 0 | 2 | 100.00 | 43.85 | 100.00 |  | 13.00 | 20.20 | 100.00 | 0.00 | 0.00 | 0.02 |  | too thin |
| dot_compressing_black | 20 | 0 | 4 | 65.00 | 43.29 | 81.88 | 72.49 | -3.54 | 3.66 | 65.00 | 35.00 | 0.00 | 0.09 |  | too thin |
| dot_fire_after_hot | 20 | 0 | 4 | 55.00 | 34.21 | 74.18 | 75.92 | -11.29 | -4.09 | 55.00 | 45.00 | 0.00 | 0.15 |  | too thin |
| dot_compressing_hot | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 74.38 | -14.90 | -7.70 | 45.00 | 55.00 | 0.00 | 0.09 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 17 | 0 | 4 | 64.71 | 41.30 | 82.69 | 73.12 | -4.07 | 11.81 | 64.71 | 35.29 | 0.00 | 0.04 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_1 | 20 | 0 | 4 | 60.00 | 38.66 | 78.12 | 72.50 | -5.91 | 1.29 | 60.00 | 40.00 | 0.00 | 0.16 |  | too thin |
| mom_run_3plus | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 74.31 | -14.84 | -7.63 | 45.00 | 55.00 | 0.00 | 0.19 |  | too thin |
| mom_run_2 | 20 | 0 | 4 | 40.00 | 21.88 | 61.34 | 74.26 | -17.30 | -10.10 | 40.00 | 60.00 | 0.00 | 0.16 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 20 | 0 | 4 | 35.00 | 18.12 | 56.71 | 75.32 | -21.24 | -14.04 | 35.00 | 65.00 | 0.00 | 0.10 |  | too thin |
| score_92 | 20 | 0 | 4 | 35.00 | 18.12 | 56.71 | 76.05 | -22.28 | -15.08 | 35.00 | 65.00 | 0.00 | 0.09 |  | too thin |
| score_70 | 20 | 0 | 4 | 30.00 | 14.55 | 51.90 | 74.96 | -23.34 | -16.14 | 30.00 | 70.00 | 0.00 | 0.09 |  | too thin |
| score_setup_70 | 20 | 0 | 4 | 30.00 | 14.55 | 51.90 | 75.03 | -23.45 | -16.25 | 30.00 | 70.00 | 0.00 | 0.14 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 20 | 0 | 4 | 55.00 | 34.21 | 74.18 | 74.65 | -10.08 | -2.88 | 55.00 | 45.00 | 0.00 | 0.18 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 20 | 0 | 4 | 80.00 | 58.40 | 91.93 | 69.20 | 4.85 | 12.05 | 75.00 | 25.00 | 0.00 | 0.48 |  | too thin |
| time_1130-1300 | 20 | 0 | 4 | 70.00 | 48.10 | 85.45 | 77.19 | -4.10 | 3.10 | 70.00 | 30.00 | 0.00 | 0.27 |  | too thin |
| time_1030-1130 | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 77.13 | -18.27 | -11.07 | 45.00 | 55.00 | 0.00 | 0.18 |  | too thin |
| time_0945-1030 | 20 | 0 | 4 | 35.00 | 18.12 | 56.71 | 73.80 | -19.25 | -12.05 | 35.00 | 65.00 | 0.00 | 0.15 |  | too thin |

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
| control_random | 20 | 0 | 4 | 65.00 | 43.29 | 81.88 | 70.81 | -2.59 | 0.00 | 65.00 | 35.00 | 0.00 | 0.39 |  | control |
| control_random_hiatr | 20 | 0 | 4 | 40.00 | 21.88 | 61.34 | 73.53 | -16.47 | 0.00 | 40.00 | 60.00 | 0.00 | 0.23 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_hot | 20 | 0 | 4 | 60.00 | 38.66 | 78.12 | 72.07 | -5.62 | -3.03 | 60.00 | 40.00 | 0.00 | 0.40 |  | too thin |
| dot_fire_after_hot | 20 | 0 | 4 | 50.00 | 29.93 | 70.07 | 73.74 | -11.75 | -9.16 | 50.00 | 50.00 | 0.00 | 0.41 |  | too thin |
| dot_compressing_black | 19 | 1 | 4 | 47.37 | 27.33 | 68.29 | 72.43 | -11.82 | -9.23 | 47.37 | 52.63 | 0.00 | 0.25 |  | too thin |
| dot_fire_after_black | 3 | 0 | 2 | 33.33 | 6.15 | 79.23 | 80.75 | -32.02 | -29.43 | 33.33 | 66.67 | 0.00 | 0.68 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 17 | 0 | 4 | 41.18 | 21.61 | 63.99 | 75.94 | -18.78 | -2.31 | 41.18 | 58.82 | 0.00 | 0.31 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_1 | 20 | 0 | 4 | 75.00 | 53.13 | 88.81 | 73.30 | 0.83 | 3.42 | 75.00 | 25.00 | 0.00 | 0.46 |  | too thin |
| mom_run_2 | 20 | 0 | 4 | 55.00 | 34.21 | 74.18 | 72.64 | -8.38 | -5.79 | 55.00 | 45.00 | 0.00 | 0.41 |  | too thin |
| mom_run_3plus | 20 | 0 | 4 | 40.00 | 21.88 | 61.34 | 71.50 | -14.37 | -11.78 | 40.00 | 60.00 | 0.00 | 0.50 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 72.33 | -12.84 | -10.25 | 45.00 | 55.00 | 0.00 | 0.44 |  | too thin |
| score_70 | 20 | 0 | 4 | 40.00 | 21.88 | 61.34 | 71.85 | -14.71 | -12.12 | 40.00 | 60.00 | 0.00 | 0.34 |  | too thin |
| score_setup_70 | 20 | 0 | 4 | 40.00 | 21.88 | 61.34 | 72.23 | -15.09 | -12.50 | 40.00 | 60.00 | 0.00 | 0.40 |  | too thin |
| score_92 | 20 | 0 | 4 | 40.00 | 21.88 | 61.34 | 73.31 | -16.22 | -13.63 | 40.00 | 60.00 | 0.00 | 0.28 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 20 | 0 | 4 | 50.00 | 29.93 | 70.07 | 73.52 | -11.55 | -8.96 | 50.00 | 50.00 | 0.00 | 0.31 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 20 | 0 | 4 | 85.00 | 63.96 | 94.76 | 77.54 | 4.32 | 6.90 | 85.00 | 15.00 | 0.00 | 0.81 |  | too thin |
| time_1030-1130 | 20 | 0 | 4 | 55.00 | 34.21 | 74.18 | 73.66 | -9.21 | -6.63 | 55.00 | 45.00 | 0.00 | 0.37 |  | too thin |
| time_1130-1300 | 19 | 1 | 4 | 57.89 | 36.28 | 76.86 | 77.70 | -11.54 | -8.96 | 57.89 | 42.11 | 0.00 | 0.57 |  | too thin |
| time_0945-1030 | 20 | 0 | 4 | 30.00 | 14.55 | 51.90 | 72.38 | -19.95 | -17.36 | 30.00 | 70.00 | 0.00 | 0.44 |  | too thin |

### Replay (history re-run through the same rules)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 149 | 1 | 30 | 61.74 | 53.74 | 69.16 | 71.58 | -4.50 | 0.00 | 61.74 | 38.26 | 0.00 | 0.96 |  | control |
| control_random_hiatr | 150 | 0 | 30 | 57.33 | 49.33 | 64.97 | 73.10 | -7.62 | 0.00 | 57.33 | 42.67 | 0.00 | 0.31 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_hot | 149 | 0 | 30 | 61.74 | 53.74 | 69.16 | 73.33 | -5.65 | -1.14 | 61.74 | 38.26 | 0.00 | 1.00 | 0.65 | no edge |
| dot_compressing_black | 150 | 0 | 30 | 60.00 | 52.00 | 67.50 | 73.07 | -6.31 | -1.81 | 60.00 | 40.00 | 0.00 | 0.90 | 0.74 | no edge |
| dot_fire_after_hot | 150 | 0 | 30 | 60.00 | 52.00 | 67.50 | 73.73 | -6.79 | -2.29 | 60.00 | 40.00 | 0.00 | 0.91 | 0.74 | no edge |
| dot_fire_after_black | 29 | 0 | 22 | 55.17 | 37.55 | 71.59 | 75.01 | -10.32 | -5.82 | 55.17 | 44.83 | 0.00 | 1.12 | 0.92 | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 131 | 0 | 30 | 62.60 | 54.06 | 70.41 | 73.18 | -5.13 | 2.49 | 62.60 | 37.40 | 0.00 | 0.32 | 0.44 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 150 | 0 | 30 | 66.00 | 58.10 | 73.10 | 74.44 | -4.29 | 0.21 | 66.00 | 33.33 | 0.67 | 0.91 | 0.49 | no edge |
| mom_run_1 | 143 | 0 | 30 | 60.14 | 51.95 | 67.80 | 74.07 | -6.98 | -2.48 | 60.14 | 39.86 | 0.00 | 1.23 | 0.73 | no edge |
| mom_run_2 | 149 | 0 | 30 | 55.03 | 47.02 | 62.79 | 73.35 | -8.94 | -4.43 | 55.03 | 44.97 | 0.00 | 1.26 | 0.92 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 109 | 0 | 28 | 70.64 | 61.51 | 78.37 | 73.94 | -1.65 | 2.85 | 70.64 | 29.36 | 0.00 | 0.54 | 0.26 | no edge |
| score_85 | 150 | 0 | 30 | 66.00 | 58.10 | 73.10 | 74.71 | -4.48 | 0.02 | 66.00 | 34.00 | 0.00 | 0.68 | 0.51 | no edge |
| score_70 | 150 | 0 | 30 | 62.00 | 54.02 | 69.38 | 74.87 | -6.66 | -2.16 | 62.00 | 38.00 | 0.00 | 0.69 | 0.73 | no edge |
| score_setup_70 | 150 | 0 | 30 | 61.33 | 53.35 | 68.75 | 74.83 | -6.97 | -2.47 | 61.33 | 38.67 | 0.00 | 0.71 | 0.76 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 149 | 1 | 30 | 65.77 | 57.84 | 72.91 | 73.02 | -3.49 | 1.01 | 65.77 | 34.23 | 0.00 | 0.86 | 0.37 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_0945-1030 | 150 | 0 | 30 | 65.33 | 57.42 | 72.48 | 77.11 | -6.69 | -2.19 | 65.33 | 34.67 | 0.00 | 0.87 | 0.70 | no edge |
| time_1030-1130 | 150 | 0 | 30 | 57.33 | 49.33 | 64.97 | 73.39 | -7.85 | -3.35 | 57.33 | 42.67 | 0.00 | 0.71 | 0.81 | no edge |
| time_1130-1300 | 150 | 0 | 30 | 57.33 | 49.33 | 64.97 | 74.49 | -8.74 | -4.24 | 57.33 | 42.67 | 0.00 | 0.99 | 0.86 | no edge |
| time_1300-1500 | 149 | 0 | 30 | 51.01 | 43.06 | 58.91 | 75.00 | -12.48 | -7.97 | 51.01 | 48.99 | 0.00 | 1.55 | 0.97 | no edge |

## Live vs recomputed (data quality)

| date | live_rows | recomputed_rows | matched | missed_live |
|---|---|---|---|---|
| 2026-11-13 | 685 | 683 | 683 | 0 |
| 2026-11-16 | 670 | 670 | 670 | 0 |
| 2026-11-17 | 669 | 669 | 669 | 0 |
| 2026-11-18 | 686 | 686 | 686 | 0 |
| 2026-11-19 | 679 | 679 | 679 | 0 |
| 2026-11-20 | 656 | 656 | 656 | 0 |
