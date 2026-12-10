# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 15 | 781 | 19.59 | -6.55 | -3.79 | 62.75 | -6.30 | 58.44 | 2.51 | 0.15 | no gain |
| control_random | 6 | 75 | 13.33 | -9.55 | 8.36 | 90.00 | -9.12 | 50.77 | 17.48 |  | too thin |
| control_random_hiatr | 6 | 72 | 12.50 | -9.19 | -9.22 | 55.56 | -6.95 | 55.56 | -2.26 |  | too thin |
| dot_compressing_black | 9 | 73 | 19.18 | -3.58 | -4.03 | 64.29 | -5.41 | 61.02 | 1.39 | 0.78 | too thin |
| dot_compressing_hot | 9 | 73 | 27.40 | -13.14 | -4.67 | 55.00 | -10.00 | 52.83 | 5.32 | 0.76 | too thin |
| dot_fire_after_black | 2 | 16 | 12.50 | 0.15 | 13.00 | 100.00 | -5.34 | 57.14 | 18.34 |  | too thin |
| dot_fire_after_hot | 6 | 72 | 11.11 | -5.54 | -9.11 | 50.00 | -8.08 | 53.12 | -1.03 |  | too thin |
| hot_fire_hiatr | 4 | 64 | 7.81 | -8.42 | -4.99 | 60.00 | -5.87 | 59.32 | 0.88 |  | too thin |
| mom_run_1 | 12 | 71 | 30.99 | -7.80 | 0.55 | 68.18 | -5.54 | 59.18 | 6.08 | 0.38 | too thin |
| mom_run_2 | 8 | 74 | 27.03 | -10.28 | -0.07 | 70.00 | -8.23 | 53.70 | 8.15 | 0.34 | too thin |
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
| ALL signals (unique) | 4 | 212 | 27.83 | -7.78 | -4.41 | 59.32 | -11.05 | 45.75 | 6.64 |  | too thin |
| control_random | 2 | 20 | 10.00 | -14.17 | 13.00 | 100.00 | -16.72 | 33.33 | 29.72 |  | too thin |
| control_random_hiatr | 3 | 20 | 25.00 | -5.17 | 2.41 | 80.00 | -22.18 | 20.00 | 24.59 |  | too thin |
| dot_compressing_black | 3 | 18 | 27.78 | -0.98 | -3.72 | 60.00 | -4.30 | 61.54 | 0.58 |  | too thin |
| dot_compressing_hot | 1 | 20 | 35.00 | -17.20 | -17.08 | 28.57 | -14.86 | 46.15 | -2.22 |  | too thin |
| dot_fire_after_black | 1 | 3 | 33.33 | -14.94 | 13.00 | 100.00 | -28.44 | 0.00 | 41.44 |  | too thin |
| dot_fire_after_hot | 2 | 19 | 21.05 | -1.59 | -7.46 | 50.00 | -0.59 | 66.67 | -6.87 |  | too thin |
| hot_fire_hiatr | 3 | 20 | 15.00 | -4.16 | -0.99 | 66.67 | -2.41 | 64.71 | 1.42 |  | too thin |
| mom_run_1 | 4 | 19 | 42.11 | -13.38 | -8.61 | 50.00 | -19.10 | 27.27 | 10.48 |  | too thin |
| mom_run_2 | 3 | 19 | 52.63 | -13.80 | -3.69 | 60.00 | -16.39 | 33.33 | 12.70 |  | too thin |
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
| ALL signals (unique) | 15 | 759 | 19.63 | -6.36 | -5.05 | 60.40 | -7.91 | 55.08 | 2.86 | 0.32 | no gain |
| control_random | 6 | 75 | 13.33 | -6.20 | 8.39 | 90.00 | -9.99 | 50.77 | 18.38 |  | too thin |
| control_random_hiatr | 6 | 72 | 12.50 | -9.16 | -6.45 | 55.56 | -12.38 | 47.62 | 5.93 |  | too thin |
| dot_compressing_black | 8 | 71 | 18.31 | -5.95 | -4.28 | 61.54 | -10.07 | 48.28 | 5.80 | 0.60 | too thin |
| dot_compressing_hot | 9 | 71 | 28.17 | -8.37 | -8.77 | 50.00 | -6.04 | 56.86 | -2.73 | 0.30 | too thin |
| dot_fire_after_black | 2 | 15 | 13.33 | -7.19 | 13.00 | 100.00 | -13.54 | 53.85 | 26.54 |  | too thin |
| dot_fire_after_hot | 6 | 67 | 10.45 | -4.89 | -4.80 | 57.14 | -5.22 | 60.00 | 0.43 |  | too thin |
| hot_fire_hiatr | 3 | 63 | 6.35 | -9.96 | -9.91 | 50.00 | -11.51 | 45.76 | 1.60 |  | too thin |
| mom_run_1 | 12 | 69 | 31.88 | -4.04 | 1.34 | 72.73 | -6.41 | 55.32 | 7.74 | 0.43 | too thin |
| mom_run_2 | 8 | 73 | 26.03 | -4.55 | -0.65 | 68.42 | -7.28 | 53.70 | 6.63 | 0.50 | too thin |
| mom_run_3plus | 7 | 71 | 11.27 | -7.25 | -8.96 | 50.00 | -6.40 | 58.73 | -2.57 |  | too thin |
| score_70 | 7 | 72 | 12.50 | -6.85 | -6.19 | 55.56 | -4.94 | 58.73 | -1.25 |  | too thin |
| score_85 | 9 | 72 | 16.67 | -7.94 | -1.45 | 66.67 | -6.47 | 56.67 | 5.02 | 0.78 | too thin |
| score_92 | 6 | 63 | 15.87 | -10.11 | -3.73 | 60.00 | -8.16 | 52.83 | 4.43 |  | too thin |
| score_setup_70 | 8 | 71 | 15.49 | -7.73 | -6.89 | 54.55 | -4.34 | 60.00 | -2.56 | 0.09 | too thin |
| screener_top5 | 8 | 69 | 15.94 | -7.26 | -6.89 | 54.55 | -5.99 | 56.90 | -0.90 | 0.06 | too thin |
| time_0945-1030 | 14 | 72 | 55.56 | -12.07 | -9.32 | 52.50 | -18.55 | 37.50 | 9.24 | 0.08 | no gain |
| time_1030-1130 | 7 | 74 | 12.16 | -5.78 | -2.22 | 66.67 | -4.29 | 61.54 | 2.07 |  | too thin |
| time_1130-1300 | 4 | 74 | 5.41 | -7.54 | -7.69 | 50.00 | -10.15 | 52.86 | 2.46 |  | too thin |
| time_1300-1500 | 11 | 70 | 22.86 | -2.69 | -9.68 | 56.25 | -0.09 | 72.22 | -9.58 | 0.13 | too thin |

