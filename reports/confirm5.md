# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 12 | 613 | 17.29 | -6.53 | -4.38 | 62.26 | -5.59 | 60.95 | 1.21 | 0.49 | no gain |
| control_random | 4 | 59 | 13.56 | -8.49 | 7.20 | 87.50 | -6.55 | 56.86 | 13.76 |  | too thin |
| control_random_hiatr | 3 | 57 | 7.02 | -11.13 | -23.75 | 25.00 | -5.03 | 60.38 | -18.72 |  | too thin |
| dot_compressing_black | 7 | 57 | 17.54 | -3.02 | -2.48 | 70.00 | -5.15 | 63.83 | 2.68 |  | too thin |
| dot_compressing_hot | 7 | 55 | 23.64 | -12.21 | 2.01 | 69.23 | -9.41 | 54.76 | 11.42 |  | too thin |
| dot_fire_after_black | 1 | 14 | 7.14 | 1.27 | 13.00 | 100.00 | -3.56 | 61.54 | 16.56 |  | too thin |
| dot_fire_after_hot | 4 | 58 | 6.90 | -6.88 | -10.76 | 50.00 | -10.62 | 48.15 | -0.14 |  | too thin |
| hot_fire_hiatr | 1 | 49 | 4.08 | -10.44 | -10.99 | 50.00 | -8.95 | 53.19 | -2.04 |  | too thin |
| mom_run_1 | 9 | 57 | 26.32 | -6.68 | 3.32 | 73.33 | -3.47 | 64.29 | 6.79 | 0.49 | too thin |
| mom_run_2 | 6 | 60 | 20.00 | -10.36 | 1.44 | 75.00 | -8.07 | 54.17 | 9.50 |  | too thin |
| mom_run_3plus | 5 | 60 | 10.00 | -5.63 | -8.57 | 50.00 | -7.43 | 55.56 | -1.14 |  | too thin |
| score_70 | 5 | 60 | 11.67 | -10.00 | -12.69 | 42.86 | -7.66 | 54.72 | -5.03 |  | too thin |
| score_85 | 7 | 59 | 15.25 | -8.67 | -7.54 | 55.56 | -7.95 | 54.00 | 0.41 |  | too thin |
| score_92 | 5 | 50 | 18.00 | -9.36 | -2.75 | 66.67 | -6.45 | 58.54 | 3.70 |  | too thin |
| score_setup_70 | 6 | 60 | 15.00 | -9.95 | -6.98 | 55.56 | -6.53 | 56.86 | -0.45 |  | too thin |
| screener_top5 | 6 | 59 | 15.25 | -7.40 | -2.21 | 66.67 | -5.95 | 60.00 | 3.74 |  | too thin |
| time_0945-1030 | 11 | 58 | 53.45 | -9.95 | -9.67 | 51.61 | -14.34 | 40.74 | 4.67 | 0.25 | too thin |
| time_1030-1130 | 5 | 60 | 10.00 | -7.85 | 6.21 | 83.33 | -3.82 | 64.81 | 10.03 |  | too thin |
| time_1130-1300 | 3 | 58 | 5.17 | -6.55 | -0.79 | 66.67 | -7.47 | 60.00 | 6.67 |  | too thin |
| time_1300-1500 | 9 | 55 | 23.64 | -3.33 | -9.21 | 53.85 | 2.14 | 78.57 | -11.35 | 0.08 | too thin |

## plan13 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 1 | 58 | 22.41 | -11.73 | -10.17 | 46.15 | -16.13 | 37.78 | 5.97 |  | too thin |
| control_random | 0 | 5 | 0.00 | -15.29 |  |  | -14.36 | 40.00 |  |  | too thin |
| control_random_hiatr | 0 | 5 | 0.00 | -25.41 |  |  | -32.21 | 0.00 |  |  | too thin |
| dot_compressing_black | 1 | 5 | 20.00 | 2.39 | 13.00 | 100.00 | -9.84 | 50.00 | 22.84 |  | too thin |
| dot_compressing_hot | 0 | 5 | 0.00 | -11.57 |  |  | -12.14 | 60.00 |  |  | too thin |
| dot_fire_after_black | 0 | 1 | 0.00 | -29.37 |  |  | -28.44 | 0.00 |  |  | too thin |
| dot_fire_after_hot | 0 | 5 | 0.00 | -5.35 |  |  | -13.13 | 40.00 |  |  | too thin |
| hot_fire_hiatr | 0 | 5 | 0.00 | -21.53 |  |  | -23.06 | 20.00 |  |  | too thin |
| mom_run_1 | 1 | 5 | 20.00 | -13.42 | -31.17 | 0.00 | -21.17 | 25.00 | -10.00 |  | too thin |
| mom_run_2 | 1 | 5 | 40.00 | -25.27 | -9.09 | 50.00 | -30.14 | 0.00 | 21.06 |  | too thin |
| mom_run_3plus | 0 | 5 | 0.00 | 2.35 |  |  | -5.99 | 60.00 |  |  | too thin |
| score_70 | 0 | 5 | 0.00 | -5.66 |  |  | -14.43 | 40.00 |  |  | too thin |
| score_85 | 1 | 5 | 20.00 | -5.35 | 13.00 | 100.00 | -9.30 | 50.00 | 22.30 |  | too thin |
| score_92 | 1 | 5 | 40.00 | 4.69 | 13.00 | 100.00 | -2.92 | 66.67 | 15.92 |  | too thin |
| score_setup_70 | 0 | 5 | 0.00 | -5.35 |  |  | -13.13 | 40.00 |  |  | too thin |
| screener_top5 | 0 | 5 | 0.00 | 4.36 |  |  | -4.22 | 60.00 |  |  | too thin |
| time_0945-1030 | 0 | 5 | 100.00 | -16.49 | -13.32 | 40.00 |  |  |  |  | too thin |
| time_1030-1130 | 1 | 5 | 20.00 | -15.66 | 13.00 | 100.00 | -20.15 | 25.00 | 33.15 |  | too thin |
| time_1130-1300 | 0 | 5 | 0.00 | -3.55 |  |  | -15.59 | 40.00 |  |  | too thin |
| time_1300-1500 | 1 | 5 | 40.00 | -13.87 | -27.60 | 0.00 | -1.73 | 66.67 | -25.87 |  | too thin |

