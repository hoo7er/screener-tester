# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 17 | 879 | 20.14 | -6.17 | -3.99 | 62.15 | -6.13 | 58.55 | 2.13 | 0.29 | no gain |
| control_random | 7 | 85 | 14.12 | -9.36 | 9.13 | 91.67 | -9.01 | 50.68 | 18.14 |  | too thin |
| control_random_hiatr | 7 | 82 | 14.63 | -9.11 | -10.69 | 50.00 | -8.03 | 52.86 | -2.65 |  | too thin |
| dot_compressing_black | 10 | 85 | 21.18 | -2.46 | -2.66 | 66.67 | -5.88 | 59.70 | 3.22 | 0.96 | too thin |
| dot_compressing_hot | 11 | 83 | 31.33 | -12.57 | -5.74 | 53.85 | -10.00 | 52.63 | 4.26 | 0.72 | too thin |
| dot_fire_after_black | 3 | 21 | 14.29 | -1.57 | -1.58 | 66.67 | -6.67 | 55.56 | 5.09 |  | too thin |
| dot_fire_after_hot | 7 | 81 | 11.11 | -5.36 | -6.65 | 55.56 | -7.47 | 54.17 | 0.81 |  | too thin |
| hot_fire_hiatr | 5 | 72 | 8.33 | -8.75 | -8.59 | 50.00 | -7.13 | 56.06 | -1.46 |  | too thin |
| mom_run_1 | 14 | 82 | 30.49 | -8.44 | -1.32 | 64.00 | -6.82 | 56.14 | 5.50 | 0.56 | too thin |
| mom_run_2 | 9 | 83 | 25.30 | -10.85 | 0.55 | 71.43 | -8.88 | 51.61 | 9.42 | 0.37 | too thin |
| mom_run_3plus | 7 | 84 | 10.71 | -6.70 | -10.52 | 44.44 | -6.86 | 56.00 | -3.66 |  | too thin |
| score_70 | 9 | 84 | 15.48 | -9.29 | -13.35 | 38.46 | -7.48 | 54.93 | -5.87 | 0.07 | too thin |
| score_85 | 11 | 83 | 19.28 | -7.89 | -6.19 | 56.25 | -7.99 | 53.73 | 1.80 | 0.45 | too thin |
| score_92 | 8 | 69 | 17.39 | -9.12 | -2.31 | 66.67 | -6.64 | 57.89 | 4.33 | 0.95 | too thin |
| score_setup_70 | 10 | 84 | 17.86 | -9.64 | -9.83 | 46.67 | -7.09 | 55.07 | -2.74 | 0.07 | too thin |
| screener_top5 | 10 | 84 | 16.67 | -7.88 | -5.48 | 57.14 | -7.32 | 55.71 | 1.84 | 0.31 | too thin |
| time_0945-1030 | 16 | 82 | 56.10 | -7.89 | -8.00 | 54.35 | -13.10 | 41.67 | 5.11 | 0.35 | no gain |
| time_1030-1130 | 8 | 83 | 13.25 | -6.44 | 0.98 | 72.73 | -4.42 | 62.50 | 5.40 | 0.16 | too thin |
| time_1130-1300 | 6 | 85 | 7.06 | -5.51 | 6.10 | 83.33 | -7.15 | 58.23 | 13.26 |  | too thin |
| time_1300-1500 | 11 | 84 | 19.05 | -1.75 | -5.05 | 62.50 | 2.78 | 79.41 | -7.83 | 0.20 | too thin |

## plan13 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 5 | 260 | 28.08 | -5.76 | -2.79 | 63.01 | -7.86 | 52.94 | 5.08 |  | too thin |
| control_random | 3 | 25 | 16.00 | -8.74 | 13.00 | 100.00 | -12.47 | 42.86 | 25.47 |  | too thin |
| control_random_hiatr | 4 | 25 | 32.00 | -4.91 | -4.15 | 62.50 | -18.04 | 29.41 | 13.89 |  | too thin |
| dot_compressing_black | 4 | 25 | 36.00 | 2.37 | -1.12 | 66.67 | -1.06 | 68.75 | -0.06 |  | too thin |
| dot_compressing_hot | 2 | 25 | 40.00 | -12.87 | -12.14 | 40.00 | -11.14 | 53.33 | -1.00 |  | too thin |
| dot_fire_after_black | 1 | 6 | 16.67 | -3.77 | 13.00 | 100.00 | -14.48 | 40.00 | 27.48 |  | too thin |
| dot_fire_after_hot | 3 | 23 | 21.74 | -0.33 | -3.37 | 60.00 | 1.67 | 72.22 | -5.04 |  | too thin |
| hot_fire_hiatr | 3 | 23 | 13.04 | -3.12 | -0.99 | 66.67 | -2.20 | 65.00 | 1.21 |  | too thin |
| mom_run_1 | 5 | 25 | 40.00 | -9.81 | -8.37 | 50.00 | -13.41 | 40.00 | 5.03 |  | too thin |
| mom_run_2 | 4 | 23 | 47.83 | -14.72 | -2.17 | 63.64 | -12.45 | 41.67 | 10.28 |  | too thin |
| mom_run_3plus | 2 | 24 | 12.50 | -3.59 | -14.41 | 33.33 | -1.93 | 66.67 | -12.48 |  | too thin |
| score_70 | 3 | 24 | 20.83 | -7.85 | -11.61 | 40.00 | -8.76 | 52.63 | -2.85 |  | too thin |
| score_85 | 4 | 24 | 29.17 | -6.26 | 1.20 | 71.43 | -8.50 | 52.94 | 9.70 |  | too thin |
| score_92 | 3 | 20 | 20.00 | -5.67 | 2.51 | 75.00 | -7.20 | 56.25 | 9.70 |  | too thin |
| score_setup_70 | 3 | 24 | 20.83 | -9.11 | -11.61 | 40.00 | -10.06 | 47.37 | -1.55 |  | too thin |
| screener_top5 | 3 | 24 | 16.67 | -5.59 | -7.56 | 50.00 | -6.70 | 55.00 | -0.86 |  | too thin |
| time_0945-1030 | 4 | 24 | 66.67 | -7.24 | -3.08 | 62.50 | -12.21 | 37.50 | 9.12 |  | too thin |
| time_1030-1130 | 3 | 23 | 17.39 | -1.72 | 2.60 | 75.00 | -7.54 | 52.63 | 10.14 |  | too thin |
| time_1130-1300 | 1 | 25 | 4.00 | -5.47 | 13.00 | 100.00 | -8.64 | 50.00 | 21.64 |  | too thin |
| time_1300-1500 | 3 | 24 | 20.83 | -2.45 | -3.24 | 60.00 | 3.43 | 78.95 | -6.67 |  | too thin |

