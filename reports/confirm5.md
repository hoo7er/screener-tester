# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 22 | 1083 | 20.22 | -5.52 | -3.32 | 63.47 | -5.73 | 59.38 | 2.41 | 0.12 | no gain |
| control_random | 10 | 105 | 15.24 | -9.32 | 7.46 | 87.50 | -7.31 | 55.06 | 14.77 | 0.06 | too thin |
| control_random_hiatr | 8 | 101 | 13.86 | -6.29 | -10.35 | 50.00 | -5.84 | 57.47 | -4.51 | 0.30 | too thin |
| dot_compressing_black | 14 | 102 | 23.53 | -1.87 | 1.26 | 75.00 | -5.18 | 61.54 | 6.44 | 0.50 | too thin |
| dot_compressing_hot | 14 | 101 | 31.68 | -12.30 | -6.21 | 53.12 | -7.98 | 56.52 | 1.77 | 1.00 | no gain |
| dot_fire_after_black | 3 | 26 | 11.54 | -7.20 | -1.58 | 66.67 | -10.42 | 47.83 | 8.84 |  | too thin |
| dot_fire_after_hot | 8 | 104 | 9.62 | -4.97 | -9.92 | 50.00 | -6.26 | 57.45 | -3.66 | 0.72 | too thin |
| hot_fire_hiatr | 6 | 92 | 7.61 | -6.39 | -12.98 | 42.86 | -6.31 | 57.65 | -6.67 |  | too thin |
| mom_run_1 | 17 | 100 | 33.00 | -8.32 | -4.07 | 60.61 | -6.96 | 55.22 | 2.89 | 0.92 | no gain |
| mom_run_2 | 11 | 106 | 24.53 | -8.22 | 1.30 | 73.08 | -7.89 | 53.75 | 9.19 | 0.35 | too thin |
| mom_run_3plus | 9 | 105 | 10.48 | -6.82 | -14.84 | 36.36 | -6.41 | 57.45 | -8.43 | 0.29 | too thin |
| score_70 | 12 | 108 | 16.67 | -9.54 | -16.01 | 33.33 | -8.42 | 53.33 | -7.59 | 0.12 | too thin |
| score_85 | 13 | 105 | 17.14 | -6.12 | -9.31 | 50.00 | -7.93 | 54.02 | -1.38 | 0.31 | too thin |
| score_92 | 8 | 89 | 13.48 | -6.17 | -2.31 | 66.67 | -5.29 | 61.04 | 2.98 | 0.80 | too thin |
| score_setup_70 | 12 | 107 | 17.76 | -9.81 | -14.48 | 36.84 | -8.14 | 53.41 | -6.35 | 0.03 | too thin |
| screener_top5 | 13 | 106 | 17.92 | -7.90 | -10.11 | 47.37 | -8.27 | 54.02 | -1.84 | 0.64 | too thin |
| time_0945-1030 | 19 | 102 | 55.88 | -7.01 | -5.48 | 59.65 | -12.59 | 42.22 | 7.11 | 0.19 | no gain |
| time_1030-1130 | 8 | 105 | 10.48 | -5.45 | 0.98 | 72.73 | -2.60 | 65.96 | 3.58 | 0.16 | too thin |
| time_1130-1300 | 7 | 105 | 7.62 | -4.96 | 7.68 | 75.00 | -7.04 | 57.73 | 14.72 |  | too thin |
| time_1300-1500 | 13 | 103 | 18.45 | -1.50 | -4.74 | 63.16 | 1.45 | 77.38 | -6.19 | 0.19 | too thin |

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
| ALL signals (unique) | 26 | 1294 | 19.47 | -5.82 | -5.67 | 60.71 | -5.45 | 62.28 | -0.22 | 0.90 | replay (not scored) |
| control_random | 12 | 123 | 13.01 | -5.04 | -9.02 | 50.00 | -3.51 | 64.49 | -5.51 | 0.04 | replay (not scored) |
| control_random_hiatr | 10 | 123 | 12.20 | -6.39 | -5.22 | 60.00 | -5.85 | 58.33 | 0.63 | 0.88 | replay (not scored) |
| dot_compressing_black | 20 | 127 | 25.20 | -5.50 | -8.32 | 56.25 | -2.72 | 66.32 | -5.60 | 0.45 | replay (not scored) |
| dot_compressing_hot | 24 | 125 | 35.20 | -4.49 | -2.36 | 65.91 | -6.54 | 60.49 | 4.18 | 0.69 | replay (not scored) |
| dot_fire_after_black | 1 | 27 | 3.70 | -8.18 | -29.99 | 0.00 | -7.71 | 53.85 | -22.28 |  | replay (not scored) |
| dot_fire_after_hot | 10 | 127 | 10.24 | -2.65 | -9.01 | 53.85 | -5.33 | 61.40 | -3.68 | 0.11 | replay (not scored) |
| hot_fire_hiatr | 8 | 106 | 8.49 | -4.68 | 8.13 | 88.89 | -4.59 | 63.92 | 12.72 | 0.10 | replay (not scored) |
| mom_run_1 | 24 | 117 | 36.75 | -5.13 | -5.41 | 60.47 | -3.40 | 66.22 | -2.01 | 0.82 | replay (not scored) |
| mom_run_2 | 16 | 124 | 18.55 | -8.83 | 1.61 | 73.91 | -11.61 | 54.46 | 13.22 | 0.00 | replay (not scored) |
| mom_run_3plus | 14 | 127 | 16.54 | -0.64 | -6.38 | 61.90 | -3.58 | 66.98 | -2.80 | 0.27 | replay (not scored) |
| score_70 | 17 | 126 | 23.81 | -3.03 | -4.13 | 63.33 | -6.68 | 60.42 | 2.55 | 0.35 | replay (not scored) |
| score_85 | 16 | 126 | 21.43 | -2.14 | -4.60 | 62.96 | -4.17 | 64.65 | -0.43 | 0.22 | replay (not scored) |
| score_92 | 10 | 85 | 14.12 | -0.02 | 9.66 | 91.67 | -0.35 | 71.23 | 10.01 | 0.19 | replay (not scored) |
| score_setup_70 | 16 | 126 | 21.43 | -3.56 | -5.89 | 59.26 | -7.20 | 59.60 | 1.31 | 0.45 | replay (not scored) |
| screener_top5 | 19 | 126 | 27.78 | 0.26 | -3.63 | 62.86 | -5.09 | 63.74 | 1.46 | 0.70 | replay (not scored) |
| time_0945-1030 | 19 | 126 | 42.06 | -3.50 | -3.79 | 60.38 | 0.54 | 73.97 | -4.32 | 0.44 | replay (not scored) |
| time_1030-1130 | 7 | 126 | 7.14 | -3.96 | -16.41 | 33.33 | -2.84 | 69.23 | -13.58 |  | replay (not scored) |
| time_1130-1300 | 13 | 124 | 16.94 | -8.07 | -7.01 | 61.90 | -6.44 | 58.25 | -0.57 | 0.49 | replay (not scored) |
| time_1300-1500 | 17 | 126 | 19.05 | -10.68 | -14.78 | 54.17 | -10.13 | 53.92 | -4.65 | 0.98 | replay (not scored) |

