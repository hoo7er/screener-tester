# Five-minute confirmation after the 15-minute signal

Every settled 15-minute entry is re-scored three ways on 5-minute bars: **immediate** (enter at the signal), **confirm** (check the next two 5-minute bars after the signal, T+5 and T+10 minutes: ribbon + momentum bar + fresh squeeze, in the trade direction) and **not_confirmed** (neither of the two bars agreed: enter anyway at T+10 minutes = the matched control with the same waiting time). `confirm_minus_not` is the question: does waiting for the 5-minute chart beat entering without its agreement, on the same signals? `p_luck` pairs the two by day. Only FORWARD days are scored; replay rows are shown for information.

Returns are option-% from the plan model (see README), not real option P&L. plan13 = +13% target / -25% stop / 2 days (A) or 7 days (B); plan15 = +15% target / -25% stop / 1 day max. Limit-only exits and the 6% spread filter are not modelled.

## plan13 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 27 | 1280 | 20.08 | -6.68 | -4.34 | 62.26 | -7.08 | 56.60 | 2.74 | 0.09 | no gain |
| control_random | 12 | 126 | 14.29 | -9.29 | 8.07 | 88.89 | -9.42 | 50.93 | 17.49 | 0.02 | too thin |
| control_random_hiatr | 10 | 121 | 14.05 | -8.22 | -15.05 | 47.06 | -6.63 | 56.73 | -8.42 | 0.32 | too thin |
| dot_compressing_black | 16 | 122 | 23.77 | -4.24 | -1.39 | 68.97 | -5.22 | 61.29 | 3.83 | 0.69 | too thin |
| dot_compressing_hot | 16 | 122 | 29.51 | -12.01 | -5.66 | 55.56 | -8.02 | 55.81 | 2.36 | 0.61 | no gain |
| dot_fire_after_black | 4 | 32 | 12.50 | -9.31 | -8.57 | 50.00 | -9.80 | 50.00 | 1.23 |  | too thin |
| dot_fire_after_hot | 8 | 120 | 8.33 | -6.27 | -9.92 | 50.00 | -7.42 | 56.36 | -2.50 | 0.72 | too thin |
| hot_fire_hiatr | 6 | 106 | 6.60 | -7.84 | -12.98 | 42.86 | -8.84 | 53.54 | -4.14 |  | too thin |
| mom_run_1 | 20 | 116 | 31.03 | -9.94 | -3.96 | 61.11 | -8.19 | 55.00 | 4.23 | 0.82 | no gain |
| mom_run_2 | 13 | 121 | 23.14 | -9.03 | -0.47 | 71.43 | -9.43 | 50.54 | 8.96 | 0.40 | too thin |
| mom_run_3plus | 10 | 125 | 9.60 | -8.50 | -12.52 | 41.67 | -8.17 | 53.10 | -4.35 | 0.32 | too thin |
| score_70 | 13 | 128 | 14.84 | -9.64 | -14.48 | 36.84 | -9.56 | 52.29 | -4.93 | 0.13 | too thin |
| score_85 | 14 | 123 | 15.45 | -7.79 | -8.14 | 52.63 | -10.22 | 50.96 | 2.08 | 0.49 | too thin |
| score_92 | 8 | 102 | 13.73 | -6.48 | -3.05 | 64.29 | -5.70 | 60.23 | 2.65 | 0.80 | too thin |
| score_setup_70 | 13 | 127 | 15.75 | -10.04 | -13.11 | 40.00 | -9.35 | 52.34 | -3.76 | 0.03 | too thin |
| screener_top5 | 14 | 127 | 15.75 | -8.59 | -8.96 | 50.00 | -9.31 | 53.27 | 0.35 | 0.63 | too thin |
| time_0945-1030 | 24 | 125 | 54.40 | -7.61 | -6.86 | 57.35 | -12.78 | 42.11 | 5.92 | 0.39 | no gain |
| time_1030-1130 | 8 | 124 | 8.87 | -5.67 | 0.98 | 72.73 | -4.02 | 63.72 | 4.99 | 0.16 | too thin |
| time_1130-1300 | 10 | 123 | 9.76 | -6.27 | 2.65 | 66.67 | -8.05 | 54.05 | 10.70 | 0.00 | too thin |
| time_1300-1500 | 16 | 119 | 21.01 | -2.53 | -0.48 | 72.00 | -1.03 | 73.40 | 0.55 | 0.86 | too thin |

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
| ALL signals (unique) | 23 | 1112 | 19.78 | -5.40 | -5.55 | 60.91 | -5.19 | 62.33 | -0.36 | 0.69 | replay (not scored) |
| control_random | 10 | 110 | 12.73 | -4.42 | -8.50 | 50.00 | -2.61 | 65.62 | -5.89 | 0.03 | replay (not scored) |
| control_random_hiatr | 10 | 103 | 13.59 | -5.45 | -6.52 | 57.14 | -5.41 | 59.55 | -1.11 | 0.88 | replay (not scored) |
| dot_compressing_black | 19 | 108 | 26.85 | -4.67 | -5.52 | 58.62 | -3.70 | 64.56 | -1.82 | 0.76 | replay (not scored) |
| dot_compressing_hot | 20 | 108 | 35.19 | -2.84 | -2.50 | 65.79 | -3.67 | 64.29 | 1.17 | 0.96 | replay (not scored) |
| dot_fire_after_black | 1 | 24 | 4.17 | -6.80 | -29.99 | 0.00 | -6.33 | 56.52 | -23.66 |  | replay (not scored) |
| dot_fire_after_hot | 7 | 108 | 8.33 | -2.09 | -2.17 | 66.67 | -5.88 | 60.61 | 3.72 |  | replay (not scored) |
| hot_fire_hiatr | 6 | 90 | 7.78 | -4.53 | 6.74 | 85.71 | -3.64 | 66.27 | 10.38 |  | replay (not scored) |
| mom_run_1 | 21 | 104 | 35.58 | -5.72 | -7.09 | 56.76 | -2.86 | 67.16 | -4.24 | 0.84 | replay (not scored) |
| mom_run_2 | 14 | 108 | 18.52 | -9.20 | -0.10 | 70.00 | -10.86 | 56.82 | 10.76 | 0.00 | replay (not scored) |
| mom_run_3plus | 11 | 109 | 14.68 | 0.69 | -3.27 | 68.75 | -3.23 | 66.67 | -0.04 | 0.39 | replay (not scored) |
| score_70 | 13 | 105 | 21.90 | -1.16 | -2.97 | 65.22 | -5.18 | 62.20 | 2.21 | 0.52 | replay (not scored) |
| score_85 | 12 | 107 | 18.69 | -0.40 | -3.43 | 65.00 | -2.69 | 66.67 | -0.74 | 0.50 | replay (not scored) |
| score_92 | 7 | 72 | 11.11 | -0.65 | 7.99 | 87.50 | -0.57 | 70.31 | 8.56 |  | replay (not scored) |
| score_setup_70 | 12 | 105 | 19.05 | -1.80 | -5.17 | 60.00 | -5.84 | 61.18 | 0.67 | 0.66 | replay (not scored) |
| screener_top5 | 15 | 107 | 26.17 | 0.92 | -4.58 | 60.71 | -4.60 | 64.56 | 0.02 | 0.46 | replay (not scored) |
| time_0945-1030 | 16 | 106 | 43.40 | -0.75 | -2.76 | 63.04 | 3.03 | 76.67 | -5.79 | 0.39 | replay (not scored) |
| time_1030-1130 | 6 | 109 | 6.42 | -3.59 | -12.76 | 42.86 | -2.02 | 70.59 | -10.73 |  | replay (not scored) |
| time_1130-1300 | 12 | 109 | 18.35 | -8.70 | -8.01 | 60.00 | -7.66 | 55.06 | -0.35 | 0.50 | replay (not scored) |
| time_1300-1500 | 14 | 106 | 19.81 | -10.18 | -16.71 | 52.38 | -9.06 | 54.12 | -7.65 | 0.53 | replay (not scored) |

