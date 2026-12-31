# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 29 | 1406 | 20.06 | -6.31 | -3.82 | 63.12 | -6.80 | 56.49 | 2.97 | 0.08 | no gain |
| control_random | 14 | 138 | 16.67 | -8.88 | 5.45 | 82.61 | -9.21 | 51.30 | 14.65 | 0.02 | too thin |
| control_random_hiatr | 11 | 133 | 14.29 | -7.42 | -12.09 | 52.63 | -6.40 | 57.02 | -5.69 | 0.32 | too thin |
| dot_compressing_black | 18 | 134 | 23.88 | -4.40 | -2.71 | 65.62 | -5.37 | 59.80 | 2.66 | 0.83 | no gain |
| dot_compressing_hot | 18 | 135 | 29.63 | -11.67 | -3.79 | 60.00 | -8.69 | 52.63 | 4.90 | 0.28 | no gain |
| dot_fire_after_black | 5 | 38 | 13.16 | -9.69 | -12.71 | 40.00 | -9.04 | 51.52 | -3.67 |  | too thin |
| dot_fire_after_hot | 8 | 131 | 7.63 | -6.74 | -9.92 | 50.00 | -7.57 | 55.37 | -2.35 | 0.72 | too thin |
| hot_fire_hiatr | 6 | 115 | 6.09 | -7.30 | -12.98 | 42.86 | -8.55 | 53.70 | -4.43 |  | too thin |
| mom_run_1 | 22 | 128 | 31.25 | -8.55 | -3.37 | 62.50 | -7.39 | 55.68 | 4.02 | 1.00 | no gain |
| mom_run_2 | 15 | 136 | 22.79 | -8.81 | 0.84 | 74.19 | -9.42 | 48.57 | 10.26 | 0.29 | no gain |
| mom_run_3plus | 10 | 138 | 8.70 | -8.58 | -12.52 | 41.67 | -7.77 | 53.17 | -4.75 | 0.32 | too thin |
| score_70 | 14 | 140 | 15.00 | -9.56 | -11.86 | 42.86 | -9.52 | 52.10 | -2.34 | 0.24 | too thin |
| score_85 | 15 | 136 | 15.44 | -7.84 | -6.13 | 57.14 | -10.13 | 50.43 | 4.00 | 0.65 | too thin |
| score_92 | 10 | 112 | 14.29 | -5.16 | -1.04 | 68.75 | -4.82 | 61.46 | 3.78 | 0.70 | too thin |
| score_setup_70 | 14 | 139 | 15.83 | -9.94 | -10.73 | 45.45 | -9.33 | 52.14 | -1.40 | 0.11 | too thin |
| screener_top5 | 16 | 140 | 16.43 | -8.07 | -6.09 | 56.52 | -9.08 | 52.99 | 2.99 | 0.90 | too thin |
| time_0945-1030 | 26 | 136 | 52.21 | -7.49 | -6.63 | 57.75 | -12.24 | 43.08 | 5.61 | 0.34 | no gain |
| time_1030-1130 | 10 | 137 | 10.22 | -4.78 | 2.12 | 71.43 | -3.39 | 64.23 | 5.51 | 0.18 | too thin |
| time_1130-1300 | 12 | 134 | 11.19 | -5.04 | 1.31 | 66.67 | -6.63 | 57.14 | 7.94 | 0.33 | too thin |
| time_1300-1500 | 17 | 131 | 22.14 | -2.82 | 1.38 | 75.86 | -2.27 | 69.61 | 3.65 | 0.89 | too thin |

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
| ALL signals (unique) | 21 | 1028 | 19.75 | -5.22 | -5.59 | 61.08 | -5.13 | 62.55 | -0.46 | 0.69 | replay (not scored) |
| control_random | 9 | 103 | 12.62 | -4.13 | -6.34 | 53.85 | -2.30 | 65.56 | -4.04 | 0.13 | replay (not scored) |
| control_random_hiatr | 10 | 98 | 14.29 | -5.01 | -6.52 | 57.14 | -5.54 | 59.52 | -0.98 | 0.86 | replay (not scored) |
| dot_compressing_black | 18 | 102 | 27.45 | -4.44 | -6.19 | 57.14 | -4.23 | 63.51 | -1.95 | 0.75 | replay (not scored) |
| dot_compressing_hot | 19 | 99 | 33.33 | -3.45 | -3.61 | 63.64 | -3.87 | 63.64 | 0.26 | 0.73 | replay (not scored) |
| dot_fire_after_black | 1 | 24 | 4.17 | -6.80 | -29.99 | 0.00 | -6.33 | 56.52 | -23.66 |  | replay (not scored) |
| dot_fire_after_hot | 7 | 99 | 9.09 | -0.89 | -2.17 | 66.67 | -4.79 | 63.33 | 2.62 |  | replay (not scored) |
| hot_fire_hiatr | 6 | 80 | 8.75 | -2.40 | 6.74 | 85.71 | -2.68 | 67.12 | 9.42 |  | replay (not scored) |
| mom_run_1 | 18 | 91 | 35.16 | -5.60 | -7.40 | 56.25 | -2.88 | 67.80 | -4.51 | 0.85 | replay (not scored) |
| mom_run_2 | 12 | 100 | 17.00 | -9.30 | -2.41 | 64.71 | -10.61 | 57.83 | 8.20 | 0.02 | replay (not scored) |
| mom_run_3plus | 11 | 101 | 15.84 | 0.53 | -3.27 | 68.75 | -3.12 | 67.06 | -0.14 | 0.39 | replay (not scored) |
| score_70 | 13 | 98 | 22.45 | -0.85 | -3.70 | 63.64 | -4.95 | 63.16 | 1.25 | 0.69 | replay (not scored) |
| score_85 | 12 | 98 | 19.39 | -0.31 | -4.30 | 63.16 | -2.70 | 67.09 | -1.59 | 0.66 | replay (not scored) |
| score_92 | 7 | 66 | 12.12 | 0.06 | 7.99 | 87.50 | 0.20 | 72.41 | 7.79 |  | replay (not scored) |
| score_setup_70 | 12 | 98 | 19.39 | -1.53 | -6.13 | 57.89 | -5.66 | 62.03 | -0.47 | 0.78 | replay (not scored) |
| screener_top5 | 14 | 97 | 27.84 | 1.46 | -5.23 | 59.26 | -4.43 | 65.71 | -0.80 | 0.16 | replay (not scored) |
| time_0945-1030 | 16 | 100 | 41.00 | -1.11 | -2.64 | 63.41 | 2.86 | 76.27 | -5.50 | 0.25 | replay (not scored) |
| time_1030-1130 | 5 | 99 | 5.05 | -3.59 | -13.72 | 40.00 | -1.99 | 71.28 | -11.74 |  | replay (not scored) |
| time_1130-1300 | 12 | 101 | 19.80 | -9.53 | -8.01 | 60.00 | -8.10 | 54.32 | 0.09 | 0.29 | replay (not scored) |
| time_1300-1500 | 13 | 98 | 19.39 | -9.93 | -17.60 | 52.63 | -7.93 | 56.96 | -9.67 | 0.40 | replay (not scored) |

