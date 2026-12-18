# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 19 | 990 | 20.00 | -5.81 | -3.91 | 63.13 | -5.89 | 59.09 | 1.98 | 0.33 | no gain |
| control_random | 8 | 95 | 13.68 | -9.52 | 9.43 | 92.31 | -7.09 | 54.88 | 16.52 | 0.10 | too thin |
| control_random_hiatr | 7 | 92 | 13.04 | -6.70 | -10.69 | 50.00 | -6.42 | 56.25 | -4.26 |  | too thin |
| dot_compressing_black | 11 | 93 | 20.43 | -2.01 | -1.83 | 68.42 | -5.24 | 60.81 | 3.40 | 0.85 | too thin |
| dot_compressing_hot | 12 | 93 | 30.11 | -12.05 | -4.40 | 57.14 | -7.85 | 56.92 | 3.45 | 0.72 | too thin |
| dot_fire_after_black | 3 | 23 | 13.04 | -4.45 | -1.58 | 66.67 | -7.27 | 55.00 | 5.69 |  | too thin |
| dot_fire_after_hot | 8 | 93 | 10.75 | -5.82 | -9.92 | 50.00 | -8.27 | 53.01 | -1.65 | 0.72 | too thin |
| hot_fire_hiatr | 6 | 83 | 8.43 | -7.36 | -12.98 | 42.86 | -6.88 | 56.58 | -6.10 |  | too thin |
| mom_run_1 | 16 | 92 | 32.61 | -8.31 | -2.94 | 63.33 | -6.58 | 56.45 | 3.64 | 1.00 | no gain |
| mom_run_2 | 10 | 95 | 25.26 | -8.99 | -1.20 | 70.83 | -7.91 | 53.52 | 6.71 | 0.63 | too thin |
| mom_run_3plus | 8 | 95 | 10.53 | -7.75 | -13.40 | 40.00 | -8.46 | 52.94 | -4.93 | 0.56 | too thin |
| score_70 | 10 | 95 | 14.74 | -9.37 | -15.20 | 35.71 | -9.10 | 51.85 | -6.10 | 0.07 | too thin |
| score_85 | 12 | 94 | 18.09 | -7.15 | -8.14 | 52.94 | -8.96 | 51.95 | 0.82 | 0.43 | too thin |
| score_92 | 8 | 80 | 15.00 | -7.98 | -2.31 | 66.67 | -7.71 | 55.88 | 5.40 | 0.80 | too thin |
| score_setup_70 | 11 | 95 | 16.84 | -9.69 | -11.68 | 43.75 | -8.80 | 51.90 | -2.87 | 0.06 | too thin |
| screener_top5 | 11 | 95 | 15.79 | -8.11 | -7.73 | 53.33 | -8.98 | 52.50 | 1.24 | 0.30 | too thin |
| time_0945-1030 | 18 | 93 | 59.14 | -6.32 | -6.16 | 58.18 | -12.91 | 42.11 | 6.75 | 0.30 | no gain |
| time_1030-1130 | 8 | 95 | 11.58 | -6.27 | 0.98 | 72.73 | -3.97 | 63.10 | 4.95 | 0.16 | too thin |
| time_1130-1300 | 6 | 95 | 6.32 | -5.63 | 6.10 | 83.33 | -7.43 | 57.30 | 13.53 |  | too thin |
| time_1300-1500 | 12 | 95 | 17.89 | -1.38 | -3.98 | 64.71 | 2.64 | 79.49 | -6.63 | 0.34 | too thin |

## plan13 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 7 | 371 | 25.34 | -4.91 | -2.87 | 64.89 | -6.62 | 56.32 | 3.74 |  | too thin |
| control_random | 4 | 35 | 14.29 | -9.34 | 13.00 | 100.00 | -6.19 | 56.67 | 19.19 |  | too thin |
| control_random_hiatr | 4 | 35 | 22.86 | 0.20 | -4.15 | 62.50 | -9.57 | 48.15 | 5.42 |  | too thin |
| dot_compressing_black | 5 | 33 | 30.30 | 2.46 | 0.30 | 70.00 | -0.46 | 69.57 | 0.76 |  | too thin |
| dot_compressing_hot | 3 | 35 | 34.29 | -11.40 | -7.95 | 50.00 | -4.68 | 65.22 | -3.27 |  | too thin |
| dot_fire_after_black | 1 | 8 | 12.50 | -11.22 | 13.00 | 100.00 | -13.96 | 42.86 | 26.96 |  | too thin |
| dot_fire_after_hot | 4 | 35 | 17.14 | -2.98 | -9.36 | 50.00 | -4.09 | 62.07 | -5.27 |  | too thin |
| hot_fire_hiatr | 4 | 34 | 11.76 | -1.37 | -10.57 | 50.00 | -3.20 | 63.33 | -7.37 |  | too thin |
| mom_run_1 | 7 | 35 | 42.86 | -9.08 | -9.27 | 53.33 | -11.03 | 45.00 | 1.76 |  | too thin |
| mom_run_2 | 5 | 35 | 40.00 | -8.43 | -4.59 | 64.29 | -7.67 | 52.38 | 3.08 |  | too thin |
| mom_run_3plus | 3 | 35 | 11.43 | -7.42 | -20.63 | 25.00 | -7.91 | 54.84 | -12.72 |  | too thin |
| score_70 | 4 | 35 | 17.14 | -8.49 | -16.23 | 33.33 | -12.85 | 44.83 | -3.38 |  | too thin |
| score_85 | 5 | 35 | 22.86 | -4.74 | -3.86 | 62.50 | -11.08 | 48.15 | 7.22 |  | too thin |
| score_92 | 3 | 31 | 12.90 | -3.63 | 2.51 | 75.00 | -9.67 | 51.85 | 12.17 |  | too thin |
| score_setup_70 | 4 | 35 | 17.14 | -9.39 | -16.23 | 33.33 | -13.70 | 41.38 | -2.52 |  | too thin |
| screener_top5 | 4 | 35 | 14.29 | -6.88 | -13.91 | 40.00 | -11.34 | 46.67 | -2.57 |  | too thin |
| time_0945-1030 | 6 | 35 | 71.43 | -3.27 | -0.80 | 68.00 | -11.64 | 40.00 | 10.83 |  | too thin |
| time_1030-1130 | 3 | 35 | 11.43 | -2.73 | 2.60 | 75.00 | -5.11 | 58.06 | 7.70 |  | too thin |
| time_1130-1300 | 1 | 35 | 2.86 | -5.79 | 13.00 | 100.00 | -8.93 | 50.00 | 21.93 |  | too thin |
| time_1300-1500 | 4 | 35 | 17.14 | -1.23 | -0.53 | 66.67 | 2.84 | 79.31 | -3.37 |  | too thin |

