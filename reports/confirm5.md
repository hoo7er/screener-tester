# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 10 | 499 | 17.23 | -5.15 | -4.92 | 61.63 | -4.32 | 62.95 | -0.60 | 0.40 | no gain |
| control_random | 4 | 48 | 16.67 | -7.20 | 7.20 | 87.50 | -5.61 | 57.50 | 12.81 |  | too thin |
| control_random_hiatr | 3 | 46 | 8.70 | -8.77 | -23.75 | 25.00 | -2.30 | 66.67 | -21.45 |  | too thin |
| dot_compressing_black | 5 | 48 | 16.67 | -1.66 | -6.34 | 62.50 | -4.63 | 65.00 | -1.72 |  | too thin |
| dot_compressing_hot | 7 | 46 | 23.91 | -11.03 | 0.01 | 63.64 | -8.72 | 54.29 | 8.73 |  | too thin |
| dot_fire_after_black | 1 | 13 | 7.69 | 3.63 | 13.00 | 100.00 | -1.49 | 66.67 | 14.49 |  | too thin |
| dot_fire_after_hot | 3 | 45 | 6.67 | -6.19 | -18.68 | 33.33 | -10.70 | 47.62 | -7.98 |  | too thin |
| hot_fire_hiatr | 1 | 39 | 5.13 | -7.59 | -10.99 | 50.00 | -7.54 | 56.76 | -3.46 |  | too thin |
| mom_run_1 | 7 | 45 | 26.67 | -4.05 | 4.58 | 75.00 | -2.10 | 66.67 | 6.68 |  | too thin |
| mom_run_2 | 5 | 48 | 18.75 | -8.69 | 2.49 | 77.78 | -5.83 | 58.97 | 8.32 |  | too thin |
| mom_run_3plus | 5 | 47 | 12.77 | -5.58 | -8.57 | 50.00 | -10.18 | 48.78 | 1.61 |  | too thin |
| score_70 | 5 | 49 | 14.29 | -9.28 | -12.69 | 42.86 | -6.25 | 57.14 | -6.44 |  | too thin |
| score_85 | 6 | 47 | 17.02 | -8.07 | -10.11 | 50.00 | -7.74 | 53.85 | -2.37 |  | too thin |
| score_92 | 4 | 39 | 17.95 | -11.51 | -7.25 | 57.14 | -7.05 | 56.25 | -0.20 |  | too thin |
| score_setup_70 | 6 | 48 | 18.75 | -9.72 | -6.98 | 55.56 | -5.36 | 58.97 | -1.62 |  | too thin |
| screener_top5 | 6 | 49 | 18.37 | -6.22 | -2.21 | 66.67 | -4.79 | 62.50 | 2.58 |  | too thin |
| time_0945-1030 | 10 | 47 | 48.94 | -8.83 | -11.83 | 47.83 | -12.92 | 41.67 | 1.09 | 0.43 | too thin |
| time_1030-1130 | 4 | 50 | 10.00 | -7.58 | 4.85 | 80.00 | -4.24 | 64.44 | 9.09 |  | too thin |
| time_1130-1300 | 3 | 47 | 6.38 | -5.71 | -0.79 | 66.67 | -5.52 | 63.64 | 4.72 |  | too thin |
| time_1300-1500 | 8 | 46 | 23.91 | -0.86 | -5.87 | 63.64 | 6.48 | 85.71 | -12.35 | 0.16 | too thin |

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
| ALL signals (unique) | 10 | 465 | 17.42 | -5.39 | -4.60 | 62.96 | -7.60 | 55.73 | 3.00 | 0.66 | no gain |
| control_random | 4 | 47 | 17.02 | -4.14 | 7.24 | 87.50 | -11.18 | 51.28 | 18.42 |  | too thin |
| control_random_hiatr | 3 | 44 | 9.09 | -8.95 | -20.04 | 25.00 | -12.70 | 50.00 | -7.34 |  | too thin |
| dot_compressing_black | 5 | 46 | 17.39 | -6.78 | -4.65 | 62.50 | -11.12 | 44.74 | 6.48 |  | too thin |
| dot_compressing_hot | 6 | 43 | 23.26 | -6.65 | -0.82 | 70.00 | -5.42 | 57.58 | 4.60 |  | too thin |
| dot_fire_after_black | 1 | 9 | 11.11 | -5.37 | 13.00 | 100.00 | -12.71 | 50.00 | 25.71 |  | too thin |
| dot_fire_after_hot | 2 | 41 | 4.88 | -5.52 | -8.55 | 50.00 | -6.77 | 56.41 | -1.78 |  | too thin |
| hot_fire_hiatr | 1 | 37 | 5.41 | -10.17 | -11.74 | 50.00 | -14.01 | 40.00 | 2.27 |  | too thin |
| mom_run_1 | 6 | 42 | 26.19 | 0.64 | 9.03 | 90.91 | -3.71 | 61.29 | 12.74 |  | too thin |
| mom_run_2 | 4 | 44 | 18.18 | -3.05 | 2.36 | 75.00 | -5.61 | 58.33 | 7.97 |  | too thin |
| mom_run_3plus | 4 | 44 | 11.36 | -8.54 | -5.90 | 60.00 | -9.98 | 51.28 | 4.07 |  | too thin |
| score_70 | 4 | 44 | 13.64 | -7.36 | -2.26 | 66.67 | -6.79 | 55.26 | 4.53 |  | too thin |
| score_85 | 6 | 43 | 18.60 | -8.49 | -3.65 | 62.50 | -7.56 | 54.29 | 3.90 |  | too thin |
| score_92 | 4 | 37 | 18.92 | -11.19 | 0.87 | 71.43 | -9.37 | 50.00 | 10.24 |  | too thin |
| score_setup_70 | 5 | 44 | 18.18 | -7.34 | -4.20 | 62.50 | -4.30 | 61.11 | 0.09 |  | too thin |
| screener_top5 | 5 | 44 | 18.18 | -6.10 | -4.20 | 62.50 | -5.91 | 58.33 | 1.71 |  | too thin |
| time_0945-1030 | 10 | 44 | 52.27 | -10.97 | -14.03 | 43.48 | -15.14 | 38.10 | 1.11 | 0.41 | too thin |
| time_1030-1130 | 3 | 46 | 6.52 | -7.61 | 13.00 | 100.00 | -2.43 | 65.12 | 15.43 |  | too thin |
| time_1130-1300 | 2 | 41 | 4.88 | -5.29 | -7.57 | 50.00 | -8.02 | 58.97 | 0.44 |  | too thin |
| time_1300-1500 | 7 | 43 | 23.26 | 1.70 | -4.29 | 70.00 | 3.28 | 78.79 | -7.57 |  | too thin |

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
| ALL signals (unique) | 10 | 503 | 17.10 | -5.15 | -5.51 | 58.14 | -5.03 | 58.51 | -0.48 | 0.52 | no gain |
| control_random | 4 | 48 | 16.67 | -8.17 | 8.95 | 87.50 | -6.57 | 52.50 | 15.52 |  | too thin |
| control_random_hiatr | 3 | 46 | 8.70 | -8.65 | -23.25 | 25.00 | -3.06 | 61.90 | -20.18 |  | too thin |
| dot_compressing_black | 5 | 48 | 16.67 | -2.12 | -8.02 | 50.00 | -7.01 | 57.50 | -1.00 |  | too thin |
| dot_compressing_hot | 7 | 47 | 23.40 | -10.87 | 2.71 | 72.73 | -9.07 | 50.00 | 11.78 |  | too thin |
| dot_fire_after_black | 1 | 13 | 7.69 | 1.63 | 15.00 | 100.00 | -3.93 | 58.33 | 18.93 |  | too thin |
| dot_fire_after_hot | 3 | 45 | 6.67 | -8.90 | -18.01 | 33.33 | -12.48 | 42.86 | -5.53 |  | too thin |
| hot_fire_hiatr | 1 | 39 | 5.13 | -10.96 | -9.99 | 50.00 | -9.75 | 51.35 | -0.24 |  | too thin |
| mom_run_1 | 7 | 46 | 26.09 | -3.72 | 6.92 | 83.33 | -4.56 | 58.82 | 11.48 |  | too thin |
| mom_run_2 | 5 | 49 | 18.37 | -7.80 | -6.87 | 55.56 | -7.12 | 52.50 | 0.25 |  | too thin |
| mom_run_3plus | 5 | 48 | 12.50 | -6.38 | -7.57 | 50.00 | -9.38 | 47.62 | 1.81 |  | too thin |
| score_70 | 5 | 48 | 14.58 | -10.81 | -11.84 | 42.86 | -8.14 | 51.22 | -3.69 |  | too thin |
| score_85 | 6 | 47 | 17.02 | -9.14 | -9.11 | 50.00 | -8.03 | 51.28 | -1.08 |  | too thin |
| score_92 | 4 | 39 | 17.95 | -11.87 | -6.11 | 57.14 | -8.93 | 50.00 | 2.82 |  | too thin |
| score_setup_70 | 6 | 48 | 18.75 | -10.77 | -5.87 | 55.56 | -6.86 | 53.85 | 0.98 |  | too thin |
| screener_top5 | 6 | 48 | 18.75 | -7.62 | -0.87 | 66.67 | -6.69 | 56.41 | 5.82 |  | too thin |
| time_0945-1030 | 10 | 47 | 48.94 | -7.89 | -12.81 | 43.48 | -12.08 | 41.67 | -0.72 | 0.56 | too thin |
| time_1030-1130 | 4 | 50 | 10.00 | -6.50 | 6.45 | 80.00 | -3.90 | 62.22 | 10.35 |  | too thin |
| time_1130-1300 | 3 | 48 | 6.25 | -5.56 | 0.54 | 66.67 | -4.23 | 62.22 | 4.77 |  | too thin |
| time_1300-1500 | 8 | 46 | 23.91 | 0.70 | -4.59 | 63.64 | 5.48 | 80.00 | -10.07 | 0.25 | too thin |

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
| ALL signals (unique) | 10 | 481 | 17.05 | -4.83 | -4.37 | 57.32 | -7.00 | 50.38 | 2.63 | 0.87 | no gain |
| control_random | 4 | 47 | 17.02 | -3.49 | 8.99 | 87.50 | -9.35 | 48.72 | 18.34 |  | too thin |
| control_random_hiatr | 3 | 44 | 9.09 | -8.91 | -19.54 | 25.00 | -15.01 | 42.50 | -4.52 |  | too thin |
| dot_compressing_black | 5 | 47 | 17.02 | -5.82 | -5.79 | 50.00 | -9.76 | 43.59 | 3.97 |  | too thin |
| dot_compressing_hot | 6 | 46 | 21.74 | -7.26 | -3.77 | 60.00 | -4.52 | 52.78 | 0.75 |  | too thin |
| dot_fire_after_black | 1 | 10 | 10.00 | 0.10 | 15.00 | 100.00 | -4.33 | 44.44 | 19.33 |  | too thin |
| dot_fire_after_hot | 3 | 43 | 6.98 | -5.38 | -10.92 | 33.33 | -6.80 | 47.50 | -4.12 |  | too thin |
| hot_fire_hiatr | 1 | 37 | 5.41 | -11.07 | 3.08 | 50.00 | -13.21 | 40.00 | 16.29 |  | too thin |
| mom_run_1 | 6 | 44 | 25.00 | -0.09 | 4.79 | 72.73 | -3.25 | 54.55 | 8.04 |  | too thin |
| mom_run_2 | 4 | 47 | 17.02 | -4.37 | 3.86 | 75.00 | -5.67 | 48.72 | 9.53 |  | too thin |
| mom_run_3plus | 5 | 46 | 13.04 | -9.68 | -6.86 | 50.00 | -10.42 | 42.50 | 3.56 |  | too thin |
| score_70 | 5 | 47 | 14.89 | -6.53 | -9.52 | 42.86 | -6.80 | 47.50 | -2.72 |  | too thin |
| score_85 | 6 | 46 | 17.39 | -7.93 | -7.84 | 50.00 | -7.36 | 44.74 | -0.47 |  | too thin |
| score_92 | 4 | 38 | 18.42 | -10.57 | -3.91 | 57.14 | -6.95 | 48.39 | 3.04 |  | too thin |
| score_setup_70 | 6 | 46 | 19.57 | -6.51 | -9.42 | 44.44 | -4.91 | 51.35 | -4.51 |  | too thin |
| screener_top5 | 6 | 47 | 19.15 | -5.89 | -9.42 | 44.44 | -4.76 | 52.63 | -4.66 |  | too thin |
| time_0945-1030 | 9 | 43 | 51.16 | -12.54 | -14.44 | 40.91 | -16.64 | 28.57 | 2.20 | 0.36 | too thin |
| time_1030-1130 | 3 | 47 | 6.38 | -7.54 | 15.00 | 100.00 | -3.25 | 59.09 | 18.25 |  | too thin |
| time_1130-1300 | 2 | 45 | 4.44 | -3.56 | -31.80 | 0.00 | -4.71 | 60.47 | -27.09 |  | too thin |
| time_1300-1500 | 8 | 45 | 24.44 | 3.53 | 2.17 | 72.73 | 2.72 | 70.59 | -0.55 | 0.74 | too thin |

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
