# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-11-16** | 31 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test (real time)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 4 | 1 | 1.00 | 50.00 | 15.00 | 85.00 | 70.48 | -9.02 | 0.00 | 50.00 | 50.00 | 0.00 | 0.05 |  | control |
| control_random_hiatr | 5 | 0 | 1.00 | 0.00 | -0.00 | 43.45 |  | -31.07 | 0.00 | 0.00 | 100.00 | 0.00 | 0.04 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_hot | 4 | 1 | 1.00 | 100.00 | 51.01 | 100.00 |  | 13.00 | 22.02 | 100.00 | 0.00 | 0.00 | 0.12 |  | too thin |
| dot_compressing_black | 5 | 0 | 1.00 | 80.00 | 37.55 | 96.38 | 70.01 | 4.33 | 13.35 | 80.00 | 20.00 | 0.00 | 0.07 |  | too thin |
| dot_fire_after_hot | 4 | 1 | 1.00 | 75.00 | 30.06 | 95.44 | 69.13 | 2.47 | 11.49 | 75.00 | 25.00 | 0.00 | 0.11 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 5 | 0 | 1.00 | 40.00 | 11.76 | 76.93 | 69.43 | -12.52 | 18.56 | 40.00 | 60.00 | 0.00 | 0.06 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 2 | 3 | 1.00 | 100.00 | 34.24 | 100.00 |  | 13.00 | 22.02 | 100.00 | 0.00 | 0.00 | 0.14 |  | too thin |
| mom_run_1 | 5 | 0 | 1.00 | 80.00 | 37.55 | 96.38 | 69.13 | 4.58 | 13.60 | 80.00 | 20.00 | 0.00 | 0.12 |  | too thin |
| mom_run_2 | 5 | 0 | 1.00 | 80.00 | 37.55 | 96.38 | 69.64 | 4.44 | 13.46 | 80.00 | 20.00 | 0.00 | 0.10 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 4 | 1 | 1.00 | 100.00 | 51.01 | 100.00 |  | 13.00 | 22.02 | 100.00 | 0.00 | 0.00 | 0.15 |  | too thin |
| score_setup_70 | 3 | 2 | 1.00 | 100.00 | 43.85 | 100.00 |  | 13.00 | 22.02 | 100.00 | 0.00 | 0.00 | 0.12 |  | too thin |
| score_70 | 4 | 1 | 1.00 | 75.00 | 30.06 | 95.44 | 71.05 | 1.77 | 10.79 | 75.00 | 25.00 | 0.00 | 0.08 |  | too thin |
| score_92 | 4 | 1 | 1.00 | 75.00 | 30.06 | 95.44 | 78.50 | -2.11 | 6.91 | 75.00 | 25.00 | 0.00 | 0.11 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 3 | 2 | 1.00 | 100.00 | 43.85 | 100.00 |  | 13.00 | 22.02 | 100.00 | 0.00 | 0.00 | 0.12 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 1 | 4 | 1.00 | 100.00 | 20.65 | 100.00 |  | 13.00 | 22.02 | 100.00 | 0.00 | 0.00 | 0.04 |  | too thin |
| time_0945-1030 | 4 | 1 | 1.00 | 50.00 | 15.00 | 85.00 | 68.51 | -7.64 | 1.38 | 50.00 | 50.00 | 0.00 | 0.11 |  | too thin |
| time_1130-1300 | 4 | 1 | 1.00 | 50.00 | 15.00 | 85.00 | 68.81 | -7.84 | 1.18 | 50.00 | 50.00 | 0.00 | 0.11 |  | too thin |
| time_1030-1130 | 4 | 1 | 1.00 | 50.00 | 15.00 | 85.00 | 74.82 | -12.82 | -3.80 | 50.00 | 50.00 | 0.00 | 0.09 |  | too thin |

