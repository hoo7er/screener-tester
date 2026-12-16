# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 18 | 936 | 19.87 | -6.18 | -4.15 | 61.83 | -6.07 | 58.53 | 1.91 | 0.37 | no gain |
| control_random | 7 | 90 | 13.33 | -10.30 | 9.13 | 91.67 | -7.60 | 53.85 | 16.73 |  | too thin |
| control_random_hiatr | 7 | 87 | 13.79 | -7.84 | -10.69 | 50.00 | -6.63 | 56.00 | -4.06 |  | too thin |
| dot_compressing_black | 11 | 89 | 21.35 | -2.68 | -1.83 | 68.42 | -6.28 | 58.57 | 4.45 | 0.80 | too thin |
| dot_compressing_hot | 11 | 87 | 29.89 | -12.13 | -5.74 | 53.85 | -9.22 | 54.10 | 3.48 | 0.72 | too thin |
| dot_fire_after_black | 3 | 22 | 13.64 | -2.97 | -1.58 | 66.67 | -5.64 | 57.89 | 4.06 |  | too thin |
| dot_fire_after_hot | 8 | 87 | 11.49 | -6.43 | -9.92 | 50.00 | -7.33 | 54.55 | -2.59 | 0.59 | too thin |
| hot_fire_hiatr | 6 | 78 | 8.97 | -8.66 | -12.98 | 42.86 | -6.40 | 57.75 | -6.58 |  | too thin |
| mom_run_1 | 15 | 87 | 29.89 | -8.67 | -2.40 | 61.54 | -6.90 | 55.74 | 4.50 | 0.79 | too thin |
| mom_run_2 | 9 | 90 | 24.44 | -10.21 | 1.11 | 72.73 | -8.84 | 51.47 | 9.95 | 0.25 | too thin |
| mom_run_3plus | 8 | 89 | 11.24 | -8.46 | -13.40 | 40.00 | -7.05 | 55.70 | -6.35 | 0.48 | too thin |
| score_70 | 10 | 89 | 15.73 | -10.17 | -15.20 | 35.71 | -8.21 | 53.33 | -7.00 | 0.05 | too thin |
| score_85 | 12 | 88 | 19.32 | -7.83 | -8.14 | 52.94 | -8.05 | 53.52 | -0.09 | 0.38 | too thin |
| score_92 | 8 | 77 | 15.58 | -8.80 | -2.31 | 66.67 | -7.89 | 55.38 | 5.57 | 0.80 | too thin |
| score_setup_70 | 11 | 89 | 17.98 | -10.50 | -11.68 | 43.75 | -7.86 | 53.42 | -3.82 | 0.05 | too thin |
| screener_top5 | 11 | 89 | 16.85 | -8.84 | -7.73 | 53.33 | -8.06 | 54.05 | 0.33 | 0.26 | too thin |
| time_0945-1030 | 17 | 88 | 57.95 | -6.94 | -7.66 | 54.90 | -12.40 | 43.24 | 4.74 | 0.49 | no gain |
| time_1030-1130 | 8 | 90 | 12.22 | -6.32 | 0.98 | 72.73 | -4.53 | 62.03 | 5.51 | 0.16 | too thin |
| time_1130-1300 | 6 | 90 | 6.67 | -6.10 | 6.10 | 83.33 | -8.03 | 55.95 | 14.13 |  | too thin |
| time_1300-1500 | 11 | 90 | 17.78 | -1.11 | -5.05 | 62.50 | 3.23 | 79.73 | -8.27 | 0.20 | too thin |

## plan13 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 6 | 317 | 25.87 | -5.86 | -3.28 | 62.20 | -7.32 | 54.04 | 4.04 |  | too thin |
| control_random | 3 | 30 | 13.33 | -11.67 | 13.00 | 100.00 | -7.57 | 53.85 | 20.57 |  | too thin |
| control_random_hiatr | 4 | 30 | 26.67 | -1.93 | -4.15 | 62.50 | -10.99 | 45.45 | 6.83 |  | too thin |
| dot_compressing_black | 5 | 29 | 34.48 | 1.01 | 0.30 | 70.00 | -3.29 | 63.16 | 3.59 |  | too thin |
| dot_compressing_hot | 2 | 29 | 34.48 | -11.54 | -12.14 | 40.00 | -8.40 | 57.89 | -3.74 |  | too thin |
| dot_fire_after_black | 1 | 7 | 14.29 | -7.54 | 13.00 | 100.00 | -9.90 | 50.00 | 22.90 |  | too thin |
| dot_fire_after_hot | 4 | 29 | 20.69 | -4.30 | -9.36 | 50.00 | 0.14 | 69.57 | -9.49 |  | too thin |
| hot_fire_hiatr | 4 | 29 | 13.79 | -3.85 | -10.57 | 50.00 | -1.10 | 68.00 | -9.47 |  | too thin |
| mom_run_1 | 6 | 30 | 36.67 | -10.25 | -10.30 | 45.45 | -12.29 | 42.11 | 1.99 |  | too thin |
| mom_run_2 | 4 | 30 | 40.00 | -12.00 | -0.91 | 66.67 | -11.11 | 44.44 | 10.21 |  | too thin |
| mom_run_3plus | 3 | 29 | 13.79 | -9.48 | -20.63 | 25.00 | -3.31 | 64.00 | -17.32 |  | too thin |
| score_70 | 4 | 29 | 20.69 | -10.73 | -16.23 | 33.33 | -10.91 | 47.83 | -5.32 |  | too thin |
| score_85 | 5 | 29 | 27.59 | -6.36 | -3.86 | 62.50 | -8.61 | 52.38 | 4.75 |  | too thin |
| score_92 | 3 | 28 | 14.29 | -5.41 | 2.51 | 75.00 | -10.37 | 50.00 | 12.88 |  | too thin |
| score_setup_70 | 4 | 29 | 20.69 | -11.79 | -16.23 | 33.33 | -11.99 | 43.48 | -4.24 |  | too thin |
| screener_top5 | 4 | 29 | 17.24 | -8.85 | -13.91 | 40.00 | -9.10 | 50.00 | -4.81 |  | too thin |
| time_0945-1030 | 5 | 30 | 70.00 | -4.58 | -3.43 | 61.90 | -9.41 | 44.44 | 5.98 |  | too thin |
| time_1030-1130 | 3 | 30 | 13.33 | -2.15 | 2.60 | 75.00 | -7.02 | 53.85 | 9.62 |  | too thin |
| time_1130-1300 | 1 | 30 | 3.33 | -7.24 | 13.00 | 100.00 | -10.93 | 44.83 | 23.93 |  | too thin |
| time_1300-1500 | 3 | 30 | 16.67 | -0.39 | -3.24 | 60.00 | 4.60 | 80.00 | -7.84 |  | too thin |

