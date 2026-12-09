# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## Schwab real-time quotes (primary) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 26 | 9 | 34.6 | 8 | 88.9 | 3 | -6.4 | 50.0 | -5.7 | -4.0 | -6.3 | 100.0 |  | too thin |
| immediate | 63 | 22 | 34.9 | 20 | 90.9 | 3 | -6.9 | 50.0 | -6.3 | -4.9 | -6.8 | 100.0 |  | too thin |
| not_confirmed | 37 | 13 | 35.1 | 13 | 100.0 | 3 | -12.1 | 38.5 | -12.1 | -12.1 | -13.7 |  |  | too thin |

## Schwab real-time quotes (primary) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 24 | 5 | 20.8 | 5 | 100.0 | 3 | 4.2 | 80.0 | 4.2 | 4.2 | 2.4 |  |  | too thin |
| immediate | 61 | 10 | 16.4 | 9 | 90.0 | 3 | -9.1 | 55.6 | -8.2 | -6.7 | -8.6 | 100.0 |  | too thin |
| not_confirmed | 37 | 5 | 13.5 | 5 | 100.0 | 2 | -16.8 | 40.0 | -16.8 | -16.8 | -18.7 |  |  | too thin |

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 62 | 20 | 32.3 | 19 | 95.0 | 10 | -11.8 | 42.1 | -11.2 | -8.2 | -10.1 | 100.0 | 0.2 | too thin |
| immediate | 224 | 75 | 33.5 | 69 | 92.0 | 12 | -8.1 | 50.7 | -7.5 | -5.7 | -7.6 | 83.3 | 0.0 | not positive |
| not_confirmed | 162 | 55 | 34.0 | 53 | 96.4 | 12 | -11.9 | 45.3 | -11.5 | -11.1 | -13.1 | 50.0 | 0.0 | not positive |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 60 | 11 | 18.3 | 11 | 100.0 | 8 | -11.7 | 45.5 | -11.7 | -11.7 | -13.5 |  | 0.1 | too thin |
| immediate | 222 | 59 | 26.6 | 49 | 83.1 | 12 | -8.7 | 53.1 | -7.2 | -6.4 | -8.2 | 60.0 | 0.2 | not positive |
| not_confirmed | 162 | 48 | 29.6 | 44 | 91.7 | 11 | -12.5 | 45.5 | -11.5 | -11.2 | -13.1 | 75.0 | 0.0 | not positive |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 17 | 8 | 47.1 | 8 | 100.0 | 5 | 4.0 | 75.0 | 4.0 | 4.0 | 1.9 |  |  | too thin |
| control_random | 13 | 3 | 23.1 | 3 | 100.0 | 3 | 1.4 | 66.7 | 1.4 | 1.4 | -0.5 |  |  | too thin |
| time_1130-1300 | 13 | 3 | 23.1 | 3 | 100.0 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -1.6 |  |  | too thin |
| mom_run_1 | 27 | 10 | 37.0 | 10 | 100.0 | 8 | -2.7 | 60.0 | -2.7 | 1.8 | -0.3 |  | 0.8 | too thin |
| score_92 | 17 | 9 | 52.9 | 9 | 100.0 | 6 | -4.1 | 55.6 | -4.1 | 0.9 | -0.9 |  |  | too thin |
| dot_fire_after_hot | 21 | 10 | 47.6 | 9 | 90.0 | 7 | -5.3 | 55.6 | -4.8 | -3.3 | -4.8 | 100.0 |  | too thin |
| score_85 | 29 | 13 | 44.8 | 11 | 84.6 | 8 | -5.8 | 54.5 | -4.9 | 0.8 | -1.0 | 100.0 | 0.4 | too thin |
| mom_run_2 | 16 | 8 | 50.0 | 7 | 87.5 | 7 | -5.7 | 57.1 | -5.0 | -3.1 | -5.0 | 100.0 |  | too thin |
| control_random_hiatr | 21 | 10 | 47.6 | 9 | 90.0 | 8 | -6.0 | 55.6 | -5.4 | -3.9 | -5.5 | 100.0 | 0.3 | too thin |
| hot_fire_hiatr | 27 | 14 | 51.9 | 13 | 92.9 | 8 | -6.0 | 53.8 | -5.5 | -4.5 | -6.2 | 100.0 | 0.3 | too thin |
| dot_compressing_black | 26 | 7 | 26.9 | 5 | 71.4 | 6 | -10.8 | 40.0 | -7.7 | -3.5 | -5.2 | 50.0 |  | too thin |
| score_setup_70 | 28 | 13 | 46.4 | 11 | 84.6 | 10 | -9.6 | 45.5 | -8.1 | -2.3 | -4.1 | 100.0 | 0.2 | too thin |
| score_70 | 29 | 14 | 48.3 | 12 | 85.7 | 10 | -11.6 | 41.7 | -9.9 | -4.5 | -6.5 | 100.0 | 0.2 | too thin |
| mom_run_3plus | 13 | 5 | 38.5 | 5 | 100.0 | 4 | -11.1 | 40.0 | -11.1 | -11.1 | -12.9 |  |  | too thin |
| screener_top5 | 29 | 12 | 41.4 | 10 | 83.3 | 10 | -16.3 | 40.0 | -13.6 | -7.3 | -9.3 | 100.0 | 0.1 | too thin |
| time_0945-1030 | 58 | 20 | 34.5 | 19 | 95.0 | 11 | -15.7 | 36.8 | -14.9 | -14.1 | -16.1 | 100.0 | 0.2 | too thin |
| dot_compressing_hot | 28 | 7 | 25.0 | 7 | 100.0 | 5 | -16.0 | 42.9 | -16.0 | -9.6 | -11.9 |  |  | too thin |
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -25.7 | 0.0 | -25.7 | -25.7 | -26.9 |  |  | too thin |
| time_1300-1500 | 3 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | 15.0 | 100.0 | 15.0 | 15.0 | 14.1 |  |  | too thin |
| score_70 | 29 | 6 | 20.7 | 5 | 83.3 | 6 | 15.0 | 100.0 | 12.5 | 11.2 | 9.4 | 0.0 |  | too thin |
| screener_top5 | 29 | 5 | 17.2 | 4 | 80.0 | 5 | 15.0 | 100.0 | 12.0 | 10.4 | 8.8 | 0.0 |  | too thin |
| dot_compressing_hot | 27 | 4 | 14.8 | 3 | 75.0 | 4 | 15.0 | 100.0 | 11.2 | 15.0 | 12.9 | 100.0 |  | too thin |
| mom_run_2 | 16 | 3 | 18.8 | 2 | 66.7 | 3 | 15.0 | 100.0 | 10.0 | 7.4 | 5.9 | 0.0 |  | too thin |
| control_random_hiatr | 21 | 6 | 28.6 | 6 | 100.0 | 4 | 7.5 | 83.3 | 7.5 | 7.5 | 6.1 |  |  | too thin |
| score_setup_70 | 28 | 7 | 25.0 | 6 | 85.7 | 7 | 7.5 | 83.3 | 6.4 | 5.3 | 3.6 | 0.0 |  | too thin |
| mom_run_1 | 25 | 6 | 24.0 | 5 | 83.3 | 6 | 6.0 | 80.0 | 5.0 | 7.5 | 5.5 | 100.0 |  | too thin |
| control_random | 13 | 3 | 23.1 | 3 | 100.0 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -2.1 |  |  | too thin |
| mom_run_3plus | 13 | 5 | 38.5 | 4 | 80.0 | 4 | -3.4 | 75.0 | -2.7 | -8.5 | -10.5 | 0.0 |  | too thin |
| dot_fire_after_hot | 21 | 7 | 33.3 | 6 | 85.7 | 6 | -4.8 | 66.7 | -4.1 | -5.2 | -6.9 | 0.0 |  | too thin |
| score_85 | 29 | 7 | 24.1 | 5 | 71.4 | 6 | -8.7 | 60.0 | -6.2 | -11.4 | -12.9 | 0.0 |  | too thin |
| time_1130-1300 | 13 | 5 | 38.5 | 5 | 100.0 | 4 | -9.8 | 60.0 | -9.8 | -9.8 | -12.0 |  |  | too thin |
| hot_fire_hiatr | 27 | 12 | 44.4 | 11 | 91.7 | 7 | -12.1 | 45.5 | -11.1 | -9.8 | -11.5 | 100.0 |  | too thin |
| time_1030-1130 | 17 | 5 | 29.4 | 4 | 80.0 | 5 | -14.2 | 50.0 | -11.3 | -8.3 | -10.6 | 100.0 |  | too thin |
| dot_compressing_black | 26 | 8 | 30.8 | 4 | 50.0 | 7 | -28.0 | 25.0 | -14.0 | -12.0 | -13.9 | 75.0 |  | too thin |
| time_0945-1030 | 58 | 16 | 27.6 | 14 | 87.5 | 8 | -16.3 | 35.7 | -14.3 | -13.0 | -14.9 | 0.0 | 0.2 | too thin |
| time_1300-1500 | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -27.2 | 0.0 | -27.2 | -27.2 | -29.1 |  |  | too thin |
| score_92 | 17 | 4 | 23.5 | 3 | 75.0 | 4 | -38.9 | 0.0 | -29.2 | -25.4 | -27.2 | 100.0 |  | too thin |