## plan13 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 4 | 193 | 28.50 | -8.26 | -5.25 | 58.18 | -9.16 | 51.45 | 3.91 |  | too thin |
| control_random | 2 | 20 | 10.00 | -10.60 | 13.00 | 100.00 | -10.35 | 44.44 | 23.35 |  | too thin |
| control_random_hiatr | 3 | 20 | 25.00 | -10.64 | 4.42 | 80.00 | -16.00 | 33.33 | 20.42 |  | too thin |
| dot_compressing_black | 2 | 17 | 23.53 | -3.19 | -7.86 | 50.00 | -3.75 | 61.54 | -4.11 |  | too thin |
| dot_compressing_hot | 1 | 19 | 36.84 | -11.12 | -16.88 | 28.57 | -9.32 | 50.00 | -7.55 |  | too thin |
| dot_fire_after_black | 1 | 3 | 33.33 | -17.13 | 13.00 | 100.00 | -33.97 | 50.00 | 46.97 |  | too thin |
| dot_fire_after_hot | 2 | 14 | 21.43 | -6.00 | -0.49 | 66.67 | -4.63 | 63.64 | 4.13 |  | too thin |
| hot_fire_hiatr | 2 | 19 | 10.53 | -8.47 | -8.08 | 50.00 | -6.03 | 58.82 | -2.05 |  | too thin |
| mom_run_1 | 4 | 17 | 47.06 | -11.55 | -2.60 | 62.50 | -14.50 | 33.33 | 11.90 |  | too thin |
| mom_run_2 | 3 | 18 | 50.00 | -4.03 | -1.01 | 66.67 | -9.96 | 44.44 | 8.95 |  | too thin |
| mom_run_3plus | 2 | 16 | 12.50 | -7.21 | -7.09 | 50.00 | -3.89 | 64.29 | -3.20 |  | too thin |
| score_70 | 2 | 17 | 11.76 | -6.55 | -7.09 | 50.00 | -3.66 | 60.00 | -3.43 |  | too thin |
| score_85 | 3 | 18 | 22.22 | -9.25 | 2.96 | 75.00 | -9.88 | 50.00 | 12.84 |  | too thin |
| score_92 | 2 | 18 | 16.67 | -10.81 | -14.46 | 33.33 | -8.57 | 53.33 | -5.90 |  | too thin |
| score_setup_70 | 2 | 16 | 12.50 | -10.17 | -7.09 | 50.00 | -7.64 | 50.00 | 0.55 |  | too thin |
| screener_top5 | 2 | 14 | 14.29 | -7.85 | -7.09 | 50.00 | -4.43 | 58.33 | -2.66 |  | too thin |
| time_0945-1030 | 3 | 19 | 73.68 | -12.39 | -6.35 | 57.14 | -23.43 | 20.00 | 17.08 |  | too thin |
| time_1030-1130 | 3 | 19 | 21.05 | -5.01 | 2.13 | 75.00 | -17.70 | 33.33 | 19.82 |  | too thin |
| time_1130-1300 | 0 | 19 | 0.00 | -11.98 |  |  | -11.94 | 52.63 |  |  | too thin |
| time_1300-1500 | 3 | 15 | 33.33 | -4.88 | -16.67 | 40.00 | 4.04 | 80.00 | -20.70 |  | too thin |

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
| ALL signals (unique) | 15 | 778 | 19.41 | -7.07 | -4.11 | 59.60 | -6.60 | 54.55 | 2.49 | 0.15 | no gain |
| control_random | 6 | 75 | 13.33 | -10.80 | 10.16 | 90.00 | -9.84 | 46.15 | 20.00 |  | too thin |
| control_random_hiatr | 6 | 72 | 12.50 | -9.42 | -8.11 | 55.56 | -7.94 | 50.79 | -0.17 |  | too thin |
| dot_compressing_black | 8 | 72 | 18.06 | -4.86 | -5.90 | 53.85 | -7.37 | 54.24 | 1.46 | 0.80 | too thin |
| dot_compressing_hot | 9 | 73 | 27.40 | -12.69 | -2.79 | 60.00 | -10.14 | 49.06 | 7.35 | 0.41 | too thin |
| dot_fire_after_black | 2 | 16 | 12.50 | -1.35 | 15.00 | 100.00 | -7.43 | 50.00 | 22.43 |  | too thin |
| dot_fire_after_hot | 6 | 71 | 11.27 | -8.57 | -8.11 | 50.00 | -9.39 | 47.62 | 1.28 |  | too thin |
| hot_fire_hiatr | 3 | 63 | 6.35 | -12.49 | -8.49 | 50.00 | -6.78 | 55.93 | -1.71 |  | too thin |
| mom_run_1 | 12 | 71 | 30.99 | -7.99 | 2.37 | 72.73 | -7.05 | 53.06 | 9.42 | 0.08 | too thin |
| mom_run_2 | 8 | 74 | 27.03 | -9.70 | -3.59 | 60.00 | -9.11 | 48.15 | 5.53 | 0.69 | too thin |
| mom_run_3plus | 7 | 75 | 12.00 | -8.60 | -9.63 | 44.44 | -6.59 | 53.03 | -3.04 |  | too thin |
| score_70 | 7 | 75 | 13.33 | -11.76 | -12.41 | 40.00 | -8.63 | 50.77 | -3.78 |  | too thin |
| score_85 | 9 | 74 | 16.22 | -9.75 | -4.70 | 58.33 | -8.51 | 50.00 | 3.81 | 0.93 | too thin |
| score_92 | 6 | 63 | 15.87 | -10.29 | -4.17 | 60.00 | -7.93 | 52.83 | 3.75 |  | too thin |
| score_setup_70 | 8 | 75 | 16.00 | -12.24 | -7.84 | 50.00 | -8.48 | 49.21 | 0.64 | 0.50 | too thin |
| screener_top5 | 8 | 75 | 16.00 | -9.99 | -4.09 | 58.33 | -7.76 | 52.38 | 3.67 | 0.57 | too thin |
| time_0945-1030 | 14 | 73 | 54.79 | -10.28 | -8.90 | 50.00 | -14.46 | 36.36 | 5.56 | 0.29 | no gain |
| time_1030-1130 | 7 | 74 | 12.16 | -5.61 | 5.41 | 77.78 | -4.37 | 60.00 | 9.77 |  | too thin |
| time_1130-1300 | 4 | 75 | 5.33 | -6.95 | 4.15 | 75.00 | -7.26 | 54.93 | 11.41 |  | too thin |
| time_1300-1500 | 11 | 75 | 21.33 | -2.04 | -3.80 | 62.50 | 1.50 | 71.19 | -5.30 | 0.30 | too thin |

