# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 14 | 719 | 19.19 | -6.43 | -5.01 | 60.14 | -6.07 | 59.21 | 1.06 | 0.40 | no gain |
| control_random | 4 | 68 | 11.76 | -8.88 | 7.20 | 87.50 | -8.01 | 53.33 | 15.22 |  | too thin |
| control_random_hiatr | 5 | 67 | 8.96 | -9.53 | -20.33 | 33.33 | -6.16 | 57.38 | -14.17 |  | too thin |
| dot_compressing_black | 8 | 70 | 18.57 | -3.27 | -5.34 | 61.54 | -4.48 | 63.16 | -0.86 | 0.87 | too thin |
| dot_compressing_hot | 9 | 66 | 27.27 | -11.49 | -4.34 | 55.56 | -8.36 | 56.25 | 4.02 | 0.76 | too thin |
| dot_fire_after_black | 2 | 16 | 12.50 | 0.15 | 13.00 | 100.00 | -5.34 | 57.14 | 18.34 |  | too thin |
| dot_fire_after_hot | 6 | 66 | 12.12 | -6.70 | -9.11 | 50.00 | -8.99 | 51.72 | -0.12 |  | too thin |
| hot_fire_hiatr | 3 | 59 | 6.78 | -10.24 | -9.49 | 50.00 | -7.24 | 56.36 | -2.25 |  | too thin |
| mom_run_1 | 11 | 65 | 32.31 | -6.59 | -0.05 | 66.67 | -3.70 | 63.64 | 3.66 | 0.63 | too thin |
| mom_run_2 | 7 | 68 | 25.00 | -9.80 | 0.05 | 70.59 | -7.67 | 54.90 | 7.72 |  | too thin |
| mom_run_3plus | 7 | 68 | 13.24 | -5.80 | -10.52 | 44.44 | -6.45 | 57.63 | -4.07 |  | too thin |
| score_70 | 7 | 69 | 14.49 | -8.45 | -13.21 | 40.00 | -6.29 | 57.63 | -6.92 |  | too thin |
| score_85 | 9 | 68 | 17.65 | -6.72 | -5.87 | 58.33 | -6.48 | 57.14 | 0.61 | 0.61 | too thin |
| score_92 | 6 | 57 | 17.54 | -8.10 | -5.37 | 60.00 | -4.87 | 61.70 | -0.51 |  | too thin |
| score_setup_70 | 8 | 68 | 17.65 | -8.71 | -8.84 | 50.00 | -5.56 | 58.93 | -3.28 | 0.15 | too thin |
| screener_top5 | 8 | 68 | 17.65 | -6.50 | -5.26 | 58.33 | -5.44 | 60.71 | 0.18 | 0.25 | too thin |
| time_0945-1030 | 13 | 67 | 53.73 | -10.05 | -10.01 | 50.00 | -16.29 | 35.48 | 6.28 | 0.15 | no gain |
| time_1030-1130 | 6 | 69 | 11.59 | -6.94 | 7.91 | 87.50 | -4.75 | 62.30 | 12.65 |  | too thin |
| time_1130-1300 | 4 | 70 | 5.71 | -7.72 | 2.65 | 75.00 | -9.19 | 54.55 | 11.85 |  | too thin |
| time_1300-1500 | 10 | 66 | 21.21 | -3.05 | -7.62 | 57.14 | 1.45 | 76.92 | -9.07 | 0.18 | too thin |