## plan13 / profile A / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 29 | 1490 | 19.93 | -6.35 | -5.75 | 60.61 | -6.09 | 60.85 | 0.34 | 0.86 | replay (not scored) |
| control_random | 14 | 144 | 12.50 | -6.07 | -10.04 | 50.00 | -3.88 | 64.29 | -6.16 | 0.07 | replay (not scored) |
| control_random_hiatr | 14 | 143 | 12.59 | -6.06 | -5.12 | 61.11 | -6.47 | 56.80 | 1.34 | 0.65 | replay (not scored) |
| dot_compressing_black | 23 | 145 | 25.52 | -6.08 | -8.28 | 56.76 | -3.01 | 65.74 | -5.27 | 0.32 | replay (not scored) |
| dot_compressing_hot | 27 | 144 | 36.11 | -3.50 | 0.00 | 71.15 | -5.72 | 61.96 | 5.72 | 0.49 | replay (not scored) |
| dot_fire_after_black | 1 | 29 | 3.45 | -8.41 | -29.99 | 0.00 | -7.72 | 53.57 | -22.28 |  | replay (not scored) |
| dot_fire_after_hot | 11 | 143 | 9.79 | -4.32 | -7.44 | 57.14 | -7.62 | 55.81 | 0.18 | 0.37 | replay (not scored) |
| hot_fire_hiatr | 8 | 124 | 7.26 | -4.71 | 8.13 | 88.89 | -5.30 | 61.74 | 13.43 | 0.10 | replay (not scored) |
| mom_run_1 | 27 | 137 | 37.23 | -5.90 | -4.49 | 62.75 | -4.92 | 62.79 | 0.42 | 0.78 | replay (not scored) |
| mom_run_2 | 20 | 144 | 20.83 | -8.10 | 2.91 | 76.67 | -11.00 | 54.39 | 13.91 | 0.00 | replay (not scored) |
| mom_run_3plus | 16 | 143 | 16.78 | -1.61 | -5.80 | 62.50 | -4.84 | 63.87 | -0.95 | 0.37 | replay (not scored) |
| score_70 | 20 | 144 | 25.69 | -2.92 | -0.89 | 70.27 | -7.68 | 57.94 | 6.79 | 0.07 | replay (not scored) |
| score_85 | 19 | 144 | 22.92 | -2.42 | -1.40 | 69.70 | -5.59 | 61.26 | 4.19 | 0.03 | replay (not scored) |
| score_92 | 13 | 106 | 16.98 | -2.05 | 3.76 | 77.78 | -2.31 | 67.05 | 6.06 | 0.10 | replay (not scored) |
| score_setup_70 | 19 | 144 | 23.61 | -3.38 | -2.00 | 67.65 | -8.12 | 57.27 | 6.12 | 0.08 | replay (not scored) |
| screener_top5 | 21 | 143 | 29.37 | 0.17 | -0.86 | 69.05 | -5.64 | 62.38 | 4.78 | 0.75 | replay (not scored) |
| time_0945-1030 | 22 | 144 | 41.67 | -3.08 | -5.10 | 58.33 | 1.08 | 75.00 | -6.18 | 0.24 | replay (not scored) |
| time_1030-1130 | 8 | 145 | 7.59 | -5.31 | -14.86 | 36.36 | -4.17 | 65.67 | -10.69 | 0.34 | replay (not scored) |
| time_1130-1300 | 15 | 144 | 15.97 | -9.47 | -9.00 | 56.52 | -9.03 | 54.55 | 0.03 | 0.27 | replay (not scored) |
| time_1300-1500 | 20 | 143 | 20.98 | -12.50 | -15.47 | 50.00 | -10.54 | 53.98 | -4.93 | 0.77 | replay (not scored) |

