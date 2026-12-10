# Strategy tester summary - scored with YOUR exit plan

Updated through **2026-12-10** | 45 entry days (Mon-Thu only) | 19 variants

Every hypothetical entry is followed with your plan: take profit at **+13%** on the option (resting limit), stop at **-25%** (alert, sold at the next open, less 2.5% half-spread), otherwise a time stop at the open of the 12:45 PT bar on the last day. No fixed 2-hour hold.

Option return is MODELLED from the stock move: `option % = leverage x stock % - theta % per calendar day x days held` (constants in `tester/variants.py`, taken from your own option quotes). It ignores gamma and implied-volatility changes, so treat it as an estimate, not real option P&L. `avg_ret` = average option % per trade. `win_pct` = share of trades with a positive return. `be_win` = the win rate this variant needs to break even given its own average win and loss. `target_pct / stop_pct / time_pct` = how trades ended. `pending` = still open (not counted). `vs_control` = `avg_ret` minus the random 1H-ribbon control with the same exits. `p_luck` = chance noise alone matches the difference (paired by day).

With 17 variants compared, a few will look good by chance. Trust a variant only if it also holds in `forward` data.

Reality check: with a +13% target and losses of -25% or worse, the break-even win rate (`be_win`) is far above 50%, so `avg_ret` above zero is the bar, not a win rate above 50%.

## Profile A: 7 DTE, 2-day max (leverage 16x, theta 6.5%/day)

