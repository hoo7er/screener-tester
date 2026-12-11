# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 15 | 786 | 19.72 | -6.52 | -3.57 | 63.23 | -6.34 | 58.32 | 2.77 | 0.15 | no gain |
| control_random | 6 | 75 | 13.33 | -9.55 | 8.36 | 90.00 | -9.12 | 50.77 | 17.48 |  | too thin |
| control_random_hiatr | 6 | 72 | 12.50 | -9.19 | -9.22 | 55.56 | -6.95 | 55.56 | -2.26 |  | too thin |
| dot_compressing_black | 9 | 75 | 20.00 | -3.36 | -2.89 | 66.67 | -5.10 | 61.67 | 2.21 | 0.85 | too thin |
| dot_compressing_hot | 9 | 73 | 27.40 | -13.14 | -4.67 | 55.00 | -10.00 | 52.83 | 5.32 | 0.76 | too thin |
| dot_fire_after_black | 2 | 16 | 12.50 | 0.15 | 13.00 | 100.00 | -5.34 | 57.14 | 18.34 |  | too thin |
| dot_fire_after_hot | 7 | 73 | 12.33 | -5.54 | -6.65 | 55.56 | -8.08 | 53.12 | 1.42 |  | too thin |
| hot_fire_hiatr | 4 | 64 | 7.81 | -8.42 | -4.99 | 60.00 | -5.87 | 59.32 | 0.88 |  | too thin |
| mom_run_1 | 12 | 72 | 30.56 | -7.80 | 0.55 | 68.18 | -6.03 | 58.00 | 6.57 | 0.36 | too thin |
| mom_run_2 | 8 | 75 | 26.67 | -10.28 | -0.07 | 70.00 | -8.59 | 52.73 | 8.51 | 0.38 | too thin |
| mom_run_3plus | 7 | 75 | 12.00 | -7.26 | -10.52 | 44.44 | -7.03 | 56.06 | -3.49 |  | too thin |
| score_70 | 7 | 75 | 13.33 | -9.98 | -13.21 | 40.00 | -8.10 | 53.85 | -5.11 |  | too thin |
| score_85 | 9 | 74 | 16.22 | -8.40 | -5.87 | 58.33 | -8.35 | 53.23 | 2.49 | 0.69 | too thin |
| score_92 | 6 | 63 | 15.87 | -9.57 | -5.37 | 60.00 | -7.24 | 56.60 | 1.87 |  | too thin |
| score_setup_70 | 8 | 75 | 16.00 | -10.38 | -8.84 | 50.00 | -7.69 | 53.97 | -1.15 | 0.19 | too thin |
| screener_top5 | 8 | 75 | 16.00 | -8.39 | -5.26 | 58.33 | -7.59 | 55.56 | 2.34 | 0.36 | too thin |
| time_0945-1030 | 14 | 73 | 54.79 | -9.86 | -7.71 | 55.00 | -15.48 | 36.36 | 7.77 | 0.17 | no gain |
| time_1030-1130 | 7 | 74 | 12.16 | -6.48 | 3.85 | 77.78 | -4.94 | 61.54 | 8.79 |  | too thin |
| time_1130-1300 | 4 | 75 | 5.33 | -6.94 | 2.65 | 75.00 | -8.20 | 56.34 | 10.85 |  | too thin |
| time_1300-1500 | 11 | 75 | 21.33 | -2.93 | -5.05 | 62.50 | 1.22 | 76.27 | -6.27 | 0.20 | too thin |

