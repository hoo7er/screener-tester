# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## Schwab real-time quotes (primary) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 67 | 16 | 23.9 | 15 | 93.8 | 9 | -7.2 | 46.7 | -6.8 | -5.8 | -7.8 | 100.0 | 0.3 | too thin |
| immediate | 189 | 45 | 23.8 | 39 | 86.7 | 12 | -5.1 | 53.8 | -4.4 | -4.0 | -5.7 | 66.7 | 0.8 | not positive |
| not_confirmed | 122 | 29 | 23.8 | 27 | 93.1 | 10 | -9.5 | 44.4 | -8.9 | -6.3 | -8.0 | 100.0 | 0.2 | too thin |

## Schwab real-time quotes (primary) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 65 | 14 | 21.5 | 13 | 92.9 | 6 | -3.7 | 53.8 | -3.4 | -2.3 | -4.0 | 100.0 |  | too thin |
| immediate | 187 | 34 | 18.2 | 25 | 73.5 | 10 | -4.2 | 60.0 | -3.1 | -2.3 | -4.0 | 66.7 | 0.9 | too thin |
| not_confirmed | 122 | 19 | 15.6 | 15 | 78.9 | 10 | -4.4 | 60.0 | -3.5 | -0.3 | -2.2 | 100.0 | 0.4 | too thin |

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 107 | 29 | 27.1 | 28 | 96.6 | 17 | -12.2 | 39.3 | -11.8 | -9.7 | -11.5 | 100.0 | 0.1 | too thin |
| immediate | 369 | 106 | 28.7 | 96 | 90.6 | 21 | -8.8 | 47.9 | -8.0 | -6.0 | -7.9 | 70.0 | 0.1 | not positive |
| not_confirmed | 262 | 77 | 29.4 | 73 | 94.8 | 19 | -12.4 | 42.5 | -11.7 | -10.5 | -12.4 | 75.0 | 0.0 | not positive |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 104 | 21 | 20.2 | 20 | 95.2 | 11 | -11.3 | 40.0 | -10.8 | -10.1 | -11.7 | 100.0 | 0.1 | too thin |
| immediate | 366 | 87 | 23.8 | 69 | 79.3 | 19 | -8.4 | 52.2 | -6.7 | -5.9 | -7.8 | 61.1 | 0.3 | not positive |
| not_confirmed | 262 | 65 | 24.8 | 57 | 87.7 | 19 | -11.1 | 47.4 | -9.8 | -8.6 | -10.5 | 87.5 | 0.1 | not positive |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 28 | 14 | 50.0 | 13 | 92.9 | 9 | 4.8 | 76.9 | 4.5 | 5.5 | 3.8 | 100.0 | 0.4 | too thin |
| time_1130-1300 | 21 | 5 | 23.8 | 5 | 100.0 | 5 | -3.0 | 60.0 | -3.0 | -3.0 | -4.7 |  |  | too thin |
| score_92 | 23 | 12 | 52.2 | 12 | 100.0 | 9 | -3.1 | 58.3 | -3.1 | 0.7 | -0.9 |  | 0.9 | too thin |
| score_85 | 42 | 17 | 40.5 | 14 | 82.4 | 12 | -4.6 | 57.1 | -3.8 | 1.5 | -0.4 | 100.0 | 0.5 | too thin |
| dot_fire_after_hot | 37 | 13 | 35.1 | 11 | 84.6 | 10 | -5.7 | 54.5 | -4.8 | -2.5 | -4.2 | 100.0 | 0.2 | too thin |
| mom_run_2 | 26 | 11 | 42.3 | 9 | 81.8 | 10 | -6.1 | 55.6 | -5.0 | -4.7 | -6.6 | 50.0 | 0.4 | too thin |
| hot_fire_hiatr | 40 | 17 | 42.5 | 15 | 88.2 | 11 | -6.1 | 53.3 | -5.4 | -3.6 | -5.5 | 100.0 | 0.3 | too thin |
| control_random | 31 | 4 | 12.9 | 4 | 100.0 | 4 | -5.7 | 50.0 | -5.7 | -5.7 | -7.3 |  |  | too thin |
| mom_run_1 | 48 | 14 | 29.2 | 14 | 100.0 | 10 | -7.2 | 50.0 | -7.2 | -4.0 | -6.1 |  | 1.0 | too thin |
| score_setup_70 | 42 | 15 | 35.7 | 13 | 86.7 | 12 | -9.2 | 46.2 | -8.0 | -3.0 | -4.9 | 100.0 | 0.2 | too thin |
| score_70 | 44 | 17 | 38.6 | 15 | 88.2 | 13 | -9.2 | 46.7 | -8.2 | -3.7 | -5.7 | 100.0 | 0.3 | too thin |
| control_random_hiatr | 39 | 13 | 33.3 | 12 | 92.3 | 11 | -11.1 | 41.7 | -10.3 | -5.9 | -7.5 | 100.0 | 0.1 | too thin |
| mom_run_3plus | 17 | 5 | 29.4 | 5 | 100.0 | 4 | -11.1 | 40.0 | -11.1 | -11.1 | -12.9 |  |  | too thin |
| time_0945-1030 | 102 | 28 | 27.5 | 27 | 96.4 | 18 | -12.9 | 40.7 | -12.4 | -10.4 | -12.2 | 100.0 | 0.1 | too thin |
| screener_top5 | 43 | 14 | 32.6 | 12 | 85.7 | 12 | -14.8 | 41.7 | -12.7 | -7.4 | -9.4 | 100.0 | 0.1 | too thin |
| dot_compressing_black | 43 | 10 | 23.3 | 8 | 80.0 | 9 | -17.2 | 25.0 | -13.8 | -6.7 | -8.3 | 50.0 | 0.0 | too thin |
| dot_fire_after_black | 7 | 3 | 42.9 | 2 | 66.7 | 2 | -26.7 | 0.0 | -17.8 | -26.9 | -28.7 | 0.0 |  | too thin |
| dot_compressing_hot | 39 | 8 | 20.5 | 8 | 100.0 | 6 | -18.0 | 37.5 | -18.0 | -12.3 | -14.6 |  |  | too thin |
| time_1300-1500 | 3 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 44 | 6 | 13.6 | 5 | 83.3 | 6 | 15.0 | 100.0 | 12.5 | 11.2 | 9.4 | 0.0 |  | too thin |
| screener_top5 | 43 | 5 | 11.6 | 4 | 80.0 | 5 | 15.0 | 100.0 | 12.0 | 10.4 | 8.8 | 0.0 |  | too thin |
| score_setup_70 | 42 | 7 | 16.7 | 6 | 85.7 | 7 | 7.5 | 83.3 | 6.4 | 5.3 | 3.6 | 0.0 |  | too thin |
| mom_run_2 | 26 | 5 | 19.2 | 2 | 40.0 | 5 | 15.0 | 100.0 | 6.0 | 6.2 | 4.5 | 33.3 |  | too thin |
| dot_compressing_hot | 38 | 5 | 13.2 | 4 | 80.0 | 5 | 4.3 | 75.0 | 3.5 | 6.5 | 4.4 | 100.0 |  | too thin |
| control_random_hiatr | 39 | 8 | 20.5 | 7 | 87.5 | 6 | 2.4 | 71.4 | 2.1 | -1.3 | -2.6 | 0.0 |  | too thin |
| dot_fire_after_black | 7 | 3 | 42.9 | 2 | 66.7 | 2 | -1.6 | 50.0 | -1.1 | -10.5 | -12.3 | 0.0 |  | too thin |
| mom_run_3plus | 17 | 5 | 29.4 | 4 | 80.0 | 4 | -3.4 | 75.0 | -2.7 | -8.5 | -10.5 | 0.0 |  | too thin |
| score_85 | 42 | 9 | 21.4 | 6 | 66.7 | 8 | -4.8 | 66.7 | -3.2 | -5.6 | -7.2 | 33.3 | 0.8 | too thin |
| dot_fire_after_hot | 37 | 8 | 21.6 | 6 | 75.0 | 7 | -4.8 | 66.7 | -3.6 | -2.7 | -4.4 | 50.0 |  | too thin |
| mom_run_1 | 46 | 9 | 19.6 | 8 | 88.9 | 8 | -4.6 | 62.5 | -4.1 | -2.4 | -4.3 | 100.0 | 1.0 | too thin |
| time_1130-1300 | 21 | 9 | 42.9 | 7 | 77.8 | 7 | -9.1 | 57.1 | -7.1 | -3.8 | -6.0 | 100.0 |  | too thin |
| control_random | 31 | 6 | 19.4 | 6 | 100.0 | 6 | -7.3 | 50.0 | -7.3 | -7.3 | -9.7 |  |  | too thin |
| time_1030-1130 | 28 | 10 | 35.7 | 8 | 80.0 | 9 | -10.4 | 50.0 | -8.3 | -5.3 | -7.3 | 100.0 | 0.3 | too thin |
| time_0945-1030 | 101 | 21 | 20.8 | 19 | 90.5 | 11 | -10.4 | 47.4 | -9.4 | -8.5 | -10.3 | 0.0 | 0.4 | too thin |
| hot_fire_hiatr | 40 | 15 | 37.5 | 13 | 86.7 | 10 | -11.3 | 46.2 | -9.8 | -7.8 | -9.5 | 100.0 | 0.4 | too thin |
| dot_compressing_black | 43 | 9 | 20.9 | 5 | 55.6 | 8 | -28.3 | 20.0 | -15.7 | -13.9 | -15.9 | 75.0 | 0.1 | too thin |
| score_92 | 23 | 6 | 26.1 | 5 | 83.3 | 6 | -26.1 | 20.0 | -21.8 | -19.3 | -21.2 | 100.0 |  | too thin |
| time_1300-1500 | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -27.2 | 0.0 | -27.2 | -27.2 | -29.1 |  |  | too thin |

