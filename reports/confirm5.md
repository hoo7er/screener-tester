# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 24 | 1167 | 20.48 | -5.53 | -3.04 | 64.02 | -5.80 | 58.94 | 2.75 | 0.07 | no gain |
| control_random | 11 | 112 | 15.18 | -8.78 | 7.78 | 88.24 | -7.32 | 54.74 | 15.10 | 0.02 | too thin |
| control_random_hiatr | 9 | 109 | 13.76 | -6.36 | -8.79 | 53.33 | -5.89 | 57.45 | -2.90 | 0.46 | too thin |
| dot_compressing_black | 15 | 112 | 25.00 | -2.49 | -0.17 | 71.43 | -3.88 | 64.29 | 3.72 | 0.69 | too thin |
| dot_compressing_hot | 16 | 110 | 31.82 | -11.05 | -4.56 | 57.14 | -6.90 | 58.67 | 2.34 | 0.75 | no gain |
| dot_fire_after_black | 4 | 30 | 13.33 | -8.80 | -8.57 | 50.00 | -9.29 | 50.00 | 0.72 |  | too thin |
| dot_fire_after_hot | 8 | 111 | 9.01 | -4.25 | -9.92 | 50.00 | -5.81 | 58.42 | -4.11 | 0.72 | too thin |
| hot_fire_hiatr | 6 | 97 | 7.22 | -6.21 | -12.98 | 42.86 | -7.16 | 55.56 | -5.82 |  | too thin |
| mom_run_1 | 19 | 108 | 32.41 | -8.59 | -4.44 | 60.00 | -6.55 | 56.16 | 2.11 | 0.84 | no gain |
| mom_run_2 | 12 | 112 | 24.11 | -8.16 | 1.73 | 74.07 | -8.68 | 51.76 | 10.41 | 0.21 | too thin |
| mom_run_3plus | 10 | 112 | 10.71 | -6.35 | -12.52 | 41.67 | -6.14 | 58.00 | -6.38 | 0.30 | too thin |
| score_70 | 13 | 115 | 16.52 | -8.56 | -14.48 | 36.84 | -8.01 | 54.17 | -6.47 | 0.13 | too thin |
| score_85 | 14 | 111 | 17.12 | -5.84 | -8.14 | 52.63 | -8.24 | 53.26 | 0.10 | 0.41 | too thin |
| score_92 | 8 | 94 | 14.89 | -6.44 | -3.05 | 64.29 | -5.69 | 60.00 | 2.64 | 0.80 | too thin |
| score_setup_70 | 13 | 114 | 17.54 | -8.82 | -13.11 | 40.00 | -7.74 | 54.26 | -5.37 | 0.03 | too thin |
| screener_top5 | 14 | 113 | 17.70 | -6.79 | -8.96 | 50.00 | -7.38 | 55.91 | -1.58 | 0.63 | too thin |
| time_0945-1030 | 20 | 111 | 54.95 | -6.13 | -4.99 | 60.66 | -11.72 | 44.00 | 6.74 | 0.22 | no gain |
| time_1030-1130 | 8 | 113 | 9.73 | -4.72 | 0.98 | 72.73 | -2.10 | 66.67 | 3.08 | 0.16 | too thin |
| time_1130-1300 | 8 | 110 | 9.09 | -5.75 | 4.65 | 70.00 | -7.55 | 56.00 | 12.20 | 0.00 | too thin |
| time_1300-1500 | 14 | 113 | 20.35 | -1.76 | -1.66 | 69.57 | 0.27 | 74.44 | -1.92 | 0.19 | too thin |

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
| ALL signals (unique) | 24 | 1211 | 19.16 | -5.89 | -5.75 | 60.78 | -5.45 | 62.10 | -0.31 | 0.75 | replay (not scored) |
| control_random | 11 | 119 | 12.61 | -4.28 | -7.07 | 53.33 | -2.84 | 65.38 | -4.23 | 0.03 | replay (not scored) |
| control_random_hiatr | 10 | 116 | 12.07 | -7.19 | -6.52 | 57.14 | -6.09 | 57.84 | -0.43 | 0.88 | replay (not scored) |
| dot_compressing_black | 20 | 118 | 27.12 | -5.14 | -8.32 | 56.25 | -2.89 | 66.28 | -5.43 | 0.49 | replay (not scored) |
| dot_compressing_hot | 21 | 116 | 32.76 | -4.43 | -2.50 | 65.79 | -5.99 | 61.54 | 3.49 | 0.96 | replay (not scored) |
| dot_fire_after_black | 1 | 26 | 3.85 | -7.41 | -29.99 | 0.00 | -6.74 | 56.00 | -23.26 |  | replay (not scored) |
| dot_fire_after_hot | 9 | 119 | 9.24 | -2.96 | -8.63 | 54.55 | -5.94 | 60.19 | -2.69 | 0.16 | replay (not scored) |
| hot_fire_hiatr | 6 | 98 | 7.14 | -5.69 | 6.74 | 85.71 | -4.53 | 63.74 | 11.27 |  | replay (not scored) |
| mom_run_1 | 21 | 110 | 35.45 | -5.88 | -6.06 | 58.97 | -4.10 | 64.79 | -1.97 | 0.96 | replay (not scored) |
| mom_run_2 | 14 | 116 | 17.24 | -9.24 | -0.10 | 70.00 | -11.38 | 55.21 | 11.28 | 0.00 | replay (not scored) |
| mom_run_3plus | 13 | 119 | 15.13 | -1.20 | -7.09 | 61.11 | -4.40 | 65.35 | -2.69 | 0.25 | replay (not scored) |
| score_70 | 15 | 118 | 21.19 | -3.40 | -5.75 | 60.00 | -6.85 | 60.22 | 1.10 | 0.67 | replay (not scored) |
| score_85 | 14 | 118 | 18.64 | -2.44 | -6.55 | 59.09 | -4.25 | 64.58 | -2.30 | 0.56 | replay (not scored) |
| score_92 | 7 | 78 | 10.26 | -1.19 | 7.99 | 87.50 | -0.93 | 70.00 | 8.91 |  | replay (not scored) |
| score_setup_70 | 14 | 118 | 18.64 | -3.96 | -8.13 | 54.55 | -7.37 | 59.38 | -0.75 | 0.83 | replay (not scored) |
| screener_top5 | 15 | 115 | 25.22 | -0.21 | -5.41 | 58.62 | -5.44 | 62.79 | 0.03 | 0.42 | replay (not scored) |
| time_0945-1030 | 18 | 118 | 42.37 | -2.81 | -2.31 | 64.00 | 0.39 | 73.53 | -2.70 | 0.69 | replay (not scored) |
| time_1030-1130 | 6 | 119 | 5.88 | -3.33 | -12.76 | 42.86 | -2.50 | 69.64 | -10.26 |  | replay (not scored) |
| time_1130-1300 | 12 | 116 | 17.24 | -8.59 | -8.01 | 60.00 | -6.75 | 57.29 | -1.26 | 0.50 | replay (not scored) |
| time_1300-1500 | 16 | 118 | 19.49 | -10.12 | -15.99 | 52.17 | -9.19 | 54.74 | -6.79 | 0.71 | replay (not scored) |

