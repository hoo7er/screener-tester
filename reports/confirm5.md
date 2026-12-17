# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 19 | 968 | 19.83 | -5.75 | -3.62 | 63.02 | -6.01 | 58.76 | 2.39 | 0.20 | no gain |
| control_random | 8 | 95 | 13.68 | -9.31 | 9.43 | 92.31 | -7.09 | 54.88 | 16.52 | 0.10 | too thin |
| control_random_hiatr | 7 | 91 | 13.19 | -6.70 | -10.69 | 50.00 | -6.67 | 55.70 | -4.01 |  | too thin |
| dot_compressing_black | 11 | 91 | 20.88 | -2.17 | -1.83 | 68.42 | -5.74 | 59.72 | 3.91 | 0.85 | too thin |
| dot_compressing_hot | 12 | 90 | 30.00 | -12.05 | -5.05 | 55.56 | -8.51 | 55.56 | 3.47 | 0.72 | too thin |
| dot_fire_after_black | 3 | 23 | 13.04 | -4.45 | -1.58 | 66.67 | -7.27 | 55.00 | 5.69 |  | too thin |
| dot_fire_after_hot | 8 | 92 | 10.87 | -5.58 | -9.92 | 50.00 | -8.03 | 53.66 | -1.89 | 0.72 | too thin |
| hot_fire_hiatr | 6 | 83 | 8.43 | -7.36 | -12.98 | 42.86 | -6.88 | 56.58 | -6.10 |  | too thin |
| mom_run_1 | 15 | 88 | 30.68 | -8.42 | -1.83 | 62.96 | -6.90 | 55.74 | 5.07 | 0.79 | too thin |
| mom_run_2 | 9 | 91 | 24.18 | -9.22 | 1.11 | 72.73 | -8.52 | 52.17 | 9.64 | 0.25 | too thin |
| mom_run_3plus | 8 | 94 | 10.64 | -7.54 | -13.40 | 40.00 | -8.23 | 53.57 | -5.16 | 0.56 | too thin |
| score_70 | 10 | 94 | 14.89 | -9.18 | -15.20 | 35.71 | -8.87 | 52.50 | -6.33 | 0.07 | too thin |
| score_85 | 12 | 93 | 18.28 | -6.94 | -8.14 | 52.94 | -8.72 | 52.63 | 0.58 | 0.43 | too thin |
| score_92 | 8 | 79 | 15.19 | -8.25 | -2.31 | 66.67 | -8.02 | 55.22 | 5.71 | 0.80 | too thin |
| score_setup_70 | 11 | 94 | 17.02 | -9.50 | -11.68 | 43.75 | -8.56 | 52.56 | -3.11 | 0.06 | too thin |
| screener_top5 | 11 | 94 | 15.96 | -7.91 | -7.73 | 53.33 | -8.74 | 53.16 | 1.01 | 0.30 | too thin |
| time_0945-1030 | 17 | 92 | 59.78 | -6.07 | -6.16 | 58.18 | -12.40 | 43.24 | 6.24 | 0.49 | no gain |
| time_1030-1130 | 8 | 94 | 11.70 | -6.01 | 0.98 | 72.73 | -3.68 | 63.86 | 4.66 | 0.16 | too thin |
| time_1130-1300 | 6 | 93 | 6.45 | -6.03 | 6.10 | 83.33 | -7.90 | 56.32 | 14.00 |  | too thin |
| time_1300-1500 | 11 | 90 | 17.78 | -1.11 | -5.05 | 62.50 | 3.23 | 79.73 | -8.27 | 0.20 | too thin |

## plan13 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 7 | 349 | 25.21 | -4.69 | -2.17 | 64.77 | -7.02 | 55.17 | 4.84 |  | too thin |
| control_random | 4 | 35 | 14.29 | -8.77 | 13.00 | 100.00 | -6.19 | 56.67 | 19.19 |  | too thin |
| control_random_hiatr | 4 | 34 | 23.53 | 0.20 | -4.15 | 62.50 | -10.44 | 46.15 | 6.29 |  | too thin |
| dot_compressing_black | 5 | 31 | 32.26 | 2.13 | 0.30 | 70.00 | -1.74 | 66.67 | 2.04 |  | too thin |
| dot_compressing_hot | 3 | 32 | 34.38 | -11.34 | -9.85 | 45.45 | -6.36 | 61.90 | -3.49 |  | too thin |
| dot_fire_after_black | 1 | 8 | 12.50 | -11.22 | 13.00 | 100.00 | -13.96 | 42.86 | 26.96 |  | too thin |
| dot_fire_after_hot | 4 | 34 | 17.65 | -2.27 | -9.36 | 50.00 | -3.25 | 64.29 | -6.11 |  | too thin |
| hot_fire_hiatr | 4 | 34 | 11.76 | -1.37 | -10.57 | 50.00 | -3.20 | 63.33 | -7.37 |  | too thin |
| mom_run_1 | 6 | 31 | 38.71 | -9.50 | -8.36 | 50.00 | -12.29 | 42.11 | 3.93 |  | too thin |
| mom_run_2 | 4 | 31 | 38.71 | -9.06 | -0.91 | 66.67 | -9.85 | 47.37 | 8.94 |  | too thin |
| mom_run_3plus | 3 | 34 | 11.76 | -6.84 | -20.63 | 25.00 | -7.26 | 56.67 | -13.37 |  | too thin |
| score_70 | 4 | 34 | 17.65 | -7.94 | -16.23 | 33.33 | -12.32 | 46.43 | -3.90 |  | too thin |
| score_85 | 5 | 34 | 23.53 | -4.08 | -3.86 | 62.50 | -10.45 | 50.00 | 6.59 |  | too thin |
| score_92 | 3 | 30 | 13.33 | -4.18 | 2.51 | 75.00 | -10.54 | 50.00 | 13.05 |  | too thin |
| score_setup_70 | 4 | 34 | 17.65 | -8.87 | -16.23 | 33.33 | -13.21 | 42.86 | -3.02 |  | too thin |
| screener_top5 | 4 | 34 | 14.71 | -6.28 | -13.91 | 40.00 | -10.78 | 48.28 | -3.13 |  | too thin |
| time_0945-1030 | 5 | 34 | 73.53 | -2.51 | -0.80 | 68.00 | -9.41 | 44.44 | 8.61 |  | too thin |
| time_1030-1130 | 3 | 34 | 11.76 | -1.90 | 2.60 | 75.00 | -4.35 | 60.00 | 6.95 |  | too thin |
| time_1130-1300 | 1 | 33 | 3.03 | -6.93 | 13.00 | 100.00 | -10.30 | 46.88 | 23.30 |  | too thin |
| time_1300-1500 | 3 | 30 | 16.67 | -0.39 | -3.24 | 60.00 | 4.60 | 80.00 | -7.84 |  | too thin |