## plan13 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 29 | 1365 | 20.22 | -6.78 | -4.45 | 61.96 | -7.68 | 54.73 | 3.22 | 0.16 | no gain |
| control_random | 14 | 136 | 16.91 | -5.54 | 5.39 | 82.61 | -8.48 | 53.10 | 13.86 | 0.09 | too thin |
| control_random_hiatr | 11 | 133 | 14.29 | -7.61 | -6.68 | 57.89 | -9.19 | 52.63 | 2.52 | 0.52 | too thin |
| dot_compressing_black | 18 | 130 | 24.62 | -5.88 | -2.02 | 65.62 | -8.77 | 51.02 | 6.75 | 0.96 | no gain |
| dot_compressing_hot | 17 | 131 | 30.53 | -10.32 | -9.15 | 52.50 | -6.11 | 56.04 | -3.04 | 0.62 | no gain |
| dot_fire_after_black | 5 | 37 | 13.51 | -11.49 | -12.13 | 40.00 | -11.74 | 46.88 | -0.39 |  | too thin |
| dot_fire_after_hot | 8 | 128 | 7.81 | -5.94 | -8.29 | 50.00 | -7.08 | 55.08 | -1.21 | 0.89 | too thin |
| hot_fire_hiatr | 6 | 114 | 6.14 | -8.83 | -6.87 | 57.14 | -10.86 | 48.60 | 3.99 |  | too thin |
| mom_run_1 | 22 | 123 | 31.71 | -7.38 | -3.95 | 64.10 | -7.78 | 52.38 | 3.83 | 0.37 | no gain |
| mom_run_2 | 15 | 128 | 24.22 | -7.11 | 0.19 | 70.97 | -10.10 | 47.42 | 10.29 | 0.25 | no gain |
| mom_run_3plus | 10 | 132 | 9.09 | -8.14 | -12.51 | 41.67 | -7.17 | 55.00 | -5.34 | 0.28 | too thin |
| score_70 | 13 | 136 | 15.44 | -8.72 | -6.39 | 57.14 | -7.56 | 53.04 | 1.18 | 0.60 | too thin |
| score_85 | 14 | 130 | 16.15 | -8.96 | -0.88 | 71.43 | -8.17 | 52.29 | 7.29 | 0.82 | too thin |
| score_92 | 10 | 109 | 14.68 | -7.70 | 2.54 | 75.00 | -8.33 | 53.76 | 10.87 | 0.36 | too thin |
| score_setup_70 | 13 | 135 | 16.30 | -9.81 | -7.60 | 54.55 | -7.89 | 52.21 | 0.29 | 0.38 | too thin |
| screener_top5 | 15 | 133 | 17.29 | -6.96 | -4.02 | 60.87 | -7.80 | 52.73 | 3.78 | 0.66 | too thin |
| time_0945-1030 | 26 | 132 | 53.79 | -9.58 | -6.19 | 57.75 | -15.81 | 39.34 | 9.62 | 0.01 | better than unconfirmed, still negative |
| time_1030-1130 | 9 | 131 | 9.92 | -4.29 | -1.13 | 69.23 | -3.73 | 62.71 | 2.60 | 0.27 | too thin |
| time_1130-1300 | 10 | 130 | 9.23 | -6.54 | -7.58 | 58.33 | -7.72 | 56.78 | 0.14 | 0.87 | too thin |
| time_1300-1500 | 17 | 130 | 21.54 | -3.79 | -1.79 | 71.43 | -2.99 | 66.67 | 1.19 | 0.79 | too thin |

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
| ALL signals (unique) | 21 | 1028 | 19.75 | -6.56 | -7.51 | 57.64 | -6.88 | 58.79 | -0.63 | 0.58 | replay (not scored) |
| control_random | 9 | 103 | 12.62 | -4.77 | -9.12 | 46.15 | -4.62 | 62.22 | -4.50 | 0.00 | replay (not scored) |
| control_random_hiatr | 10 | 98 | 14.29 | -6.32 | -5.55 | 64.29 | -6.16 | 57.14 | 0.61 | 0.71 | replay (not scored) |
| dot_compressing_black | 18 | 102 | 27.45 | -5.28 | -4.42 | 60.71 | -9.62 | 54.05 | 5.20 | 0.61 | replay (not scored) |
| dot_compressing_hot | 19 | 99 | 33.33 | -5.17 | -5.25 | 60.61 | -6.13 | 60.61 | 0.88 | 0.75 | replay (not scored) |
| dot_fire_after_black | 1 | 24 | 4.17 | -4.96 | -27.67 | 0.00 | -3.91 | 65.22 | -23.76 |  | replay (not scored) |
| dot_fire_after_hot | 7 | 99 | 9.09 | -5.14 | -8.68 | 55.56 | -4.61 | 62.22 | -4.07 |  | replay (not scored) |
| hot_fire_hiatr | 6 | 80 | 8.75 | -5.22 | 5.03 | 85.71 | -5.86 | 58.90 | 10.89 |  | replay (not scored) |
| mom_run_1 | 18 | 91 | 35.16 | -5.15 | -12.14 | 46.88 | -4.54 | 62.71 | -7.61 | 0.43 | replay (not scored) |
| mom_run_2 | 12 | 100 | 17.00 | -9.69 | -8.65 | 52.94 | -8.62 | 54.22 | -0.03 | 0.86 | replay (not scored) |
| mom_run_3plus | 11 | 101 | 15.84 | -1.44 | -4.21 | 62.50 | -2.93 | 67.06 | -1.27 | 0.27 | replay (not scored) |
| score_70 | 13 | 98 | 22.45 | -4.76 | -4.22 | 63.64 | -5.14 | 61.84 | 0.93 | 0.68 | replay (not scored) |
| score_85 | 12 | 98 | 19.39 | -3.84 | -11.87 | 47.37 | -1.55 | 68.35 | -10.32 | 0.26 | replay (not scored) |
| score_92 | 7 | 66 | 12.12 | -1.94 | 2.45 | 75.00 | -2.79 | 65.52 | 5.24 |  | replay (not scored) |
| score_setup_70 | 12 | 98 | 19.39 | -4.50 | -8.12 | 57.89 | -5.30 | 60.76 | -2.82 | 0.97 | replay (not scored) |
| screener_top5 | 14 | 97 | 27.84 | -1.95 | -10.19 | 48.15 | -3.15 | 64.29 | -7.04 | 0.16 | replay (not scored) |
| time_0945-1030 | 16 | 100 | 41.00 | -8.00 | -5.06 | 68.29 | -2.45 | 69.49 | -2.61 | 0.66 | replay (not scored) |
| time_1030-1130 | 5 | 99 | 5.05 | -6.53 | -13.66 | 40.00 | -3.69 | 63.83 | -9.96 |  | replay (not scored) |
| time_1130-1300 | 12 | 101 | 19.80 | -9.80 | -6.94 | 55.00 | -10.44 | 51.85 | 3.50 | 0.28 | replay (not scored) |
| time_1300-1500 | 13 | 98 | 19.39 | -9.43 | -20.97 | 36.84 | -11.36 | 53.16 | -9.60 | 0.24 | replay (not scored) |