## plan13 / profile A / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 30 | 1550 | 20.58 | -6.09 | -5.43 | 61.13 | -5.80 | 61.33 | 0.37 | 0.95 | replay (not scored) |
| control_random | 15 | 150 | 12.67 | -6.11 | -8.83 | 52.63 | -3.74 | 64.12 | -5.09 | 0.08 | replay (not scored) |
| control_random_hiatr | 14 | 150 | 12.00 | -5.48 | -5.12 | 61.11 | -6.51 | 56.82 | 1.39 | 0.70 | replay (not scored) |
| dot_compressing_black | 24 | 150 | 26.00 | -6.00 | -7.19 | 58.97 | -2.58 | 66.67 | -4.61 | 0.32 | replay (not scored) |
| dot_compressing_hot | 28 | 149 | 36.91 | -3.22 | -0.05 | 70.91 | -5.32 | 62.77 | 5.27 | 0.56 | replay (not scored) |
| dot_fire_after_black | 1 | 29 | 3.45 | -8.41 | -29.99 | 0.00 | -7.72 | 53.57 | -22.28 |  | replay (not scored) |
| dot_fire_after_hot | 12 | 150 | 10.00 | -4.37 | -8.82 | 53.33 | -7.34 | 56.30 | -1.49 | 0.22 | replay (not scored) |
| hot_fire_hiatr | 9 | 131 | 7.63 | -4.12 | 2.52 | 80.00 | -5.10 | 61.98 | 7.62 | 0.54 | replay (not scored) |
| mom_run_1 | 28 | 143 | 38.46 | -6.10 | -3.98 | 63.64 | -4.98 | 62.50 | 1.00 | 0.73 | replay (not scored) |
| mom_run_2 | 21 | 149 | 22.15 | -7.94 | 2.52 | 75.76 | -10.94 | 54.31 | 13.46 | 0.00 | replay (not scored) |
| mom_run_3plus | 17 | 150 | 16.67 | -1.76 | -6.70 | 60.00 | -4.61 | 64.00 | -2.08 | 0.24 | replay (not scored) |
| score_70 | 21 | 150 | 26.00 | -2.87 | -1.25 | 69.23 | -7.34 | 58.56 | 6.09 | 0.10 | replay (not scored) |
| score_85 | 20 | 150 | 23.33 | -2.39 | -1.77 | 68.57 | -5.34 | 61.74 | 3.57 | 0.06 | replay (not scored) |
| score_92 | 14 | 109 | 17.43 | -1.60 | 4.24 | 78.95 | -1.49 | 68.89 | 5.74 | 0.10 | replay (not scored) |
| score_setup_70 | 20 | 150 | 24.00 | -3.31 | -2.33 | 66.67 | -7.77 | 57.89 | 5.44 | 0.13 | replay (not scored) |
| screener_top5 | 22 | 150 | 28.67 | -0.12 | -1.50 | 67.44 | -5.40 | 62.62 | 3.89 | 0.99 | replay (not scored) |
| time_0945-1030 | 23 | 150 | 42.00 | -3.31 | -4.92 | 58.73 | 0.92 | 74.71 | -5.84 | 0.23 | replay (not scored) |
| time_1030-1130 | 9 | 150 | 8.00 | -5.28 | -12.54 | 41.67 | -4.03 | 65.94 | -8.51 | 0.47 | replay (not scored) |
| time_1130-1300 | 16 | 150 | 16.00 | -8.85 | -9.80 | 54.17 | -8.15 | 56.35 | -1.65 | 0.19 | replay (not scored) |
| time_1300-1500 | 21 | 149 | 22.82 | -11.75 | -13.31 | 52.94 | -10.13 | 54.78 | -3.18 | 0.75 | replay (not scored) |