### Forward test, real-time Schwab data only (primary)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random_hiatr | 20 | 0 | 4 | 60.00 | 38.66 | 78.12 | 73.22 | -6.42 | 0.00 | 60.00 | 40.00 | 0.00 | 0.07 |  | control |
| control_random | 20 | 0 | 4 | 50.00 | 29.93 | 70.07 | 72.43 | -10.58 | 0.00 | 50.00 | 50.00 | 0.00 | 0.33 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 20 | 0 | 4 | 70.00 | 48.10 | 85.45 | 70.06 | -0.03 | 10.55 | 70.00 | 25.00 | 5.00 | 0.34 |  | too thin |
| dot_compressing_black | 19 | 1 | 4 | 68.42 | 46.01 | 84.64 | 70.55 | -0.94 | 9.64 | 68.42 | 31.58 | 0.00 | 0.27 |  | too thin |
| dot_fire_after_black | 3 | 0 | 2 | 33.33 | 6.15 | 79.23 | 68.99 | -14.94 | -4.36 | 33.33 | 66.67 | 0.00 | 0.10 |  | too thin |
| dot_compressing_hot | 20 | 0 | 4 | 40.00 | 21.88 | 61.34 | 73.75 | -16.72 | -6.14 | 40.00 | 60.00 | 0.00 | 0.33 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 20 | 0 | 4 | 65.00 | 43.29 | 81.88 | 72.03 | -3.27 | 3.15 | 65.00 | 35.00 | 0.00 | 0.11 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 20 | 0 | 4 | 60.00 | 38.66 | 78.12 | 72.14 | -5.67 | 4.91 | 60.00 | 35.00 | 5.00 | 0.46 |  | too thin |
| mom_run_2 | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 70.81 | -11.49 | -0.91 | 45.00 | 55.00 | 0.00 | 0.33 |  | too thin |
| mom_run_1 | 20 | 0 | 4 | 40.00 | 21.88 | 61.34 | 71.35 | -14.22 | -3.64 | 40.00 | 60.00 | 0.00 | 0.30 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 20 | 0 | 4 | 60.00 | 38.66 | 78.12 | 73.11 | -6.34 | 4.24 | 60.00 | 40.00 | 0.00 | 0.15 |  | too thin |
| score_92 | 18 | 0 | 4 | 55.56 | 33.72 | 75.44 | 73.19 | -8.55 | 2.03 | 55.56 | 44.44 | 0.00 | 0.20 |  | too thin |
| score_70 | 20 | 0 | 4 | 50.00 | 29.93 | 70.07 | 71.58 | -9.87 | 0.71 | 50.00 | 50.00 | 0.00 | 0.20 |  | too thin |
| score_setup_70 | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 71.68 | -12.25 | -1.67 | 45.00 | 50.00 | 5.00 | 0.31 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 20 | 0 | 4 | 50.00 | 29.93 | 70.07 | 71.20 | -9.57 | 1.01 | 50.00 | 45.00 | 5.00 | 0.32 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 20 | 0 | 4 | 65.00 | 43.29 | 81.88 | 72.37 | -3.26 | 7.32 | 60.00 | 35.00 | 5.00 | 0.62 |  | too thin |
| time_1030-1130 | 20 | 0 | 4 | 60.00 | 38.66 | 78.12 | 70.21 | -4.45 | 6.13 | 60.00 | 40.00 | 0.00 | 0.15 |  | too thin |
| time_1130-1300 | 20 | 0 | 4 | 50.00 | 29.93 | 70.07 | 70.27 | -8.86 | 1.72 | 50.00 | 50.00 | 0.00 | 0.12 |  | too thin |
| time_0945-1030 | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 70.94 | -11.61 | -1.03 | 45.00 | 45.00 | 10.00 | 0.51 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 75 | 0 | 15 | 53.33 | 42.16 | 64.18 | 72.13 | -8.77 | 0.00 | 53.33 | 45.33 | 1.33 | 0.35 |  | control |
| control_random_hiatr | 72 | 0 | 15 | 55.56 | 44.09 | 66.46 | 74.17 | -9.37 | 0.00 | 55.56 | 44.44 | 0.00 | 0.07 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 16 | 0 | 10 | 68.75 | 44.40 | 85.84 | 71.21 | -1.11 | 7.66 | 68.75 | 31.25 | 0.00 | 0.19 | 0.11 | too thin |
| dot_compressing_black | 74 | 1 | 15 | 63.51 | 52.13 | 73.56 | 73.45 | -4.87 | 3.90 | 63.51 | 35.14 | 1.35 | 0.42 | 0.16 | no edge |
| dot_fire_after_hot | 73 | 0 | 15 | 63.01 | 51.55 | 73.18 | 74.29 | -5.70 | 3.07 | 63.01 | 35.62 | 1.37 | 0.26 | 0.19 | no edge |
| dot_compressing_hot | 73 | 0 | 15 | 45.21 | 34.31 | 56.58 | 75.09 | -14.71 | -5.94 | 42.47 | 54.79 | 2.74 | 0.47 | 0.82 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 64 | 0 | 15 | 56.25 | 44.09 | 67.71 | 73.13 | -8.17 | 1.20 | 56.25 | 43.75 | 0.00 | 0.07 | 0.36 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_3plus | 75 | 0 | 15 | 61.33 | 50.02 | 71.54 | 74.01 | -6.34 | 2.43 | 61.33 | 37.33 | 1.33 | 0.32 | 0.31 | no edge |
| mom_run_1 | 72 | 0 | 15 | 56.94 | 45.44 | 67.74 | 75.10 | -9.08 | -0.31 | 54.17 | 43.06 | 2.78 | 0.44 | 0.48 | no edge |
| mom_run_2 | 75 | 0 | 15 | 50.67 | 39.60 | 61.67 | 72.83 | -10.60 | -1.83 | 50.67 | 49.33 | 0.00 | 0.32 | 0.65 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_85 | 74 | 0 | 15 | 56.76 | 45.41 | 67.43 | 74.88 | -9.38 | -0.61 | 56.76 | 43.24 | 0.00 | 0.23 | 0.54 | no edge |
| score_70 | 75 | 0 | 15 | 52.00 | 40.87 | 62.93 | 74.04 | -11.04 | -2.27 | 52.00 | 48.00 | 0.00 | 0.22 | 0.63 | no edge |
| score_setup_70 | 75 | 0 | 15 | 50.67 | 39.60 | 61.67 | 74.03 | -11.70 | -2.93 | 50.67 | 48.00 | 1.33 | 0.28 | 0.68 | no edge |
| score_92 | 63 | 0 | 14 | 50.79 | 38.76 | 62.73 | 75.20 | -12.79 | -4.02 | 50.79 | 49.21 | 0.00 | 0.15 | 0.73 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 75 | 0 | 15 | 54.67 | 43.45 | 65.43 | 73.90 | -9.58 | -0.81 | 54.67 | 44.00 | 1.33 | 0.29 | 0.55 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 75 | 0 | 15 | 69.33 | 58.17 | 78.61 | 75.79 | -3.43 | 5.34 | 65.33 | 32.00 | 2.67 | 0.69 | 0.08 | no edge |
| time_1130-1300 | 75 | 0 | 15 | 60.00 | 48.69 | 70.34 | 73.62 | -6.71 | 2.06 | 60.00 | 38.67 | 1.33 | 0.41 | 0.33 | no edge |
| time_1030-1130 | 75 | 0 | 15 | 60.00 | 48.69 | 70.34 | 74.73 | -7.58 | 1.19 | 60.00 | 40.00 | 0.00 | 0.20 | 0.41 | no edge |
| time_0945-1030 | 73 | 0 | 15 | 52.05 | 40.78 | 63.12 | 74.65 | -11.59 | -2.82 | 52.05 | 45.21 | 2.74 | 0.29 | 0.65 | no edge |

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
| control_random | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 69.72 | -10.61 | 0.00 | 45.00 | 55.00 | 0.00 | 0.50 |  | control |
| control_random_hiatr | 20 | 0 | 4 | 45.00 | 25.82 | 65.79 | 72.01 | -12.54 | 0.00 | 45.00 | 55.00 | 0.00 | 0.16 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 17 | 3 | 4 | 58.82 | 36.01 | 78.39 | 72.08 | -6.17 | 4.44 | 58.82 | 41.18 | 0.00 | 0.76 |  | too thin |
| dot_compressing_black | 17 | 3 | 4 | 64.71 | 41.30 | 82.69 | 78.54 | -8.38 | 2.23 | 64.71 | 35.29 | 0.00 | 0.94 |  | too thin |
| dot_compressing_hot | 18 | 2 | 4 | 44.44 | 24.56 | 66.28 | 72.95 | -13.70 | -3.08 | 44.44 | 55.56 | 0.00 | 0.66 |  | too thin |
| dot_fire_after_black | 3 | 0 | 2 | 66.67 | 20.77 | 93.85 | 87.82 | -22.58 | -11.97 | 66.67 | 33.33 | 0.00 | 0.68 |  | too thin |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 19 | 1 | 4 | 57.89 | 36.28 | 76.86 | 75.39 | -9.24 | 3.30 | 57.89 | 42.11 | 0.00 | 0.34 |  | too thin |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_2 | 17 | 3 | 4 | 58.82 | 36.01 | 78.39 | 71.74 | -5.94 | 4.67 | 58.82 | 41.18 | 0.00 | 0.47 |  | too thin |
| mom_run_3plus | 18 | 2 | 4 | 55.56 | 33.72 | 75.44 | 73.06 | -8.45 | 2.17 | 55.56 | 44.44 | 0.00 | 0.87 |  | too thin |
| mom_run_1 | 17 | 3 | 4 | 47.06 | 26.16 | 69.04 | 73.60 | -13.07 | -2.46 | 47.06 | 52.94 | 0.00 | 0.47 |  | too thin |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 19 | 1 | 4 | 52.63 | 31.71 | 72.67 | 71.65 | -8.72 | 1.89 | 52.63 | 47.37 | 0.00 | 0.81 |  | too thin |
| score_85 | 20 | 0 | 4 | 50.00 | 29.93 | 70.07 | 72.08 | -10.28 | 0.34 | 50.00 | 50.00 | 0.00 | 0.38 |  | too thin |
| score_setup_70 | 18 | 2 | 4 | 44.44 | 24.56 | 66.28 | 70.23 | -11.26 | -0.65 | 44.44 | 55.56 | 0.00 | 0.81 |  | too thin |
| score_92 | 17 | 1 | 4 | 47.06 | 26.16 | 69.04 | 72.58 | -12.10 | -1.49 | 47.06 | 52.94 | 0.00 | 0.24 |  | too thin |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 16 | 4 | 4 | 50.00 | 28.00 | 72.00 | 71.47 | -9.78 | 0.83 | 50.00 | 50.00 | 0.00 | 0.89 |  | too thin |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 15 | 5 | 4 | 73.33 | 48.05 | 89.10 | 79.21 | -3.67 | 6.94 | 73.33 | 26.67 | 0.00 | 0.88 |  | too thin |
| time_1030-1130 | 18 | 2 | 4 | 61.11 | 38.62 | 79.70 | 73.97 | -6.42 | 4.19 | 61.11 | 38.89 | 0.00 | 0.31 |  | too thin |
| time_1130-1300 | 19 | 1 | 4 | 52.63 | 31.71 | 72.67 | 76.27 | -12.95 | -2.34 | 52.63 | 47.37 | 0.00 | 0.36 |  | too thin |
| time_0945-1030 | 19 | 1 | 4 | 42.11 | 23.14 | 63.72 | 72.12 | -13.99 | -3.38 | 42.11 | 57.89 | 0.00 | 0.91 |  | too thin |