## plan13 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 4 | 217 | 28.11 | -7.68 | -3.84 | 60.66 | -11.13 | 45.51 | 7.29 |  | too thin |
| control_random | 2 | 20 | 10.00 | -14.17 | 13.00 | 100.00 | -16.72 | 33.33 | 29.72 |  | too thin |
| control_random_hiatr | 3 | 20 | 25.00 | -5.17 | 2.41 | 80.00 | -22.18 | 20.00 | 24.59 |  | too thin |
| dot_compressing_black | 3 | 20 | 30.00 | -0.28 | -0.93 | 66.67 | -3.07 | 64.29 | 2.13 |  | too thin |
| dot_compressing_hot | 1 | 20 | 35.00 | -17.20 | -17.08 | 28.57 | -14.86 | 46.15 | -2.22 |  | too thin |
| dot_fire_after_black | 1 | 3 | 33.33 | -14.94 | 13.00 | 100.00 | -28.44 | 0.00 | 41.44 |  | too thin |
| dot_fire_after_hot | 3 | 20 | 25.00 | -1.59 | -3.37 | 60.00 | -0.59 | 66.67 | -2.78 |  | too thin |
| hot_fire_hiatr | 3 | 20 | 15.00 | -4.16 | -0.99 | 66.67 | -2.41 | 64.71 | 1.42 |  | too thin |
| mom_run_1 | 4 | 20 | 40.00 | -13.38 | -8.61 | 50.00 | -20.01 | 25.00 | 11.39 |  | too thin |
| mom_run_2 | 3 | 20 | 50.00 | -13.80 | -3.69 | 60.00 | -17.54 | 30.00 | 13.85 |  | too thin |
| mom_run_3plus | 2 | 20 | 15.00 | -6.90 | -14.41 | 33.33 | -5.44 | 58.82 | -8.97 |  | too thin |
| score_70 | 2 | 20 | 15.00 | -8.85 | -14.41 | 33.33 | -11.32 | 47.06 | -3.09 |  | too thin |
| score_85 | 3 | 20 | 20.00 | -6.84 | 2.62 | 75.00 | -9.84 | 50.00 | 12.46 |  | too thin |
| score_92 | 2 | 18 | 16.67 | -6.21 | -0.99 | 66.67 | -8.54 | 53.33 | 7.55 |  | too thin |
| score_setup_70 | 2 | 20 | 15.00 | -10.43 | -14.41 | 33.33 | -12.78 | 41.18 | -1.63 |  | too thin |
| screener_top5 | 2 | 20 | 15.00 | -8.17 | -14.41 | 33.33 | -10.17 | 47.06 | -4.24 |  | too thin |
| time_0945-1030 | 3 | 20 | 70.00 | -11.29 | -5.38 | 57.14 | -20.61 | 16.67 | 15.23 |  | too thin |
| time_1030-1130 | 3 | 19 | 21.05 | -4.67 | 2.60 | 75.00 | -13.02 | 40.00 | 15.61 |  | too thin |
| time_1130-1300 | 0 | 20 | 0.00 | -8.24 |  |  | -10.92 | 45.00 |  |  | too thin |
| time_1300-1500 | 3 | 20 | 25.00 | -3.36 | -3.24 | 60.00 | 0.88 | 73.33 | -4.12 |  | too thin |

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
| ALL signals (unique) | 15 | 779 | 19.77 | -6.40 | -4.73 | 61.04 | -8.02 | 54.72 | 3.29 | 0.26 | no gain |
| control_random | 6 | 75 | 13.33 | -6.20 | 8.39 | 90.00 | -9.99 | 50.77 | 18.38 |  | too thin |
| control_random_hiatr | 6 | 72 | 12.50 | -9.16 | -6.45 | 55.56 | -12.38 | 47.62 | 5.93 |  | too thin |
| dot_compressing_black | 9 | 73 | 19.18 | -5.43 | -3.04 | 64.29 | -9.68 | 49.15 | 6.64 | 0.37 | too thin |
| dot_compressing_hot | 9 | 72 | 27.78 | -8.90 | -8.77 | 50.00 | -5.67 | 57.69 | -3.10 | 0.30 | too thin |
| dot_fire_after_black | 2 | 16 | 12.50 | -7.47 | 13.00 | 100.00 | -13.45 | 50.00 | 26.45 |  | too thin |
| dot_fire_after_hot | 7 | 71 | 12.68 | -5.23 | -5.38 | 55.56 | -5.65 | 58.06 | 0.26 |  | too thin |
| hot_fire_hiatr | 4 | 64 | 7.81 | -9.60 | -5.33 | 60.00 | -11.51 | 45.76 | 6.18 |  | too thin |
| mom_run_1 | 12 | 72 | 30.56 | -4.50 | 1.34 | 72.73 | -6.86 | 54.00 | 8.20 | 0.49 | too thin |
| mom_run_2 | 8 | 75 | 26.67 | -5.17 | 0.04 | 70.00 | -7.65 | 52.73 | 7.68 | 0.41 | too thin |
| mom_run_3plus | 7 | 74 | 12.16 | -7.54 | -11.06 | 44.44 | -6.76 | 56.92 | -4.30 |  | too thin |
| score_70 | 7 | 75 | 13.33 | -7.14 | -8.36 | 50.00 | -5.36 | 56.92 | -3.00 |  | too thin |
| score_85 | 9 | 74 | 16.22 | -7.94 | -1.45 | 66.67 | -6.86 | 54.84 | 5.41 | 0.91 | too thin |
| score_92 | 6 | 63 | 15.87 | -9.75 | -3.73 | 60.00 | -8.16 | 52.83 | 4.43 |  | too thin |
| score_setup_70 | 8 | 74 | 16.22 | -8.01 | -8.64 | 50.00 | -4.79 | 58.06 | -3.85 | 0.09 | too thin |
| screener_top5 | 8 | 74 | 16.22 | -7.00 | -8.64 | 50.00 | -5.78 | 56.45 | -2.86 | 0.06 | too thin |
| time_0945-1030 | 14 | 72 | 55.56 | -12.07 | -9.32 | 52.50 | -18.55 | 37.50 | 9.24 | 0.08 | no gain |
| time_1030-1130 | 7 | 74 | 12.16 | -5.53 | -2.22 | 66.67 | -4.29 | 61.54 | 2.07 |  | too thin |
| time_1130-1300 | 4 | 75 | 5.33 | -7.97 | -7.69 | 50.00 | -10.58 | 52.11 | 2.89 |  | too thin |
| time_1300-1500 | 11 | 74 | 21.62 | -3.13 | -9.68 | 56.25 | -1.26 | 70.69 | -8.42 | 0.16 | too thin |

