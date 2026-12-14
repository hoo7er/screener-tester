# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 16 | 834 | 19.66 | -6.77 | -4.31 | 61.59 | -6.83 | 57.01 | 2.52 | 0.17 | no gain |
| control_random | 6 | 80 | 12.50 | -10.75 | 8.36 | 90.00 | -9.95 | 48.57 | 18.31 |  | too thin |
| control_random_hiatr | 6 | 77 | 11.69 | -9.45 | -9.22 | 55.56 | -8.65 | 51.47 | -0.57 |  | too thin |
| dot_compressing_black | 9 | 80 | 18.75 | -3.42 | -2.89 | 66.67 | -6.46 | 58.46 | 3.57 | 0.85 | too thin |
| dot_compressing_hot | 10 | 78 | 29.49 | -13.66 | -6.41 | 52.17 | -10.83 | 50.91 | 4.42 | 0.56 | too thin |
| dot_fire_after_black | 2 | 17 | 11.76 | -1.70 | 13.00 | 100.00 | -6.97 | 53.33 | 19.97 |  | too thin |
| dot_fire_after_hot | 7 | 77 | 11.69 | -6.25 | -6.65 | 55.56 | -8.67 | 51.47 | 2.02 |  | too thin |
| hot_fire_hiatr | 5 | 69 | 8.70 | -9.38 | -8.59 | 50.00 | -7.43 | 55.56 | -1.17 |  | too thin |
| mom_run_1 | 13 | 77 | 29.87 | -9.28 | -0.78 | 65.22 | -7.92 | 53.70 | 7.13 | 0.35 | too thin |
| mom_run_2 | 8 | 80 | 25.00 | -10.43 | -0.07 | 70.00 | -9.60 | 50.00 | 9.53 | 0.38 | too thin |
| mom_run_3plus | 7 | 79 | 11.39 | -7.94 | -10.52 | 44.44 | -8.28 | 52.86 | -2.24 |  | too thin |
| score_70 | 8 | 79 | 13.92 | -9.92 | -14.43 | 36.36 | -8.38 | 52.94 | -6.04 | 0.14 | too thin |
| score_85 | 10 | 78 | 16.67 | -8.41 | -7.46 | 53.85 | -8.64 | 52.31 | 1.18 | 0.59 | too thin |
| score_92 | 7 | 67 | 16.42 | -9.52 | -3.70 | 63.64 | -6.99 | 57.14 | 3.29 |  | too thin |
| score_setup_70 | 9 | 79 | 16.46 | -10.30 | -10.21 | 46.15 | -8.01 | 53.03 | -2.20 | 0.15 | too thin |
| screener_top5 | 9 | 79 | 16.46 | -8.94 | -6.90 | 53.85 | -8.55 | 53.03 | 1.65 | 0.38 | too thin |
| time_0945-1030 | 15 | 78 | 56.41 | -8.96 | -8.95 | 52.27 | -14.64 | 38.24 | 5.69 | 0.36 | no gain |
| time_1030-1130 | 8 | 80 | 13.75 | -7.41 | 0.98 | 72.73 | -5.18 | 60.87 | 6.16 | 0.16 | too thin |
| time_1130-1300 | 5 | 80 | 6.25 | -6.21 | 4.72 | 80.00 | -7.68 | 57.33 | 12.40 |  | too thin |
| time_1300-1500 | 11 | 79 | 20.25 | -2.52 | -5.05 | 62.50 | 1.97 | 77.78 | -7.02 | 0.20 | too thin |