## plan13 / profile A / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 28 | 1438 | 19.89 | -6.19 | -5.89 | 60.14 | -5.93 | 61.37 | 0.04 | 0.99 | replay (not scored) |
| control_random | 13 | 139 | 12.23 | -5.71 | -7.73 | 52.94 | -3.65 | 64.75 | -4.08 | 0.14 | replay (not scored) |
| control_random_hiatr | 13 | 138 | 12.32 | -6.14 | -6.19 | 58.82 | -6.43 | 57.02 | 0.24 | 0.98 | replay (not scored) |
| dot_compressing_black | 23 | 139 | 25.90 | -5.59 | -8.87 | 55.56 | -2.46 | 66.99 | -6.41 | 0.30 | replay (not scored) |
| dot_compressing_hot | 25 | 138 | 35.51 | -3.90 | -0.79 | 69.39 | -5.88 | 61.80 | 5.09 | 0.54 | replay (not scored) |
| dot_fire_after_black | 1 | 28 | 3.57 | -7.42 | -29.99 | 0.00 | -6.94 | 55.56 | -23.05 |  | replay (not scored) |
| dot_fire_after_hot | 11 | 139 | 10.07 | -3.83 | -7.44 | 57.14 | -7.29 | 56.80 | -0.14 | 0.51 | replay (not scored) |
| hot_fire_hiatr | 8 | 119 | 7.56 | -4.75 | 8.13 | 88.89 | -5.38 | 61.82 | 13.51 | 0.10 | replay (not scored) |
| mom_run_1 | 26 | 132 | 37.12 | -5.92 | -5.21 | 61.22 | -4.51 | 63.86 | -0.70 | 1.00 | replay (not scored) |
| mom_run_2 | 19 | 137 | 21.17 | -8.40 | 2.56 | 75.86 | -11.56 | 53.70 | 14.12 | 0.00 | replay (not scored) |
| mom_run_3plus | 16 | 140 | 17.14 | -1.02 | -5.80 | 62.50 | -4.23 | 65.52 | -1.57 | 0.37 | replay (not scored) |
| score_70 | 18 | 138 | 25.36 | -2.69 | -1.68 | 68.57 | -7.27 | 59.22 | 5.59 | 0.16 | replay (not scored) |
| score_85 | 17 | 138 | 22.46 | -2.17 | -2.33 | 67.74 | -5.12 | 62.62 | 2.79 | 0.09 | replay (not scored) |
| score_92 | 13 | 99 | 17.17 | -1.31 | 3.21 | 76.47 | -1.24 | 69.51 | 4.45 | 0.17 | replay (not scored) |
| score_setup_70 | 17 | 138 | 23.19 | -3.17 | -2.94 | 65.62 | -7.74 | 58.49 | 4.80 | 0.21 | replay (not scored) |
| screener_top5 | 21 | 138 | 29.71 | 0.62 | -1.19 | 68.29 | -5.12 | 63.92 | 3.93 | 0.75 | replay (not scored) |
| time_0945-1030 | 21 | 139 | 41.73 | -3.01 | -4.85 | 58.62 | 1.16 | 75.31 | -6.01 | 0.25 | replay (not scored) |
| time_1030-1130 | 8 | 139 | 7.91 | -4.84 | -14.86 | 36.36 | -3.59 | 67.19 | -11.28 | 0.34 | replay (not scored) |
| time_1130-1300 | 15 | 139 | 16.55 | -9.01 | -9.00 | 56.52 | -8.83 | 55.17 | -0.17 | 0.27 | replay (not scored) |
| time_1300-1500 | 19 | 139 | 20.14 | -12.85 | -15.57 | 50.00 | -10.97 | 53.15 | -4.60 | 0.90 | replay (not scored) |

