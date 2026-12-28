# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 25 | 1225 | 20.24 | -6.40 | -4.24 | 62.90 | -6.76 | 57.52 | 2.52 | 0.08 | no gain |
| control_random | 11 | 119 | 14.29 | -9.18 | 7.78 | 88.24 | -9.05 | 51.96 | 16.84 | 0.02 | too thin |
| control_random_hiatr | 10 | 117 | 14.53 | -8.03 | -17.54 | 47.06 | -6.58 | 57.00 | -10.96 | 0.26 | too thin |
| dot_compressing_black | 15 | 117 | 23.93 | -3.52 | -0.17 | 71.43 | -4.83 | 62.92 | 4.67 | 0.69 | too thin |
| dot_compressing_hot | 16 | 116 | 31.03 | -12.00 | -5.66 | 55.56 | -7.62 | 57.50 | 1.96 | 0.61 | no gain |
| dot_fire_after_black | 4 | 30 | 13.33 | -8.80 | -8.57 | 50.00 | -9.29 | 50.00 | 0.72 |  | too thin |
| dot_fire_after_hot | 8 | 115 | 8.70 | -5.42 | -9.92 | 50.00 | -7.04 | 57.14 | -2.88 | 0.72 | too thin |
| hot_fire_hiatr | 6 | 102 | 6.86 | -7.68 | -12.98 | 42.86 | -8.17 | 54.74 | -4.81 |  | too thin |
| mom_run_1 | 19 | 113 | 30.97 | -10.39 | -4.44 | 60.00 | -8.73 | 53.85 | 4.29 | 0.82 | no gain |
| mom_run_2 | 13 | 116 | 24.14 | -9.07 | -0.47 | 71.43 | -9.25 | 51.14 | 8.78 | 0.39 | too thin |
| mom_run_3plus | 10 | 117 | 10.26 | -7.30 | -12.52 | 41.67 | -6.92 | 56.19 | -5.60 | 0.32 | too thin |
| score_70 | 13 | 120 | 15.83 | -9.38 | -14.48 | 36.84 | -8.99 | 53.47 | -5.49 | 0.13 | too thin |
| score_85 | 14 | 117 | 16.24 | -7.27 | -8.14 | 52.63 | -9.72 | 52.04 | 1.58 | 0.49 | too thin |
| score_92 | 8 | 97 | 14.43 | -6.46 | -3.05 | 64.29 | -5.74 | 60.24 | 2.69 | 0.80 | too thin |
| score_setup_70 | 13 | 119 | 16.81 | -9.62 | -13.11 | 40.00 | -8.75 | 53.54 | -4.35 | 0.03 | too thin |
| screener_top5 | 14 | 119 | 16.81 | -8.16 | -8.96 | 50.00 | -8.80 | 54.55 | -0.16 | 0.63 | too thin |
| time_0945-1030 | 22 | 118 | 54.24 | -6.55 | -6.00 | 59.38 | -11.72 | 44.44 | 5.72 | 0.32 | no gain |
| time_1030-1130 | 8 | 119 | 9.24 | -5.31 | 0.98 | 72.73 | -3.10 | 65.74 | 4.08 | 0.16 | too thin |
| time_1130-1300 | 9 | 115 | 8.70 | -6.13 | 4.65 | 70.00 | -8.06 | 54.29 | 12.71 | 0.00 | too thin |
| time_1300-1500 | 16 | 118 | 21.19 | -2.75 | -0.48 | 72.00 | -1.30 | 73.12 | 0.81 | 0.89 | too thin |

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
| ALL signals (unique) | 24 | 1182 | 19.29 | -5.85 | -5.53 | 60.96 | -5.46 | 62.05 | -0.07 | 0.71 | replay (not scored) |
| control_random | 10 | 115 | 12.17 | -4.88 | -8.50 | 50.00 | -3.31 | 64.36 | -5.19 | 0.06 | replay (not scored) |
| control_random_hiatr | 10 | 113 | 12.39 | -6.59 | -6.52 | 57.14 | -5.35 | 59.60 | -1.17 | 0.88 | replay (not scored) |
| dot_compressing_black | 19 | 114 | 26.32 | -4.99 | -6.90 | 56.67 | -3.27 | 65.48 | -3.63 | 0.60 | replay (not scored) |
| dot_compressing_hot | 21 | 114 | 33.33 | -4.37 | -2.50 | 65.79 | -5.91 | 61.84 | 3.41 | 0.98 | replay (not scored) |
| dot_fire_after_black | 1 | 26 | 3.85 | -7.41 | -29.99 | 0.00 | -6.74 | 56.00 | -23.26 |  | replay (not scored) |
| dot_fire_after_hot | 8 | 116 | 8.62 | -2.64 | -6.63 | 60.00 | -5.90 | 60.38 | -0.73 | 0.32 | replay (not scored) |
| hot_fire_hiatr | 6 | 96 | 7.29 | -5.66 | 6.74 | 85.71 | -4.45 | 64.04 | 11.19 |  | replay (not scored) |
| mom_run_1 | 21 | 107 | 35.51 | -6.03 | -6.56 | 57.89 | -3.68 | 65.22 | -2.89 | 0.95 | replay (not scored) |
| mom_run_2 | 14 | 116 | 17.24 | -9.24 | -0.10 | 70.00 | -11.38 | 55.21 | 11.28 | 0.00 | replay (not scored) |
| mom_run_3plus | 12 | 115 | 14.78 | -0.60 | -5.83 | 64.71 | -4.06 | 66.33 | -1.76 | 0.21 | replay (not scored) |
| score_70 | 14 | 116 | 20.69 | -2.96 | -4.80 | 62.50 | -6.58 | 60.87 | 1.79 | 0.83 | replay (not scored) |
| score_85 | 13 | 116 | 18.10 | -1.99 | -5.50 | 61.90 | -3.97 | 65.26 | -1.53 | 0.69 | replay (not scored) |
| score_92 | 7 | 76 | 10.53 | -1.04 | 7.99 | 87.50 | -0.72 | 70.59 | 8.70 |  | replay (not scored) |
| score_setup_70 | 13 | 116 | 18.10 | -3.53 | -7.15 | 57.14 | -7.13 | 60.00 | -0.02 | 0.99 | replay (not scored) |
| screener_top5 | 15 | 113 | 24.78 | 0.30 | -4.58 | 60.71 | -5.14 | 63.53 | 0.56 | 0.42 | replay (not scored) |
| time_0945-1030 | 18 | 115 | 43.48 | -2.51 | -2.31 | 64.00 | 0.47 | 73.85 | -2.78 | 0.93 | replay (not scored) |
| time_1030-1130 | 6 | 117 | 5.98 | -3.61 | -12.76 | 42.86 | -2.34 | 70.00 | -10.42 |  | replay (not scored) |
| time_1130-1300 | 12 | 113 | 17.70 | -8.78 | -8.01 | 60.00 | -7.39 | 55.91 | -0.62 | 0.50 | replay (not scored) |
| time_1300-1500 | 16 | 115 | 20.00 | -9.97 | -15.99 | 52.17 | -9.00 | 54.35 | -6.98 | 0.84 | replay (not scored) |