## plan13 / profile A / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 30 | 1541 | 20.57 | -6.16 | -5.55 | 60.88 | -5.85 | 61.27 | 0.30 | 0.98 | replay (not scored) |
| control_random | 15 | 148 | 12.84 | -6.16 | -8.83 | 52.63 | -3.83 | 64.34 | -5.00 | 0.07 | replay (not scored) |
| control_random_hiatr | 14 | 149 | 12.08 | -5.61 | -5.12 | 61.11 | -6.22 | 57.25 | 1.10 | 0.70 | replay (not scored) |
| dot_compressing_black | 24 | 149 | 26.17 | -6.12 | -7.19 | 58.97 | -2.72 | 66.36 | -4.47 | 0.32 | replay (not scored) |
| dot_compressing_hot | 28 | 149 | 36.91 | -3.22 | -0.05 | 70.91 | -5.32 | 62.77 | 5.27 | 0.56 | replay (not scored) |
| dot_fire_after_black | 1 | 29 | 3.45 | -8.41 | -29.99 | 0.00 | -7.72 | 53.57 | -22.28 |  | replay (not scored) |
| dot_fire_after_hot | 12 | 149 | 10.07 | -4.49 | -8.82 | 53.33 | -7.49 | 55.97 | -1.34 | 0.22 | replay (not scored) |
| hot_fire_hiatr | 9 | 130 | 7.69 | -4.25 | 2.52 | 80.00 | -5.25 | 61.67 | 7.77 | 0.48 | replay (not scored) |
| mom_run_1 | 28 | 143 | 38.46 | -6.10 | -3.98 | 63.64 | -4.98 | 62.50 | 1.00 | 0.73 | replay (not scored) |
| mom_run_2 | 21 | 149 | 22.15 | -7.94 | 2.52 | 75.76 | -10.94 | 54.31 | 13.46 | 0.00 | replay (not scored) |
| mom_run_3plus | 17 | 150 | 16.67 | -1.76 | -6.70 | 60.00 | -4.61 | 64.00 | -2.08 | 0.24 | replay (not scored) |
| score_70 | 21 | 150 | 26.00 | -2.87 | -1.25 | 69.23 | -7.34 | 58.56 | 6.09 | 0.10 | replay (not scored) |
| score_85 | 20 | 150 | 23.33 | -2.39 | -1.77 | 68.57 | -5.34 | 61.74 | 3.57 | 0.06 | replay (not scored) |
| score_92 | 14 | 108 | 17.59 | -1.74 | 4.24 | 78.95 | -1.66 | 68.54 | 5.90 | 0.10 | replay (not scored) |
| score_setup_70 | 20 | 150 | 24.00 | -3.31 | -2.33 | 66.67 | -7.77 | 57.89 | 5.44 | 0.13 | replay (not scored) |
| screener_top5 | 22 | 150 | 28.67 | -0.12 | -1.50 | 67.44 | -5.40 | 62.62 | 3.89 | 0.99 | replay (not scored) |
| time_0945-1030 | 23 | 148 | 41.89 | -3.24 | -5.21 | 58.06 | 0.78 | 74.42 | -5.98 | 0.21 | replay (not scored) |
| time_1030-1130 | 9 | 149 | 8.05 | -5.41 | -12.54 | 41.67 | -4.16 | 65.69 | -8.39 | 0.51 | replay (not scored) |
| time_1130-1300 | 16 | 150 | 16.00 | -8.85 | -9.80 | 54.17 | -8.15 | 56.35 | -1.65 | 0.19 | replay (not scored) |
| time_1300-1500 | 21 | 148 | 22.30 | -11.91 | -14.11 | 51.52 | -10.13 | 54.78 | -3.98 | 0.75 | replay (not scored) |