## plan13 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 4 | 212 | 28.30 | -8.26 | -4.41 | 60.00 | -9.47 | 50.66 | 5.06 |  | too thin |
| control_random | 2 | 20 | 10.00 | -10.60 | 13.00 | 100.00 | -10.35 | 44.44 | 23.35 |  | too thin |
| control_random_hiatr | 3 | 20 | 25.00 | -10.64 | 4.42 | 80.00 | -16.00 | 33.33 | 20.42 |  | too thin |
| dot_compressing_black | 3 | 19 | 26.32 | -1.49 | -3.69 | 60.00 | -2.56 | 64.29 | -1.13 |  | too thin |
| dot_compressing_hot | 1 | 20 | 35.00 | -12.75 | -16.88 | 28.57 | -7.61 | 53.85 | -9.27 |  | too thin |
| dot_fire_after_black | 1 | 3 | 33.33 | -17.13 | 13.00 | 100.00 | -33.97 | 50.00 | 46.97 |  | too thin |
| dot_fire_after_hot | 3 | 18 | 27.78 | -7.26 | -3.27 | 60.00 | -6.73 | 53.85 | 3.46 |  | too thin |
| hot_fire_hiatr | 3 | 20 | 15.00 | -7.39 | -1.06 | 66.67 | -6.03 | 58.82 | 4.97 |  | too thin |
| mom_run_1 | 4 | 20 | 40.00 | -12.09 | -2.60 | 62.50 | -14.38 | 33.33 | 11.77 |  | too thin |
| mom_run_2 | 3 | 20 | 50.00 | -6.50 | 0.39 | 70.00 | -11.72 | 40.00 | 12.12 |  | too thin |
| mom_run_3plus | 2 | 19 | 15.79 | -8.34 | -14.02 | 33.33 | -5.69 | 56.25 | -8.32 |  | too thin |
| score_70 | 2 | 20 | 15.00 | -7.66 | -14.02 | 33.33 | -5.39 | 52.94 | -8.63 |  | too thin |
| score_85 | 3 | 20 | 20.00 | -9.25 | 2.96 | 75.00 | -10.94 | 43.75 | 13.90 |  | too thin |
| score_92 | 2 | 18 | 16.67 | -9.49 | -14.46 | 33.33 | -8.57 | 53.33 | -5.90 |  | too thin |
| score_setup_70 | 2 | 19 | 15.79 | -11.14 | -14.02 | 33.33 | -8.97 | 43.75 | -5.04 |  | too thin |
| screener_top5 | 2 | 19 | 15.79 | -6.75 | -14.02 | 33.33 | -3.99 | 56.25 | -10.03 |  | too thin |
| time_0945-1030 | 3 | 19 | 73.68 | -12.39 | -6.35 | 57.14 | -23.43 | 20.00 | 17.08 |  | too thin |
| time_1030-1130 | 3 | 19 | 21.05 | -4.06 | 2.13 | 75.00 | -17.70 | 33.33 | 19.82 |  | too thin |
| time_1130-1300 | 0 | 20 | 0.00 | -13.36 |  |  | -13.36 | 50.00 |  |  | too thin |
| time_1300-1500 | 3 | 19 | 26.32 | -6.26 | -16.67 | 40.00 | -1.97 | 71.43 | -14.70 |  | too thin |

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
| ALL signals (unique) | 15 | 787 | 19.70 | -6.95 | -3.70 | 60.65 | -6.62 | 54.43 | 2.92 | 0.14 | no gain |
| control_random | 6 | 75 | 13.33 | -10.80 | 10.16 | 90.00 | -9.84 | 46.15 | 20.00 |  | too thin |
| control_random_hiatr | 6 | 72 | 12.50 | -9.42 | -8.11 | 55.56 | -7.94 | 50.79 | -0.17 |  | too thin |
| dot_compressing_black | 9 | 75 | 20.00 | -4.25 | -3.99 | 60.00 | -6.99 | 55.00 | 3.01 | 0.94 | too thin |
| dot_compressing_hot | 9 | 73 | 27.40 | -12.69 | -2.79 | 60.00 | -10.14 | 49.06 | 7.35 | 0.41 | too thin |
| dot_fire_after_black | 2 | 16 | 12.50 | -1.35 | 15.00 | 100.00 | -7.43 | 50.00 | 22.43 |  | too thin |
| dot_fire_after_hot | 7 | 73 | 12.33 | -8.44 | -5.54 | 55.56 | -9.23 | 48.44 | 3.69 |  | too thin |
| hot_fire_hiatr | 4 | 64 | 7.81 | -12.06 | -3.79 | 60.00 | -6.78 | 55.93 | 2.99 |  | too thin |
| mom_run_1 | 12 | 72 | 30.56 | -7.99 | 2.37 | 72.73 | -7.51 | 52.00 | 9.88 | 0.08 | too thin |
| mom_run_2 | 8 | 75 | 26.67 | -9.70 | -3.59 | 60.00 | -9.45 | 47.27 | 5.87 | 0.67 | too thin |
| mom_run_3plus | 7 | 75 | 12.00 | -8.60 | -9.63 | 44.44 | -6.59 | 53.03 | -3.04 |  | too thin |
| score_70 | 7 | 75 | 13.33 | -11.76 | -12.41 | 40.00 | -8.63 | 50.77 | -3.78 |  | too thin |
| score_85 | 9 | 74 | 16.22 | -9.75 | -4.70 | 58.33 | -8.51 | 50.00 | 3.81 | 0.93 | too thin |
| score_92 | 6 | 63 | 15.87 | -10.29 | -4.17 | 60.00 | -7.93 | 52.83 | 3.75 |  | too thin |
| score_setup_70 | 8 | 75 | 16.00 | -12.24 | -7.84 | 50.00 | -8.48 | 49.21 | 0.64 | 0.50 | too thin |
| screener_top5 | 8 | 75 | 16.00 | -9.99 | -4.09 | 58.33 | -7.76 | 52.38 | 3.67 | 0.57 | too thin |
| time_0945-1030 | 14 | 73 | 54.79 | -10.28 | -8.90 | 50.00 | -14.46 | 36.36 | 5.56 | 0.29 | no gain |
| time_1030-1130 | 7 | 75 | 12.00 | -5.51 | 5.41 | 77.78 | -4.31 | 59.09 | 9.71 |  | too thin |
| time_1130-1300 | 4 | 75 | 5.33 | -6.95 | 4.15 | 75.00 | -7.26 | 54.93 | 11.41 |  | too thin |
| time_1300-1500 | 11 | 75 | 21.33 | -2.04 | -3.80 | 62.50 | 1.50 | 71.19 | -5.30 | 0.30 | too thin |