### Replay (history re-run through the same rules)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 150 | 0 | 30.00 | 60.00 | 52.00 | 67.50 | 71.52 | -5.26 | 0.00 | 60.00 | 38.00 | 2.00 | 0.36 |  | control |
| control_random_hiatr | 150 | 0 | 30.00 | 62.67 | 54.70 | 70.00 | 73.62 | -5.40 | 0.00 | 62.67 | 37.33 | 0.00 | 0.10 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_hot | 149 | 0 | 30.00 | 66.44 | 58.53 | 73.53 | 73.61 | -3.52 | 1.73 | 65.77 | 33.56 | 0.67 | 0.34 | 0.28 | no edge |
| dot_fire_after_hot | 150 | 0 | 30.00 | 61.33 | 53.35 | 68.75 | 73.60 | -6.04 | -0.79 | 61.33 | 38.67 | 0.00 | 0.31 | 0.60 | no edge |
| dot_compressing_black | 150 | 0 | 30.00 | 58.67 | 50.67 | 66.23 | 73.18 | -7.04 | -1.78 | 58.67 | 41.33 | 0.00 | 0.39 | 0.78 | no edge |
| dot_fire_after_black | 29 | 0 | 22.00 | 55.17 | 37.55 | 71.59 | 75.01 | -10.32 | -5.07 | 55.17 | 44.83 | 0.00 | 0.47 | 0.88 | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 131 | 0 | 30.00 | 65.65 | 57.18 | 73.23 | 74.74 | -4.68 | 0.72 | 65.65 | 34.35 | 0.00 | 0.13 | 0.60 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 150 | 0 | 30.00 | 69.33 | 61.55 | 76.15 | 75.11 | -3.01 | 2.24 | 69.33 | 30.00 | 0.67 | 0.37 | 0.28 | no edge |
| mom_run_1 | 143 | 0 | 30.00 | 59.44 | 51.25 | 67.14 | 74.13 | -7.38 | -2.13 | 59.44 | 40.56 | 0.00 | 0.43 | 0.79 | no edge |
| mom_run_2 | 149 | 0 | 30.00 | 57.05 | 49.02 | 64.72 | 74.40 | -8.81 | -3.56 | 57.05 | 42.28 | 0.67 | 0.39 | 0.88 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 109 | 0 | 28.00 | 70.64 | 61.51 | 78.37 | 74.25 | -1.82 | 3.43 | 70.64 | 29.36 | 0.00 | 0.21 | 0.20 | no edge |
| score_85 | 150 | 0 | 30.00 | 66.00 | 58.10 | 73.10 | 73.63 | -3.76 | 1.50 | 66.00 | 34.00 | 0.00 | 0.20 | 0.34 | no edge |
| score_70 | 150 | 0 | 30.00 | 66.00 | 58.10 | 73.10 | 74.03 | -4.02 | 1.24 | 66.00 | 34.00 | 0.00 | 0.27 | 0.35 | no edge |
| score_setup_70 | 150 | 0 | 30.00 | 65.33 | 57.42 | 72.48 | 74.30 | -4.53 | 0.72 | 65.33 | 34.67 | 0.00 | 0.27 | 0.41 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 150 | 0 | 30.00 | 71.33 | 63.63 | 77.97 | 72.18 | -0.39 | 4.86 | 71.33 | 28.67 | 0.00 | 0.28 | 0.02 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_0945-1030 | 150 | 0 | 30.00 | 66.00 | 58.10 | 73.10 | 74.46 | -4.29 | 0.97 | 65.33 | 34.00 | 0.67 | 0.36 | 0.41 | no edge |
| time_1030-1130 | 150 | 0 | 30.00 | 62.67 | 54.70 | 70.00 | 75.06 | -6.46 | -1.21 | 62.67 | 37.33 | 0.00 | 0.27 | 0.63 | no edge |
| time_1130-1300 | 150 | 0 | 30.00 | 54.67 | 46.68 | 62.42 | 74.94 | -10.42 | -5.17 | 54.00 | 46.00 | 0.00 | 0.42 | 0.90 | no edge |
| time_1300-1500 | 149 | 0 | 30.00 | 55.03 | 47.02 | 62.79 | 75.75 | -11.11 | -5.85 | 55.03 | 43.62 | 1.34 | 0.75 | 0.90 | no edge |

## Profile B: 21 DTE, 7-day max (leverage 10x, theta 2.3%/day)