## plan13 / profile A / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 28 | 1447 | 19.90 | -6.10 | -5.75 | 60.42 | -5.85 | 61.52 | 0.09 | 0.99 | replay (not scored) |
| control_random | 13 | 140 | 12.14 | -5.58 | -7.73 | 52.94 | -3.51 | 65.04 | -4.21 | 0.14 | replay (not scored) |
| control_random_hiatr | 13 | 140 | 12.14 | -5.87 | -6.19 | 58.82 | -6.11 | 57.72 | -0.08 | 0.98 | replay (not scored) |
| dot_compressing_black | 23 | 140 | 26.43 | -5.46 | -8.28 | 56.76 | -2.46 | 66.99 | -5.82 | 0.32 | replay (not scored) |
| dot_compressing_hot | 26 | 139 | 35.97 | -3.78 | -0.52 | 70.00 | -5.88 | 61.80 | 5.36 | 0.55 | replay (not scored) |
| dot_fire_after_black | 1 | 28 | 3.57 | -7.42 | -29.99 | 0.00 | -6.94 | 55.56 | -23.05 |  | replay (not scored) |
| dot_fire_after_hot | 11 | 140 | 10.00 | -3.71 | -7.44 | 57.14 | -7.13 | 57.14 | -0.30 | 0.37 | replay (not scored) |
| hot_fire_hiatr | 8 | 121 | 7.44 | -4.45 | 8.13 | 88.89 | -5.05 | 62.50 | 13.18 | 0.10 | replay (not scored) |
| mom_run_1 | 26 | 133 | 37.59 | -5.78 | -4.84 | 62.00 | -4.51 | 63.86 | -0.33 | 0.97 | replay (not scored) |
| mom_run_2 | 19 | 139 | 20.86 | -8.10 | 2.56 | 75.86 | -11.11 | 54.55 | 13.67 | 0.00 | replay (not scored) |
| mom_run_3plus | 16 | 140 | 17.14 | -1.02 | -5.80 | 62.50 | -4.23 | 65.52 | -1.57 | 0.37 | replay (not scored) |
| score_70 | 19 | 140 | 25.71 | -2.47 | -1.28 | 69.44 | -7.08 | 59.62 | 5.80 | 0.11 | replay (not scored) |
| score_85 | 18 | 140 | 22.86 | -1.95 | -1.85 | 68.75 | -4.96 | 62.96 | 3.10 | 0.05 | replay (not scored) |
| score_92 | 13 | 101 | 17.82 | -1.03 | 3.76 | 77.78 | -1.07 | 69.88 | 4.82 | 0.10 | replay (not scored) |
| score_setup_70 | 18 | 140 | 23.57 | -2.94 | -2.46 | 66.67 | -7.55 | 58.88 | 5.09 | 0.14 | replay (not scored) |
| screener_top5 | 21 | 140 | 30.00 | 0.80 | -0.86 | 69.05 | -4.94 | 64.29 | 4.08 | 0.75 | replay (not scored) |
| time_0945-1030 | 21 | 140 | 41.43 | -2.90 | -4.85 | 58.62 | 1.31 | 75.61 | -6.16 | 0.25 | replay (not scored) |
| time_1030-1130 | 8 | 140 | 7.86 | -4.71 | -14.86 | 36.36 | -3.46 | 67.44 | -11.40 | 0.34 | replay (not scored) |
| time_1130-1300 | 15 | 140 | 16.43 | -9.15 | -9.00 | 56.52 | -8.99 | 54.70 | -0.01 | 0.27 | replay (not scored) |
| time_1300-1500 | 19 | 139 | 20.14 | -12.85 | -15.57 | 50.00 | -10.97 | 53.15 | -4.60 | 0.90 | replay (not scored) |