## plan13 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 22 | 1057 | 20.25 | -6.29 | -3.80 | 63.55 | -7.28 | 55.99 | 3.48 | 0.16 | no gain |
| control_random | 10 | 102 | 14.71 | -4.80 | 9.93 | 93.33 | -8.53 | 54.02 | 18.46 | 0.19 | too thin |
| control_random_hiatr | 8 | 101 | 13.86 | -7.20 | -6.93 | 57.14 | -9.45 | 52.87 | 2.52 | 0.33 | too thin |
| dot_compressing_black | 14 | 100 | 23.00 | -4.31 | 1.42 | 73.91 | -8.98 | 50.65 | 10.41 | 0.29 | too thin |
| dot_compressing_hot | 13 | 97 | 30.93 | -10.38 | -7.95 | 53.33 | -6.08 | 56.72 | -1.87 | 0.71 | no gain |
| dot_fire_after_black | 3 | 24 | 12.50 | -9.35 | -1.17 | 66.67 | -10.57 | 52.38 | 9.40 |  | too thin |
| dot_fire_after_hot | 8 | 100 | 10.00 | -4.34 | -8.29 | 50.00 | -4.07 | 61.11 | -4.22 | 0.89 | too thin |
| hot_fire_hiatr | 6 | 91 | 7.69 | -7.15 | -6.87 | 57.14 | -8.69 | 52.38 | 1.82 |  | too thin |
| mom_run_1 | 17 | 97 | 34.02 | -7.75 | -3.27 | 66.67 | -8.71 | 50.00 | 5.44 | 0.84 | no gain |
| mom_run_2 | 11 | 103 | 25.24 | -6.52 | 0.96 | 73.08 | -8.95 | 49.35 | 9.91 | 0.41 | too thin |
| mom_run_3plus | 8 | 101 | 9.90 | -6.66 | -13.40 | 40.00 | -5.91 | 58.24 | -7.49 | 0.36 | too thin |
| score_70 | 12 | 104 | 16.35 | -8.10 | -8.47 | 52.94 | -5.55 | 56.32 | -2.92 | 0.56 | too thin |
| score_85 | 13 | 102 | 17.65 | -8.12 | -3.19 | 66.67 | -5.58 | 57.14 | 2.38 | 0.95 | too thin |
| score_92 | 8 | 86 | 13.95 | -6.86 | -0.94 | 66.67 | -5.70 | 58.11 | 4.76 | 0.44 | too thin |
| score_setup_70 | 12 | 102 | 17.65 | -9.11 | -9.84 | 50.00 | -5.67 | 55.95 | -4.16 | 0.36 | too thin |
| screener_top5 | 13 | 103 | 18.45 | -6.75 | -7.60 | 52.63 | -6.39 | 54.76 | -1.21 | 0.88 | too thin |
| time_0945-1030 | 19 | 99 | 56.57 | -9.78 | -6.72 | 57.14 | -16.42 | 39.53 | 9.71 | 0.04 | better than unconfirmed, still negative |
| time_1030-1130 | 8 | 103 | 10.68 | -4.67 | -3.70 | 63.64 | -3.64 | 63.04 | -0.06 | 0.29 | too thin |
| time_1130-1300 | 7 | 102 | 7.84 | -7.03 | 4.29 | 75.00 | -9.73 | 53.19 | 14.03 |  | too thin |
| time_1300-1500 | 12 | 102 | 17.65 | -3.36 | -7.16 | 61.11 | -0.83 | 71.43 | -6.33 | 0.42 | too thin |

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
| ALL signals (unique) | 26 | 1294 | 19.47 | -6.32 | -7.06 | 57.94 | -6.58 | 59.40 | -0.48 | 0.70 | replay (not scored) |
| control_random | 12 | 123 | 13.01 | -5.11 | -13.78 | 37.50 | -4.62 | 61.68 | -9.16 | 0.00 | replay (not scored) |
| control_random_hiatr | 10 | 123 | 12.20 | -8.01 | -4.31 | 66.67 | -8.81 | 53.70 | 4.49 | 0.73 | replay (not scored) |
| dot_compressing_black | 20 | 127 | 25.20 | -5.08 | -6.76 | 56.25 | -6.83 | 58.95 | 0.07 | 0.92 | replay (not scored) |
| dot_compressing_hot | 24 | 125 | 35.20 | -6.61 | -4.13 | 63.64 | -8.02 | 56.79 | 3.89 | 0.76 | replay (not scored) |
| dot_fire_after_black | 1 | 27 | 3.70 | -7.94 | -27.67 | 0.00 | -5.39 | 61.54 | -22.28 |  | replay (not scored) |
| dot_fire_after_hot | 10 | 127 | 10.24 | -4.25 | -11.45 | 46.15 | -3.21 | 64.91 | -8.24 | 0.05 | replay (not scored) |
| hot_fire_hiatr | 8 | 106 | 8.49 | -4.71 | 6.80 | 88.89 | -5.94 | 58.76 | 12.75 | 0.21 | replay (not scored) |
| mom_run_1 | 24 | 117 | 36.75 | -5.61 | -9.11 | 53.49 | -5.71 | 60.81 | -3.40 | 0.94 | replay (not scored) |
| mom_run_2 | 16 | 124 | 18.55 | -8.79 | -4.97 | 60.87 | -7.71 | 55.45 | 2.74 | 0.45 | replay (not scored) |
| mom_run_3plus | 14 | 127 | 16.54 | -1.67 | -6.08 | 57.14 | -3.18 | 66.98 | -2.90 | 0.18 | replay (not scored) |
| score_70 | 17 | 126 | 23.81 | -5.68 | -3.80 | 63.33 | -5.04 | 62.50 | 1.23 | 0.29 | replay (not scored) |
| score_85 | 16 | 126 | 21.43 | -3.98 | -9.14 | 51.85 | -0.89 | 70.71 | -8.25 | 0.42 | replay (not scored) |
| score_92 | 10 | 85 | 14.12 | -0.16 | 5.97 | 83.33 | -0.73 | 69.86 | 6.70 | 0.75 | replay (not scored) |
| score_setup_70 | 16 | 126 | 21.43 | -5.48 | -6.51 | 59.26 | -5.16 | 61.62 | -1.34 | 0.67 | replay (not scored) |
| screener_top5 | 19 | 126 | 27.78 | -2.35 | -7.21 | 54.29 | -2.94 | 64.84 | -4.27 | 0.17 | replay (not scored) |
| time_0945-1030 | 19 | 126 | 42.06 | -6.64 | -4.11 | 67.92 | -2.08 | 71.23 | -2.03 | 0.76 | replay (not scored) |
| time_1030-1130 | 7 | 126 | 7.14 | -5.39 | -11.31 | 44.44 | -3.03 | 64.96 | -8.28 |  | replay (not scored) |
| time_1130-1300 | 13 | 124 | 16.94 | -7.44 | -5.99 | 57.14 | -7.71 | 57.28 | 1.71 | 0.31 | replay (not scored) |
| time_1300-1500 | 17 | 126 | 19.05 | -10.69 | -19.10 | 37.50 | -12.76 | 50.00 | -6.35 | 0.37 | replay (not scored) |

