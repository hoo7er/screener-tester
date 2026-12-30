# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 28 | 1357 | 19.97 | -6.72 | -4.43 | 61.99 | -7.18 | 55.80 | 2.75 | 0.12 | no gain |
| control_random | 13 | 135 | 16.30 | -9.37 | 5.10 | 81.82 | -9.60 | 50.44 | 14.70 | 0.02 | too thin |
| control_random_hiatr | 10 | 128 | 13.28 | -8.18 | -15.05 | 47.06 | -6.93 | 55.86 | -8.12 | 0.32 | too thin |
| dot_compressing_black | 18 | 131 | 24.43 | -4.62 | -2.71 | 65.62 | -5.52 | 59.60 | 2.81 | 0.95 | no gain |
| dot_compressing_hot | 17 | 130 | 29.23 | -11.96 | -4.68 | 57.89 | -8.39 | 53.26 | 3.71 | 0.44 | no gain |
| dot_fire_after_black | 5 | 35 | 14.29 | -9.79 | -12.71 | 40.00 | -9.74 | 50.00 | -2.97 |  | too thin |
| dot_fire_after_hot | 8 | 129 | 7.75 | -6.88 | -9.92 | 50.00 | -7.91 | 54.62 | -2.01 | 0.72 | too thin |
| hot_fire_hiatr | 6 | 113 | 6.19 | -7.65 | -12.98 | 42.86 | -8.95 | 52.83 | -4.03 |  | too thin |
| mom_run_1 | 21 | 125 | 31.20 | -9.28 | -3.79 | 61.54 | -7.86 | 54.65 | 4.07 | 1.00 | no gain |
| mom_run_2 | 14 | 132 | 22.73 | -9.25 | 0.43 | 73.33 | -9.92 | 48.04 | 10.35 | 0.29 | no gain |
| mom_run_3plus | 10 | 132 | 9.09 | -8.83 | -12.52 | 41.67 | -8.17 | 52.50 | -4.35 | 0.32 | too thin |
| score_70 | 13 | 135 | 14.07 | -9.92 | -14.48 | 36.84 | -9.71 | 51.72 | -4.77 | 0.13 | too thin |
| score_85 | 14 | 131 | 14.50 | -8.16 | -8.14 | 52.63 | -10.34 | 50.00 | 2.20 | 0.49 | too thin |
| score_92 | 9 | 107 | 14.02 | -6.16 | -1.98 | 66.67 | -5.60 | 59.78 | 3.62 | 0.60 | too thin |
| score_setup_70 | 13 | 134 | 14.93 | -10.31 | -13.11 | 40.00 | -9.52 | 51.75 | -3.59 | 0.03 | too thin |
| screener_top5 | 14 | 134 | 14.93 | -8.55 | -8.96 | 50.00 | -9.26 | 52.63 | 0.30 | 0.63 | too thin |
| time_0945-1030 | 25 | 131 | 53.44 | -7.93 | -6.91 | 57.14 | -13.16 | 40.98 | 6.25 | 0.40 | no gain |
| time_1030-1130 | 9 | 132 | 9.85 | -5.19 | 2.83 | 76.92 | -3.71 | 63.87 | 6.53 | 0.12 | too thin |
| time_1130-1300 | 11 | 128 | 10.16 | -5.59 | -0.49 | 61.54 | -7.31 | 55.65 | 6.82 | 0.33 | too thin |
| time_1300-1500 | 17 | 127 | 20.47 | -3.11 | 0.03 | 73.08 | -2.01 | 70.30 | 2.04 | 0.89 | too thin |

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
| ALL signals (unique) | 22 | 1060 | 19.72 | -5.26 | -5.67 | 60.77 | -5.04 | 62.63 | -0.62 | 0.50 | replay (not scored) |
| control_random | 9 | 105 | 12.38 | -4.20 | -6.34 | 53.85 | -1.96 | 66.30 | -4.38 | 0.13 | replay (not scored) |
| control_random_hiatr | 10 | 99 | 14.14 | -4.83 | -6.52 | 57.14 | -5.81 | 58.82 | -0.71 | 0.88 | replay (not scored) |
| dot_compressing_black | 18 | 104 | 26.92 | -4.52 | -6.19 | 57.14 | -4.36 | 63.16 | -1.82 | 0.75 | replay (not scored) |
| dot_compressing_hot | 19 | 102 | 34.31 | -3.37 | -2.66 | 65.71 | -3.62 | 64.18 | 0.96 | 0.73 | replay (not scored) |
| dot_fire_after_black | 1 | 24 | 4.17 | -6.80 | -29.99 | 0.00 | -6.33 | 56.52 | -23.66 |  | replay (not scored) |
| dot_fire_after_hot | 7 | 104 | 8.65 | -1.43 | -2.17 | 66.67 | -5.17 | 62.11 | 3.00 |  | replay (not scored) |
| hot_fire_hiatr | 6 | 84 | 8.33 | -3.63 | 6.74 | 85.71 | -2.63 | 67.53 | 9.37 |  | replay (not scored) |
| mom_run_1 | 19 | 97 | 35.05 | -5.73 | -7.49 | 55.88 | -2.53 | 68.25 | -4.96 | 0.81 | replay (not scored) |
| mom_run_2 | 13 | 104 | 17.31 | -9.25 | -1.56 | 66.67 | -10.73 | 56.98 | 9.18 | 0.01 | replay (not scored) |
| mom_run_3plus | 11 | 105 | 15.24 | 0.61 | -3.27 | 68.75 | -2.89 | 67.42 | -0.38 | 0.39 | replay (not scored) |
| score_70 | 13 | 101 | 21.78 | -1.26 | -3.70 | 63.64 | -5.33 | 62.03 | 1.63 | 0.69 | replay (not scored) |
| score_85 | 12 | 101 | 18.81 | -0.32 | -4.30 | 63.16 | -2.62 | 67.07 | -1.67 | 0.66 | replay (not scored) |
| score_92 | 7 | 68 | 11.76 | -0.17 | 7.99 | 87.50 | -0.06 | 71.67 | 8.05 |  | replay (not scored) |
| score_setup_70 | 12 | 101 | 18.81 | -1.92 | -6.13 | 57.89 | -6.01 | 60.98 | -0.12 | 0.78 | replay (not scored) |
| screener_top5 | 15 | 102 | 26.47 | 1.21 | -5.23 | 59.26 | -4.39 | 65.33 | -0.84 | 0.17 | replay (not scored) |
| time_0945-1030 | 16 | 103 | 42.72 | -1.15 | -3.48 | 61.36 | 2.86 | 76.27 | -6.34 | 0.28 | replay (not scored) |
| time_1030-1130 | 5 | 101 | 4.95 | -3.67 | -13.72 | 40.00 | -2.10 | 70.83 | -11.62 |  | replay (not scored) |
| time_1130-1300 | 12 | 103 | 19.42 | -9.09 | -8.01 | 60.00 | -7.59 | 55.42 | -0.42 | 0.29 | replay (not scored) |
| time_1300-1500 | 13 | 99 | 19.19 | -10.11 | -17.60 | 52.63 | -8.21 | 56.25 | -9.40 | 0.40 | replay (not scored) |