## plan13 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 17 | 867 | 19.84 | -6.54 | -4.38 | 61.63 | -7.95 | 54.53 | 3.57 | 0.18 | no gain |
| control_random | 7 | 85 | 14.12 | -6.23 | 9.16 | 91.67 | -10.11 | 50.68 | 19.27 |  | too thin |
| control_random_hiatr | 7 | 80 | 12.50 | -9.91 | -4.51 | 60.00 | -12.81 | 45.71 | 8.31 |  | too thin |
| dot_compressing_black | 10 | 84 | 20.24 | -5.31 | -0.21 | 70.59 | -10.06 | 47.76 | 9.85 | 0.37 | too thin |
| dot_compressing_hot | 11 | 82 | 30.49 | -9.29 | -7.98 | 52.00 | -6.27 | 56.14 | -1.71 | 0.53 | too thin |
| dot_fire_after_black | 3 | 20 | 15.00 | -8.56 | -1.17 | 66.67 | -11.18 | 52.94 | 10.00 |  | too thin |
| dot_fire_after_hot | 7 | 80 | 11.25 | -5.50 | -5.38 | 55.56 | -5.60 | 57.75 | 0.22 |  | too thin |
| hot_fire_hiatr | 5 | 72 | 8.33 | -10.37 | -2.27 | 66.67 | -12.14 | 43.94 | 9.86 |  | too thin |
| mom_run_1 | 14 | 79 | 30.38 | -6.10 | 0.54 | 70.83 | -8.23 | 50.91 | 8.78 | 0.46 | too thin |
| mom_run_2 | 9 | 83 | 25.30 | -6.21 | 0.65 | 71.43 | -8.57 | 50.00 | 9.22 | 0.40 | too thin |
| mom_run_3plus | 7 | 83 | 10.84 | -7.29 | -11.06 | 44.44 | -6.70 | 56.76 | -4.37 |  | too thin |
| score_70 | 9 | 83 | 14.46 | -7.21 | -4.80 | 58.33 | -5.49 | 56.34 | 0.69 | 0.69 | too thin |
| score_85 | 11 | 82 | 18.29 | -8.22 | 1.44 | 73.33 | -7.16 | 53.73 | 8.60 | 0.75 | too thin |
| score_92 | 8 | 69 | 17.39 | -9.62 | -0.94 | 66.67 | -8.19 | 52.63 | 7.25 | 0.65 | too thin |
| score_setup_70 | 10 | 83 | 16.87 | -8.26 | -5.55 | 57.14 | -5.37 | 56.52 | -0.18 | 0.43 | too thin |
| screener_top5 | 10 | 83 | 16.87 | -6.56 | -5.55 | 57.14 | -5.66 | 56.52 | 0.11 | 0.34 | too thin |
| time_0945-1030 | 16 | 81 | 55.56 | -11.42 | -9.67 | 51.11 | -16.31 | 41.67 | 6.63 | 0.18 | no gain |
| time_1030-1130 | 8 | 82 | 13.41 | -5.75 | -3.70 | 63.64 | -4.63 | 60.56 | 0.94 | 0.29 | too thin |
| time_1130-1300 | 5 | 82 | 6.10 | -7.18 | -3.55 | 60.00 | -9.90 | 53.25 | 6.35 |  | too thin |
| time_1300-1500 | 11 | 83 | 19.28 | -2.42 | -9.68 | 56.25 | -0.01 | 73.13 | -9.67 | 0.24 | too thin |

## plan13 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 5 | 248 | 27.42 | -6.48 | -2.36 | 64.71 | -6.96 | 56.11 | 4.60 |  | too thin |
| control_random | 3 | 25 | 16.00 | -5.88 | 13.00 | 100.00 | -7.01 | 52.38 | 20.01 |  | too thin |
| control_random_hiatr | 4 | 23 | 26.09 | -8.49 | 5.85 | 83.33 | -12.59 | 41.18 | 18.43 |  | too thin |
| dot_compressing_black | 4 | 24 | 33.33 | 1.99 | 2.57 | 75.00 | -0.61 | 68.75 | 3.18 |  | too thin |
| dot_compressing_hot | 2 | 24 | 37.50 | -10.41 | -10.24 | 44.44 | -4.86 | 60.00 | -5.38 |  | too thin |
| dot_fire_after_black | 1 | 5 | 20.00 | -9.60 | 13.00 | 100.00 | -10.48 | 75.00 | 23.48 |  | too thin |
| dot_fire_after_hot | 3 | 22 | 22.73 | -6.28 | -3.27 | 60.00 | -4.75 | 58.82 | 1.47 |  | too thin |
| hot_fire_hiatr | 3 | 23 | 13.04 | -7.55 | -1.06 | 66.67 | -5.34 | 60.00 | 4.28 |  | too thin |
| mom_run_1 | 5 | 22 | 40.91 | -12.09 | -0.87 | 66.67 | -12.27 | 38.46 | 11.40 |  | too thin |
| mom_run_2 | 4 | 23 | 47.83 | -4.64 | 1.54 | 72.73 | -7.60 | 50.00 | 9.14 |  | too thin |
| mom_run_3plus | 2 | 23 | 13.04 | -6.38 | -14.02 | 33.33 | -4.21 | 60.00 | -9.80 |  | too thin |
| score_70 | 3 | 23 | 17.39 | -6.67 | -7.26 | 50.00 | -3.45 | 57.89 | -3.81 |  | too thin |
| score_85 | 4 | 23 | 26.09 | -9.25 | 6.30 | 83.33 | -9.53 | 47.06 | 15.84 |  | too thin |
| score_92 | 3 | 20 | 20.00 | -9.49 | -7.60 | 50.00 | -7.22 | 56.25 | -0.38 |  | too thin |
| score_setup_70 | 3 | 23 | 17.39 | -10.76 | -7.26 | 50.00 | -7.88 | 47.37 | 0.62 |  | too thin |
| screener_top5 | 3 | 23 | 17.39 | -5.88 | -7.26 | 50.00 | -3.68 | 57.89 | -3.58 |  | too thin |
| time_0945-1030 | 4 | 23 | 65.22 | -9.92 | -5.06 | 60.00 | -15.44 | 37.50 | 10.38 |  | too thin |
| time_1030-1130 | 3 | 22 | 18.18 | -1.73 | 2.13 | 75.00 | -12.58 | 44.44 | 14.71 |  | too thin |
| time_1130-1300 | 0 | 22 | 0.00 | -10.96 |  |  | -10.96 | 54.55 |  |  | too thin |
| time_1300-1500 | 3 | 23 | 21.74 | -7.32 | -16.67 | 40.00 | -1.11 | 72.22 | -15.56 |  | too thin |