## plan13 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 3 | 150 | 29.33 | -7.74 | -8.46 | 50.00 | -11.87 | 44.34 | 3.41 |  | too thin |
| control_random | 0 | 13 | 0.00 | -12.83 |  |  | -14.54 | 38.46 |  |  | too thin |
| control_random_hiatr | 2 | 15 | 13.33 | -5.36 | -13.48 | 50.00 | -20.79 | 23.08 | 7.31 |  | too thin |
| dot_compressing_black | 2 | 15 | 26.67 | 1.17 | -7.90 | 50.00 | 0.75 | 72.73 | -8.65 |  | too thin |
| dot_compressing_hot | 1 | 13 | 38.46 | -11.01 | -20.84 | 20.00 | -8.09 | 62.50 | -12.75 |  | too thin |
| dot_fire_after_black | 1 | 3 | 33.33 | -14.94 | 13.00 | 100.00 | -28.44 | 0.00 | 41.44 |  | too thin |
| dot_fire_after_hot | 2 | 13 | 30.77 | -5.47 | -7.46 | 50.00 | -1.52 | 66.67 | -5.95 |  | too thin |
| hot_fire_hiatr | 2 | 15 | 13.33 | -9.88 | -7.99 | 50.00 | -7.15 | 53.85 | -0.83 |  | too thin |
| mom_run_1 | 3 | 13 | 53.85 | -10.31 | -11.70 | 42.86 | -16.95 | 33.33 | 5.25 |  | too thin |
| mom_run_2 | 2 | 13 | 53.85 | -12.94 | -4.94 | 57.14 | -15.74 | 33.33 | 10.80 |  | too thin |
| mom_run_3plus | 2 | 13 | 23.08 | 0.41 | -14.41 | 33.33 | -0.89 | 70.00 | -13.52 |  | too thin |
| score_70 | 2 | 14 | 21.43 | -1.30 | -14.41 | 33.33 | -3.38 | 63.64 | -11.03 |  | too thin |
| score_85 | 3 | 14 | 28.57 | 1.39 | 2.62 | 75.00 | -0.22 | 70.00 | 2.84 |  | too thin |
| score_92 | 2 | 12 | 25.00 | 2.46 | -0.99 | 66.67 | 3.00 | 77.78 | -3.99 |  | too thin |
| score_setup_70 | 2 | 13 | 23.08 | -2.21 | -14.41 | 33.33 | -4.36 | 60.00 | -10.04 |  | too thin |
| screener_top5 | 2 | 13 | 23.08 | 1.26 | -14.41 | 33.33 | 0.09 | 70.00 | -14.50 |  | too thin |
| time_0945-1030 | 2 | 14 | 71.43 | -12.77 | -12.73 | 40.00 | -29.49 | 0.00 | 16.76 |  | too thin |
| time_1030-1130 | 2 | 14 | 21.43 | -6.14 | 13.00 | 100.00 | -14.89 | 36.36 | 27.89 |  | too thin |
| time_1130-1300 | 0 | 15 | 0.00 | -12.33 |  |  | -16.19 | 33.33 |  |  | too thin |
| time_1300-1500 | 2 | 11 | 27.27 | -4.51 | -14.07 | 33.33 | 2.05 | 75.00 | -16.12 |  | too thin |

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
| ALL signals (unique) | 14 | 692 | 19.08 | -6.07 | -5.04 | 60.61 | -7.80 | 55.71 | 2.76 | 0.42 | no gain |
| control_random | 4 | 66 | 12.12 | -4.96 | 7.24 | 87.50 | -8.50 | 55.17 | 15.73 |  | too thin |
| control_random_hiatr | 5 | 66 | 9.09 | -9.25 | -16.18 | 33.33 | -11.55 | 50.00 | -4.63 |  | too thin |
| dot_compressing_black | 8 | 65 | 20.00 | -4.06 | -4.28 | 61.54 | -8.73 | 51.92 | 4.45 | 0.90 | too thin |
| dot_compressing_hot | 9 | 63 | 28.57 | -7.66 | -8.94 | 50.00 | -4.75 | 60.00 | -4.19 | 0.30 | too thin |
| dot_fire_after_black | 1 | 13 | 7.69 | -8.63 | 13.00 | 100.00 | -15.75 | 50.00 | 28.75 |  | too thin |
| dot_fire_after_hot | 6 | 64 | 10.94 | -5.29 | -4.80 | 57.14 | -6.18 | 57.89 | 1.38 |  | too thin |
| hot_fire_hiatr | 3 | 59 | 6.78 | -11.51 | -9.91 | 50.00 | -13.29 | 41.82 | 3.38 |  | too thin |
| mom_run_1 | 11 | 62 | 32.26 | -3.38 | 0.17 | 70.00 | -5.56 | 57.14 | 5.72 | 0.98 | too thin |
| mom_run_2 | 7 | 67 | 23.88 | -4.30 | -0.67 | 68.75 | -6.86 | 54.90 | 6.19 |  | too thin |
| mom_run_3plus | 7 | 66 | 12.12 | -5.61 | -8.96 | 50.00 | -5.92 | 60.34 | -3.04 |  | too thin |
| score_70 | 7 | 67 | 13.43 | -4.89 | -6.19 | 55.56 | -3.62 | 62.07 | -2.57 |  | too thin |
| score_85 | 9 | 67 | 17.91 | -5.84 | -1.45 | 66.67 | -5.21 | 60.00 | 3.76 | 0.78 | too thin |
| score_92 | 6 | 57 | 17.54 | -9.26 | -3.73 | 60.00 | -7.35 | 55.32 | 3.62 |  | too thin |
| score_setup_70 | 8 | 66 | 16.67 | -5.86 | -6.89 | 54.55 | -2.88 | 63.64 | -4.01 | 0.09 | too thin |
| screener_top5 | 8 | 64 | 17.19 | -5.21 | -6.89 | 54.55 | -4.63 | 60.38 | -2.26 | 0.06 | too thin |
| time_0945-1030 | 13 | 65 | 53.85 | -10.59 | -7.26 | 57.14 | -17.55 | 40.00 | 10.30 | 0.10 | no gain |
| time_1030-1130 | 6 | 69 | 11.59 | -6.21 | 1.31 | 75.00 | -4.04 | 62.30 | 5.35 |  | too thin |
| time_1130-1300 | 4 | 68 | 5.88 | -8.72 | -7.69 | 50.00 | -11.68 | 50.00 | 3.99 |  | too thin |
| time_1300-1500 | 9 | 62 | 20.97 | -3.36 | -11.76 | 53.85 | -0.58 | 71.43 | -11.18 | 0.20 | too thin |