## plan15 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 29 | 1405 | 20.07 | -6.84 | -3.36 | 60.99 | -6.78 | 53.34 | 3.42 | 0.06 | no gain |
| control_random | 14 | 138 | 16.67 | -9.11 | 7.10 | 82.61 | -9.20 | 47.83 | 16.30 | 0.02 | too thin |
| control_random_hiatr | 11 | 133 | 14.29 | -8.72 | -11.04 | 52.63 | -6.68 | 53.51 | -4.36 | 0.40 | too thin |
| dot_compressing_black | 18 | 135 | 23.70 | -4.61 | -2.51 | 62.50 | -5.89 | 56.31 | 3.39 | 0.77 | no gain |
| dot_compressing_hot | 18 | 135 | 29.63 | -11.93 | -2.57 | 60.00 | -9.59 | 47.37 | 7.02 | 0.11 | no gain |
| dot_fire_after_black | 5 | 38 | 13.16 | -9.90 | -11.91 | 40.00 | -9.38 | 48.48 | -2.53 |  | too thin |
| dot_fire_after_hot | 8 | 131 | 7.63 | -7.88 | -8.92 | 50.00 | -7.84 | 52.07 | -1.08 | 0.77 | too thin |
| hot_fire_hiatr | 6 | 114 | 6.14 | -9.72 | -12.12 | 42.86 | -8.84 | 51.40 | -3.28 |  | too thin |
| mom_run_1 | 22 | 128 | 31.25 | -9.22 | -3.04 | 62.50 | -8.30 | 48.86 | 5.26 | 0.85 | no gain |
| mom_run_2 | 15 | 136 | 22.79 | -9.04 | -1.02 | 64.52 | -9.29 | 45.71 | 8.27 | 0.40 | no gain |
| mom_run_3plus | 10 | 138 | 8.70 | -9.26 | -11.69 | 41.67 | -7.65 | 50.00 | -4.03 | 0.41 | too thin |
| score_70 | 14 | 140 | 15.00 | -11.77 | -11.01 | 42.86 | -9.61 | 49.58 | -1.39 | 0.41 | too thin |
| score_85 | 15 | 136 | 15.44 | -9.78 | -4.98 | 57.14 | -10.01 | 47.83 | 5.02 | 0.86 | too thin |
| score_92 | 10 | 111 | 14.41 | -6.65 | 0.33 | 68.75 | -5.78 | 57.89 | 6.11 | 0.32 | too thin |
| score_setup_70 | 14 | 139 | 15.83 | -12.31 | -9.82 | 45.45 | -9.93 | 47.86 | 0.10 | 0.41 | too thin |
| screener_top5 | 16 | 140 | 16.43 | -8.73 | -4.96 | 56.52 | -8.95 | 49.57 | 3.98 | 0.73 | too thin |
| time_0945-1030 | 26 | 137 | 51.82 | -7.91 | -6.77 | 54.93 | -10.53 | 43.94 | 3.76 | 0.56 | no gain |
| time_1030-1130 | 10 | 135 | 10.37 | -4.75 | 3.62 | 71.43 | -3.98 | 60.33 | 7.60 | 0.14 | too thin |
| time_1130-1300 | 12 | 134 | 11.19 | -5.41 | 3.28 | 66.67 | -5.69 | 57.14 | 8.97 | 0.24 | too thin |
| time_1300-1500 | 17 | 131 | 22.14 | -1.84 | 2.89 | 75.86 | -1.12 | 65.69 | 4.01 | 0.94 | too thin |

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
| ALL signals (unique) | 21 | 1028 | 19.75 | -5.57 | -5.82 | 59.11 | -5.56 | 58.67 | -0.27 | 0.95 | replay (not scored) |
| control_random | 9 | 103 | 12.62 | -3.97 | -8.71 | 46.15 | -3.17 | 60.00 | -5.53 | 0.10 | replay (not scored) |
| control_random_hiatr | 10 | 98 | 14.29 | -4.32 | -5.38 | 57.14 | -6.70 | 54.76 | 1.32 | 0.92 | replay (not scored) |
| dot_compressing_black | 18 | 102 | 27.45 | -5.16 | -5.04 | 57.14 | -5.85 | 55.41 | 0.80 | 0.97 | replay (not scored) |
| dot_compressing_hot | 19 | 99 | 33.33 | -3.17 | -3.79 | 60.61 | -4.16 | 59.09 | 0.37 | 0.71 | replay (not scored) |
| dot_fire_after_black | 1 | 24 | 4.17 | -6.71 | -29.99 | 0.00 | -6.40 | 52.17 | -23.60 |  | replay (not scored) |
| dot_fire_after_hot | 7 | 99 | 9.09 | -2.58 | -5.67 | 55.56 | -5.07 | 61.11 | -0.60 |  | replay (not scored) |
| hot_fire_hiatr | 6 | 80 | 8.75 | -3.03 | 8.45 | 85.71 | -4.91 | 60.27 | 13.36 |  | replay (not scored) |
| mom_run_1 | 18 | 91 | 35.16 | -5.67 | -9.19 | 53.12 | -3.62 | 62.71 | -5.57 | 0.98 | replay (not scored) |
| mom_run_2 | 12 | 100 | 17.00 | -9.53 | -1.12 | 64.71 | -9.94 | 55.42 | 8.82 | 0.04 | replay (not scored) |
| mom_run_3plus | 11 | 101 | 15.84 | 0.69 | -4.61 | 62.50 | -1.58 | 65.88 | -3.04 | 0.18 | replay (not scored) |
| score_70 | 13 | 98 | 22.45 | -1.45 | -6.58 | 54.55 | -5.69 | 59.21 | -0.89 | 0.80 | replay (not scored) |
| score_85 | 12 | 98 | 19.39 | -1.15 | -5.33 | 57.89 | -3.61 | 63.29 | -1.71 | 0.48 | replay (not scored) |
| score_92 | 7 | 66 | 12.12 | 0.70 | 4.30 | 75.00 | -1.08 | 67.24 | 5.38 |  | replay (not scored) |
| score_setup_70 | 12 | 98 | 19.39 | -2.15 | -9.78 | 47.37 | -6.35 | 58.23 | -3.43 | 0.93 | replay (not scored) |
| screener_top5 | 14 | 97 | 27.84 | 1.05 | -7.86 | 51.85 | -4.09 | 64.29 | -3.77 | 0.17 | replay (not scored) |
| time_0945-1030 | 16 | 100 | 41.00 | -1.21 | -2.45 | 60.98 | 0.19 | 71.19 | -2.65 | 0.66 | replay (not scored) |
| time_1030-1130 | 5 | 99 | 5.05 | -3.14 | -9.38 | 40.00 | -1.52 | 69.15 | -7.85 |  | replay (not scored) |
| time_1130-1300 | 12 | 101 | 19.80 | -9.95 | -4.75 | 65.00 | -7.68 | 53.09 | 2.93 | 0.60 | replay (not scored) |
| time_1300-1500 | 13 | 98 | 19.39 | -10.31 | -22.90 | 47.37 | -7.84 | 54.43 | -15.07 | 0.13 | replay (not scored) |

