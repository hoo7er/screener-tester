# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 21 | 1028 | 20.33 | -6.06 | -4.03 | 62.68 | -6.09 | 58.73 | 2.06 | 0.21 | no gain |
| control_random | 9 | 101 | 14.85 | -9.57 | 7.09 | 86.67 | -7.55 | 54.65 | 14.63 | 0.12 | too thin |
| control_random_hiatr | 7 | 97 | 12.37 | -7.05 | -10.69 | 50.00 | -6.29 | 56.47 | -4.40 |  | too thin |
| dot_compressing_black | 12 | 97 | 22.68 | -2.32 | 0.19 | 72.73 | -6.04 | 60.00 | 6.23 | 0.45 | too thin |
| dot_compressing_hot | 13 | 98 | 31.63 | -13.07 | -6.83 | 51.61 | -8.61 | 55.22 | 1.78 | 0.75 | no gain |
| dot_fire_after_black | 3 | 23 | 13.04 | -5.42 | -1.58 | 66.67 | -7.27 | 55.00 | 5.69 |  | too thin |
| dot_fire_after_hot | 8 | 97 | 10.31 | -5.98 | -9.92 | 50.00 | -7.29 | 55.17 | -2.63 | 0.72 | too thin |
| hot_fire_hiatr | 6 | 87 | 8.05 | -7.21 | -12.98 | 42.86 | -6.95 | 56.25 | -6.03 |  | too thin |
| mom_run_1 | 17 | 97 | 34.02 | -8.81 | -4.07 | 60.61 | -6.61 | 56.25 | 2.54 | 0.92 | no gain |
| mom_run_2 | 11 | 99 | 25.25 | -9.31 | -0.64 | 72.00 | -8.98 | 51.35 | 8.34 | 0.38 | too thin |
| mom_run_3plus | 9 | 100 | 11.00 | -7.99 | -14.84 | 36.36 | -7.50 | 55.06 | -7.34 | 0.29 | too thin |
| score_70 | 12 | 102 | 17.65 | -10.19 | -16.01 | 33.33 | -9.41 | 51.19 | -6.60 | 0.19 | too thin |
| score_85 | 13 | 100 | 18.00 | -7.28 | -9.31 | 50.00 | -8.66 | 52.44 | -0.66 | 0.31 | too thin |
| score_92 | 8 | 84 | 14.29 | -8.08 | -2.31 | 66.67 | -6.56 | 58.33 | 4.25 | 0.80 | too thin |
| score_setup_70 | 12 | 102 | 18.63 | -10.48 | -14.48 | 36.84 | -8.87 | 51.81 | -5.62 | 0.03 | too thin |
| screener_top5 | 13 | 102 | 18.63 | -8.71 | -10.11 | 47.37 | -9.30 | 51.81 | -0.82 | 0.64 | too thin |
| time_0945-1030 | 18 | 98 | 56.12 | -7.14 | -6.16 | 58.18 | -12.84 | 41.86 | 6.68 | 0.30 | no gain |
| time_1030-1130 | 8 | 101 | 10.89 | -6.67 | 0.98 | 72.73 | -2.84 | 65.56 | 3.82 | 0.16 | too thin |
| time_1130-1300 | 6 | 97 | 7.22 | -6.11 | 1.21 | 71.43 | -7.65 | 56.67 | 8.87 |  | too thin |
| time_1300-1500 | 12 | 97 | 18.56 | -1.30 | -3.04 | 66.67 | 1.86 | 78.48 | -4.90 | 0.34 | too thin |

## plan13 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 7 | 371 | 25.34 | -5.00 | -2.87 | 64.89 | -6.62 | 56.32 | 3.74 |  | too thin |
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
| time_1300-1500 | 4 | 35 | 17.14 | -2.24 | -0.53 | 66.67 | 2.84 | 79.31 | -3.37 |  | too thin |