## plan13 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 25 | 1178 | 20.54 | -7.04 | -4.48 | 62.40 | -7.94 | 54.59 | 3.46 | 0.16 | no gain |
| control_random | 11 | 114 | 14.91 | -5.41 | 7.81 | 88.24 | -8.53 | 53.61 | 16.34 | 0.11 | too thin |
| control_random_hiatr | 10 | 114 | 14.91 | -9.22 | -10.34 | 52.94 | -10.10 | 51.55 | -0.25 | 0.43 | too thin |
| dot_compressing_black | 15 | 113 | 23.89 | -5.56 | 0.03 | 70.37 | -8.82 | 51.16 | 8.85 | 0.37 | too thin |
| dot_compressing_hot | 15 | 107 | 30.84 | -10.76 | -9.91 | 51.52 | -5.98 | 56.76 | -3.93 | 0.37 | no gain |
| dot_fire_after_black | 4 | 29 | 13.79 | -11.15 | -8.10 | 50.00 | -11.72 | 48.00 | 3.62 |  | too thin |
| dot_fire_after_hot | 8 | 110 | 9.09 | -4.52 | -8.29 | 50.00 | -5.43 | 59.00 | -2.86 | 0.89 | too thin |
| hot_fire_hiatr | 6 | 99 | 7.07 | -8.60 | -6.87 | 57.14 | -10.90 | 48.91 | 4.04 |  | too thin |
| mom_run_1 | 18 | 108 | 31.48 | -9.07 | -3.99 | 64.71 | -9.49 | 48.65 | 5.50 | 0.55 | no gain |
| mom_run_2 | 12 | 113 | 23.89 | -7.34 | -0.18 | 70.37 | -10.62 | 46.51 | 10.44 | 0.56 | too thin |
| mom_run_3plus | 10 | 110 | 10.91 | -7.18 | -12.51 | 41.67 | -6.31 | 57.14 | -6.20 | 0.20 | too thin |
| score_70 | 13 | 116 | 16.38 | -8.49 | -8.43 | 52.63 | -6.80 | 54.64 | -1.63 | 0.50 | too thin |
| score_85 | 14 | 112 | 16.96 | -8.89 | -2.34 | 68.42 | -7.02 | 54.84 | 4.67 | 0.94 | too thin |
| score_92 | 8 | 95 | 14.74 | -8.06 | 1.05 | 71.43 | -8.06 | 54.32 | 9.11 | 0.44 | too thin |
| score_setup_70 | 13 | 115 | 17.39 | -9.60 | -9.66 | 50.00 | -7.17 | 53.68 | -2.49 | 0.29 | too thin |
| screener_top5 | 14 | 114 | 17.54 | -7.11 | -6.57 | 55.00 | -7.49 | 53.19 | 0.91 | 0.88 | too thin |
| time_0945-1030 | 21 | 112 | 56.25 | -9.12 | -6.56 | 57.14 | -15.43 | 40.82 | 8.88 | 0.05 | no gain |
| time_1030-1130 | 8 | 115 | 9.57 | -5.25 | -3.70 | 63.64 | -4.38 | 61.54 | 0.68 | 0.29 | too thin |
| time_1130-1300 | 8 | 110 | 9.09 | -7.37 | -2.51 | 70.00 | -9.78 | 53.00 | 7.27 | 0.17 | too thin |
| time_1300-1500 | 16 | 116 | 21.55 | -3.26 | -3.57 | 68.00 | -1.56 | 70.33 | -2.01 | 0.85 | too thin |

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
| ALL signals (unique) | 24 | 1182 | 19.29 | -6.39 | -6.67 | 59.21 | -6.71 | 59.01 | 0.04 | 0.69 | replay (not scored) |
| control_random | 10 | 115 | 12.17 | -4.85 | -10.94 | 42.86 | -4.44 | 62.38 | -6.50 | 0.00 | replay (not scored) |
| control_random_hiatr | 10 | 113 | 12.39 | -7.72 | -5.55 | 64.29 | -7.33 | 55.56 | 1.78 | 0.73 | replay (not scored) |
| dot_compressing_black | 19 | 114 | 26.32 | -4.55 | -4.64 | 60.00 | -7.92 | 57.14 | 3.28 | 0.72 | replay (not scored) |
| dot_compressing_hot | 21 | 114 | 33.33 | -6.05 | -4.56 | 63.16 | -7.98 | 56.58 | 3.42 | 0.72 | replay (not scored) |
| dot_fire_after_black | 1 | 26 | 3.85 | -7.21 | -27.67 | 0.00 | -4.42 | 64.00 | -23.25 |  | replay (not scored) |
| dot_fire_after_hot | 8 | 116 | 8.62 | -4.44 | -10.65 | 50.00 | -3.62 | 64.15 | -7.03 | 0.12 | replay (not scored) |
| hot_fire_hiatr | 6 | 96 | 7.29 | -5.60 | 5.03 | 85.71 | -6.18 | 58.43 | 11.21 |  | replay (not scored) |
| mom_run_1 | 21 | 107 | 35.51 | -5.19 | -10.95 | 50.00 | -5.05 | 60.87 | -5.90 | 0.44 | replay (not scored) |
| mom_run_2 | 14 | 116 | 17.24 | -8.80 | -5.41 | 60.00 | -7.93 | 55.21 | 2.53 | 0.37 | replay (not scored) |
| mom_run_3plus | 12 | 115 | 14.78 | -1.53 | -5.63 | 58.82 | -3.36 | 66.33 | -2.28 | 0.17 | replay (not scored) |
| score_70 | 14 | 116 | 20.69 | -5.29 | -4.51 | 62.50 | -4.65 | 63.04 | 0.14 | 0.69 | replay (not scored) |
| score_85 | 13 | 116 | 18.10 | -3.44 | -11.47 | 47.62 | -0.34 | 71.58 | -11.13 | 0.17 | replay (not scored) |
| score_92 | 7 | 76 | 10.53 | -1.13 | 2.45 | 75.00 | -1.74 | 67.65 | 4.19 |  | replay (not scored) |
| score_setup_70 | 13 | 116 | 18.10 | -5.07 | -8.08 | 57.14 | -4.80 | 62.11 | -3.28 | 0.81 | replay (not scored) |
| screener_top5 | 15 | 113 | 24.78 | -2.04 | -9.36 | 50.00 | -2.80 | 64.71 | -6.56 | 0.10 | replay (not scored) |
| time_0945-1030 | 18 | 115 | 43.48 | -7.05 | -2.63 | 72.00 | -2.92 | 69.23 | 0.29 | 0.69 | replay (not scored) |
| time_1030-1130 | 6 | 117 | 5.98 | -4.99 | -6.04 | 57.14 | -2.86 | 65.45 | -3.18 |  | replay (not scored) |
| time_1130-1300 | 12 | 113 | 17.70 | -8.66 | -6.94 | 55.00 | -9.00 | 54.84 | 2.06 | 0.31 | replay (not scored) |
| time_1300-1500 | 16 | 115 | 20.00 | -10.15 | -18.73 | 39.13 | -12.04 | 51.09 | -6.69 | 0.34 | replay (not scored) |