## plan13 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 24 | 1128 | 20.57 | -6.47 | -3.82 | 63.36 | -7.41 | 55.47 | 3.59 | 0.09 | no gain |
| control_random | 11 | 110 | 15.45 | -4.86 | 7.81 | 88.24 | -8.03 | 54.84 | 15.85 | 0.17 | too thin |
| control_random_hiatr | 9 | 107 | 14.02 | -7.48 | -5.60 | 60.00 | -9.60 | 52.17 | 4.00 | 0.49 | too thin |
| dot_compressing_black | 15 | 108 | 25.00 | -4.43 | 0.03 | 70.37 | -8.42 | 51.85 | 8.45 | 0.37 | too thin |
| dot_compressing_hot | 14 | 103 | 31.07 | -10.44 | -7.96 | 53.12 | -6.19 | 56.34 | -1.77 | 0.63 | no gain |
| dot_fire_after_black | 4 | 29 | 13.79 | -11.15 | -8.10 | 50.00 | -11.72 | 48.00 | 3.62 |  | too thin |
| dot_fire_after_hot | 8 | 107 | 9.35 | -4.07 | -8.29 | 50.00 | -4.21 | 60.82 | -4.08 | 0.89 | too thin |
| hot_fire_hiatr | 6 | 94 | 7.45 | -7.15 | -6.87 | 57.14 | -8.95 | 51.72 | 2.08 |  | too thin |
| mom_run_1 | 17 | 104 | 31.73 | -8.05 | -3.27 | 66.67 | -8.97 | 49.30 | 5.70 | 0.84 | no gain |
| mom_run_2 | 11 | 106 | 24.53 | -6.96 | 0.96 | 73.08 | -9.79 | 47.50 | 10.75 | 0.41 | too thin |
| mom_run_3plus | 10 | 107 | 11.21 | -7.18 | -12.51 | 41.67 | -5.98 | 57.89 | -6.53 | 0.20 | too thin |
| score_70 | 13 | 111 | 17.12 | -8.27 | -8.43 | 52.63 | -5.99 | 55.43 | -2.44 | 0.50 | too thin |
| score_85 | 14 | 108 | 17.59 | -8.11 | -2.34 | 68.42 | -6.49 | 55.06 | 4.14 | 0.94 | too thin |
| score_92 | 8 | 90 | 14.44 | -7.12 | 0.13 | 69.23 | -6.63 | 55.84 | 6.76 | 0.44 | too thin |
| score_setup_70 | 13 | 110 | 18.18 | -9.20 | -9.66 | 50.00 | -6.36 | 54.44 | -3.30 | 0.29 | too thin |
| screener_top5 | 14 | 109 | 18.35 | -6.43 | -6.57 | 55.00 | -6.73 | 53.93 | 0.16 | 0.88 | too thin |
| time_0945-1030 | 20 | 107 | 57.01 | -9.52 | -6.51 | 57.38 | -15.41 | 41.30 | 8.90 | 0.05 | no gain |
| time_1030-1130 | 8 | 110 | 10.00 | -4.76 | -3.70 | 63.64 | -3.75 | 62.63 | 0.05 | 0.29 | too thin |
| time_1130-1300 | 7 | 105 | 7.62 | -7.33 | 4.29 | 75.00 | -10.02 | 52.58 | 14.31 |  | too thin |
| time_1300-1500 | 14 | 111 | 20.72 | -2.85 | -5.01 | 65.22 | -0.67 | 71.59 | -4.34 | 0.24 | too thin |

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
| ALL signals (unique) | 24 | 1211 | 19.16 | -6.43 | -6.95 | 58.62 | -6.76 | 59.04 | -0.19 | 0.80 | replay (not scored) |
| control_random | 11 | 119 | 12.61 | -5.00 | -12.50 | 40.00 | -4.33 | 62.50 | -8.16 | 0.01 | replay (not scored) |
| control_random_hiatr | 10 | 116 | 12.07 | -8.46 | -5.55 | 64.29 | -8.74 | 53.92 | 3.19 | 0.73 | replay (not scored) |
| dot_compressing_black | 20 | 118 | 27.12 | -5.20 | -6.76 | 56.25 | -7.91 | 56.98 | 1.15 | 0.88 | replay (not scored) |
| dot_compressing_hot | 21 | 116 | 32.76 | -6.28 | -4.56 | 63.16 | -8.30 | 56.41 | 3.74 | 0.71 | replay (not scored) |
| dot_fire_after_black | 1 | 26 | 3.85 | -7.21 | -27.67 | 0.00 | -4.42 | 64.00 | -23.25 |  | replay (not scored) |
| dot_fire_after_hot | 9 | 119 | 9.24 | -4.72 | -12.20 | 45.45 | -3.73 | 63.89 | -8.46 | 0.05 | replay (not scored) |
| hot_fire_hiatr | 6 | 98 | 7.14 | -5.68 | 5.03 | 85.71 | -6.25 | 58.24 | 11.28 |  | replay (not scored) |
| mom_run_1 | 21 | 110 | 35.45 | -5.14 | -10.34 | 51.28 | -5.16 | 60.56 | -5.18 | 0.46 | replay (not scored) |
| mom_run_2 | 14 | 116 | 17.24 | -8.80 | -5.41 | 60.00 | -7.93 | 55.21 | 2.53 | 0.37 | replay (not scored) |
| mom_run_3plus | 13 | 119 | 15.13 | -2.32 | -6.85 | 55.56 | -3.98 | 65.35 | -2.88 | 0.18 | replay (not scored) |
| score_70 | 15 | 118 | 21.19 | -5.87 | -5.43 | 60.00 | -5.18 | 62.37 | -0.26 | 0.52 | replay (not scored) |
| score_85 | 14 | 118 | 18.64 | -4.06 | -12.21 | 45.45 | -0.90 | 70.83 | -11.31 | 0.21 | replay (not scored) |
| score_92 | 7 | 78 | 10.26 | -0.77 | 2.45 | 75.00 | -1.32 | 68.57 | 3.77 |  | replay (not scored) |
| score_setup_70 | 14 | 118 | 18.64 | -5.66 | -8.97 | 54.55 | -5.31 | 61.46 | -3.67 | 0.99 | replay (not scored) |
| screener_top5 | 15 | 115 | 25.22 | -2.70 | -9.99 | 48.28 | -3.39 | 63.95 | -6.60 | 0.10 | replay (not scored) |
| time_0945-1030 | 18 | 118 | 42.37 | -6.88 | -2.63 | 72.00 | -3.19 | 69.12 | 0.56 | 0.81 | replay (not scored) |
| time_1030-1130 | 6 | 119 | 5.88 | -5.08 | -6.04 | 57.14 | -2.96 | 65.18 | -3.08 |  | replay (not scored) |
| time_1130-1300 | 12 | 116 | 17.24 | -8.10 | -6.94 | 55.00 | -8.32 | 56.25 | 1.37 | 0.31 | replay (not scored) |
| time_1300-1500 | 16 | 118 | 19.49 | -10.04 | -18.73 | 39.13 | -11.83 | 51.58 | -6.90 | 0.31 | replay (not scored) |

