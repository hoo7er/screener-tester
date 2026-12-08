# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 13 | 655 | 17.71 | -6.36 | -4.43 | 62.07 | -5.88 | 60.11 | 1.45 | 0.35 | no gain |
| control_random | 4 | 62 | 12.90 | -8.14 | 7.20 | 87.50 | -7.17 | 55.56 | 14.37 |  | too thin |
| control_random_hiatr | 4 | 62 | 8.06 | -11.08 | -26.99 | 20.00 | -6.03 | 57.89 | -20.96 |  | too thin |
| dot_compressing_black | 7 | 60 | 16.67 | -3.33 | -2.48 | 70.00 | -4.93 | 64.00 | 2.46 |  | too thin |
| dot_compressing_hot | 9 | 63 | 23.81 | -11.13 | 0.74 | 66.67 | -8.36 | 56.25 | 9.10 | 0.76 | too thin |
| dot_fire_after_black | 1 | 14 | 7.14 | 1.27 | 13.00 | 100.00 | -3.56 | 61.54 | 16.56 |  | too thin |
| dot_fire_after_hot | 5 | 61 | 8.20 | -6.60 | -6.01 | 60.00 | -9.78 | 50.00 | 3.77 |  | too thin |
| hot_fire_hiatr | 2 | 53 | 5.66 | -10.44 | -2.99 | 66.67 | -7.63 | 56.00 | 4.64 |  | too thin |
| mom_run_1 | 10 | 61 | 29.51 | -5.81 | 2.65 | 72.22 | -3.09 | 65.12 | 5.74 | 0.67 | too thin |
| mom_run_2 | 7 | 64 | 20.31 | -9.88 | 2.33 | 76.92 | -7.67 | 54.90 | 10.00 |  | too thin |
| mom_run_3plus | 5 | 63 | 9.52 | -6.62 | -8.57 | 50.00 | -7.13 | 56.14 | -1.44 |  | too thin |
| score_70 | 6 | 65 | 12.31 | -9.19 | -9.48 | 50.00 | -6.97 | 56.14 | -2.51 |  | too thin |
| score_85 | 8 | 64 | 17.19 | -7.96 | -3.81 | 63.64 | -7.58 | 54.72 | 3.77 | 0.98 | too thin |
| score_92 | 5 | 51 | 17.65 | -8.92 | -2.75 | 66.67 | -5.99 | 59.52 | 3.24 |  | too thin |
| score_setup_70 | 7 | 64 | 15.62 | -9.49 | -4.99 | 60.00 | -6.24 | 57.41 | 1.26 |  | too thin |
| screener_top5 | 7 | 63 | 15.87 | -7.07 | -0.69 | 70.00 | -5.69 | 60.38 | 5.00 |  | too thin |
| time_0945-1030 | 12 | 62 | 53.23 | -9.89 | -10.87 | 48.48 | -15.54 | 37.93 | 4.67 | 0.24 | too thin |
| time_1030-1130 | 6 | 64 | 10.94 | -7.19 | 7.18 | 85.71 | -3.73 | 64.91 | 10.91 |  | too thin |
| time_1130-1300 | 4 | 64 | 6.25 | -7.07 | 2.65 | 75.00 | -9.31 | 55.00 | 11.96 |  | too thin |
| time_1300-1500 | 9 | 60 | 21.67 | -3.70 | -9.21 | 53.85 | 1.14 | 76.60 | -10.35 | 0.08 | too thin |