## plan13 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 19 | 987 | 20.06 | -6.77 | -4.59 | 62.12 | -7.60 | 55.26 | 3.00 | 0.39 | no gain |
| control_random | 8 | 95 | 13.68 | -5.54 | 9.45 | 92.31 | -8.70 | 53.66 | 18.15 | 0.31 | too thin |
| control_random_hiatr | 7 | 92 | 13.04 | -9.32 | -6.80 | 58.33 | -10.66 | 50.00 | 3.86 |  | too thin |
| dot_compressing_black | 11 | 93 | 20.43 | -5.22 | -1.02 | 68.42 | -9.15 | 50.00 | 8.14 | 0.55 | too thin |
| dot_compressing_hot | 12 | 93 | 30.11 | -10.42 | -7.96 | 53.57 | -5.35 | 58.46 | -2.61 | 0.52 | too thin |
| dot_fire_after_black | 3 | 23 | 13.04 | -8.45 | -1.17 | 66.67 | -9.70 | 55.00 | 8.52 |  | too thin |
| dot_fire_after_hot | 8 | 93 | 10.75 | -5.57 | -8.29 | 50.00 | -5.51 | 57.83 | -2.78 | 0.89 | too thin |
| hot_fire_hiatr | 6 | 83 | 8.43 | -8.10 | -6.87 | 57.14 | -9.93 | 48.68 | 3.06 |  | too thin |
| mom_run_1 | 16 | 92 | 32.61 | -8.17 | -3.51 | 66.67 | -8.75 | 50.00 | 5.24 | 0.78 | no gain |
| mom_run_2 | 10 | 95 | 25.26 | -7.26 | -0.05 | 70.83 | -9.00 | 49.30 | 8.95 | 0.62 | too thin |
| mom_run_3plus | 8 | 95 | 10.53 | -7.54 | -13.40 | 40.00 | -7.25 | 55.29 | -6.16 | 0.36 | too thin |
| score_70 | 10 | 95 | 14.74 | -8.61 | -10.11 | 50.00 | -5.86 | 55.56 | -4.24 | 0.34 | too thin |
| score_85 | 12 | 94 | 18.09 | -9.88 | -4.15 | 64.71 | -6.74 | 54.55 | 2.59 | 0.95 | too thin |
| score_92 | 8 | 80 | 15.00 | -8.77 | -0.94 | 66.67 | -7.35 | 54.41 | 6.41 | 0.44 | too thin |
| score_setup_70 | 11 | 95 | 16.84 | -9.51 | -10.10 | 50.00 | -5.77 | 55.70 | -4.33 | 0.20 | too thin |
| screener_top5 | 11 | 95 | 15.79 | -7.23 | -7.47 | 53.33 | -6.29 | 55.00 | -1.19 | 0.44 | too thin |
| time_0945-1030 | 18 | 93 | 59.14 | -9.61 | -7.07 | 56.36 | -17.00 | 39.47 | 9.92 | 0.07 | no gain |
| time_1030-1130 | 8 | 95 | 11.58 | -5.20 | -3.70 | 63.64 | -5.23 | 59.52 | 1.53 | 0.29 | too thin |
| time_1130-1300 | 6 | 94 | 6.38 | -7.38 | -0.79 | 66.67 | -9.84 | 53.41 | 9.04 |  | too thin |
| time_1300-1500 | 12 | 93 | 18.28 | -3.02 | -8.34 | 58.82 | 0.22 | 73.68 | -8.56 | 0.45 | too thin |

## plan13 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 7 | 368 | 25.54 | -7.14 | -3.37 | 64.89 | -6.28 | 57.66 | 2.91 |  | too thin |
| control_random | 4 | 35 | 14.29 | -4.10 | 13.00 | 100.00 | -4.08 | 60.00 | 17.08 |  | too thin |
| control_random_hiatr | 4 | 35 | 22.86 | -7.46 | -0.17 | 75.00 | -6.28 | 55.56 | 6.10 |  | too thin |
| dot_compressing_black | 5 | 33 | 30.30 | 0.46 | 0.49 | 70.00 | -0.58 | 69.57 | 1.07 |  | too thin |
| dot_compressing_hot | 3 | 35 | 34.29 | -13.10 | -9.64 | 50.00 | -2.74 | 65.22 | -6.90 |  | too thin |
| dot_fire_after_black | 1 | 8 | 12.50 | -8.76 | 13.00 | 100.00 | -6.56 | 71.43 | 19.56 |  | too thin |
| dot_fire_after_hot | 4 | 35 | 17.14 | -6.17 | -8.47 | 50.00 | -4.85 | 58.62 | -3.61 |  | too thin |
| hot_fire_hiatr | 4 | 34 | 11.76 | -3.02 | -9.40 | 50.00 | -2.00 | 66.67 | -7.40 |  | too thin |
| mom_run_1 | 7 | 35 | 42.86 | -15.16 | -8.41 | 60.00 | -12.46 | 40.00 | 4.04 |  | too thin |
| mom_run_2 | 5 | 35 | 40.00 | -8.12 | 0.15 | 71.43 | -9.49 | 47.62 | 9.64 |  | too thin |
| mom_run_3plus | 3 | 35 | 11.43 | -7.36 | -19.12 | 25.00 | -6.59 | 54.84 | -12.53 |  | too thin |
| score_70 | 4 | 35 | 17.14 | -10.70 | -18.83 | 33.33 | -5.20 | 55.17 | -13.63 |  | too thin |
| score_85 | 5 | 35 | 22.86 | -13.27 | -6.79 | 62.50 | -7.45 | 51.85 | 0.66 |  | too thin |
| score_92 | 3 | 31 | 12.90 | -7.36 | -7.60 | 50.00 | -5.52 | 59.26 | -2.08 |  | too thin |
| score_setup_70 | 4 | 35 | 17.14 | -13.15 | -18.83 | 33.33 | -8.10 | 48.28 | -10.73 |  | too thin |
| screener_top5 | 4 | 35 | 14.29 | -7.95 | -12.70 | 40.00 | -6.09 | 53.33 | -6.61 |  | too thin |
| time_0945-1030 | 6 | 35 | 71.43 | -5.63 | -1.18 | 68.00 | -18.23 | 30.00 | 17.04 |  | too thin |
| time_1030-1130 | 3 | 35 | 11.43 | -1.62 | 2.13 | 75.00 | -10.85 | 48.39 | 12.98 |  | too thin |
| time_1130-1300 | 1 | 34 | 2.94 | -10.17 | 13.00 | 100.00 | -10.44 | 54.55 | 23.44 |  | too thin |
| time_1300-1500 | 4 | 33 | 18.18 | -7.06 | -11.72 | 50.00 | -0.11 | 74.07 | -11.61 |  | too thin |