## plan13 / profile B / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 30 | 1541 | 20.57 | -6.54 | -7.30 | 56.78 | -7.13 | 58.01 | -0.17 | 0.84 | replay (not scored) |
| control_random | 15 | 148 | 12.84 | -4.97 | -12.15 | 42.11 | -5.64 | 59.69 | -6.51 | 0.03 | replay (not scored) |
| control_random_hiatr | 14 | 149 | 12.08 | -7.22 | -4.31 | 66.67 | -8.20 | 54.96 | 3.90 | 0.91 | replay (not scored) |
| dot_compressing_black | 24 | 149 | 26.17 | -6.25 | -7.85 | 53.85 | -7.56 | 57.27 | -0.30 | 0.84 | replay (not scored) |
| dot_compressing_hot | 28 | 149 | 36.91 | -5.34 | -2.36 | 67.27 | -7.60 | 57.45 | 5.24 | 0.46 | replay (not scored) |
| dot_fire_after_black | 1 | 29 | 3.45 | -8.05 | -27.67 | 0.00 | -5.72 | 60.71 | -21.95 |  | replay (not scored) |
| dot_fire_after_hot | 12 | 149 | 10.07 | -6.19 | -14.27 | 40.00 | -5.30 | 60.45 | -8.97 | 0.02 | replay (not scored) |
| hot_fire_hiatr | 9 | 130 | 7.69 | -4.67 | 3.03 | 80.00 | -7.94 | 55.00 | 10.97 | 0.35 | replay (not scored) |
| mom_run_1 | 28 | 143 | 38.46 | -5.99 | -8.31 | 54.55 | -6.38 | 59.09 | -1.93 | 0.70 | replay (not scored) |
| mom_run_2 | 21 | 149 | 22.15 | -8.54 | -3.36 | 63.64 | -7.55 | 56.03 | 4.19 | 0.51 | replay (not scored) |
| mom_run_3plus | 17 | 150 | 16.67 | -3.44 | -10.25 | 48.00 | -3.99 | 64.80 | -6.26 | 0.05 | replay (not scored) |
| score_70 | 21 | 150 | 26.00 | -5.66 | -2.27 | 66.67 | -6.56 | 59.46 | 4.28 | 0.07 | replay (not scored) |
| score_85 | 20 | 150 | 23.33 | -3.91 | -5.31 | 60.00 | -2.77 | 66.96 | -2.54 | 0.83 | replay (not scored) |
| score_92 | 14 | 108 | 17.59 | -1.44 | 6.23 | 84.21 | -3.28 | 64.04 | 9.52 | 0.14 | replay (not scored) |
| score_setup_70 | 20 | 150 | 24.00 | -5.49 | -4.17 | 63.89 | -6.63 | 58.77 | 2.46 | 0.17 | replay (not scored) |
| screener_top5 | 22 | 150 | 28.67 | -3.14 | -6.53 | 55.81 | -3.43 | 63.55 | -3.10 | 0.22 | replay (not scored) |
| time_0945-1030 | 23 | 148 | 41.89 | -5.57 | -6.03 | 62.90 | -2.28 | 69.77 | -3.75 | 0.37 | replay (not scored) |
| time_1030-1130 | 9 | 149 | 8.05 | -7.29 | -8.91 | 50.00 | -5.60 | 59.12 | -3.32 | 0.34 | replay (not scored) |
| time_1130-1300 | 16 | 150 | 16.00 | -7.72 | -5.55 | 58.33 | -7.83 | 57.14 | 2.28 | 0.45 | replay (not scored) |
| time_1300-1500 | 21 | 148 | 22.30 | -11.45 | -16.83 | 39.39 | -13.79 | 47.83 | -3.04 | 0.40 | replay (not scored) |