## plan13 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 18 | 922 | 19.96 | -6.96 | -4.68 | 61.41 | -7.70 | 55.01 | 3.02 | 0.38 | no gain |
| control_random | 7 | 89 | 13.48 | -6.04 | 9.16 | 91.67 | -8.91 | 53.25 | 18.07 |  | too thin |
| control_random_hiatr | 7 | 87 | 13.79 | -10.13 | -6.80 | 58.33 | -11.09 | 49.33 | 4.30 |  | too thin |
| dot_compressing_black | 10 | 85 | 21.18 | -5.57 | 0.52 | 72.22 | -10.06 | 47.76 | 10.58 | 0.37 | too thin |
| dot_compressing_hot | 11 | 87 | 29.89 | -10.99 | -9.58 | 50.00 | -5.74 | 57.38 | -3.84 | 0.38 | too thin |
| dot_fire_after_black | 3 | 22 | 13.64 | -7.51 | -1.17 | 66.67 | -8.63 | 57.89 | 7.46 |  | too thin |
| dot_fire_after_hot | 8 | 86 | 11.63 | -5.54 | -8.29 | 50.00 | -5.48 | 57.89 | -2.81 | 0.76 | too thin |
| hot_fire_hiatr | 6 | 78 | 8.97 | -9.45 | -6.87 | 57.14 | -10.96 | 46.48 | 4.09 |  | too thin |
| mom_run_1 | 14 | 84 | 29.76 | -7.32 | -1.46 | 68.00 | -8.24 | 50.85 | 6.78 | 0.78 | too thin |
| mom_run_2 | 9 | 88 | 25.00 | -7.41 | 1.21 | 72.73 | -9.18 | 48.48 | 10.39 | 0.34 | too thin |
| mom_run_3plus | 8 | 88 | 11.36 | -8.13 | -13.40 | 40.00 | -6.88 | 56.41 | -6.52 | 0.33 | too thin |
| score_70 | 10 | 89 | 15.73 | -9.55 | -10.11 | 50.00 | -6.21 | 54.67 | -3.90 | 0.32 | too thin |
| score_85 | 12 | 88 | 19.32 | -10.49 | -4.15 | 64.71 | -7.20 | 53.52 | 3.06 | 0.88 | too thin |
| score_92 | 8 | 77 | 15.58 | -9.62 | -0.94 | 66.67 | -8.29 | 52.31 | 7.35 | 0.44 | too thin |
| score_setup_70 | 11 | 89 | 17.98 | -10.52 | -10.10 | 50.00 | -6.12 | 54.79 | -3.98 | 0.19 | too thin |
| screener_top5 | 11 | 88 | 17.05 | -7.80 | -7.47 | 53.33 | -6.39 | 54.79 | -1.09 | 0.31 | too thin |
| time_0945-1030 | 16 | 87 | 58.62 | -10.41 | -8.65 | 52.94 | -16.31 | 41.67 | 7.66 | 0.18 | no gain |
| time_1030-1130 | 8 | 88 | 12.50 | -5.24 | -3.70 | 63.64 | -5.01 | 59.74 | 1.31 | 0.29 | too thin |
| time_1130-1300 | 6 | 89 | 6.74 | -8.28 | -0.79 | 66.67 | -10.56 | 51.81 | 9.77 |  | too thin |
| time_1300-1500 | 11 | 89 | 17.98 | -3.11 | -9.68 | 56.25 | 0.48 | 73.97 | -10.15 | 0.24 | too thin |

## plan13 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 6 | 303 | 26.40 | -7.77 | -3.36 | 63.75 | -6.33 | 57.40 | 2.97 |  | too thin |
| control_random | 3 | 29 | 13.79 | -5.33 | 13.00 | 100.00 | -3.81 | 60.00 | 16.81 |  | too thin |
| control_random_hiatr | 4 | 30 | 26.67 | -9.50 | -0.17 | 75.00 | -6.77 | 54.55 | 6.60 |  | too thin |
| dot_compressing_black | 4 | 25 | 36.00 | 0.84 | 3.73 | 77.78 | -0.61 | 68.75 | 4.34 |  | too thin |
| dot_compressing_hot | 2 | 29 | 34.48 | -15.75 | -14.16 | 40.00 | -3.44 | 63.16 | -10.73 |  | too thin |
| dot_fire_after_black | 1 | 7 | 14.29 | -5.85 | 13.00 | 100.00 | -2.66 | 83.33 | 15.66 |  | too thin |
| dot_fire_after_hot | 4 | 28 | 21.43 | -6.24 | -8.47 | 50.00 | -4.51 | 59.09 | -3.95 |  | too thin |
| hot_fire_hiatr | 4 | 29 | 13.79 | -5.78 | -9.40 | 50.00 | -3.36 | 64.00 | -6.04 |  | too thin |
| mom_run_1 | 5 | 27 | 37.04 | -14.31 | -5.73 | 60.00 | -11.34 | 41.18 | 5.61 |  | too thin |
| mom_run_2 | 4 | 28 | 42.86 | -8.86 | 2.49 | 75.00 | -10.38 | 43.75 | 12.87 |  | too thin |
| mom_run_3plus | 3 | 28 | 14.29 | -9.18 | -19.12 | 25.00 | -5.22 | 58.33 | -13.91 |  | too thin |
| score_70 | 4 | 29 | 20.69 | -14.33 | -18.83 | 33.33 | -6.16 | 52.17 | -12.67 |  | too thin |
| score_85 | 5 | 29 | 27.59 | -15.82 | -6.79 | 62.50 | -9.24 | 47.62 | 2.45 |  | too thin |
| score_92 | 3 | 28 | 14.29 | -9.54 | -7.60 | 50.00 | -7.83 | 54.17 | 0.23 |  | too thin |
| score_setup_70 | 4 | 29 | 20.69 | -17.50 | -18.83 | 33.33 | -9.82 | 43.48 | -9.01 |  | too thin |
| screener_top5 | 4 | 28 | 17.86 | -10.10 | -12.70 | 40.00 | -6.35 | 52.17 | -6.35 |  | too thin |
| time_0945-1030 | 4 | 29 | 72.41 | -7.33 | -3.89 | 61.90 | -15.44 | 37.50 | 11.55 |  | too thin |
| time_1030-1130 | 3 | 28 | 14.29 | -1.14 | 2.13 | 75.00 | -11.79 | 45.83 | 13.92 |  | too thin |
| time_1130-1300 | 1 | 29 | 3.45 | -13.25 | 13.00 | 100.00 | -12.70 | 50.00 | 25.70 |  | too thin |
| time_1300-1500 | 3 | 29 | 17.24 | -7.91 | -16.67 | 40.00 | 0.64 | 75.00 | -17.30 |  | too thin |