## plan13 / profile A / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 27 | 1338 | 19.51 | -5.96 | -5.89 | 60.15 | -5.53 | 62.21 | -0.36 | 0.75 | replay (not scored) |
| control_random | 13 | 131 | 12.98 | -5.43 | -7.73 | 52.94 | -2.99 | 65.79 | -4.74 | 0.05 | replay (not scored) |
| control_random_hiatr | 12 | 126 | 13.49 | -6.25 | -6.19 | 58.82 | -6.08 | 57.80 | -0.11 | 0.99 | replay (not scored) |
| dot_compressing_black | 21 | 131 | 25.19 | -5.34 | -9.28 | 54.55 | -2.81 | 66.33 | -6.47 | 0.34 | replay (not scored) |
| dot_compressing_hot | 24 | 127 | 36.22 | -4.21 | -1.69 | 67.39 | -6.54 | 60.49 | 4.85 | 0.69 | replay (not scored) |
| dot_fire_after_black | 1 | 27 | 3.70 | -8.18 | -29.99 | 0.00 | -7.71 | 53.85 | -22.28 |  | replay (not scored) |
| dot_fire_after_hot | 10 | 130 | 10.00 | -2.95 | -9.01 | 53.85 | -5.59 | 60.68 | -3.42 | 0.11 | replay (not scored) |
| hot_fire_hiatr | 8 | 111 | 8.11 | -4.78 | 8.13 | 88.89 | -4.99 | 62.75 | 13.12 | 0.10 | replay (not scored) |
| mom_run_1 | 25 | 121 | 36.36 | -5.38 | -4.99 | 61.36 | -4.14 | 64.94 | -0.85 | 0.82 | replay (not scored) |
| mom_run_2 | 17 | 128 | 19.53 | -8.49 | 2.52 | 76.00 | -11.53 | 54.37 | 14.05 | 0.00 | replay (not scored) |
| mom_run_3plus | 14 | 129 | 16.28 | -0.42 | -6.38 | 61.90 | -3.27 | 67.59 | -3.10 | 0.27 | replay (not scored) |
| score_70 | 17 | 128 | 25.00 | -2.78 | -3.06 | 65.62 | -6.68 | 60.42 | 3.62 | 0.35 | replay (not scored) |
| score_85 | 16 | 127 | 22.05 | -2.02 | -3.97 | 64.29 | -4.17 | 64.65 | 0.20 | 0.22 | replay (not scored) |
| score_92 | 11 | 90 | 15.56 | -1.08 | 7.04 | 85.71 | -1.12 | 69.74 | 8.16 | 0.08 | replay (not scored) |
| score_setup_70 | 16 | 128 | 22.66 | -3.30 | -4.59 | 62.07 | -7.20 | 59.60 | 2.61 | 0.45 | replay (not scored) |
| screener_top5 | 19 | 128 | 28.91 | 0.46 | -2.73 | 64.86 | -5.09 | 63.74 | 2.36 | 0.70 | replay (not scored) |
| time_0945-1030 | 19 | 129 | 41.09 | -3.12 | -3.79 | 60.38 | 1.03 | 75.00 | -4.81 | 0.44 | replay (not scored) |
| time_1030-1130 | 7 | 133 | 6.77 | -4.58 | -16.41 | 33.33 | -3.07 | 68.55 | -13.35 |  | replay (not scored) |
| time_1130-1300 | 15 | 127 | 18.11 | -7.89 | -9.00 | 56.52 | -6.25 | 58.65 | -2.74 | 0.28 | replay (not scored) |
| time_1300-1500 | 18 | 131 | 19.85 | -12.13 | -15.98 | 50.00 | -11.07 | 53.33 | -4.92 | 0.80 | replay (not scored) |