## plan13 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 2 | 90 | 24.44 | -8.65 | -8.83 | 50.00 | -14.62 | 39.71 | 5.79 |  | too thin |
| control_random | 0 | 8 | 0.00 | -9.97 |  |  | -15.59 | 37.50 |  |  | too thin |
| control_random_hiatr | 1 | 10 | 10.00 | -13.04 | -39.97 | 0.00 | -26.46 | 11.11 | -13.51 |  | too thin |
| dot_compressing_black | 1 | 8 | 12.50 | 1.23 | 13.00 | 100.00 | -6.26 | 57.14 | 19.26 |  | too thin |
| dot_compressing_hot | 1 | 10 | 20.00 | -10.10 | -7.51 | 50.00 | -8.09 | 62.50 | 0.58 |  | too thin |
| dot_fire_after_black | 0 | 1 | 0.00 | -29.37 |  |  | -28.44 | 0.00 |  |  | too thin |
| dot_fire_after_hot | 1 | 8 | 12.50 | -3.73 | 13.00 | 100.00 | -5.66 | 57.14 | 18.66 |  | too thin |
| hot_fire_hiatr | 1 | 9 | 11.11 | -10.86 | 13.00 | 100.00 | -9.54 | 50.00 | 22.54 |  | too thin |
| mom_run_1 | 2 | 9 | 44.44 | -6.66 | -8.30 | 50.00 | -14.34 | 40.00 | 6.04 |  | too thin |
| mom_run_2 | 2 | 9 | 33.33 | -15.95 | -1.73 | 66.67 | -15.74 | 33.33 | 14.01 |  | too thin |
| mom_run_3plus | 0 | 8 | 0.00 | -0.63 |  |  | -4.36 | 62.50 |  |  | too thin |
| score_70 | 1 | 10 | 10.00 | -1.84 | 13.00 | 100.00 | -7.02 | 55.56 | 20.02 |  | too thin |
| score_85 | 2 | 10 | 30.00 | -1.88 | 13.00 | 100.00 | -5.89 | 57.14 | 18.89 |  | too thin |
| score_92 | 1 | 6 | 33.33 | 6.08 | 13.00 | 100.00 | 1.06 | 75.00 | 11.94 |  | too thin |
| score_setup_70 | 1 | 9 | 11.11 | -3.50 | 13.00 | 100.00 | -8.71 | 50.00 | 21.71 |  | too thin |
| screener_top5 | 1 | 9 | 11.11 | 2.57 | 13.00 | 100.00 | -3.14 | 62.50 | 16.14 |  | too thin |
| time_0945-1030 | 1 | 9 | 77.78 | -13.19 | -17.96 | 28.57 | -31.86 | 0.00 | 13.90 |  | too thin |
| time_1030-1130 | 2 | 9 | 22.22 | -7.46 | 13.00 | 100.00 | -12.43 | 42.86 | 25.43 |  | too thin |
| time_1130-1300 | 0 | 9 | 0.00 | -10.77 |  |  | -21.61 | 22.22 |  |  | too thin |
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
| ALL signals (unique) | 13 | 633 | 17.54 | -6.31 | -5.05 | 61.26 | -7.87 | 55.75 | 2.82 | 0.39 | no gain |
| control_random | 4 | 61 | 13.11 | -4.40 | 7.24 | 87.50 | -8.91 | 54.72 | 16.15 |  | too thin |
| control_random_hiatr | 4 | 61 | 8.20 | -9.69 | -22.01 | 20.00 | -11.75 | 50.00 | -10.26 |  | too thin |
| dot_compressing_black | 7 | 58 | 17.24 | -5.86 | -1.12 | 70.00 | -10.54 | 47.92 | 9.42 |  | too thin |
| dot_compressing_hot | 8 | 57 | 22.81 | -7.61 | -4.41 | 61.54 | -5.15 | 59.09 | 0.74 | 0.43 | too thin |
| dot_fire_after_black | 1 | 13 | 7.69 | -10.29 | 13.00 | 100.00 | -15.75 | 50.00 | 28.75 |  | too thin |
| dot_fire_after_hot | 5 | 60 | 8.33 | -4.65 | -3.82 | 60.00 | -5.58 | 58.18 | 1.76 |  | too thin |
| hot_fire_hiatr | 2 | 52 | 5.77 | -11.03 | -3.49 | 66.67 | -13.36 | 40.82 | 9.87 |  | too thin |
| mom_run_1 | 10 | 57 | 28.07 | -2.71 | 2.24 | 75.00 | -5.02 | 58.54 | 7.26 | 0.83 | too thin |
| mom_run_2 | 7 | 61 | 19.67 | -4.33 | 1.90 | 75.00 | -6.83 | 55.10 | 8.73 |  | too thin |
| mom_run_3plus | 5 | 61 | 9.84 | -5.97 | -9.59 | 50.00 | -5.65 | 60.00 | -3.94 |  | too thin |
| score_70 | 5 | 63 | 11.11 | -6.05 | -5.93 | 57.14 | -4.21 | 60.71 | -1.72 |  | too thin |
| score_85 | 8 | 61 | 16.39 | -6.53 | -0.32 | 70.00 | -5.24 | 58.82 | 4.92 | 0.91 | too thin |
| score_92 | 5 | 50 | 18.00 | -9.28 | -0.90 | 66.67 | -7.48 | 53.66 | 6.58 |  | too thin |
| score_setup_70 | 6 | 62 | 14.52 | -7.09 | -6.85 | 55.56 | -3.48 | 62.26 | -3.37 |  | too thin |
| screener_top5 | 6 | 60 | 15.00 | -6.44 | -6.85 | 55.56 | -5.32 | 58.82 | -1.52 |  | too thin |
| time_0945-1030 | 12 | 60 | 53.33 | -11.44 | -9.16 | 53.12 | -18.13 | 39.29 | 8.98 | 0.14 | too thin |
| time_1030-1130 | 6 | 62 | 11.29 | -5.21 | -0.36 | 71.43 | -1.52 | 67.27 | 1.16 |  | too thin |
| time_1130-1300 | 4 | 63 | 6.35 | -9.56 | -7.69 | 50.00 | -12.73 | 49.15 | 5.04 |  | too thin |
| time_1300-1500 | 9 | 58 | 22.41 | -3.56 | -11.76 | 53.85 | -0.27 | 71.11 | -11.49 | 0.20 | too thin |