## plan13 / profile B / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 29 | 1490 | 19.93 | -6.70 | -7.45 | 56.57 | -7.35 | 57.67 | -0.11 | 0.96 | replay (not scored) |
| control_random | 14 | 144 | 12.50 | -5.16 | -13.55 | 38.89 | -5.75 | 59.52 | -7.80 | 0.04 | replay (not scored) |
| control_random_hiatr | 14 | 143 | 12.59 | -7.76 | -4.31 | 66.67 | -8.88 | 53.60 | 4.58 | 0.82 | replay (not scored) |
| dot_compressing_black | 23 | 145 | 25.52 | -5.88 | -7.82 | 54.05 | -7.54 | 57.41 | -0.28 | 0.84 | replay (not scored) |
| dot_compressing_hot | 27 | 144 | 36.11 | -5.69 | -2.42 | 67.31 | -8.05 | 56.52 | 5.62 | 0.40 | replay (not scored) |
| dot_fire_after_black | 1 | 29 | 3.45 | -8.05 | -27.67 | 0.00 | -5.72 | 60.71 | -21.95 |  | replay (not scored) |
| dot_fire_after_hot | 11 | 143 | 9.79 | -5.15 | -12.63 | 42.86 | -5.03 | 61.24 | -7.60 | 0.03 | replay (not scored) |
| hot_fire_hiatr | 8 | 124 | 7.26 | -4.44 | 6.80 | 88.89 | -8.10 | 54.78 | 14.90 | 0.19 | replay (not scored) |
| mom_run_1 | 27 | 137 | 37.23 | -5.90 | -8.23 | 54.90 | -6.34 | 59.30 | -1.88 | 0.65 | replay (not scored) |
| mom_run_2 | 20 | 144 | 20.83 | -8.73 | -3.60 | 63.33 | -7.55 | 56.14 | 3.95 | 0.55 | replay (not scored) |
| mom_run_3plus | 16 | 143 | 16.78 | -2.53 | -9.13 | 50.00 | -3.98 | 65.55 | -5.15 | 0.09 | replay (not scored) |
| score_70 | 20 | 144 | 25.69 | -5.24 | -1.94 | 67.57 | -6.89 | 58.88 | 4.96 | 0.04 | replay (not scored) |
| score_85 | 19 | 144 | 22.92 | -3.43 | -5.11 | 60.61 | -2.96 | 66.67 | -2.15 | 0.70 | replay (not scored) |
| score_92 | 13 | 106 | 16.98 | -1.71 | 5.86 | 83.33 | -3.45 | 63.64 | 9.31 | 0.18 | replay (not scored) |
| score_setup_70 | 19 | 144 | 23.61 | -5.07 | -3.92 | 64.71 | -6.96 | 58.18 | 3.04 | 0.11 | replay (not scored) |
| screener_top5 | 21 | 143 | 29.37 | -2.43 | -5.98 | 57.14 | -3.58 | 63.37 | -2.40 | 0.34 | replay (not scored) |
| time_0945-1030 | 22 | 144 | 41.67 | -6.08 | -6.66 | 61.67 | -2.10 | 70.24 | -4.57 | 0.33 | replay (not scored) |
| time_1030-1130 | 8 | 145 | 7.59 | -7.26 | -10.91 | 45.45 | -5.35 | 59.70 | -5.55 | 0.57 | replay (not scored) |
| time_1130-1300 | 15 | 144 | 15.97 | -8.26 | -4.34 | 60.87 | -8.69 | 55.37 | 4.34 | 0.71 | replay (not scored) |
| time_1300-1500 | 20 | 143 | 20.98 | -11.98 | -18.31 | 36.67 | -13.89 | 47.79 | -4.41 | 0.33 | replay (not scored) |