## plan13 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 3 | 131 | 29.01 | -7.58 | -5.29 | 57.89 | -9.01 | 53.76 | 3.71 |  | too thin |
| control_random | 0 | 12 | 0.00 | -8.53 |  |  | -4.82 | 58.33 |  |  | too thin |
| control_random_hiatr | 2 | 14 | 14.29 | -11.71 | -8.45 | 50.00 | -12.75 | 41.67 | 4.30 |  | too thin |
| dot_compressing_black | 2 | 13 | 30.77 | 8.82 | -7.86 | 50.00 | 7.44 | 88.89 | -15.30 |  | too thin |
| dot_compressing_hot | 1 | 12 | 41.67 | -7.68 | -20.70 | 20.00 | -1.72 | 71.43 | -18.98 |  | too thin |
| dot_fire_after_black | 0 | 1 | 0.00 | -32.19 |  |  | -80.94 | 0.00 |  |  | too thin |
| dot_fire_after_hot | 2 | 11 | 27.27 | -8.92 | -0.49 | 66.67 | -11.24 | 50.00 | 10.74 |  | too thin |
| hot_fire_hiatr | 2 | 15 | 13.33 | -14.19 | -8.08 | 50.00 | -11.88 | 46.15 | 3.80 |  | too thin |
| mom_run_1 | 3 | 11 | 54.55 | -9.54 | -7.81 | 50.00 | -11.62 | 40.00 | 3.81 |  | too thin |
| mom_run_2 | 2 | 12 | 50.00 | -2.22 | -1.24 | 66.67 | -7.75 | 50.00 | 6.51 |  | too thin |
| mom_run_3plus | 2 | 11 | 18.18 | 2.63 | -7.09 | 50.00 | 0.58 | 77.78 | -7.67 |  | too thin |
| score_70 | 2 | 12 | 16.67 | 5.38 | -7.09 | 50.00 | 4.67 | 80.00 | -11.76 |  | too thin |
| score_85 | 3 | 13 | 30.77 | 0.89 | 2.96 | 75.00 | -4.08 | 66.67 | 7.04 |  | too thin |
| score_92 | 2 | 12 | 25.00 | -7.04 | -14.46 | 33.33 | -4.60 | 66.67 | -9.86 |  | too thin |
| score_setup_70 | 2 | 11 | 18.18 | 0.07 | -7.09 | 50.00 | -0.58 | 66.67 | -6.50 |  | too thin |
| screener_top5 | 2 | 10 | 20.00 | 3.69 | -7.09 | 50.00 | 2.59 | 75.00 | -9.68 |  | too thin |
| time_0945-1030 | 2 | 12 | 75.00 | -4.57 | 3.31 | 77.78 | -16.66 | 33.33 | 19.96 |  | too thin |
| time_1030-1130 | 2 | 14 | 21.43 | -6.91 | 13.00 | 100.00 | -21.18 | 27.27 | 34.18 |  | too thin |
| time_1130-1300 | 0 | 13 | 0.00 | -20.17 |  |  | -20.31 | 38.46 |  |  | too thin |
| time_1300-1500 | 1 | 7 | 28.57 | -12.41 | -40.71 | 0.00 | 3.40 | 80.00 | -44.11 |  | too thin |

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
| ALL signals (unique) | 14 | 723 | 19.09 | -6.89 | -4.94 | 57.97 | -6.49 | 54.87 | 1.55 | 0.32 | no gain |
| control_random | 4 | 68 | 11.76 | -10.29 | 8.95 | 87.50 | -8.83 | 48.33 | 17.78 |  | too thin |
| control_random_hiatr | 5 | 67 | 8.96 | -9.87 | -19.66 | 33.33 | -7.18 | 52.46 | -12.48 |  | too thin |
| dot_compressing_black | 8 | 70 | 18.57 | -4.11 | -5.90 | 53.85 | -6.50 | 56.14 | 0.59 | 0.80 | too thin |
| dot_compressing_hot | 9 | 66 | 27.27 | -10.99 | -2.36 | 61.11 | -8.56 | 52.08 | 6.20 | 0.41 | too thin |
| dot_fire_after_black | 2 | 16 | 12.50 | -1.35 | 15.00 | 100.00 | -7.43 | 50.00 | 22.43 |  | too thin |
| dot_fire_after_hot | 6 | 67 | 11.94 | -9.68 | -8.11 | 50.00 | -10.30 | 45.76 | 2.19 |  | too thin |
| hot_fire_hiatr | 3 | 59 | 6.78 | -14.35 | -8.49 | 50.00 | -8.37 | 52.73 | -0.12 |  | too thin |
| mom_run_1 | 11 | 65 | 32.31 | -6.86 | 1.77 | 71.43 | -5.43 | 56.82 | 7.20 | 0.16 | too thin |
| mom_run_2 | 7 | 68 | 25.00 | -9.23 | -4.32 | 58.82 | -8.65 | 49.02 | 4.33 |  | too thin |
| mom_run_3plus | 7 | 69 | 13.04 | -7.17 | -9.63 | 44.44 | -6.26 | 53.33 | -3.37 |  | too thin |
| score_70 | 7 | 69 | 14.49 | -10.09 | -12.41 | 40.00 | -6.91 | 54.24 | -5.50 |  | too thin |
| score_85 | 9 | 68 | 17.65 | -7.88 | -4.70 | 58.33 | -6.69 | 53.57 | 1.99 | 0.84 | too thin |
| score_92 | 6 | 57 | 17.54 | -8.93 | -4.17 | 60.00 | -5.68 | 57.45 | 1.51 |  | too thin |
| score_setup_70 | 8 | 69 | 17.39 | -10.61 | -7.84 | 50.00 | -6.69 | 52.63 | -1.15 | 0.42 | too thin |
| screener_top5 | 8 | 69 | 17.39 | -8.11 | -4.09 | 58.33 | -5.88 | 56.14 | 1.79 | 0.50 | too thin |
| time_0945-1030 | 13 | 68 | 52.94 | -10.00 | -10.25 | 47.22 | -15.38 | 34.38 | 5.14 | 0.23 | no gain |
| time_1030-1130 | 6 | 69 | 11.59 | -5.81 | 9.66 | 87.50 | -4.20 | 60.66 | 13.86 |  | too thin |
| time_1130-1300 | 4 | 70 | 5.71 | -7.85 | 4.15 | 75.00 | -8.30 | 53.03 | 12.46 |  | too thin |
| time_1300-1500 | 10 | 68 | 20.59 | -2.51 | -6.48 | 57.14 | 1.10 | 70.37 | -7.58 | 0.30 | too thin |