## plan13 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 21 | 1012 | 20.36 | -6.64 | -4.32 | 62.62 | -7.60 | 55.21 | 3.28 | 0.22 | no gain |
| control_random | 9 | 99 | 14.14 | -5.15 | 9.71 | 92.86 | -9.04 | 52.94 | 18.75 | 0.16 | too thin |
| control_random_hiatr | 7 | 95 | 12.63 | -8.20 | -6.80 | 58.33 | -9.80 | 51.81 | 3.00 |  | too thin |
| dot_compressing_black | 12 | 97 | 22.68 | -4.84 | 0.90 | 72.73 | -9.57 | 49.33 | 10.47 | 0.28 | too thin |
| dot_compressing_hot | 13 | 95 | 30.53 | -10.40 | -8.67 | 51.72 | -5.69 | 57.58 | -2.98 | 0.51 | too thin |
| dot_fire_after_black | 3 | 23 | 13.04 | -8.45 | -1.17 | 66.67 | -9.70 | 55.00 | 8.52 |  | too thin |
| dot_fire_after_hot | 8 | 95 | 10.53 | -5.39 | -8.29 | 50.00 | -5.08 | 58.82 | -3.21 | 0.89 | too thin |
| hot_fire_hiatr | 6 | 85 | 8.24 | -7.66 | -6.87 | 57.14 | -9.34 | 50.00 | 2.47 |  | too thin |
| mom_run_1 | 17 | 95 | 33.68 | -7.97 | -3.78 | 65.62 | -9.05 | 49.21 | 5.27 | 0.96 | no gain |
| mom_run_2 | 11 | 98 | 25.51 | -7.27 | 0.47 | 72.00 | -9.54 | 47.95 | 10.01 | 0.37 | too thin |
| mom_run_3plus | 8 | 97 | 10.31 | -7.25 | -13.40 | 40.00 | -6.78 | 56.32 | -6.62 | 0.36 | too thin |
| score_70 | 12 | 99 | 16.16 | -8.92 | -9.81 | 50.00 | -5.90 | 55.42 | -3.91 | 0.34 | too thin |
| score_85 | 12 | 97 | 17.53 | -9.42 | -4.15 | 64.71 | -6.51 | 55.00 | 2.36 | 0.95 | too thin |
| score_92 | 8 | 81 | 14.81 | -8.28 | -0.94 | 66.67 | -7.06 | 55.07 | 6.12 | 0.44 | too thin |
| score_setup_70 | 12 | 98 | 17.35 | -9.76 | -11.18 | 47.06 | -5.81 | 55.56 | -5.37 | 0.20 | too thin |
| screener_top5 | 12 | 99 | 18.18 | -7.29 | -8.75 | 50.00 | -6.55 | 54.32 | -2.19 | 0.42 | too thin |
| time_0945-1030 | 18 | 95 | 57.89 | -9.83 | -7.07 | 56.36 | -15.50 | 42.50 | 8.42 | 0.07 | no gain |
| time_1030-1130 | 8 | 97 | 11.34 | -5.29 | -3.70 | 63.64 | -4.80 | 60.47 | 1.10 | 0.29 | too thin |
| time_1130-1300 | 6 | 96 | 6.25 | -7.63 | -0.79 | 66.67 | -10.28 | 52.22 | 9.49 |  | too thin |
| time_1300-1500 | 12 | 97 | 18.56 | -3.23 | -7.16 | 61.11 | -0.43 | 72.15 | -6.73 | 0.42 | too thin |

