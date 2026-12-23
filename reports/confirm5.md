# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 23 | 1124 | 20.82 | -5.43 | -3.19 | 63.68 | -5.67 | 59.33 | 2.48 | 0.15 | no gain |
| control_random | 11 | 109 | 15.60 | -8.88 | 7.78 | 88.24 | -7.10 | 55.43 | 14.88 | 0.03 | too thin |
| control_random_hiatr | 9 | 106 | 14.15 | -5.82 | -8.79 | 53.33 | -5.48 | 58.24 | -3.31 | 0.39 | too thin |
| dot_compressing_black | 14 | 106 | 26.42 | -2.68 | -0.17 | 71.43 | -5.18 | 61.54 | 5.02 | 0.69 | too thin |
| dot_compressing_hot | 15 | 106 | 31.13 | -11.98 | -5.62 | 54.55 | -7.45 | 57.53 | 1.82 | 0.74 | no gain |
| dot_fire_after_black | 4 | 28 | 14.29 | -8.81 | -8.57 | 50.00 | -9.44 | 50.00 | 0.87 |  | too thin |
| dot_fire_after_hot | 8 | 106 | 9.43 | -4.64 | -9.92 | 50.00 | -5.86 | 58.33 | -4.06 | 0.72 | too thin |
| hot_fire_hiatr | 6 | 94 | 7.45 | -5.98 | -12.98 | 42.86 | -6.35 | 57.47 | -6.63 |  | too thin |
| mom_run_1 | 17 | 104 | 31.73 | -8.12 | -4.07 | 60.61 | -6.45 | 56.34 | 2.38 | 0.92 | no gain |
| mom_run_2 | 11 | 108 | 24.07 | -8.43 | 1.30 | 73.08 | -7.91 | 53.66 | 9.21 | 0.35 | too thin |
| mom_run_3plus | 10 | 108 | 11.11 | -6.46 | -12.52 | 41.67 | -6.00 | 58.33 | -6.52 | 0.30 | too thin |
| score_70 | 13 | 112 | 16.96 | -9.14 | -14.48 | 36.84 | -7.73 | 54.84 | -6.76 | 0.13 | too thin |
| score_85 | 14 | 108 | 17.59 | -5.98 | -8.14 | 52.63 | -7.95 | 53.93 | -0.19 | 0.47 | too thin |
| score_92 | 8 | 91 | 15.38 | -6.20 | -3.05 | 64.29 | -5.29 | 61.04 | 2.24 | 0.80 | too thin |
| score_setup_70 | 13 | 111 | 18.02 | -9.40 | -13.11 | 40.00 | -7.44 | 54.95 | -5.67 | 0.03 | too thin |
| screener_top5 | 14 | 110 | 18.18 | -7.52 | -8.96 | 50.00 | -7.56 | 55.56 | -1.40 | 0.63 | too thin |
| time_0945-1030 | 19 | 107 | 57.01 | -6.64 | -4.99 | 60.66 | -12.93 | 41.30 | 7.94 | 0.22 | no gain |
| time_1030-1130 | 8 | 109 | 10.09 | -4.81 | 0.98 | 72.73 | -2.27 | 66.33 | 3.25 | 0.16 | too thin |
| time_1130-1300 | 7 | 107 | 8.41 | -5.20 | 3.72 | 66.67 | -7.06 | 57.14 | 10.78 |  | too thin |
| time_1300-1500 | 14 | 109 | 20.18 | -1.44 | -2.32 | 68.18 | 0.89 | 75.86 | -3.21 | 0.19 | too thin |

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
| ALL signals (unique) | 25 | 1254 | 19.30 | -5.60 | -5.71 | 60.74 | -5.15 | 62.75 | -0.56 | 0.57 | replay (not scored) |
| control_random | 11 | 121 | 12.40 | -4.42 | -7.07 | 53.33 | -3.05 | 65.09 | -4.01 | 0.08 | replay (not scored) |
| control_random_hiatr | 10 | 120 | 11.67 | -6.52 | -6.52 | 57.14 | -5.81 | 58.49 | -0.72 | 0.88 | replay (not scored) |
| dot_compressing_black | 20 | 121 | 26.45 | -4.69 | -8.32 | 56.25 | -2.36 | 67.42 | -5.97 | 0.45 | replay (not scored) |
| dot_compressing_hot | 23 | 121 | 33.88 | -4.39 | -2.47 | 65.85 | -6.28 | 61.25 | 3.81 | 0.79 | replay (not scored) |
| dot_fire_after_black | 1 | 26 | 3.85 | -7.41 | -29.99 | 0.00 | -6.74 | 56.00 | -23.26 |  | replay (not scored) |
| dot_fire_after_hot | 10 | 123 | 9.76 | -2.80 | -10.84 | 50.00 | -5.43 | 61.26 | -5.42 | 0.08 | replay (not scored) |
| hot_fire_hiatr | 8 | 103 | 8.74 | -4.78 | 8.13 | 88.89 | -3.97 | 64.89 | 12.10 | 0.19 | replay (not scored) |
| mom_run_1 | 23 | 114 | 35.96 | -5.61 | -6.31 | 58.54 | -3.63 | 65.75 | -2.68 | 0.82 | replay (not scored) |
| mom_run_2 | 15 | 120 | 17.50 | -8.85 | 0.52 | 71.43 | -11.26 | 55.56 | 11.78 | 0.00 | replay (not scored) |
| mom_run_3plus | 14 | 123 | 16.26 | -1.08 | -7.35 | 60.00 | -4.06 | 66.02 | -3.28 | 0.22 | replay (not scored) |
| score_70 | 16 | 122 | 22.95 | -3.20 | -5.36 | 60.71 | -6.63 | 60.64 | 1.28 | 0.61 | replay (not scored) |
| score_85 | 15 | 122 | 20.49 | -2.28 | -6.01 | 60.00 | -4.07 | 64.95 | -1.94 | 0.49 | replay (not scored) |
| score_92 | 9 | 83 | 12.05 | -0.34 | 8.99 | 90.00 | -0.35 | 71.23 | 9.34 | 0.44 | replay (not scored) |
| score_setup_70 | 15 | 122 | 20.49 | -3.75 | -7.40 | 56.00 | -7.16 | 59.79 | -0.24 | 0.77 | replay (not scored) |
| screener_top5 | 18 | 123 | 26.83 | -0.05 | -4.64 | 60.61 | -5.29 | 63.33 | 0.66 | 0.64 | replay (not scored) |
| time_0945-1030 | 19 | 123 | 42.28 | -3.57 | -3.33 | 61.54 | 0.19 | 73.24 | -3.51 | 0.44 | replay (not scored) |
| time_1030-1130 | 6 | 121 | 5.79 | -3.06 | -12.76 | 42.86 | -2.22 | 70.18 | -10.54 |  | replay (not scored) |
| time_1130-1300 | 13 | 121 | 17.36 | -7.69 | -7.01 | 61.90 | -5.96 | 59.00 | -1.05 | 0.49 | replay (not scored) |
| time_1300-1500 | 16 | 122 | 18.85 | -10.19 | -15.99 | 52.17 | -9.24 | 54.55 | -6.75 | 0.71 | replay (not scored) |