## plan15 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 17 | 878 | 20.16 | -6.68 | -3.97 | 59.89 | -6.37 | 54.78 | 2.40 | 0.26 | no gain |
| control_random | 7 | 85 | 14.12 | -10.84 | 10.97 | 91.67 | -10.14 | 45.21 | 21.10 |  | too thin |
| control_random_hiatr | 7 | 82 | 14.63 | -9.48 | -9.69 | 50.00 | -8.86 | 48.57 | -0.82 |  | too thin |
| dot_compressing_black | 10 | 85 | 21.18 | -3.06 | -3.35 | 61.11 | -7.48 | 53.73 | 4.13 | 0.91 | too thin |
| dot_compressing_hot | 11 | 83 | 31.33 | -12.38 | -4.06 | 57.69 | -10.06 | 49.12 | 6.00 | 0.40 | too thin |
| dot_fire_after_black | 3 | 21 | 14.29 | -2.57 | -0.25 | 66.67 | -8.08 | 50.00 | 7.83 |  | too thin |
| dot_fire_after_hot | 7 | 81 | 11.11 | -8.34 | -5.54 | 55.56 | -8.35 | 50.00 | 2.81 |  | too thin |
| hot_fire_hiatr | 5 | 72 | 8.33 | -12.20 | -7.59 | 50.00 | -7.89 | 53.03 | 0.30 |  | too thin |
| mom_run_1 | 14 | 82 | 30.49 | -8.80 | 0.37 | 68.00 | -8.01 | 50.88 | 8.39 | 0.17 | too thin |
| mom_run_2 | 9 | 83 | 25.30 | -11.36 | -2.70 | 61.90 | -9.55 | 46.77 | 6.85 | 0.67 | too thin |
| mom_run_3plus | 7 | 84 | 10.71 | -7.75 | -9.63 | 44.44 | -6.34 | 53.33 | -3.29 |  | too thin |
| score_70 | 9 | 84 | 15.48 | -11.59 | -12.58 | 38.46 | -7.85 | 52.11 | -4.73 | 0.18 | too thin |
| score_85 | 11 | 83 | 19.28 | -9.80 | -5.07 | 56.25 | -8.05 | 50.75 | 2.98 | 0.64 | too thin |
| score_92 | 8 | 69 | 17.39 | -9.61 | -0.98 | 66.67 | -7.17 | 54.39 | 6.19 | 0.58 | too thin |
| score_setup_70 | 10 | 84 | 17.86 | -12.02 | -8.90 | 46.67 | -7.70 | 50.72 | -1.20 | 0.23 | too thin |
| screener_top5 | 10 | 84 | 16.67 | -9.15 | -4.34 | 57.14 | -7.35 | 52.86 | 3.01 | 0.51 | too thin |
| time_0945-1030 | 16 | 82 | 56.10 | -8.06 | -8.90 | 50.00 | -12.01 | 41.67 | 3.10 | 0.54 | no gain |
| time_1030-1130 | 8 | 83 | 13.25 | -5.46 | 2.43 | 72.73 | -3.98 | 59.72 | 6.41 | 0.16 | too thin |
| time_1130-1300 | 6 | 84 | 7.14 | -5.87 | 7.77 | 83.33 | -6.43 | 56.41 | 14.20 |  | too thin |
| time_1300-1500 | 11 | 84 | 19.05 | -0.76 | -3.80 | 62.50 | 3.29 | 75.00 | -7.08 | 0.30 | too thin |

## plan15 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 5 | 259 | 28.19 | -7.09 | -2.35 | 61.64 | -7.44 | 50.54 | 5.08 |  | too thin |
| control_random | 3 | 25 | 16.00 | -13.05 | 15.00 | 100.00 | -13.67 | 38.10 | 28.67 |  | too thin |
| control_random_hiatr | 4 | 25 | 32.00 | -6.50 | -2.90 | 62.50 | -20.04 | 23.53 | 17.13 |  | too thin |
| dot_compressing_black | 4 | 25 | 36.00 | -0.16 | -1.23 | 66.67 | -2.38 | 62.50 | 1.15 |  | too thin |
| dot_compressing_hot | 2 | 25 | 40.00 | -13.11 | -11.34 | 40.00 | -10.07 | 53.33 | -1.26 |  | too thin |
| dot_fire_after_black | 1 | 6 | 16.67 | -2.57 | 15.00 | 100.00 | -13.68 | 40.00 | 28.68 |  | too thin |
| dot_fire_after_hot | 3 | 23 | 21.74 | -2.60 | -2.17 | 60.00 | 2.88 | 72.22 | -5.05 |  | too thin |
| hot_fire_hiatr | 3 | 23 | 13.04 | -8.14 | 0.34 | 66.67 | -0.90 | 65.00 | 1.24 |  | too thin |
| mom_run_1 | 5 | 25 | 40.00 | -9.84 | -7.37 | 50.00 | -12.61 | 40.00 | 5.23 |  | too thin |
| mom_run_2 | 4 | 23 | 47.83 | -13.97 | -0.90 | 63.64 | -11.62 | 41.67 | 10.72 |  | too thin |
| mom_run_3plus | 2 | 24 | 12.50 | -5.53 | -13.74 | 33.33 | -0.14 | 66.67 | -13.60 |  | too thin |
| score_70 | 3 | 24 | 20.83 | -11.30 | -10.81 | 40.00 | -7.70 | 52.63 | -3.11 |  | too thin |
| score_85 | 4 | 24 | 29.17 | -7.79 | 2.63 | 71.43 | -7.44 | 52.94 | 10.07 |  | too thin |
| score_92 | 3 | 20 | 20.00 | -7.10 | 4.01 | 75.00 | -6.07 | 56.25 | 10.08 |  | too thin |
| score_setup_70 | 3 | 24 | 20.83 | -12.31 | -10.81 | 40.00 | -8.62 | 47.37 | -2.19 |  | too thin |
| screener_top5 | 3 | 24 | 16.67 | -7.53 | -6.56 | 50.00 | -5.12 | 55.00 | -1.43 |  | too thin |
| time_0945-1030 | 4 | 24 | 66.67 | -9.39 | -4.79 | 56.25 | -10.28 | 37.50 | 5.49 |  | too thin |
| time_1030-1130 | 3 | 23 | 17.39 | -0.94 | 4.10 | 75.00 | -7.29 | 47.37 | 11.39 |  | too thin |
| time_1130-1300 | 1 | 24 | 4.17 | -4.34 | 15.00 | 100.00 | -8.63 | 47.83 | 23.63 |  | too thin |
| time_1300-1500 | 3 | 24 | 20.83 | -1.06 | -2.04 | 60.00 | 5.09 | 73.68 | -7.12 |  | too thin |

