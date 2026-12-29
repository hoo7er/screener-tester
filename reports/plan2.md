# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## Schwab real-time quotes (primary) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 73 | 17 | 23.3 | 16 | 94.1 | 10 | -5.8 | 50.0 | -5.5 | -4.6 | -6.5 | 100.0 | 0.5 | too thin |
| immediate | 208 | 46 | 22.1 | 39 | 84.8 | 13 | -5.1 | 53.8 | -4.3 | -3.5 | -5.3 | 71.4 | 0.8 | not positive |
| not_confirmed | 135 | 29 | 21.5 | 27 | 93.1 | 10 | -9.5 | 44.4 | -8.9 | -6.3 | -8.0 | 100.0 | 0.2 | too thin |

## Schwab real-time quotes (primary) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 71 | 14 | 19.7 | 13 | 92.9 | 6 | -3.7 | 53.8 | -3.4 | -2.3 | -4.0 | 100.0 |  | too thin |
| immediate | 206 | 36 | 17.5 | 27 | 75.0 | 11 | -7.5 | 55.6 | -5.6 | -4.9 | -6.6 | 66.7 | 0.4 | too thin |
| not_confirmed | 135 | 22 | 16.3 | 16 | 72.7 | 11 | -8.0 | 56.2 | -5.8 | -5.7 | -7.5 | 66.7 | 0.2 | too thin |

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 118 | 31 | 26.3 | 29 | 93.5 | 19 | -11.2 | 41.4 | -10.5 | -8.1 | -9.9 | 100.0 | 0.2 | too thin |
| immediate | 403 | 109 | 27.0 | 97 | 89.0 | 23 | -9.4 | 47.4 | -8.4 | -6.2 | -8.0 | 75.0 | 0.0 | not positive |
| not_confirmed | 285 | 78 | 27.4 | 74 | 94.9 | 20 | -13.1 | 41.9 | -12.4 | -11.2 | -13.1 | 75.0 | 0.0 | not positive |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 115 | 22 | 19.1 | 21 | 95.5 | 12 | -10.1 | 42.9 | -9.6 | -8.9 | -10.5 | 100.0 | 0.1 | too thin |
| immediate | 400 | 93 | 23.2 | 75 | 80.6 | 21 | -9.1 | 50.7 | -7.4 | -6.7 | -8.5 | 61.1 | 0.1 | not positive |
| not_confirmed | 285 | 71 | 24.9 | 61 | 85.9 | 21 | -13.0 | 44.3 | -11.1 | -10.9 | -12.8 | 70.0 | 0.0 | not positive |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 30 | 14 | 46.7 | 13 | 92.9 | 9 | 4.8 | 76.9 | 4.5 | 5.5 | 3.8 | 100.0 | 0.4 | too thin |
| time_1300-1500 | 5 | 1 | 20.0 | 0 | 0.0 | 1 |  |  | 0.0 | 15.0 | 12.9 | 100.0 |  | too thin |
| time_1130-1300 | 21 | 5 | 23.8 | 5 | 100.0 | 5 | -3.0 | 60.0 | -3.0 | -3.0 | -4.7 |  |  | too thin |
| score_92 | 23 | 12 | 52.2 | 12 | 100.0 | 9 | -3.1 | 58.3 | -3.1 | 0.7 | -0.9 |  | 0.9 | too thin |
| score_85 | 44 | 17 | 38.6 | 14 | 82.4 | 12 | -4.6 | 57.1 | -3.8 | 1.5 | -0.4 | 100.0 | 0.5 | too thin |
| dot_fire_after_hot | 39 | 13 | 33.3 | 11 | 84.6 | 10 | -5.7 | 54.5 | -4.8 | -2.5 | -4.2 | 100.0 | 0.2 | too thin |
| mom_run_2 | 28 | 11 | 39.3 | 9 | 81.8 | 10 | -6.1 | 55.6 | -5.0 | -4.7 | -6.6 | 50.0 | 0.4 | too thin |
| hot_fire_hiatr | 41 | 17 | 41.5 | 15 | 88.2 | 11 | -6.1 | 53.3 | -5.4 | -3.6 | -5.5 | 100.0 | 0.3 | too thin |
| control_random | 35 | 4 | 11.4 | 4 | 100.0 | 4 | -5.7 | 50.0 | -5.7 | -5.7 | -7.3 |  |  | too thin |
| mom_run_1 | 54 | 15 | 27.8 | 14 | 93.3 | 11 | -7.2 | 50.0 | -6.7 | -2.7 | -4.8 | 100.0 | 1.0 | too thin |
| score_setup_70 | 45 | 15 | 33.3 | 13 | 86.7 | 12 | -9.2 | 46.2 | -8.0 | -3.0 | -4.9 | 100.0 | 0.2 | too thin |
| score_70 | 47 | 17 | 36.2 | 15 | 88.2 | 13 | -9.2 | 46.7 | -8.2 | -3.7 | -5.7 | 100.0 | 0.3 | too thin |
| control_random_hiatr | 42 | 13 | 31.0 | 12 | 92.3 | 11 | -11.1 | 41.7 | -10.3 | -5.9 | -7.5 | 100.0 | 0.1 | too thin |
| mom_run_3plus | 18 | 5 | 27.8 | 5 | 100.0 | 4 | -11.1 | 40.0 | -11.1 | -11.1 | -12.9 |  |  | too thin |
| time_0945-1030 | 112 | 28 | 25.0 | 27 | 96.4 | 18 | -12.9 | 40.7 | -12.4 | -10.4 | -12.2 | 100.0 | 0.1 | too thin |
| screener_top5 | 45 | 14 | 31.1 | 12 | 85.7 | 12 | -14.8 | 41.7 | -12.7 | -7.4 | -9.4 | 100.0 | 0.1 | too thin |
| dot_compressing_black | 47 | 10 | 21.3 | 8 | 80.0 | 9 | -17.2 | 25.0 | -13.8 | -6.7 | -8.3 | 50.0 | 0.0 | too thin |
| dot_compressing_hot | 43 | 8 | 18.6 | 8 | 100.0 | 6 | -18.0 | 37.5 | -18.0 | -12.3 | -14.6 |  |  | too thin |
| dot_fire_after_black | 9 | 4 | 44.4 | 3 | 75.0 | 3 | -40.0 | 0.0 | -30.0 | -36.8 | -38.7 | 0.0 |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 47 | 6 | 12.8 | 5 | 83.3 | 6 | 15.0 | 100.0 | 12.5 | 11.2 | 9.4 | 0.0 |  | too thin |
| screener_top5 | 45 | 5 | 11.1 | 4 | 80.0 | 5 | 15.0 | 100.0 | 12.0 | 10.4 | 8.8 | 0.0 |  | too thin |
| score_setup_70 | 45 | 7 | 15.6 | 6 | 85.7 | 7 | 7.5 | 83.3 | 6.4 | 5.3 | 3.6 | 0.0 |  | too thin |
| mom_run_2 | 28 | 5 | 17.9 | 2 | 40.0 | 5 | 15.0 | 100.0 | 6.0 | 6.2 | 4.5 | 33.3 |  | too thin |
| dot_compressing_hot | 42 | 5 | 11.9 | 4 | 80.0 | 5 | 4.3 | 75.0 | 3.5 | 6.5 | 4.4 | 100.0 |  | too thin |
| dot_fire_after_black | 9 | 3 | 33.3 | 2 | 66.7 | 2 | -1.6 | 50.0 | -1.1 | -10.5 | -12.3 | 0.0 |  | too thin |
| mom_run_3plus | 18 | 5 | 27.8 | 4 | 80.0 | 4 | -3.4 | 75.0 | -2.7 | -8.5 | -10.5 | 0.0 |  | too thin |
| score_85 | 44 | 9 | 20.5 | 6 | 66.7 | 8 | -4.8 | 66.7 | -3.2 | -5.6 | -7.2 | 33.3 | 0.8 | too thin |
| dot_fire_after_hot | 39 | 8 | 20.5 | 6 | 75.0 | 7 | -4.8 | 66.7 | -3.6 | -2.7 | -4.4 | 50.0 |  | too thin |
| mom_run_1 | 52 | 10 | 19.2 | 9 | 90.0 | 9 | -4.8 | 55.6 | -4.3 | -2.8 | -4.6 | 100.0 | 0.9 | too thin |
| control_random_hiatr | 42 | 9 | 21.4 | 8 | 88.9 | 7 | -5.8 | 62.5 | -5.2 | -8.2 | -9.4 | 0.0 |  | too thin |
| time_1300-1500 | 5 | 2 | 40.0 | 2 | 100.0 | 2 | -6.1 | 50.0 | -6.1 | -6.1 | -7.4 |  |  | too thin |
| time_1130-1300 | 21 | 9 | 42.9 | 7 | 77.8 | 7 | -9.1 | 57.1 | -7.1 | -3.8 | -6.0 | 100.0 |  | too thin |
| control_random | 35 | 6 | 17.1 | 6 | 100.0 | 6 | -7.3 | 50.0 | -7.3 | -7.3 | -9.7 |  |  | too thin |
| time_1030-1130 | 30 | 10 | 33.3 | 8 | 80.0 | 9 | -10.4 | 50.0 | -8.3 | -5.3 | -7.3 | 100.0 | 0.3 | too thin |
| time_0945-1030 | 111 | 23 | 20.7 | 21 | 91.3 | 13 | -10.4 | 47.6 | -9.5 | -8.6 | -10.4 | 0.0 | 0.3 | too thin |
| hot_fire_hiatr | 41 | 15 | 36.6 | 13 | 86.7 | 10 | -11.3 | 46.2 | -9.8 | -7.8 | -9.5 | 100.0 | 0.4 | too thin |
| dot_compressing_black | 47 | 11 | 23.4 | 7 | 63.6 | 10 | -33.5 | 14.3 | -21.3 | -19.9 | -21.6 | 75.0 | 0.0 | too thin |
| score_92 | 23 | 6 | 26.1 | 5 | 83.3 | 6 | -26.1 | 20.0 | -21.8 | -19.3 | -21.2 | 100.0 |  | too thin |