## plan15 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 3 | 154 | 28.57 | -9.82 | -7.46 | 50.00 | -11.73 | 40.91 | 4.27 |  | too thin |
| control_random | 0 | 13 | 0.00 | -18.44 |  |  | -17.10 | 30.77 |  |  | too thin |
| control_random_hiatr | 2 | 15 | 13.33 | -7.37 | -12.48 | 50.00 | -23.71 | 15.38 | 11.22 |  | too thin |
| dot_compressing_black | 2 | 15 | 26.67 | -3.19 | -6.90 | 50.00 | -1.73 | 63.64 | -5.18 |  | too thin |
| dot_compressing_hot | 1 | 13 | 38.46 | -10.01 | -20.44 | 20.00 | -6.84 | 62.50 | -13.60 |  | too thin |
| dot_fire_after_black | 1 | 3 | 33.33 | -14.28 | 15.00 | 100.00 | -28.44 | 0.00 | 43.44 |  | too thin |
| dot_fire_after_hot | 2 | 14 | 28.57 | -9.22 | -6.46 | 50.00 | -1.05 | 60.00 | -5.41 |  | too thin |
| hot_fire_hiatr | 2 | 15 | 13.33 | -17.43 | -6.99 | 50.00 | -6.07 | 53.85 | -0.91 |  | too thin |
| mom_run_1 | 3 | 13 | 53.85 | -9.39 | -10.84 | 42.86 | -16.28 | 33.33 | 5.44 |  | too thin |
| mom_run_2 | 2 | 13 | 53.85 | -12.08 | -3.79 | 57.14 | -15.07 | 33.33 | 11.28 |  | too thin |
| mom_run_3plus | 2 | 14 | 21.43 | -3.05 | -13.74 | 33.33 | -0.34 | 63.64 | -13.40 |  | too thin |
| score_70 | 2 | 14 | 21.43 | -4.08 | -13.74 | 33.33 | -2.11 | 63.64 | -11.64 |  | too thin |
| score_85 | 3 | 14 | 28.57 | 1.99 | 4.12 | 75.00 | 1.18 | 70.00 | 2.94 |  | too thin |
| score_92 | 2 | 12 | 25.00 | -0.96 | 0.34 | 66.67 | 4.55 | 77.78 | -4.21 |  | too thin |
| score_setup_70 | 2 | 14 | 21.43 | -5.81 | -13.74 | 33.33 | -3.68 | 54.55 | -10.06 |  | too thin |
| screener_top5 | 2 | 14 | 21.43 | -2.20 | -13.74 | 33.33 | 0.55 | 63.64 | -14.29 |  | too thin |
| time_0945-1030 | 2 | 15 | 66.67 | -14.34 | -11.93 | 40.00 | -25.44 | 0.00 | 13.51 |  | too thin |
| time_1030-1130 | 2 | 14 | 21.43 | -4.99 | 15.00 | 100.00 | -14.17 | 36.36 | 29.17 |  | too thin |
| time_1130-1300 | 0 | 15 | 0.00 | -11.53 |  |  | -15.53 | 33.33 |  |  | too thin |
| time_1300-1500 | 2 | 13 | 23.08 | -4.58 | -13.40 | 33.33 | 0.72 | 60.00 | -14.12 |  | too thin |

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
| ALL signals (unique) | 14 | 709 | 18.76 | -5.72 | -4.63 | 55.64 | -7.28 | 50.17 | 2.65 | 0.40 | no gain |
| control_random | 4 | 68 | 11.76 | -4.42 | 8.99 | 87.50 | -7.09 | 51.67 | 16.08 |  | too thin |
| control_random_hiatr | 5 | 66 | 9.09 | -9.26 | -15.51 | 33.33 | -12.76 | 45.00 | -2.75 |  | too thin |
| dot_compressing_black | 8 | 69 | 18.84 | -3.78 | -5.86 | 46.15 | -8.59 | 44.64 | 2.73 | 0.84 | too thin |
| dot_compressing_hot | 9 | 66 | 27.27 | -7.35 | -10.96 | 44.44 | -3.44 | 54.17 | -7.52 | 0.24 | too thin |
| dot_fire_after_black | 1 | 14 | 7.14 | -4.58 | 15.00 | 100.00 | -8.32 | 46.15 | 23.32 |  | too thin |
| dot_fire_after_hot | 6 | 65 | 10.77 | -5.75 | -4.71 | 42.86 | -6.61 | 48.28 | 1.90 |  | too thin |
| hot_fire_hiatr | 3 | 59 | 6.78 | -11.74 | -2.00 | 50.00 | -13.88 | 40.00 | 11.88 |  | too thin |
| mom_run_1 | 11 | 64 | 31.25 | -4.37 | -2.31 | 60.00 | -3.96 | 52.27 | 1.65 | 0.84 | too thin |
| mom_run_2 | 7 | 67 | 23.88 | -4.96 | -1.39 | 56.25 | -6.14 | 49.02 | 4.75 |  | too thin |
| mom_run_3plus | 7 | 67 | 11.94 | -6.81 | -6.67 | 50.00 | -6.77 | 50.85 | 0.10 |  | too thin |
| score_70 | 7 | 67 | 13.43 | -4.39 | -8.76 | 44.44 | -3.98 | 55.17 | -4.78 |  | too thin |
| score_85 | 9 | 67 | 17.91 | -6.00 | -3.74 | 58.33 | -6.31 | 49.09 | 2.57 | 0.71 | too thin |
| score_92 | 6 | 57 | 17.54 | -9.37 | -6.88 | 50.00 | -5.81 | 53.19 | -1.07 |  | too thin |
| score_setup_70 | 8 | 67 | 16.42 | -5.59 | -8.81 | 45.45 | -3.65 | 53.57 | -5.16 | 0.12 | too thin |
| screener_top5 | 8 | 67 | 16.42 | -5.09 | -8.81 | 45.45 | -3.67 | 53.57 | -5.14 | 0.08 | too thin |
| time_0945-1030 | 13 | 66 | 53.03 | -11.20 | -6.84 | 57.14 | -17.89 | 32.26 | 11.05 | 0.09 | no gain |
| time_1030-1130 | 6 | 69 | 11.59 | -6.27 | 4.52 | 75.00 | -4.59 | 57.38 | 9.11 |  | too thin |
| time_1130-1300 | 4 | 68 | 5.88 | -8.22 | -19.30 | 25.00 | -9.54 | 51.56 | -9.77 |  | too thin |
| time_1300-1500 | 10 | 66 | 21.21 | -1.26 | -4.59 | 57.14 | -0.22 | 61.54 | -4.37 | 0.34 | too thin |