### Forward test (real time)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 3 | 2 | 1.00 | 66.67 | 20.77 | 93.85 | 74.68 | -4.11 | 0.00 | 66.67 | 33.33 | 0.00 | 0.03 |  | control |
| control_random_hiatr | 3 | 2 | 1.00 | 0.00 | 0.00 | 56.15 |  | -32.61 | 0.00 | 0.00 | 100.00 | 0.00 | 0.06 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_black | 3 | 2 | 1.00 | 100.00 | 43.85 | 100.00 |  | 13.00 | 17.11 | 100.00 | 0.00 | 0.00 | 0.07 |  | too thin |
| dot_compressing_hot | 3 | 2 | 1.00 | 100.00 | 43.85 | 100.00 |  | 13.00 | 17.11 | 100.00 | 0.00 | 0.00 | 0.17 |  | too thin |
| dot_fire_after_hot | 2 | 3 | 1.00 | 100.00 | 34.24 | 100.00 |  | 13.00 | 17.11 | 100.00 | 0.00 | 0.00 | 0.18 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 4 | 1 | 1.00 | 75.00 | 30.06 | 95.44 | 70.50 | 1.98 | 34.60 | 75.00 | 25.00 | 0.00 | 0.03 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_1 | 4 | 1 | 1.00 | 100.00 | 51.01 | 100.00 |  | 13.00 | 17.11 | 100.00 | 0.00 | 0.00 | 0.18 |  | too thin |
| mom_run_2 | 3 | 2 | 1.00 | 100.00 | 43.85 | 100.00 |  | 13.00 | 17.11 | 100.00 | 0.00 | 0.00 | 0.18 |  | too thin |
| mom_run_3plus | 1 | 4 | 1.00 | 100.00 | 20.65 | 100.00 |  | 13.00 | 17.11 | 100.00 | 0.00 | 0.00 | 0.15 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 2 | 3 | 1.00 | 100.00 | 34.24 | 100.00 |  | 13.00 | 17.11 | 100.00 | 0.00 | 0.00 | 0.18 |  | too thin |
| score_setup_70 | 3 | 2 | 1.00 | 100.00 | 43.85 | 100.00 |  | 13.00 | 17.11 | 100.00 | 0.00 | 0.00 | 0.17 |  | too thin |
| score_70 | 4 | 1 | 1.00 | 75.00 | 30.06 | 95.44 | 68.85 | 2.57 | 6.68 | 75.00 | 25.00 | 0.00 | 0.10 |  | too thin |
| score_92 | 2 | 3 | 1.00 | 50.00 | 9.45 | 90.55 | 70.15 | -8.78 | -4.67 | 50.00 | 50.00 | 0.00 | 0.08 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 3 | 2 | 1.00 | 100.00 | 43.85 | 100.00 |  | 13.00 | 17.11 | 100.00 | 0.00 | 0.00 | 0.17 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_0945-1030 | 1 | 4 | 1.00 | 100.00 | 20.65 | 100.00 |  | 13.00 | 17.11 | 100.00 | 0.00 | 0.00 | 0.01 |  | too thin |
| time_1130-1300 | 2 | 3 | 1.00 | 100.00 | 34.24 | 100.00 |  | 13.00 | 17.11 | 100.00 | 0.00 | 0.00 | 0.10 |  | too thin |
| time_1030-1130 | 1 | 4 | 1.00 | 0.00 | 0.00 | 79.35 |  | -30.56 | -26.45 | 0.00 | 100.00 | 0.00 | 0.02 |  | too thin |
| time_1300-1500 | 0 | 5 |  |  |  |  |  |  |  |  |  |  |  |  | too thin |

