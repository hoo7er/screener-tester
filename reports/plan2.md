# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## Schwab real-time quotes (primary) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 52 | 13 | 25.0 | 12 | 92.3 | 7 | -3.0 | 58.3 | -2.8 | -1.6 | -3.8 | 100.0 |  | too thin |
| immediate | 137 | 34 | 24.8 | 32 | 94.1 | 9 | -4.1 | 56.2 | -3.9 | -3.0 | -4.8 | 100.0 | 0.5 | not positive |
| not_confirmed | 85 | 20 | 23.5 | 19 | 95.0 | 6 | -12.9 | 36.8 | -12.2 | -9.3 | -10.9 | 100.0 |  | too thin |

## Schwab real-time quotes (primary) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 50 | 7 | 14.0 | 6 | 85.7 | 4 | 6.0 | 83.3 | 5.1 | 7.3 | 5.3 | 100.0 |  | too thin |
| immediate | 135 | 19 | 14.1 | 14 | 73.7 | 8 | -3.7 | 64.3 | -2.7 | -1.0 | -3.1 | 80.0 | 0.9 | too thin |
| not_confirmed | 85 | 12 | 14.1 | 10 | 83.3 | 8 | -9.8 | 50.0 | -8.1 | -5.6 | -7.7 | 100.0 | 0.3 | too thin |

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 92 | 26 | 28.3 | 25 | 96.2 | 15 | -10.8 | 44.0 | -10.3 | -8.0 | -9.9 | 100.0 | 0.2 | too thin |
| immediate | 317 | 95 | 30.0 | 89 | 93.7 | 18 | -8.8 | 48.3 | -8.2 | -6.0 | -7.8 | 83.3 | 0.1 | not positive |
| not_confirmed | 225 | 68 | 30.2 | 65 | 95.6 | 15 | -13.7 | 40.0 | -13.1 | -12.0 | -13.8 | 66.7 | 0.0 | not positive |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 89 | 14 | 15.7 | 13 | 92.9 | 9 | -11.0 | 46.2 | -10.2 | -9.1 | -11.0 | 100.0 | 0.1 | too thin |
| immediate | 314 | 72 | 22.9 | 58 | 80.6 | 17 | -9.1 | 51.7 | -7.3 | -6.4 | -8.3 | 64.3 | 0.3 | not positive |
| not_confirmed | 225 | 58 | 25.8 | 52 | 89.7 | 17 | -12.8 | 44.2 | -11.5 | -10.7 | -12.7 | 83.3 | 0.0 | not positive |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 23 | 12 | 52.2 | 12 | 100.0 | 8 | 4.0 | 75.0 | 4.0 | 4.0 | 2.1 |  | 0.5 | too thin |
| time_1130-1300 | 19 | 5 | 26.3 | 5 | 100.0 | 5 | -3.0 | 60.0 | -3.0 | -3.0 | -4.7 |  |  | too thin |
| score_92 | 22 | 12 | 54.5 | 12 | 100.0 | 9 | -3.1 | 58.3 | -3.1 | 0.7 | -0.9 |  | 0.9 | too thin |
| score_85 | 38 | 15 | 39.5 | 13 | 86.7 | 10 | -6.1 | 53.8 | -5.3 | -0.3 | -2.2 | 100.0 | 0.3 | too thin |
| control_random | 28 | 4 | 14.3 | 4 | 100.0 | 4 | -5.7 | 50.0 | -5.7 | -5.7 | -7.3 |  |  | too thin |
| dot_fire_after_hot | 29 | 11 | 37.9 | 10 | 90.9 | 8 | -7.8 | 50.0 | -7.1 | -5.7 | -7.3 | 100.0 | 0.1 | too thin |
| hot_fire_hiatr | 34 | 15 | 44.1 | 14 | 93.3 | 9 | -7.6 | 50.0 | -7.1 | -6.1 | -7.8 | 100.0 | 0.2 | too thin |
| mom_run_1 | 43 | 14 | 32.6 | 14 | 100.0 | 10 | -7.2 | 50.0 | -7.2 | -4.0 | -6.1 |  | 1.0 | too thin |
| mom_run_2 | 23 | 9 | 39.1 | 8 | 88.9 | 8 | -8.7 | 50.0 | -7.8 | -6.1 | -8.1 | 100.0 | 0.3 | too thin |
| control_random_hiatr | 33 | 12 | 36.4 | 11 | 91.7 | 10 | -9.6 | 45.5 | -8.8 | -4.1 | -5.7 | 100.0 | 0.1 | too thin |
| score_70 | 40 | 16 | 40.0 | 14 | 87.5 | 12 | -11.0 | 42.9 | -9.6 | -4.9 | -6.8 | 100.0 | 0.2 | too thin |
| score_setup_70 | 38 | 14 | 36.8 | 12 | 85.7 | 11 | -11.3 | 41.7 | -9.7 | -4.3 | -6.1 | 100.0 | 0.1 | too thin |
| dot_compressing_black | 32 | 8 | 25.0 | 6 | 75.0 | 7 | -13.4 | 33.3 | -10.0 | -1.2 | -2.8 | 50.0 |  | too thin |
| mom_run_3plus | 16 | 5 | 31.2 | 5 | 100.0 | 4 | -11.1 | 40.0 | -11.1 | -11.1 | -12.9 |  |  | too thin |
| time_0945-1030 | 87 | 26 | 29.9 | 25 | 96.2 | 16 | -13.4 | 40.0 | -12.9 | -10.8 | -12.6 | 100.0 | 0.1 | too thin |
| screener_top5 | 39 | 13 | 33.3 | 11 | 84.6 | 11 | -17.6 | 36.4 | -14.9 | -9.1 | -11.1 | 100.0 | 0.0 | too thin |
| dot_compressing_hot | 36 | 8 | 22.2 | 8 | 100.0 | 6 | -18.0 | 37.5 | -18.0 | -12.3 | -14.6 |  |  | too thin |
| dot_fire_after_black | 5 | 1 | 20.0 | 1 | 100.0 | 1 | -25.7 | 0.0 | -25.7 | -25.7 | -26.9 |  |  | too thin |
| time_1300-1500 | 3 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 5 | 1 | 20.0 | 1 | 100.0 | 1 | 15.0 | 100.0 | 15.0 | 15.0 | 14.1 |  |  | too thin |
| score_70 | 40 | 6 | 15.0 | 5 | 83.3 | 6 | 15.0 | 100.0 | 12.5 | 11.2 | 9.4 | 0.0 |  | too thin |
| screener_top5 | 39 | 5 | 12.8 | 4 | 80.0 | 5 | 15.0 | 100.0 | 12.0 | 10.4 | 8.8 | 0.0 |  | too thin |
| mom_run_2 | 23 | 4 | 17.4 | 2 | 50.0 | 4 | 15.0 | 100.0 | 7.5 | 9.3 | 7.6 | 50.0 |  | too thin |
| score_setup_70 | 38 | 7 | 18.4 | 6 | 85.7 | 7 | 7.5 | 83.3 | 6.4 | 5.3 | 3.6 | 0.0 |  | too thin |
| control_random_hiatr | 33 | 7 | 21.2 | 6 | 85.7 | 5 | 7.5 | 83.3 | 6.4 | 2.6 | 1.2 | 0.0 |  | too thin |
| dot_compressing_hot | 35 | 5 | 14.3 | 4 | 80.0 | 5 | 4.3 | 75.0 | 3.5 | 6.5 | 4.4 | 100.0 |  | too thin |
| mom_run_3plus | 16 | 5 | 31.2 | 4 | 80.0 | 4 | -3.4 | 75.0 | -2.7 | -8.5 | -10.5 | 0.0 |  | too thin |
| control_random | 28 | 5 | 17.9 | 5 | 100.0 | 5 | -2.9 | 60.0 | -2.9 | -2.9 | -5.2 |  |  | too thin |
| score_85 | 38 | 8 | 21.1 | 6 | 75.0 | 7 | -4.8 | 66.7 | -3.6 | -8.1 | -9.7 | 0.0 |  | too thin |
| dot_fire_after_hot | 29 | 7 | 24.1 | 6 | 85.7 | 6 | -4.8 | 66.7 | -4.1 | -5.2 | -6.9 | 0.0 |  | too thin |
| mom_run_1 | 41 | 8 | 19.5 | 7 | 87.5 | 7 | -6.0 | 57.1 | -5.3 | -3.4 | -5.5 | 100.0 |  | too thin |
| time_1130-1300 | 19 | 8 | 42.1 | 6 | 75.0 | 6 | -13.1 | 50.0 | -9.9 | -6.1 | -8.4 | 100.0 |  | too thin |
| time_1030-1130 | 23 | 7 | 30.4 | 6 | 85.7 | 7 | -11.8 | 50.0 | -10.1 | -8.0 | -10.2 | 100.0 |  | too thin |
| hot_fire_hiatr | 34 | 14 | 41.2 | 13 | 92.9 | 9 | -11.3 | 46.2 | -10.5 | -9.4 | -11.2 | 100.0 | 0.4 | too thin |
| time_0945-1030 | 86 | 17 | 19.8 | 15 | 88.2 | 9 | -14.2 | 40.0 | -12.5 | -11.4 | -13.3 | 0.0 | 0.4 | too thin |
| dot_compressing_black | 32 | 8 | 25.0 | 4 | 50.0 | 7 | -28.0 | 25.0 | -14.0 | -12.0 | -13.9 | 75.0 |  | too thin |
| score_92 | 22 | 6 | 27.3 | 5 | 83.3 | 6 | -26.1 | 20.0 | -21.8 | -19.3 | -21.2 | 100.0 |  | too thin |
| time_1300-1500 | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -27.2 | 0.0 | -27.2 | -27.2 | -29.1 |  |  | too thin |