## plan13 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 26 | 1223 | 20.28 | -7.07 | -4.65 | 61.69 | -8.12 | 54.15 | 3.47 | 0.14 | no gain |
| control_random | 11 | 117 | 14.53 | -5.33 | 7.81 | 88.24 | -8.76 | 53.00 | 16.57 | 0.11 | too thin |
| control_random_hiatr | 10 | 120 | 14.17 | -8.59 | -8.99 | 52.94 | -9.95 | 51.46 | 0.96 | 0.51 | too thin |
| dot_compressing_black | 16 | 118 | 23.73 | -5.55 | -0.97 | 67.86 | -8.91 | 51.11 | 7.93 | 0.69 | too thin |
| dot_compressing_hot | 16 | 113 | 30.97 | -10.46 | -11.09 | 48.57 | -5.01 | 58.97 | -6.08 | 0.35 | no gain |
| dot_fire_after_black | 4 | 30 | 13.33 | -11.73 | -8.10 | 50.00 | -12.71 | 46.15 | 4.60 |  | too thin |
| dot_fire_after_hot | 8 | 117 | 8.55 | -5.58 | -8.29 | 50.00 | -6.44 | 57.01 | -1.85 | 0.89 | too thin |
| hot_fire_hiatr | 6 | 105 | 6.67 | -9.70 | -6.87 | 57.14 | -11.75 | 46.94 | 4.88 |  | too thin |
| mom_run_1 | 18 | 110 | 30.91 | -8.28 | -3.99 | 64.71 | -8.89 | 50.00 | 4.91 | 0.55 | no gain |
| mom_run_2 | 12 | 116 | 23.28 | -7.17 | -0.18 | 70.37 | -9.83 | 48.31 | 9.65 | 0.56 | too thin |
| mom_run_3plus | 10 | 117 | 10.26 | -7.97 | -12.51 | 41.67 | -6.88 | 56.19 | -5.63 | 0.20 | too thin |
| score_70 | 13 | 125 | 15.20 | -8.81 | -8.43 | 52.63 | -6.96 | 54.72 | -1.47 | 0.50 | too thin |
| score_85 | 14 | 120 | 15.83 | -9.40 | -2.34 | 68.42 | -7.77 | 53.47 | 5.43 | 0.82 | too thin |
| score_92 | 8 | 97 | 14.43 | -8.69 | 1.05 | 71.43 | -8.87 | 53.01 | 9.92 | 0.44 | too thin |
| score_setup_70 | 13 | 124 | 16.13 | -10.03 | -9.66 | 50.00 | -7.30 | 53.85 | -2.36 | 0.29 | too thin |
| screener_top5 | 14 | 122 | 16.39 | -7.56 | -6.57 | 55.00 | -7.84 | 52.94 | 1.27 | 0.88 | too thin |
| time_0945-1030 | 23 | 118 | 55.93 | -9.60 | -6.31 | 57.58 | -16.72 | 38.46 | 10.41 | 0.01 | better than unconfirmed, still negative |
| time_1030-1130 | 8 | 121 | 9.09 | -5.38 | -3.70 | 63.64 | -4.58 | 60.91 | 0.88 | 0.29 | too thin |
| time_1130-1300 | 8 | 112 | 8.93 | -7.38 | -2.51 | 70.00 | -9.74 | 52.94 | 7.23 | 0.14 | too thin |
| time_1300-1500 | 16 | 118 | 21.19 | -3.69 | -3.57 | 68.00 | -2.18 | 68.82 | -1.39 | 0.69 | too thin |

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
| ALL signals (unique) | 23 | 1112 | 19.78 | -6.25 | -6.82 | 59.09 | -6.72 | 58.86 | -0.10 | 0.96 | replay (not scored) |
| control_random | 10 | 110 | 12.73 | -4.90 | -10.94 | 42.86 | -4.44 | 62.50 | -6.51 | 0.02 | replay (not scored) |
| control_random_hiatr | 10 | 103 | 13.59 | -6.37 | -5.55 | 64.29 | -6.20 | 57.30 | 0.66 | 0.73 | replay (not scored) |
| dot_compressing_black | 19 | 108 | 26.85 | -5.06 | -3.82 | 62.07 | -9.24 | 54.43 | 5.42 | 0.62 | replay (not scored) |
| dot_compressing_hot | 20 | 108 | 35.19 | -4.83 | -4.56 | 63.16 | -6.26 | 60.00 | 1.70 | 0.96 | replay (not scored) |
| dot_fire_after_black | 1 | 24 | 4.17 | -4.96 | -27.67 | 0.00 | -3.91 | 65.22 | -23.76 |  | replay (not scored) |
| dot_fire_after_hot | 7 | 108 | 8.33 | -4.86 | -8.68 | 55.56 | -4.80 | 61.62 | -3.88 |  | replay (not scored) |
| hot_fire_hiatr | 6 | 90 | 7.78 | -5.37 | 5.03 | 85.71 | -5.82 | 59.04 | 10.85 |  | replay (not scored) |
| mom_run_1 | 21 | 104 | 35.58 | -4.90 | -11.60 | 48.65 | -4.34 | 62.69 | -7.26 | 0.41 | replay (not scored) |
| mom_run_2 | 14 | 108 | 18.52 | -8.86 | -5.41 | 60.00 | -8.39 | 54.55 | 2.99 | 0.27 | replay (not scored) |
| mom_run_3plus | 11 | 109 | 14.68 | -1.14 | -4.21 | 62.50 | -3.42 | 65.59 | -0.78 | 0.31 | replay (not scored) |
| score_70 | 13 | 105 | 21.90 | -4.35 | -3.47 | 65.22 | -4.31 | 63.41 | 0.84 | 0.39 | replay (not scored) |
| score_85 | 12 | 107 | 18.69 | -2.80 | -10.62 | 50.00 | -0.21 | 71.26 | -10.41 | 0.29 | replay (not scored) |
| score_92 | 7 | 72 | 11.11 | -1.27 | 2.45 | 75.00 | -1.97 | 67.19 | 4.42 |  | replay (not scored) |
| score_setup_70 | 12 | 105 | 19.05 | -4.11 | -7.07 | 60.00 | -4.49 | 62.35 | -2.58 | 0.83 | replay (not scored) |
| screener_top5 | 15 | 107 | 26.17 | -1.31 | -9.36 | 50.00 | -2.38 | 65.82 | -6.99 | 0.11 | replay (not scored) |
| time_0945-1030 | 16 | 106 | 43.40 | -6.81 | -3.10 | 71.74 | -2.19 | 70.00 | -0.91 | 0.91 | replay (not scored) |
| time_1030-1130 | 6 | 109 | 6.42 | -5.50 | -6.04 | 57.14 | -3.22 | 64.71 | -2.82 |  | replay (not scored) |
| time_1130-1300 | 12 | 109 | 18.35 | -8.88 | -6.94 | 55.00 | -9.28 | 53.93 | 2.33 | 0.31 | replay (not scored) |
| time_1300-1500 | 14 | 106 | 19.81 | -10.22 | -19.81 | 38.10 | -12.17 | 50.59 | -7.63 | 0.29 | replay (not scored) |