## plan15 / profile A / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 30 | 1541 | 20.57 | -6.58 | -5.76 | 57.10 | -6.39 | 57.19 | 0.63 | 0.69 | replay (not scored) |
| control_random | 15 | 148 | 12.84 | -5.82 | -8.19 | 47.37 | -4.88 | 58.91 | -3.31 | 0.39 | replay (not scored) |
| control_random_hiatr | 14 | 149 | 12.08 | -5.66 | -3.90 | 61.11 | -7.40 | 53.44 | 3.50 | 0.61 | replay (not scored) |
| dot_compressing_black | 24 | 149 | 26.17 | -6.25 | -5.38 | 56.41 | -4.84 | 57.27 | -0.54 | 0.65 | replay (not scored) |
| dot_compressing_hot | 28 | 149 | 36.91 | -3.29 | -0.10 | 67.27 | -5.35 | 58.51 | 5.26 | 0.62 | replay (not scored) |
| dot_fire_after_black | 1 | 29 | 3.45 | -8.20 | -29.99 | 0.00 | -7.63 | 50.00 | -22.37 |  | replay (not scored) |
| dot_fire_after_hot | 12 | 149 | 10.07 | -5.98 | -9.77 | 46.67 | -7.67 | 53.73 | -2.10 | 0.18 | replay (not scored) |
| hot_fire_hiatr | 9 | 130 | 7.69 | -4.19 | 4.12 | 80.00 | -7.53 | 55.00 | 11.66 | 0.40 | replay (not scored) |
| mom_run_1 | 28 | 143 | 38.46 | -6.17 | -7.06 | 54.55 | -5.22 | 59.09 | -1.84 | 0.91 | replay (not scored) |
| mom_run_2 | 21 | 149 | 22.15 | -8.42 | 4.04 | 75.76 | -9.82 | 52.59 | 13.86 | 0.00 | replay (not scored) |
| mom_run_3plus | 17 | 150 | 16.67 | -2.42 | -8.55 | 52.00 | -4.20 | 60.80 | -4.35 | 0.14 | replay (not scored) |
| score_70 | 21 | 150 | 26.00 | -3.33 | -3.05 | 61.54 | -8.02 | 54.95 | 4.97 | 0.16 | replay (not scored) |
| score_85 | 20 | 150 | 23.33 | -2.61 | -1.64 | 65.71 | -5.74 | 59.13 | 4.10 | 0.05 | replay (not scored) |
| score_92 | 14 | 108 | 17.59 | -1.78 | 3.53 | 73.68 | -3.39 | 62.92 | 6.92 | 0.18 | replay (not scored) |
| score_setup_70 | 20 | 150 | 24.00 | -3.79 | -4.45 | 58.33 | -8.42 | 54.39 | 3.97 | 0.21 | replay (not scored) |
| screener_top5 | 22 | 150 | 28.67 | -0.96 | -3.01 | 60.47 | -5.50 | 59.81 | 2.49 | 0.92 | replay (not scored) |
| time_0945-1030 | 23 | 148 | 41.89 | -3.31 | -5.51 | 54.84 | -1.32 | 69.77 | -4.20 | 0.43 | replay (not scored) |
| time_1030-1130 | 9 | 149 | 8.05 | -5.13 | -11.72 | 33.33 | -4.69 | 62.04 | -7.03 | 0.97 | replay (not scored) |
| time_1130-1300 | 16 | 150 | 16.00 | -9.74 | -6.17 | 58.33 | -7.93 | 54.76 | 1.76 | 0.68 | replay (not scored) |
| time_1300-1500 | 21 | 148 | 22.30 | -12.67 | -17.11 | 45.45 | -9.80 | 51.30 | -7.32 | 0.38 | replay (not scored) |