## plan13 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 23 | 1096 | 20.44 | -6.21 | -3.26 | 64.73 | -7.35 | 55.73 | 4.09 | 0.10 | no gain |
| control_random | 11 | 106 | 15.09 | -4.91 | 10.12 | 93.75 | -8.73 | 53.33 | 18.85 | 0.09 | too thin |
| control_random_hiatr | 9 | 104 | 14.42 | -6.87 | -5.60 | 60.00 | -8.95 | 53.93 | 3.34 | 0.33 | too thin |
| dot_compressing_black | 14 | 102 | 24.51 | -3.98 | 2.35 | 76.00 | -8.98 | 50.65 | 11.33 | 0.29 | too thin |
| dot_compressing_hot | 14 | 99 | 31.31 | -10.10 | -7.27 | 54.84 | -5.80 | 57.35 | -1.47 | 0.71 | no gain |
| dot_fire_after_black | 3 | 26 | 11.54 | -10.11 | -1.17 | 66.67 | -10.31 | 52.17 | 9.14 |  | too thin |
| dot_fire_after_hot | 8 | 104 | 9.62 | -4.25 | -8.29 | 50.00 | -4.30 | 60.64 | -3.99 | 0.89 | too thin |
| hot_fire_hiatr | 6 | 94 | 7.45 | -7.17 | -6.87 | 57.14 | -8.95 | 51.72 | 2.08 |  | too thin |
| mom_run_1 | 17 | 102 | 32.35 | -7.82 | -3.27 | 66.67 | -8.42 | 50.72 | 5.15 | 0.84 | no gain |
| mom_run_2 | 11 | 105 | 24.76 | -6.95 | 0.96 | 73.08 | -9.54 | 48.10 | 10.49 | 0.41 | too thin |
| mom_run_3plus | 9 | 104 | 10.58 | -6.53 | -11.00 | 45.45 | -5.95 | 58.06 | -5.05 | 0.36 | too thin |
| score_70 | 13 | 108 | 16.67 | -8.10 | -7.28 | 55.56 | -5.93 | 55.56 | -1.35 | 0.56 | too thin |
| score_85 | 14 | 106 | 17.92 | -8.12 | -2.34 | 68.42 | -5.97 | 56.32 | 3.63 | 0.94 | too thin |
| score_92 | 8 | 88 | 14.77 | -6.64 | 0.13 | 69.23 | -6.03 | 57.33 | 6.16 | 0.44 | too thin |
| score_setup_70 | 13 | 107 | 17.76 | -9.07 | -8.64 | 52.63 | -6.31 | 54.55 | -2.33 | 0.36 | too thin |
| screener_top5 | 14 | 107 | 18.69 | -6.59 | -6.57 | 55.00 | -6.69 | 54.02 | 0.11 | 0.88 | too thin |
| time_0945-1030 | 19 | 103 | 58.25 | -9.33 | -6.16 | 58.33 | -16.42 | 39.53 | 10.26 | 0.05 | no gain |
| time_1030-1130 | 8 | 108 | 10.19 | -4.88 | -3.70 | 63.64 | -3.68 | 62.89 | -0.02 | 0.29 | too thin |
| time_1130-1300 | 7 | 105 | 7.62 | -7.14 | 4.29 | 75.00 | -10.02 | 52.58 | 14.31 |  | too thin |
| time_1300-1500 | 13 | 107 | 18.69 | -2.84 | -5.14 | 65.00 | -0.83 | 71.26 | -4.31 | 0.42 | too thin |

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
| ALL signals (unique) | 25 | 1254 | 19.30 | -6.13 | -6.82 | 58.68 | -6.48 | 59.68 | -0.34 | 0.70 | replay (not scored) |
| control_random | 11 | 121 | 12.40 | -4.71 | -12.50 | 40.00 | -4.39 | 62.26 | -8.11 | 0.01 | replay (not scored) |
| control_random_hiatr | 10 | 120 | 11.67 | -8.15 | -5.55 | 64.29 | -8.76 | 53.77 | 3.21 | 0.73 | replay (not scored) |
| dot_compressing_black | 20 | 121 | 26.45 | -4.74 | -6.76 | 56.25 | -7.20 | 58.43 | 0.45 | 0.92 | replay (not scored) |
| dot_compressing_hot | 23 | 121 | 33.88 | -6.18 | -4.33 | 63.41 | -8.28 | 56.25 | 3.95 | 0.64 | replay (not scored) |
| dot_fire_after_black | 1 | 26 | 3.85 | -7.21 | -27.67 | 0.00 | -4.42 | 64.00 | -23.25 |  | replay (not scored) |
| dot_fire_after_hot | 10 | 123 | 9.76 | -4.48 | -13.48 | 41.67 | -3.28 | 64.86 | -10.20 | 0.03 | replay (not scored) |
| hot_fire_hiatr | 8 | 103 | 8.74 | -4.77 | 6.80 | 88.89 | -5.64 | 59.57 | 12.44 | 0.32 | replay (not scored) |
| mom_run_1 | 23 | 114 | 35.96 | -5.71 | -10.19 | 51.22 | -5.97 | 60.27 | -4.22 | 0.94 | replay (not scored) |
| mom_run_2 | 15 | 120 | 17.50 | -8.43 | -4.53 | 61.90 | -7.72 | 55.56 | 3.19 | 0.28 | replay (not scored) |
| mom_run_3plus | 14 | 123 | 16.26 | -2.15 | -7.03 | 55.00 | -3.65 | 66.02 | -3.38 | 0.14 | replay (not scored) |
| score_70 | 16 | 122 | 22.95 | -5.59 | -5.00 | 60.71 | -4.99 | 62.77 | -0.02 | 0.53 | replay (not scored) |
| score_85 | 15 | 122 | 20.49 | -3.83 | -10.91 | 48.00 | -0.75 | 71.13 | -10.16 | 0.20 | replay (not scored) |
| score_92 | 9 | 83 | 12.05 | 0.06 | 4.56 | 80.00 | -0.73 | 69.86 | 5.29 | 1.00 | replay (not scored) |
| score_setup_70 | 15 | 122 | 20.49 | -5.38 | -8.07 | 56.00 | -5.12 | 61.86 | -2.95 | 0.98 | replay (not scored) |
| screener_top5 | 18 | 123 | 26.83 | -2.36 | -8.44 | 51.52 | -3.12 | 64.44 | -5.32 | 0.15 | replay (not scored) |
| time_0945-1030 | 19 | 123 | 42.28 | -6.76 | -3.65 | 69.23 | -2.50 | 70.42 | -1.15 | 0.76 | replay (not scored) |
| time_1030-1130 | 6 | 121 | 5.79 | -4.78 | -6.04 | 57.14 | -2.68 | 65.79 | -3.36 |  | replay (not scored) |
| time_1130-1300 | 13 | 121 | 17.36 | -7.23 | -5.99 | 57.14 | -7.46 | 58.00 | 1.47 | 0.31 | replay (not scored) |
| time_1300-1500 | 16 | 122 | 18.85 | -10.10 | -18.73 | 39.13 | -11.83 | 51.52 | -6.89 | 0.31 | replay (not scored) |