## plan13 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 12 | 593 | 17.37 | -6.49 | -5.64 | 60.19 | -7.85 | 55.92 | 2.21 | 0.74 | no gain |
| control_random | 4 | 58 | 13.79 | -3.82 | 7.24 | 87.50 | -9.38 | 54.00 | 16.62 |  | too thin |
| control_random_hiatr | 3 | 55 | 7.27 | -10.47 | -20.04 | 25.00 | -12.37 | 49.02 | -7.67 |  | too thin |
| dot_compressing_black | 7 | 56 | 17.86 | -5.86 | -1.12 | 70.00 | -10.36 | 47.83 | 9.24 |  | too thin |
| dot_compressing_hot | 7 | 53 | 24.53 | -8.79 | -4.41 | 61.54 | -6.96 | 55.00 | 2.56 |  | too thin |
| dot_fire_after_black | 1 | 13 | 7.69 | -10.29 | 13.00 | 100.00 | -15.75 | 50.00 | 28.75 |  | too thin |
| dot_fire_after_hot | 4 | 57 | 7.02 | -5.58 | -8.03 | 50.00 | -5.43 | 58.49 | -2.59 |  | too thin |
| hot_fire_hiatr | 1 | 47 | 4.26 | -11.11 | -11.74 | 50.00 | -12.67 | 42.22 | 0.93 |  | too thin |
| mom_run_1 | 9 | 53 | 28.30 | -3.43 | 1.52 | 73.33 | -6.44 | 55.26 | 7.96 | 0.83 | too thin |
| mom_run_2 | 6 | 55 | 20.00 | -4.64 | 0.89 | 72.73 | -6.95 | 54.55 | 7.84 |  | too thin |
| mom_run_3plus | 5 | 59 | 10.17 | -6.40 | -9.59 | 50.00 | -5.46 | 60.38 | -4.13 |  | too thin |
| score_70 | 5 | 59 | 11.86 | -7.02 | -5.93 | 57.14 | -4.67 | 59.62 | -1.26 |  | too thin |
| score_85 | 7 | 58 | 15.52 | -7.19 | -1.80 | 66.67 | -5.07 | 59.18 | 3.27 |  | too thin |
| score_92 | 5 | 50 | 18.00 | -9.28 | -0.90 | 66.67 | -7.48 | 53.66 | 6.58 |  | too thin |
| score_setup_70 | 6 | 59 | 15.25 | -7.77 | -6.85 | 55.56 | -3.57 | 62.00 | -3.27 |  | too thin |
| screener_top5 | 6 | 57 | 15.79 | -7.13 | -6.85 | 55.56 | -5.53 | 58.33 | -1.31 |  | too thin |
| time_0945-1030 | 11 | 56 | 51.79 | -10.94 | -10.04 | 51.72 | -17.65 | 40.74 | 7.61 | 0.26 | too thin |
| time_1030-1130 | 5 | 60 | 10.00 | -5.81 | -2.59 | 66.67 | -1.79 | 66.67 | -0.80 |  | too thin |
| time_1130-1300 | 3 | 55 | 5.45 | -8.85 | -14.59 | 33.33 | -10.28 | 55.77 | -4.31 |  | too thin |
| time_1300-1500 | 9 | 55 | 23.64 | -3.66 | -11.76 | 53.85 | -0.15 | 71.43 | -11.61 | 0.20 | too thin |

## plan13 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 1 | 53 | 18.87 | -14.21 | -10.46 | 50.00 | -12.92 | 48.84 | 2.47 |  | too thin |
| control_random | 0 | 5 | 0.00 | 3.24 |  |  | -4.24 | 60.00 |  |  | too thin |
| control_random_hiatr | 0 | 5 | 0.00 | -30.79 |  |  | -31.44 | 0.00 |  |  | too thin |
| dot_compressing_black | 1 | 5 | 20.00 | 3.80 | 13.00 | 100.00 | 0.48 | 75.00 | 12.52 |  | too thin |
| dot_compressing_hot | 0 | 4 | 0.00 | -12.30 |  |  | -12.76 | 50.00 |  |  | too thin |
| dot_fire_after_black | 0 | 1 | 0.00 | -77.39 |  |  | -80.94 | 0.00 |  |  | too thin |
| dot_fire_after_hot | 0 | 5 | 0.00 | -19.33 |  |  | -11.45 | 40.00 |  |  | too thin |
| hot_fire_hiatr | 0 | 5 | 0.00 | -20.95 |  |  | -11.96 | 40.00 |  |  | too thin |
| mom_run_1 | 1 | 4 | 25.00 | -16.87 | -27.44 | 0.00 | -14.55 | 33.33 | -12.89 |  | too thin |
| mom_run_2 | 1 | 4 | 25.00 | -7.74 | 13.00 | 100.00 | -28.51 | 0.00 | 41.51 |  | too thin |
| mom_run_3plus | 0 | 5 | 0.00 | 2.26 |  |  | 4.97 | 80.00 |  |  | too thin |
| score_70 | 0 | 5 | 0.00 | -7.95 |  |  | -3.66 | 60.00 |  |  | too thin |
| score_85 | 1 | 5 | 20.00 | -4.27 | 13.00 | 100.00 | -7.52 | 50.00 | 20.52 |  | too thin |
| score_92 | 1 | 5 | 40.00 | -4.16 | -7.11 | 50.00 | -0.91 | 66.67 | -6.20 |  | too thin |
| score_setup_70 | 0 | 5 | 0.00 | -19.33 |  |  | -11.45 | 40.00 |  |  | too thin |
| screener_top5 | 0 | 4 | 0.00 | -14.93 |  |  | -7.82 | 50.00 |  |  | too thin |
| time_0945-1030 | 0 | 3 | 100.00 | -0.51 | -2.50 | 66.67 |  |  |  |  | too thin |
| time_1030-1130 | 1 | 5 | 20.00 | -3.40 | 13.00 | 100.00 | -20.77 | 25.00 | 33.77 |  | too thin |
| time_1130-1300 | 0 | 5 | 0.00 | -38.12 |  |  | -29.62 | 40.00 |  |  | too thin |
| time_1300-1500 | 1 | 5 | 40.00 | -27.66 | -40.71 | 0.00 | -2.99 | 66.67 | -37.72 |  | too thin |