## plan15 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 4 | 209 | 27.27 | -9.68 | -4.69 | 56.14 | -10.74 | 43.42 | 6.05 |  | too thin |
| control_random | 2 | 20 | 10.00 | -17.90 | 15.00 | 100.00 | -18.45 | 27.78 | 33.45 |  | too thin |
| control_random_hiatr | 3 | 20 | 25.00 | -6.38 | 4.01 | 80.00 | -24.71 | 13.33 | 28.72 |  | too thin |
| dot_compressing_black | 2 | 17 | 23.53 | -6.47 | -6.90 | 50.00 | -6.39 | 53.85 | -0.51 |  | too thin |
| dot_compressing_hot | 1 | 20 | 35.00 | -16.50 | -16.51 | 28.57 | -13.93 | 46.15 | -2.58 |  | too thin |
| dot_fire_after_black | 1 | 3 | 33.33 | -14.28 | 15.00 | 100.00 | -28.44 | 0.00 | 43.44 |  | too thin |
| dot_fire_after_hot | 2 | 18 | 22.22 | -5.13 | -6.46 | 50.00 | 0.40 | 64.29 | -6.86 |  | too thin |
| hot_fire_hiatr | 2 | 19 | 10.53 | -10.60 | -6.99 | 50.00 | -1.12 | 64.71 | -5.87 |  | too thin |
| mom_run_1 | 4 | 19 | 42.11 | -12.58 | -7.61 | 50.00 | -18.55 | 27.27 | 10.94 |  | too thin |
| mom_run_2 | 3 | 19 | 52.63 | -13.00 | -2.49 | 60.00 | -15.72 | 33.33 | 13.23 |  | too thin |
| mom_run_3plus | 2 | 20 | 15.00 | -9.63 | -13.74 | 33.33 | -3.71 | 58.82 | -10.03 |  | too thin |
| score_70 | 2 | 20 | 15.00 | -12.16 | -13.74 | 33.33 | -10.37 | 47.06 | -3.37 |  | too thin |
| score_85 | 3 | 20 | 20.00 | -7.91 | 4.12 | 75.00 | -8.84 | 50.00 | 12.96 |  | too thin |
| score_92 | 2 | 18 | 16.67 | -8.38 | 0.34 | 66.67 | -7.47 | 53.33 | 7.82 |  | too thin |
| score_setup_70 | 2 | 20 | 15.00 | -13.36 | -13.74 | 33.33 | -11.40 | 41.18 | -2.35 |  | too thin |
| screener_top5 | 2 | 20 | 15.00 | -11.00 | -13.74 | 33.33 | -8.67 | 47.06 | -5.07 |  | too thin |
| time_0945-1030 | 3 | 20 | 70.00 | -14.27 | -7.61 | 50.00 | -18.70 | 16.67 | 11.09 |  | too thin |
| time_1030-1130 | 3 | 19 | 21.05 | -4.44 | 4.10 | 75.00 | -12.22 | 40.00 | 16.31 |  | too thin |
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
| ALL signals (unique) | 15 | 774 | 19.51 | -6.17 | -4.68 | 55.63 | -7.46 | 49.60 | 2.78 | 0.27 | no gain |
| control_random | 6 | 75 | 13.33 | -5.85 | 10.19 | 90.00 | -8.06 | 49.23 | 18.25 |  | too thin |
| control_random_hiatr | 6 | 72 | 12.50 | -9.09 | -5.34 | 55.56 | -13.53 | 42.86 | 8.19 |  | too thin |
| dot_compressing_black | 8 | 72 | 18.06 | -5.45 | -5.86 | 46.15 | -9.64 | 42.37 | 3.78 | 0.83 | too thin |
| dot_compressing_hot | 9 | 73 | 27.40 | -9.24 | -10.49 | 45.00 | -4.96 | 50.94 | -5.53 | 0.24 | too thin |
| dot_fire_after_black | 2 | 16 | 12.50 | -2.13 | 15.00 | 100.00 | -6.65 | 50.00 | 21.65 |  | too thin |
| dot_fire_after_hot | 6 | 70 | 11.43 | -5.95 | -6.11 | 37.50 | -6.51 | 48.39 | 0.40 |  | too thin |
| hot_fire_hiatr | 3 | 63 | 6.35 | -10.04 | -2.00 | 50.00 | -11.92 | 44.07 | 9.92 |  | too thin |
| mom_run_1 | 12 | 71 | 30.99 | -5.49 | -3.00 | 59.09 | -5.40 | 48.98 | 2.40 | 0.82 | too thin |
| mom_run_2 | 8 | 74 | 27.03 | -5.87 | -0.25 | 60.00 | -6.56 | 48.15 | 6.32 | 0.72 | too thin |
| mom_run_3plus | 7 | 75 | 12.00 | -8.39 | -7.70 | 44.44 | -8.34 | 46.97 | 0.64 |  | too thin |
| score_70 | 7 | 75 | 13.33 | -6.77 | -9.47 | 40.00 | -5.86 | 50.77 | -3.61 |  | too thin |
| score_85 | 9 | 74 | 16.22 | -8.09 | -3.74 | 58.33 | -8.02 | 45.16 | 4.28 | 0.87 | too thin |
| score_92 | 6 | 63 | 15.87 | -10.37 | -6.88 | 50.00 | -6.72 | 50.94 | -0.16 |  | too thin |
| score_setup_70 | 8 | 75 | 16.00 | -7.84 | -9.40 | 41.67 | -5.63 | 49.21 | -3.78 | 0.19 | too thin |
| screener_top5 | 8 | 74 | 16.22 | -7.16 | -9.40 | 41.67 | -5.29 | 50.00 | -4.11 | 0.10 | too thin |
| time_0945-1030 | 14 | 73 | 54.79 | -13.20 | -8.90 | 52.50 | -18.84 | 30.30 | 9.94 | 0.08 | no gain |
| time_1030-1130 | 7 | 73 | 12.33 | -6.26 | 0.63 | 66.67 | -5.05 | 56.25 | 5.69 |  | too thin |
| time_1130-1300 | 4 | 74 | 5.41 | -6.95 | -19.30 | 25.00 | -8.04 | 54.29 | -11.26 |  | too thin |
| time_1300-1500 | 11 | 74 | 21.62 | -0.29 | -2.14 | 62.50 | 0.88 | 63.79 | -3.02 | 0.33 | too thin |