## plan15 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 22 | 1084 | 20.30 | -6.18 | -3.17 | 61.36 | -5.75 | 56.02 | 2.58 | 0.10 | no gain |
| control_random | 10 | 105 | 15.24 | -10.32 | 9.21 | 87.50 | -7.97 | 50.56 | 17.18 | 0.05 | too thin |
| control_random_hiatr | 8 | 101 | 13.86 | -7.60 | -9.35 | 50.00 | -6.21 | 54.02 | -3.14 | 0.38 | too thin |
| dot_compressing_black | 14 | 103 | 24.27 | -2.27 | 0.04 | 68.00 | -6.38 | 56.41 | 6.42 | 0.55 | too thin |
| dot_compressing_hot | 13 | 100 | 32.00 | -13.33 | -4.65 | 56.25 | -8.10 | 52.94 | 3.45 | 0.62 | no gain |
| dot_fire_after_black | 3 | 26 | 11.54 | -7.89 | -0.25 | 66.67 | -11.43 | 43.48 | 11.18 |  | too thin |
| dot_fire_after_hot | 8 | 103 | 9.71 | -7.00 | -8.92 | 50.00 | -6.85 | 53.76 | -2.07 | 0.77 | too thin |
| hot_fire_hiatr | 6 | 92 | 7.61 | -8.44 | -12.12 | 42.86 | -6.62 | 55.29 | -5.51 |  | too thin |
| mom_run_1 | 17 | 99 | 33.33 | -9.63 | -2.55 | 63.64 | -8.17 | 50.00 | 5.63 | 0.58 | no gain |
| mom_run_2 | 11 | 105 | 24.76 | -9.16 | -1.09 | 65.38 | -8.43 | 49.37 | 7.34 | 0.58 | too thin |
| mom_run_3plus | 9 | 105 | 10.48 | -7.82 | -14.11 | 36.36 | -5.73 | 55.32 | -8.38 | 0.32 | too thin |
| score_70 | 12 | 107 | 16.82 | -12.36 | -15.34 | 33.33 | -8.77 | 50.56 | -6.57 | 0.23 | too thin |
| score_85 | 13 | 104 | 17.31 | -9.22 | -8.31 | 50.00 | -7.99 | 51.16 | -0.33 | 0.46 | too thin |
| score_92 | 8 | 88 | 13.64 | -6.76 | -0.98 | 66.67 | -5.59 | 57.89 | 4.61 | 0.41 | too thin |
| score_setup_70 | 12 | 106 | 17.92 | -13.09 | -13.74 | 36.84 | -9.18 | 48.28 | -4.56 | 0.22 | too thin |
| screener_top5 | 13 | 105 | 18.10 | -9.56 | -9.17 | 47.37 | -8.90 | 50.00 | -0.27 | 1.00 | too thin |
| time_0945-1030 | 19 | 103 | 55.34 | -7.60 | -5.90 | 56.14 | -11.59 | 41.30 | 5.70 | 0.29 | no gain |
| time_1030-1130 | 8 | 105 | 10.48 | -4.87 | 2.43 | 72.73 | -1.90 | 63.83 | 4.34 | 0.16 | too thin |
| time_1130-1300 | 7 | 106 | 7.55 | -4.97 | 8.93 | 75.00 | -5.95 | 57.14 | 14.88 |  | too thin |
| time_1300-1500 | 13 | 103 | 18.45 | -0.72 | -3.48 | 63.16 | 2.33 | 72.62 | -5.81 | 0.33 | too thin |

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
| ALL signals (unique) | 26 | 1294 | 19.47 | -6.26 | -5.60 | 58.33 | -5.77 | 58.54 | 0.17 | 0.83 | replay (not scored) |
| control_random | 12 | 123 | 13.01 | -5.13 | -10.82 | 43.75 | -4.06 | 59.81 | -6.76 | 0.08 | replay (not scored) |
| control_random_hiatr | 10 | 123 | 12.20 | -6.74 | -4.02 | 60.00 | -7.50 | 53.70 | 3.48 | 0.95 | replay (not scored) |
| dot_compressing_black | 20 | 127 | 25.20 | -5.95 | -5.52 | 56.25 | -4.27 | 57.89 | -1.25 | 0.92 | replay (not scored) |
| dot_compressing_hot | 24 | 125 | 35.20 | -4.88 | -2.13 | 63.64 | -6.83 | 55.56 | 4.70 | 0.75 | replay (not scored) |
| dot_fire_after_black | 1 | 27 | 3.70 | -8.03 | -29.99 | 0.00 | -7.69 | 50.00 | -22.31 |  | replay (not scored) |
| dot_fire_after_hot | 10 | 127 | 10.24 | -3.74 | -10.26 | 46.15 | -5.24 | 59.65 | -5.01 | 0.04 | replay (not scored) |
| hot_fire_hiatr | 8 | 106 | 8.49 | -4.91 | 9.91 | 88.89 | -6.57 | 57.73 | 16.47 | 0.11 | replay (not scored) |
| mom_run_1 | 24 | 117 | 36.75 | -4.93 | -7.45 | 53.49 | -3.75 | 62.16 | -3.70 | 0.71 | replay (not scored) |
| mom_run_2 | 16 | 124 | 18.55 | -9.25 | 3.09 | 73.91 | -10.49 | 52.48 | 13.57 | 0.00 | replay (not scored) |
| mom_run_3plus | 14 | 127 | 16.54 | -0.88 | -7.21 | 57.14 | -2.82 | 64.15 | -4.39 | 0.17 | replay (not scored) |
| score_70 | 17 | 126 | 23.81 | -3.84 | -5.91 | 56.67 | -7.62 | 56.25 | 1.70 | 0.41 | replay (not scored) |
| score_85 | 16 | 126 | 21.43 | -2.64 | -4.96 | 59.26 | -4.78 | 61.62 | -0.18 | 0.14 | replay (not scored) |
| score_92 | 10 | 85 | 14.12 | 0.78 | 7.86 | 83.33 | -1.09 | 67.12 | 8.96 | 0.56 | replay (not scored) |
| score_setup_70 | 16 | 126 | 21.43 | -4.38 | -8.09 | 51.85 | -8.09 | 55.56 | -0.01 | 0.53 | replay (not scored) |
| screener_top5 | 19 | 126 | 27.78 | -0.64 | -4.94 | 57.14 | -5.41 | 60.44 | 0.47 | 0.74 | replay (not scored) |
| time_0945-1030 | 19 | 126 | 42.06 | -3.83 | -3.41 | 58.49 | -1.55 | 69.86 | -1.86 | 0.76 | replay (not scored) |
| time_1030-1130 | 7 | 126 | 7.14 | -3.36 | -15.76 | 22.22 | -2.22 | 67.52 | -13.53 |  | replay (not scored) |
| time_1130-1300 | 13 | 124 | 16.94 | -8.15 | -3.81 | 66.67 | -5.82 | 57.28 | 2.01 | 0.90 | replay (not scored) |
| time_1300-1500 | 17 | 126 | 19.05 | -11.24 | -18.72 | 50.00 | -9.29 | 51.96 | -9.44 | 0.52 | replay (not scored) |