## plan13 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 7 | 371 | 25.34 | -7.19 | -3.37 | 64.89 | -6.35 | 57.40 | 2.98 |  | too thin |
| control_random | 4 | 35 | 14.29 | -4.10 | 13.00 | 100.00 | -4.08 | 60.00 | 17.08 |  | too thin |
| control_random_hiatr | 4 | 35 | 22.86 | -7.46 | -0.17 | 75.00 | -6.28 | 55.56 | 6.10 |  | too thin |
| dot_compressing_black | 5 | 33 | 30.30 | 0.46 | 0.49 | 70.00 | -0.58 | 69.57 | 1.07 |  | too thin |
| dot_compressing_hot | 3 | 35 | 34.29 | -12.35 | -9.64 | 50.00 | -2.74 | 65.22 | -6.90 |  | too thin |
| dot_fire_after_black | 1 | 8 | 12.50 | -8.76 | 13.00 | 100.00 | -6.56 | 71.43 | 19.56 |  | too thin |
| dot_fire_after_hot | 4 | 35 | 17.14 | -6.17 | -8.47 | 50.00 | -4.85 | 58.62 | -3.61 |  | too thin |
| hot_fire_hiatr | 4 | 34 | 11.76 | -3.02 | -9.40 | 50.00 | -2.00 | 66.67 | -7.40 |  | too thin |
| mom_run_1 | 7 | 35 | 42.86 | -14.35 | -8.41 | 60.00 | -12.46 | 40.00 | 4.04 |  | too thin |
| mom_run_2 | 5 | 35 | 40.00 | -8.12 | 0.15 | 71.43 | -9.49 | 47.62 | 9.64 |  | too thin |
| mom_run_3plus | 3 | 35 | 11.43 | -7.36 | -19.12 | 25.00 | -6.59 | 54.84 | -12.53 |  | too thin |
| score_70 | 4 | 35 | 17.14 | -10.70 | -18.83 | 33.33 | -5.20 | 55.17 | -13.63 |  | too thin |
| score_85 | 5 | 35 | 22.86 | -13.27 | -6.79 | 62.50 | -7.45 | 51.85 | 0.66 |  | too thin |
| score_92 | 3 | 31 | 12.90 | -7.36 | -7.60 | 50.00 | -5.52 | 59.26 | -2.08 |  | too thin |
| score_setup_70 | 4 | 35 | 17.14 | -13.15 | -18.83 | 33.33 | -8.10 | 48.28 | -10.73 |  | too thin |
| screener_top5 | 4 | 35 | 14.29 | -7.95 | -12.70 | 40.00 | -6.09 | 53.33 | -6.61 |  | too thin |
| time_0945-1030 | 6 | 35 | 71.43 | -5.63 | -1.18 | 68.00 | -18.23 | 30.00 | 17.04 |  | too thin |
| time_1030-1130 | 3 | 35 | 11.43 | -2.44 | 2.13 | 75.00 | -10.85 | 48.39 | 12.98 |  | too thin |
| time_1130-1300 | 1 | 35 | 2.86 | -10.54 | 13.00 | 100.00 | -10.83 | 52.94 | 23.83 |  | too thin |
| time_1300-1500 | 4 | 35 | 17.14 | -7.08 | -11.72 | 50.00 | -0.63 | 72.41 | -11.09 |  | too thin |

## plan13 / profile B / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 27 | 1338 | 19.51 | -6.26 | -6.73 | 58.62 | -6.69 | 59.05 | -0.04 | 0.96 | replay (not scored) |
| control_random | 13 | 131 | 12.98 | -4.64 | -12.20 | 41.18 | -4.27 | 62.28 | -7.93 | 0.00 | replay (not scored) |
| control_random_hiatr | 12 | 126 | 13.49 | -7.85 | -5.32 | 64.71 | -8.61 | 54.13 | 3.28 | 0.67 | replay (not scored) |
| dot_compressing_black | 21 | 131 | 25.19 | -5.16 | -7.73 | 54.55 | -6.66 | 59.18 | -1.07 | 0.93 | replay (not scored) |
| dot_compressing_hot | 24 | 127 | 36.22 | -6.31 | -3.38 | 65.22 | -8.02 | 56.79 | 4.63 | 0.76 | replay (not scored) |
| dot_fire_after_black | 1 | 27 | 3.70 | -7.94 | -27.67 | 0.00 | -5.39 | 61.54 | -22.28 |  | replay (not scored) |
| dot_fire_after_hot | 10 | 130 | 10.00 | -4.49 | -11.45 | 46.15 | -3.54 | 64.10 | -7.90 | 0.05 | replay (not scored) |
| hot_fire_hiatr | 8 | 111 | 8.11 | -4.80 | 6.80 | 88.89 | -6.71 | 56.86 | 13.51 | 0.19 | replay (not scored) |
| mom_run_1 | 25 | 121 | 36.36 | -5.70 | -8.61 | 54.55 | -6.11 | 59.74 | -2.50 | 0.91 | replay (not scored) |
| mom_run_2 | 17 | 128 | 19.53 | -8.45 | -3.53 | 64.00 | -7.74 | 55.34 | 4.21 | 0.30 | replay (not scored) |
| mom_run_3plus | 14 | 129 | 16.28 | -1.45 | -6.08 | 57.14 | -2.88 | 67.59 | -3.20 | 0.18 | replay (not scored) |
| score_70 | 17 | 128 | 25.00 | -5.39 | -2.75 | 65.62 | -5.04 | 62.50 | 2.28 | 0.29 | replay (not scored) |
| score_85 | 16 | 127 | 22.05 | -3.84 | -8.35 | 53.57 | -0.89 | 70.71 | -7.46 | 0.42 | replay (not scored) |
| score_92 | 11 | 90 | 15.56 | -0.96 | 6.97 | 85.71 | -1.86 | 67.11 | 8.84 | 0.25 | replay (not scored) |
| score_setup_70 | 16 | 128 | 22.66 | -5.19 | -5.16 | 62.07 | -5.16 | 61.62 | 0.00 | 0.67 | replay (not scored) |
| screener_top5 | 19 | 128 | 28.91 | -2.11 | -6.12 | 56.76 | -2.94 | 64.84 | -3.18 | 0.17 | replay (not scored) |
| time_0945-1030 | 19 | 129 | 41.09 | -6.18 | -4.11 | 67.92 | -2.02 | 71.05 | -2.08 | 0.92 | replay (not scored) |
| time_1030-1130 | 7 | 133 | 6.77 | -6.15 | -11.31 | 44.44 | -4.27 | 62.10 | -7.04 |  | replay (not scored) |
| time_1130-1300 | 15 | 127 | 18.11 | -6.96 | -4.34 | 60.87 | -7.51 | 57.69 | 3.17 | 0.86 | replay (not scored) |
| time_1300-1500 | 18 | 131 | 19.85 | -11.38 | -18.34 | 38.46 | -13.54 | 48.57 | -4.80 | 0.45 | replay (not scored) |