## plan13 / profile B / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 28 | 1438 | 19.89 | -6.48 | -7.40 | 56.64 | -7.05 | 58.25 | -0.35 | 0.84 | replay (not scored) |
| control_random | 13 | 139 | 12.23 | -4.83 | -12.20 | 41.18 | -4.89 | 60.66 | -7.31 | 0.02 | replay (not scored) |
| control_random_hiatr | 13 | 138 | 12.32 | -7.79 | -5.32 | 64.71 | -8.81 | 53.72 | 3.49 | 0.87 | replay (not scored) |
| dot_compressing_black | 23 | 139 | 25.90 | -5.01 | -8.40 | 52.78 | -6.11 | 60.19 | -2.29 | 0.78 | replay (not scored) |
| dot_compressing_hot | 25 | 138 | 35.51 | -6.20 | -3.37 | 65.31 | -8.30 | 56.18 | 4.93 | 0.49 | replay (not scored) |
| dot_fire_after_black | 1 | 28 | 3.57 | -7.19 | -27.67 | 0.00 | -4.70 | 62.96 | -22.96 |  | replay (not scored) |
| dot_fire_after_hot | 11 | 139 | 10.07 | -4.88 | -12.63 | 42.86 | -4.83 | 61.60 | -7.80 | 0.05 | replay (not scored) |
| hot_fire_hiatr | 8 | 119 | 7.56 | -4.68 | 6.80 | 88.89 | -8.07 | 54.55 | 14.87 | 0.19 | replay (not scored) |
| mom_run_1 | 26 | 132 | 37.12 | -5.62 | -8.07 | 55.10 | -6.55 | 59.04 | -1.52 | 0.86 | replay (not scored) |
| mom_run_2 | 19 | 137 | 21.17 | -8.78 | -4.18 | 62.07 | -7.43 | 56.48 | 3.26 | 0.81 | replay (not scored) |
| mom_run_3plus | 16 | 140 | 17.14 | -2.15 | -9.13 | 50.00 | -3.59 | 66.38 | -5.54 | 0.09 | replay (not scored) |
| score_70 | 18 | 138 | 25.36 | -5.31 | -2.79 | 65.71 | -6.73 | 59.22 | 3.94 | 0.13 | replay (not scored) |
| score_85 | 17 | 138 | 22.46 | -3.41 | -6.28 | 58.06 | -2.66 | 67.29 | -3.63 | 0.74 | replay (not scored) |
| score_92 | 13 | 99 | 17.17 | -1.07 | 5.44 | 82.35 | -2.82 | 64.63 | 8.26 | 0.16 | replay (not scored) |
| score_setup_70 | 17 | 138 | 23.19 | -5.13 | -4.97 | 62.50 | -6.80 | 58.49 | 1.83 | 0.32 | replay (not scored) |
| screener_top5 | 21 | 138 | 29.71 | -2.26 | -6.44 | 56.10 | -3.26 | 63.92 | -3.17 | 0.28 | replay (not scored) |
| time_0945-1030 | 21 | 139 | 41.73 | -6.34 | -5.60 | 63.79 | -2.66 | 69.14 | -2.95 | 0.55 | replay (not scored) |
| time_1030-1130 | 8 | 139 | 7.91 | -6.90 | -10.91 | 45.45 | -5.03 | 60.16 | -5.87 | 0.57 | replay (not scored) |
| time_1130-1300 | 15 | 139 | 16.55 | -7.76 | -4.34 | 60.87 | -8.45 | 56.03 | 4.10 | 0.71 | replay (not scored) |
| time_1300-1500 | 19 | 139 | 20.14 | -12.07 | -19.10 | 35.71 | -13.99 | 47.75 | -5.10 | 0.33 | replay (not scored) |