## plan13 / profile B / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 30 | 1550 | 20.58 | -6.46 | -7.17 | 57.05 | -7.08 | 58.08 | -0.09 | 0.87 | replay (not scored) |
| control_random | 15 | 150 | 12.67 | -4.73 | -12.15 | 42.11 | -5.35 | 60.31 | -6.80 | 0.03 | replay (not scored) |
| control_random_hiatr | 14 | 150 | 12.00 | -7.09 | -4.31 | 66.67 | -8.36 | 54.55 | 4.05 | 0.91 | replay (not scored) |
| dot_compressing_black | 24 | 150 | 26.00 | -6.12 | -7.85 | 53.85 | -7.37 | 57.66 | -0.48 | 0.81 | replay (not scored) |
| dot_compressing_hot | 28 | 149 | 36.91 | -5.34 | -2.36 | 67.27 | -7.60 | 57.45 | 5.24 | 0.46 | replay (not scored) |
| dot_fire_after_black | 1 | 29 | 3.45 | -8.05 | -27.67 | 0.00 | -5.72 | 60.71 | -21.95 |  | replay (not scored) |
| dot_fire_after_hot | 12 | 150 | 10.00 | -6.07 | -14.27 | 40.00 | -5.16 | 60.74 | -9.10 | 0.01 | replay (not scored) |
| hot_fire_hiatr | 9 | 131 | 7.63 | -4.53 | 3.03 | 80.00 | -7.76 | 55.37 | 10.80 | 0.39 | replay (not scored) |
| mom_run_1 | 28 | 143 | 38.46 | -5.99 | -8.31 | 54.55 | -6.38 | 59.09 | -1.93 | 0.70 | replay (not scored) |
| mom_run_2 | 21 | 149 | 22.15 | -8.54 | -3.36 | 63.64 | -7.55 | 56.03 | 4.19 | 0.51 | replay (not scored) |
| mom_run_3plus | 17 | 150 | 16.67 | -3.44 | -10.25 | 48.00 | -3.99 | 64.80 | -6.26 | 0.05 | replay (not scored) |
| score_70 | 21 | 150 | 26.00 | -5.66 | -2.27 | 66.67 | -6.56 | 59.46 | 4.28 | 0.07 | replay (not scored) |
| score_85 | 20 | 150 | 23.33 | -3.91 | -5.31 | 60.00 | -2.77 | 66.96 | -2.54 | 0.83 | replay (not scored) |
| score_92 | 14 | 109 | 17.43 | -1.31 | 6.23 | 84.21 | -3.10 | 64.44 | 9.34 | 0.14 | replay (not scored) |
| score_setup_70 | 20 | 150 | 24.00 | -5.49 | -4.17 | 63.89 | -6.63 | 58.77 | 2.46 | 0.17 | replay (not scored) |
| screener_top5 | 22 | 150 | 28.67 | -3.14 | -6.53 | 55.81 | -3.43 | 63.55 | -3.10 | 0.22 | replay (not scored) |
| time_0945-1030 | 23 | 150 | 42.00 | -5.63 | -5.73 | 63.49 | -2.57 | 68.97 | -3.15 | 0.49 | replay (not scored) |
| time_1030-1130 | 9 | 150 | 8.00 | -7.16 | -8.91 | 50.00 | -5.46 | 59.42 | -3.45 | 0.38 | replay (not scored) |
| time_1130-1300 | 16 | 150 | 16.00 | -7.72 | -5.55 | 58.33 | -7.83 | 57.14 | 2.28 | 0.45 | replay (not scored) |
| time_1300-1500 | 21 | 149 | 22.82 | -11.28 | -15.96 | 41.18 | -13.79 | 47.83 | -2.16 | 0.40 | replay (not scored) |