## plan15 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 23 | 1132 | 20.76 | -6.19 | -2.89 | 61.70 | -5.69 | 55.85 | 2.80 | 0.11 | no gain |
| control_random | 11 | 111 | 15.32 | -9.73 | 9.55 | 88.24 | -7.67 | 51.06 | 17.22 | 0.02 | too thin |
| control_random_hiatr | 9 | 106 | 14.15 | -7.39 | -7.73 | 53.33 | -5.77 | 54.95 | -1.95 | 0.46 | too thin |
| dot_compressing_black | 14 | 107 | 26.17 | -2.74 | -0.00 | 67.86 | -6.28 | 56.96 | 6.28 | 0.66 | too thin |
| dot_compressing_hot | 15 | 107 | 31.78 | -12.87 | -4.29 | 55.88 | -8.13 | 52.05 | 3.85 | 0.43 | no gain |
| dot_fire_after_black | 4 | 28 | 14.29 | -9.45 | -7.57 | 50.00 | -10.33 | 45.83 | 2.75 |  | too thin |
| dot_fire_after_hot | 8 | 106 | 9.43 | -6.60 | -8.92 | 50.00 | -6.17 | 55.21 | -2.75 | 0.77 | too thin |
| hot_fire_hiatr | 6 | 94 | 7.45 | -8.41 | -12.12 | 42.86 | -6.62 | 55.17 | -5.50 |  | too thin |
| mom_run_1 | 17 | 105 | 31.43 | -9.57 | -2.55 | 63.64 | -7.86 | 50.00 | 5.31 | 0.58 | no gain |
| mom_run_2 | 11 | 107 | 24.30 | -9.36 | -1.09 | 65.38 | -8.41 | 49.38 | 7.31 | 0.58 | too thin |
| mom_run_3plus | 10 | 109 | 11.01 | -7.74 | -11.69 | 41.67 | -5.30 | 55.67 | -6.38 | 0.33 | too thin |
| score_70 | 13 | 111 | 17.12 | -11.87 | -13.74 | 36.84 | -8.00 | 52.17 | -5.75 | 0.23 | too thin |
| score_85 | 14 | 108 | 17.59 | -8.96 | -7.09 | 52.63 | -7.72 | 51.69 | 0.64 | 0.64 | too thin |
| score_92 | 8 | 91 | 15.38 | -6.75 | -1.76 | 64.29 | -5.32 | 58.44 | 3.56 | 0.41 | too thin |
| score_setup_70 | 13 | 110 | 18.18 | -12.59 | -12.31 | 40.00 | -8.37 | 50.00 | -3.93 | 0.22 | too thin |
| screener_top5 | 14 | 110 | 18.18 | -9.13 | -7.96 | 50.00 | -8.06 | 51.11 | 0.10 | 1.00 | too thin |
| time_0945-1030 | 19 | 108 | 56.48 | -7.27 | -5.28 | 57.38 | -11.62 | 40.43 | 6.34 | 0.36 | no gain |
| time_1030-1130 | 8 | 109 | 10.09 | -4.34 | 2.43 | 72.73 | -1.54 | 64.29 | 3.97 | 0.16 | too thin |
| time_1130-1300 | 7 | 107 | 8.41 | -5.18 | 4.83 | 66.67 | -5.95 | 57.14 | 10.79 |  | too thin |
| time_1300-1500 | 14 | 111 | 19.82 | -0.95 | -0.96 | 68.18 | 1.32 | 69.66 | -2.28 | 0.33 | too thin |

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
| ALL signals (unique) | 25 | 1254 | 19.30 | -6.04 | -5.69 | 58.26 | -5.45 | 59.09 | -0.24 | 0.85 | replay (not scored) |
| control_random | 11 | 121 | 12.40 | -4.51 | -8.99 | 46.67 | -3.61 | 60.38 | -5.37 | 0.15 | replay (not scored) |
| control_random_hiatr | 10 | 120 | 11.67 | -6.91 | -5.38 | 57.14 | -7.51 | 53.77 | 2.13 | 0.95 | replay (not scored) |
| dot_compressing_black | 20 | 121 | 26.45 | -5.01 | -5.52 | 56.25 | -3.88 | 59.55 | -1.64 | 0.92 | replay (not scored) |
| dot_compressing_hot | 23 | 121 | 33.88 | -4.83 | -2.32 | 63.41 | -6.57 | 56.25 | 4.25 | 0.85 | replay (not scored) |
| dot_fire_after_black | 1 | 26 | 3.85 | -7.26 | -29.99 | 0.00 | -6.72 | 52.00 | -23.28 |  | replay (not scored) |
| dot_fire_after_hot | 10 | 123 | 9.76 | -3.87 | -12.36 | 41.67 | -5.28 | 59.46 | -7.08 | 0.02 | replay (not scored) |
| hot_fire_hiatr | 8 | 103 | 8.74 | -5.06 | 9.91 | 88.89 | -6.03 | 58.51 | 15.94 | 0.19 | replay (not scored) |
| mom_run_1 | 23 | 114 | 35.96 | -5.46 | -8.55 | 51.22 | -4.00 | 61.64 | -4.54 | 0.71 | replay (not scored) |
| mom_run_2 | 15 | 120 | 17.50 | -9.32 | 1.95 | 71.43 | -10.11 | 53.54 | 12.06 | 0.00 | replay (not scored) |
| mom_run_3plus | 14 | 123 | 16.26 | -1.14 | -8.32 | 55.00 | -3.04 | 64.08 | -5.29 | 0.12 | replay (not scored) |
| score_70 | 16 | 122 | 22.95 | -3.98 | -7.41 | 53.57 | -7.50 | 56.38 | 0.09 | 0.74 | replay (not scored) |
| score_85 | 15 | 122 | 20.49 | -2.75 | -6.55 | 56.00 | -4.61 | 61.86 | -1.95 | 0.40 | replay (not scored) |
| score_92 | 9 | 83 | 12.05 | 0.44 | 6.44 | 80.00 | -1.09 | 67.12 | 7.53 | 1.00 | replay (not scored) |
| score_setup_70 | 15 | 122 | 20.49 | -4.54 | -9.94 | 48.00 | -7.98 | 55.67 | -1.96 | 0.90 | replay (not scored) |
| screener_top5 | 18 | 123 | 26.83 | -0.92 | -6.15 | 54.55 | -5.51 | 60.00 | -0.63 | 0.60 | replay (not scored) |
| time_0945-1030 | 19 | 123 | 42.28 | -3.84 | -2.95 | 59.62 | -1.83 | 69.01 | -1.12 | 0.76 | replay (not scored) |
| time_1030-1130 | 6 | 121 | 5.79 | -2.45 | -11.91 | 28.57 | -1.61 | 68.42 | -10.30 |  | replay (not scored) |
| time_1130-1300 | 13 | 121 | 17.36 | -7.80 | -3.81 | 66.67 | -5.34 | 58.00 | 1.53 | 0.90 | replay (not scored) |
| time_1300-1500 | 16 | 122 | 18.85 | -10.80 | -20.19 | 47.83 | -8.40 | 52.53 | -11.80 | 0.29 | replay (not scored) |