## plan15 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 29 | 1387 | 20.12 | -5.92 | -3.41 | 58.06 | -6.87 | 49.19 | 3.46 | 0.11 | no gain |
| control_random | 14 | 137 | 16.79 | -4.64 | 6.03 | 78.26 | -7.47 | 47.37 | 13.50 | 0.30 | too thin |
| control_random_hiatr | 11 | 133 | 14.29 | -8.21 | -9.23 | 52.63 | -10.01 | 47.37 | 0.79 | 0.53 | too thin |
| dot_compressing_black | 18 | 134 | 23.88 | -5.00 | -2.78 | 56.25 | -7.43 | 47.06 | 4.64 | 0.98 | no gain |
| dot_compressing_hot | 17 | 133 | 30.08 | -8.91 | -8.81 | 50.00 | -5.74 | 46.24 | -3.06 | 0.57 | no gain |
| dot_fire_after_black | 5 | 37 | 13.51 | -8.65 | -9.57 | 40.00 | -7.89 | 46.88 | -1.68 |  | too thin |
| dot_fire_after_hot | 8 | 131 | 7.63 | -5.13 | -6.83 | 40.00 | -6.46 | 50.41 | -0.37 | 0.99 | too thin |
| hot_fire_hiatr | 6 | 114 | 6.14 | -8.72 | -1.78 | 57.14 | -10.88 | 46.73 | 9.10 |  | too thin |
| mom_run_1 | 21 | 126 | 31.75 | -6.79 | -6.96 | 52.50 | -7.17 | 44.19 | 0.21 | 0.26 | no gain |
| mom_run_2 | 15 | 134 | 23.13 | -6.98 | 1.73 | 64.52 | -9.00 | 39.81 | 10.72 | 0.28 | no gain |
| mom_run_3plus | 10 | 135 | 8.89 | -8.00 | -8.03 | 41.67 | -7.42 | 47.15 | -0.61 | 0.39 | too thin |
| score_70 | 13 | 138 | 15.22 | -7.53 | -8.58 | 47.62 | -7.92 | 47.01 | -0.66 | 0.57 | too thin |
| score_85 | 14 | 133 | 15.79 | -8.12 | -4.88 | 61.90 | -8.76 | 43.75 | 3.88 | 0.83 | too thin |
| score_92 | 10 | 111 | 14.41 | -7.06 | 0.29 | 62.50 | -6.23 | 53.68 | 6.52 | 0.56 | too thin |
| score_setup_70 | 13 | 137 | 16.06 | -8.33 | -9.70 | 45.45 | -8.11 | 45.22 | -1.59 | 0.40 | too thin |
| screener_top5 | 15 | 138 | 16.67 | -5.55 | -4.00 | 56.52 | -6.58 | 46.96 | 2.59 | 0.83 | too thin |
| time_0945-1030 | 25 | 132 | 53.03 | -9.00 | -5.56 | 55.71 | -14.84 | 33.87 | 9.28 | 0.02 | better than unconfirmed, still negative |
| time_1030-1130 | 10 | 135 | 10.37 | -4.41 | 1.03 | 64.29 | -3.98 | 57.85 | 5.01 | 0.15 | too thin |
| time_1130-1300 | 11 | 131 | 9.92 | -6.05 | -8.96 | 46.15 | -6.17 | 55.08 | -2.79 | 0.60 | too thin |
| time_1300-1500 | 17 | 131 | 22.14 | -0.59 | 3.64 | 75.86 | -0.57 | 59.80 | 4.21 | 0.89 | too thin |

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
| ALL signals (unique) | 21 | 1028 | 19.75 | -6.34 | -7.01 | 52.22 | -6.40 | 53.70 | -0.61 | 0.70 | replay (not scored) |
| control_random | 9 | 103 | 12.62 | -4.20 | -8.58 | 38.46 | -2.90 | 57.78 | -5.67 | 0.02 | replay (not scored) |
| control_random_hiatr | 10 | 98 | 14.29 | -4.82 | -6.36 | 57.14 | -4.63 | 58.33 | -1.72 | 0.61 | replay (not scored) |
| dot_compressing_black | 18 | 102 | 27.45 | -6.42 | -4.91 | 57.14 | -9.14 | 50.00 | 4.23 | 0.79 | replay (not scored) |
| dot_compressing_hot | 19 | 99 | 33.33 | -6.41 | -5.24 | 54.55 | -6.58 | 50.00 | 1.34 | 0.66 | replay (not scored) |
| dot_fire_after_black | 1 | 24 | 4.17 | -5.13 | -14.20 | 0.00 | -4.09 | 60.87 | -10.12 |  | replay (not scored) |
| dot_fire_after_hot | 7 | 99 | 9.09 | -3.96 | -1.77 | 55.56 | -4.37 | 57.78 | 2.60 |  | replay (not scored) |
| hot_fire_hiatr | 6 | 80 | 8.75 | -4.04 | 1.32 | 71.43 | -5.09 | 58.90 | 6.42 |  | replay (not scored) |
| mom_run_1 | 18 | 91 | 35.16 | -6.29 | -10.75 | 43.75 | -4.19 | 54.24 | -6.56 | 0.29 | replay (not scored) |
| mom_run_2 | 12 | 100 | 17.00 | -8.02 | -6.38 | 35.29 | -8.18 | 51.81 | 1.80 | 0.18 | replay (not scored) |
| mom_run_3plus | 11 | 101 | 15.84 | -0.16 | -2.96 | 62.50 | -2.17 | 61.18 | -0.79 | 0.32 | replay (not scored) |
| score_70 | 13 | 98 | 22.45 | -4.34 | -3.39 | 54.55 | -4.47 | 56.58 | 1.08 | 0.64 | replay (not scored) |
| score_85 | 12 | 98 | 19.39 | -3.77 | -9.40 | 42.11 | -2.61 | 60.76 | -6.80 | 0.47 | replay (not scored) |
| score_92 | 7 | 66 | 12.12 | -0.87 | 3.95 | 75.00 | -2.36 | 62.07 | 6.31 |  | replay (not scored) |
| score_setup_70 | 12 | 98 | 19.39 | -4.92 | -4.76 | 52.63 | -4.90 | 55.70 | 0.13 | 0.94 | replay (not scored) |
| screener_top5 | 14 | 97 | 27.84 | -2.33 | -7.63 | 51.85 | -3.20 | 57.14 | -4.43 | 0.30 | replay (not scored) |
| time_0945-1030 | 16 | 100 | 41.00 | -6.63 | -4.68 | 60.98 | -3.19 | 64.41 | -1.49 | 0.62 | replay (not scored) |
| time_1030-1130 | 5 | 99 | 5.05 | -6.30 | -16.77 | 20.00 | -3.31 | 59.57 | -13.45 |  | replay (not scored) |
| time_1130-1300 | 12 | 101 | 19.80 | -9.85 | -5.14 | 55.00 | -11.56 | 41.98 | 6.41 | 0.95 | replay (not scored) |
| time_1300-1500 | 13 | 98 | 19.39 | -10.52 | -17.32 | 42.11 | -9.82 | 46.84 | -7.51 | 0.39 | replay (not scored) |

The LITE rule (ribbon + momentum only, no squeeze condition) is in data/confirm5_summary.csv (level = lite).