## plan13 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 19 | 961 | 19.88 | -6.78 | -4.68 | 61.78 | -7.63 | 55.19 | 2.95 | 0.39 | no gain |
| control_random | 8 | 93 | 13.98 | -5.26 | 9.45 | 92.31 | -8.09 | 55.00 | 17.54 | 0.37 | too thin |
| control_random_hiatr | 7 | 89 | 13.48 | -9.56 | -6.80 | 58.33 | -11.04 | 49.35 | 4.25 |  | too thin |
| dot_compressing_black | 11 | 91 | 20.88 | -5.62 | -1.02 | 68.42 | -9.77 | 48.61 | 8.75 | 0.55 | too thin |
| dot_compressing_hot | 11 | 88 | 29.55 | -10.38 | -9.58 | 50.00 | -5.44 | 58.06 | -4.14 | 0.38 | too thin |
| dot_fire_after_black | 3 | 23 | 13.04 | -8.45 | -1.17 | 66.67 | -9.70 | 55.00 | 8.52 |  | too thin |
| dot_fire_after_hot | 8 | 90 | 11.11 | -5.33 | -8.29 | 50.00 | -5.12 | 58.75 | -3.17 | 0.88 | too thin |
| hot_fire_hiatr | 6 | 81 | 8.64 | -8.10 | -6.87 | 57.14 | -9.99 | 48.65 | 3.12 |  | too thin |
| mom_run_1 | 15 | 87 | 29.89 | -8.56 | -4.02 | 65.38 | -9.11 | 49.18 | 5.08 | 0.90 | too thin |
| mom_run_2 | 9 | 90 | 24.44 | -7.59 | 1.21 | 72.73 | -9.31 | 48.53 | 10.52 | 0.34 | too thin |
| mom_run_3plus | 8 | 92 | 10.87 | -7.32 | -13.40 | 40.00 | -6.98 | 56.10 | -6.42 | 0.36 | too thin |
| score_70 | 10 | 93 | 15.05 | -8.41 | -10.11 | 50.00 | -5.81 | 55.70 | -4.29 | 0.34 | too thin |
| score_85 | 12 | 92 | 18.48 | -9.69 | -4.15 | 64.71 | -6.71 | 54.67 | 2.56 | 0.95 | too thin |
| score_92 | 8 | 78 | 15.38 | -9.05 | -0.94 | 66.67 | -7.97 | 53.03 | 7.03 | 0.44 | too thin |
| score_setup_70 | 11 | 93 | 17.20 | -9.31 | -10.10 | 50.00 | -5.72 | 55.84 | -4.38 | 0.20 | too thin |
| screener_top5 | 11 | 93 | 16.13 | -7.01 | -7.47 | 53.33 | -6.25 | 55.13 | -1.23 | 0.44 | too thin |
| time_0945-1030 | 17 | 92 | 59.78 | -9.40 | -7.07 | 56.36 | -16.68 | 40.54 | 9.61 | 0.13 | no gain |
| time_1030-1130 | 8 | 94 | 11.70 | -4.95 | -3.70 | 63.64 | -4.95 | 60.24 | 1.25 | 0.29 | too thin |
| time_1130-1300 | 6 | 92 | 6.52 | -7.82 | -0.79 | 66.67 | -10.37 | 52.33 | 9.57 |  | too thin |
| time_1300-1500 | 11 | 90 | 17.78 | -2.93 | -9.68 | 56.25 | 0.65 | 74.32 | -10.32 | 0.24 | too thin |

## plan13 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 7 | 342 | 25.44 | -7.19 | -3.46 | 64.37 | -6.28 | 57.65 | 2.83 |  | too thin |
| control_random | 4 | 33 | 15.15 | -3.28 | 13.00 | 100.00 | -2.01 | 64.29 | 15.01 |  | too thin |
| control_random_hiatr | 4 | 32 | 25.00 | -8.06 | -0.17 | 75.00 | -6.98 | 54.17 | 6.80 |  | too thin |
| dot_compressing_black | 5 | 31 | 32.26 | -0.35 | 0.49 | 70.00 | -1.87 | 66.67 | 2.36 |  | too thin |
| dot_compressing_hot | 2 | 30 | 33.33 | -13.33 | -14.16 | 40.00 | -2.62 | 65.00 | -11.55 |  | too thin |
| dot_fire_after_black | 1 | 8 | 12.50 | -8.76 | 13.00 | 100.00 | -6.56 | 71.43 | 19.56 |  | too thin |
| dot_fire_after_hot | 4 | 32 | 18.75 | -5.53 | -8.47 | 50.00 | -3.58 | 61.54 | -4.89 |  | too thin |
| hot_fire_hiatr | 4 | 32 | 12.50 | -3.02 | -9.40 | 50.00 | -1.61 | 67.86 | -7.79 |  | too thin |
| mom_run_1 | 6 | 30 | 36.67 | -17.20 | -11.40 | 54.55 | -13.80 | 36.84 | 2.39 |  | too thin |
| mom_run_2 | 4 | 30 | 40.00 | -9.19 | 2.49 | 75.00 | -10.73 | 44.44 | 13.23 |  | too thin |
| mom_run_3plus | 3 | 32 | 12.50 | -6.77 | -19.12 | 25.00 | -5.74 | 57.14 | -13.38 |  | too thin |
| score_70 | 4 | 33 | 18.18 | -10.20 | -18.83 | 33.33 | -5.01 | 55.56 | -13.82 |  | too thin |
| score_85 | 5 | 33 | 24.24 | -12.85 | -6.79 | 62.50 | -7.43 | 52.00 | 0.64 |  | too thin |
| score_92 | 3 | 29 | 13.79 | -8.04 | -7.60 | 50.00 | -7.00 | 56.00 | -0.60 |  | too thin |
| score_setup_70 | 4 | 33 | 18.18 | -12.72 | -18.83 | 33.33 | -8.13 | 48.15 | -10.70 |  | too thin |
| screener_top5 | 4 | 33 | 15.15 | -7.37 | -12.70 | 40.00 | -5.97 | 53.57 | -6.73 |  | too thin |
| time_0945-1030 | 5 | 34 | 73.53 | -4.94 | -1.18 | 68.00 | -17.08 | 33.33 | 15.90 |  | too thin |
| time_1030-1130 | 3 | 34 | 11.76 | -0.82 | 2.13 | 75.00 | -10.27 | 50.00 | 12.40 |  | too thin |
| time_1130-1300 | 1 | 32 | 3.12 | -11.61 | 13.00 | 100.00 | -11.95 | 51.61 | 24.95 |  | too thin |
| time_1300-1500 | 3 | 30 | 16.67 | -7.21 | -16.67 | 40.00 | 1.13 | 76.00 | -17.80 |  | too thin |