## plan15 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 3 | 140 | 27.86 | -7.88 | -4.72 | 56.41 | -9.48 | 46.53 | 4.76 |  | too thin |
| control_random | 0 | 13 | 0.00 | -7.76 |  |  | -4.91 | 53.85 |  |  | too thin |
| control_random_hiatr | 2 | 14 | 14.29 | -10.85 | -7.45 | 50.00 | -11.92 | 41.67 | 4.46 |  | too thin |
| dot_compressing_black | 2 | 14 | 28.57 | 7.55 | -6.86 | 50.00 | 4.49 | 70.00 | -11.35 |  | too thin |
| dot_compressing_hot | 1 | 13 | 38.46 | -5.93 | -22.50 | 20.00 | 0.46 | 62.50 | -22.96 |  | too thin |
| dot_fire_after_black | 0 | 1 | 0.00 | -77.39 |  |  | -80.94 | 0.00 |  |  | too thin |
| dot_fire_after_hot | 2 | 12 | 25.00 | -8.44 | 0.84 | 66.67 | -10.34 | 44.44 | 11.18 |  | too thin |
| hot_fire_hiatr | 2 | 15 | 13.33 | -13.26 | -7.08 | 50.00 | -16.99 | 38.46 | 9.91 |  | too thin |
| mom_run_1 | 3 | 12 | 50.00 | -16.15 | -8.63 | 50.00 | -11.71 | 33.33 | 3.08 |  | too thin |
| mom_run_2 | 2 | 12 | 50.00 | -4.08 | -4.84 | 50.00 | -6.75 | 50.00 | 1.91 |  | too thin |
| mom_run_3plus | 2 | 12 | 16.67 | 1.51 | -6.09 | 50.00 | -0.54 | 70.00 | -5.54 |  | too thin |
| score_70 | 2 | 12 | 16.67 | 4.99 | -6.09 | 50.00 | 5.58 | 80.00 | -11.67 |  | too thin |
| score_85 | 3 | 13 | 30.77 | 1.70 | 4.46 | 75.00 | -3.76 | 66.67 | 8.22 |  | too thin |
| score_92 | 2 | 12 | 25.00 | -5.87 | -13.80 | 33.33 | -3.27 | 66.67 | -10.53 |  | too thin |
| score_setup_70 | 2 | 12 | 16.67 | -0.67 | -6.09 | 50.00 | -0.45 | 60.00 | -5.64 |  | too thin |
| screener_top5 | 2 | 12 | 16.67 | 1.08 | -6.09 | 50.00 | 1.27 | 60.00 | -7.35 |  | too thin |
| time_0945-1030 | 2 | 13 | 69.23 | -1.78 | 7.12 | 88.89 | -13.12 | 25.00 | 20.24 |  | too thin |
| time_1030-1130 | 2 | 14 | 21.43 | -5.77 | 15.00 | 100.00 | -20.64 | 27.27 | 35.64 |  | too thin |
| time_1130-1300 | 0 | 13 | 0.00 | -22.70 |  |  | -23.24 | 30.77 |  |  | too thin |
| time_1300-1500 | 2 | 11 | 27.27 | -11.31 | -29.38 | 0.00 | 1.10 | 50.00 | -30.48 |  | too thin |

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