## plan15 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 23 | 1125 | 20.71 | -5.73 | -3.30 | 59.23 | -6.57 | 51.35 | 3.27 | 0.16 | no gain |
| control_random | 11 | 109 | 15.60 | -4.31 | 8.21 | 82.35 | -7.18 | 51.09 | 15.39 | 0.26 | too thin |
| control_random_hiatr | 9 | 105 | 14.29 | -6.99 | -9.10 | 53.33 | -10.00 | 48.89 | 0.90 | 0.49 | too thin |
| dot_compressing_black | 14 | 107 | 26.17 | -3.71 | -0.71 | 60.71 | -7.99 | 46.84 | 7.28 | 0.71 | too thin |
| dot_compressing_hot | 15 | 106 | 32.08 | -9.34 | -9.65 | 47.06 | -5.36 | 50.00 | -4.29 | 0.43 | no gain |
| dot_fire_after_black | 4 | 28 | 14.29 | -7.22 | -4.89 | 50.00 | -6.12 | 50.00 | 1.22 |  | too thin |
| dot_fire_after_hot | 8 | 106 | 9.43 | -4.01 | -6.83 | 40.00 | -4.60 | 54.17 | -2.23 | 0.99 | too thin |
| hot_fire_hiatr | 6 | 94 | 7.45 | -6.95 | -1.78 | 57.14 | -8.93 | 50.57 | 7.16 |  | too thin |
| mom_run_1 | 17 | 104 | 31.73 | -8.12 | -7.93 | 54.55 | -8.08 | 43.66 | 0.15 | 0.42 | no gain |
| mom_run_2 | 11 | 106 | 24.53 | -7.08 | 1.12 | 65.38 | -8.66 | 43.75 | 9.78 | 0.60 | too thin |
| mom_run_3plus | 10 | 108 | 11.11 | -6.88 | -8.03 | 41.67 | -6.10 | 52.08 | -1.93 | 0.28 | too thin |
| score_70 | 13 | 110 | 17.27 | -7.05 | -11.07 | 42.11 | -6.63 | 49.45 | -4.43 | 0.48 | too thin |
| score_85 | 14 | 107 | 17.76 | -7.67 | -6.97 | 57.89 | -7.18 | 47.73 | 0.21 | 0.99 | too thin |
| score_92 | 8 | 90 | 14.44 | -6.65 | -1.83 | 61.54 | -4.80 | 55.84 | 2.98 | 0.68 | too thin |
| score_setup_70 | 13 | 109 | 18.35 | -8.05 | -12.17 | 40.00 | -6.85 | 47.19 | -5.31 | 0.32 | too thin |
| screener_top5 | 14 | 109 | 18.35 | -5.63 | -6.53 | 50.00 | -5.79 | 48.31 | -0.74 | 0.99 | too thin |
| time_0945-1030 | 19 | 108 | 56.48 | -9.40 | -5.45 | 57.38 | -14.76 | 34.04 | 9.31 | 0.06 | no gain |
| time_1030-1130 | 8 | 109 | 10.09 | -5.17 | -1.18 | 63.64 | -4.13 | 59.18 | 2.95 | 0.10 | too thin |
| time_1130-1300 | 7 | 106 | 7.55 | -6.52 | -0.76 | 62.50 | -7.72 | 54.08 | 6.95 |  | too thin |
| time_1300-1500 | 14 | 110 | 19.09 | -0.52 | 0.47 | 66.67 | 1.37 | 65.17 | -0.90 | 0.45 | too thin |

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
| ALL signals (unique) | 25 | 1254 | 19.30 | -6.02 | -6.14 | 52.48 | -6.15 | 54.05 | 0.01 | 0.92 | replay (not scored) |
| control_random | 11 | 121 | 12.40 | -4.55 | -11.19 | 33.33 | -2.84 | 57.55 | -8.35 | 0.01 | replay (not scored) |
| control_random_hiatr | 10 | 120 | 11.67 | -7.15 | -6.36 | 57.14 | -7.38 | 54.72 | 1.02 | 0.64 | replay (not scored) |
| dot_compressing_black | 20 | 121 | 26.45 | -5.49 | -6.12 | 53.12 | -7.53 | 52.81 | 1.42 | 0.87 | replay (not scored) |
| dot_compressing_hot | 23 | 121 | 33.88 | -7.47 | -4.12 | 56.10 | -8.29 | 47.50 | 4.17 | 0.83 | replay (not scored) |
| dot_fire_after_black | 1 | 26 | 3.85 | -7.37 | -14.20 | 0.00 | -6.25 | 56.00 | -7.96 |  | replay (not scored) |
| dot_fire_after_hot | 10 | 123 | 9.76 | -4.21 | -7.04 | 41.67 | -3.45 | 56.76 | -3.59 | 0.08 | replay (not scored) |
| hot_fire_hiatr | 8 | 103 | 8.74 | -4.00 | 4.36 | 77.78 | -4.77 | 59.57 | 9.13 | 0.63 | replay (not scored) |
| mom_run_1 | 23 | 114 | 35.96 | -7.15 | -9.01 | 43.90 | -5.77 | 52.05 | -3.24 | 0.91 | replay (not scored) |
| mom_run_2 | 15 | 120 | 17.50 | -6.92 | -2.31 | 47.62 | -7.14 | 51.52 | 4.83 | 0.03 | replay (not scored) |
| mom_run_3plus | 14 | 123 | 16.26 | -2.13 | -5.93 | 55.00 | -3.33 | 58.25 | -2.60 | 0.21 | replay (not scored) |
| score_70 | 16 | 122 | 22.95 | -5.50 | -4.14 | 53.57 | -4.71 | 56.38 | 0.57 | 0.69 | replay (not scored) |
| score_85 | 15 | 122 | 20.49 | -4.63 | -8.80 | 44.00 | -2.13 | 61.86 | -6.66 | 0.53 | replay (not scored) |
| score_92 | 9 | 83 | 12.05 | 0.84 | 6.16 | 80.00 | -0.50 | 65.75 | 6.66 | 0.79 | replay (not scored) |
| score_setup_70 | 15 | 122 | 20.49 | -5.97 | -5.27 | 52.00 | -5.05 | 55.67 | -0.23 | 0.99 | replay (not scored) |
| screener_top5 | 18 | 123 | 26.83 | -2.48 | -5.64 | 54.55 | -3.48 | 55.56 | -2.16 | 0.36 | replay (not scored) |
| time_0945-1030 | 19 | 123 | 42.28 | -5.75 | -3.27 | 61.54 | -4.07 | 63.38 | 0.80 | 0.80 | replay (not scored) |
| time_1030-1130 | 6 | 121 | 5.79 | -4.92 | -9.91 | 28.57 | -2.69 | 60.53 | -7.23 |  | replay (not scored) |
| time_1130-1300 | 13 | 121 | 17.36 | -7.30 | -4.18 | 57.14 | -7.86 | 50.00 | 3.68 | 0.81 | replay (not scored) |
| time_1300-1500 | 16 | 122 | 18.85 | -10.25 | -14.79 | 43.48 | -10.06 | 45.45 | -4.73 | 0.60 | replay (not scored) |

The LITE rule (ribbon + momentum only, no squeeze condition) is in data/confirm5_summary.csv (level = lite).