## plan15 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 19 | 990 | 20.00 | -6.54 | -3.74 | 61.11 | -5.97 | 55.68 | 2.24 | 0.28 | no gain |
| control_random | 8 | 95 | 13.68 | -10.74 | 11.28 | 92.31 | -7.90 | 50.00 | 19.18 | 0.06 | too thin |
| control_random_hiatr | 7 | 92 | 13.04 | -8.41 | -9.69 | 50.00 | -6.95 | 52.50 | -2.73 |  | too thin |
| dot_compressing_black | 11 | 93 | 20.43 | -2.43 | -2.38 | 63.16 | -6.55 | 55.41 | 4.17 | 0.87 | too thin |
| dot_compressing_hot | 12 | 93 | 30.11 | -13.24 | -2.70 | 60.71 | -7.69 | 53.85 | 4.99 | 0.41 | too thin |
| dot_fire_after_black | 3 | 23 | 13.04 | -5.23 | -0.25 | 66.67 | -8.44 | 50.00 | 8.19 |  | too thin |
| dot_fire_after_hot | 8 | 93 | 10.75 | -8.37 | -8.92 | 50.00 | -8.92 | 49.40 | -0.00 | 0.77 | too thin |
| hot_fire_hiatr | 6 | 83 | 8.43 | -9.87 | -12.12 | 42.86 | -7.38 | 53.95 | -4.74 |  | too thin |
| mom_run_1 | 16 | 92 | 32.61 | -9.50 | -1.33 | 66.67 | -7.59 | 51.61 | 6.25 | 0.49 | no gain |
| mom_run_2 | 10 | 95 | 25.26 | -10.58 | -3.88 | 62.50 | -8.33 | 49.30 | 4.45 | 0.93 | too thin |
| mom_run_3plus | 8 | 95 | 10.53 | -8.60 | -12.60 | 40.00 | -7.93 | 50.59 | -4.67 | 0.61 | too thin |
| score_70 | 10 | 95 | 14.74 | -12.79 | -14.49 | 35.71 | -9.35 | 49.38 | -5.13 | 0.17 | too thin |
| score_85 | 12 | 94 | 18.09 | -10.85 | -7.08 | 52.94 | -8.91 | 49.35 | 1.83 | 0.62 | too thin |
| score_92 | 8 | 80 | 15.00 | -8.85 | -0.98 | 66.67 | -8.01 | 52.94 | 7.03 | 0.41 | too thin |
| score_setup_70 | 11 | 95 | 16.84 | -13.17 | -10.80 | 43.75 | -9.26 | 48.10 | -1.54 | 0.23 | too thin |
| screener_top5 | 11 | 95 | 15.79 | -9.67 | -6.67 | 53.33 | -8.93 | 50.00 | 2.27 | 0.51 | too thin |
| time_0945-1030 | 18 | 93 | 59.14 | -6.73 | -6.66 | 54.55 | -11.81 | 42.11 | 5.15 | 0.46 | no gain |
| time_1030-1130 | 8 | 95 | 11.58 | -5.74 | 2.43 | 72.73 | -3.40 | 60.71 | 5.83 | 0.16 | too thin |
| time_1130-1300 | 6 | 95 | 6.32 | -5.79 | 7.77 | 83.33 | -6.43 | 56.18 | 14.20 |  | too thin |
| time_1300-1500 | 12 | 95 | 17.89 | -0.53 | -2.69 | 64.71 | 2.92 | 74.36 | -5.61 | 0.56 | too thin |

## plan15 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 7 | 371 | 25.34 | -6.59 | -2.22 | 63.83 | -5.94 | 54.51 | 3.73 |  | too thin |
| control_random | 4 | 35 | 14.29 | -12.14 | 15.00 | 100.00 | -6.49 | 53.33 | 21.49 |  | too thin |
| control_random_hiatr | 4 | 35 | 22.86 | -4.61 | -2.90 | 62.50 | -10.24 | 44.44 | 7.33 |  | too thin |
| dot_compressing_black | 5 | 33 | 30.30 | 0.91 | 0.39 | 70.00 | -0.95 | 65.22 | 1.34 |  | too thin |
| dot_compressing_hot | 3 | 35 | 34.29 | -15.16 | -6.95 | 50.00 | -3.37 | 65.22 | -3.57 |  | too thin |
| dot_fire_after_black | 1 | 8 | 12.50 | -10.22 | 15.00 | 100.00 | -13.10 | 42.86 | 28.10 |  | too thin |
| dot_fire_after_hot | 4 | 35 | 17.14 | -4.32 | -8.36 | 50.00 | -3.00 | 62.07 | -5.36 |  | too thin |
| hot_fire_hiatr | 4 | 34 | 11.76 | -3.76 | -9.57 | 50.00 | -1.93 | 63.33 | -7.64 |  | too thin |
| mom_run_1 | 7 | 35 | 42.86 | -11.35 | -8.20 | 53.33 | -10.13 | 45.00 | 1.93 |  | too thin |
| mom_run_2 | 5 | 35 | 40.00 | -11.03 | -3.31 | 64.29 | -6.62 | 52.38 | 3.31 |  | too thin |
| mom_run_3plus | 3 | 35 | 11.43 | -8.52 | -20.13 | 25.00 | -6.51 | 54.84 | -13.62 |  | too thin |
| score_70 | 4 | 35 | 17.14 | -14.65 | -15.56 | 33.33 | -11.95 | 44.83 | -3.61 |  | too thin |
| score_85 | 5 | 35 | 22.86 | -11.23 | -2.61 | 62.50 | -10.12 | 48.15 | 7.51 |  | too thin |
| score_92 | 3 | 31 | 12.90 | -5.80 | 4.01 | 75.00 | -8.63 | 51.85 | 12.64 |  | too thin |
| score_setup_70 | 4 | 35 | 17.14 | -15.34 | -15.56 | 33.33 | -12.55 | 41.38 | -3.01 |  | too thin |
| screener_top5 | 4 | 35 | 14.29 | -9.41 | -13.11 | 40.00 | -10.09 | 46.67 | -3.02 |  | too thin |
| time_0945-1030 | 6 | 35 | 71.43 | -5.45 | -1.33 | 64.00 | -9.89 | 40.00 | 8.56 |  | too thin |
| time_1030-1130 | 3 | 35 | 11.43 | -3.12 | 4.10 | 75.00 | -4.44 | 54.84 | 8.54 |  | too thin |
| time_1130-1300 | 1 | 35 | 2.86 | -4.65 | 15.00 | 100.00 | -7.93 | 50.00 | 22.93 |  | too thin |
| time_1300-1500 | 4 | 35 | 17.14 | -0.35 | 0.80 | 66.67 | 3.47 | 72.41 | -2.67 |  | too thin |