## plan13 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 2 | 76 | 22.37 | -10.96 | -5.72 | 58.82 | -11.12 | 50.85 | 5.40 |  | too thin |
| control_random | 0 | 7 | 0.00 | -6.19 |  |  | -5.31 | 57.14 |  |  | too thin |
| control_random_hiatr | 1 | 9 | 11.11 | -16.00 | -29.91 | 0.00 | -14.77 | 37.50 | -15.13 |  | too thin |
| dot_compressing_black | 1 | 6 | 16.67 | 3.80 | 13.00 | 100.00 | 2.99 | 80.00 | 10.01 |  | too thin |
| dot_compressing_hot | 0 | 6 | 0.00 | -7.25 |  |  | -4.17 | 66.67 |  |  | too thin |
| dot_fire_after_black | 0 | 1 | 0.00 | -77.39 |  |  | -80.94 | 0.00 |  |  | too thin |
| dot_fire_after_hot | 1 | 7 | 14.29 | -5.47 | 13.00 | 100.00 | -7.38 | 50.00 | 20.38 |  | too thin |
| hot_fire_hiatr | 1 | 8 | 12.50 | -13.37 | 13.00 | 100.00 | -11.15 | 42.86 | 24.15 |  | too thin |
| mom_run_1 | 2 | 6 | 33.33 | -7.00 | -7.22 | 50.00 | -7.66 | 50.00 | 0.44 |  | too thin |
| mom_run_2 | 2 | 7 | 28.57 | -0.83 | 13.00 | 100.00 | -11.91 | 40.00 | 24.91 |  | too thin |
| mom_run_3plus | 0 | 6 | 0.00 | 5.84 |  |  | 6.30 | 83.33 |  |  | too thin |
| score_70 | 0 | 8 | 0.00 | 1.03 |  |  | 2.59 | 75.00 |  |  | too thin |
| score_85 | 2 | 7 | 28.57 | 0.67 | 13.00 | 100.00 | -3.42 | 60.00 | 16.42 |  | too thin |
| score_92 | 1 | 5 | 40.00 | -4.16 | -7.11 | 50.00 | -0.91 | 66.67 | -6.20 |  | too thin |
| score_setup_70 | 0 | 7 | 0.00 | -8.55 |  |  | -4.47 | 57.14 |  |  | too thin |
| screener_top5 | 0 | 6 | 0.00 | -3.76 |  |  | -0.88 | 66.67 |  |  | too thin |
| time_0945-1030 | 1 | 7 | 85.71 | -8.10 | -1.54 | 66.67 | -31.17 | 0.00 | 29.63 |  | too thin |
| time_1030-1130 | 2 | 7 | 28.57 | 1.29 | 13.00 | 100.00 | -14.01 | 40.00 | 27.01 |  | too thin |
| time_1130-1300 | 0 | 9 | 0.00 | -30.36 |  |  | -30.43 | 22.22 |  |  | too thin |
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
| ALL signals (unique) | 13 | 657 | 17.50 | -6.88 | -4.70 | 59.13 | -6.39 | 55.72 | 1.69 | 0.34 | no gain |
| control_random | 4 | 62 | 12.90 | -9.42 | 8.95 | 87.50 | -8.17 | 50.00 | 17.12 |  | too thin |
| control_random_hiatr | 4 | 62 | 8.06 | -11.61 | -26.59 | 20.00 | -6.42 | 54.39 | -20.18 |  | too thin |
| dot_compressing_black | 7 | 62 | 16.13 | -4.45 | -3.41 | 60.00 | -7.74 | 53.85 | 4.32 |  | too thin |
| dot_compressing_hot | 9 | 63 | 23.81 | -10.92 | 3.12 | 73.33 | -8.56 | 52.08 | 11.68 | 0.41 | too thin |
| dot_fire_after_black | 1 | 14 | 7.14 | -0.58 | 15.00 | 100.00 | -5.81 | 53.85 | 20.81 |  | too thin |
| dot_fire_after_hot | 5 | 61 | 8.20 | -9.55 | -4.81 | 60.00 | -11.23 | 44.64 | 6.43 |  | too thin |
| hot_fire_hiatr | 2 | 53 | 5.66 | -15.14 | -1.66 | 66.67 | -8.99 | 52.00 | 7.33 |  | too thin |
| mom_run_1 | 10 | 61 | 29.51 | -6.13 | 4.66 | 77.78 | -4.86 | 58.14 | 9.52 | 0.18 | too thin |
| mom_run_2 | 7 | 64 | 20.31 | -9.36 | -3.69 | 61.54 | -8.65 | 49.02 | 4.95 |  | too thin |
| mom_run_3plus | 5 | 63 | 9.52 | -7.89 | -7.57 | 50.00 | -6.96 | 52.63 | -0.61 |  | too thin |
| score_70 | 5 | 64 | 10.94 | -10.72 | -11.84 | 42.86 | -7.68 | 52.63 | -4.16 |  | too thin |
| score_85 | 8 | 63 | 15.87 | -9.02 | -4.29 | 60.00 | -7.92 | 50.94 | 3.63 | 0.74 | too thin |
| score_92 | 5 | 51 | 17.65 | -10.00 | -1.42 | 66.67 | -7.09 | 54.76 | 5.67 |  | too thin |
| score_setup_70 | 6 | 63 | 14.29 | -11.30 | -5.87 | 55.56 | -7.45 | 51.85 | 1.58 |  | too thin |
| screener_top5 | 6 | 63 | 14.29 | -8.56 | -0.87 | 66.67 | -6.60 | 55.56 | 5.73 |  | too thin |
| time_0945-1030 | 12 | 62 | 53.23 | -9.20 | -11.25 | 45.45 | -14.79 | 37.93 | 3.53 | 0.31 | too thin |
| time_1030-1130 | 6 | 64 | 10.94 | -6.06 | 8.89 | 85.71 | -3.19 | 63.16 | 12.08 |  | too thin |
| time_1130-1300 | 4 | 64 | 6.25 | -7.28 | 4.15 | 75.00 | -8.43 | 53.33 | 12.58 |  | too thin |
| time_1300-1500 | 9 | 60 | 21.67 | -2.98 | -8.13 | 53.85 | 1.08 | 72.34 | -9.21 | 0.13 | too thin |