## plan15 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 25 | 1226 | 20.31 | -7.10 | -3.99 | 60.24 | -6.79 | 54.25 | 2.80 | 0.06 | no gain |
| control_random | 11 | 119 | 14.29 | -9.59 | 9.55 | 88.24 | -9.14 | 49.02 | 18.69 | 0.03 | too thin |
| control_random_hiatr | 10 | 117 | 14.53 | -9.64 | -16.60 | 47.06 | -6.76 | 54.00 | -9.84 | 0.33 | too thin |
| dot_compressing_black | 15 | 118 | 23.73 | -3.79 | -0.00 | 67.86 | -5.88 | 57.78 | 5.88 | 0.66 | too thin |
| dot_compressing_hot | 16 | 115 | 31.30 | -12.75 | -4.52 | 55.56 | -8.26 | 51.90 | 3.74 | 0.28 | no gain |
| dot_fire_after_black | 4 | 30 | 13.33 | -9.33 | -7.57 | 50.00 | -10.03 | 46.15 | 2.46 |  | too thin |
| dot_fire_after_hot | 8 | 115 | 8.70 | -7.14 | -8.92 | 50.00 | -7.25 | 54.29 | -1.67 | 0.77 | too thin |
| hot_fire_hiatr | 6 | 102 | 6.86 | -9.88 | -12.12 | 42.86 | -8.38 | 52.63 | -3.74 |  | too thin |
| mom_run_1 | 19 | 112 | 31.25 | -11.58 | -4.29 | 60.00 | -10.39 | 46.75 | 6.11 | 0.68 | no gain |
| mom_run_2 | 13 | 117 | 23.93 | -9.99 | -2.73 | 60.71 | -9.58 | 47.19 | 6.85 | 0.54 | too thin |
| mom_run_3plus | 10 | 116 | 10.34 | -8.61 | -11.69 | 41.67 | -6.46 | 53.85 | -5.23 | 0.33 | too thin |
| score_70 | 13 | 120 | 15.83 | -12.15 | -13.74 | 36.84 | -8.96 | 51.49 | -4.79 | 0.23 | too thin |
| score_85 | 14 | 117 | 16.24 | -9.95 | -7.09 | 52.63 | -9.46 | 50.00 | 2.37 | 0.67 | too thin |
| score_92 | 8 | 98 | 14.29 | -7.92 | -1.76 | 64.29 | -6.88 | 55.95 | 5.12 | 0.41 | too thin |
| score_setup_70 | 13 | 119 | 16.81 | -12.81 | -12.31 | 40.00 | -9.32 | 49.49 | -2.99 | 0.22 | too thin |
| screener_top5 | 14 | 119 | 16.81 | -9.75 | -7.96 | 50.00 | -9.17 | 50.51 | 1.21 | 1.00 | too thin |
| time_0945-1030 | 22 | 118 | 54.24 | -7.25 | -6.24 | 56.25 | -10.12 | 44.44 | 3.87 | 0.51 | no gain |
| time_1030-1130 | 8 | 118 | 9.32 | -5.38 | 2.43 | 72.73 | -3.35 | 62.62 | 5.78 | 0.16 | too thin |
| time_1130-1300 | 9 | 116 | 9.48 | -6.30 | 3.86 | 63.64 | -7.02 | 54.29 | 10.88 | 0.00 | too thin |
| time_1300-1500 | 16 | 118 | 21.19 | -1.66 | 0.96 | 72.00 | -0.11 | 68.82 | 1.06 | 0.94 | too thin |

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
| ALL signals (unique) | 24 | 1182 | 19.29 | -6.40 | -5.81 | 58.33 | -5.90 | 58.28 | 0.10 | 0.60 | replay (not scored) |
| control_random | 10 | 115 | 12.17 | -5.06 | -10.70 | 42.86 | -3.98 | 59.41 | -6.72 | 0.09 | replay (not scored) |
| control_random_hiatr | 10 | 113 | 12.39 | -7.07 | -5.38 | 57.14 | -7.23 | 54.55 | 1.85 | 0.95 | replay (not scored) |
| dot_compressing_black | 19 | 114 | 26.32 | -5.53 | -5.77 | 56.67 | -4.50 | 58.33 | -1.26 | 0.85 | replay (not scored) |
| dot_compressing_hot | 21 | 114 | 33.33 | -4.90 | -2.44 | 63.16 | -6.60 | 56.58 | 4.15 | 0.94 | replay (not scored) |
| dot_fire_after_black | 1 | 26 | 3.85 | -7.26 | -29.99 | 0.00 | -6.72 | 52.00 | -23.28 |  | replay (not scored) |
| dot_fire_after_hot | 8 | 116 | 8.62 | -3.95 | -9.78 | 50.00 | -5.83 | 58.49 | -3.96 | 0.06 | replay (not scored) |
| hot_fire_hiatr | 6 | 96 | 7.29 | -6.08 | 8.45 | 85.71 | -6.72 | 57.30 | 15.17 |  | replay (not scored) |
| mom_run_1 | 21 | 107 | 35.51 | -5.94 | -9.07 | 50.00 | -4.16 | 60.87 | -4.91 | 0.73 | replay (not scored) |
| mom_run_2 | 14 | 116 | 17.24 | -9.78 | 1.30 | 70.00 | -10.49 | 53.12 | 11.79 | 0.00 | replay (not scored) |
| mom_run_3plus | 12 | 115 | 14.78 | -0.74 | -7.09 | 58.82 | -3.04 | 64.29 | -4.05 | 0.13 | replay (not scored) |
| score_70 | 14 | 116 | 20.69 | -3.83 | -7.36 | 54.17 | -7.49 | 56.52 | 0.13 | 0.92 | replay (not scored) |
| score_85 | 13 | 116 | 18.10 | -2.53 | -6.33 | 57.14 | -4.54 | 62.11 | -1.79 | 0.54 | replay (not scored) |
| score_92 | 7 | 76 | 10.53 | -0.35 | 4.30 | 75.00 | -1.63 | 66.18 | 5.92 |  | replay (not scored) |
| score_setup_70 | 13 | 116 | 18.10 | -4.42 | -10.37 | 47.62 | -7.98 | 55.79 | -2.38 | 0.89 | replay (not scored) |
| screener_top5 | 15 | 113 | 24.78 | -0.42 | -7.05 | 53.57 | -5.73 | 60.00 | -1.31 | 0.47 | replay (not scored) |
| time_0945-1030 | 18 | 115 | 43.48 | -2.83 | -1.92 | 62.00 | -1.86 | 69.23 | -0.06 | 0.81 | replay (not scored) |
| time_1030-1130 | 6 | 117 | 5.98 | -3.04 | -11.91 | 28.57 | -1.76 | 68.18 | -10.15 |  | replay (not scored) |
| time_1130-1300 | 12 | 113 | 17.70 | -9.02 | -4.75 | 65.00 | -6.85 | 54.84 | 2.10 | 0.90 | replay (not scored) |
| time_1300-1500 | 16 | 115 | 20.00 | -11.15 | -20.19 | 47.83 | -8.76 | 52.17 | -11.43 | 0.33 | replay (not scored) |