## plan15 / profile A / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 28 | 1438 | 19.89 | -6.69 | -5.97 | 56.99 | -6.32 | 57.55 | 0.35 | 0.77 | replay (not scored) |
| control_random | 13 | 139 | 12.23 | -5.68 | -9.30 | 47.06 | -4.45 | 59.84 | -4.85 | 0.19 | replay (not scored) |
| control_random_hiatr | 13 | 138 | 12.32 | -6.32 | -5.01 | 58.82 | -7.80 | 52.89 | 2.79 | 0.86 | replay (not scored) |
| dot_compressing_black | 23 | 139 | 25.90 | -5.57 | -5.77 | 55.56 | -3.77 | 59.22 | -2.00 | 0.74 | replay (not scored) |
| dot_compressing_hot | 25 | 138 | 35.51 | -4.11 | -1.05 | 65.31 | -6.01 | 57.30 | 4.95 | 0.61 | replay (not scored) |
| dot_fire_after_black | 1 | 28 | 3.57 | -7.21 | -29.99 | 0.00 | -6.85 | 51.85 | -23.15 |  | replay (not scored) |
| dot_fire_after_hot | 11 | 139 | 10.07 | -5.09 | -8.45 | 50.00 | -7.11 | 55.20 | -1.35 | 0.34 | replay (not scored) |
| hot_fire_hiatr | 8 | 119 | 7.56 | -4.81 | 9.91 | 88.89 | -7.98 | 54.55 | 17.89 | 0.08 | replay (not scored) |
| mom_run_1 | 26 | 132 | 37.12 | -6.10 | -7.73 | 53.06 | -4.82 | 60.24 | -2.91 | 0.81 | replay (not scored) |
| mom_run_2 | 19 | 137 | 21.17 | -9.05 | 4.08 | 75.86 | -10.45 | 51.85 | 14.53 | 0.00 | replay (not scored) |
| mom_run_3plus | 16 | 140 | 17.14 | -1.45 | -7.73 | 54.17 | -3.45 | 62.93 | -4.28 | 0.20 | replay (not scored) |
| score_70 | 18 | 138 | 25.36 | -3.30 | -3.87 | 60.00 | -8.09 | 55.34 | 4.22 | 0.24 | replay (not scored) |
| score_85 | 17 | 138 | 22.46 | -2.52 | -2.38 | 64.52 | -5.63 | 59.81 | 3.25 | 0.07 | replay (not scored) |
| score_92 | 13 | 99 | 17.17 | -0.90 | 2.18 | 70.59 | -2.54 | 64.63 | 4.72 | 0.36 | replay (not scored) |
| score_setup_70 | 17 | 138 | 23.19 | -3.79 | -5.51 | 56.25 | -8.51 | 54.72 | 3.00 | 0.31 | replay (not scored) |
| screener_top5 | 21 | 138 | 29.71 | -0.39 | -2.82 | 60.98 | -5.33 | 60.82 | 2.51 | 0.84 | replay (not scored) |
| time_0945-1030 | 21 | 139 | 41.73 | -3.16 | -4.44 | 56.90 | -1.13 | 70.37 | -3.31 | 0.61 | replay (not scored) |
| time_1030-1130 | 8 | 139 | 7.91 | -4.21 | -14.14 | 27.27 | -3.78 | 64.06 | -10.36 | 0.59 | replay (not scored) |
| time_1130-1300 | 15 | 139 | 16.55 | -10.06 | -5.21 | 60.87 | -8.21 | 54.31 | 3.00 | 0.73 | replay (not scored) |
| time_1300-1500 | 19 | 139 | 20.14 | -13.59 | -20.30 | 42.86 | -10.31 | 50.45 | -9.99 | 0.40 | replay (not scored) |