## plan15 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 18 | 936 | 19.87 | -6.83 | -4.08 | 59.68 | -6.20 | 55.07 | 2.12 | 0.33 | no gain |
| control_random | 7 | 90 | 13.33 | -11.68 | 10.97 | 91.67 | -8.53 | 48.72 | 19.49 |  | too thin |
| control_random_hiatr | 7 | 87 | 13.79 | -9.12 | -9.69 | 50.00 | -7.27 | 52.00 | -2.41 |  | too thin |
| dot_compressing_black | 11 | 89 | 21.35 | -3.21 | -2.38 | 63.16 | -7.78 | 52.86 | 5.40 | 0.80 | too thin |
| dot_compressing_hot | 11 | 87 | 29.89 | -13.46 | -4.06 | 57.69 | -9.18 | 50.82 | 5.12 | 0.40 | too thin |
| dot_fire_after_black | 3 | 22 | 13.64 | -3.79 | -0.25 | 66.67 | -6.86 | 52.63 | 6.62 |  | too thin |
| dot_fire_after_hot | 8 | 87 | 11.49 | -9.22 | -8.92 | 50.00 | -8.08 | 50.65 | -0.84 | 0.65 | too thin |
| hot_fire_hiatr | 6 | 78 | 8.97 | -11.47 | -12.12 | 42.86 | -6.99 | 54.93 | -5.13 |  | too thin |
| mom_run_1 | 15 | 87 | 29.89 | -10.02 | -0.78 | 65.38 | -7.96 | 50.82 | 7.17 | 0.33 | too thin |
| mom_run_2 | 9 | 90 | 24.44 | -11.15 | -1.90 | 63.64 | -9.36 | 47.06 | 7.47 | 0.55 | too thin |
| mom_run_3plus | 8 | 89 | 11.24 | -9.44 | -12.60 | 40.00 | -6.50 | 53.16 | -6.10 | 0.52 | too thin |
| score_70 | 10 | 89 | 15.73 | -13.86 | -14.49 | 35.71 | -8.53 | 50.67 | -5.96 | 0.14 | too thin |
| score_85 | 12 | 88 | 19.32 | -11.40 | -7.08 | 52.94 | -8.05 | 50.70 | 0.97 | 0.55 | too thin |
| score_92 | 8 | 77 | 15.58 | -9.78 | -0.98 | 66.67 | -8.26 | 52.31 | 7.28 | 0.41 | too thin |
| score_setup_70 | 11 | 89 | 17.98 | -14.26 | -10.80 | 43.75 | -8.40 | 49.32 | -2.40 | 0.19 | too thin |
| screener_top5 | 11 | 89 | 16.85 | -10.57 | -6.67 | 53.33 | -8.07 | 51.35 | 1.40 | 0.45 | too thin |
| time_0945-1030 | 17 | 88 | 57.95 | -7.47 | -8.36 | 50.98 | -11.28 | 43.24 | 2.92 | 0.72 | no gain |
| time_1030-1130 | 8 | 90 | 12.22 | -5.84 | 2.43 | 72.73 | -4.03 | 59.49 | 6.46 | 0.16 | too thin |
| time_1130-1300 | 6 | 90 | 6.67 | -6.36 | 7.77 | 83.33 | -7.07 | 54.76 | 14.84 |  | too thin |
| time_1300-1500 | 11 | 90 | 17.78 | -0.09 | -3.80 | 62.50 | 3.80 | 75.68 | -7.60 | 0.30 | too thin |

## plan15 / profile A / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 6 | 317 | 25.87 | -7.48 | -2.77 | 60.98 | -6.66 | 52.34 | 3.89 |  | too thin |
| control_random | 3 | 30 | 13.33 | -15.19 | 15.00 | 100.00 | -8.16 | 50.00 | 23.16 |  | too thin |
| control_random_hiatr | 4 | 30 | 26.67 | -6.04 | -2.90 | 62.50 | -12.07 | 40.91 | 9.17 |  | too thin |
| dot_compressing_black | 5 | 29 | 34.48 | -1.04 | 0.39 | 70.00 | -4.30 | 57.89 | 4.70 |  | too thin |
| dot_compressing_hot | 2 | 29 | 34.48 | -16.12 | -11.34 | 40.00 | -7.24 | 57.89 | -4.10 |  | too thin |
| dot_fire_after_black | 1 | 7 | 14.29 | -6.39 | 15.00 | 100.00 | -8.90 | 50.00 | 23.90 |  | too thin |
| dot_fire_after_hot | 4 | 29 | 20.69 | -6.13 | -8.36 | 50.00 | 1.34 | 69.57 | -9.70 |  | too thin |
| hot_fire_hiatr | 4 | 29 | 13.79 | -6.99 | -9.57 | 50.00 | 0.26 | 68.00 | -9.83 |  | too thin |
| mom_run_1 | 6 | 30 | 36.67 | -13.16 | -9.39 | 45.45 | -11.45 | 42.11 | 2.06 |  | too thin |
| mom_run_2 | 4 | 30 | 40.00 | -12.81 | 0.42 | 66.67 | -10.23 | 44.44 | 10.65 |  | too thin |
| mom_run_3plus | 3 | 29 | 13.79 | -11.04 | -20.13 | 25.00 | -1.65 | 64.00 | -18.48 |  | too thin |
| score_70 | 4 | 29 | 20.69 | -18.18 | -15.56 | 33.33 | -9.95 | 47.83 | -5.61 |  | too thin |
| score_85 | 5 | 29 | 27.59 | -12.99 | -2.61 | 62.50 | -7.56 | 52.38 | 4.95 |  | too thin |
| score_92 | 3 | 28 | 14.29 | -8.03 | 4.01 | 75.00 | -9.37 | 50.00 | 13.38 |  | too thin |
| score_setup_70 | 4 | 29 | 20.69 | -18.99 | -15.56 | 33.33 | -10.70 | 43.48 | -4.86 |  | too thin |
| screener_top5 | 4 | 29 | 17.24 | -12.08 | -13.11 | 40.00 | -7.70 | 50.00 | -5.40 |  | too thin |
| time_0945-1030 | 5 | 30 | 70.00 | -7.39 | -4.44 | 57.14 | -7.47 | 44.44 | 3.03 |  | too thin |
| time_1030-1130 | 3 | 30 | 13.33 | -2.90 | 4.10 | 75.00 | -6.54 | 50.00 | 10.63 |  | too thin |
| time_1130-1300 | 1 | 30 | 3.33 | -6.17 | 15.00 | 100.00 | -10.03 | 44.83 | 25.03 |  | too thin |
| time_1300-1500 | 3 | 30 | 16.67 | 0.99 | -2.04 | 60.00 | 6.17 | 76.00 | -8.21 |  | too thin |

