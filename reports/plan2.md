# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## Schwab real-time quotes (primary) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 65 | 15 | 23.1 | 14 | 93.3 | 8 | -6.7 | 50.0 | -6.3 | -5.3 | -7.3 | 100.0 | 0.5 | too thin |
| immediate | 176 | 40 | 22.7 | 36 | 90.0 | 11 | -4.4 | 55.6 | -4.0 | -3.6 | -5.3 | 75.0 | 0.6 | not positive |
| not_confirmed | 111 | 24 | 21.6 | 22 | 91.7 | 9 | -11.1 | 40.9 | -10.2 | -7.1 | -8.7 | 100.0 | 0.2 | too thin |

## Schwab real-time quotes (primary) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 63 | 13 | 20.6 | 12 | 92.3 | 6 | -3.3 | 58.3 | -3.1 | -1.9 | -3.5 | 100.0 |  | too thin |
| immediate | 174 | 31 | 17.8 | 24 | 77.4 | 10 | -5.0 | 58.3 | -3.9 | -3.2 | -5.0 | 71.4 | 0.9 | too thin |
| not_confirmed | 111 | 18 | 16.2 | 14 | 77.8 | 10 | -5.8 | 57.1 | -4.5 | -1.2 | -3.1 | 100.0 | 0.3 | too thin |

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 105 | 28 | 26.7 | 27 | 96.4 | 16 | -12.1 | 40.7 | -11.7 | -9.5 | -11.4 | 100.0 | 0.1 | too thin |
| immediate | 356 | 101 | 28.4 | 93 | 92.1 | 20 | -8.7 | 48.4 | -8.0 | -6.0 | -7.8 | 75.0 | 0.1 | not positive |
| not_confirmed | 251 | 72 | 28.7 | 68 | 94.4 | 18 | -13.1 | 41.2 | -12.4 | -11.1 | -12.9 | 75.0 | 0.0 | not positive |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 102 | 20 | 19.6 | 19 | 95.0 | 11 | -11.5 | 42.1 | -10.9 | -10.2 | -11.8 | 100.0 | 0.1 | too thin |
| immediate | 353 | 84 | 23.8 | 68 | 81.0 | 19 | -8.8 | 51.5 | -7.1 | -6.4 | -8.3 | 62.5 | 0.3 | not positive |
| not_confirmed | 251 | 64 | 25.5 | 56 | 87.5 | 19 | -11.6 | 46.4 | -10.1 | -9.0 | -10.9 | 87.5 | 0.0 | not positive |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 28 | 13 | 46.4 | 13 | 100.0 | 9 | 4.8 | 76.9 | 4.8 | 4.8 | 3.0 |  | 0.3 | too thin |
| time_1130-1300 | 20 | 5 | 25.0 | 5 | 100.0 | 5 | -3.0 | 60.0 | -3.0 | -3.0 | -4.7 |  |  | too thin |
| score_92 | 23 | 12 | 52.2 | 12 | 100.0 | 9 | -3.1 | 58.3 | -3.1 | 0.7 | -0.9 |  | 0.9 | too thin |
| score_85 | 40 | 15 | 37.5 | 13 | 86.7 | 10 | -6.1 | 53.8 | -5.3 | -0.3 | -2.2 | 100.0 | 0.3 | too thin |
| control_random | 31 | 4 | 12.9 | 4 | 100.0 | 4 | -5.7 | 50.0 | -5.7 | -5.7 | -7.3 |  |  | too thin |
| hot_fire_hiatr | 37 | 16 | 43.2 | 14 | 87.5 | 10 | -7.6 | 50.0 | -6.7 | -4.8 | -6.6 | 100.0 | 0.2 | too thin |
| dot_fire_after_hot | 34 | 11 | 32.4 | 10 | 90.9 | 8 | -7.8 | 50.0 | -7.1 | -5.7 | -7.3 | 100.0 | 0.1 | too thin |
| mom_run_1 | 46 | 14 | 30.4 | 14 | 100.0 | 10 | -7.2 | 50.0 | -7.2 | -4.0 | -6.1 |  | 1.0 | too thin |
| mom_run_2 | 25 | 9 | 36.0 | 8 | 88.9 | 8 | -8.7 | 50.0 | -7.8 | -6.1 | -8.1 | 100.0 | 0.3 | too thin |
| control_random_hiatr | 37 | 12 | 32.4 | 11 | 91.7 | 10 | -9.6 | 45.5 | -8.8 | -4.1 | -5.7 | 100.0 | 0.1 | too thin |
| score_70 | 41 | 16 | 39.0 | 14 | 87.5 | 12 | -11.0 | 42.9 | -9.6 | -4.9 | -6.8 | 100.0 | 0.2 | too thin |
| score_setup_70 | 39 | 14 | 35.9 | 12 | 85.7 | 11 | -11.3 | 41.7 | -9.7 | -4.3 | -6.1 | 100.0 | 0.1 | too thin |
| mom_run_3plus | 16 | 5 | 31.2 | 5 | 100.0 | 4 | -11.1 | 40.0 | -11.1 | -11.1 | -12.9 |  |  | too thin |
| time_0945-1030 | 97 | 27 | 27.8 | 26 | 96.3 | 17 | -12.3 | 42.3 | -11.9 | -9.8 | -11.6 | 100.0 | 0.2 | too thin |
| dot_compressing_black | 41 | 9 | 22.0 | 7 | 77.8 | 8 | -15.7 | 28.6 | -12.2 | -4.4 | -6.0 | 50.0 | 0.1 | too thin |
| screener_top5 | 40 | 13 | 32.5 | 11 | 84.6 | 11 | -17.6 | 36.4 | -14.9 | -9.1 | -11.1 | 100.0 | 0.0 | too thin |
| dot_fire_after_black | 7 | 3 | 42.9 | 2 | 66.7 | 2 | -26.7 | 0.0 | -17.8 | -26.9 | -28.7 | 0.0 |  | too thin |
| dot_compressing_hot | 37 | 8 | 21.6 | 8 | 100.0 | 6 | -18.0 | 37.5 | -18.0 | -12.3 | -14.6 |  |  | too thin |
| time_1300-1500 | 3 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| score_70 | 41 | 6 | 14.6 | 5 | 83.3 | 6 | 15.0 | 100.0 | 12.5 | 11.2 | 9.4 | 0.0 |  | too thin |
| screener_top5 | 40 | 5 | 12.5 | 4 | 80.0 | 5 | 15.0 | 100.0 | 12.0 | 10.4 | 8.8 | 0.0 |  | too thin |
| mom_run_2 | 25 | 4 | 16.0 | 2 | 50.0 | 4 | 15.0 | 100.0 | 7.5 | 9.3 | 7.6 | 50.0 |  | too thin |
| score_setup_70 | 39 | 7 | 17.9 | 6 | 85.7 | 7 | 7.5 | 83.3 | 6.4 | 5.3 | 3.6 | 0.0 |  | too thin |
| dot_compressing_hot | 36 | 5 | 13.9 | 4 | 80.0 | 5 | 4.3 | 75.0 | 3.5 | 6.5 | 4.4 | 100.0 |  | too thin |
| control_random_hiatr | 37 | 8 | 21.6 | 7 | 87.5 | 6 | 2.4 | 71.4 | 2.1 | -1.3 | -2.6 | 0.0 |  | too thin |
| dot_fire_after_black | 7 | 3 | 42.9 | 2 | 66.7 | 2 | -1.6 | 50.0 | -1.1 | -10.5 | -12.3 | 0.0 |  | too thin |
| mom_run_3plus | 16 | 5 | 31.2 | 4 | 80.0 | 4 | -3.4 | 75.0 | -2.7 | -8.5 | -10.5 | 0.0 |  | too thin |
| score_85 | 40 | 8 | 20.0 | 6 | 75.0 | 7 | -4.8 | 66.7 | -3.6 | -8.1 | -9.7 | 0.0 |  | too thin |
| mom_run_1 | 44 | 9 | 20.5 | 8 | 88.9 | 8 | -4.6 | 62.5 | -4.1 | -2.4 | -4.3 | 100.0 | 1.0 | too thin |
| dot_fire_after_hot | 34 | 7 | 20.6 | 6 | 85.7 | 6 | -4.8 | 66.7 | -4.1 | -5.2 | -6.9 | 0.0 |  | too thin |
| time_1130-1300 | 20 | 9 | 45.0 | 7 | 77.8 | 7 | -9.1 | 57.1 | -7.1 | -3.8 | -6.0 | 100.0 |  | too thin |
| control_random | 31 | 6 | 19.4 | 6 | 100.0 | 6 | -7.3 | 50.0 | -7.3 | -7.3 | -9.7 |  |  | too thin |
| time_1030-1130 | 28 | 9 | 32.1 | 8 | 88.9 | 9 | -10.4 | 50.0 | -9.3 | -7.6 | -9.6 | 100.0 | 0.4 | too thin |
| hot_fire_hiatr | 37 | 15 | 40.5 | 13 | 86.7 | 10 | -11.3 | 46.2 | -9.8 | -7.8 | -9.5 | 100.0 | 0.4 | too thin |
| time_0945-1030 | 96 | 20 | 20.8 | 18 | 90.0 | 11 | -11.8 | 44.4 | -10.6 | -9.6 | -11.4 | 0.0 | 0.4 | too thin |
| dot_compressing_black | 41 | 9 | 22.0 | 5 | 55.6 | 8 | -28.3 | 20.0 | -15.7 | -13.9 | -15.9 | 75.0 | 0.1 | too thin |
| score_92 | 23 | 6 | 26.1 | 5 | 83.3 | 6 | -26.1 | 20.0 | -21.8 | -19.3 | -21.2 | 100.0 |  | too thin |
| time_1300-1500 | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -27.2 | 0.0 | -27.2 | -27.2 | -29.1 |  |  | too thin |