## plan15 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 12 | 612 | 17.32 | -6.91 | -4.61 | 59.43 | -6.02 | 56.92 | 1.41 | 0.46 | no gain |
| control_random | 4 | 59 | 13.56 | -8.74 | 8.95 | 87.50 | -7.07 | 52.94 | 16.02 |  | too thin |
| control_random_hiatr | 3 | 57 | 7.02 | -11.82 | -23.25 | 25.00 | -5.48 | 56.60 | -17.76 |  | too thin |
| dot_compressing_black | 7 | 57 | 17.54 | -3.65 | -3.41 | 60.00 | -7.32 | 57.45 | 3.90 |  | too thin |
| dot_compressing_hot | 7 | 55 | 23.64 | -12.14 | 4.60 | 76.92 | -9.83 | 50.00 | 14.43 |  | too thin |
| dot_fire_after_black | 1 | 14 | 7.14 | -0.58 | 15.00 | 100.00 | -5.81 | 53.85 | 20.81 |  | too thin |
| dot_fire_after_hot | 4 | 58 | 6.90 | -10.05 | -9.76 | 50.00 | -12.21 | 42.59 | 2.44 |  | too thin |
| hot_fire_hiatr | 1 | 49 | 4.08 | -15.75 | -9.99 | 50.00 | -10.52 | 48.94 | 0.53 |  | too thin |
| mom_run_1 | 9 | 57 | 26.32 | -6.40 | 5.46 | 80.00 | -5.34 | 57.14 | 10.80 | 0.08 | too thin |
| mom_run_2 | 6 | 60 | 20.00 | -9.87 | -5.25 | 58.33 | -9.19 | 47.92 | 3.94 |  | too thin |
| mom_run_3plus | 5 | 60 | 10.00 | -7.00 | -7.57 | 50.00 | -7.33 | 51.85 | -0.24 |  | too thin |
| score_70 | 5 | 60 | 11.67 | -11.73 | -11.84 | 42.86 | -8.54 | 50.94 | -3.30 |  | too thin |
| score_85 | 7 | 59 | 15.25 | -9.90 | -6.43 | 55.56 | -8.39 | 50.00 | 1.96 |  | too thin |
| score_92 | 5 | 50 | 18.00 | -10.50 | -1.42 | 66.67 | -7.63 | 53.66 | 6.21 |  | too thin |
| score_setup_70 | 6 | 60 | 15.00 | -11.91 | -5.87 | 55.56 | -7.89 | 50.98 | 2.02 |  | too thin |
| screener_top5 | 6 | 59 | 15.25 | -9.03 | -0.87 | 66.67 | -6.83 | 56.00 | 5.96 |  | too thin |
| time_0945-1030 | 11 | 58 | 53.45 | -9.28 | -10.07 | 48.39 | -13.52 | 40.74 | 3.45 | 0.32 | too thin |
| time_1030-1130 | 5 | 60 | 10.00 | -6.75 | 7.88 | 83.33 | -3.32 | 62.96 | 11.19 |  | too thin |
| time_1130-1300 | 3 | 57 | 5.26 | -6.34 | 0.54 | 66.67 | -5.96 | 59.26 | 6.49 |  | too thin |
| time_1300-1500 | 9 | 55 | 23.64 | -2.65 | -8.13 | 53.85 | 1.93 | 73.81 | -10.07 | 0.13 | too thin |

## plan15 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 1 | 58 | 22.41 | -16.19 | -9.24 | 46.15 | -15.38 | 37.78 | 6.14 |  | too thin |
| control_random | 0 | 5 | 0.00 | -14.49 |  |  | -13.56 | 40.00 |  |  | too thin |
| control_random_hiatr | 0 | 5 | 0.00 | -34.63 |  |  | -32.21 | 0.00 |  |  | too thin |
| dot_compressing_black | 1 | 5 | 20.00 | -4.55 | 15.00 | 100.00 | -8.84 | 50.00 | 23.84 |  | too thin |
| dot_compressing_hot | 0 | 5 | 0.00 | -10.37 |  |  | -10.94 | 60.00 |  |  | too thin |
| dot_fire_after_black | 0 | 1 | 0.00 | -29.37 |  |  | -28.44 | 0.00 |  |  | too thin |
| dot_fire_after_hot | 0 | 5 | 0.00 | -12.69 |  |  | -12.33 | 40.00 |  |  | too thin |
| hot_fire_hiatr | 0 | 5 | 0.00 | -46.56 |  |  | -22.66 | 20.00 |  |  | too thin |
| mom_run_1 | 1 | 5 | 20.00 | -12.62 | -31.17 | 0.00 | -20.67 | 25.00 | -10.50 |  | too thin |
| mom_run_2 | 1 | 5 | 40.00 | -24.87 | -8.09 | 50.00 | -30.14 | 0.00 | 22.06 |  | too thin |
| mom_run_3plus | 0 | 5 | 0.00 | -4.59 |  |  | -4.79 | 60.00 |  |  | too thin |
| score_70 | 0 | 5 | 0.00 | -13.00 |  |  | -13.63 | 40.00 |  |  | too thin |
| score_85 | 1 | 5 | 20.00 | -4.15 | 15.00 | 100.00 | -8.30 | 50.00 | 23.30 |  | too thin |
| score_92 | 1 | 5 | 40.00 | -5.52 | 15.00 | 100.00 | -1.59 | 66.67 | 16.59 |  | too thin |
| score_setup_70 | 0 | 5 | 0.00 | -12.69 |  |  | -12.33 | 40.00 |  |  | too thin |
| screener_top5 | 0 | 5 | 0.00 | -2.58 |  |  | -3.02 | 60.00 |  |  | too thin |
| time_0945-1030 | 0 | 5 | 100.00 | -14.64 | -12.52 | 40.00 |  |  |  |  | too thin |
| time_1030-1130 | 1 | 5 | 20.00 | -14.86 | 15.00 | 100.00 | -19.65 | 25.00 | 34.65 |  | too thin |
| time_1130-1300 | 0 | 5 | 0.00 | -2.35 |  |  | -14.79 | 40.00 |  |  | too thin |
| time_1300-1500 | 1 | 5 | 40.00 | -13.07 | -27.60 | 0.00 | -0.40 | 66.67 | -27.20 |  | too thin |