## plan15 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 4 | 218 | 27.98 | -9.19 | -3.61 | 59.02 | -10.67 | 43.31 | 7.05 |  | too thin |
| control_random | 2 | 20 | 10.00 | -17.90 | 15.00 | 100.00 | -18.45 | 27.78 | 33.45 |  | too thin |
| control_random_hiatr | 3 | 20 | 25.00 | -6.38 | 4.01 | 80.00 | -24.71 | 13.33 | 28.72 |  | too thin |
| dot_compressing_black | 3 | 20 | 30.00 | -3.95 | -1.77 | 66.67 | -4.87 | 57.14 | 3.09 |  | too thin |
| dot_compressing_hot | 1 | 20 | 35.00 | -16.50 | -16.51 | 28.57 | -13.93 | 46.15 | -2.58 |  | too thin |
| dot_fire_after_black | 1 | 3 | 33.33 | -14.28 | 15.00 | 100.00 | -28.44 | 0.00 | 43.44 |  | too thin |
| dot_fire_after_hot | 3 | 20 | 25.00 | -4.83 | -2.17 | 60.00 | 0.46 | 66.67 | -2.62 |  | too thin |
| hot_fire_hiatr | 3 | 20 | 15.00 | -9.32 | 0.34 | 66.67 | -1.12 | 64.71 | 1.46 |  | too thin |
| mom_run_1 | 4 | 20 | 40.00 | -12.58 | -7.61 | 50.00 | -19.51 | 25.00 | 11.89 |  | too thin |
| mom_run_2 | 3 | 20 | 50.00 | -13.00 | -2.49 | 60.00 | -16.94 | 30.00 | 14.45 |  | too thin |
| mom_run_3plus | 2 | 20 | 15.00 | -9.63 | -13.74 | 33.33 | -3.71 | 58.82 | -10.03 |  | too thin |
| score_70 | 2 | 20 | 15.00 | -12.16 | -13.74 | 33.33 | -10.37 | 47.06 | -3.37 |  | too thin |
| score_85 | 3 | 20 | 20.00 | -7.91 | 4.12 | 75.00 | -8.84 | 50.00 | 12.96 |  | too thin |
| score_92 | 2 | 18 | 16.67 | -8.38 | 0.34 | 66.67 | -7.47 | 53.33 | 7.82 |  | too thin |
| score_setup_70 | 2 | 20 | 15.00 | -13.36 | -13.74 | 33.33 | -11.40 | 41.18 | -2.35 |  | too thin |
| screener_top5 | 2 | 20 | 15.00 | -11.00 | -13.74 | 33.33 | -8.67 | 47.06 | -5.07 |  | too thin |
| time_0945-1030 | 3 | 20 | 70.00 | -14.27 | -7.61 | 50.00 | -18.70 | 16.67 | 11.09 |  | too thin |
| time_1030-1130 | 3 | 20 | 20.00 | -4.13 | 4.10 | 75.00 | -11.48 | 37.50 | 15.57 |  | too thin |
| time_1130-1300 | 0 | 20 | 0.00 | -7.24 |  |  | -10.02 | 45.00 |  |  | too thin |
| time_1300-1500 | 3 | 20 | 25.00 | -1.99 | -2.04 | 60.00 | 2.44 | 66.67 | -4.48 |  | too thin |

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
| ALL signals (unique) | 15 | 787 | 19.70 | -6.09 | -4.28 | 56.77 | -7.52 | 49.53 | 3.23 | 0.23 | no gain |
| control_random | 6 | 75 | 13.33 | -5.57 | 10.19 | 90.00 | -8.06 | 49.23 | 18.25 |  | too thin |
| control_random_hiatr | 6 | 72 | 12.50 | -9.09 | -5.34 | 55.56 | -13.53 | 42.86 | 8.19 |  | too thin |
| dot_compressing_black | 9 | 75 | 20.00 | -4.88 | -4.27 | 53.33 | -9.23 | 43.33 | 4.96 | 0.57 | too thin |
| dot_compressing_hot | 9 | 73 | 27.40 | -9.24 | -10.49 | 45.00 | -4.96 | 50.94 | -5.53 | 0.24 | too thin |
| dot_fire_after_black | 2 | 16 | 12.50 | -2.13 | 15.00 | 100.00 | -6.65 | 50.00 | 21.65 |  | too thin |
| dot_fire_after_hot | 7 | 73 | 12.33 | -5.86 | -3.76 | 44.44 | -6.71 | 48.44 | 2.94 |  | too thin |
| hot_fire_hiatr | 4 | 64 | 7.81 | -9.65 | 1.40 | 60.00 | -11.92 | 44.07 | 13.32 |  | too thin |
| mom_run_1 | 12 | 72 | 30.56 | -5.83 | -3.00 | 59.09 | -5.84 | 48.00 | 2.84 | 0.78 | too thin |
| mom_run_2 | 8 | 75 | 26.67 | -5.88 | -0.25 | 60.00 | -6.95 | 47.27 | 6.70 | 0.69 | too thin |
| mom_run_3plus | 7 | 75 | 12.00 | -8.39 | -7.70 | 44.44 | -8.34 | 46.97 | 0.64 |  | too thin |
| score_70 | 7 | 75 | 13.33 | -6.77 | -9.47 | 40.00 | -5.86 | 50.77 | -3.61 |  | too thin |
| score_85 | 9 | 74 | 16.22 | -8.09 | -3.74 | 58.33 | -8.02 | 45.16 | 4.28 | 0.87 | too thin |
| score_92 | 6 | 63 | 15.87 | -10.37 | -6.88 | 50.00 | -6.72 | 50.94 | -0.16 |  | too thin |
| score_setup_70 | 8 | 75 | 16.00 | -7.84 | -9.40 | 41.67 | -5.63 | 49.21 | -3.78 | 0.19 | too thin |
| screener_top5 | 8 | 75 | 16.00 | -6.86 | -9.40 | 41.67 | -4.97 | 50.79 | -4.43 | 0.10 | too thin |
| time_0945-1030 | 14 | 73 | 54.79 | -13.20 | -8.90 | 52.50 | -18.84 | 30.30 | 9.94 | 0.08 | no gain |
| time_1030-1130 | 7 | 75 | 12.00 | -6.43 | 0.63 | 66.67 | -5.30 | 56.06 | 5.93 |  | too thin |
| time_1130-1300 | 4 | 75 | 5.33 | -7.38 | -19.30 | 25.00 | -8.50 | 53.52 | -10.81 |  | too thin |
| time_1300-1500 | 11 | 75 | 21.33 | -0.42 | -2.14 | 62.50 | 0.63 | 62.71 | -2.77 | 0.41 | too thin |