## plan13 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 28 | 1289 | 20.17 | -6.98 | -4.86 | 61.15 | -7.98 | 54.23 | 3.12 | 0.23 | no gain |
| control_random | 12 | 128 | 16.41 | -5.71 | 4.66 | 80.95 | -8.90 | 52.34 | 13.56 | 0.07 | too thin |
| control_random_hiatr | 10 | 128 | 13.28 | -8.37 | -8.99 | 52.94 | -9.79 | 51.35 | 0.80 | 0.51 | too thin |
| dot_compressing_black | 17 | 123 | 24.39 | -6.07 | -1.42 | 66.67 | -8.99 | 50.54 | 7.57 | 0.88 | no gain |
| dot_compressing_hot | 17 | 121 | 29.75 | -10.95 | -10.42 | 50.00 | -6.41 | 55.29 | -4.01 | 0.75 | no gain |
| dot_fire_after_black | 5 | 33 | 15.15 | -11.23 | -12.13 | 40.00 | -10.87 | 50.00 | -1.26 |  | too thin |
| dot_fire_after_hot | 8 | 123 | 8.13 | -5.73 | -8.29 | 50.00 | -6.87 | 55.75 | -1.42 | 0.89 | too thin |
| hot_fire_hiatr | 6 | 111 | 6.31 | -9.41 | -6.87 | 57.14 | -11.55 | 47.12 | 4.68 |  | too thin |
| mom_run_1 | 20 | 115 | 31.30 | -7.72 | -4.17 | 63.89 | -8.58 | 50.63 | 4.41 | 0.35 | no gain |
| mom_run_2 | 13 | 121 | 23.14 | -7.03 | 0.29 | 71.43 | -10.20 | 47.31 | 10.49 | 0.32 | too thin |
| mom_run_3plus | 10 | 124 | 9.68 | -8.28 | -12.51 | 41.67 | -7.46 | 54.46 | -5.05 | 0.25 | too thin |
| score_70 | 13 | 132 | 14.39 | -8.91 | -8.43 | 52.63 | -7.55 | 53.10 | -0.87 | 0.60 | too thin |
| score_85 | 14 | 126 | 15.08 | -9.16 | -2.34 | 68.42 | -8.17 | 52.34 | 5.82 | 0.82 | too thin |
| score_92 | 9 | 104 | 14.42 | -8.09 | 1.85 | 73.33 | -8.37 | 53.93 | 10.22 | 0.30 | too thin |
| score_setup_70 | 13 | 131 | 15.27 | -10.04 | -9.66 | 50.00 | -7.88 | 52.25 | -1.78 | 0.38 | too thin |
| screener_top5 | 14 | 127 | 15.75 | -7.41 | -6.57 | 55.00 | -8.00 | 52.34 | 1.43 | 0.78 | too thin |
| time_0945-1030 | 25 | 126 | 55.56 | -9.19 | -6.47 | 57.14 | -16.08 | 39.29 | 9.61 | 0.02 | better than unconfirmed, still negative |
| time_1030-1130 | 9 | 125 | 9.60 | -4.69 | -2.31 | 66.67 | -4.11 | 61.95 | 1.80 | 0.27 | too thin |
| time_1130-1300 | 10 | 122 | 9.02 | -6.98 | -5.74 | 63.64 | -8.65 | 54.95 | 2.91 | 0.86 | too thin |
| time_1300-1500 | 16 | 121 | 20.66 | -4.03 | -3.57 | 68.00 | -2.65 | 67.71 | -0.92 | 0.83 | too thin |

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
| ALL signals (unique) | 22 | 1060 | 19.72 | -6.42 | -7.43 | 57.89 | -6.88 | 58.64 | -0.55 | 0.72 | replay (not scored) |
| control_random | 9 | 105 | 12.38 | -4.44 | -9.12 | 46.15 | -4.24 | 63.04 | -4.89 | 0.00 | replay (not scored) |
| control_random_hiatr | 10 | 99 | 14.14 | -6.54 | -5.55 | 64.29 | -6.44 | 56.47 | 0.89 | 0.73 | replay (not scored) |
| dot_compressing_black | 18 | 104 | 26.92 | -5.35 | -4.42 | 60.71 | -9.58 | 53.95 | 5.16 | 0.61 | replay (not scored) |
| dot_compressing_hot | 19 | 102 | 34.31 | -4.64 | -6.06 | 60.00 | -5.84 | 61.19 | -0.22 | 0.67 | replay (not scored) |
| dot_fire_after_black | 1 | 24 | 4.17 | -4.96 | -27.67 | 0.00 | -3.91 | 65.22 | -23.76 |  | replay (not scored) |
| dot_fire_after_hot | 7 | 104 | 8.65 | -5.15 | -8.68 | 55.56 | -5.11 | 61.05 | -3.56 |  | replay (not scored) |
| hot_fire_hiatr | 6 | 84 | 8.33 | -5.39 | 5.03 | 85.71 | -5.95 | 58.44 | 10.98 |  | replay (not scored) |
| mom_run_1 | 19 | 97 | 35.05 | -5.31 | -13.77 | 44.12 | -4.73 | 61.90 | -9.04 | 0.35 | replay (not scored) |
| mom_run_2 | 13 | 104 | 17.31 | -9.30 | -7.45 | 55.56 | -8.42 | 54.65 | 0.96 | 0.73 | replay (not scored) |
| mom_run_3plus | 11 | 105 | 15.24 | -1.29 | -4.21 | 62.50 | -3.70 | 65.17 | -0.51 | 0.34 | replay (not scored) |
| score_70 | 13 | 101 | 21.78 | -4.64 | -4.22 | 63.64 | -4.97 | 62.03 | 0.75 | 0.68 | replay (not scored) |
| score_85 | 12 | 101 | 18.81 | -3.34 | -11.87 | 47.37 | -1.02 | 69.51 | -10.85 | 0.26 | replay (not scored) |
| score_92 | 7 | 68 | 11.76 | -2.11 | 2.45 | 75.00 | -2.97 | 65.00 | 5.42 |  | replay (not scored) |
| score_setup_70 | 12 | 101 | 18.81 | -4.39 | -8.12 | 57.89 | -5.13 | 60.98 | -2.99 | 0.97 | replay (not scored) |
| screener_top5 | 15 | 102 | 26.47 | -1.62 | -10.19 | 48.15 | -3.20 | 64.00 | -7.00 | 0.16 | replay (not scored) |
| time_0945-1030 | 16 | 103 | 42.72 | -7.39 | -3.83 | 70.45 | -2.45 | 69.49 | -1.38 | 0.70 | replay (not scored) |
| time_1030-1130 | 5 | 101 | 4.95 | -6.55 | -13.66 | 40.00 | -3.78 | 63.54 | -9.87 |  | replay (not scored) |
| time_1130-1300 | 12 | 103 | 19.42 | -9.36 | -6.94 | 55.00 | -9.88 | 53.01 | 2.93 | 0.28 | replay (not scored) |
| time_1300-1500 | 13 | 99 | 19.19 | -9.62 | -20.97 | 36.84 | -11.59 | 52.50 | -9.38 | 0.24 | replay (not scored) |