## plan13 / profile B / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 28 | 1447 | 19.90 | -6.39 | -7.26 | 56.94 | -7.02 | 58.33 | -0.24 | 0.88 | replay (not scored) |
| control_random | 13 | 140 | 12.14 | -4.71 | -12.20 | 41.18 | -4.75 | 60.98 | -7.46 | 0.02 | replay (not scored) |
| control_random_hiatr | 13 | 140 | 12.14 | -7.49 | -5.32 | 64.71 | -8.46 | 54.47 | 3.13 | 0.87 | replay (not scored) |
| dot_compressing_black | 23 | 140 | 26.43 | -4.88 | -7.82 | 54.05 | -6.11 | 60.19 | -1.71 | 0.84 | replay (not scored) |
| dot_compressing_hot | 26 | 139 | 35.97 | -6.07 | -3.04 | 66.00 | -8.30 | 56.18 | 5.26 | 0.45 | replay (not scored) |
| dot_fire_after_black | 1 | 28 | 3.57 | -7.19 | -27.67 | 0.00 | -4.70 | 62.96 | -22.96 |  | replay (not scored) |
| dot_fire_after_hot | 11 | 140 | 10.00 | -4.75 | -12.63 | 42.86 | -4.69 | 61.90 | -7.94 | 0.03 | replay (not scored) |
| hot_fire_hiatr | 8 | 121 | 7.44 | -4.39 | 6.80 | 88.89 | -8.17 | 54.46 | 14.97 | 0.19 | replay (not scored) |
| mom_run_1 | 26 | 133 | 37.59 | -5.48 | -7.65 | 56.00 | -6.55 | 59.04 | -1.10 | 0.88 | replay (not scored) |
| mom_run_2 | 19 | 139 | 20.86 | -8.47 | -4.18 | 62.07 | -7.06 | 57.27 | 2.88 | 0.81 | replay (not scored) |
| mom_run_3plus | 16 | 140 | 17.14 | -2.15 | -9.13 | 50.00 | -3.59 | 66.38 | -5.54 | 0.09 | replay (not scored) |
| score_70 | 19 | 140 | 25.71 | -5.05 | -2.35 | 66.67 | -6.54 | 59.62 | 4.19 | 0.07 | replay (not scored) |
| score_85 | 18 | 140 | 22.86 | -3.18 | -5.68 | 59.38 | -2.51 | 67.59 | -3.17 | 0.92 | replay (not scored) |
| score_92 | 13 | 101 | 17.82 | -0.79 | 5.86 | 83.33 | -2.63 | 65.06 | 8.49 | 0.18 | replay (not scored) |
| score_setup_70 | 18 | 140 | 23.57 | -4.87 | -4.43 | 63.64 | -6.62 | 58.88 | 2.19 | 0.18 | replay (not scored) |
| screener_top5 | 21 | 140 | 30.00 | -2.04 | -5.98 | 57.14 | -3.10 | 64.29 | -2.88 | 0.34 | replay (not scored) |
| time_0945-1030 | 21 | 140 | 41.43 | -6.21 | -5.60 | 63.79 | -2.47 | 69.51 | -3.14 | 0.55 | replay (not scored) |
| time_1030-1130 | 8 | 140 | 7.86 | -6.76 | -10.91 | 45.45 | -4.89 | 60.47 | -6.01 | 0.57 | replay (not scored) |
| time_1130-1300 | 15 | 140 | 16.43 | -7.97 | -4.34 | 60.87 | -8.69 | 55.56 | 4.35 | 0.71 | replay (not scored) |
| time_1300-1500 | 19 | 139 | 20.14 | -12.07 | -19.10 | 35.71 | -13.99 | 47.75 | -5.10 | 0.33 | replay (not scored) |