## plan13 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 4 | 218 | 27.98 | -7.68 | -3.84 | 60.66 | -10.97 | 45.86 | 7.14 |  | too thin |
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
| time_1030-1130 | 3 | 20 | 20.00 | -4.67 | 2.60 | 75.00 | -11.39 | 43.75 | 13.99 |  | too thin |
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
| ALL signals (unique) | 16 | 821 | 19.98 | -6.89 | -4.97 | 60.37 | -8.61 | 53.12 | 3.64 | 0.15 | no gain |
| control_random | 6 | 77 | 12.99 | -6.78 | 8.39 | 90.00 | -10.56 | 49.25 | 18.95 |  | too thin |
| control_random_hiatr | 6 | 77 | 11.69 | -10.22 | -6.45 | 55.56 | -13.57 | 44.12 | 7.12 |  | too thin |
| dot_compressing_black | 9 | 79 | 18.99 | -6.16 | -1.98 | 66.67 | -10.49 | 46.88 | 8.51 | 0.37 | too thin |
| dot_compressing_hot | 10 | 78 | 29.49 | -9.86 | -9.80 | 47.83 | -6.97 | 54.55 | -2.83 | 0.52 | too thin |
| dot_fire_after_black | 2 | 17 | 11.76 | -8.68 | 13.00 | 100.00 | -14.40 | 46.67 | 27.40 |  | too thin |
| dot_fire_after_hot | 7 | 75 | 12.00 | -5.94 | -5.38 | 55.56 | -6.47 | 56.06 | 1.08 |  | too thin |
| hot_fire_hiatr | 5 | 69 | 8.70 | -10.40 | -2.27 | 66.67 | -12.65 | 42.86 | 10.37 |  | too thin |
| mom_run_1 | 13 | 76 | 30.26 | -5.74 | 0.00 | 69.57 | -8.20 | 50.94 | 8.20 | 0.47 | too thin |
| mom_run_2 | 8 | 79 | 25.32 | -6.19 | 0.04 | 70.00 | -9.05 | 49.15 | 9.09 | 0.41 | too thin |
| mom_run_3plus | 7 | 77 | 11.69 | -8.33 | -11.06 | 44.44 | -7.80 | 54.41 | -3.26 |  | too thin |
| score_70 | 8 | 78 | 14.10 | -7.47 | -6.42 | 54.55 | -6.06 | 55.22 | -0.36 | 0.79 | too thin |
| score_85 | 10 | 77 | 16.88 | -8.25 | -0.34 | 69.23 | -7.54 | 53.12 | 7.20 | 0.68 | too thin |
| score_92 | 7 | 67 | 16.42 | -9.62 | -2.21 | 63.64 | -8.57 | 51.79 | 6.36 |  | too thin |
| score_setup_70 | 9 | 78 | 16.67 | -8.55 | -6.98 | 53.85 | -5.95 | 55.38 | -1.03 | 0.58 | too thin |
| screener_top5 | 9 | 77 | 16.88 | -7.30 | -6.98 | 53.85 | -6.55 | 54.69 | -0.42 | 0.66 | too thin |
| time_0945-1030 | 15 | 78 | 56.41 | -12.36 | -10.19 | 50.00 | -18.03 | 38.24 | 7.84 | 0.19 | no gain |
| time_1030-1130 | 8 | 80 | 13.75 | -6.22 | -3.70 | 63.64 | -5.15 | 59.42 | 1.45 | 0.29 | too thin |
| time_1130-1300 | 5 | 79 | 6.33 | -7.42 | -3.55 | 60.00 | -10.17 | 52.70 | 6.62 |  | too thin |
| time_1300-1500 | 11 | 75 | 21.33 | -3.45 | -9.68 | 56.25 | -1.77 | 69.49 | -7.91 | 0.24 | too thin |