## plan15 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 2 | 88 | 23.86 | -11.98 | -8.92 | 47.62 | -14.25 | 38.81 | 5.34 |  | too thin |
| control_random | 0 | 7 | 0.00 | -18.95 |  |  | -19.10 | 28.57 |  |  | too thin |
| control_random_hiatr | 1 | 10 | 10.00 | -17.49 | -39.97 | 0.00 | -26.24 | 11.11 | -13.73 |  | too thin |
| dot_compressing_black | 1 | 7 | 14.29 | -5.12 | 15.00 | 100.00 | -8.46 | 50.00 | 23.46 |  | too thin |
| dot_compressing_hot | 1 | 10 | 20.00 | -8.99 | -6.51 | 50.00 | -6.84 | 62.50 | 0.33 |  | too thin |
| dot_fire_after_black | 0 | 1 | 0.00 | -29.37 |  |  | -28.44 | 0.00 |  |  | too thin |
| dot_fire_after_hot | 1 | 8 | 12.50 | -7.82 | 15.00 | 100.00 | -4.52 | 57.14 | 19.52 |  | too thin |
| hot_fire_hiatr | 1 | 9 | 11.11 | -24.11 | 15.00 | 100.00 | -8.54 | 50.00 | 23.54 |  | too thin |
| mom_run_1 | 2 | 9 | 44.44 | -5.55 | -7.30 | 50.00 | -13.54 | 40.00 | 6.24 |  | too thin |
| mom_run_2 | 2 | 9 | 33.33 | -15.20 | -0.39 | 66.67 | -15.07 | 33.33 | 14.68 |  | too thin |
| mom_run_3plus | 0 | 8 | 0.00 | -5.30 |  |  | -3.11 | 62.50 |  |  | too thin |
| score_70 | 0 | 9 | 0.00 | -5.25 |  |  | -5.91 | 55.56 |  |  | too thin |
| score_85 | 2 | 9 | 22.22 | -0.54 | 15.00 | 100.00 | -4.74 | 57.14 | 19.74 |  | too thin |
| score_92 | 1 | 6 | 33.33 | -2.10 | 15.00 | 100.00 | 2.56 | 75.00 | 12.44 |  | too thin |
| score_setup_70 | 0 | 8 | 0.00 | -7.59 |  |  | -7.71 | 50.00 |  |  | too thin |
| screener_top5 | 0 | 8 | 0.00 | -1.27 |  |  | -1.89 | 62.50 |  |  | too thin |
| time_0945-1030 | 1 | 9 | 77.78 | -11.71 | -17.39 | 28.57 | -31.86 | 0.00 | 14.47 |  | too thin |
| time_1030-1130 | 2 | 9 | 22.22 | -6.35 | 15.00 | 100.00 | -11.57 | 42.86 | 26.57 |  | too thin |
| time_1130-1300 | 0 | 9 | 0.00 | -9.88 |  |  | -21.17 | 22.22 |  |  | too thin |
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
| ALL signals (unique) | 13 | 647 | 17.31 | -5.95 | -4.49 | 56.25 | -7.47 | 50.28 | 2.98 | 0.28 | no gain |
| control_random | 4 | 62 | 12.90 | -3.79 | 8.99 | 87.50 | -7.40 | 51.85 | 16.39 |  | too thin |
| control_random_hiatr | 4 | 61 | 8.20 | -9.79 | -21.61 | 20.00 | -13.12 | 44.64 | -8.49 |  | too thin |
| dot_compressing_black | 7 | 60 | 16.67 | -5.54 | -3.37 | 50.00 | -10.56 | 42.00 | 7.19 |  | too thin |
| dot_compressing_hot | 8 | 60 | 21.67 | -7.71 | -6.52 | 53.85 | -3.83 | 53.19 | -2.69 | 0.39 | too thin |
| dot_fire_after_black | 1 | 14 | 7.14 | -4.58 | 15.00 | 100.00 | -8.32 | 46.15 | 23.32 |  | too thin |
| dot_fire_after_hot | 5 | 60 | 8.33 | -5.21 | -4.09 | 40.00 | -6.10 | 49.09 | 2.00 |  | too thin |
| hot_fire_hiatr | 2 | 52 | 5.77 | -11.40 | 7.06 | 66.67 | -14.14 | 38.78 | 21.20 |  | too thin |
| mom_run_1 | 10 | 59 | 27.12 | -4.13 | -0.43 | 62.50 | -3.42 | 53.49 | 2.99 | 1.00 | too thin |
| mom_run_2 | 7 | 63 | 20.63 | -5.11 | 1.70 | 61.54 | -6.57 | 48.00 | 8.27 |  | too thin |
| mom_run_3plus | 5 | 61 | 9.84 | -7.42 | -6.86 | 50.00 | -6.66 | 50.91 | -0.20 |  | too thin |
| score_70 | 5 | 63 | 11.11 | -5.59 | -9.52 | 42.86 | -4.66 | 53.57 | -4.87 |  | too thin |
| score_85 | 8 | 61 | 16.39 | -6.86 | -3.27 | 60.00 | -6.53 | 47.06 | 3.26 | 0.86 | too thin |
| score_92 | 5 | 50 | 18.00 | -9.57 | -4.40 | 55.56 | -5.91 | 51.22 | 1.51 |  | too thin |
| score_setup_70 | 6 | 62 | 14.52 | -6.91 | -9.42 | 44.44 | -4.34 | 52.83 | -5.08 |  | too thin |
| screener_top5 | 6 | 62 | 14.52 | -6.36 | -9.42 | 44.44 | -4.37 | 52.83 | -5.05 |  | too thin |
| time_0945-1030 | 12 | 60 | 53.33 | -12.32 | -8.88 | 53.12 | -19.05 | 32.14 | 10.16 | 0.13 | too thin |
| time_1030-1130 | 6 | 62 | 11.29 | -5.37 | 3.02 | 71.43 | -2.17 | 61.82 | 5.19 |  | too thin |
| time_1130-1300 | 4 | 64 | 6.25 | -8.33 | -19.30 | 25.00 | -10.43 | 50.00 | -8.87 |  | too thin |
| time_1300-1500 | 9 | 60 | 21.67 | -1.31 | -4.43 | 61.54 | -0.22 | 63.83 | -4.20 | 0.36 | too thin |