## plan15 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 21 | 1028 | 20.33 | -6.76 | -3.81 | 60.77 | -6.13 | 55.31 | 2.32 | 0.16 | no gain |
| control_random | 9 | 101 | 14.85 | -10.63 | 8.82 | 86.67 | -8.27 | 50.00 | 17.09 | 0.09 | too thin |
| control_random_hiatr | 7 | 97 | 12.37 | -8.49 | -9.69 | 50.00 | -6.71 | 52.94 | -2.97 |  | too thin |
| dot_compressing_black | 12 | 97 | 22.68 | -2.63 | -0.01 | 68.18 | -7.34 | 54.67 | 7.33 | 0.45 | too thin |
| dot_compressing_hot | 13 | 98 | 31.63 | -14.20 | -5.29 | 54.84 | -8.45 | 52.24 | 3.16 | 0.42 | no gain |
| dot_fire_after_black | 3 | 23 | 13.04 | -6.17 | -0.25 | 66.67 | -8.44 | 50.00 | 8.19 |  | too thin |
| dot_fire_after_hot | 8 | 97 | 10.31 | -8.32 | -8.92 | 50.00 | -7.82 | 51.72 | -1.10 | 0.77 | too thin |
| hot_fire_hiatr | 6 | 87 | 8.05 | -9.51 | -12.12 | 42.86 | -7.38 | 53.75 | -4.74 |  | too thin |
| mom_run_1 | 17 | 97 | 34.02 | -9.93 | -2.55 | 63.64 | -7.55 | 51.56 | 5.01 | 0.58 | no gain |
| mom_run_2 | 11 | 99 | 25.25 | -11.05 | -3.12 | 64.00 | -9.38 | 47.30 | 6.26 | 0.60 | too thin |
| mom_run_3plus | 9 | 100 | 11.00 | -8.72 | -14.11 | 36.36 | -6.90 | 52.81 | -7.21 | 0.32 | too thin |
| score_70 | 12 | 102 | 17.65 | -13.22 | -15.34 | 33.33 | -9.63 | 48.81 | -5.71 | 0.35 | too thin |
| score_85 | 13 | 100 | 18.00 | -10.69 | -8.31 | 50.00 | -8.54 | 50.00 | 0.22 | 0.46 | too thin |
| score_92 | 8 | 84 | 14.29 | -8.86 | -0.98 | 66.67 | -6.73 | 55.56 | 5.75 | 0.41 | too thin |
| score_setup_70 | 12 | 102 | 18.63 | -13.99 | -13.74 | 36.84 | -9.78 | 46.99 | -3.97 | 0.22 | too thin |
| screener_top5 | 13 | 102 | 18.63 | -10.52 | -9.17 | 47.37 | -9.76 | 48.19 | 0.60 | 1.00 | too thin |
| time_0945-1030 | 18 | 98 | 56.12 | -7.52 | -6.66 | 54.55 | -11.78 | 41.86 | 5.12 | 0.46 | no gain |
| time_1030-1130 | 8 | 101 | 10.89 | -6.12 | 2.43 | 72.73 | -2.17 | 63.33 | 4.61 | 0.16 | too thin |
| time_1130-1300 | 6 | 97 | 7.22 | -6.27 | 2.64 | 71.43 | -6.67 | 55.56 | 9.31 |  | too thin |
| time_1300-1500 | 12 | 97 | 18.56 | -0.21 | -1.71 | 66.67 | 2.72 | 73.42 | -4.43 | 0.56 | too thin |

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
| ALL signals (unique) | 27 | 1338 | 19.51 | -6.37 | -5.69 | 57.85 | -5.96 | 58.22 | 0.27 | 0.82 | replay (not scored) |
| control_random | 13 | 131 | 12.98 | -5.46 | -9.30 | 47.06 | -3.92 | 60.53 | -5.38 | 0.09 | replay (not scored) |
| control_random_hiatr | 12 | 126 | 13.49 | -6.55 | -5.01 | 58.82 | -7.71 | 53.21 | 2.70 | 0.87 | replay (not scored) |
| dot_compressing_black | 21 | 131 | 25.19 | -5.73 | -6.57 | 54.55 | -4.28 | 58.16 | -2.29 | 0.78 | replay (not scored) |
| dot_compressing_hot | 24 | 127 | 36.22 | -4.57 | -1.39 | 65.22 | -6.83 | 55.56 | 5.44 | 0.75 | replay (not scored) |
| dot_fire_after_black | 1 | 27 | 3.70 | -8.03 | -29.99 | 0.00 | -7.69 | 50.00 | -22.31 |  | replay (not scored) |
| dot_fire_after_hot | 10 | 130 | 10.00 | -4.00 | -10.26 | 46.15 | -5.39 | 58.97 | -4.86 | 0.04 | replay (not scored) |
| hot_fire_hiatr | 8 | 111 | 8.11 | -4.94 | 9.91 | 88.89 | -7.87 | 54.90 | 17.78 | 0.08 | replay (not scored) |
| mom_run_1 | 25 | 121 | 36.36 | -5.15 | -6.94 | 54.55 | -4.45 | 61.04 | -2.49 | 0.96 | replay (not scored) |
| mom_run_2 | 17 | 128 | 19.53 | -8.85 | 4.04 | 76.00 | -10.41 | 52.43 | 14.45 | 0.00 | replay (not scored) |
| mom_run_3plus | 14 | 129 | 16.28 | -0.63 | -7.21 | 57.14 | -2.49 | 64.81 | -4.72 | 0.17 | replay (not scored) |
| score_70 | 17 | 128 | 25.00 | -3.55 | -4.61 | 59.38 | -7.62 | 56.25 | 3.01 | 0.41 | replay (not scored) |
| score_85 | 16 | 127 | 22.05 | -2.51 | -4.24 | 60.71 | -4.78 | 61.62 | 0.54 | 0.14 | replay (not scored) |
| score_92 | 11 | 90 | 15.56 | -0.77 | 5.65 | 78.57 | -2.63 | 64.47 | 8.27 | 0.19 | replay (not scored) |
| score_setup_70 | 16 | 128 | 22.66 | -4.08 | -6.50 | 55.17 | -8.09 | 55.56 | 1.59 | 0.53 | replay (not scored) |
| screener_top5 | 19 | 128 | 28.91 | -0.40 | -3.86 | 59.46 | -5.41 | 60.44 | 1.55 | 0.74 | replay (not scored) |
| time_0945-1030 | 19 | 129 | 41.09 | -3.39 | -3.41 | 58.49 | -0.90 | 71.05 | -2.52 | 0.76 | replay (not scored) |
| time_1030-1130 | 7 | 133 | 6.77 | -3.96 | -15.76 | 22.22 | -3.28 | 65.32 | -12.48 |  | replay (not scored) |
| time_1130-1300 | 15 | 127 | 18.11 | -8.14 | -5.21 | 60.87 | -5.62 | 57.69 | 0.41 | 0.70 | replay (not scored) |
| time_1300-1500 | 18 | 131 | 19.85 | -12.62 | -19.39 | 46.15 | -10.43 | 50.48 | -8.96 | 0.43 | replay (not scored) |