## plan13 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 4 | 218 | 27.98 | -8.15 | -4.13 | 60.66 | -9.61 | 50.32 | 5.49 |  | too thin |
| control_random | 2 | 20 | 10.00 | -10.60 | 13.00 | 100.00 | -10.35 | 44.44 | 23.35 |  | too thin |
| control_random_hiatr | 3 | 20 | 25.00 | -10.64 | 4.42 | 80.00 | -16.00 | 33.33 | 20.42 |  | too thin |
| dot_compressing_black | 3 | 20 | 30.00 | -0.76 | -0.91 | 66.67 | -2.56 | 64.29 | 1.65 |  | too thin |
| dot_compressing_hot | 1 | 20 | 35.00 | -12.75 | -16.88 | 28.57 | -7.61 | 53.85 | -9.27 |  | too thin |
| dot_fire_after_black | 1 | 3 | 33.33 | -17.13 | 13.00 | 100.00 | -33.97 | 50.00 | 46.97 |  | too thin |
| dot_fire_after_hot | 3 | 20 | 25.00 | -7.25 | -3.27 | 60.00 | -7.11 | 53.33 | 3.84 |  | too thin |
| hot_fire_hiatr | 3 | 20 | 15.00 | -7.39 | -1.06 | 66.67 | -6.03 | 58.82 | 4.97 |  | too thin |
| mom_run_1 | 4 | 20 | 40.00 | -12.09 | -2.60 | 62.50 | -14.38 | 33.33 | 11.77 |  | too thin |
| mom_run_2 | 3 | 20 | 50.00 | -5.52 | 0.39 | 70.00 | -11.72 | 40.00 | 12.12 |  | too thin |
| mom_run_3plus | 2 | 20 | 15.00 | -9.29 | -14.02 | 33.33 | -7.25 | 52.94 | -6.77 |  | too thin |
| score_70 | 2 | 20 | 15.00 | -7.66 | -14.02 | 33.33 | -5.39 | 52.94 | -8.63 |  | too thin |
| score_85 | 3 | 20 | 20.00 | -9.25 | 2.96 | 75.00 | -10.94 | 43.75 | 13.90 |  | too thin |
| score_92 | 2 | 18 | 16.67 | -9.49 | -14.46 | 33.33 | -8.57 | 53.33 | -5.90 |  | too thin |
| score_setup_70 | 2 | 20 | 15.00 | -11.94 | -14.02 | 33.33 | -10.34 | 41.18 | -3.68 |  | too thin |
| screener_top5 | 2 | 20 | 15.00 | -7.77 | -14.02 | 33.33 | -5.65 | 52.94 | -8.37 |  | too thin |
| time_0945-1030 | 3 | 20 | 70.00 | -13.36 | -6.35 | 57.14 | -24.92 | 16.67 | 18.57 |  | too thin |
| time_1030-1130 | 3 | 20 | 20.00 | -3.21 | 2.13 | 75.00 | -15.78 | 37.50 | 17.91 |  | too thin |
| time_1130-1300 | 0 | 20 | 0.00 | -13.36 |  |  | -13.36 | 50.00 |  |  | too thin |
| time_1300-1500 | 3 | 20 | 25.00 | -7.32 | -16.67 | 40.00 | -3.93 | 66.67 | -12.73 |  | too thin |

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
| ALL signals (unique) | 16 | 832 | 19.71 | -7.26 | -4.40 | 59.15 | -7.21 | 52.99 | 2.82 | 0.13 | no gain |
| control_random | 6 | 80 | 12.50 | -11.92 | 10.16 | 90.00 | -11.21 | 42.86 | 21.38 |  | too thin |
| control_random_hiatr | 6 | 77 | 11.69 | -9.61 | -8.11 | 55.56 | -9.56 | 47.06 | 1.46 |  | too thin |
| dot_compressing_black | 9 | 80 | 18.75 | -4.19 | -3.99 | 60.00 | -8.17 | 52.31 | 4.18 | 0.94 | too thin |
| dot_compressing_hot | 10 | 78 | 29.49 | -13.21 | -4.68 | 56.52 | -10.97 | 47.27 | 6.28 | 0.29 | too thin |
| dot_fire_after_black | 2 | 17 | 11.76 | -3.11 | 15.00 | 100.00 | -8.93 | 46.67 | 23.93 |  | too thin |
| dot_fire_after_hot | 7 | 77 | 11.69 | -9.60 | -5.54 | 55.56 | -9.72 | 47.06 | 4.18 |  | too thin |
| hot_fire_hiatr | 5 | 69 | 8.70 | -12.72 | -7.59 | 50.00 | -8.28 | 52.38 | 0.69 |  | too thin |
| mom_run_1 | 13 | 77 | 29.87 | -9.46 | 0.96 | 69.57 | -9.29 | 48.15 | 10.25 | 0.07 | too thin |
| mom_run_2 | 8 | 80 | 25.00 | -10.99 | -3.59 | 60.00 | -10.37 | 45.00 | 6.78 | 0.67 | too thin |
| mom_run_3plus | 7 | 79 | 11.39 | -9.19 | -9.63 | 44.44 | -7.86 | 50.00 | -1.77 |  | too thin |
| score_70 | 8 | 79 | 13.92 | -12.15 | -13.70 | 36.36 | -8.86 | 50.00 | -4.84 | 0.31 | too thin |
| score_85 | 10 | 78 | 16.67 | -10.26 | -6.38 | 53.85 | -8.76 | 49.23 | 2.38 | 0.82 | too thin |
| score_92 | 7 | 67 | 16.42 | -10.14 | -2.43 | 63.64 | -7.57 | 53.57 | 5.14 |  | too thin |
| score_setup_70 | 9 | 79 | 16.46 | -12.61 | -9.28 | 46.15 | -8.73 | 48.48 | -0.56 | 0.40 | too thin |
| screener_top5 | 9 | 79 | 16.46 | -10.43 | -5.82 | 53.85 | -8.70 | 50.00 | 2.88 | 0.61 | too thin |
| time_0945-1030 | 15 | 78 | 56.41 | -9.25 | -9.99 | 47.73 | -13.60 | 38.24 | 3.61 | 0.55 | no gain |
| time_1030-1130 | 8 | 80 | 13.75 | -6.48 | 2.43 | 72.73 | -4.81 | 57.97 | 7.24 | 0.16 | too thin |
| time_1130-1300 | 5 | 80 | 6.25 | -6.39 | 6.32 | 80.00 | -6.71 | 56.00 | 13.03 |  | too thin |
| time_1300-1500 | 11 | 77 | 20.78 | -1.60 | -3.80 | 62.50 | 1.95 | 72.13 | -5.74 | 0.30 | too thin |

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
| ALL signals (unique) | 16 | 821 | 19.98 | -6.52 | -4.61 | 56.10 | -8.00 | 48.40 | 3.39 | 0.15 | no gain |
| control_random | 6 | 77 | 12.99 | -6.17 | 10.19 | 90.00 | -8.69 | 47.76 | 18.88 |  | too thin |
| control_random_hiatr | 6 | 77 | 11.69 | -10.14 | -5.34 | 55.56 | -14.64 | 39.71 | 9.30 |  | too thin |
| dot_compressing_black | 9 | 79 | 18.99 | -5.56 | -4.27 | 53.33 | -9.75 | 42.19 | 5.48 | 0.57 | too thin |
| dot_compressing_hot | 10 | 78 | 29.49 | -9.90 | -11.21 | 43.48 | -5.88 | 49.09 | -5.34 | 0.33 | too thin |
| dot_fire_after_black | 2 | 17 | 11.76 | -3.66 | 15.00 | 100.00 | -8.05 | 46.67 | 23.05 |  | too thin |
| dot_fire_after_hot | 7 | 75 | 12.00 | -6.51 | -3.76 | 44.44 | -7.38 | 46.97 | 3.61 |  | too thin |
| hot_fire_hiatr | 5 | 69 | 8.70 | -10.42 | 3.67 | 66.67 | -13.03 | 41.27 | 16.70 |  | too thin |
| mom_run_1 | 13 | 76 | 30.26 | -7.00 | -4.14 | 56.52 | -7.23 | 45.28 | 3.08 | 0.77 | too thin |
| mom_run_2 | 8 | 79 | 25.32 | -7.09 | -0.25 | 60.00 | -8.40 | 44.07 | 8.16 | 0.69 | too thin |
| mom_run_3plus | 7 | 77 | 11.69 | -8.91 | -7.70 | 44.44 | -8.96 | 45.59 | 1.26 |  | too thin |
| score_70 | 8 | 78 | 14.10 | -7.09 | -7.25 | 45.45 | -6.55 | 49.25 | -0.70 | 0.86 | too thin |
| score_85 | 10 | 77 | 16.88 | -8.36 | -2.30 | 61.54 | -8.67 | 43.75 | 6.37 | 0.75 | too thin |
| score_92 | 7 | 67 | 16.42 | -10.14 | -4.89 | 54.55 | -7.16 | 50.00 | 2.28 |  | too thin |
| score_setup_70 | 9 | 78 | 16.67 | -8.11 | -7.53 | 46.15 | -6.34 | 47.69 | -1.19 | 0.70 | too thin |
| screener_top5 | 9 | 77 | 16.88 | -6.88 | -7.53 | 46.15 | -5.35 | 50.00 | -2.18 | 0.60 | too thin |
| time_0945-1030 | 15 | 78 | 56.41 | -13.11 | -9.76 | 50.00 | -17.85 | 32.35 | 8.08 | 0.19 | no gain |
| time_1030-1130 | 8 | 80 | 13.75 | -7.27 | -1.18 | 63.64 | -6.36 | 53.62 | 5.18 | 0.10 | too thin |
| time_1130-1300 | 5 | 79 | 6.33 | -6.79 | -12.44 | 40.00 | -8.13 | 54.05 | -4.32 |  | too thin |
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