## plan15 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 22 | 1069 | 20.30 | -5.74 | -3.68 | 58.99 | -6.48 | 52.00 | 2.80 | 0.24 | no gain |
| control_random | 9 | 103 | 14.56 | -4.35 | 10.28 | 86.67 | -7.29 | 51.14 | 17.57 | 0.16 | too thin |
| control_random_hiatr | 8 | 101 | 13.86 | -7.09 | -10.82 | 50.00 | -10.04 | 49.43 | -0.79 | 0.33 | too thin |
| dot_compressing_black | 13 | 101 | 23.76 | -3.68 | -0.37 | 62.50 | -8.14 | 46.75 | 7.77 | 0.50 | too thin |
| dot_compressing_hot | 13 | 99 | 31.31 | -9.99 | -10.94 | 45.16 | -5.45 | 51.47 | -5.49 | 0.37 | no gain |
| dot_fire_after_black | 3 | 25 | 12.00 | -5.91 | 0.16 | 66.67 | -6.07 | 50.00 | 6.23 |  | too thin |
| dot_fire_after_hot | 8 | 101 | 9.90 | -4.27 | -6.83 | 40.00 | -4.37 | 54.95 | -2.46 | 0.99 | too thin |
| hot_fire_hiatr | 6 | 91 | 7.69 | -6.95 | -1.78 | 57.14 | -8.70 | 51.19 | 6.92 |  | too thin |
| mom_run_1 | 17 | 97 | 34.02 | -8.35 | -7.93 | 54.55 | -8.24 | 43.75 | 0.31 | 0.42 | no gain |
| mom_run_2 | 11 | 103 | 25.24 | -7.07 | 1.12 | 65.38 | -8.03 | 45.45 | 9.16 | 0.60 | too thin |
| mom_run_3plus | 9 | 104 | 10.58 | -7.03 | -10.12 | 36.36 | -6.12 | 52.69 | -4.00 | 0.28 | too thin |
| score_70 | 12 | 105 | 17.14 | -7.45 | -12.52 | 38.89 | -6.26 | 50.57 | -6.26 | 0.48 | too thin |
| score_85 | 13 | 102 | 17.65 | -8.12 | -8.19 | 55.56 | -6.81 | 48.81 | -1.38 | 0.99 | too thin |
| score_92 | 8 | 87 | 13.79 | -7.12 | -3.23 | 58.33 | -4.39 | 57.33 | 1.16 | 0.68 | too thin |
| score_setup_70 | 12 | 104 | 18.27 | -8.50 | -13.60 | 36.84 | -6.48 | 48.24 | -7.12 | 0.32 | too thin |
| screener_top5 | 13 | 104 | 18.27 | -6.19 | -7.66 | 47.37 | -5.73 | 49.41 | -1.93 | 0.99 | too thin |
| time_0945-1030 | 19 | 102 | 54.90 | -9.84 | -6.02 | 57.14 | -14.94 | 34.78 | 8.91 | 0.04 | better than unconfirmed, still negative |
| time_1030-1130 | 8 | 104 | 10.58 | -5.04 | -1.18 | 63.64 | -4.18 | 59.14 | 2.99 | 0.10 | too thin |
| time_1130-1300 | 7 | 103 | 7.77 | -5.94 | -0.76 | 62.50 | -7.38 | 54.74 | 6.62 |  | too thin |
| time_1300-1500 | 13 | 103 | 18.45 | -0.65 | -1.06 | 63.16 | 1.68 | 66.67 | -2.74 | 0.45 | too thin |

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
| ALL signals (unique) | 26 | 1294 | 19.47 | -6.33 | -6.72 | 51.19 | -6.31 | 53.55 | -0.42 | 0.74 | replay (not scored) |
| control_random | 12 | 123 | 13.01 | -4.95 | -12.55 | 31.25 | -3.09 | 57.01 | -9.46 | 0.00 | replay (not scored) |
| control_random_hiatr | 10 | 123 | 12.20 | -6.78 | -4.93 | 60.00 | -7.19 | 54.63 | 2.26 | 0.64 | replay (not scored) |
| dot_compressing_black | 20 | 127 | 25.20 | -6.03 | -6.12 | 53.12 | -7.27 | 51.58 | 1.16 | 0.87 | replay (not scored) |
| dot_compressing_hot | 24 | 125 | 35.20 | -7.74 | -4.85 | 54.55 | -8.39 | 46.91 | 3.54 | 0.89 | replay (not scored) |
| dot_fire_after_black | 1 | 27 | 3.70 | -8.10 | -14.20 | 0.00 | -7.14 | 53.85 | -7.06 |  | replay (not scored) |
| dot_fire_after_hot | 10 | 127 | 10.24 | -4.03 | -5.34 | 46.15 | -3.44 | 57.02 | -1.90 | 0.16 | replay (not scored) |
| hot_fire_hiatr | 8 | 106 | 8.49 | -4.05 | 4.36 | 77.78 | -5.08 | 58.76 | 9.44 | 0.47 | replay (not scored) |
| mom_run_1 | 24 | 117 | 36.75 | -7.10 | -8.93 | 44.19 | -5.64 | 52.70 | -3.29 | 0.98 | replay (not scored) |
| mom_run_2 | 16 | 124 | 18.55 | -7.56 | -4.73 | 43.48 | -7.44 | 50.50 | 2.71 | 0.13 | replay (not scored) |
| mom_run_3plus | 14 | 127 | 16.54 | -1.82 | -4.93 | 57.14 | -3.08 | 58.49 | -1.86 | 0.28 | replay (not scored) |
| score_70 | 17 | 126 | 23.81 | -5.66 | -4.35 | 53.33 | -4.86 | 56.25 | 0.52 | 0.47 | replay (not scored) |
| score_85 | 16 | 126 | 21.43 | -4.81 | -8.68 | 44.44 | -2.33 | 61.62 | -6.35 | 0.77 | replay (not scored) |
| score_92 | 10 | 85 | 14.12 | 0.63 | 3.94 | 75.00 | -0.50 | 65.75 | 4.44 | 0.98 | replay (not scored) |
| score_setup_70 | 16 | 126 | 21.43 | -6.11 | -5.42 | 51.85 | -5.19 | 55.56 | -0.23 | 0.75 | replay (not scored) |
| screener_top5 | 19 | 126 | 27.78 | -2.53 | -5.73 | 54.29 | -3.40 | 56.04 | -2.33 | 0.39 | replay (not scored) |
| time_0945-1030 | 19 | 126 | 42.06 | -5.71 | -3.73 | 60.38 | -3.72 | 64.38 | -0.02 | 0.78 | replay (not scored) |
| time_1030-1130 | 7 | 126 | 7.14 | -5.85 | -14.32 | 22.22 | -3.02 | 59.83 | -11.31 |  | replay (not scored) |
| time_1130-1300 | 13 | 124 | 16.94 | -7.50 | -4.18 | 57.14 | -8.07 | 49.51 | 3.89 | 0.81 | replay (not scored) |
| time_1300-1500 | 17 | 126 | 19.05 | -11.18 | -15.33 | 41.67 | -11.03 | 44.12 | -4.29 | 0.71 | replay (not scored) |

The LITE rule (ribbon + momentum only, no squeeze condition) is in data/confirm5_summary.csv (level = lite).