### Forward test, all forward days (before the Schwab era the data was delayed Yahoo)

#### control

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 75 | 0 | 15 | 56.00 | 44.75 | 66.67 | 70.78 | -6.58 | 0.00 | 56.00 | 44.00 | 0.00 | 0.71 |  | control |
| control_random_hiatr | 72 | 0 | 15 | 54.17 | 42.74 | 65.17 | 72.57 | -8.72 | 0.00 | 54.17 | 45.83 | 0.00 | 0.20 |  | control |

#### squeeze dot

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_hot | 70 | 3 | 15 | 61.43 | 49.72 | 71.95 | 71.98 | -4.90 | 1.68 | 61.43 | 38.57 | 0.00 | 0.68 | 0.36 | no edge |
| dot_compressing_black | 71 | 4 | 15 | 59.15 | 47.54 | 69.83 | 74.50 | -7.82 | -1.25 | 59.15 | 40.85 | 0.00 | 0.81 | 0.73 | no edge |
| dot_fire_after_black | 15 | 1 | 10 | 66.67 | 41.71 | 84.82 | 80.04 | -8.71 | -2.14 | 66.67 | 33.33 | 0.00 | 1.08 | 0.71 | too thin |
| dot_compressing_hot | 70 | 3 | 15 | 52.86 | 41.32 | 64.10 | 73.24 | -9.73 | -3.15 | 51.43 | 47.14 | 1.43 | 0.95 | 0.70 | no edge |