## plan15 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 4 | 218 | 27.98 | -8.44 | -3.81 | 59.02 | -9.66 | 45.22 | 5.85 |  | too thin |
| control_random | 2 | 20 | 10.00 | -10.92 | 15.00 | 100.00 | -9.00 | 44.44 | 24.00 |  | too thin |
| control_random_hiatr | 3 | 20 | 25.00 | -9.74 | 6.02 | 80.00 | -15.33 | 33.33 | 21.35 |  | too thin |
| dot_compressing_black | 3 | 20 | 30.00 | -0.53 | -2.56 | 66.67 | -1.97 | 57.14 | -0.59 |  | too thin |
| dot_compressing_hot | 1 | 20 | 35.00 | -13.35 | -17.87 | 28.57 | -7.24 | 46.15 | -10.63 |  | too thin |
| dot_fire_after_black | 1 | 3 | 33.33 | -15.80 | 15.00 | 100.00 | -32.97 | 50.00 | 47.97 |  | too thin |
| dot_fire_after_hot | 3 | 20 | 25.00 | -7.77 | 0.32 | 60.00 | -9.27 | 46.67 | 9.59 |  | too thin |
| hot_fire_hiatr | 3 | 20 | 15.00 | -6.19 | 0.28 | 66.67 | -9.46 | 52.94 | 9.74 |  | too thin |
| mom_run_1 | 4 | 20 | 40.00 | -16.68 | -8.95 | 50.00 | -15.65 | 25.00 | 6.70 |  | too thin |
| mom_run_2 | 3 | 20 | 50.00 | -7.87 | -1.17 | 60.00 | -10.92 | 40.00 | 9.76 |  | too thin |
| mom_run_3plus | 2 | 20 | 15.00 | -7.77 | -9.37 | 33.33 | -9.20 | 47.06 | -0.16 |  | too thin |
| score_70 | 2 | 20 | 15.00 | -7.68 | -9.37 | 33.33 | -5.55 | 52.94 | -3.81 |  | too thin |
| score_85 | 3 | 20 | 20.00 | -8.73 | 4.46 | 75.00 | -11.51 | 43.75 | 15.96 |  | too thin |
| score_92 | 2 | 18 | 16.67 | -10.54 | -13.80 | 33.33 | -7.50 | 53.33 | -6.30 |  | too thin |
| score_setup_70 | 2 | 20 | 15.00 | -11.07 | -9.37 | 33.33 | -9.10 | 41.18 | -0.27 |  | too thin |
| screener_top5 | 2 | 20 | 15.00 | -8.03 | -9.37 | 33.33 | -5.58 | 47.06 | -3.79 |  | too thin |
| time_0945-1030 | 3 | 20 | 70.00 | -12.36 | -3.76 | 64.29 | -19.94 | 16.67 | 16.19 |  | too thin |
| time_1030-1130 | 3 | 20 | 20.00 | -6.54 | 3.63 | 75.00 | -18.56 | 31.25 | 22.19 |  | too thin |
| time_1130-1300 | 0 | 20 | 0.00 | -14.50 |  |  | -14.77 | 45.00 |  |  | too thin |
| time_1300-1500 | 3 | 20 | 25.00 | -3.60 | -11.63 | 40.00 | 3.82 | 60.00 | -15.44 |  | too thin |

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