## plan15 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 28 | 1360 | 20.00 | -7.31 | -4.03 | 59.56 | -7.13 | 52.57 | 3.10 | 0.08 | no gain |
| control_random | 13 | 135 | 16.30 | -9.64 | 6.74 | 81.82 | -9.63 | 46.90 | 16.37 | 0.02 | too thin |
| control_random_hiatr | 10 | 128 | 13.28 | -9.61 | -14.11 | 47.06 | -7.27 | 52.25 | -6.84 | 0.40 | too thin |
| dot_compressing_black | 18 | 131 | 24.43 | -4.61 | -2.51 | 62.50 | -5.96 | 56.57 | 3.45 | 0.93 | no gain |
| dot_compressing_hot | 17 | 130 | 29.23 | -12.27 | -3.49 | 57.89 | -9.34 | 47.83 | 5.85 | 0.19 | no gain |
| dot_fire_after_black | 5 | 35 | 14.29 | -10.13 | -11.91 | 40.00 | -10.25 | 46.67 | -1.66 |  | too thin |
| dot_fire_after_hot | 8 | 128 | 7.81 | -8.16 | -8.92 | 50.00 | -7.99 | 51.69 | -0.92 | 0.77 | too thin |
| hot_fire_hiatr | 6 | 111 | 6.31 | -10.15 | -12.12 | 42.86 | -9.53 | 50.00 | -2.59 |  | too thin |
| mom_run_1 | 21 | 126 | 30.95 | -9.80 | -3.50 | 61.54 | -8.56 | 48.28 | 5.06 | 0.85 | no gain |
| mom_run_2 | 14 | 133 | 22.56 | -9.60 | -1.55 | 63.33 | -9.76 | 44.66 | 8.21 | 0.40 | no gain |
| mom_run_3plus | 10 | 132 | 9.09 | -9.77 | -11.69 | 41.67 | -7.96 | 49.17 | -3.72 | 0.41 | too thin |
| score_70 | 13 | 134 | 14.18 | -12.36 | -13.74 | 36.84 | -9.61 | 49.57 | -4.13 | 0.23 | too thin |
| score_85 | 14 | 130 | 14.62 | -10.32 | -7.09 | 52.63 | -10.02 | 47.75 | 2.93 | 0.67 | too thin |
| score_92 | 9 | 107 | 14.02 | -7.75 | -0.65 | 66.67 | -6.35 | 56.52 | 5.71 | 0.30 | too thin |
| score_setup_70 | 13 | 133 | 15.04 | -12.93 | -12.31 | 40.00 | -9.94 | 47.79 | -2.37 | 0.22 | too thin |
| screener_top5 | 14 | 134 | 14.93 | -9.40 | -7.96 | 50.00 | -9.12 | 49.12 | 1.16 | 1.00 | too thin |
| time_0945-1030 | 25 | 131 | 53.44 | -8.53 | -7.08 | 54.29 | -11.71 | 40.98 | 4.63 | 0.60 | no gain |
| time_1030-1130 | 10 | 134 | 10.45 | -5.19 | 3.62 | 71.43 | -4.14 | 60.00 | 7.76 | 0.14 | too thin |
| time_1130-1300 | 11 | 129 | 10.08 | -6.20 | 1.48 | 61.54 | -6.22 | 56.03 | 7.70 | 0.24 | too thin |
| time_1300-1500 | 17 | 127 | 20.47 | -2.15 | 1.50 | 73.08 | -0.84 | 66.34 | 2.34 | 0.94 | too thin |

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
| ALL signals (unique) | 22 | 1060 | 19.72 | -5.62 | -5.87 | 58.85 | -5.51 | 58.64 | -0.36 | 0.82 | replay (not scored) |
| control_random | 9 | 105 | 12.38 | -4.02 | -8.71 | 46.15 | -2.78 | 60.87 | -5.93 | 0.10 | replay (not scored) |
| control_random_hiatr | 10 | 99 | 14.14 | -4.58 | -5.38 | 57.14 | -6.96 | 54.12 | 1.58 | 0.95 | replay (not scored) |
| dot_compressing_black | 18 | 104 | 26.92 | -5.21 | -5.04 | 57.14 | -5.91 | 55.26 | 0.86 | 0.97 | replay (not scored) |
| dot_compressing_hot | 19 | 102 | 34.31 | -3.06 | -2.72 | 62.86 | -3.87 | 59.70 | 1.16 | 0.71 | replay (not scored) |
| dot_fire_after_black | 1 | 24 | 4.17 | -6.71 | -29.99 | 0.00 | -6.40 | 52.17 | -23.60 |  | replay (not scored) |
| dot_fire_after_hot | 7 | 104 | 8.65 | -3.00 | -5.67 | 55.56 | -5.19 | 60.00 | -0.48 |  | replay (not scored) |
| hot_fire_hiatr | 6 | 84 | 8.33 | -4.21 | 8.45 | 85.71 | -5.39 | 59.74 | 13.84 |  | replay (not scored) |
| mom_run_1 | 19 | 97 | 35.05 | -5.73 | -9.12 | 52.94 | -3.13 | 63.49 | -5.99 | 0.71 | replay (not scored) |
| mom_run_2 | 13 | 104 | 17.31 | -9.43 | -0.22 | 66.67 | -9.84 | 54.65 | 9.62 | 0.02 | replay (not scored) |
| mom_run_3plus | 11 | 105 | 15.24 | 0.82 | -4.61 | 62.50 | -1.88 | 65.17 | -2.74 | 0.28 | replay (not scored) |
| score_70 | 13 | 101 | 21.78 | -1.82 | -6.58 | 54.55 | -6.02 | 58.23 | -0.56 | 0.80 | replay (not scored) |
| score_85 | 12 | 101 | 18.81 | -1.11 | -5.33 | 57.89 | -3.45 | 63.41 | -1.87 | 0.48 | replay (not scored) |
| score_92 | 7 | 68 | 11.76 | 0.48 | 4.30 | 75.00 | -1.26 | 66.67 | 5.56 |  | replay (not scored) |
| score_setup_70 | 12 | 101 | 18.81 | -2.50 | -9.78 | 47.37 | -6.65 | 57.32 | -3.14 | 0.93 | replay (not scored) |
| screener_top5 | 15 | 102 | 26.47 | 0.88 | -7.86 | 51.85 | -4.63 | 62.67 | -3.24 | 0.51 | replay (not scored) |
| time_0945-1030 | 16 | 103 | 42.72 | -1.22 | -3.26 | 59.09 | 0.19 | 71.19 | -3.45 | 0.71 | replay (not scored) |
| time_1030-1130 | 5 | 101 | 4.95 | -3.21 | -9.38 | 40.00 | -1.63 | 68.75 | -7.74 |  | replay (not scored) |
| time_1130-1300 | 12 | 103 | 19.42 | -9.47 | -4.75 | 65.00 | -7.13 | 54.22 | 2.38 | 0.60 | replay (not scored) |
| time_1300-1500 | 13 | 99 | 19.19 | -10.49 | -22.90 | 47.37 | -8.11 | 53.75 | -14.79 | 0.13 | replay (not scored) |