#### volatility candidate

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hot_fire_hiatr | 63 | 1 | 15 | 53.97 | 41.79 | 65.69 | 74.21 | -10.21 | -1.48 | 53.97 | 46.03 | 0.00 | 0.27 | 0.68 | no edge |

#### momentum bars

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_2 | 72 | 3 | 15 | 61.11 | 49.56 | 71.53 | 71.51 | -4.75 | 1.83 | 61.11 | 38.89 | 0.00 | 0.70 | 0.35 | no edge |
| mom_run_1 | 69 | 3 | 15 | 62.32 | 50.52 | 72.82 | 74.07 | -5.82 | 0.76 | 60.87 | 37.68 | 1.45 | 0.93 | 0.44 | no edge |
| mom_run_3plus | 73 | 2 | 15 | 57.53 | 46.10 | 68.22 | 71.85 | -6.61 | -0.03 | 57.53 | 42.47 | 0.00 | 0.69 | 0.49 | no edge |

#### opp score

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 74 | 1 | 15 | 56.76 | 45.41 | 67.43 | 71.28 | -6.57 | 0.01 | 56.76 | 43.24 | 0.00 | 0.64 | 0.49 | no edge |
| score_setup_70 | 73 | 2 | 15 | 54.79 | 43.42 | 65.69 | 71.01 | -7.27 | -0.69 | 54.79 | 45.21 | 0.00 | 0.67 | 0.52 | no edge |
| score_85 | 74 | 0 | 15 | 54.05 | 42.78 | 64.93 | 71.73 | -8.13 | -1.55 | 54.05 | 45.95 | 0.00 | 0.56 | 0.63 | no edge |
| score_92 | 62 | 1 | 14 | 50.00 | 37.92 | 62.08 | 72.20 | -10.38 | -3.80 | 50.00 | 50.00 | 0.00 | 0.37 | 0.74 | no edge |

#### screener rule

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 71 | 4 | 15 | 54.93 | 43.40 | 65.95 | 72.39 | -8.22 | -1.65 | 54.93 | 45.07 | 0.00 | 0.84 | 0.63 | no edge |

#### time of day

| variant | n | pending | days | win_pct | win_lo | win_hi | be_win | avg_ret | vs_control | target_pct | stop_pct | time_pct | avg_days | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1300-1500 | 70 | 5 | 15 | 70.00 | 58.46 | 79.46 | 75.72 | -3.06 | 3.52 | 70.00 | 30.00 | 0.00 | 1.13 | 0.18 | no edge |
| time_1030-1130 | 73 | 2 | 15 | 60.27 | 48.81 | 70.71 | 73.16 | -6.24 | 0.34 | 60.27 | 39.73 | 0.00 | 0.37 | 0.44 | no edge |
| time_1130-1300 | 74 | 1 | 15 | 58.11 | 46.74 | 68.68 | 74.30 | -8.19 | -1.61 | 58.11 | 40.54 | 1.35 | 0.94 | 0.59 | no edge |
| time_0945-1030 | 72 | 1 | 15 | 47.22 | 36.13 | 58.60 | 73.59 | -12.98 | -6.40 | 47.22 | 52.78 | 0.00 | 0.61 | 0.84 | no edge |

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
| 2026-11-27 | 639 | 639 | 639 | 0 |
| 2026-11-30 | 679 | 679 | 679 | 0 |
| 2026-12-01 | 685 | 685 | 685 | 0 |
| 2026-12-02 | 699 | 699 | 699 | 0 |
| 2026-12-03 | 582 | 582 | 582 | 0 |
| 2026-12-04 | 680 | 680 | 680 | 0 |
| 2026-12-07 | 690 | 690 | 690 | 0 |
| 2026-12-08 | 718 | 718 | 718 | 0 |
| 2026-12-09 | 696 | 696 | 696 | 0 |
| 2026-12-10 | 719 | 719 | 719 | 0 |