## plan15 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 17 | 859 | 19.67 | -6.24 | -4.29 | 56.80 | -7.47 | 49.71 | 3.18 | 0.17 | no gain |
| control_random | 7 | 84 | 14.29 | -5.54 | 10.99 | 91.67 | -8.60 | 48.61 | 19.59 |  | too thin |
| control_random_hiatr | 6 | 79 | 11.39 | -10.11 | -5.34 | 55.56 | -13.79 | 41.43 | 8.45 |  | too thin |
| dot_compressing_black | 9 | 82 | 18.29 | -4.87 | -4.27 | 53.33 | -9.30 | 43.28 | 5.02 | 0.57 | too thin |
| dot_compressing_hot | 11 | 80 | 30.00 | -9.28 | -10.12 | 45.83 | -5.51 | 50.00 | -4.62 | 0.34 | too thin |
| dot_fire_after_black | 3 | 19 | 15.79 | -3.96 | 0.16 | 66.67 | -6.61 | 50.00 | 6.77 |  | too thin |
| dot_fire_after_hot | 7 | 79 | 11.39 | -5.96 | -3.76 | 44.44 | -6.64 | 48.57 | 2.87 |  | too thin |
| hot_fire_hiatr | 5 | 71 | 8.45 | -10.36 | 3.67 | 66.67 | -12.87 | 41.54 | 16.53 |  | too thin |
| mom_run_1 | 13 | 77 | 29.87 | -7.34 | -4.14 | 56.52 | -7.67 | 44.44 | 3.53 | 0.77 | too thin |
| mom_run_2 | 9 | 83 | 25.30 | -7.07 | 0.48 | 61.90 | -7.88 | 45.16 | 8.36 | 0.68 | too thin |
| mom_run_3plus | 7 | 82 | 10.98 | -7.98 | -7.70 | 44.44 | -7.93 | 47.95 | 0.24 |  | too thin |
| score_70 | 8 | 81 | 13.58 | -6.80 | -7.25 | 45.45 | -6.16 | 50.00 | -1.09 | 0.70 | too thin |
| score_85 | 10 | 80 | 17.50 | -8.30 | -1.06 | 64.29 | -8.52 | 43.94 | 7.46 | 0.84 | too thin |
| score_92 | 7 | 68 | 17.65 | -10.14 | -3.23 | 58.33 | -7.16 | 50.00 | 3.93 |  | too thin |
| score_setup_70 | 9 | 81 | 16.05 | -7.78 | -7.53 | 46.15 | -5.96 | 48.53 | -1.57 | 0.53 | too thin |
| screener_top5 | 10 | 82 | 17.07 | -6.07 | -5.92 | 50.00 | -4.71 | 51.47 | -1.21 | 0.26 | too thin |
| time_0945-1030 | 16 | 81 | 55.56 | -12.07 | -9.21 | 51.11 | -16.02 | 36.11 | 6.81 | 0.19 | no gain |
| time_1030-1130 | 8 | 81 | 13.58 | -7.00 | -1.18 | 63.64 | -6.06 | 54.29 | 4.87 | 0.10 | too thin |
| time_1130-1300 | 5 | 81 | 6.17 | -7.06 | -12.44 | 40.00 | -8.18 | 53.95 | -4.26 |  | too thin |
| time_1300-1500 | 11 | 83 | 19.28 | 0.36 | -2.14 | 62.50 | 2.14 | 67.16 | -4.28 | 0.41 | too thin |

## plan15 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 5 | 240 | 27.08 | -6.94 | -2.65 | 61.54 | -7.38 | 50.29 | 4.73 |  | too thin |
| control_random | 3 | 24 | 16.67 | -5.74 | 15.00 | 100.00 | -6.60 | 50.00 | 21.60 |  | too thin |
| control_random_hiatr | 3 | 22 | 22.73 | -8.57 | 6.02 | 80.00 | -11.76 | 41.18 | 17.78 |  | too thin |
| dot_compressing_black | 3 | 22 | 27.27 | 2.06 | -2.56 | 66.67 | 0.15 | 62.50 | -2.71 |  | too thin |
| dot_compressing_hot | 2 | 22 | 36.36 | -10.77 | -13.76 | 37.50 | -5.65 | 50.00 | -8.11 |  | too thin |
| dot_fire_after_black | 1 | 4 | 25.00 | -8.10 | 15.00 | 100.00 | -16.98 | 66.67 | 31.98 |  | too thin |
| dot_fire_after_hot | 3 | 21 | 23.81 | -6.69 | 0.32 | 60.00 | -7.76 | 50.00 | 8.08 |  | too thin |
| hot_fire_hiatr | 3 | 22 | 13.64 | -6.37 | 0.28 | 66.67 | -9.27 | 52.63 | 9.54 |  | too thin |
| mom_run_1 | 4 | 20 | 40.00 | -16.68 | -8.95 | 50.00 | -15.65 | 25.00 | 6.70 |  | too thin |
| mom_run_2 | 4 | 23 | 47.83 | -6.78 | 0.30 | 63.64 | -6.60 | 50.00 | 6.91 |  | too thin |
| mom_run_3plus | 2 | 22 | 13.64 | -5.70 | -9.37 | 33.33 | -6.66 | 52.63 | -2.71 |  | too thin |
| score_70 | 2 | 21 | 14.29 | -6.60 | -9.37 | 33.33 | -4.41 | 55.56 | -4.95 |  | too thin |
| score_85 | 3 | 21 | 23.81 | -8.73 | 6.56 | 80.00 | -11.51 | 43.75 | 18.07 |  | too thin |
| score_92 | 2 | 19 | 21.05 | -10.54 | -6.60 | 50.00 | -7.50 | 53.33 | 0.90 |  | too thin |
| score_setup_70 | 2 | 21 | 14.29 | -9.83 | -9.37 | 33.33 | -7.76 | 44.44 | -1.61 |  | too thin |
| screener_top5 | 3 | 22 | 18.18 | -5.94 | -3.27 | 50.00 | -4.43 | 50.00 | 1.16 |  | too thin |
| time_0945-1030 | 4 | 23 | 65.22 | -8.79 | -2.51 | 66.67 | -11.21 | 37.50 | 8.70 |  | too thin |
| time_1030-1130 | 3 | 21 | 19.05 | -5.52 | 3.63 | 75.00 | -16.58 | 35.29 | 20.21 |  | too thin |
| time_1130-1300 | 0 | 21 | 0.00 | -14.50 |  |  | -13.35 | 47.62 |  |  | too thin |
| time_1300-1500 | 3 | 23 | 21.74 | -3.60 | -11.63 | 40.00 | 5.68 | 66.67 | -17.31 |  | too thin |