## plan15 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 28 | 1339 | 19.87 | -6.23 | -4.08 | 56.39 | -7.14 | 48.56 | 3.06 | 0.18 | no gain |
| control_random | 13 | 133 | 15.79 | -4.85 | 5.18 | 76.19 | -7.47 | 47.32 | 12.65 | 0.33 | too thin |
| control_random_hiatr | 10 | 128 | 13.28 | -8.92 | -12.08 | 47.06 | -10.69 | 45.95 | -1.39 | 0.53 | too thin |
| dot_compressing_black | 17 | 129 | 24.03 | -4.97 | -1.98 | 58.06 | -7.74 | 46.94 | 5.76 | 0.99 | no gain |
| dot_compressing_hot | 16 | 127 | 28.35 | -9.43 | -11.45 | 44.44 | -5.73 | 46.15 | -5.73 | 0.35 | no gain |
| dot_fire_after_black | 5 | 33 | 15.15 | -7.75 | -9.57 | 40.00 | -6.53 | 50.00 | -3.03 |  | too thin |
| dot_fire_after_hot | 8 | 128 | 7.81 | -5.17 | -6.83 | 40.00 | -6.57 | 50.00 | -0.26 | 0.99 | too thin |
| hot_fire_hiatr | 6 | 111 | 6.31 | -9.35 | -1.78 | 57.14 | -11.62 | 45.19 | 9.85 |  | too thin |
| mom_run_1 | 20 | 121 | 30.58 | -7.50 | -8.74 | 48.65 | -7.70 | 42.86 | -1.04 | 0.26 | no gain |
| mom_run_2 | 14 | 129 | 22.48 | -7.16 | 0.81 | 62.07 | -8.84 | 40.00 | 9.65 | 0.27 | too thin |
| mom_run_3plus | 10 | 131 | 9.16 | -8.13 | -8.03 | 41.67 | -7.74 | 46.22 | -0.29 | 0.39 | too thin |
| score_70 | 13 | 134 | 14.18 | -7.65 | -11.07 | 42.11 | -7.87 | 46.96 | -3.20 | 0.57 | too thin |
| score_85 | 14 | 129 | 14.73 | -8.26 | -6.97 | 57.89 | -8.72 | 43.64 | 1.75 | 0.83 | too thin |
| score_92 | 9 | 107 | 14.02 | -7.77 | -0.69 | 60.00 | -6.81 | 52.17 | 6.12 | 0.50 | too thin |
| score_setup_70 | 13 | 133 | 15.04 | -8.47 | -12.17 | 40.00 | -8.06 | 45.13 | -4.10 | 0.40 | too thin |
| screener_top5 | 14 | 132 | 15.15 | -5.87 | -6.53 | 50.00 | -6.71 | 46.43 | 0.18 | 0.89 | too thin |
| time_0945-1030 | 25 | 130 | 53.85 | -8.99 | -5.56 | 55.71 | -14.95 | 33.33 | 9.39 | 0.03 | better than unconfirmed, still negative |
| time_1030-1130 | 10 | 131 | 9.92 | -4.84 | -0.05 | 61.54 | -4.47 | 56.78 | 4.42 | 0.15 | too thin |
| time_1130-1300 | 11 | 127 | 10.24 | -6.55 | -8.96 | 46.15 | -6.92 | 53.51 | -2.05 | 0.60 | too thin |
| time_1300-1500 | 16 | 125 | 20.00 | -1.12 | 2.30 | 72.00 | -0.45 | 60.00 | 2.75 | 0.86 | too thin |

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
| ALL signals (unique) | 22 | 1060 | 19.72 | -6.22 | -6.89 | 52.15 | -6.33 | 53.58 | -0.56 | 0.75 | replay (not scored) |
| control_random | 9 | 105 | 12.38 | -3.83 | -8.58 | 38.46 | -2.51 | 58.70 | -6.06 | 0.02 | replay (not scored) |
| control_random_hiatr | 10 | 99 | 14.14 | -5.06 | -6.36 | 57.14 | -4.93 | 57.65 | -1.43 | 0.64 | replay (not scored) |
| dot_compressing_black | 18 | 104 | 26.92 | -6.45 | -4.91 | 57.14 | -9.09 | 50.00 | 4.18 | 0.79 | replay (not scored) |
| dot_compressing_hot | 19 | 102 | 34.31 | -6.16 | -5.22 | 54.29 | -6.26 | 50.75 | 1.04 | 0.63 | replay (not scored) |
| dot_fire_after_black | 1 | 24 | 4.17 | -5.13 | -14.20 | 0.00 | -4.09 | 60.87 | -10.12 |  | replay (not scored) |
| dot_fire_after_hot | 7 | 104 | 8.65 | -4.08 | -1.77 | 55.56 | -4.44 | 55.79 | 2.67 |  | replay (not scored) |
| hot_fire_hiatr | 6 | 84 | 8.33 | -4.23 | 1.32 | 71.43 | -5.17 | 58.44 | 6.49 |  | replay (not scored) |
| mom_run_1 | 19 | 97 | 35.05 | -6.71 | -11.66 | 41.18 | -4.34 | 53.97 | -7.32 | 0.22 | replay (not scored) |
| mom_run_2 | 13 | 104 | 17.31 | -7.57 | -5.20 | 38.89 | -7.86 | 51.16 | 2.67 | 0.12 | replay (not scored) |
| mom_run_3plus | 11 | 105 | 15.24 | -0.17 | -2.96 | 62.50 | -2.59 | 59.55 | -0.37 | 0.40 | replay (not scored) |
| score_70 | 13 | 101 | 21.78 | -4.43 | -3.39 | 54.55 | -4.58 | 55.70 | 1.18 | 0.64 | replay (not scored) |
| score_85 | 12 | 101 | 18.81 | -3.45 | -9.40 | 42.11 | -2.25 | 60.98 | -7.15 | 0.47 | replay (not scored) |
| score_92 | 7 | 68 | 11.76 | -1.04 | 3.95 | 75.00 | -2.51 | 61.67 | 6.47 |  | replay (not scored) |
| score_setup_70 | 12 | 101 | 18.81 | -4.99 | -4.76 | 52.63 | -4.98 | 54.88 | 0.21 | 0.94 | replay (not scored) |
| screener_top5 | 15 | 102 | 26.47 | -2.15 | -7.63 | 51.85 | -3.47 | 56.00 | -4.16 | 0.31 | replay (not scored) |
| time_0945-1030 | 16 | 103 | 42.72 | -6.20 | -3.91 | 61.36 | -3.19 | 64.41 | -0.72 | 0.67 | replay (not scored) |
| time_1030-1130 | 5 | 101 | 4.95 | -6.30 | -16.77 | 20.00 | -3.39 | 59.38 | -13.38 |  | replay (not scored) |
| time_1130-1300 | 12 | 103 | 19.42 | -9.37 | -5.14 | 55.00 | -10.92 | 43.37 | 5.77 | 0.95 | replay (not scored) |
| time_1300-1500 | 13 | 99 | 19.19 | -10.70 | -17.32 | 42.11 | -10.06 | 46.25 | -7.26 | 0.39 | replay (not scored) |

The LITE rule (ribbon + momentum only, no squeeze condition) is in data/confirm5_summary.csv (level = lite).