## plan15 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 21 | 1014 | 20.32 | -6.10 | -4.08 | 58.74 | -6.90 | 50.99 | 2.82 | 0.23 | no gain |
| control_random | 9 | 99 | 14.14 | -4.37 | 11.57 | 92.86 | -7.56 | 50.59 | 19.12 | 0.12 | too thin |
| control_random_hiatr | 7 | 95 | 12.63 | -7.97 | -11.50 | 50.00 | -10.49 | 48.19 | -1.01 |  | too thin |
| dot_compressing_black | 12 | 97 | 22.68 | -4.27 | -0.13 | 63.64 | -8.75 | 45.33 | 8.63 | 0.43 | too thin |
| dot_compressing_hot | 13 | 96 | 30.21 | -10.46 | -11.94 | 44.83 | -5.62 | 50.75 | -6.32 | 0.34 | too thin |
| dot_fire_after_black | 3 | 23 | 13.04 | -4.47 | 0.16 | 66.67 | -4.54 | 55.00 | 4.70 |  | too thin |
| dot_fire_after_hot | 8 | 95 | 10.53 | -5.25 | -6.83 | 40.00 | -5.64 | 51.76 | -1.19 | 0.99 | too thin |
| hot_fire_hiatr | 6 | 85 | 8.24 | -7.56 | -1.78 | 57.14 | -9.47 | 48.72 | 7.70 |  | too thin |
| mom_run_1 | 17 | 95 | 33.68 | -8.64 | -8.64 | 53.12 | -8.61 | 42.86 | -0.04 | 0.52 | no gain |
| mom_run_2 | 11 | 99 | 25.25 | -7.99 | 0.57 | 64.00 | -8.97 | 43.24 | 9.54 | 0.51 | too thin |
| mom_run_3plus | 8 | 97 | 10.31 | -7.80 | -10.37 | 40.00 | -7.39 | 49.43 | -2.98 | 0.41 | too thin |
| score_70 | 12 | 100 | 16.00 | -8.32 | -14.54 | 37.50 | -7.02 | 48.81 | -7.52 | 0.48 | too thin |
| score_85 | 12 | 97 | 17.53 | -9.30 | -9.55 | 52.94 | -7.91 | 46.25 | -1.65 | 0.91 | too thin |
| score_92 | 8 | 81 | 14.81 | -8.44 | -3.23 | 58.33 | -5.97 | 53.62 | 2.74 | 0.68 | too thin |
| score_setup_70 | 12 | 99 | 17.17 | -9.11 | -15.63 | 35.29 | -6.87 | 47.56 | -8.76 | 0.21 | too thin |
| screener_top5 | 13 | 100 | 18.00 | -6.70 | -8.92 | 44.44 | -6.09 | 48.78 | -2.83 | 0.90 | too thin |
| time_0945-1030 | 18 | 96 | 57.29 | -9.90 | -6.40 | 56.36 | -15.28 | 36.59 | 8.88 | 0.07 | no gain |
| time_1030-1130 | 8 | 97 | 11.34 | -6.02 | -1.18 | 63.64 | -5.65 | 55.81 | 4.47 | 0.10 | too thin |
| time_1130-1300 | 6 | 96 | 6.25 | -6.65 | -7.87 | 50.00 | -7.99 | 53.33 | 0.12 |  | too thin |
| time_1300-1500 | 12 | 97 | 18.56 | -0.31 | -0.24 | 66.67 | 2.16 | 67.09 | -2.40 | 0.61 | too thin |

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
| ALL signals (unique) | 27 | 1338 | 19.51 | -6.24 | -6.47 | 51.72 | -6.33 | 53.30 | -0.14 | 0.87 | replay (not scored) |
| control_random | 13 | 131 | 12.98 | -4.30 | -10.93 | 35.29 | -2.63 | 57.89 | -8.30 | 0.00 | replay (not scored) |
| control_random_hiatr | 12 | 126 | 13.49 | -6.62 | -5.76 | 58.82 | -6.99 | 55.05 | 1.23 | 0.59 | replay (not scored) |
| dot_compressing_black | 21 | 131 | 25.19 | -5.95 | -7.11 | 51.52 | -6.92 | 52.04 | -0.19 | 0.97 | replay (not scored) |
| dot_compressing_hot | 24 | 127 | 36.22 | -7.38 | -3.99 | 56.52 | -8.39 | 46.91 | 4.40 | 0.89 | replay (not scored) |
| dot_fire_after_black | 1 | 27 | 3.70 | -8.10 | -14.20 | 0.00 | -7.14 | 53.85 | -7.06 |  | replay (not scored) |
| dot_fire_after_hot | 10 | 130 | 10.00 | -4.17 | -5.34 | 46.15 | -3.58 | 56.41 | -1.76 | 0.16 | replay (not scored) |
| hot_fire_hiatr | 8 | 111 | 8.11 | -4.51 | 4.36 | 77.78 | -5.78 | 56.86 | 10.15 | 0.39 | replay (not scored) |
| mom_run_1 | 25 | 121 | 36.36 | -7.10 | -8.38 | 45.45 | -6.02 | 51.95 | -2.36 | 0.96 | replay (not scored) |
| mom_run_2 | 17 | 128 | 19.53 | -7.24 | -3.15 | 48.00 | -7.45 | 50.49 | 4.30 | 0.10 | replay (not scored) |
| mom_run_3plus | 14 | 129 | 16.28 | -1.56 | -4.93 | 57.14 | -2.74 | 59.26 | -2.19 | 0.28 | replay (not scored) |
| score_70 | 17 | 128 | 25.00 | -5.34 | -3.14 | 56.25 | -4.86 | 56.25 | 1.72 | 0.47 | replay (not scored) |
| score_85 | 16 | 127 | 22.05 | -4.66 | -7.83 | 46.43 | -2.33 | 61.62 | -5.50 | 0.77 | replay (not scored) |
| score_92 | 11 | 90 | 15.56 | -0.31 | 4.56 | 78.57 | -1.64 | 63.16 | 6.20 | 0.46 | replay (not scored) |
| score_setup_70 | 16 | 128 | 22.66 | -5.78 | -4.01 | 55.17 | -5.19 | 55.56 | 1.18 | 0.75 | replay (not scored) |
| screener_top5 | 19 | 128 | 28.91 | -2.26 | -4.61 | 56.76 | -3.40 | 56.04 | -1.21 | 0.39 | replay (not scored) |
| time_0945-1030 | 19 | 129 | 41.09 | -5.22 | -3.73 | 60.38 | -3.55 | 64.47 | -0.19 | 0.94 | replay (not scored) |
| time_1030-1130 | 7 | 133 | 6.77 | -6.75 | -14.32 | 22.22 | -4.09 | 57.26 | -10.23 |  | replay (not scored) |
| time_1130-1300 | 15 | 127 | 18.11 | -7.22 | -3.96 | 56.52 | -8.02 | 49.04 | 4.06 | 0.52 | replay (not scored) |
| time_1300-1500 | 18 | 131 | 19.85 | -11.63 | -14.64 | 42.31 | -11.61 | 42.86 | -3.03 | 0.65 | replay (not scored) |

The LITE rule (ribbon + momentum only, no squeeze condition) is in data/confirm5_summary.csv (level = lite).
