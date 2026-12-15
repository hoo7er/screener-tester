# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## Schwab real-time quotes (primary) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 40 | 11 | 27.5 | 10 | 90.9 | 5 | -2.1 | 60.0 | -1.9 | -0.6 | -2.7 | 100.0 |  | too thin |
| immediate | 98 | 28 | 28.6 | 26 | 92.9 | 6 | -5.2 | 53.8 | -4.8 | -3.7 | -5.5 | 100.0 |  | too thin |
| not_confirmed | 58 | 17 | 29.3 | 16 | 94.1 | 5 | -15.3 | 31.2 | -14.4 | -10.9 | -12.4 | 100.0 |  | too thin |

## Schwab real-time quotes (primary) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 38 | 7 | 18.4 | 6 | 85.7 | 4 | 6.0 | 83.3 | 5.1 | 7.3 | 5.3 | 100.0 |  | too thin |
| immediate | 96 | 17 | 17.7 | 12 | 70.6 | 6 | -3.1 | 66.7 | -2.2 | -0.2 | -2.2 | 80.0 |  | too thin |
| not_confirmed | 58 | 10 | 17.2 | 8 | 80.0 | 6 | -10.4 | 50.0 | -8.3 | -5.3 | -7.4 | 100.0 |  | too thin |

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 80 | 24 | 30.0 | 23 | 95.8 | 13 | -11.0 | 43.5 | -10.6 | -8.1 | -9.9 | 100.0 | 0.3 | too thin |
| immediate | 274 | 89 | 32.5 | 83 | 93.3 | 15 | -9.4 | 47.0 | -8.8 | -6.4 | -8.2 | 83.3 | 0.0 | not positive |
| not_confirmed | 194 | 65 | 33.5 | 62 | 95.4 | 14 | -14.4 | 38.7 | -13.7 | -12.5 | -14.4 | 66.7 | 0.0 | not positive |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 77 | 14 | 18.2 | 13 | 92.9 | 9 | -11.0 | 46.2 | -10.2 | -9.1 | -11.0 | 100.0 | 0.1 | too thin |
| immediate | 271 | 70 | 25.8 | 56 | 80.0 | 15 | -9.2 | 51.8 | -7.3 | -6.3 | -8.3 | 64.3 | 0.3 | not positive |
| not_confirmed | 194 | 56 | 28.9 | 50 | 89.3 | 15 | -13.0 | 44.0 | -11.6 | -10.8 | -12.8 | 83.3 | 0.0 | not positive |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1130-1300 | 17 | 4 | 23.5 | 4 | 100.0 | 4 | 3.8 | 75.0 | 3.8 | 3.8 | 2.3 |  |  | too thin |
| time_1030-1130 | 20 | 10 | 50.0 | 10 | 100.0 | 7 | 1.7 | 70.0 | 1.7 | 1.7 | -0.0 |  |  | too thin |
| score_92 | 20 | 11 | 55.0 | 11 | 100.0 | 8 | -4.7 | 54.5 | -4.7 | -0.6 | -2.2 |  | 0.9 | too thin |
| control_random | 21 | 4 | 19.0 | 4 | 100.0 | 4 | -5.7 | 50.0 | -5.7 | -5.7 | -7.3 |  |  | too thin |
| score_85 | 33 | 14 | 42.4 | 12 | 85.7 | 9 | -7.9 | 50.0 | -6.7 | -1.4 | -3.2 | 100.0 | 0.2 | too thin |
| dot_fire_after_hot | 26 | 11 | 42.3 | 10 | 90.9 | 8 | -7.8 | 50.0 | -7.1 | -5.7 | -7.3 | 100.0 | 0.1 | too thin |
| hot_fire_hiatr | 30 | 15 | 50.0 | 14 | 93.3 | 9 | -7.6 | 50.0 | -7.1 | -6.1 | -7.8 | 100.0 | 0.2 | too thin |
| mom_run_2 | 20 | 9 | 45.0 | 8 | 88.9 | 8 | -8.7 | 50.0 | -7.8 | -6.1 | -8.1 | 100.0 | 0.3 | too thin |
| control_random_hiatr | 29 | 12 | 41.4 | 11 | 91.7 | 10 | -9.6 | 45.5 | -8.8 | -4.1 | -5.7 | 100.0 | 0.1 | too thin |
| mom_run_1 | 37 | 13 | 35.1 | 13 | 100.0 | 9 | -8.9 | 46.2 | -8.9 | -5.5 | -7.6 |  | 0.8 | too thin |
| score_setup_70 | 32 | 14 | 43.8 | 12 | 85.7 | 11 | -11.3 | 41.7 | -9.7 | -4.3 | -6.1 | 100.0 | 0.1 | too thin |
| dot_compressing_black | 28 | 8 | 28.6 | 6 | 75.0 | 7 | -13.4 | 33.3 | -10.0 | -1.2 | -2.8 | 50.0 |  | too thin |
| mom_run_3plus | 14 | 5 | 35.7 | 5 | 100.0 | 4 | -11.1 | 40.0 | -11.1 | -11.1 | -12.9 |  |  | too thin |
| score_70 | 33 | 15 | 45.5 | 13 | 86.7 | 11 | -13.0 | 38.5 | -11.2 | -6.2 | -8.2 | 100.0 | 0.1 | too thin |
| time_0945-1030 | 72 | 24 | 33.3 | 23 | 95.8 | 14 | -14.0 | 39.1 | -13.5 | -11.2 | -13.0 | 100.0 | 0.1 | too thin |
| screener_top5 | 34 | 13 | 38.2 | 11 | 84.6 | 11 | -17.6 | 36.4 | -14.9 | -9.1 | -11.1 | 100.0 | 0.0 | too thin |
| dot_compressing_hot | 31 | 8 | 25.8 | 8 | 100.0 | 6 | -18.0 | 37.5 | -18.0 | -12.3 | -14.6 |  |  | too thin |
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -25.7 | 0.0 | -25.7 | -25.7 | -26.9 |  |  | too thin |
| time_1300-1500 | 3 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | 15.0 | 100.0 | 15.0 | 15.0 | 14.1 |  |  | too thin |
| score_70 | 33 | 6 | 18.2 | 5 | 83.3 | 6 | 15.0 | 100.0 | 12.5 | 11.2 | 9.4 | 0.0 |  | too thin |
| screener_top5 | 34 | 5 | 14.7 | 4 | 80.0 | 5 | 15.0 | 100.0 | 12.0 | 10.4 | 8.8 | 0.0 |  | too thin |
| mom_run_2 | 20 | 4 | 20.0 | 2 | 50.0 | 4 | 15.0 | 100.0 | 7.5 | 9.3 | 7.6 | 50.0 |  | too thin |
| score_setup_70 | 32 | 7 | 21.9 | 6 | 85.7 | 7 | 7.5 | 83.3 | 6.4 | 5.3 | 3.6 | 0.0 |  | too thin |
| control_random_hiatr | 29 | 7 | 24.1 | 6 | 85.7 | 5 | 7.5 | 83.3 | 6.4 | 2.6 | 1.2 | 0.0 |  | too thin |
| dot_compressing_hot | 30 | 5 | 16.7 | 4 | 80.0 | 5 | 4.3 | 75.0 | 3.5 | 6.5 | 4.4 | 100.0 |  | too thin |
| mom_run_3plus | 14 | 5 | 35.7 | 4 | 80.0 | 4 | -3.4 | 75.0 | -2.7 | -8.5 | -10.5 | 0.0 |  | too thin |
| control_random | 21 | 5 | 23.8 | 5 | 100.0 | 5 | -2.9 | 60.0 | -2.9 | -2.9 | -5.2 |  |  | too thin |
| dot_fire_after_hot | 26 | 7 | 26.9 | 6 | 85.7 | 6 | -4.8 | 66.7 | -4.1 | -5.2 | -6.9 | 0.0 |  | too thin |
| mom_run_1 | 35 | 8 | 22.9 | 7 | 87.5 | 7 | -6.0 | 57.1 | -5.3 | -3.4 | -5.5 | 100.0 |  | too thin |
| score_85 | 33 | 7 | 21.2 | 5 | 71.4 | 6 | -8.7 | 60.0 | -6.2 | -11.4 | -12.9 | 0.0 |  | too thin |
| time_1130-1300 | 17 | 7 | 41.2 | 5 | 71.4 | 5 | -9.8 | 60.0 | -7.0 | -2.7 | -5.0 | 100.0 |  | too thin |
| time_1030-1130 | 20 | 7 | 35.0 | 6 | 85.7 | 7 | -11.8 | 50.0 | -10.1 | -8.0 | -10.2 | 100.0 |  | too thin |
| hot_fire_hiatr | 30 | 13 | 43.3 | 12 | 92.3 | 8 | -13.5 | 41.7 | -12.5 | -11.3 | -13.0 | 100.0 | 0.3 | too thin |
| time_0945-1030 | 71 | 17 | 23.9 | 15 | 88.2 | 9 | -14.2 | 40.0 | -12.5 | -11.4 | -13.3 | 0.0 | 0.4 | too thin |
| dot_compressing_black | 28 | 8 | 28.6 | 4 | 50.0 | 7 | -28.0 | 25.0 | -14.0 | -12.0 | -13.9 | 75.0 |  | too thin |
| score_92 | 20 | 6 | 30.0 | 5 | 83.3 | 6 | -26.1 | 20.0 | -21.8 | -19.3 | -21.2 | 100.0 |  | too thin |
| time_1300-1500 | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -27.2 | 0.0 | -27.2 | -27.2 | -29.1 |  |  | too thin |