## plan15 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 19 | 968 | 19.83 | -6.46 | -3.48 | 60.94 | -6.09 | 55.41 | 2.61 | 0.17 | no gain |
| control_random | 8 | 95 | 13.68 | -10.54 | 11.28 | 92.31 | -7.90 | 50.00 | 19.18 | 0.06 | too thin |
| control_random_hiatr | 7 | 91 | 13.19 | -8.41 | -9.69 | 50.00 | -7.23 | 51.90 | -2.46 |  | too thin |
| dot_compressing_black | 11 | 91 | 20.88 | -2.62 | -2.38 | 63.16 | -7.15 | 54.17 | 4.77 | 0.87 | too thin |
| dot_compressing_hot | 12 | 90 | 30.00 | -13.32 | -3.35 | 59.26 | -8.41 | 52.38 | 5.05 | 0.41 | too thin |
| dot_fire_after_black | 3 | 23 | 13.04 | -5.23 | -0.25 | 66.67 | -8.44 | 50.00 | 8.19 |  | too thin |
| dot_fire_after_hot | 8 | 92 | 10.87 | -8.17 | -8.92 | 50.00 | -8.69 | 50.00 | -0.23 | 0.77 | too thin |
| hot_fire_hiatr | 6 | 83 | 8.43 | -9.87 | -12.12 | 42.86 | -7.38 | 53.95 | -4.74 |  | too thin |
| mom_run_1 | 15 | 88 | 30.68 | -9.73 | -0.20 | 66.67 | -7.96 | 50.82 | 7.76 | 0.33 | too thin |
| mom_run_2 | 9 | 91 | 24.18 | -10.58 | -1.90 | 63.64 | -9.01 | 47.83 | 7.11 | 0.55 | too thin |
| mom_run_3plus | 8 | 94 | 10.64 | -8.40 | -12.60 | 40.00 | -7.70 | 51.19 | -4.90 | 0.61 | too thin |
| score_70 | 10 | 94 | 14.89 | -12.63 | -14.49 | 35.71 | -9.13 | 50.00 | -5.36 | 0.17 | too thin |
| score_85 | 12 | 93 | 18.28 | -10.67 | -7.08 | 52.94 | -8.67 | 50.00 | 1.59 | 0.62 | too thin |
| score_92 | 8 | 79 | 15.19 | -9.15 | -0.98 | 66.67 | -8.35 | 52.24 | 7.38 | 0.41 | too thin |
| score_setup_70 | 11 | 94 | 17.02 | -13.02 | -10.80 | 43.75 | -9.02 | 48.72 | -1.78 | 0.23 | too thin |
| screener_top5 | 11 | 94 | 15.96 | -9.48 | -6.67 | 53.33 | -8.70 | 50.63 | 2.03 | 0.51 | too thin |
| time_0945-1030 | 17 | 92 | 59.78 | -6.49 | -6.66 | 54.55 | -11.28 | 43.24 | 4.62 | 0.72 | no gain |
| time_1030-1130 | 8 | 94 | 11.70 | -5.47 | 2.43 | 72.73 | -3.11 | 61.45 | 5.54 | 0.16 | too thin |
| time_1130-1300 | 6 | 93 | 6.45 | -6.24 | 7.77 | 83.33 | -6.92 | 55.17 | 14.69 |  | too thin |
| time_1300-1500 | 11 | 90 | 17.78 | -0.09 | -3.80 | 62.50 | 3.80 | 75.68 | -7.60 | 0.30 | too thin |

## plan15 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 7 | 349 | 25.21 | -6.38 | -1.56 | 63.64 | -6.29 | 53.64 | 4.73 |  | too thin |
| control_random | 4 | 35 | 14.29 | -11.64 | 15.00 | 100.00 | -6.49 | 53.33 | 21.49 |  | too thin |
| control_random_hiatr | 4 | 34 | 23.53 | -4.61 | -2.90 | 62.50 | -11.21 | 42.31 | 8.30 |  | too thin |
| dot_compressing_black | 5 | 31 | 32.26 | 0.47 | 0.39 | 70.00 | -2.47 | 61.90 | 2.86 |  | too thin |
| dot_compressing_hot | 3 | 32 | 34.38 | -15.57 | -8.94 | 45.45 | -5.12 | 61.90 | -3.82 |  | too thin |
| dot_fire_after_black | 1 | 8 | 12.50 | -10.22 | 15.00 | 100.00 | -13.10 | 42.86 | 28.10 |  | too thin |
| dot_fire_after_hot | 4 | 34 | 17.65 | -3.64 | -8.36 | 50.00 | -2.12 | 64.29 | -6.24 |  | too thin |
| hot_fire_hiatr | 4 | 34 | 11.76 | -3.76 | -9.57 | 50.00 | -1.93 | 63.33 | -7.64 |  | too thin |
| mom_run_1 | 6 | 31 | 38.71 | -12.25 | -7.36 | 50.00 | -11.45 | 42.11 | 4.09 |  | too thin |
| mom_run_2 | 4 | 31 | 38.71 | -11.07 | 0.42 | 66.67 | -8.90 | 47.37 | 9.32 |  | too thin |
| mom_run_3plus | 3 | 34 | 11.76 | -7.97 | -20.13 | 25.00 | -5.81 | 56.67 | -14.32 |  | too thin |
| score_70 | 4 | 34 | 17.65 | -14.28 | -15.56 | 33.33 | -11.39 | 46.43 | -4.17 |  | too thin |
| score_85 | 5 | 34 | 23.53 | -10.76 | -2.61 | 62.50 | -9.45 | 50.00 | 6.84 |  | too thin |
| score_92 | 3 | 30 | 13.33 | -6.50 | 4.01 | 75.00 | -9.54 | 50.00 | 13.55 |  | too thin |
| score_setup_70 | 4 | 34 | 17.65 | -14.99 | -15.56 | 33.33 | -12.01 | 42.86 | -3.55 |  | too thin |
| screener_top5 | 4 | 34 | 14.71 | -8.89 | -13.11 | 40.00 | -9.49 | 48.28 | -3.62 |  | too thin |
| time_0945-1030 | 5 | 34 | 73.53 | -4.75 | -1.33 | 64.00 | -7.47 | 44.44 | 6.14 |  | too thin |
| time_1030-1130 | 3 | 34 | 11.76 | -2.30 | 4.10 | 75.00 | -3.66 | 56.67 | 7.76 |  | too thin |
| time_1130-1300 | 1 | 33 | 3.03 | -5.84 | 15.00 | 100.00 | -9.36 | 46.88 | 24.36 |  | too thin |
| time_1300-1500 | 3 | 30 | 16.67 | 0.99 | -2.04 | 60.00 | 6.17 | 76.00 | -8.21 |  | too thin |

