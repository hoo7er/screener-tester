# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## Schwab real-time quotes (primary) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 48 | 13 | 27.1 | 12 | 92.3 | 7 | -3.0 | 58.3 | -2.8 | -1.6 | -3.8 | 100.0 |  | too thin |
| immediate | 123 | 33 | 26.8 | 31 | 93.9 | 8 | -4.7 | 54.8 | -4.5 | -3.6 | -5.4 | 100.0 | 0.7 | not positive |
| not_confirmed | 75 | 20 | 26.7 | 19 | 95.0 | 6 | -12.9 | 36.8 | -12.2 | -9.3 | -10.9 | 100.0 |  | too thin |

## Schwab real-time quotes (primary) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 46 | 7 | 15.2 | 6 | 85.7 | 4 | 6.0 | 83.3 | 5.1 | 7.3 | 5.3 | 100.0 |  | too thin |
| immediate | 121 | 18 | 14.9 | 13 | 72.2 | 7 | -5.2 | 61.5 | -3.7 | -1.9 | -3.9 | 80.0 |  | too thin |
| not_confirmed | 75 | 11 | 14.7 | 9 | 81.8 | 7 | -12.5 | 44.4 | -10.2 | -7.5 | -9.6 | 100.0 |  | too thin |

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 88 | 26 | 29.5 | 25 | 96.2 | 15 | -10.8 | 44.0 | -10.3 | -8.0 | -9.9 | 100.0 | 0.2 | too thin |
| immediate | 299 | 94 | 31.4 | 88 | 93.6 | 17 | -9.0 | 47.7 | -8.5 | -6.2 | -8.0 | 83.3 | 0.1 | not positive |
| not_confirmed | 211 | 68 | 32.2 | 65 | 95.6 | 15 | -13.7 | 40.0 | -13.1 | -12.0 | -13.8 | 66.7 | 0.0 | not positive |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 85 | 14 | 16.5 | 13 | 92.9 | 9 | -11.0 | 46.2 | -10.2 | -9.1 | -11.0 | 100.0 | 0.1 | too thin |
| immediate | 296 | 71 | 24.0 | 57 | 80.3 | 16 | -9.5 | 50.9 | -7.6 | -6.7 | -8.6 | 64.3 | 0.2 | not positive |
| not_confirmed | 211 | 57 | 27.0 | 51 | 89.5 | 16 | -13.4 | 43.1 | -11.9 | -11.1 | -13.1 | 83.3 | 0.0 | not positive |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 22 | 12 | 54.5 | 12 | 100.0 | 8 | 4.0 | 75.0 | 4.0 | 4.0 | 2.1 |  | 0.5 | too thin |
| time_1130-1300 | 19 | 5 | 26.3 | 5 | 100.0 | 5 | -3.0 | 60.0 | -3.0 | -3.0 | -4.7 |  |  | too thin |
| score_92 | 21 | 12 | 57.1 | 12 | 100.0 | 9 | -3.1 | 58.3 | -3.1 | 0.7 | -0.9 |  | 0.9 | too thin |
| score_85 | 34 | 15 | 44.1 | 13 | 86.7 | 10 | -6.1 | 53.8 | -5.3 | -0.3 | -2.2 | 100.0 | 0.3 | too thin |
| control_random | 25 | 4 | 16.0 | 4 | 100.0 | 4 | -5.7 | 50.0 | -5.7 | -5.7 | -7.3 |  |  | too thin |
| dot_fire_after_hot | 28 | 11 | 39.3 | 10 | 90.9 | 8 | -7.8 | 50.0 | -7.1 | -5.7 | -7.3 | 100.0 | 0.1 | too thin |
| hot_fire_hiatr | 33 | 15 | 45.5 | 14 | 93.3 | 9 | -7.6 | 50.0 | -7.1 | -6.1 | -7.8 | 100.0 | 0.2 | too thin |
| mom_run_1 | 39 | 14 | 35.9 | 14 | 100.0 | 10 | -7.2 | 50.0 | -7.2 | -4.0 | -6.1 |  | 1.0 | too thin |
| mom_run_2 | 23 | 9 | 39.1 | 8 | 88.9 | 8 | -8.7 | 50.0 | -7.8 | -6.1 | -8.1 | 100.0 | 0.3 | too thin |
| control_random_hiatr | 32 | 12 | 37.5 | 11 | 91.7 | 10 | -9.6 | 45.5 | -8.8 | -4.1 | -5.7 | 100.0 | 0.1 | too thin |
| score_setup_70 | 34 | 14 | 41.2 | 12 | 85.7 | 11 | -11.3 | 41.7 | -9.7 | -4.3 | -6.1 | 100.0 | 0.1 | too thin |
| dot_compressing_black | 30 | 8 | 26.7 | 6 | 75.0 | 7 | -13.4 | 33.3 | -10.0 | -1.2 | -2.8 | 50.0 |  | too thin |
| mom_run_3plus | 15 | 5 | 33.3 | 5 | 100.0 | 4 | -11.1 | 40.0 | -11.1 | -11.1 | -12.9 |  |  | too thin |
| score_70 | 35 | 15 | 42.9 | 13 | 86.7 | 11 | -13.0 | 38.5 | -11.2 | -6.2 | -8.2 | 100.0 | 0.1 | too thin |
| time_0945-1030 | 82 | 26 | 31.7 | 25 | 96.2 | 16 | -13.4 | 40.0 | -12.9 | -10.8 | -12.6 | 100.0 | 0.1 | too thin |
| screener_top5 | 36 | 13 | 36.1 | 11 | 84.6 | 11 | -17.6 | 36.4 | -14.9 | -9.1 | -11.1 | 100.0 | 0.0 | too thin |
| dot_compressing_hot | 32 | 8 | 25.0 | 8 | 100.0 | 6 | -18.0 | 37.5 | -18.0 | -12.3 | -14.6 |  |  | too thin |
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -25.7 | 0.0 | -25.7 | -25.7 | -26.9 |  |  | too thin |
| time_1300-1500 | 3 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | 15.0 | 100.0 | 15.0 | 15.0 | 14.1 |  |  | too thin |
| score_70 | 35 | 6 | 17.1 | 5 | 83.3 | 6 | 15.0 | 100.0 | 12.5 | 11.2 | 9.4 | 0.0 |  | too thin |
| screener_top5 | 36 | 5 | 13.9 | 4 | 80.0 | 5 | 15.0 | 100.0 | 12.0 | 10.4 | 8.8 | 0.0 |  | too thin |
| mom_run_2 | 23 | 4 | 17.4 | 2 | 50.0 | 4 | 15.0 | 100.0 | 7.5 | 9.3 | 7.6 | 50.0 |  | too thin |
| score_setup_70 | 34 | 7 | 20.6 | 6 | 85.7 | 7 | 7.5 | 83.3 | 6.4 | 5.3 | 3.6 | 0.0 |  | too thin |
| control_random_hiatr | 32 | 7 | 21.9 | 6 | 85.7 | 5 | 7.5 | 83.3 | 6.4 | 2.6 | 1.2 | 0.0 |  | too thin |
| dot_compressing_hot | 31 | 5 | 16.1 | 4 | 80.0 | 5 | 4.3 | 75.0 | 3.5 | 6.5 | 4.4 | 100.0 |  | too thin |
| mom_run_3plus | 15 | 5 | 33.3 | 4 | 80.0 | 4 | -3.4 | 75.0 | -2.7 | -8.5 | -10.5 | 0.0 |  | too thin |
| control_random | 25 | 5 | 20.0 | 5 | 100.0 | 5 | -2.9 | 60.0 | -2.9 | -2.9 | -5.2 |  |  | too thin |
| dot_fire_after_hot | 28 | 7 | 25.0 | 6 | 85.7 | 6 | -4.8 | 66.7 | -4.1 | -5.2 | -6.9 | 0.0 |  | too thin |
| mom_run_1 | 37 | 8 | 21.6 | 7 | 87.5 | 7 | -6.0 | 57.1 | -5.3 | -3.4 | -5.5 | 100.0 |  | too thin |
| score_85 | 34 | 7 | 20.6 | 5 | 71.4 | 6 | -8.7 | 60.0 | -6.2 | -11.4 | -12.9 | 0.0 |  | too thin |
| time_1130-1300 | 19 | 8 | 42.1 | 6 | 75.0 | 6 | -13.1 | 50.0 | -9.9 | -6.1 | -8.4 | 100.0 |  | too thin |
| time_1030-1130 | 22 | 7 | 31.8 | 6 | 85.7 | 7 | -11.8 | 50.0 | -10.1 | -8.0 | -10.2 | 100.0 |  | too thin |
| hot_fire_hiatr | 33 | 13 | 39.4 | 12 | 92.3 | 8 | -13.5 | 41.7 | -12.5 | -11.3 | -13.0 | 100.0 | 0.3 | too thin |
| time_0945-1030 | 81 | 17 | 21.0 | 15 | 88.2 | 9 | -14.2 | 40.0 | -12.5 | -11.4 | -13.3 | 0.0 | 0.4 | too thin |
| dot_compressing_black | 30 | 8 | 26.7 | 4 | 50.0 | 7 | -28.0 | 25.0 | -14.0 | -12.0 | -13.9 | 75.0 |  | too thin |
| score_92 | 21 | 6 | 28.6 | 5 | 83.3 | 6 | -26.1 | 20.0 | -21.8 | -19.3 | -21.2 | 100.0 |  | too thin |
| time_1300-1500 | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -27.2 | 0.0 | -27.2 | -27.2 | -29.1 |  |  | too thin |