## plan15 / profile A / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 30 | 1550 | 20.58 | -6.50 | -5.63 | 57.37 | -6.34 | 57.27 | 0.71 | 0.66 | replay (not scored) |
| control_random | 15 | 150 | 12.67 | -5.78 | -8.19 | 47.37 | -4.78 | 58.78 | -3.41 | 0.36 | replay (not scored) |
| control_random_hiatr | 14 | 150 | 12.00 | -5.53 | -3.90 | 61.11 | -7.68 | 53.03 | 3.78 | 0.61 | replay (not scored) |
| dot_compressing_black | 24 | 150 | 26.00 | -6.11 | -5.38 | 56.41 | -4.66 | 57.66 | -0.72 | 0.65 | replay (not scored) |
| dot_compressing_hot | 28 | 149 | 36.91 | -3.29 | -0.10 | 67.27 | -5.35 | 58.51 | 5.26 | 0.62 | replay (not scored) |
| dot_fire_after_black | 1 | 29 | 3.45 | -8.20 | -29.99 | 0.00 | -7.63 | 50.00 | -22.37 |  | replay (not scored) |
| dot_fire_after_hot | 12 | 150 | 10.00 | -5.84 | -9.77 | 46.67 | -7.51 | 54.07 | -2.27 | 0.15 | replay (not scored) |
| hot_fire_hiatr | 9 | 131 | 7.63 | -4.05 | 4.12 | 80.00 | -7.34 | 55.37 | 11.47 | 0.43 | replay (not scored) |
| mom_run_1 | 28 | 143 | 38.46 | -6.17 | -7.06 | 54.55 | -5.22 | 59.09 | -1.84 | 0.91 | replay (not scored) |
| mom_run_2 | 21 | 149 | 22.15 | -8.42 | 4.04 | 75.76 | -9.82 | 52.59 | 13.86 | 0.00 | replay (not scored) |
| mom_run_3plus | 17 | 150 | 16.67 | -2.42 | -8.55 | 52.00 | -4.20 | 60.80 | -4.35 | 0.14 | replay (not scored) |
| score_70 | 21 | 150 | 26.00 | -3.33 | -3.05 | 61.54 | -8.02 | 54.95 | 4.97 | 0.16 | replay (not scored) |
| score_85 | 20 | 150 | 23.33 | -2.61 | -1.64 | 65.71 | -5.74 | 59.13 | 4.10 | 0.05 | replay (not scored) |
| score_92 | 14 | 109 | 17.43 | -1.63 | 3.53 | 73.68 | -3.19 | 63.33 | 6.72 | 0.19 | replay (not scored) |
| score_setup_70 | 20 | 150 | 24.00 | -3.79 | -4.45 | 58.33 | -8.42 | 54.39 | 3.97 | 0.21 | replay (not scored) |
| screener_top5 | 22 | 150 | 28.67 | -0.96 | -3.01 | 60.47 | -5.50 | 59.81 | 2.49 | 0.92 | replay (not scored) |
| time_0945-1030 | 23 | 150 | 42.00 | -3.25 | -5.19 | 55.56 | -1.13 | 70.11 | -4.06 | 0.46 | replay (not scored) |
| time_1030-1130 | 9 | 150 | 8.00 | -5.00 | -11.72 | 33.33 | -4.54 | 62.32 | -7.17 | 0.91 | replay (not scored) |
| time_1130-1300 | 16 | 150 | 16.00 | -9.74 | -6.17 | 58.33 | -7.93 | 54.76 | 1.76 | 0.68 | replay (not scored) |
| time_1300-1500 | 21 | 149 | 22.82 | -12.49 | -16.17 | 47.06 | -9.80 | 51.30 | -6.37 | 0.38 | replay (not scored) |