## plan15 / profile A / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 28 | 1447 | 19.90 | -6.58 | -5.82 | 57.29 | -6.23 | 57.72 | 0.41 | 0.75 | replay (not scored) |
| control_random | 13 | 140 | 12.14 | -5.53 | -9.30 | 47.06 | -4.29 | 60.16 | -5.01 | 0.19 | replay (not scored) |
| control_random_hiatr | 13 | 140 | 12.14 | -6.01 | -5.01 | 58.82 | -7.43 | 53.66 | 2.42 | 0.86 | replay (not scored) |
| dot_compressing_black | 23 | 140 | 26.43 | -5.42 | -5.21 | 56.76 | -3.77 | 59.22 | -1.44 | 0.77 | replay (not scored) |
| dot_compressing_hot | 26 | 139 | 35.97 | -3.98 | -0.73 | 66.00 | -6.01 | 57.30 | 5.27 | 0.62 | replay (not scored) |
| dot_fire_after_black | 1 | 28 | 3.57 | -7.21 | -29.99 | 0.00 | -6.85 | 51.85 | -23.15 |  | replay (not scored) |
| dot_fire_after_hot | 11 | 140 | 10.00 | -4.95 | -8.45 | 50.00 | -6.93 | 55.56 | -1.52 | 0.21 | replay (not scored) |
| hot_fire_hiatr | 8 | 121 | 7.44 | -4.49 | 9.91 | 88.89 | -7.57 | 55.36 | 17.48 | 0.08 | replay (not scored) |
| mom_run_1 | 26 | 133 | 37.59 | -5.94 | -7.28 | 54.00 | -4.82 | 60.24 | -2.46 | 0.85 | replay (not scored) |
| mom_run_2 | 19 | 139 | 20.86 | -8.70 | 4.08 | 75.86 | -9.99 | 52.73 | 14.07 | 0.00 | replay (not scored) |
| mom_run_3plus | 16 | 140 | 17.14 | -1.45 | -7.73 | 54.17 | -3.45 | 62.93 | -4.28 | 0.20 | replay (not scored) |
| score_70 | 19 | 140 | 25.71 | -3.03 | -3.34 | 61.11 | -7.87 | 55.77 | 4.52 | 0.18 | replay (not scored) |
| score_85 | 18 | 140 | 22.86 | -2.26 | -1.84 | 65.62 | -5.44 | 60.19 | 3.60 | 0.04 | replay (not scored) |
| score_92 | 13 | 101 | 17.82 | -0.59 | 2.89 | 72.22 | -2.33 | 65.06 | 5.22 | 0.25 | replay (not scored) |
| score_setup_70 | 18 | 140 | 23.57 | -3.52 | -4.89 | 57.58 | -8.29 | 55.14 | 3.40 | 0.24 | replay (not scored) |
| screener_top5 | 21 | 140 | 30.00 | -0.17 | -2.40 | 61.90 | -5.13 | 61.22 | 2.73 | 0.84 | replay (not scored) |
| time_0945-1030 | 21 | 140 | 41.43 | -3.03 | -4.44 | 56.90 | -0.94 | 70.73 | -3.51 | 0.61 | replay (not scored) |
| time_1030-1130 | 8 | 140 | 7.86 | -4.07 | -14.14 | 27.27 | -3.64 | 64.34 | -10.51 | 0.59 | replay (not scored) |
| time_1130-1300 | 15 | 140 | 16.43 | -10.19 | -5.21 | 60.87 | -8.37 | 53.85 | 3.17 | 0.73 | replay (not scored) |
| time_1300-1500 | 19 | 139 | 20.14 | -13.59 | -20.30 | 42.86 | -10.31 | 50.45 | -9.99 | 0.40 | replay (not scored) |