### Replay (history re-run through the same rules)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 148 | 2 | 30.00 | 62.16 | 54.13 | 69.57 | 71.46 | -4.23 | 0.00 | 62.16 | 37.84 | 0.00 | 0.93 |  | control |
| control_random_hiatr | 150 | 0 | 30.00 | 57.33 | 49.33 | 64.97 | 73.10 | -7.62 | 0.00 | 57.33 | 42.67 | 0.00 | 0.31 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_compressing_hot | 149 | 0 | 30.00 | 61.74 | 53.74 | 69.16 | 73.33 | -5.65 | -1.41 | 61.74 | 38.26 | 0.00 | 1.00 | 0.69 | no edge |
| dot_compressing_black | 149 | 1 | 30.00 | 60.40 | 52.38 | 67.90 | 73.03 | -6.09 | -1.85 | 60.40 | 39.60 | 0.00 | 0.87 | 0.74 | no edge |
| dot_fire_after_hot | 150 | 0 | 30.00 | 60.00 | 52.00 | 67.50 | 73.73 | -6.79 | -2.56 | 60.00 | 40.00 | 0.00 | 0.91 | 0.76 | no edge |
| dot_fire_after_black | 29 | 0 | 22.00 | 55.17 | 37.55 | 71.59 | 75.01 | -10.32 | -6.09 | 55.17 | 44.83 | 0.00 | 1.12 | 0.93 | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 131 | 0 | 30.00 | 62.60 | 54.06 | 70.41 | 73.18 | -5.13 | 2.49 | 62.60 | 37.40 | 0.00 | 0.32 | 0.44 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 150 | 0 | 30.00 | 66.00 | 58.10 | 73.10 | 74.44 | -4.29 | -0.06 | 66.00 | 33.33 | 0.67 | 0.91 | 0.52 | no edge |
| mom_run_1 | 142 | 1 | 30.00 | 60.56 | 52.35 | 68.22 | 74.13 | -6.82 | -2.58 | 60.56 | 39.44 | 0.00 | 1.18 | 0.75 | no edge |
| mom_run_2 | 148 | 1 | 30.00 | 55.41 | 47.36 | 63.18 | 73.39 | -8.79 | -4.55 | 55.41 | 44.59 | 0.00 | 1.21 | 0.92 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_92 | 109 | 0 | 28.00 | 70.64 | 61.51 | 78.37 | 73.94 | -1.65 | 2.59 | 70.64 | 29.36 | 0.00 | 0.54 | 0.30 | no edge |
| score_85 | 150 | 0 | 30.00 | 66.00 | 58.10 | 73.10 | 74.71 | -4.48 | -0.25 | 66.00 | 34.00 | 0.00 | 0.68 | 0.55 | no edge |
| score_70 | 150 | 0 | 30.00 | 62.00 | 54.02 | 69.38 | 74.87 | -6.66 | -2.43 | 62.00 | 38.00 | 0.00 | 0.69 | 0.77 | no edge |
| score_setup_70 | 150 | 0 | 30.00 | 61.33 | 53.35 | 68.75 | 74.83 | -6.97 | -2.73 | 61.33 | 38.67 | 0.00 | 0.71 | 0.78 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 149 | 1 | 30.00 | 65.77 | 57.84 | 72.91 | 73.02 | -3.49 | 0.74 | 65.77 | 34.23 | 0.00 | 0.86 | 0.41 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_0945-1030 | 149 | 1 | 30.00 | 65.10 | 57.15 | 72.29 | 77.11 | -6.82 | -2.59 | 65.10 | 34.90 | 0.00 | 0.83 | 0.74 | no edge |
| time_1030-1130 | 150 | 0 | 30.00 | 57.33 | 49.33 | 64.97 | 73.39 | -7.85 | -3.61 | 57.33 | 42.67 | 0.00 | 0.71 | 0.84 | no edge |
| time_1130-1300 | 149 | 1 | 30.00 | 57.72 | 49.69 | 65.36 | 74.55 | -8.60 | -4.36 | 57.72 | 42.28 | 0.00 | 0.94 | 0.87 | no edge |
| time_1300-1500 | 148 | 1 | 30.00 | 51.35 | 43.37 | 59.27 | 74.88 | -12.17 | -7.94 | 51.35 | 48.65 | 0.00 | 1.53 | 0.97 | no edge |

## Live vs recomputed (data quality)

| date | live_rows | recomputed_rows | matched | missed_live |
|---|---|---|---|---|
| 2026-11-13 | 685 | 683 | 683 | 0 |
| 2026-11-16 | 670 | 670 | 670 | 0 |