## plan15 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 24 | 1168 | 20.46 | -6.23 | -2.92 | 61.51 | -5.75 | 55.65 | 2.83 | 0.06 | no gain |
| control_random | 11 | 112 | 15.18 | -9.24 | 9.55 | 88.24 | -7.43 | 51.58 | 16.98 | 0.03 | too thin |
| control_random_hiatr | 9 | 109 | 13.76 | -7.86 | -7.73 | 53.33 | -6.15 | 54.26 | -1.58 | 0.56 | too thin |
| dot_compressing_black | 15 | 112 | 25.00 | -2.74 | -0.00 | 67.86 | -5.01 | 59.52 | 5.01 | 0.66 | too thin |
| dot_compressing_hot | 15 | 110 | 31.82 | -12.10 | -3.74 | 57.14 | -7.52 | 53.33 | 3.78 | 0.43 | no gain |
| dot_fire_after_black | 4 | 30 | 13.33 | -9.33 | -7.57 | 50.00 | -10.03 | 46.15 | 2.46 |  | too thin |
| dot_fire_after_hot | 8 | 111 | 9.01 | -6.05 | -8.92 | 50.00 | -6.04 | 55.45 | -2.88 | 0.77 | too thin |
| hot_fire_hiatr | 6 | 97 | 7.22 | -8.53 | -12.12 | 42.86 | -7.43 | 53.33 | -4.70 |  | too thin |
| mom_run_1 | 18 | 107 | 31.78 | -10.01 | -3.48 | 61.76 | -8.21 | 49.32 | 4.73 | 0.92 | no gain |
| mom_run_2 | 12 | 112 | 24.11 | -9.25 | -1.64 | 62.96 | -8.88 | 48.24 | 7.25 | 0.59 | too thin |
| mom_run_3plus | 10 | 112 | 10.71 | -7.72 | -11.69 | 41.67 | -5.63 | 55.00 | -6.05 | 0.33 | too thin |
| score_70 | 13 | 115 | 16.52 | -11.34 | -13.74 | 36.84 | -8.01 | 52.08 | -5.73 | 0.23 | too thin |
| score_85 | 14 | 111 | 17.12 | -8.71 | -7.09 | 52.63 | -8.00 | 51.09 | 0.92 | 0.58 | too thin |
| score_92 | 8 | 93 | 15.05 | -7.19 | -1.76 | 64.29 | -5.95 | 56.96 | 4.19 | 0.41 | too thin |
| score_setup_70 | 13 | 114 | 17.54 | -12.03 | -12.31 | 40.00 | -8.37 | 50.00 | -3.94 | 0.22 | too thin |
| screener_top5 | 14 | 113 | 17.70 | -8.49 | -7.96 | 50.00 | -7.82 | 51.61 | -0.14 | 1.00 | too thin |
| time_0945-1030 | 20 | 112 | 54.46 | -6.85 | -5.28 | 57.38 | -10.43 | 43.14 | 5.15 | 0.37 | no gain |
| time_1030-1130 | 8 | 112 | 9.82 | -4.24 | 2.43 | 72.73 | -1.50 | 64.36 | 3.93 | 0.16 | too thin |
| time_1130-1300 | 8 | 111 | 9.01 | -5.71 | 5.85 | 70.00 | -6.59 | 55.45 | 12.44 | 0.01 | too thin |
| time_1300-1500 | 14 | 113 | 20.35 | -0.67 | -0.27 | 69.57 | 1.48 | 70.00 | -1.74 | 0.33 | too thin |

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
| ALL signals (unique) | 24 | 1211 | 19.16 | -6.36 | -5.84 | 58.19 | -5.84 | 58.32 | -0.00 | 0.86 | replay (not scored) |
| control_random | 11 | 119 | 12.61 | -4.39 | -8.99 | 46.67 | -3.43 | 60.58 | -5.56 | 0.09 | replay (not scored) |
| control_random_hiatr | 10 | 116 | 12.07 | -7.66 | -5.38 | 57.14 | -7.92 | 52.94 | 2.54 | 0.95 | replay (not scored) |
| dot_compressing_black | 20 | 118 | 27.12 | -5.52 | -5.52 | 56.25 | -4.54 | 58.14 | -0.99 | 0.99 | replay (not scored) |
| dot_compressing_hot | 21 | 116 | 32.76 | -4.93 | -2.44 | 63.16 | -6.63 | 56.41 | 4.19 | 0.98 | replay (not scored) |
| dot_fire_after_black | 1 | 26 | 3.85 | -7.26 | -29.99 | 0.00 | -6.72 | 52.00 | -23.28 |  | replay (not scored) |
| dot_fire_after_hot | 9 | 119 | 9.24 | -4.22 | -11.50 | 45.45 | -5.84 | 58.33 | -5.65 | 0.05 | replay (not scored) |
| hot_fire_hiatr | 6 | 98 | 7.14 | -6.08 | 8.45 | 85.71 | -6.72 | 57.14 | 15.18 |  | replay (not scored) |
| mom_run_1 | 21 | 110 | 35.45 | -5.89 | -8.81 | 51.28 | -4.54 | 60.56 | -4.27 | 0.82 | replay (not scored) |
| mom_run_2 | 14 | 116 | 17.24 | -9.78 | 1.30 | 70.00 | -10.49 | 53.12 | 11.79 | 0.00 | replay (not scored) |
| mom_run_3plus | 13 | 119 | 15.13 | -1.32 | -8.29 | 55.56 | -3.39 | 63.37 | -4.90 | 0.15 | replay (not scored) |
| score_70 | 15 | 118 | 21.19 | -4.26 | -8.21 | 52.00 | -7.74 | 55.91 | -0.47 | 0.79 | replay (not scored) |
| score_85 | 14 | 118 | 18.64 | -2.98 | -7.34 | 54.55 | -4.81 | 61.46 | -2.53 | 0.45 | replay (not scored) |
| score_92 | 7 | 78 | 10.26 | -0.50 | 4.30 | 75.00 | -1.78 | 65.71 | 6.08 |  | replay (not scored) |
| score_setup_70 | 14 | 118 | 18.64 | -4.84 | -11.20 | 45.45 | -8.22 | 55.21 | -2.97 | 0.96 | replay (not scored) |
| screener_top5 | 15 | 115 | 25.22 | -0.92 | -7.79 | 51.72 | -6.02 | 59.30 | -1.77 | 0.47 | replay (not scored) |
| time_0945-1030 | 18 | 118 | 42.37 | -3.11 | -1.92 | 62.00 | -1.78 | 69.12 | -0.14 | 0.96 | replay (not scored) |
| time_1030-1130 | 6 | 119 | 5.88 | -2.74 | -11.91 | 28.57 | -1.91 | 67.86 | -10.00 |  | replay (not scored) |
| time_1130-1300 | 12 | 116 | 17.24 | -8.78 | -4.75 | 65.00 | -6.19 | 56.25 | 1.44 | 0.90 | replay (not scored) |
| time_1300-1500 | 16 | 118 | 19.49 | -10.78 | -20.19 | 47.83 | -8.36 | 52.63 | -11.83 | 0.29 | replay (not scored) |

