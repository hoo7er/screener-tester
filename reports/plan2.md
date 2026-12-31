# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## Schwab real-time quotes (primary) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 82 | 17 | 20.7 | 16 | 94.1 | 10 | -5.8 | 50.0 | -5.5 | -4.6 | -6.5 | 100.0 | 0.5 | too thin |
| immediate | 240 | 49 | 20.4 | 41 | 83.7 | 15 | -5.2 | 53.7 | -4.3 | -3.3 | -5.0 | 75.0 | 0.9 | not positive |
| not_confirmed | 158 | 32 | 20.3 | 30 | 93.8 | 12 | -9.9 | 43.3 | -9.3 | -7.0 | -8.6 | 100.0 | 0.2 | not positive |

## Schwab real-time quotes (primary) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 80 | 16 | 20.0 | 15 | 93.8 | 8 | -1.2 | 60.0 | -1.1 | -0.2 | -1.9 | 100.0 | 0.4 | too thin |
| immediate | 238 | 41 | 17.2 | 30 | 73.2 | 13 | -9.7 | 50.0 | -7.1 | -5.7 | -7.6 | 72.7 | 0.2 | not positive |
| not_confirmed | 158 | 25 | 15.8 | 18 | 72.0 | 13 | -10.3 | 50.0 | -7.4 | -8.5 | -10.4 | 57.1 | 0.1 | too thin |

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 127 | 31 | 24.4 | 29 | 93.5 | 19 | -11.2 | 41.4 | -10.5 | -8.1 | -9.9 | 100.0 | 0.2 | too thin |
| immediate | 435 | 112 | 25.7 | 99 | 88.4 | 25 | -9.4 | 47.5 | -8.3 | -6.0 | -7.9 | 76.9 | 0.0 | not positive |
| not_confirmed | 308 | 81 | 26.3 | 77 | 95.1 | 22 | -13.1 | 41.6 | -12.5 | -11.3 | -13.1 | 75.0 | 0.0 | not positive |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 124 | 24 | 19.4 | 23 | 95.8 | 14 | -7.9 | 47.8 | -7.6 | -6.9 | -8.6 | 100.0 | 0.3 | too thin |
| immediate | 432 | 98 | 22.7 | 78 | 79.6 | 23 | -9.9 | 48.7 | -7.9 | -6.9 | -8.8 | 65.0 | 0.1 | not positive |
| not_confirmed | 308 | 74 | 24.0 | 63 | 85.1 | 23 | -13.5 | 42.9 | -11.5 | -11.6 | -13.5 | 63.6 | 0.0 | not positive |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 33 | 14 | 42.4 | 13 | 92.9 | 9 | 4.8 | 76.9 | 4.5 | 5.5 | 3.8 | 100.0 | 0.4 | too thin |
| time_1300-1500 | 5 | 1 | 20.0 | 0 | 0.0 | 1 |  |  | 0.0 | 15.0 | 12.9 | 100.0 |  | too thin |
| time_1130-1300 | 21 | 5 | 23.8 | 5 | 100.0 | 5 | -3.0 | 60.0 | -3.0 | -3.0 | -4.7 |  |  | too thin |
| control_random | 40 | 5 | 12.5 | 4 | 80.0 | 5 | -5.7 | 50.0 | -4.6 | -1.6 | -3.3 | 100.0 |  | too thin |
| score_92 | 27 | 13 | 48.1 | 13 | 100.0 | 10 | -5.0 | 53.8 | -5.0 | -1.5 | -3.1 |  | 0.7 | too thin |
| score_85 | 48 | 18 | 37.5 | 15 | 83.3 | 13 | -6.2 | 53.3 | -5.1 | -0.1 | -2.0 | 100.0 | 0.3 | too thin |
| hot_fire_hiatr | 44 | 19 | 43.2 | 17 | 89.5 | 12 | -6.2 | 52.9 | -5.5 | -3.9 | -5.7 | 100.0 | 0.2 | too thin |
| dot_fire_after_hot | 43 | 14 | 32.6 | 12 | 85.7 | 11 | -7.6 | 50.0 | -6.5 | -4.3 | -6.0 | 100.0 | 0.1 | too thin |
| mom_run_1 | 58 | 15 | 25.9 | 14 | 93.3 | 11 | -7.2 | 50.0 | -6.7 | -2.7 | -4.8 | 100.0 | 1.0 | too thin |
| mom_run_2 | 31 | 12 | 38.7 | 10 | 83.3 | 11 | -8.3 | 50.0 | -6.9 | -6.6 | -8.5 | 50.0 | 0.3 | too thin |
| score_70 | 51 | 18 | 35.3 | 16 | 88.9 | 14 | -10.4 | 43.8 | -9.3 | -5.1 | -7.0 | 100.0 | 0.2 | too thin |
| score_setup_70 | 49 | 16 | 32.7 | 14 | 87.5 | 13 | -10.6 | 42.9 | -9.3 | -4.6 | -6.4 | 100.0 | 0.1 | too thin |
| control_random_hiatr | 47 | 14 | 29.8 | 12 | 85.7 | 12 | -11.1 | 41.7 | -9.5 | -4.4 | -6.0 | 100.0 | 0.1 | too thin |
| mom_run_3plus | 19 | 5 | 26.3 | 5 | 100.0 | 4 | -11.1 | 40.0 | -11.1 | -11.1 | -12.9 |  |  | too thin |
| time_0945-1030 | 122 | 28 | 23.0 | 27 | 96.4 | 18 | -12.9 | 40.7 | -12.4 | -10.4 | -12.2 | 100.0 | 0.1 | too thin |
| screener_top5 | 48 | 14 | 29.2 | 12 | 85.7 | 12 | -14.8 | 41.7 | -12.7 | -7.4 | -9.4 | 100.0 | 0.1 | too thin |
| dot_compressing_black | 51 | 10 | 19.6 | 8 | 80.0 | 9 | -17.2 | 25.0 | -13.8 | -6.7 | -8.3 | 50.0 | 0.0 | too thin |
| dot_compressing_hot | 46 | 8 | 17.4 | 8 | 100.0 | 6 | -18.0 | 37.5 | -18.0 | -12.3 | -14.6 |  |  | too thin |
| dot_fire_after_black | 10 | 4 | 40.0 | 3 | 75.0 | 3 | -40.0 | 0.0 | -30.0 | -36.8 | -38.7 | 0.0 |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| screener_top5 | 48 | 6 | 12.5 | 4 | 66.7 | 6 | 15.0 | 100.0 | 10.0 | 11.2 | 9.5 | 50.0 |  | too thin |
| dot_compressing_hot | 45 | 6 | 13.3 | 4 | 66.7 | 6 | 4.3 | 75.0 | 2.9 | 7.9 | 5.8 | 100.0 |  | too thin |
| score_70 | 51 | 9 | 17.6 | 7 | 77.8 | 8 | 2.2 | 71.4 | 1.7 | 2.5 | 0.4 | 50.0 | 0.2 | too thin |
| mom_run_2 | 31 | 7 | 22.6 | 3 | 42.9 | 6 | 0.0 | 66.7 | 0.0 | 2.3 | 0.3 | 50.0 |  | too thin |
| score_setup_70 | 49 | 10 | 20.4 | 8 | 80.0 | 9 | -1.8 | 62.5 | -1.5 | -0.7 | -2.7 | 50.0 | 0.6 | too thin |
| mom_run_1 | 56 | 11 | 19.6 | 9 | 81.8 | 10 | -4.8 | 55.6 | -3.9 | -1.2 | -3.1 | 100.0 | 0.9 | too thin |
| control_random_hiatr | 47 | 9 | 19.1 | 8 | 88.9 | 7 | -5.8 | 62.5 | -5.2 | -8.2 | -9.4 | 0.0 |  | too thin |
| time_1300-1500 | 5 | 2 | 40.0 | 2 | 100.0 | 2 | -6.1 | 50.0 | -6.1 | -6.1 | -7.4 |  |  | too thin |
| control_random | 40 | 7 | 17.5 | 6 | 85.7 | 7 | -7.3 | 50.0 | -6.2 | -4.1 | -6.5 | 100.0 |  | too thin |
| time_1130-1300 | 21 | 9 | 42.9 | 7 | 77.8 | 7 | -9.1 | 57.1 | -7.1 | -3.8 | -6.0 | 100.0 |  | too thin |
| mom_run_3plus | 19 | 6 | 31.6 | 5 | 83.3 | 5 | -8.7 | 60.0 | -7.3 | -12.0 | -14.2 | 0.0 |  | too thin |
| score_85 | 48 | 12 | 25.0 | 8 | 66.7 | 10 | -11.1 | 50.0 | -7.4 | -7.9 | -9.8 | 50.0 | 0.5 | too thin |
| time_1030-1130 | 33 | 11 | 33.3 | 8 | 72.7 | 10 | -10.4 | 50.0 | -7.6 | -3.5 | -5.5 | 100.0 | 0.3 | too thin |
| dot_fire_after_black | 10 | 4 | 40.0 | 3 | 75.0 | 3 | -10.6 | 33.3 | -8.0 | -15.1 | -17.1 | 0.0 |  | too thin |
| dot_fire_after_hot | 43 | 10 | 23.3 | 8 | 80.0 | 8 | -11.1 | 50.0 | -8.8 | -8.1 | -10.1 | 50.0 | 0.6 | too thin |
| time_0945-1030 | 121 | 23 | 19.0 | 21 | 91.3 | 13 | -10.4 | 47.6 | -9.5 | -8.6 | -10.4 | 0.0 | 0.3 | too thin |
| hot_fire_hiatr | 44 | 16 | 36.4 | 14 | 87.5 | 11 | -12.7 | 42.9 | -11.1 | -9.2 | -11.0 | 100.0 | 0.2 | too thin |
| score_92 | 27 | 9 | 33.3 | 6 | 66.7 | 8 | -26.8 | 16.7 | -17.8 | -12.8 | -15.0 | 100.0 | 0.0 | too thin |
| dot_compressing_black | 51 | 11 | 21.6 | 7 | 63.6 | 10 | -33.5 | 14.3 | -21.3 | -19.9 | -21.6 | 75.0 | 0.0 | too thin |