## plan15 / profile A / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 29 | 1490 | 19.93 | -6.79 | -5.71 | 57.24 | -6.61 | 56.83 | 0.89 | 0.55 | replay (not scored) |
| control_random | 14 | 144 | 12.50 | -5.75 | -9.48 | 44.44 | -4.62 | 59.52 | -4.85 | 0.22 | replay (not scored) |
| control_random_hiatr | 14 | 143 | 12.59 | -6.19 | -3.90 | 61.11 | -7.77 | 52.80 | 3.86 | 0.56 | replay (not scored) |
| dot_compressing_black | 23 | 145 | 25.52 | -6.03 | -5.21 | 56.76 | -5.21 | 56.48 | -0.00 | 0.77 | replay (not scored) |
| dot_compressing_hot | 27 | 144 | 36.11 | -3.63 | -0.13 | 67.31 | -5.80 | 57.61 | 5.67 | 0.56 | replay (not scored) |
| dot_fire_after_black | 1 | 29 | 3.45 | -8.20 | -29.99 | 0.00 | -7.63 | 50.00 | -22.37 |  | replay (not scored) |
| dot_fire_after_hot | 11 | 143 | 9.79 | -5.53 | -8.45 | 50.00 | -7.42 | 54.26 | -1.03 | 0.21 | replay (not scored) |
| hot_fire_hiatr | 8 | 124 | 7.26 | -4.73 | 9.91 | 88.89 | -7.73 | 54.78 | 17.64 | 0.08 | replay (not scored) |
| mom_run_1 | 27 | 137 | 37.23 | -6.02 | -6.84 | 54.90 | -5.19 | 59.30 | -1.65 | 0.96 | replay (not scored) |
| mom_run_2 | 20 | 144 | 20.83 | -8.64 | 4.44 | 76.67 | -9.88 | 52.63 | 14.32 | 0.00 | replay (not scored) |
| mom_run_3plus | 16 | 143 | 16.78 | -2.03 | -7.73 | 54.17 | -4.08 | 61.34 | -3.65 | 0.20 | replay (not scored) |
| score_70 | 20 | 144 | 25.69 | -3.45 | -2.85 | 62.16 | -8.44 | 54.21 | 5.60 | 0.11 | replay (not scored) |
| score_85 | 19 | 144 | 22.92 | -2.71 | -1.33 | 66.67 | -6.07 | 58.56 | 4.74 | 0.02 | replay (not scored) |
| score_92 | 13 | 106 | 16.98 | -1.61 | 2.89 | 72.22 | -3.47 | 62.50 | 6.37 | 0.25 | replay (not scored) |
| score_setup_70 | 19 | 144 | 23.61 | -3.93 | -4.31 | 58.82 | -8.84 | 53.64 | 4.54 | 0.14 | replay (not scored) |
| screener_top5 | 21 | 143 | 29.37 | -0.78 | -2.40 | 61.90 | -5.82 | 59.41 | 3.42 | 0.84 | replay (not scored) |
| time_0945-1030 | 22 | 144 | 41.67 | -3.19 | -5.45 | 55.00 | -1.09 | 70.24 | -4.36 | 0.49 | replay (not scored) |
| time_1030-1130 | 8 | 145 | 7.59 | -4.68 | -14.14 | 27.27 | -4.33 | 62.69 | -9.82 | 0.59 | replay (not scored) |
| time_1130-1300 | 15 | 144 | 15.97 | -10.47 | -5.21 | 60.87 | -8.88 | 52.89 | 3.67 | 0.73 | replay (not scored) |
| time_1300-1500 | 20 | 143 | 20.98 | -13.34 | -18.91 | 43.33 | -10.24 | 50.44 | -8.67 | 0.42 | replay (not scored) |