## plan15 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 19 | 990 | 20.00 | -6.30 | -4.41 | 58.08 | -6.95 | 51.01 | 2.55 | 0.43 | no gain |
| control_random | 8 | 95 | 13.68 | -4.60 | 11.30 | 92.31 | -7.19 | 51.22 | 18.49 | 0.25 | too thin |
| control_random_hiatr | 7 | 92 | 13.04 | -9.21 | -11.50 | 50.00 | -11.44 | 46.25 | -0.06 |  | too thin |
| dot_compressing_black | 11 | 93 | 20.43 | -4.50 | -2.51 | 57.89 | -8.33 | 45.95 | 5.82 | 0.83 | too thin |
| dot_compressing_hot | 12 | 93 | 30.11 | -10.08 | -11.35 | 46.43 | -4.98 | 52.31 | -6.37 | 0.34 | too thin |
| dot_fire_after_black | 3 | 23 | 13.04 | -4.47 | 0.16 | 66.67 | -4.54 | 55.00 | 4.70 |  | too thin |
| dot_fire_after_hot | 8 | 93 | 10.75 | -5.79 | -6.83 | 40.00 | -6.14 | 50.60 | -0.69 | 0.99 | too thin |
| hot_fire_hiatr | 6 | 83 | 8.43 | -8.07 | -1.78 | 57.14 | -10.12 | 47.37 | 8.34 |  | too thin |
| mom_run_1 | 16 | 92 | 32.61 | -8.65 | -8.77 | 53.33 | -8.30 | 43.55 | -0.47 | 0.38 | no gain |
| mom_run_2 | 10 | 95 | 25.26 | -7.84 | -0.03 | 62.50 | -8.19 | 45.07 | 8.16 | 0.85 | too thin |
| mom_run_3plus | 8 | 95 | 10.53 | -8.49 | -10.37 | 40.00 | -7.92 | 48.24 | -2.45 | 0.41 | too thin |
| score_70 | 10 | 95 | 14.74 | -8.13 | -15.65 | 35.71 | -6.81 | 49.38 | -8.84 | 0.31 | too thin |
| score_85 | 12 | 94 | 18.09 | -9.82 | -9.55 | 52.94 | -8.24 | 45.45 | -1.31 | 0.91 | too thin |
| score_92 | 8 | 80 | 15.00 | -9.01 | -3.23 | 58.33 | -6.28 | 52.94 | 3.05 | 0.68 | too thin |
| score_setup_70 | 11 | 95 | 16.84 | -8.98 | -14.83 | 37.50 | -6.65 | 48.10 | -8.18 | 0.22 | too thin |
| screener_top5 | 11 | 95 | 15.79 | -6.47 | -7.82 | 46.67 | -5.59 | 50.00 | -2.23 | 0.45 | too thin |
| time_0945-1030 | 18 | 93 | 59.14 | -9.99 | -6.40 | 56.36 | -16.72 | 34.21 | 10.32 | 0.07 | no gain |
| time_1030-1130 | 8 | 95 | 11.58 | -6.42 | -1.18 | 63.64 | -6.14 | 54.76 | 4.96 | 0.10 | too thin |
| time_1130-1300 | 6 | 95 | 6.32 | -6.84 | -7.87 | 50.00 | -7.98 | 53.93 | 0.11 |  | too thin |
| time_1300-1500 | 12 | 95 | 17.89 | -0.44 | -1.13 | 64.71 | 2.28 | 67.95 | -3.41 | 0.61 | too thin |

## plan15 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 7 | 371 | 25.34 | -6.85 | -3.40 | 62.77 | -5.93 | 53.79 | 2.53 |  | too thin |
| control_random | 4 | 35 | 14.29 | -3.14 | 15.00 | 100.00 | -3.41 | 56.67 | 18.41 |  | too thin |
| control_random_hiatr | 4 | 35 | 22.86 | -6.83 | -7.48 | 62.50 | -5.55 | 55.56 | -1.94 |  | too thin |
| dot_compressing_black | 5 | 33 | 30.30 | 1.21 | 0.10 | 70.00 | 0.39 | 65.22 | -0.29 |  | too thin |
| dot_compressing_hot | 3 | 35 | 34.29 | -12.35 | -15.42 | 41.67 | -4.12 | 56.52 | -11.31 |  | too thin |
| dot_fire_after_black | 1 | 8 | 12.50 | -7.51 | 15.00 | 100.00 | -5.13 | 71.43 | 20.13 |  | too thin |
| dot_fire_after_hot | 4 | 35 | 17.14 | -5.95 | -5.47 | 50.00 | -5.83 | 55.17 | 0.36 |  | too thin |
| hot_fire_hiatr | 4 | 34 | 11.76 | -2.19 | -8.40 | 50.00 | -3.62 | 63.33 | -4.78 |  | too thin |
| mom_run_1 | 7 | 35 | 42.86 | -16.12 | -15.96 | 46.67 | -14.40 | 30.00 | -1.56 |  | too thin |
| mom_run_2 | 5 | 35 | 40.00 | -9.00 | -0.54 | 64.29 | -8.20 | 47.62 | 7.66 |  | too thin |
| mom_run_3plus | 3 | 35 | 11.43 | -7.92 | -15.63 | 25.00 | -7.10 | 51.61 | -8.53 |  | too thin |
| score_70 | 4 | 35 | 17.14 | -10.31 | -27.91 | 16.67 | -6.89 | 51.72 | -21.03 |  | too thin |
| score_85 | 5 | 35 | 22.86 | -12.63 | -14.34 | 50.00 | -9.49 | 48.15 | -4.85 |  | too thin |
| score_92 | 3 | 31 | 12.90 | -7.45 | -6.60 | 50.00 | -5.12 | 59.26 | -1.48 |  | too thin |
| score_setup_70 | 4 | 35 | 17.14 | -12.25 | -27.91 | 16.67 | -8.97 | 44.83 | -18.95 |  | too thin |
| screener_top5 | 4 | 35 | 14.29 | -7.07 | -9.51 | 40.00 | -6.89 | 46.67 | -2.62 |  | too thin |
| time_0945-1030 | 6 | 35 | 71.43 | -4.38 | 0.99 | 72.00 | -14.84 | 30.00 | 15.83 |  | too thin |
| time_1030-1130 | 3 | 35 | 11.43 | -4.55 | 3.63 | 75.00 | -12.06 | 45.16 | 15.69 |  | too thin |
| time_1130-1300 | 1 | 35 | 2.86 | -10.71 | 15.00 | 100.00 | -10.85 | 50.00 | 25.85 |  | too thin |
| time_1300-1500 | 4 | 35 | 17.14 | -4.07 | -7.19 | 50.00 | 4.72 | 68.97 | -11.91 |  | too thin |