## plan15 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 25 | 1207 | 20.55 | -6.31 | -3.99 | 57.26 | -7.20 | 49.64 | 3.20 | 0.14 | no gain |
| control_random | 11 | 118 | 14.41 | -4.38 | 8.21 | 82.35 | -6.93 | 50.50 | 15.14 | 0.39 | too thin |
| control_random_hiatr | 10 | 114 | 14.91 | -9.10 | -13.43 | 47.06 | -10.85 | 47.42 | -2.58 | 0.46 | too thin |
| dot_compressing_black | 15 | 116 | 24.14 | -4.64 | -0.71 | 60.71 | -7.92 | 47.73 | 7.21 | 0.68 | too thin |
| dot_compressing_hot | 16 | 114 | 31.58 | -9.49 | -11.45 | 44.44 | -4.99 | 50.00 | -6.46 | 0.29 | no gain |
| dot_fire_after_black | 4 | 29 | 13.79 | -7.20 | -4.89 | 50.00 | -7.02 | 48.00 | 2.12 |  | too thin |
| dot_fire_after_hot | 8 | 112 | 8.93 | -4.23 | -6.83 | 40.00 | -5.89 | 51.96 | -0.95 | 0.99 | too thin |
| hot_fire_hiatr | 6 | 99 | 7.07 | -8.38 | -1.78 | 57.14 | -10.89 | 47.83 | 9.11 |  | too thin |
| mom_run_1 | 19 | 111 | 31.53 | -9.05 | -8.31 | 51.43 | -9.08 | 40.79 | 0.77 | 0.38 | no gain |
| mom_run_2 | 13 | 116 | 24.14 | -7.21 | 0.30 | 60.71 | -9.27 | 42.05 | 9.57 | 0.49 | too thin |
| mom_run_3plus | 10 | 114 | 10.53 | -7.23 | -8.03 | 41.67 | -6.86 | 50.00 | -1.17 | 0.28 | too thin |
| score_70 | 13 | 117 | 16.24 | -7.25 | -11.07 | 42.11 | -7.63 | 47.96 | -3.44 | 0.48 | too thin |
| score_85 | 14 | 113 | 16.81 | -8.16 | -6.97 | 57.89 | -8.49 | 44.68 | 1.52 | 0.92 | too thin |
| score_92 | 8 | 97 | 14.43 | -7.88 | -1.81 | 57.14 | -6.50 | 53.01 | 4.69 | 0.68 | too thin |
| score_setup_70 | 13 | 116 | 17.24 | -8.19 | -12.17 | 40.00 | -7.85 | 45.83 | -4.32 | 0.32 | too thin |
| screener_top5 | 14 | 116 | 17.24 | -5.91 | -6.53 | 50.00 | -6.82 | 46.88 | 0.29 | 0.99 | too thin |
| time_0945-1030 | 21 | 115 | 54.78 | -9.17 | -6.07 | 55.56 | -14.10 | 34.62 | 8.03 | 0.06 | no gain |
| time_1030-1130 | 8 | 117 | 9.40 | -5.60 | -1.18 | 63.64 | -4.89 | 57.55 | 3.71 | 0.10 | too thin |
| time_1130-1300 | 9 | 116 | 9.48 | -7.31 | -7.61 | 45.45 | -7.95 | 51.43 | 0.34 | 1.00 | too thin |
| time_1300-1500 | 15 | 117 | 21.37 | -0.50 | 2.30 | 72.00 | 0.67 | 64.13 | 1.63 | 0.87 | too thin |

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
| ALL signals (unique) | 24 | 1182 | 19.29 | -6.33 | -6.22 | 52.63 | -6.40 | 53.25 | 0.18 | 0.63 | replay (not scored) |
| control_random | 10 | 115 | 12.17 | -4.51 | -9.54 | 35.71 | -2.88 | 57.43 | -6.67 | 0.02 | replay (not scored) |
| control_random_hiatr | 10 | 113 | 12.39 | -6.71 | -6.36 | 57.14 | -5.90 | 56.57 | -0.46 | 0.64 | replay (not scored) |
| dot_compressing_black | 19 | 114 | 26.32 | -5.70 | -5.03 | 56.67 | -7.71 | 52.38 | 2.68 | 0.91 | replay (not scored) |
| dot_compressing_hot | 21 | 114 | 33.33 | -7.60 | -4.44 | 55.26 | -8.24 | 47.37 | 3.80 | 0.91 | replay (not scored) |
| dot_fire_after_black | 1 | 26 | 3.85 | -7.37 | -14.20 | 0.00 | -6.25 | 56.00 | -7.96 |  | replay (not scored) |
| dot_fire_after_hot | 8 | 116 | 8.62 | -4.15 | -4.44 | 50.00 | -3.68 | 56.60 | -0.76 | 0.28 | replay (not scored) |
| hot_fire_hiatr | 6 | 96 | 7.29 | -4.89 | 1.32 | 71.43 | -5.34 | 58.43 | 6.67 |  | replay (not scored) |
| mom_run_1 | 21 | 107 | 35.51 | -6.82 | -9.84 | 42.11 | -4.90 | 52.17 | -4.94 | 0.46 | replay (not scored) |
| mom_run_2 | 14 | 116 | 17.24 | -7.40 | -3.18 | 45.00 | -7.54 | 51.04 | 4.37 | 0.06 | replay (not scored) |
| mom_run_3plus | 12 | 115 | 14.78 | -1.37 | -4.46 | 58.82 | -2.87 | 59.18 | -1.58 | 0.19 | replay (not scored) |
| score_70 | 14 | 116 | 20.69 | -5.25 | -3.67 | 54.17 | -4.40 | 56.52 | 0.72 | 0.81 | replay (not scored) |
| score_85 | 13 | 116 | 18.10 | -4.33 | -9.15 | 42.86 | -1.77 | 62.11 | -7.37 | 0.44 | replay (not scored) |
| score_92 | 7 | 76 | 10.53 | -0.40 | 3.95 | 75.00 | -1.59 | 63.24 | 5.54 |  | replay (not scored) |
| score_setup_70 | 13 | 116 | 18.10 | -5.74 | -4.95 | 52.38 | -4.75 | 55.79 | -0.20 | 0.86 | replay (not scored) |
| screener_top5 | 15 | 113 | 24.78 | -2.51 | -6.82 | 53.57 | -3.43 | 55.29 | -3.40 | 0.24 | replay (not scored) |
| time_0945-1030 | 18 | 115 | 43.48 | -6.10 | -2.50 | 64.00 | -4.69 | 61.54 | 2.19 | 0.58 | replay (not scored) |
| time_1030-1130 | 6 | 117 | 5.98 | -5.19 | -9.91 | 28.57 | -2.92 | 60.00 | -6.99 |  | replay (not scored) |
| time_1130-1300 | 12 | 113 | 17.70 | -8.37 | -5.14 | 55.00 | -9.52 | 46.24 | 4.37 | 0.86 | replay (not scored) |
| time_1300-1500 | 16 | 115 | 20.00 | -10.63 | -14.79 | 43.48 | -10.52 | 44.57 | -4.27 | 0.66 | replay (not scored) |

The LITE rule (ribbon + momentum only, no squeeze condition) is in data/confirm5_summary.csv (level = lite).