## plan15 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 12 | 601 | 17.47 | -6.03 | -4.93 | 55.24 | -7.50 | 50.60 | 2.57 | 0.53 | no gain |
| control_random | 4 | 57 | 14.04 | -3.35 | 8.99 | 87.50 | -8.32 | 51.02 | 17.31 |  | too thin |
| control_random_hiatr | 3 | 54 | 7.41 | -10.33 | -19.54 | 25.00 | -14.57 | 42.00 | -4.97 |  | too thin |
| dot_compressing_black | 7 | 56 | 17.86 | -5.40 | -3.37 | 50.00 | -10.06 | 45.65 | 6.68 |  | too thin |
| dot_compressing_hot | 7 | 55 | 23.64 | -8.63 | -6.52 | 53.85 | -5.31 | 50.00 | -1.21 |  | too thin |
| dot_fire_after_black | 1 | 14 | 7.14 | -4.58 | 15.00 | 100.00 | -8.32 | 46.15 | 23.32 |  | too thin |
| dot_fire_after_hot | 4 | 57 | 7.02 | -5.91 | -8.87 | 25.00 | -6.01 | 49.06 | -2.86 |  | too thin |
| hot_fire_hiatr | 1 | 47 | 4.26 | -11.59 | 3.08 | 50.00 | -13.56 | 40.00 | 16.65 |  | too thin |
| mom_run_1 | 9 | 55 | 27.27 | -4.09 | -1.45 | 60.00 | -4.11 | 52.50 | 2.66 | 0.92 | too thin |
| mom_run_2 | 6 | 57 | 21.05 | -5.22 | 0.59 | 58.33 | -6.79 | 46.67 | 7.38 |  | too thin |
| mom_run_3plus | 5 | 59 | 10.17 | -7.66 | -6.86 | 50.00 | -6.54 | 50.94 | -0.32 |  | too thin |
| score_70 | 5 | 59 | 11.86 | -6.28 | -9.52 | 42.86 | -5.27 | 51.92 | -4.25 |  | too thin |
| score_85 | 7 | 58 | 15.52 | -7.60 | -5.30 | 55.56 | -6.46 | 46.94 | 1.16 |  | too thin |
| score_92 | 5 | 50 | 18.00 | -9.50 | -4.40 | 55.56 | -5.91 | 51.22 | 1.51 |  | too thin |
| score_setup_70 | 6 | 59 | 15.25 | -7.27 | -9.42 | 44.44 | -4.56 | 52.00 | -4.85 |  | too thin |
| screener_top5 | 6 | 58 | 15.52 | -6.59 | -9.42 | 44.44 | -4.52 | 53.06 | -4.89 |  | too thin |
| time_0945-1030 | 11 | 57 | 52.63 | -12.31 | -8.96 | 53.33 | -18.60 | 33.33 | 9.64 | 0.17 | too thin |
| time_1030-1130 | 5 | 60 | 10.00 | -5.93 | 1.03 | 66.67 | -2.48 | 61.11 | 3.51 |  | too thin |
| time_1130-1300 | 3 | 57 | 5.26 | -7.79 | -30.74 | 0.00 | -8.11 | 55.56 | -22.63 |  | too thin |
| time_1300-1500 | 9 | 55 | 23.64 | -1.04 | -4.43 | 61.54 | 0.18 | 64.29 | -4.61 | 0.36 | too thin |

## plan15 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 1 | 58 | 22.41 | -13.66 | -7.82 | 53.85 | -14.80 | 42.22 | 6.99 |  | too thin |
| control_random | 0 | 5 | 0.00 | 4.84 |  |  | -4.80 | 60.00 |  |  | too thin |
| control_random_hiatr | 0 | 5 | 0.00 | -30.79 |  |  | -31.44 | 0.00 |  |  | too thin |
| dot_compressing_black | 1 | 5 | 20.00 | 4.59 | 15.00 | 100.00 | -0.46 | 75.00 | 15.46 |  | too thin |
| dot_compressing_hot | 0 | 5 | 0.00 | -8.42 |  |  | -8.26 | 40.00 |  |  | too thin |
| dot_fire_after_black | 0 | 1 | 0.00 | -77.39 |  |  | -80.94 | 0.00 |  |  | too thin |
| dot_fire_after_hot | 0 | 5 | 0.00 | -14.01 |  |  | -12.03 | 40.00 |  |  | too thin |
| hot_fire_hiatr | 0 | 5 | 0.00 | -20.15 |  |  | -26.83 | 20.00 |  |  | too thin |
| mom_run_1 | 1 | 5 | 20.00 | -32.85 | -27.44 | 0.00 | -14.46 | 25.00 | -12.98 |  | too thin |
| mom_run_2 | 1 | 5 | 40.00 | -8.59 | 0.20 | 50.00 | -28.51 | 0.00 | 28.71 |  | too thin |
| mom_run_3plus | 0 | 5 | 0.00 | 1.33 |  |  | 2.50 | 80.00 |  |  | too thin |
| score_70 | 0 | 5 | 0.00 | -4.50 |  |  | -3.83 | 60.00 |  |  | too thin |
| score_85 | 1 | 5 | 20.00 | -4.97 | 15.00 | 100.00 | -8.81 | 50.00 | 23.81 |  | too thin |
| score_92 | 1 | 5 | 40.00 | -2.96 | -6.11 | 50.00 | 0.43 | 66.67 | -6.54 |  | too thin |
| score_setup_70 | 0 | 5 | 0.00 | -14.01 |  |  | -12.03 | 40.00 |  |  | too thin |
| screener_top5 | 0 | 5 | 0.00 | -9.80 |  |  | -8.61 | 40.00 |  |  | too thin |
| time_0945-1030 | 0 | 5 | 100.00 | 1.70 | 0.81 | 80.00 |  |  |  |  | too thin |
| time_1030-1130 | 1 | 5 | 20.00 | -2.20 | 15.00 | 100.00 | -20.27 | 25.00 | 35.27 |  | too thin |
| time_1130-1300 | 0 | 5 | 0.00 | -37.72 |  |  | -38.44 | 20.00 |  |  | too thin |
| time_1300-1500 | 1 | 5 | 40.00 | -23.93 | -40.71 | 0.00 | 3.20 | 66.67 | -43.91 |  | too thin |

