# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 11 | 556 | 17.45 | -6.54 | -5.54 | 59.79 | -6.01 | 59.91 | 0.47 | 0.93 | no gain |
| control_random | 4 | 54 | 14.81 | -9.24 | 7.20 | 87.50 | -7.62 | 54.35 | 14.82 |  | too thin |
| control_random_hiatr | 3 | 52 | 7.69 | -10.37 | -23.75 | 25.00 | -5.10 | 60.42 | -18.65 |  | too thin |
| dot_compressing_black | 7 | 52 | 19.23 | -2.36 | -2.48 | 70.00 | -4.82 | 64.29 | 2.34 |  | too thin |
| dot_compressing_hot | 7 | 50 | 22.00 | -11.32 | 0.01 | 63.64 | -7.91 | 56.41 | 7.92 |  | too thin |
| dot_fire_after_black | 1 | 14 | 7.14 | 1.27 | 13.00 | 100.00 | -3.56 | 61.54 | 16.56 |  | too thin |
| dot_fire_after_hot | 4 | 50 | 8.00 | -6.68 | -10.76 | 50.00 | -12.74 | 43.48 | 1.98 |  | too thin |
| hot_fire_hiatr | 1 | 44 | 4.55 | -9.17 | -10.99 | 50.00 | -9.38 | 52.38 | -1.61 |  | too thin |
| mom_run_1 | 8 | 50 | 26.00 | -6.36 | 1.83 | 69.23 | -4.44 | 62.16 | 6.26 | 0.37 | too thin |
| mom_run_2 | 5 | 53 | 18.87 | -9.77 | 3.54 | 80.00 | -7.38 | 55.81 | 10.93 |  | too thin |
| mom_run_3plus | 5 | 50 | 12.00 | -5.81 | -8.57 | 50.00 | -10.86 | 47.73 | 2.29 |  | too thin |
| score_70 | 5 | 53 | 13.21 | -10.21 | -12.69 | 42.86 | -8.82 | 52.17 | -3.87 |  | too thin |
| score_85 | 7 | 52 | 17.31 | -8.30 | -7.54 | 55.56 | -9.24 | 51.16 | 1.69 |  | too thin |
| score_92 | 5 | 45 | 20.00 | -10.66 | -2.75 | 66.67 | -7.77 | 55.56 | 5.01 |  | too thin |
| score_setup_70 | 6 | 52 | 17.31 | -10.15 | -6.98 | 55.56 | -8.04 | 53.49 | 1.06 |  | too thin |
| screener_top5 | 6 | 53 | 16.98 | -6.50 | -2.21 | 66.67 | -6.45 | 59.09 | 4.24 |  | too thin |
| time_0945-1030 | 10 | 51 | 50.98 | -11.69 | -14.03 | 42.31 | -14.76 | 40.00 | 0.73 | 0.36 | too thin |
| time_1030-1130 | 5 | 55 | 10.91 | -9.75 | 6.21 | 83.33 | -5.54 | 61.22 | 11.75 |  | too thin |
| time_1130-1300 | 3 | 55 | 5.45 | -7.22 | -0.79 | 66.67 | -8.65 | 57.69 | 7.85 |  | too thin |
| time_1300-1500 | 8 | 51 | 25.49 | -2.85 | -9.21 | 53.85 | 3.49 | 81.58 | -12.70 | 0.16 | too thin |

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
| ALL signals (unique) | 11 | 527 | 16.89 | -6.14 | -5.82 | 59.55 | -8.06 | 55.02 | 2.24 | 0.89 | no gain |
| control_random | 4 | 53 | 15.09 | -4.93 | 7.24 | 87.50 | -10.89 | 51.11 | 18.13 |  | too thin |
| control_random_hiatr | 3 | 52 | 7.69 | -10.20 | -20.04 | 25.00 | -13.04 | 47.92 | -7.00 |  | too thin |
| dot_compressing_black | 6 | 50 | 18.00 | -6.27 | -2.69 | 66.67 | -10.98 | 46.34 | 8.30 |  | too thin |
| dot_compressing_hot | 7 | 46 | 23.91 | -7.12 | -3.70 | 63.64 | -4.37 | 60.00 | 0.67 |  | too thin |
| dot_fire_after_black | 1 | 11 | 9.09 | -2.03 | 13.00 | 100.00 | -7.57 | 60.00 | 20.57 |  | too thin |
| dot_fire_after_hot | 3 | 48 | 6.25 | -6.35 | -15.03 | 33.33 | -6.89 | 55.56 | -8.15 |  | too thin |
| hot_fire_hiatr | 1 | 43 | 4.65 | -11.09 | -11.74 | 50.00 | -14.15 | 39.02 | 2.41 |  | too thin |
| mom_run_1 | 8 | 47 | 27.66 | -1.51 | 3.03 | 76.92 | -6.15 | 55.88 | 9.19 | 0.44 | too thin |
| mom_run_2 | 4 | 50 | 16.00 | -3.95 | 2.36 | 75.00 | -6.91 | 54.76 | 9.27 |  | too thin |
| mom_run_3plus | 5 | 49 | 12.24 | -8.70 | -9.59 | 50.00 | -8.81 | 53.49 | -0.77 |  | too thin |
| score_70 | 5 | 51 | 13.73 | -7.61 | -5.93 | 57.14 | -6.02 | 56.82 | 0.09 |  | too thin |
| score_85 | 7 | 52 | 17.31 | -8.23 | -1.80 | 66.67 | -6.62 | 55.81 | 4.81 |  | too thin |
| score_92 | 5 | 45 | 20.00 | -10.79 | -0.90 | 66.67 | -9.17 | 50.00 | 8.26 |  | too thin |
| score_setup_70 | 6 | 51 | 17.65 | -8.48 | -6.85 | 55.56 | -4.78 | 59.52 | -2.07 |  | too thin |
| screener_top5 | 6 | 50 | 18.00 | -6.51 | -6.85 | 55.56 | -5.68 | 58.54 | -1.17 |  | too thin |
| time_0945-1030 | 10 | 48 | 47.92 | -13.59 | -14.03 | 43.48 | -20.10 | 36.00 | 6.07 | 0.26 | too thin |
| time_1030-1130 | 5 | 53 | 9.43 | -7.42 | 3.92 | 80.00 | -2.58 | 64.58 | 6.50 |  | too thin |
| time_1130-1300 | 3 | 49 | 6.12 | -6.26 | -14.59 | 33.33 | -7.74 | 58.70 | -6.85 |  | too thin |
| time_1300-1500 | 7 | 49 | 22.45 | -0.02 | -6.42 | 63.64 | 0.91 | 73.68 | -7.33 |  | too thin |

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
| ALL signals (unique) | 11 | 559 | 17.35 | -6.90 | -5.95 | 56.70 | -6.56 | 55.63 | 0.61 | 0.87 | no gain |
| control_random | 4 | 54 | 14.81 | -9.66 | 8.95 | 87.50 | -8.36 | 50.00 | 17.31 |  | too thin |
| control_random_hiatr | 3 | 52 | 7.69 | -11.15 | -23.25 | 25.00 | -5.72 | 56.25 | -17.52 |  | too thin |
| dot_compressing_black | 7 | 53 | 18.87 | -3.11 | -3.41 | 60.00 | -6.86 | 58.14 | 3.45 |  | too thin |
| dot_compressing_hot | 7 | 50 | 22.00 | -11.31 | 2.71 | 72.73 | -8.41 | 51.28 | 11.12 |  | too thin |
| dot_fire_after_black | 1 | 14 | 7.14 | -0.58 | 15.00 | 100.00 | -5.81 | 53.85 | 20.81 |  | too thin |
| dot_fire_after_hot | 4 | 51 | 7.84 | -10.44 | -9.76 | 50.00 | -14.23 | 38.30 | 4.47 |  | too thin |
| hot_fire_hiatr | 1 | 44 | 4.55 | -12.74 | -9.99 | 50.00 | -11.29 | 47.62 | 1.30 |  | too thin |
| mom_run_1 | 8 | 50 | 26.00 | -6.15 | 3.99 | 76.92 | -6.77 | 54.05 | 10.76 | 0.05 | too thin |
| mom_run_2 | 5 | 53 | 18.87 | -9.33 | -4.68 | 60.00 | -8.72 | 48.84 | 4.04 |  | too thin |
| mom_run_3plus | 5 | 51 | 11.76 | -7.59 | -7.57 | 50.00 | -10.56 | 44.44 | 2.99 |  | too thin |
| score_70 | 5 | 53 | 13.21 | -12.32 | -11.84 | 42.86 | -10.05 | 47.83 | -1.79 |  | too thin |
| score_85 | 7 | 53 | 16.98 | -9.78 | -6.43 | 55.56 | -9.41 | 47.73 | 2.98 |  | too thin |
| score_92 | 5 | 45 | 20.00 | -12.11 | -1.42 | 66.67 | -9.33 | 50.00 | 7.91 |  | too thin |
| score_setup_70 | 6 | 53 | 16.98 | -12.52 | -5.87 | 55.56 | -9.36 | 47.73 | 3.49 |  | too thin |
| screener_top5 | 6 | 53 | 16.98 | -8.46 | -0.87 | 66.67 | -7.64 | 54.55 | 6.77 |  | too thin |
| time_0945-1030 | 10 | 51 | 50.98 | -11.27 | -14.89 | 38.46 | -13.96 | 40.00 | -0.93 | 0.46 | too thin |
| time_1030-1130 | 5 | 55 | 10.91 | -8.73 | 7.88 | 83.33 | -5.19 | 59.18 | 13.06 |  | too thin |
| time_1130-1300 | 3 | 55 | 5.45 | -6.72 | 0.54 | 66.67 | -6.76 | 57.69 | 7.30 |  | too thin |
| time_1300-1500 | 8 | 52 | 25.00 | -2.70 | -8.13 | 53.85 | 2.11 | 74.36 | -10.25 | 0.25 | too thin |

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
| ALL signals (unique) | 11 | 543 | 17.13 | -5.79 | -5.20 | 53.76 | -7.72 | 49.33 | 2.52 | 0.52 | no gain |
| control_random | 4 | 53 | 15.09 | -4.24 | 8.99 | 87.50 | -9.18 | 48.89 | 18.17 |  | too thin |
| control_random_hiatr | 3 | 52 | 7.69 | -10.09 | -19.54 | 25.00 | -14.85 | 41.67 | -4.69 |  | too thin |
| dot_compressing_black | 7 | 52 | 19.23 | -5.44 | -3.37 | 50.00 | -9.94 | 45.24 | 6.57 |  | too thin |
| dot_compressing_hot | 7 | 49 | 22.45 | -8.26 | -6.37 | 54.55 | -4.39 | 52.63 | -1.99 |  | too thin |
| dot_fire_after_black | 1 | 13 | 7.69 | 1.02 | 15.00 | 100.00 | -2.27 | 50.00 | 17.27 |  | too thin |
| dot_fire_after_hot | 4 | 50 | 8.00 | -6.34 | -8.87 | 25.00 | -7.19 | 45.65 | -1.68 |  | too thin |
| hot_fire_hiatr | 1 | 42 | 4.76 | -11.86 | 3.08 | 50.00 | -14.08 | 37.50 | 17.16 |  | too thin |
| mom_run_1 | 8 | 50 | 26.00 | -1.96 | -0.55 | 61.54 | -4.82 | 51.35 | 4.27 | 0.65 | too thin |
| mom_run_2 | 5 | 53 | 18.87 | -5.20 | 0.67 | 60.00 | -6.78 | 46.51 | 7.46 |  | too thin |
| mom_run_3plus | 5 | 50 | 12.00 | -9.92 | -6.86 | 50.00 | -9.53 | 43.18 | 2.67 |  | too thin |
| score_70 | 5 | 51 | 13.73 | -7.18 | -9.52 | 42.86 | -6.84 | 47.73 | -2.68 |  | too thin |
| score_85 | 7 | 53 | 16.98 | -8.27 | -5.30 | 55.56 | -7.69 | 43.18 | 2.39 |  | too thin |
| score_92 | 5 | 45 | 20.00 | -10.66 | -4.40 | 55.56 | -7.60 | 47.22 | 3.20 |  | too thin |
| score_setup_70 | 6 | 52 | 17.31 | -7.90 | -9.42 | 44.44 | -5.59 | 48.84 | -3.83 |  | too thin |
| screener_top5 | 6 | 51 | 17.65 | -6.60 | -9.42 | 44.44 | -5.00 | 52.38 | -4.42 |  | too thin |
| time_0945-1030 | 10 | 48 | 47.92 | -15.48 | -13.16 | 43.48 | -21.28 | 28.00 | 8.12 | 0.17 | too thin |
| time_1030-1130 | 5 | 54 | 11.11 | -7.87 | 1.03 | 66.67 | -3.57 | 58.33 | 4.59 |  | too thin |
| time_1130-1300 | 3 | 52 | 5.77 | -5.31 | -30.74 | 0.00 | -5.92 | 57.14 | -24.82 |  | too thin |
| time_1300-1500 | 8 | 51 | 23.53 | 1.25 | -0.33 | 66.67 | -0.05 | 64.10 | -0.28 | 0.74 | too thin |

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