## plan15 / profile A / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 27 | 1286 | 19.91 | -7.36 | -4.05 | 59.77 | -7.09 | 52.91 | 3.04 | 0.09 | no gain |
| control_random | 11 | 126 | 13.49 | -10.01 | 9.55 | 88.24 | -9.66 | 46.79 | 19.21 | 0.03 | too thin |
| control_random_hiatr | 10 | 121 | 14.05 | -9.75 | -14.11 | 47.06 | -7.05 | 52.88 | -7.06 | 0.40 | too thin |
| dot_compressing_black | 16 | 124 | 23.39 | -4.32 | -1.23 | 65.52 | -5.94 | 56.84 | 4.71 | 0.65 | too thin |
| dot_compressing_hot | 16 | 124 | 29.03 | -12.65 | -4.52 | 55.56 | -8.95 | 48.86 | 4.44 | 0.28 | no gain |
| dot_fire_after_black | 4 | 31 | 12.90 | -10.55 | -7.57 | 50.00 | -11.36 | 44.44 | 3.78 |  | too thin |
| dot_fire_after_hot | 8 | 122 | 8.20 | -7.81 | -8.92 | 50.00 | -7.56 | 52.68 | -1.36 | 0.77 | too thin |
| hot_fire_hiatr | 6 | 106 | 6.60 | -10.34 | -12.12 | 42.86 | -9.02 | 51.52 | -3.10 |  | too thin |
| mom_run_1 | 20 | 119 | 30.25 | -10.94 | -3.75 | 61.11 | -9.51 | 46.99 | 5.76 | 0.68 | no gain |
| mom_run_2 | 13 | 124 | 22.58 | -9.83 | -2.73 | 60.71 | -9.43 | 45.83 | 6.69 | 0.54 | too thin |
| mom_run_3plus | 10 | 125 | 9.60 | -9.39 | -11.69 | 41.67 | -7.51 | 50.44 | -4.18 | 0.33 | too thin |
| score_70 | 13 | 129 | 14.73 | -12.34 | -13.74 | 36.84 | -9.44 | 50.00 | -4.30 | 0.23 | too thin |
| score_85 | 14 | 125 | 15.20 | -10.21 | -7.09 | 52.63 | -9.86 | 48.11 | 2.78 | 0.67 | too thin |
| score_92 | 8 | 102 | 13.73 | -7.78 | -1.76 | 64.29 | -6.83 | 55.68 | 5.07 | 0.41 | too thin |
| score_setup_70 | 13 | 128 | 15.62 | -12.93 | -12.31 | 40.00 | -9.78 | 48.15 | -2.53 | 0.22 | too thin |
| screener_top5 | 14 | 129 | 15.50 | -9.81 | -7.96 | 50.00 | -9.33 | 48.62 | 1.37 | 1.00 | too thin |
| time_0945-1030 | 24 | 125 | 54.40 | -8.27 | -7.06 | 54.41 | -11.27 | 42.11 | 4.20 | 0.59 | no gain |
| time_1030-1130 | 8 | 125 | 8.80 | -5.73 | 2.43 | 72.73 | -4.40 | 59.65 | 6.84 | 0.16 | too thin |
| time_1130-1300 | 10 | 121 | 9.92 | -6.26 | 4.79 | 66.67 | -7.13 | 54.13 | 11.92 | 0.00 | too thin |
| time_1300-1500 | 16 | 120 | 20.83 | -1.45 | 0.96 | 72.00 | 0.15 | 68.42 | 0.80 | 0.93 | too thin |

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
| ALL signals (unique) | 23 | 1112 | 19.78 | -5.74 | -5.76 | 58.64 | -5.55 | 58.63 | -0.21 | 0.86 | replay (not scored) |
| control_random | 10 | 110 | 12.73 | -4.64 | -10.70 | 42.86 | -3.35 | 60.42 | -7.35 | 0.07 | replay (not scored) |
| control_random_hiatr | 10 | 103 | 13.59 | -5.17 | -5.38 | 57.14 | -6.44 | 55.06 | 1.06 | 0.95 | replay (not scored) |
| dot_compressing_black | 19 | 108 | 26.85 | -5.29 | -4.35 | 58.62 | -5.11 | 56.96 | 0.76 | 0.97 | replay (not scored) |
| dot_compressing_hot | 20 | 108 | 35.19 | -2.88 | -2.44 | 63.16 | -3.86 | 60.00 | 1.42 | 0.93 | replay (not scored) |
| dot_fire_after_black | 1 | 24 | 4.17 | -6.71 | -29.99 | 0.00 | -6.40 | 52.17 | -23.60 |  | replay (not scored) |
| dot_fire_after_hot | 7 | 108 | 8.33 | -3.58 | -5.67 | 55.56 | -5.88 | 58.59 | 0.21 |  | replay (not scored) |
| hot_fire_hiatr | 6 | 90 | 7.78 | -5.00 | 8.45 | 85.71 | -6.12 | 59.04 | 14.58 |  | replay (not scored) |
| mom_run_1 | 21 | 104 | 35.58 | -5.65 | -8.96 | 51.35 | -3.36 | 62.69 | -5.60 | 0.68 | replay (not scored) |
| mom_run_2 | 14 | 108 | 18.52 | -9.33 | 1.30 | 70.00 | -9.97 | 54.55 | 11.26 | 0.00 | replay (not scored) |
| mom_run_3plus | 11 | 109 | 14.68 | 0.49 | -4.61 | 62.50 | -2.22 | 64.52 | -2.39 | 0.25 | replay (not scored) |
| score_70 | 13 | 105 | 21.90 | -1.65 | -5.64 | 56.52 | -5.80 | 58.54 | 0.16 | 0.64 | replay (not scored) |
| score_85 | 12 | 107 | 18.69 | -1.06 | -4.31 | 60.00 | -3.40 | 63.22 | -0.91 | 0.39 | replay (not scored) |
| score_92 | 7 | 72 | 11.11 | 0.02 | 4.30 | 75.00 | -1.63 | 65.62 | 5.93 |  | replay (not scored) |
| score_setup_70 | 12 | 105 | 19.05 | -2.30 | -8.55 | 50.00 | -6.41 | 57.65 | -2.13 | 0.80 | replay (not scored) |
| screener_top5 | 15 | 107 | 26.17 | 0.67 | -7.05 | 53.57 | -4.77 | 62.03 | -2.27 | 0.54 | replay (not scored) |
| time_0945-1030 | 16 | 106 | 43.40 | -1.17 | -2.46 | 60.87 | 0.44 | 71.67 | -2.90 | 0.89 | replay (not scored) |
| time_1030-1130 | 6 | 109 | 6.42 | -3.07 | -11.91 | 28.57 | -1.50 | 68.63 | -10.41 |  | replay (not scored) |
| time_1130-1300 | 12 | 109 | 18.35 | -8.99 | -4.75 | 65.00 | -7.17 | 53.93 | 2.42 | 0.90 | replay (not scored) |
| time_1300-1500 | 14 | 106 | 19.81 | -10.23 | -21.41 | 47.62 | -8.53 | 52.94 | -12.89 | 0.22 | replay (not scored) |