## plan15 / profile B / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 30 | 1541 | 20.57 | -6.22 | -6.54 | 50.16 | -6.62 | 52.45 | 0.08 | 0.94 | replay (not scored) |
| control_random | 15 | 148 | 12.84 | -4.83 | -9.34 | 36.84 | -4.68 | 53.49 | -4.66 | 0.09 | replay (not scored) |
| control_random_hiatr | 14 | 149 | 12.08 | -5.98 | -4.60 | 61.11 | -7.21 | 54.96 | 2.61 | 0.99 | replay (not scored) |
| dot_compressing_black | 24 | 149 | 26.17 | -6.28 | -7.26 | 48.72 | -7.55 | 49.09 | 0.29 | 0.88 | replay (not scored) |
| dot_compressing_hot | 28 | 149 | 36.91 | -5.87 | -3.02 | 58.18 | -8.15 | 48.94 | 5.14 | 0.66 | replay (not scored) |
| dot_fire_after_black | 1 | 29 | 3.45 | -7.76 | -14.20 | 0.00 | -6.90 | 53.57 | -7.30 |  | replay (not scored) |
| dot_fire_after_hot | 12 | 149 | 10.07 | -5.61 | -7.11 | 40.00 | -4.94 | 52.99 | -2.17 | 0.11 | replay (not scored) |
| hot_fire_hiatr | 9 | 130 | 7.69 | -4.64 | 0.84 | 70.00 | -6.45 | 55.00 | 7.29 | 0.60 | replay (not scored) |
| mom_run_1 | 28 | 143 | 38.46 | -6.67 | -7.61 | 47.27 | -5.96 | 52.27 | -1.65 | 0.60 | replay (not scored) |
| mom_run_2 | 21 | 149 | 22.15 | -7.42 | -3.25 | 48.48 | -7.36 | 50.00 | 4.11 | 0.23 | replay (not scored) |
| mom_run_3plus | 17 | 150 | 16.67 | -2.71 | -7.15 | 48.00 | -3.90 | 56.80 | -3.25 | 0.18 | replay (not scored) |
| score_70 | 21 | 150 | 26.00 | -4.79 | -2.90 | 56.41 | -5.69 | 54.05 | 2.79 | 0.30 | replay (not scored) |
| score_85 | 20 | 150 | 23.33 | -3.92 | -5.91 | 51.43 | -3.31 | 59.13 | -2.61 | 0.97 | replay (not scored) |
| score_92 | 14 | 108 | 17.59 | -0.35 | 4.88 | 78.95 | -2.50 | 60.67 | 7.38 | 0.27 | replay (not scored) |
| score_setup_70 | 20 | 150 | 24.00 | -5.16 | -3.58 | 55.56 | -5.95 | 53.51 | 2.37 | 0.48 | replay (not scored) |
| screener_top5 | 22 | 150 | 28.67 | -2.13 | -3.85 | 55.81 | -4.17 | 55.14 | 0.32 | 0.68 | replay (not scored) |
| time_0945-1030 | 23 | 148 | 41.89 | -4.91 | -5.61 | 56.45 | -3.73 | 62.79 | -1.88 | 0.48 | replay (not scored) |
| time_1030-1130 | 9 | 149 | 8.05 | -7.02 | -10.84 | 33.33 | -5.08 | 54.74 | -5.76 | 0.56 | replay (not scored) |
| time_1130-1300 | 16 | 150 | 16.00 | -7.79 | -5.18 | 54.17 | -8.21 | 50.00 | 3.02 | 0.98 | replay (not scored) |
| time_1300-1500 | 21 | 148 | 22.30 | -10.95 | -12.61 | 39.39 | -11.47 | 43.48 | -1.15 | 0.64 | replay (not scored) |

The LITE rule (ribbon + momentum only, no squeeze condition) is in data/confirm5_summary.csv (level = lite).
