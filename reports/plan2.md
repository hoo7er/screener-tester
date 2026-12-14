# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## Schwab real-time quotes (primary) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 33 | 10 | 30.3 | 9 | 90.0 | 4 | -4.0 | 55.6 | -3.6 | -2.1 | -4.3 | 100.0 |  | too thin |
| immediate | 83 | 27 | 32.5 | 25 | 92.6 | 5 | -6.0 | 52.0 | -5.5 | -4.4 | -6.2 | 100.0 |  | too thin |
| not_confirmed | 50 | 17 | 34.0 | 16 | 94.1 | 5 | -15.3 | 31.2 | -14.4 | -10.9 | -12.4 | 100.0 |  | too thin |

## Schwab real-time quotes (primary) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 31 | 7 | 22.6 | 6 | 85.7 | 4 | 6.0 | 83.3 | 5.1 | 7.3 | 5.3 | 100.0 |  | too thin |
| immediate | 81 | 15 | 18.5 | 10 | 66.7 | 5 | -6.7 | 60.0 | -4.5 | -2.3 | -4.2 | 80.0 |  | too thin |
| not_confirmed | 50 | 8 | 16.0 | 7 | 87.5 | 5 | -14.0 | 42.9 | -12.3 | -10.4 | -12.3 | 100.0 |  | too thin |

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 73 | 23 | 31.5 | 22 | 95.7 | 12 | -12.2 | 40.9 | -11.7 | -9.1 | -10.9 | 100.0 | 0.2 | too thin |
| immediate | 259 | 88 | 34.0 | 82 | 93.2 | 14 | -9.7 | 46.3 | -9.1 | -6.6 | -8.5 | 83.3 | 0.0 | not positive |
| not_confirmed | 186 | 65 | 34.9 | 62 | 95.4 | 14 | -14.4 | 38.7 | -13.7 | -12.5 | -14.4 | 66.7 | 0.0 | not positive |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 70 | 14 | 20.0 | 13 | 92.9 | 9 | -11.0 | 46.2 | -10.2 | -9.1 | -11.0 | 100.0 | 0.1 | too thin |
| immediate | 256 | 67 | 26.2 | 53 | 79.1 | 14 | -9.4 | 50.9 | -7.4 | -6.4 | -8.3 | 64.3 | 0.2 | not positive |
| not_confirmed | 186 | 53 | 28.5 | 48 | 90.6 | 14 | -13.3 | 43.8 | -12.0 | -11.4 | -13.4 | 80.0 | 0.0 | not positive |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1130-1300 | 15 | 4 | 26.7 | 4 | 100.0 | 4 | 3.8 | 75.0 | 3.8 | 3.8 | 2.3 |  |  | too thin |
| time_1030-1130 | 20 | 10 | 50.0 | 10 | 100.0 | 7 | 1.7 | 70.0 | 1.7 | 1.7 | -0.0 |  |  | too thin |
| score_92 | 19 | 11 | 57.9 | 11 | 100.0 | 8 | -4.7 | 54.5 | -4.7 | -0.6 | -2.2 |  | 0.9 | too thin |
| control_random | 18 | 4 | 22.2 | 4 | 100.0 | 4 | -5.7 | 50.0 | -5.7 | -5.7 | -7.3 |  |  | too thin |
| score_85 | 31 | 14 | 45.2 | 12 | 85.7 | 9 | -7.9 | 50.0 | -6.7 | -1.4 | -3.2 | 100.0 | 0.2 | too thin |
| dot_fire_after_hot | 24 | 11 | 45.8 | 10 | 90.9 | 8 | -7.8 | 50.0 | -7.1 | -5.7 | -7.3 | 100.0 | 0.1 | too thin |
| hot_fire_hiatr | 29 | 15 | 51.7 | 14 | 93.3 | 9 | -7.6 | 50.0 | -7.1 | -6.1 | -7.8 | 100.0 | 0.2 | too thin |
| mom_run_2 | 18 | 9 | 50.0 | 8 | 88.9 | 8 | -8.7 | 50.0 | -7.8 | -6.1 | -8.1 | 100.0 | 0.3 | too thin |
| control_random_hiatr | 27 | 12 | 44.4 | 11 | 91.7 | 10 | -9.6 | 45.5 | -8.8 | -4.1 | -5.7 | 100.0 | 0.1 | too thin |
| mom_run_1 | 35 | 13 | 37.1 | 13 | 100.0 | 9 | -8.9 | 46.2 | -8.9 | -5.5 | -7.6 |  | 0.8 | too thin |
| score_setup_70 | 30 | 14 | 46.7 | 12 | 85.7 | 11 | -11.3 | 41.7 | -9.7 | -4.3 | -6.1 | 100.0 | 0.1 | too thin |
| dot_compressing_black | 28 | 8 | 28.6 | 6 | 75.0 | 7 | -13.4 | 33.3 | -10.0 | -1.2 | -2.8 | 50.0 |  | too thin |
| mom_run_3plus | 13 | 5 | 38.5 | 5 | 100.0 | 4 | -11.1 | 40.0 | -11.1 | -11.1 | -12.9 |  |  | too thin |
| score_70 | 31 | 15 | 48.4 | 13 | 86.7 | 11 | -13.0 | 38.5 | -11.2 | -6.2 | -8.2 | 100.0 | 0.1 | too thin |
| time_0945-1030 | 67 | 23 | 34.3 | 22 | 95.7 | 13 | -15.4 | 36.4 | -14.7 | -12.3 | -14.1 | 100.0 | 0.1 | too thin |
| screener_top5 | 31 | 13 | 41.9 | 11 | 84.6 | 11 | -17.6 | 36.4 | -14.9 | -9.1 | -11.1 | 100.0 | 0.0 | too thin |
| dot_compressing_hot | 29 | 8 | 27.6 | 8 | 100.0 | 6 | -18.0 | 37.5 | -18.0 | -12.3 | -14.6 |  |  | too thin |
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -25.7 | 0.0 | -25.7 | -25.7 | -26.9 |  |  | too thin |
| time_1300-1500 | 3 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | 15.0 | 100.0 | 15.0 | 15.0 | 14.1 |  |  | too thin |
| score_70 | 31 | 6 | 19.4 | 5 | 83.3 | 6 | 15.0 | 100.0 | 12.5 | 11.2 | 9.4 | 0.0 |  | too thin |
| screener_top5 | 31 | 5 | 16.1 | 4 | 80.0 | 5 | 15.0 | 100.0 | 12.0 | 10.4 | 8.8 | 0.0 |  | too thin |
| mom_run_2 | 18 | 4 | 22.2 | 2 | 50.0 | 4 | 15.0 | 100.0 | 7.5 | 9.3 | 7.6 | 50.0 |  | too thin |
| score_setup_70 | 30 | 7 | 23.3 | 6 | 85.7 | 7 | 7.5 | 83.3 | 6.4 | 5.3 | 3.6 | 0.0 |  | too thin |
| control_random_hiatr | 27 | 7 | 25.9 | 6 | 85.7 | 5 | 7.5 | 83.3 | 6.4 | 2.6 | 1.2 | 0.0 |  | too thin |
| dot_compressing_hot | 28 | 5 | 17.9 | 4 | 80.0 | 5 | 4.3 | 75.0 | 3.5 | 6.5 | 4.4 | 100.0 |  | too thin |
| mom_run_1 | 33 | 7 | 21.2 | 6 | 85.7 | 7 | 0.4 | 66.7 | 0.3 | 2.5 | 0.5 | 100.0 |  | too thin |
| mom_run_3plus | 13 | 5 | 38.5 | 4 | 80.0 | 4 | -3.4 | 75.0 | -2.7 | -8.5 | -10.5 | 0.0 |  | too thin |
| dot_fire_after_hot | 24 | 7 | 29.2 | 6 | 85.7 | 6 | -4.8 | 66.7 | -4.1 | -5.2 | -6.9 | 0.0 |  | too thin |
| score_85 | 31 | 7 | 22.6 | 5 | 71.4 | 6 | -8.7 | 60.0 | -6.2 | -11.4 | -12.9 | 0.0 |  | too thin |
| time_1130-1300 | 15 | 7 | 46.7 | 5 | 71.4 | 5 | -9.8 | 60.0 | -7.0 | -2.7 | -5.0 | 100.0 |  | too thin |
| control_random | 18 | 4 | 22.2 | 4 | 100.0 | 4 | -7.3 | 50.0 | -7.3 | -7.3 | -9.6 |  |  | too thin |
| time_1030-1130 | 20 | 7 | 35.0 | 6 | 85.7 | 7 | -11.8 | 50.0 | -10.1 | -8.0 | -10.2 | 100.0 |  | too thin |
| hot_fire_hiatr | 29 | 13 | 44.8 | 12 | 92.3 | 8 | -13.5 | 41.7 | -12.5 | -11.3 | -13.0 | 100.0 | 0.3 | too thin |
| dot_compressing_black | 28 | 8 | 28.6 | 4 | 50.0 | 7 | -28.0 | 25.0 | -14.0 | -12.0 | -13.9 | 75.0 |  | too thin |
| time_0945-1030 | 66 | 16 | 24.2 | 14 | 87.5 | 8 | -16.3 | 35.7 | -14.3 | -13.0 | -14.9 | 0.0 | 0.2 | too thin |
| score_92 | 19 | 6 | 31.6 | 5 | 83.3 | 6 | -26.1 | 20.0 | -21.8 | -19.3 | -21.2 | 100.0 |  | too thin |
| time_1300-1500 | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -27.2 | 0.0 | -27.2 | -27.2 | -29.1 |  |  | too thin |