## plan15 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 19 | 962 | 19.85 | -6.38 | -4.54 | 57.59 | -7.05 | 50.84 | 2.51 | 0.43 | no gain |
| control_random | 8 | 94 | 13.83 | -4.48 | 11.30 | 92.31 | -7.06 | 51.85 | 18.36 | 0.28 | too thin |
| control_random_hiatr | 7 | 89 | 13.48 | -9.55 | -11.50 | 50.00 | -11.78 | 45.45 | 0.28 |  | too thin |
| dot_compressing_black | 11 | 91 | 20.88 | -4.93 | -2.51 | 57.89 | -8.98 | 44.44 | 6.46 | 0.83 | too thin |
| dot_compressing_hot | 11 | 88 | 29.55 | -10.31 | -13.38 | 42.31 | -5.07 | 51.61 | -8.31 | 0.23 | too thin |
| dot_fire_after_black | 3 | 23 | 13.04 | -4.47 | 0.16 | 66.67 | -4.54 | 55.00 | 4.70 |  | too thin |
| dot_fire_after_hot | 8 | 91 | 10.99 | -5.55 | -6.83 | 40.00 | -6.00 | 50.62 | -0.83 | 0.99 | too thin |
| hot_fire_hiatr | 6 | 81 | 8.64 | -8.13 | -1.78 | 57.14 | -10.08 | 47.30 | 8.30 |  | too thin |
| mom_run_1 | 15 | 87 | 29.89 | -9.35 | -10.32 | 50.00 | -8.64 | 42.62 | -1.68 | 0.44 | too thin |
| mom_run_2 | 9 | 91 | 24.18 | -8.26 | 1.14 | 63.64 | -8.86 | 43.48 | 10.00 | 0.55 | too thin |
| mom_run_3plus | 8 | 92 | 10.87 | -8.34 | -10.37 | 40.00 | -7.57 | 48.78 | -2.80 | 0.41 | too thin |
| score_70 | 10 | 93 | 15.05 | -7.93 | -15.65 | 35.71 | -6.68 | 49.37 | -8.97 | 0.31 | too thin |
| score_85 | 12 | 92 | 18.48 | -9.63 | -9.55 | 52.94 | -8.15 | 45.33 | -1.41 | 0.91 | too thin |
| score_92 | 8 | 78 | 15.38 | -9.31 | -3.23 | 58.33 | -6.77 | 51.52 | 3.54 | 0.68 | too thin |
| score_setup_70 | 11 | 93 | 17.20 | -8.78 | -14.83 | 37.50 | -6.51 | 48.05 | -8.31 | 0.22 | too thin |
| screener_top5 | 11 | 93 | 16.13 | -6.24 | -7.82 | 46.67 | -5.42 | 50.00 | -2.39 | 0.45 | too thin |
| time_0945-1030 | 17 | 92 | 59.78 | -9.78 | -6.40 | 56.36 | -16.40 | 35.14 | 10.00 | 0.13 | no gain |
| time_1030-1130 | 8 | 94 | 11.70 | -6.18 | -1.18 | 63.64 | -5.87 | 55.42 | 4.69 | 0.10 | too thin |
| time_1130-1300 | 6 | 92 | 6.52 | -7.27 | -7.87 | 50.00 | -8.46 | 53.49 | 0.59 |  | too thin |
| time_1300-1500 | 11 | 90 | 17.78 | -0.32 | -2.14 | 62.50 | 2.75 | 68.92 | -4.89 | 0.41 | too thin |

## plan15 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 7 | 343 | 25.36 | -7.10 | -3.61 | 62.07 | -6.15 | 53.52 | 2.54 |  | too thin |
| control_random | 4 | 34 | 14.71 | -2.77 | 15.00 | 100.00 | -2.91 | 58.62 | 17.91 |  | too thin |
| control_random_hiatr | 4 | 32 | 25.00 | -7.61 | -7.48 | 62.50 | -5.89 | 54.17 | -1.59 |  | too thin |
| dot_compressing_black | 5 | 31 | 32.26 | 0.32 | 0.10 | 70.00 | -1.01 | 61.90 | 1.10 |  | too thin |
| dot_compressing_hot | 2 | 30 | 33.33 | -13.40 | -21.50 | 30.00 | -4.27 | 55.00 | -17.24 |  | too thin |
| dot_fire_after_black | 1 | 8 | 12.50 | -7.51 | 15.00 | 100.00 | -5.13 | 71.43 | 20.13 |  | too thin |
| dot_fire_after_hot | 4 | 33 | 18.18 | -5.31 | -5.47 | 50.00 | -5.39 | 55.56 | -0.09 |  | too thin |
| hot_fire_hiatr | 4 | 32 | 12.50 | -2.17 | -8.40 | 50.00 | -3.05 | 64.29 | -5.35 |  | too thin |
| mom_run_1 | 6 | 30 | 36.67 | -19.39 | -22.24 | 36.36 | -15.81 | 26.32 | -6.43 |  | too thin |
| mom_run_2 | 4 | 31 | 38.71 | -10.38 | 1.53 | 66.67 | -10.64 | 42.11 | 12.17 |  | too thin |
| mom_run_3plus | 3 | 32 | 12.50 | -7.47 | -15.63 | 25.00 | -6.01 | 53.57 | -9.62 |  | too thin |
| score_70 | 4 | 33 | 18.18 | -9.80 | -27.91 | 16.67 | -6.52 | 51.85 | -21.40 |  | too thin |
| score_85 | 5 | 33 | 24.24 | -12.18 | -14.34 | 50.00 | -9.30 | 48.00 | -5.04 |  | too thin |
| score_92 | 3 | 29 | 13.79 | -8.20 | -6.60 | 50.00 | -6.32 | 56.00 | -0.28 |  | too thin |
| score_setup_70 | 4 | 33 | 18.18 | -11.80 | -27.91 | 16.67 | -8.75 | 44.44 | -19.16 |  | too thin |
| screener_top5 | 4 | 33 | 15.15 | -6.46 | -9.51 | 40.00 | -6.53 | 46.43 | -2.97 |  | too thin |
| time_0945-1030 | 5 | 34 | 73.53 | -3.64 | 0.99 | 72.00 | -13.32 | 33.33 | 14.31 |  | too thin |
| time_1030-1130 | 3 | 34 | 11.76 | -3.75 | 3.63 | 75.00 | -11.52 | 46.67 | 15.15 |  | too thin |
| time_1130-1300 | 1 | 32 | 3.12 | -12.30 | 15.00 | 100.00 | -12.47 | 48.39 | 27.47 |  | too thin |
| time_1300-1500 | 3 | 30 | 16.67 | -4.34 | -11.63 | 40.00 | 6.50 | 72.00 | -18.13 |  | too thin |