## plan15 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 18 | 924 | 19.91 | -6.59 | -4.59 | 57.07 | -7.18 | 50.41 | 2.59 | 0.40 | no gain |
| control_random | 7 | 89 | 13.48 | -5.33 | 10.99 | 91.67 | -7.69 | 50.65 | 18.68 |  | too thin |
| control_random_hiatr | 7 | 87 | 13.79 | -9.90 | -11.50 | 50.00 | -11.87 | 45.33 | 0.37 |  | too thin |
| dot_compressing_black | 10 | 85 | 21.18 | -4.91 | -1.06 | 61.11 | -9.30 | 43.28 | 8.24 | 0.57 | too thin |
| dot_compressing_hot | 11 | 87 | 29.89 | -10.98 | -13.38 | 42.31 | -5.40 | 50.82 | -7.98 | 0.23 | too thin |
| dot_fire_after_black | 3 | 22 | 13.64 | -3.35 | 0.16 | 66.67 | -3.20 | 57.89 | 3.36 |  | too thin |
| dot_fire_after_hot | 8 | 86 | 11.63 | -5.88 | -6.83 | 40.00 | -6.23 | 50.00 | -0.60 | 0.87 | too thin |
| hot_fire_hiatr | 6 | 78 | 8.97 | -9.32 | -1.78 | 57.14 | -11.14 | 45.07 | 9.36 |  | too thin |
| mom_run_1 | 14 | 85 | 29.41 | -8.38 | -8.01 | 52.00 | -8.09 | 43.33 | 0.08 | 0.76 | too thin |
| mom_run_2 | 9 | 88 | 25.00 | -8.16 | 1.14 | 63.64 | -8.51 | 43.94 | 9.65 | 0.55 | too thin |
| mom_run_3plus | 8 | 89 | 11.24 | -9.07 | -10.37 | 40.00 | -7.83 | 48.10 | -2.54 | 0.38 | too thin |
| score_70 | 10 | 89 | 15.73 | -9.16 | -15.65 | 35.71 | -7.20 | 48.00 | -8.45 | 0.30 | too thin |
| score_85 | 12 | 88 | 19.32 | -10.52 | -9.55 | 52.94 | -8.81 | 43.66 | -0.75 | 0.85 | too thin |
| score_92 | 8 | 77 | 15.58 | -9.95 | -3.23 | 58.33 | -7.10 | 50.77 | 3.87 | 0.68 | too thin |
| score_setup_70 | 11 | 89 | 17.98 | -10.08 | -14.83 | 37.50 | -7.04 | 46.58 | -7.79 | 0.20 | too thin |
| screener_top5 | 11 | 89 | 16.85 | -7.34 | -7.82 | 46.67 | -5.88 | 48.65 | -1.93 | 0.42 | too thin |
| time_0945-1030 | 16 | 87 | 58.62 | -10.90 | -8.08 | 52.94 | -16.02 | 36.11 | 7.94 | 0.19 | no gain |
| time_1030-1130 | 8 | 88 | 12.50 | -6.59 | -1.18 | 63.64 | -6.11 | 54.55 | 4.93 | 0.10 | too thin |
| time_1130-1300 | 6 | 89 | 6.74 | -7.76 | -7.87 | 50.00 | -8.64 | 53.01 | 0.77 |  | too thin |
| time_1300-1500 | 11 | 89 | 17.98 | -0.50 | -2.14 | 62.50 | 2.58 | 68.49 | -4.72 | 0.41 | too thin |

## plan15 / profile B / forward_schwab

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 6 | 305 | 26.23 | -7.84 | -3.65 | 61.25 | -6.46 | 52.44 | 2.80 |  | too thin |
| control_random | 3 | 29 | 13.79 | -5.06 | 15.00 | 100.00 | -4.18 | 56.00 | 19.18 |  | too thin |
| control_random_hiatr | 4 | 30 | 26.67 | -8.44 | -7.48 | 62.50 | -5.68 | 54.55 | -1.80 |  | too thin |
| dot_compressing_black | 4 | 25 | 36.00 | 1.40 | 3.29 | 77.78 | 0.15 | 62.50 | 3.15 |  | too thin |
| dot_compressing_hot | 2 | 29 | 34.48 | -16.06 | -21.50 | 30.00 | -5.28 | 52.63 | -16.22 |  | too thin |
| dot_fire_after_black | 1 | 7 | 14.29 | -4.42 | 15.00 | 100.00 | -0.99 | 83.33 | 15.99 |  | too thin |
| dot_fire_after_hot | 4 | 28 | 21.43 | -6.25 | -5.47 | 50.00 | -6.03 | 54.55 | 0.56 |  | too thin |
| hot_fire_hiatr | 4 | 29 | 13.79 | -4.54 | -8.40 | 50.00 | -5.21 | 60.00 | -3.19 |  | too thin |
| mom_run_1 | 5 | 28 | 35.71 | -17.15 | -17.65 | 40.00 | -14.36 | 27.78 | -3.29 |  | too thin |
| mom_run_2 | 4 | 28 | 42.86 | -10.37 | 1.53 | 66.67 | -9.50 | 43.75 | 11.03 |  | too thin |
| mom_run_3plus | 3 | 29 | 13.79 | -9.59 | -15.63 | 25.00 | -6.63 | 52.00 | -9.01 |  | too thin |
| score_70 | 4 | 29 | 20.69 | -14.27 | -27.91 | 16.67 | -8.18 | 47.83 | -19.73 |  | too thin |
| score_85 | 5 | 29 | 27.59 | -15.32 | -14.34 | 50.00 | -11.76 | 42.86 | -2.59 |  | too thin |
| score_92 | 3 | 28 | 14.29 | -9.86 | -6.60 | 50.00 | -7.21 | 54.17 | 0.61 |  | too thin |
| score_setup_70 | 4 | 29 | 20.69 | -16.78 | -27.91 | 16.67 | -10.81 | 39.13 | -17.11 |  | too thin |
| screener_top5 | 4 | 29 | 17.24 | -10.06 | -9.51 | 40.00 | -8.14 | 41.67 | -1.37 |  | too thin |
| time_0945-1030 | 4 | 29 | 72.41 | -6.13 | -1.68 | 66.67 | -11.21 | 37.50 | 9.53 |  | too thin |
| time_1030-1130 | 3 | 28 | 14.29 | -4.68 | 3.63 | 75.00 | -13.69 | 41.67 | 17.31 |  | too thin |
| time_1130-1300 | 1 | 29 | 3.45 | -14.11 | 15.00 | 100.00 | -13.42 | 46.43 | 28.42 |  | too thin |
| time_1300-1500 | 3 | 29 | 17.24 | -5.01 | -11.63 | 40.00 | 6.15 | 70.83 | -17.77 |  | too thin |