## plan15 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 23 | 1149 | 20.63 | -5.69 | -3.30 | 58.65 | -6.49 | 51.32 | 3.20 | 0.19 | no gain |
| control_random | 11 | 112 | 15.18 | -3.86 | 8.21 | 82.35 | -6.48 | 52.63 | 14.69 | 0.39 | too thin |
| control_random_hiatr | 9 | 108 | 13.89 | -7.36 | -9.10 | 53.33 | -10.17 | 48.39 | 1.07 | 0.50 | too thin |
| dot_compressing_black | 15 | 110 | 25.45 | -3.37 | -0.71 | 60.71 | -7.22 | 48.78 | 6.50 | 0.68 | too thin |
| dot_compressing_hot | 15 | 107 | 31.78 | -9.11 | -9.65 | 47.06 | -5.08 | 50.68 | -4.57 | 0.43 | no gain |
| dot_fire_after_black | 4 | 29 | 13.79 | -7.20 | -4.89 | 50.00 | -7.02 | 48.00 | 2.12 |  | too thin |
| dot_fire_after_hot | 8 | 107 | 9.35 | -3.56 | -6.83 | 40.00 | -4.40 | 54.64 | -2.43 | 0.99 | too thin |
| hot_fire_hiatr | 6 | 94 | 7.45 | -6.92 | -1.78 | 57.14 | -8.93 | 50.57 | 7.16 |  | too thin |
| mom_run_1 | 18 | 107 | 31.78 | -8.40 | -8.21 | 52.94 | -8.29 | 42.47 | 0.08 | 0.29 | no gain |
| mom_run_2 | 12 | 108 | 25.00 | -6.84 | 0.76 | 62.96 | -8.62 | 43.21 | 9.38 | 0.64 | too thin |
| mom_run_3plus | 10 | 110 | 10.91 | -7.08 | -8.03 | 41.67 | -6.10 | 52.04 | -1.93 | 0.28 | too thin |
| score_70 | 13 | 111 | 17.12 | -6.85 | -11.07 | 42.11 | -6.40 | 50.00 | -4.67 | 0.48 | too thin |
| score_85 | 14 | 109 | 17.43 | -7.44 | -6.97 | 57.89 | -7.36 | 46.67 | 0.39 | 0.92 | too thin |
| score_92 | 8 | 92 | 15.22 | -6.80 | -1.81 | 57.14 | -5.10 | 55.13 | 3.29 | 0.68 | too thin |
| score_setup_70 | 13 | 110 | 18.18 | -7.83 | -12.17 | 40.00 | -6.61 | 47.78 | -5.56 | 0.32 | too thin |
| screener_top5 | 14 | 110 | 18.18 | -5.26 | -6.53 | 50.00 | -5.55 | 48.89 | -0.97 | 0.99 | too thin |
| time_0945-1030 | 20 | 109 | 55.96 | -9.18 | -5.45 | 57.38 | -14.14 | 35.42 | 8.69 | 0.06 | no gain |
| time_1030-1130 | 8 | 111 | 9.91 | -5.02 | -1.18 | 63.64 | -4.17 | 59.00 | 2.98 | 0.10 | too thin |
| time_1130-1300 | 8 | 109 | 8.26 | -6.80 | -0.85 | 55.56 | -7.85 | 53.00 | 6.99 | 0.73 | too thin |
| time_1300-1500 | 14 | 112 | 19.64 | -0.24 | 1.13 | 68.18 | 1.52 | 65.56 | -0.39 | 0.45 | too thin |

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
| ALL signals (unique) | 24 | 1211 | 19.16 | -6.33 | -6.42 | 52.16 | -6.43 | 53.32 | 0.01 | 0.99 | replay (not scored) |
| control_random | 11 | 119 | 12.61 | -4.64 | -11.19 | 33.33 | -2.77 | 57.69 | -8.42 | 0.01 | replay (not scored) |
| control_random_hiatr | 10 | 116 | 12.07 | -7.47 | -6.36 | 57.14 | -7.35 | 54.90 | 0.99 | 0.64 | replay (not scored) |
| dot_compressing_black | 20 | 118 | 27.12 | -6.02 | -6.12 | 53.12 | -7.68 | 52.33 | 1.56 | 0.90 | replay (not scored) |
| dot_compressing_hot | 21 | 116 | 32.76 | -7.79 | -4.44 | 55.26 | -8.53 | 47.44 | 4.09 | 0.90 | replay (not scored) |
| dot_fire_after_black | 1 | 26 | 3.85 | -7.37 | -14.20 | 0.00 | -6.25 | 56.00 | -7.96 |  | replay (not scored) |
| dot_fire_after_hot | 9 | 119 | 9.24 | -4.64 | -6.55 | 45.45 | -3.96 | 55.56 | -2.58 | 0.16 | replay (not scored) |
| hot_fire_hiatr | 6 | 98 | 7.14 | -4.97 | 1.32 | 71.43 | -5.42 | 58.24 | 6.74 |  | replay (not scored) |
| mom_run_1 | 21 | 110 | 35.45 | -6.82 | -9.54 | 43.59 | -4.98 | 52.11 | -4.56 | 0.49 | replay (not scored) |
| mom_run_2 | 14 | 116 | 17.24 | -7.40 | -3.18 | 45.00 | -7.54 | 51.04 | 4.37 | 0.06 | replay (not scored) |
| mom_run_3plus | 13 | 119 | 15.13 | -2.35 | -5.74 | 55.56 | -3.69 | 57.43 | -2.05 | 0.26 | replay (not scored) |
| score_70 | 15 | 118 | 21.19 | -5.83 | -4.63 | 52.00 | -4.92 | 55.91 | 0.29 | 0.68 | replay (not scored) |
| score_85 | 14 | 118 | 18.64 | -4.93 | -9.99 | 40.91 | -2.31 | 61.46 | -7.67 | 0.52 | replay (not scored) |
| score_92 | 7 | 78 | 10.26 | -0.06 | 3.95 | 75.00 | -1.17 | 64.29 | 5.12 |  | replay (not scored) |
| score_setup_70 | 14 | 118 | 18.64 | -6.31 | -5.98 | 50.00 | -5.26 | 55.21 | -0.72 | 0.99 | replay (not scored) |
| screener_top5 | 15 | 115 | 25.22 | -3.16 | -7.54 | 51.72 | -4.01 | 54.65 | -3.53 | 0.24 | replay (not scored) |
| time_0945-1030 | 18 | 118 | 42.37 | -5.93 | -2.50 | 64.00 | -4.82 | 61.76 | 2.32 | 0.84 | replay (not scored) |
| time_1030-1130 | 6 | 119 | 5.88 | -5.25 | -9.91 | 28.57 | -3.00 | 59.82 | -6.91 |  | replay (not scored) |
| time_1130-1300 | 12 | 116 | 17.24 | -7.79 | -5.14 | 55.00 | -8.81 | 47.92 | 3.67 | 0.86 | replay (not scored) |
| time_1300-1500 | 16 | 118 | 19.49 | -10.23 | -14.79 | 43.48 | -10.02 | 45.26 | -4.77 | 0.60 | replay (not scored) |

The LITE rule (ribbon + momentum only, no squeeze condition) is in data/confirm5_summary.csv (level = lite).
