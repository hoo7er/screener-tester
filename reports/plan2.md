# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## Schwab real-time quotes (primary) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 59 | 13 | 22.0 | 12 | 92.3 | 7 | -3.0 | 58.3 | -2.8 | -1.6 | -3.8 | 100.0 |  | too thin |
| immediate | 157 | 37 | 23.6 | 33 | 89.2 | 10 | -3.6 | 57.6 | -3.2 | -2.7 | -4.5 | 75.0 | 0.4 | not positive |
| not_confirmed | 98 | 23 | 23.5 | 22 | 95.7 | 8 | -11.1 | 40.9 | -10.6 | -8.0 | -9.7 | 100.0 | 0.3 | too thin |

## Schwab real-time quotes (primary) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 57 | 9 | 15.8 | 8 | 88.9 | 5 | 3.0 | 75.0 | 2.7 | 4.3 | 2.6 | 100.0 |  | too thin |
| immediate | 155 | 21 | 13.5 | 15 | 71.4 | 9 | -2.5 | 66.7 | -1.8 | 0.5 | -1.4 | 83.3 | 1.0 | too thin |
| not_confirmed | 98 | 14 | 14.3 | 12 | 85.7 | 9 | -5.6 | 58.3 | -4.8 | -2.7 | -4.6 | 100.0 | 0.5 | too thin |

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 99 | 26 | 26.3 | 25 | 96.2 | 15 | -10.8 | 44.0 | -10.3 | -8.0 | -9.9 | 100.0 | 0.2 | too thin |
| immediate | 337 | 98 | 29.1 | 90 | 91.8 | 19 | -8.5 | 48.9 | -7.8 | -5.7 | -7.6 | 75.0 | 0.1 | not positive |
| not_confirmed | 238 | 71 | 29.8 | 68 | 95.8 | 17 | -13.1 | 41.2 | -12.5 | -11.4 | -13.3 | 66.7 | 0.0 | not positive |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 96 | 16 | 16.7 | 15 | 93.8 | 10 | -10.3 | 46.7 | -9.7 | -8.7 | -10.5 | 100.0 | 0.1 | too thin |
| immediate | 334 | 74 | 22.2 | 59 | 79.7 | 18 | -8.7 | 52.5 | -6.9 | -5.8 | -7.7 | 66.7 | 0.3 | not positive |
| not_confirmed | 238 | 60 | 25.2 | 54 | 90.0 | 18 | -11.8 | 46.3 | -10.6 | -9.8 | -11.8 | 83.3 | 0.1 | not positive |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 24 | 12 | 50.0 | 12 | 100.0 | 8 | 4.0 | 75.0 | 4.0 | 4.0 | 2.1 |  | 0.5 | too thin |
| time_1130-1300 | 20 | 5 | 25.0 | 5 | 100.0 | 5 | -3.0 | 60.0 | -3.0 | -3.0 | -4.7 |  |  | too thin |
| score_92 | 23 | 12 | 52.2 | 12 | 100.0 | 9 | -3.1 | 58.3 | -3.1 | 0.7 | -0.9 |  | 0.9 | too thin |
| score_85 | 39 | 15 | 38.5 | 13 | 86.7 | 10 | -6.1 | 53.8 | -5.3 | -0.3 | -2.2 | 100.0 | 0.3 | too thin |
| control_random | 30 | 4 | 13.3 | 4 | 100.0 | 4 | -5.7 | 50.0 | -5.7 | -5.7 | -7.3 |  |  | too thin |
| hot_fire_hiatr | 36 | 16 | 44.4 | 14 | 87.5 | 10 | -7.6 | 50.0 | -6.7 | -4.8 | -6.6 | 100.0 | 0.2 | too thin |
| dot_fire_after_hot | 30 | 11 | 36.7 | 10 | 90.9 | 8 | -7.8 | 50.0 | -7.1 | -5.7 | -7.3 | 100.0 | 0.1 | too thin |
| mom_run_1 | 46 | 14 | 30.4 | 14 | 100.0 | 10 | -7.2 | 50.0 | -7.2 | -4.0 | -6.1 |  | 1.0 | too thin |
| mom_run_2 | 24 | 9 | 37.5 | 8 | 88.9 | 8 | -8.7 | 50.0 | -7.8 | -6.1 | -8.1 | 100.0 | 0.3 | too thin |
| control_random_hiatr | 35 | 12 | 34.3 | 11 | 91.7 | 10 | -9.6 | 45.5 | -8.8 | -4.1 | -5.7 | 100.0 | 0.1 | too thin |
| score_70 | 41 | 16 | 39.0 | 14 | 87.5 | 12 | -11.0 | 42.9 | -9.6 | -4.9 | -6.8 | 100.0 | 0.2 | too thin |
| score_setup_70 | 39 | 14 | 35.9 | 12 | 85.7 | 11 | -11.3 | 41.7 | -9.7 | -4.3 | -6.1 | 100.0 | 0.1 | too thin |
| dot_compressing_black | 36 | 8 | 22.2 | 6 | 75.0 | 7 | -13.4 | 33.3 | -10.0 | -1.2 | -2.8 | 50.0 |  | too thin |
| mom_run_3plus | 16 | 5 | 31.2 | 5 | 100.0 | 4 | -11.1 | 40.0 | -11.1 | -11.1 | -12.9 |  |  | too thin |
| time_0945-1030 | 92 | 27 | 29.3 | 26 | 96.3 | 17 | -12.3 | 42.3 | -11.9 | -9.8 | -11.6 | 100.0 | 0.2 | too thin |
| dot_fire_after_black | 7 | 2 | 28.6 | 1 | 50.0 | 2 | -25.7 | 0.0 | -12.9 | -26.5 | -28.0 | 0.0 |  | too thin |
| screener_top5 | 40 | 13 | 32.5 | 11 | 84.6 | 11 | -17.6 | 36.4 | -14.9 | -9.1 | -11.1 | 100.0 | 0.0 | too thin |
| dot_compressing_hot | 37 | 8 | 21.6 | 8 | 100.0 | 6 | -18.0 | 37.5 | -18.0 | -12.3 | -14.6 |  |  | too thin |
| time_1300-1500 | 3 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 7 | 1 | 14.3 | 1 | 100.0 | 1 | 15.0 | 100.0 | 15.0 | 15.0 | 14.1 |  |  | too thin |
| score_70 | 41 | 6 | 14.6 | 5 | 83.3 | 6 | 15.0 | 100.0 | 12.5 | 11.2 | 9.4 | 0.0 |  | too thin |
| screener_top5 | 40 | 5 | 12.5 | 4 | 80.0 | 5 | 15.0 | 100.0 | 12.0 | 10.4 | 8.8 | 0.0 |  | too thin |
| mom_run_2 | 24 | 4 | 16.7 | 2 | 50.0 | 4 | 15.0 | 100.0 | 7.5 | 9.3 | 7.6 | 50.0 |  | too thin |
| score_setup_70 | 39 | 7 | 17.9 | 6 | 85.7 | 7 | 7.5 | 83.3 | 6.4 | 5.3 | 3.6 | 0.0 |  | too thin |
| control_random_hiatr | 35 | 7 | 20.0 | 6 | 85.7 | 5 | 7.5 | 83.3 | 6.4 | 2.6 | 1.2 | 0.0 |  | too thin |
| dot_compressing_hot | 36 | 5 | 13.9 | 4 | 80.0 | 5 | 4.3 | 75.0 | 3.5 | 6.5 | 4.4 | 100.0 |  | too thin |
| mom_run_3plus | 16 | 5 | 31.2 | 4 | 80.0 | 4 | -3.4 | 75.0 | -2.7 | -8.5 | -10.5 | 0.0 |  | too thin |
| control_random | 30 | 5 | 16.7 | 5 | 100.0 | 5 | -2.9 | 60.0 | -2.9 | -2.9 | -5.2 |  |  | too thin |
| score_85 | 39 | 8 | 20.5 | 6 | 75.0 | 7 | -4.8 | 66.7 | -3.6 | -8.1 | -9.7 | 0.0 |  | too thin |
| dot_fire_after_hot | 30 | 7 | 23.3 | 6 | 85.7 | 6 | -4.8 | 66.7 | -4.1 | -5.2 | -6.9 | 0.0 |  | too thin |
| mom_run_1 | 44 | 8 | 18.2 | 7 | 87.5 | 7 | -6.0 | 57.1 | -5.3 | -3.4 | -5.5 | 100.0 |  | too thin |
| hot_fire_hiatr | 36 | 15 | 41.7 | 13 | 86.7 | 10 | -11.3 | 46.2 | -9.8 | -7.8 | -9.5 | 100.0 | 0.4 | too thin |
| time_1130-1300 | 20 | 8 | 40.0 | 6 | 75.0 | 6 | -13.1 | 50.0 | -9.9 | -6.1 | -8.4 | 100.0 |  | too thin |
| time_1030-1130 | 24 | 7 | 29.2 | 6 | 85.7 | 7 | -11.8 | 50.0 | -10.1 | -8.0 | -10.2 | 100.0 |  | too thin |
| time_0945-1030 | 91 | 18 | 19.8 | 16 | 88.9 | 10 | -12.4 | 43.8 | -11.0 | -9.9 | -11.8 | 0.0 | 0.5 | too thin |
| dot_compressing_black | 36 | 8 | 22.2 | 4 | 50.0 | 7 | -28.0 | 25.0 | -14.0 | -12.0 | -13.9 | 75.0 |  | too thin |
| score_92 | 23 | 6 | 26.1 | 5 | 83.3 | 6 | -26.1 | 20.0 | -21.8 | -19.3 | -21.2 | 100.0 |  | too thin |
| time_1300-1500 | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -27.2 | 0.0 | -27.2 | -27.2 | -29.1 |  |  | too thin |