## plan15 / profile B / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 30 | 1550 | 20.58 | -6.13 | -6.41 | 50.47 | -6.56 | 52.48 | 0.15 | 0.97 | replay (not scored) |
| control_random | 15 | 150 | 12.67 | -4.74 | -9.34 | 36.84 | -4.54 | 53.44 | -4.79 | 0.08 | replay (not scored) |
| control_random_hiatr | 14 | 150 | 12.00 | -5.84 | -4.60 | 61.11 | -7.37 | 54.55 | 2.77 | 0.99 | replay (not scored) |
| dot_compressing_black | 24 | 150 | 26.00 | -6.14 | -7.26 | 48.72 | -7.34 | 49.55 | 0.08 | 0.85 | replay (not scored) |
| dot_compressing_hot | 28 | 149 | 36.91 | -5.87 | -3.02 | 58.18 | -8.15 | 48.94 | 5.14 | 0.66 | replay (not scored) |
| dot_fire_after_black | 1 | 29 | 3.45 | -7.76 | -14.20 | 0.00 | -6.90 | 53.57 | -7.30 |  | replay (not scored) |
| dot_fire_after_hot | 12 | 150 | 10.00 | -5.47 | -7.11 | 40.00 | -4.80 | 53.33 | -2.32 | 0.11 | replay (not scored) |
| hot_fire_hiatr | 9 | 131 | 7.63 | -4.49 | 0.84 | 70.00 | -6.27 | 55.37 | 7.11 | 0.70 | replay (not scored) |
| mom_run_1 | 28 | 143 | 38.46 | -6.67 | -7.61 | 47.27 | -5.96 | 52.27 | -1.65 | 0.60 | replay (not scored) |
| mom_run_2 | 21 | 149 | 22.15 | -7.42 | -3.25 | 48.48 | -7.36 | 50.00 | 4.11 | 0.23 | replay (not scored) |
| mom_run_3plus | 17 | 150 | 16.67 | -2.71 | -7.15 | 48.00 | -3.90 | 56.80 | -3.25 | 0.18 | replay (not scored) |
| score_70 | 21 | 150 | 26.00 | -4.79 | -2.90 | 56.41 | -5.69 | 54.05 | 2.79 | 0.30 | replay (not scored) |
| score_85 | 20 | 150 | 23.33 | -3.92 | -5.91 | 51.43 | -3.31 | 59.13 | -2.61 | 0.97 | replay (not scored) |
| score_92 | 14 | 109 | 17.43 | -0.21 | 4.88 | 78.95 | -2.30 | 61.11 | 7.18 | 0.28 | replay (not scored) |
| score_setup_70 | 20 | 150 | 24.00 | -5.16 | -3.58 | 55.56 | -5.95 | 53.51 | 2.37 | 0.48 | replay (not scored) |
| screener_top5 | 22 | 150 | 28.67 | -2.13 | -3.85 | 55.81 | -4.17 | 55.14 | 0.32 | 0.68 | replay (not scored) |
| time_0945-1030 | 23 | 150 | 42.00 | -4.79 | -5.28 | 57.14 | -3.69 | 62.07 | -1.59 | 0.52 | replay (not scored) |
| time_1030-1130 | 9 | 150 | 8.00 | -6.87 | -10.84 | 33.33 | -4.93 | 55.07 | -5.91 | 0.61 | replay (not scored) |
| time_1130-1300 | 16 | 150 | 16.00 | -7.79 | -5.18 | 54.17 | -8.21 | 50.00 | 3.02 | 0.98 | replay (not scored) |
| time_1300-1500 | 21 | 149 | 22.82 | -10.77 | -11.80 | 41.18 | -11.47 | 43.48 | -0.33 | 0.66 | replay (not scored) |

The LITE rule (ribbon + momentum only, no squeeze condition) is in data/confirm5_summary.csv (level = lite).