## plan15 / profile B / forward

| variant | days | signals | confirm_rate | avg_immediate | avg_confirm | win_confirm | avg_not_confirmed | win_not_confirmed | confirm_minus_not | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL signals (unique) | 26 | 1271 | 19.98 | -6.33 | -3.93 | 57.09 | -7.31 | 48.38 | 3.38 | 0.16 | no gain |
| control_random | 11 | 125 | 13.60 | -4.99 | 8.21 | 82.35 | -7.56 | 47.22 | 15.78 | 0.39 | too thin |
| control_random_hiatr | 10 | 120 | 14.17 | -9.22 | -12.08 | 47.06 | -10.99 | 45.63 | -1.08 | 0.53 | too thin |
| dot_compressing_black | 16 | 123 | 23.58 | -4.73 | -1.66 | 58.62 | -7.89 | 46.81 | 6.24 | 0.80 | too thin |
| dot_compressing_hot | 16 | 121 | 29.75 | -9.10 | -11.45 | 44.44 | -4.74 | 48.24 | -6.71 | 0.29 | no gain |
| dot_fire_after_black | 4 | 30 | 13.33 | -7.91 | -4.89 | 50.00 | -8.19 | 46.15 | 3.29 |  | too thin |
| dot_fire_after_hot | 8 | 120 | 8.33 | -4.95 | -6.83 | 40.00 | -6.59 | 50.00 | -0.24 | 0.99 | too thin |
| hot_fire_hiatr | 6 | 105 | 6.67 | -9.48 | -1.78 | 57.14 | -11.89 | 44.90 | 10.11 |  | too thin |
| mom_run_1 | 19 | 116 | 30.17 | -8.38 | -8.31 | 51.43 | -8.37 | 40.74 | 0.06 | 0.38 | no gain |
| mom_run_2 | 13 | 122 | 22.95 | -7.03 | 0.30 | 60.71 | -8.92 | 40.43 | 9.23 | 0.49 | too thin |
| mom_run_3plus | 10 | 123 | 9.76 | -7.69 | -8.03 | 41.67 | -7.24 | 47.75 | -0.79 | 0.28 | too thin |
| score_70 | 13 | 127 | 14.96 | -7.47 | -11.07 | 42.11 | -7.67 | 47.22 | -3.40 | 0.48 | too thin |
| score_85 | 14 | 123 | 15.45 | -8.28 | -6.97 | 57.89 | -8.75 | 43.27 | 1.78 | 0.83 | too thin |
| score_92 | 8 | 100 | 14.00 | -8.43 | -1.81 | 57.14 | -7.28 | 51.16 | 5.47 | 0.68 | too thin |
| score_setup_70 | 13 | 126 | 15.87 | -8.34 | -12.17 | 40.00 | -7.87 | 45.28 | -4.30 | 0.32 | too thin |
| screener_top5 | 14 | 127 | 15.75 | -5.97 | -6.53 | 50.00 | -6.86 | 45.79 | 0.33 | 0.99 | too thin |
| time_0945-1030 | 23 | 123 | 54.47 | -9.18 | -5.84 | 55.22 | -14.96 | 33.93 | 9.12 | 0.03 | better than unconfirmed, still negative |
| time_1030-1130 | 8 | 125 | 8.80 | -5.49 | -1.18 | 63.64 | -4.85 | 56.14 | 3.67 | 0.10 | too thin |
| time_1130-1300 | 10 | 120 | 10.00 | -6.94 | -6.54 | 50.00 | -7.59 | 51.85 | 1.06 | 0.98 | too thin |
| time_1300-1500 | 16 | 120 | 20.83 | -0.62 | 2.30 | 72.00 | 0.21 | 62.11 | 2.09 | 0.86 | too thin |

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
| ALL signals (unique) | 23 | 1112 | 19.78 | -6.13 | -6.41 | 52.73 | -6.21 | 53.81 | -0.20 | 0.87 | replay (not scored) |
| control_random | 10 | 110 | 12.73 | -4.17 | -9.54 | 35.71 | -2.74 | 58.33 | -6.80 | 0.01 | replay (not scored) |
| control_random_hiatr | 10 | 103 | 13.59 | -4.89 | -6.36 | 57.14 | -4.70 | 58.43 | -1.66 | 0.64 | replay (not scored) |
| dot_compressing_black | 19 | 108 | 26.85 | -6.06 | -4.23 | 58.62 | -8.72 | 50.63 | 4.50 | 0.79 | replay (not scored) |
| dot_compressing_hot | 20 | 108 | 35.19 | -6.49 | -4.44 | 55.26 | -6.63 | 50.00 | 2.19 | 0.94 | replay (not scored) |
| dot_fire_after_black | 1 | 24 | 4.17 | -5.13 | -14.20 | 0.00 | -4.09 | 60.87 | -10.12 |  | replay (not scored) |
| dot_fire_after_hot | 7 | 108 | 8.33 | -4.06 | -1.77 | 55.56 | -4.40 | 55.56 | 2.63 |  | replay (not scored) |
| hot_fire_hiatr | 6 | 90 | 7.78 | -4.19 | 1.32 | 71.43 | -5.00 | 59.04 | 6.33 |  | replay (not scored) |
| mom_run_1 | 21 | 104 | 35.58 | -6.52 | -9.92 | 43.24 | -4.36 | 53.73 | -5.56 | 0.48 | replay (not scored) |
| mom_run_2 | 14 | 108 | 18.52 | -7.14 | -3.18 | 45.00 | -7.83 | 51.14 | 4.66 | 0.05 | replay (not scored) |
| mom_run_3plus | 11 | 109 | 14.68 | -0.73 | -2.96 | 62.50 | -2.63 | 59.14 | -0.32 | 0.36 | replay (not scored) |
| score_70 | 13 | 105 | 21.90 | -4.10 | -2.60 | 56.52 | -3.86 | 57.32 | 1.26 | 0.57 | replay (not scored) |
| score_85 | 12 | 107 | 18.69 | -3.56 | -8.18 | 45.00 | -1.62 | 62.07 | -6.56 | 0.54 | replay (not scored) |
| score_92 | 7 | 72 | 11.11 | -0.59 | 3.95 | 75.00 | -1.91 | 62.50 | 5.86 |  | replay (not scored) |
| score_setup_70 | 12 | 105 | 19.05 | -4.64 | -3.78 | 55.00 | -4.27 | 56.47 | 0.50 | 0.89 | replay (not scored) |
| screener_top5 | 15 | 107 | 26.17 | -1.97 | -6.82 | 53.57 | -2.85 | 56.96 | -3.97 | 0.25 | replay (not scored) |
| time_0945-1030 | 16 | 106 | 43.40 | -5.60 | -3.09 | 63.04 | -2.89 | 65.00 | -0.20 | 0.76 | replay (not scored) |
| time_1030-1130 | 6 | 109 | 6.42 | -5.52 | -9.91 | 28.57 | -3.06 | 59.80 | -6.86 |  | replay (not scored) |
| time_1130-1300 | 12 | 109 | 18.35 | -8.92 | -5.14 | 55.00 | -10.27 | 44.94 | 5.12 | 0.86 | replay (not scored) |
| time_1300-1500 | 14 | 106 | 19.81 | -10.88 | -16.66 | 42.86 | -10.34 | 45.88 | -6.32 | 0.53 | replay (not scored) |

The LITE rule (ribbon + momentum only, no squeeze condition) is in data/confirm5_summary.csv (level = lite).
