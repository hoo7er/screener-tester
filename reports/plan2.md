# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## Schwab real-time quotes (primary) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 32 | 10 | 31.2 | 9 | 90.0 | 4 | -4.0 | 55.6 | -3.6 | -2.1 | -4.3 | 100.0 |  | too thin |
| immediate | 81 | 26 | 32.1 | 24 | 92.3 | 4 | -6.9 | 50.0 | -6.3 | -5.2 | -7.0 | 100.0 |  | too thin |
| not_confirmed | 49 | 16 | 32.7 | 16 | 100.0 | 4 | -15.3 | 31.2 | -15.3 | -12.5 | -14.1 |  |  | too thin |

## Schwab real-time quotes (primary) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 30 | 6 | 20.0 | 6 | 100.0 | 3 | 6.0 | 83.3 | 6.0 | 6.0 | 4.1 |  |  | too thin |
| immediate | 79 | 13 | 16.5 | 10 | 76.9 | 4 | -6.7 | 60.0 | -5.2 | -4.9 | -6.8 | 66.7 |  | too thin |
| not_confirmed | 49 | 7 | 14.3 | 7 | 100.0 | 4 | -14.0 | 42.9 | -14.0 | -14.0 | -15.8 |  |  | too thin |

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 68 | 21 | 30.9 | 20 | 95.2 | 11 | -10.4 | 45.0 | -9.9 | -7.1 | -9.0 | 100.0 | 0.3 | too thin |
| immediate | 242 | 79 | 32.6 | 73 | 92.4 | 13 | -8.0 | 50.7 | -7.4 | -5.7 | -7.6 | 83.3 | 0.0 | not positive |
| not_confirmed | 174 | 58 | 33.3 | 56 | 96.6 | 13 | -12.8 | 42.9 | -12.4 | -11.3 | -13.2 | 50.0 | 0.0 | not positive |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 66 | 12 | 18.2 | 12 | 100.0 | 8 | -9.5 | 50.0 | -9.5 | -9.5 | -11.3 |  | 0.2 | too thin |
| immediate | 240 | 62 | 25.8 | 50 | 80.6 | 13 | -8.2 | 54.0 | -6.6 | -6.0 | -7.9 | 58.3 | 0.3 | not positive |
| not_confirmed | 174 | 50 | 28.7 | 46 | 92.0 | 13 | -12.3 | 45.7 | -11.3 | -11.0 | -12.9 | 75.0 | 0.1 | not positive |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 19 | 9 | 47.4 | 9 | 100.0 | 6 | 5.2 | 77.8 | 5.2 | 5.2 | 3.3 |  |  | too thin |
| control_random | 15 | 3 | 20.0 | 3 | 100.0 | 3 | 1.4 | 66.7 | 1.4 | 1.4 | -0.5 |  |  | too thin |
| time_1130-1300 | 13 | 3 | 23.1 | 3 | 100.0 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -1.6 |  |  | too thin |
| score_92 | 18 | 10 | 55.6 | 10 | 100.0 | 7 | -2.2 | 60.0 | -2.2 | 2.3 | 0.6 |  |  | too thin |
| mom_run_1 | 31 | 10 | 32.3 | 10 | 100.0 | 8 | -2.7 | 60.0 | -2.7 | 1.8 | -0.3 |  | 0.8 | too thin |
| dot_fire_after_hot | 23 | 10 | 43.5 | 9 | 90.0 | 7 | -5.3 | 55.6 | -4.8 | -3.3 | -4.8 | 100.0 |  | too thin |
| score_85 | 30 | 13 | 43.3 | 11 | 84.6 | 8 | -5.8 | 54.5 | -4.9 | 0.8 | -1.0 | 100.0 | 0.4 | too thin |
| mom_run_2 | 17 | 8 | 47.1 | 7 | 87.5 | 7 | -5.7 | 57.1 | -5.0 | -3.1 | -5.0 | 100.0 |  | too thin |
| hot_fire_hiatr | 27 | 14 | 51.9 | 13 | 92.9 | 8 | -6.0 | 53.8 | -5.5 | -4.5 | -6.2 | 100.0 | 0.3 | too thin |
| control_random_hiatr | 23 | 11 | 47.8 | 10 | 90.9 | 9 | -8.0 | 50.0 | -7.2 | -5.9 | -7.5 | 100.0 | 0.2 | too thin |
| dot_compressing_black | 27 | 7 | 25.9 | 5 | 71.4 | 6 | -10.8 | 40.0 | -7.7 | -3.5 | -5.2 | 50.0 |  | too thin |
| score_setup_70 | 29 | 13 | 44.8 | 11 | 84.6 | 10 | -9.6 | 45.5 | -8.1 | -2.3 | -4.1 | 100.0 | 0.2 | too thin |
| score_70 | 30 | 14 | 46.7 | 12 | 85.7 | 10 | -11.6 | 41.7 | -9.9 | -4.5 | -6.5 | 100.0 | 0.2 | too thin |
| mom_run_3plus | 13 | 5 | 38.5 | 5 | 100.0 | 4 | -11.1 | 40.0 | -11.1 | -11.1 | -12.9 |  |  | too thin |
| screener_top5 | 30 | 12 | 40.0 | 10 | 83.3 | 10 | -16.3 | 40.0 | -13.6 | -7.3 | -9.3 | 100.0 | 0.1 | too thin |
| time_0945-1030 | 63 | 22 | 34.9 | 21 | 95.5 | 12 | -14.9 | 38.1 | -14.2 | -13.5 | -15.4 | 100.0 | 0.1 | too thin |
| dot_compressing_hot | 28 | 7 | 25.0 | 7 | 100.0 | 5 | -16.0 | 42.9 | -16.0 | -9.6 | -11.9 |  |  | too thin |
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -25.7 | 0.0 | -25.7 | -25.7 | -26.9 |  |  | too thin |
| time_1300-1500 | 3 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | 15.0 | 100.0 | 15.0 | 15.0 | 14.1 |  |  | too thin |
| score_70 | 30 | 6 | 20.0 | 5 | 83.3 | 6 | 15.0 | 100.0 | 12.5 | 11.2 | 9.4 | 0.0 |  | too thin |
| screener_top5 | 30 | 5 | 16.7 | 4 | 80.0 | 5 | 15.0 | 100.0 | 12.0 | 10.4 | 8.8 | 0.0 |  | too thin |
| dot_compressing_hot | 27 | 4 | 14.8 | 3 | 75.0 | 4 | 15.0 | 100.0 | 11.2 | 15.0 | 12.9 | 100.0 |  | too thin |
| mom_run_2 | 17 | 4 | 23.5 | 2 | 50.0 | 4 | 15.0 | 100.0 | 7.5 | 9.3 | 7.6 | 50.0 |  | too thin |
| score_setup_70 | 29 | 7 | 24.1 | 6 | 85.7 | 7 | 7.5 | 83.3 | 6.4 | 5.3 | 3.6 | 0.0 |  | too thin |
| control_random_hiatr | 23 | 7 | 30.4 | 6 | 85.7 | 5 | 7.5 | 83.3 | 6.4 | 2.6 | 1.2 | 0.0 |  | too thin |
| mom_run_1 | 29 | 6 | 20.7 | 5 | 83.3 | 6 | 6.0 | 80.0 | 5.0 | 7.5 | 5.5 | 100.0 |  | too thin |
| control_random | 15 | 3 | 20.0 | 3 | 100.0 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -2.1 |  |  | too thin |
| mom_run_3plus | 13 | 5 | 38.5 | 4 | 80.0 | 4 | -3.4 | 75.0 | -2.7 | -8.5 | -10.5 | 0.0 |  | too thin |
| dot_fire_after_hot | 23 | 7 | 30.4 | 6 | 85.7 | 6 | -4.8 | 66.7 | -4.1 | -5.2 | -6.9 | 0.0 |  | too thin |
| score_85 | 30 | 7 | 23.3 | 5 | 71.4 | 6 | -8.7 | 60.0 | -6.2 | -11.4 | -12.9 | 0.0 |  | too thin |
| time_1030-1130 | 19 | 6 | 31.6 | 5 | 83.3 | 6 | -8.3 | 60.0 | -6.9 | -4.4 | -6.6 | 100.0 |  | too thin |
| time_1130-1300 | 13 | 5 | 38.5 | 5 | 100.0 | 4 | -9.8 | 60.0 | -9.8 | -9.8 | -12.0 |  |  | too thin |
| hot_fire_hiatr | 27 | 12 | 44.4 | 11 | 91.7 | 7 | -12.1 | 45.5 | -11.1 | -9.8 | -11.5 | 100.0 |  | too thin |
| dot_compressing_black | 27 | 8 | 29.6 | 4 | 50.0 | 7 | -28.0 | 25.0 | -14.0 | -12.0 | -13.9 | 75.0 |  | too thin |
| time_0945-1030 | 63 | 16 | 25.4 | 14 | 87.5 | 8 | -16.3 | 35.7 | -14.3 | -13.0 | -14.9 | 0.0 | 0.2 | too thin |
| score_92 | 18 | 5 | 27.8 | 4 | 80.0 | 5 | -25.4 | 25.0 | -20.3 | -17.3 | -19.1 | 100.0 |  | too thin |
| time_1300-1500 | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -27.2 | 0.0 | -27.2 | -27.2 | -29.1 |  |  | too thin |