## plan15 / profile B / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 28 | 1438 | 19.89 | -6.35 | -6.59 | 50.70 | -6.64 | 52.78 | 0.05 | 0.99 | replay (not scored) |
| control_random | 13 | 139 | 12.23 | -4.46 | -10.93 | 35.29 | -4.17 | 54.92 | -6.76 | 0.02 | replay (not scored) |
| control_random_hiatr | 13 | 138 | 12.32 | -6.57 | -5.76 | 58.82 | -7.85 | 53.72 | 2.09 | 0.78 | replay (not scored) |
| dot_compressing_black | 23 | 139 | 25.90 | -5.57 | -6.20 | 52.78 | -6.55 | 52.43 | 0.35 | 0.98 | replay (not scored) |
| dot_compressing_hot | 25 | 138 | 35.51 | -6.91 | -3.33 | 57.14 | -8.97 | 47.19 | 5.64 | 0.63 | replay (not scored) |
| dot_fire_after_black | 1 | 28 | 3.57 | -7.27 | -14.20 | 0.00 | -6.32 | 55.56 | -7.88 |  | replay (not scored) |
| dot_fire_after_hot | 11 | 139 | 10.07 | -5.00 | -4.97 | 42.86 | -4.64 | 53.60 | -0.33 | 0.28 | replay (not scored) |
| hot_fire_hiatr | 8 | 119 | 7.56 | -4.33 | 4.36 | 77.78 | -6.56 | 54.55 | 10.92 | 0.39 | replay (not scored) |
| mom_run_1 | 26 | 132 | 37.12 | -6.73 | -7.80 | 46.94 | -6.17 | 53.01 | -1.63 | 0.71 | replay (not scored) |
| mom_run_2 | 19 | 137 | 21.17 | -7.87 | -2.98 | 48.28 | -7.41 | 50.93 | 4.43 | 0.13 | replay (not scored) |
| mom_run_3plus | 16 | 140 | 17.14 | -1.92 | -5.90 | 50.00 | -3.55 | 57.76 | -2.35 | 0.30 | replay (not scored) |
| score_70 | 18 | 138 | 25.36 | -4.99 | -2.30 | 57.14 | -5.89 | 53.40 | 3.59 | 0.25 | replay (not scored) |
| score_85 | 17 | 138 | 22.46 | -4.05 | -5.62 | 51.61 | -3.32 | 58.88 | -2.30 | 0.92 | replay (not scored) |
| score_92 | 13 | 99 | 17.17 | -0.41 | 3.69 | 76.47 | -2.57 | 60.98 | 6.26 | 0.29 | replay (not scored) |
| score_setup_70 | 17 | 138 | 23.19 | -5.40 | -3.01 | 56.25 | -6.16 | 52.83 | 3.16 | 0.42 | replay (not scored) |
| screener_top5 | 21 | 138 | 29.71 | -1.92 | -3.67 | 56.10 | -4.37 | 54.64 | 0.70 | 0.97 | replay (not scored) |
| time_0945-1030 | 21 | 139 | 41.73 | -5.76 | -5.23 | 56.90 | -3.72 | 62.96 | -1.51 | 0.60 | replay (not scored) |
| time_1030-1130 | 8 | 139 | 7.91 | -6.98 | -13.19 | 27.27 | -4.86 | 55.47 | -8.33 | 0.89 | replay (not scored) |
| time_1130-1300 | 15 | 139 | 16.55 | -7.93 | -3.96 | 56.52 | -8.85 | 48.28 | 4.89 | 0.75 | replay (not scored) |
| time_1300-1500 | 19 | 139 | 20.14 | -11.84 | -15.08 | 39.29 | -11.65 | 43.24 | -3.43 | 0.55 | replay (not scored) |

The LITE rule (ribbon + momentum only, no squeeze condition) is in data/confirm5_summary.csv (level = lite).