## plan15 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 2 | 78 | 23.08 | -11.50 | -3.97 | 61.11 | -12.72 | 45.00 | 8.75 |  | too thin |
| control_random | 0 | 7 | 0.00 | -5.05 |  |  | -5.42 | 57.14 |  |  | too thin |
| control_random_hiatr | 1 | 9 | 11.11 | -15.33 | -29.91 | 0.00 | -14.02 | 37.50 | -15.88 |  | too thin |
| dot_compressing_black | 1 | 5 | 20.00 | 4.59 | 15.00 | 100.00 | -0.46 | 75.00 | 15.46 |  | too thin |
| dot_compressing_hot | 0 | 7 | 0.00 | -7.81 |  |  | -1.61 | 57.14 |  |  | too thin |
| dot_fire_after_black | 0 | 1 | 0.00 | -77.39 |  |  | -80.94 | 0.00 |  |  | too thin |
| dot_fire_after_hot | 1 | 7 | 14.29 | -5.72 | 15.00 | 100.00 | -7.52 | 50.00 | 22.52 |  | too thin |
| hot_fire_hiatr | 1 | 8 | 12.50 | -12.37 | 15.00 | 100.00 | -21.49 | 28.57 | 36.49 |  | too thin |
| mom_run_1 | 2 | 7 | 28.57 | -20.23 | -6.22 | 50.00 | -8.57 | 40.00 | 2.35 |  | too thin |
| mom_run_2 | 2 | 8 | 37.50 | -4.66 | 5.13 | 66.67 | -11.11 | 40.00 | 16.24 |  | too thin |
| mom_run_3plus | 0 | 6 | 0.00 | 3.61 |  |  | 4.58 | 83.33 |  |  | too thin |
| score_70 | 0 | 8 | 0.00 | 1.07 |  |  | 3.23 | 75.00 |  |  | too thin |
| score_85 | 2 | 7 | 28.57 | 0.74 | 15.00 | 100.00 | -4.05 | 60.00 | 19.05 |  | too thin |
| score_92 | 1 | 5 | 40.00 | -2.96 | -6.11 | 50.00 | 0.43 | 66.67 | -6.54 |  | too thin |
| score_setup_70 | 0 | 7 | 0.00 | -9.17 |  |  | -4.31 | 57.14 |  |  | too thin |
| screener_top5 | 0 | 7 | 0.00 | -5.67 |  |  | -1.86 | 57.14 |  |  | too thin |
| time_0945-1030 | 1 | 7 | 85.71 | -4.42 | 3.18 | 83.33 | -31.17 | 0.00 | 34.35 |  | too thin |
| time_1030-1130 | 2 | 7 | 28.57 | 2.72 | 15.00 | 100.00 | -13.21 | 40.00 | 28.21 |  | too thin |
| time_1130-1300 | 0 | 9 | 0.00 | -29.91 |  |  | -35.33 | 11.11 |  |  | too thin |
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