## plan15 / profile B / replay

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 29 | 1490 | 19.93 | -6.48 | -6.72 | 50.17 | -6.86 | 52.14 | 0.14 | 0.94 | replay (not scored) |
| control_random | 14 | 144 | 12.50 | -4.82 | -10.69 | 33.33 | -4.54 | 53.97 | -6.15 | 0.04 | replay (not scored) |
| control_random_hiatr | 14 | 143 | 12.59 | -6.54 | -4.60 | 61.11 | -7.92 | 53.60 | 3.32 | 0.90 | replay (not scored) |
| dot_compressing_black | 23 | 145 | 25.52 | -6.11 | -6.84 | 51.35 | -7.57 | 50.00 | 0.73 | 0.93 | replay (not scored) |
| dot_compressing_hot | 27 | 144 | 36.11 | -6.30 | -3.19 | 57.69 | -8.66 | 47.83 | 5.46 | 0.58 | replay (not scored) |
| dot_fire_after_black | 1 | 29 | 3.45 | -7.76 | -14.20 | 0.00 | -6.90 | 53.57 | -7.30 |  | replay (not scored) |
| dot_fire_after_hot | 11 | 143 | 9.79 | -5.14 | -4.97 | 42.86 | -4.81 | 53.49 | -0.16 | 0.21 | replay (not scored) |
| hot_fire_hiatr | 8 | 124 | 7.26 | -4.46 | 4.36 | 77.78 | -6.60 | 54.78 | 10.96 | 0.39 | replay (not scored) |
| mom_run_1 | 27 | 137 | 37.23 | -6.80 | -7.55 | 47.06 | -6.13 | 52.33 | -1.42 | 0.65 | replay (not scored) |
| mom_run_2 | 20 | 144 | 20.83 | -7.76 | -3.97 | 46.67 | -7.52 | 50.00 | 3.54 | 0.24 | replay (not scored) |
| mom_run_3plus | 16 | 143 | 16.78 | -2.29 | -5.90 | 50.00 | -3.93 | 57.14 | -1.98 | 0.30 | replay (not scored) |
| score_70 | 20 | 144 | 25.69 | -4.88 | -2.65 | 56.76 | -6.05 | 53.27 | 3.40 | 0.22 | replay (not scored) |
| score_85 | 19 | 144 | 22.92 | -3.98 | -5.82 | 51.52 | -3.57 | 58.56 | -2.25 | 0.81 | replay (not scored) |
| score_92 | 13 | 106 | 16.98 | -0.63 | 4.32 | 77.78 | -2.68 | 60.23 | 6.99 | 0.33 | replay (not scored) |
| score_setup_70 | 19 | 144 | 23.61 | -5.28 | -3.35 | 55.88 | -6.31 | 52.73 | 2.96 | 0.37 | replay (not scored) |
| screener_top5 | 21 | 143 | 29.37 | -2.06 | -3.23 | 57.14 | -4.60 | 54.46 | 1.37 | 0.93 | replay (not scored) |
| time_0945-1030 | 22 | 144 | 41.67 | -5.46 | -6.30 | 55.00 | -3.61 | 63.10 | -2.69 | 0.45 | replay (not scored) |
| time_1030-1130 | 8 | 145 | 7.59 | -7.01 | -13.19 | 27.27 | -4.83 | 55.22 | -8.35 | 0.89 | replay (not scored) |
| time_1130-1300 | 15 | 144 | 15.97 | -8.40 | -3.96 | 56.52 | -9.16 | 47.93 | 5.21 | 0.75 | replay (not scored) |
| time_1300-1500 | 20 | 143 | 20.98 | -11.53 | -13.84 | 40.00 | -11.54 | 43.36 | -2.29 | 0.59 | replay (not scored) |

The LITE rule (ribbon + momentum only, no squeeze condition) is in data/confirm5_summary.csv (level = lite).