## plan15 / profile B / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 28 | 1447 | 19.90 | -6.30 | -6.60 | 50.69 | -6.62 | 52.80 | 0.03 | 0.99 | replay (not scored) |
| control_random | 13 | 140 | 12.14 | -4.32 | -10.93 | 35.29 | -4.01 | 55.28 | -6.92 | 0.02 | replay (not scored) |
| control_random_hiatr | 13 | 140 | 12.14 | -6.26 | -5.76 | 58.82 | -7.48 | 54.47 | 1.72 | 0.78 | replay (not scored) |
| dot_compressing_black | 23 | 140 | 26.43 | -5.42 | -6.84 | 51.35 | -6.55 | 52.43 | -0.29 | 0.93 | replay (not scored) |
| dot_compressing_hot | 26 | 139 | 35.97 | -6.75 | -2.97 | 58.00 | -8.97 | 47.19 | 6.01 | 0.54 | replay (not scored) |
| dot_fire_after_black | 1 | 28 | 3.57 | -7.27 | -14.20 | 0.00 | -6.32 | 55.56 | -7.88 |  | replay (not scored) |
| dot_fire_after_hot | 11 | 140 | 10.00 | -4.85 | -4.97 | 42.86 | -4.49 | 53.97 | -0.48 | 0.21 | replay (not scored) |
| hot_fire_hiatr | 8 | 121 | 7.44 | -4.44 | 4.36 | 77.78 | -6.66 | 54.46 | 11.03 | 0.39 | replay (not scored) |
| mom_run_1 | 26 | 133 | 37.59 | -6.57 | -7.35 | 48.00 | -6.17 | 53.01 | -1.18 | 0.74 | replay (not scored) |
| mom_run_2 | 19 | 139 | 20.86 | -7.73 | -2.98 | 48.28 | -7.22 | 50.91 | 4.24 | 0.14 | replay (not scored) |
| mom_run_3plus | 16 | 140 | 17.14 | -1.92 | -5.90 | 50.00 | -3.55 | 57.76 | -2.35 | 0.30 | replay (not scored) |
| score_70 | 19 | 140 | 25.71 | -4.70 | -1.81 | 58.33 | -5.69 | 53.85 | 3.87 | 0.17 | replay (not scored) |
| score_85 | 18 | 140 | 22.86 | -3.77 | -4.98 | 53.12 | -3.15 | 59.26 | -1.83 | 0.70 | replay (not scored) |
| score_92 | 13 | 101 | 17.82 | -0.11 | 4.32 | 77.78 | -2.36 | 61.45 | 6.68 | 0.33 | replay (not scored) |
| score_setup_70 | 18 | 140 | 23.57 | -5.11 | -2.46 | 57.58 | -5.97 | 53.27 | 3.51 | 0.29 | replay (not scored) |
| screener_top5 | 21 | 140 | 30.00 | -1.68 | -3.23 | 57.14 | -4.17 | 55.10 | 0.95 | 0.93 | replay (not scored) |
| time_0945-1030 | 21 | 140 | 41.43 | -5.61 | -5.23 | 56.90 | -3.49 | 63.41 | -1.74 | 0.60 | replay (not scored) |
| time_1030-1130 | 8 | 140 | 7.86 | -6.83 | -13.19 | 27.27 | -4.71 | 55.81 | -8.48 | 0.89 | replay (not scored) |
| time_1130-1300 | 15 | 140 | 16.43 | -8.13 | -3.96 | 56.52 | -9.09 | 47.86 | 5.13 | 0.75 | replay (not scored) |
| time_1300-1500 | 19 | 139 | 20.14 | -11.84 | -15.08 | 39.29 | -11.65 | 43.24 | -3.43 | 0.55 | replay (not scored) |

The LITE rule (ribbon + momentum only, no squeeze condition) is in data/confirm5_summary.csv (level = lite).