## plan15 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 4 | 205 | 27.80 | -8.90 | -4.82 | 56.14 | -9.55 | 45.27 | 4.73 |  | too thin |
| control_random | 2 | 20 | 10.00 | -12.29 | 15.00 | 100.00 | -9.00 | 44.44 | 24.00 |  | too thin |
| control_random_hiatr | 3 | 20 | 25.00 | -9.74 | 6.02 | 80.00 | -15.33 | 33.33 | 21.35 |  | too thin |
| dot_compressing_black | 2 | 17 | 23.53 | -2.18 | -6.86 | 50.00 | -3.28 | 53.85 | -3.58 |  | too thin |
| dot_compressing_hot | 1 | 20 | 35.00 | -13.35 | -17.87 | 28.57 | -7.24 | 46.15 | -10.63 |  | too thin |
| dot_fire_after_black | 1 | 3 | 33.33 | -15.80 | 15.00 | 100.00 | -32.97 | 50.00 | 47.97 |  | too thin |
| dot_fire_after_hot | 2 | 17 | 23.53 | -8.47 | -3.35 | 50.00 | -8.74 | 46.15 | 5.39 |  | too thin |
| hot_fire_hiatr | 2 | 19 | 10.53 | -7.31 | -7.08 | 50.00 | -9.46 | 52.94 | 2.38 |  | too thin |
| mom_run_1 | 4 | 19 | 42.11 | -15.98 | -8.95 | 50.00 | -14.60 | 27.27 | 5.65 |  | too thin |
| mom_run_2 | 3 | 19 | 52.63 | -7.92 | -1.17 | 60.00 | -9.07 | 44.44 | 7.91 |  | too thin |
| mom_run_3plus | 2 | 20 | 15.00 | -7.77 | -9.37 | 33.33 | -9.20 | 47.06 | -0.16 |  | too thin |
| score_70 | 2 | 20 | 15.00 | -7.68 | -9.37 | 33.33 | -5.55 | 52.94 | -3.81 |  | too thin |
| score_85 | 3 | 20 | 20.00 | -8.73 | 4.46 | 75.00 | -11.51 | 43.75 | 15.96 |  | too thin |
| score_92 | 2 | 18 | 16.67 | -10.54 | -13.80 | 33.33 | -7.50 | 53.33 | -6.30 |  | too thin |
| score_setup_70 | 2 | 20 | 15.00 | -11.07 | -9.37 | 33.33 | -9.10 | 41.18 | -0.27 |  | too thin |
| screener_top5 | 2 | 19 | 15.79 | -9.24 | -9.37 | 33.33 | -6.86 | 43.75 | -2.50 |  | too thin |
| time_0945-1030 | 3 | 20 | 70.00 | -12.36 | -3.76 | 64.29 | -19.94 | 16.67 | 16.19 |  | too thin |
| time_1030-1130 | 3 | 18 | 22.22 | -5.83 | 3.63 | 75.00 | -19.32 | 28.57 | 22.94 |  | too thin |
| time_1130-1300 | 0 | 19 | 0.00 | -13.19 |  |  | -13.42 | 47.37 |  |  | too thin |
| time_1300-1500 | 3 | 19 | 26.32 | -3.28 | -11.63 | 40.00 | 5.07 | 64.29 | -16.70 |  | too thin |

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
