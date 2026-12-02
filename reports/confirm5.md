# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 9 | 444 | 17.79 | -4.48 | -3.64 | 64.56 | -3.53 | 64.93 | -0.11 | 0.81 | no gain |
| control_random | 4 | 45 | 17.78 | -7.16 | 7.20 | 87.50 | -5.98 | 56.76 | 13.19 |  | too thin |
| control_random_hiatr | 2 | 42 | 7.14 | -9.14 | -16.48 | 33.33 | -1.12 | 69.23 | -15.36 |  | too thin |
| dot_compressing_black | 5 | 41 | 19.51 | -1.32 | -6.34 | 62.50 | -4.22 | 66.67 | -2.12 |  | too thin |
| dot_compressing_hot | 6 | 40 | 25.00 | -10.36 | -1.29 | 60.00 | -8.02 | 56.67 | 6.73 |  | too thin |
| dot_fire_after_black | 1 | 9 | 11.11 | 8.55 | 13.00 | 100.00 | 1.73 | 75.00 | 11.27 |  | too thin |
| dot_fire_after_hot | 3 | 42 | 7.14 | -7.10 | -18.68 | 33.33 | -10.39 | 48.72 | -8.29 |  | too thin |
| hot_fire_hiatr | 1 | 36 | 5.56 | -6.90 | -10.99 | 50.00 | -5.62 | 61.76 | -5.37 |  | too thin |
| mom_run_1 | 6 | 39 | 28.21 | -3.01 | 3.81 | 72.73 | -0.32 | 71.43 | 4.13 |  | too thin |
| mom_run_2 | 4 | 43 | 18.60 | -6.84 | 6.27 | 87.50 | -3.07 | 65.71 | 9.34 |  | too thin |
| mom_run_3plus | 5 | 44 | 13.64 | -6.35 | -8.57 | 50.00 | -10.93 | 47.37 | 2.36 |  | too thin |
| score_70 | 5 | 44 | 15.91 | -11.31 | -12.69 | 42.86 | -6.60 | 56.76 | -6.09 |  | too thin |
| score_85 | 6 | 43 | 18.60 | -9.54 | -10.11 | 50.00 | -7.73 | 54.29 | -2.38 |  | too thin |
| score_92 | 3 | 36 | 16.67 | -9.95 | -3.14 | 66.67 | -5.54 | 60.00 | 2.41 |  | too thin |
| score_setup_70 | 6 | 44 | 20.45 | -11.27 | -6.98 | 55.56 | -5.08 | 60.00 | -1.91 |  | too thin |
| screener_top5 | 6 | 43 | 20.93 | -7.50 | -2.21 | 66.67 | -4.25 | 64.71 | 2.04 |  | too thin |
| time_0945-1030 | 9 | 42 | 52.38 | -8.25 | -12.96 | 45.45 | -13.98 | 40.00 | 1.02 | 0.56 | too thin |
| time_1030-1130 | 3 | 44 | 6.82 | -6.17 | 13.00 | 100.00 | -0.80 | 70.73 | 13.80 |  | too thin |
| time_1130-1300 | 2 | 42 | 4.76 | -3.54 | 13.00 | 100.00 | -4.19 | 67.50 | 17.19 |  | too thin |
| time_1300-1500 | 7 | 40 | 25.00 | -1.10 | -3.64 | 70.00 | 6.91 | 86.67 | -10.55 |  | too thin |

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
| ALL signals (unique) | 9 | 426 | 18.08 | -4.80 | -3.65 | 64.94 | -7.02 | 57.31 | 3.37 | 0.26 | no gain |
| control_random | 4 | 43 | 18.60 | -3.34 | 7.24 | 87.50 | -11.55 | 51.43 | 18.79 |  | too thin |
| control_random_hiatr | 2 | 42 | 7.14 | -9.41 | -16.93 | 33.33 | -13.36 | 48.72 | -3.57 |  | too thin |
| dot_compressing_black | 5 | 41 | 19.51 | -6.58 | -4.65 | 62.50 | -11.02 | 45.45 | 6.38 |  | too thin |
| dot_compressing_hot | 6 | 37 | 27.03 | -5.42 | -0.82 | 70.00 | -3.33 | 62.96 | 2.50 |  | too thin |
| dot_fire_after_black | 1 | 8 | 12.50 | -2.53 | 13.00 | 100.00 | -10.51 | 57.14 | 23.51 |  | too thin |
| dot_fire_after_hot | 2 | 39 | 5.13 | -5.19 | -8.55 | 50.00 | -6.40 | 56.76 | -2.15 |  | too thin |
| hot_fire_hiatr | 1 | 35 | 5.71 | -9.67 | -11.74 | 50.00 | -12.80 | 42.42 | 1.06 |  | too thin |
| mom_run_1 | 6 | 37 | 29.73 | 1.54 | 9.03 | 90.91 | -1.90 | 65.38 | 10.92 |  | too thin |
| mom_run_2 | 4 | 41 | 19.51 | -1.81 | 2.36 | 75.00 | -3.18 | 63.64 | 5.54 |  | too thin |
| mom_run_3plus | 4 | 41 | 12.20 | -8.52 | -5.90 | 60.00 | -10.48 | 50.00 | 4.58 |  | too thin |
| score_70 | 4 | 41 | 14.63 | -7.23 | -2.26 | 66.67 | -6.97 | 54.29 | 4.71 |  | too thin |
| score_85 | 6 | 40 | 20.00 | -8.69 | -3.65 | 62.50 | -6.51 | 56.25 | 2.85 |  | too thin |
| score_92 | 3 | 33 | 18.18 | -9.35 | 5.82 | 83.33 | -6.58 | 55.56 | 12.40 |  | too thin |
| score_setup_70 | 5 | 41 | 19.51 | -7.21 | -4.20 | 62.50 | -4.26 | 60.61 | 0.05 |  | too thin |
| screener_top5 | 5 | 41 | 19.51 | -6.28 | -4.20 | 62.50 | -6.01 | 57.58 | 1.81 |  | too thin |
| time_0945-1030 | 9 | 41 | 51.22 | -10.33 | -13.80 | 42.86 | -16.55 | 35.00 | 2.75 | 0.23 | too thin |
| time_1030-1130 | 3 | 42 | 7.14 | -5.15 | 13.00 | 100.00 | 0.91 | 71.79 | 12.09 |  | too thin |
| time_1130-1300 | 2 | 40 | 5.00 | -5.19 | -7.57 | 50.00 | -7.50 | 60.53 | -0.08 |  | too thin |
| time_1300-1500 | 7 | 39 | 25.64 | 1.58 | -4.29 | 70.00 | 3.55 | 79.31 | -7.84 |  | too thin |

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
| ALL signals (unique) | 9 | 445 | 17.75 | -4.36 | -4.33 | 60.76 | -4.40 | 60.66 | 0.08 | 0.83 | no gain |
| control_random | 4 | 45 | 17.78 | -7.79 | 8.95 | 87.50 | -7.13 | 51.35 | 16.08 |  | too thin |
| control_random_hiatr | 2 | 42 | 7.14 | -8.09 | -15.81 | 33.33 | -2.00 | 64.10 | -13.82 |  | too thin |
| dot_compressing_black | 5 | 41 | 19.51 | -1.98 | -8.02 | 50.00 | -7.36 | 57.58 | -0.66 |  | too thin |
| dot_compressing_hot | 6 | 40 | 25.00 | -10.35 | 1.48 | 70.00 | -8.66 | 53.33 | 10.14 |  | too thin |
| dot_fire_after_black | 1 | 9 | 11.11 | 9.74 | 15.00 | 100.00 | -2.43 | 62.50 | 17.43 |  | too thin |
| dot_fire_after_hot | 3 | 42 | 7.14 | -8.87 | -18.01 | 33.33 | -12.36 | 43.59 | -5.66 |  | too thin |
| hot_fire_hiatr | 1 | 36 | 5.56 | -9.37 | -9.99 | 50.00 | -8.04 | 55.88 | -1.96 |  | too thin |
| mom_run_1 | 6 | 39 | 28.21 | -2.69 | 6.19 | 81.82 | -3.24 | 64.29 | 9.43 |  | too thin |
| mom_run_2 | 4 | 42 | 19.05 | -5.73 | -4.26 | 62.50 | -3.76 | 61.76 | -0.50 |  | too thin |
| mom_run_3plus | 5 | 44 | 13.64 | -6.35 | -7.57 | 50.00 | -9.98 | 47.37 | 2.41 |  | too thin |
| score_70 | 5 | 44 | 15.91 | -11.49 | -11.84 | 42.86 | -8.29 | 51.35 | -3.55 |  | too thin |
| score_85 | 6 | 43 | 18.60 | -9.68 | -9.11 | 50.00 | -8.17 | 51.43 | -0.94 |  | too thin |
| score_92 | 3 | 36 | 16.67 | -10.34 | -1.80 | 66.67 | -7.55 | 53.33 | 5.74 |  | too thin |
| score_setup_70 | 6 | 44 | 20.45 | -11.45 | -5.87 | 55.56 | -6.86 | 54.29 | 0.99 |  | too thin |
| screener_top5 | 6 | 43 | 20.93 | -7.55 | -0.87 | 66.67 | -6.02 | 58.82 | 5.15 |  | too thin |
| time_0945-1030 | 9 | 42 | 52.38 | -7.15 | -14.07 | 40.91 | -13.18 | 40.00 | -0.90 | 0.74 | too thin |
| time_1030-1130 | 3 | 44 | 6.82 | -5.01 | 15.00 | 100.00 | -0.43 | 68.29 | 15.43 |  | too thin |
| time_1130-1300 | 2 | 43 | 4.65 | -3.83 | 15.00 | 100.00 | -3.20 | 65.85 | 18.20 |  | too thin |
| time_1300-1500 | 7 | 41 | 24.39 | -0.00 | -2.24 | 70.00 | 4.25 | 77.42 | -6.49 |  | too thin |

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
| ALL signals (unique) | 9 | 430 | 17.91 | -4.34 | -2.97 | 61.04 | -6.47 | 53.26 | 3.50 | 0.23 | no gain |
| control_random | 4 | 43 | 18.60 | -2.70 | 8.99 | 87.50 | -9.63 | 48.57 | 18.62 |  | too thin |
| control_random_hiatr | 2 | 42 | 7.14 | -9.47 | -16.26 | 33.33 | -15.78 | 41.03 | -0.48 |  | too thin |
| dot_compressing_black | 5 | 40 | 20.00 | -5.61 | -5.79 | 50.00 | -10.23 | 43.75 | 4.44 |  | too thin |
| dot_compressing_hot | 6 | 38 | 26.32 | -6.59 | -3.77 | 60.00 | -2.73 | 60.71 | -1.04 |  | too thin |
| dot_fire_after_black | 1 | 8 | 12.50 | 4.24 | 15.00 | 100.00 | -1.08 | 57.14 | 16.08 |  | too thin |
| dot_fire_after_hot | 2 | 39 | 5.13 | -6.05 | -7.55 | 50.00 | -5.87 | 51.35 | -1.67 |  | too thin |
| hot_fire_hiatr | 1 | 35 | 5.71 | -10.60 | 3.08 | 50.00 | -11.95 | 42.42 | 15.04 |  | too thin |
| mom_run_1 | 6 | 38 | 28.95 | 0.83 | 4.79 | 72.73 | -0.68 | 62.96 | 5.47 |  | too thin |
| mom_run_2 | 4 | 41 | 19.51 | -2.67 | 3.86 | 75.00 | -2.61 | 57.58 | 6.47 |  | too thin |
| mom_run_3plus | 4 | 41 | 12.20 | -9.95 | -4.70 | 60.00 | -10.64 | 44.44 | 5.93 |  | too thin |
| score_70 | 4 | 41 | 14.63 | -7.27 | -8.17 | 50.00 | -7.07 | 48.57 | -1.10 |  | too thin |
| score_85 | 6 | 40 | 20.00 | -9.18 | -7.84 | 50.00 | -6.58 | 50.00 | -1.26 |  | too thin |
| score_92 | 3 | 33 | 18.18 | -8.89 | 0.24 | 66.67 | -4.13 | 55.56 | 4.37 |  | too thin |
| score_setup_70 | 5 | 41 | 19.51 | -7.25 | -8.39 | 50.00 | -4.31 | 54.55 | -4.08 |  | too thin |
| screener_top5 | 5 | 41 | 19.51 | -6.05 | -8.39 | 50.00 | -4.54 | 54.55 | -3.84 |  | too thin |
| time_0945-1030 | 9 | 41 | 51.22 | -12.28 | -12.94 | 42.86 | -16.85 | 30.00 | 3.91 | 0.20 | too thin |
| time_1030-1130 | 3 | 42 | 7.14 | -5.19 | 15.00 | 100.00 | -0.05 | 66.67 | 15.05 |  | too thin |
| time_1130-1300 | 2 | 42 | 4.76 | -3.98 | -31.80 | 0.00 | -4.78 | 62.50 | -27.02 |  | too thin |
| time_1300-1500 | 7 | 40 | 25.00 | 3.52 | 3.17 | 80.00 | 2.14 | 70.00 | 1.04 |  | too thin |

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
