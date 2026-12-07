# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## Schwab real-time quotes (primary) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 7 | 2 | 28.6 | 2 | 100.0 | 1 | -6.5 | 50.0 | -6.5 | -6.5 | -9.1 |  |  | too thin |
| immediate | 21 | 8 | 38.1 | 8 | 100.0 | 1 | -18.1 | 25.0 | -18.1 | -18.1 | -20.3 |  |  | too thin |
| not_confirmed | 14 | 6 | 42.9 | 6 | 100.0 | 1 | -22.3 | 16.7 | -22.3 | -22.3 | -24.4 |  |  | too thin |

## Schwab real-time quotes (primary) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 7 | 1 | 14.3 | 1 | 100.0 | 1 | 4.5 | 100.0 | 4.5 | 4.5 | 1.8 |  |  | too thin |
| immediate | 21 | 2 | 9.5 | 2 | 100.0 | 1 | -12.6 | 50.0 | -12.6 | -12.6 | -14.4 |  |  | too thin |
| not_confirmed | 14 | 1 | 7.1 | 1 | 100.0 | 1 | -27.3 | 0.0 | -27.3 | -27.3 | -28.4 |  |  | too thin |

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 43 | 13 | 30.2 | 13 | 100.0 | 8 | -14.3 | 38.5 | -14.3 | -10.8 | -12.6 |  | 0.4 | too thin |
| immediate | 182 | 61 | 33.5 | 57 | 93.4 | 10 | -9.9 | 47.4 | -9.3 | -7.6 | -9.6 | 75.0 | 0.0 | not positive |
| not_confirmed | 139 | 48 | 34.5 | 46 | 95.8 | 10 | -13.2 | 43.5 | -12.7 | -12.3 | -14.3 | 50.0 | 0.0 | not positive |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 43 | 7 | 16.3 | 7 | 100.0 | 6 | -20.8 | 28.6 | -20.8 | -20.8 | -22.6 |  |  | too thin |
| immediate | 182 | 51 | 28.0 | 42 | 82.4 | 10 | -8.8 | 52.4 | -7.3 | -6.5 | -8.4 | 55.6 | 0.2 | not positive |
| not_confirmed | 139 | 44 | 31.7 | 40 | 90.9 | 10 | -12.4 | 45.0 | -11.3 | -10.9 | -12.8 | 75.0 | 0.1 | not positive |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 12 | 3 | 25.0 | 3 | 100.0 | 3 | 1.4 | 66.7 | 1.4 | 1.4 | -0.5 |  |  | too thin |
| time_1030-1130 | 13 | 6 | 46.2 | 6 | 100.0 | 4 | 0.3 | 66.7 | 0.3 | 0.3 | -1.9 |  |  | too thin |
| time_1130-1300 | 12 | 3 | 25.0 | 3 | 100.0 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -1.6 |  |  | too thin |
| mom_run_1 | 22 | 9 | 40.9 | 9 | 100.0 | 7 | -4.6 | 55.6 | -4.6 | 0.4 | -1.9 |  |  | too thin |
| score_92 | 15 | 8 | 53.3 | 8 | 100.0 | 5 | -6.5 | 50.0 | -6.5 | -0.9 | -2.8 |  |  | too thin |
| mom_run_2 | 14 | 7 | 50.0 | 6 | 85.7 | 6 | -9.1 | 50.0 | -7.8 | -5.7 | -7.5 | 100.0 |  | too thin |
| hot_fire_hiatr | 21 | 12 | 57.1 | 11 | 91.7 | 7 | -9.8 | 45.5 | -8.9 | -7.7 | -9.5 | 100.0 |  | too thin |
| score_85 | 23 | 10 | 43.5 | 9 | 90.0 | 7 | -10.5 | 44.4 | -9.4 | -3.4 | -5.2 | 100.0 |  | too thin |
| score_setup_70 | 22 | 10 | 45.5 | 9 | 90.0 | 8 | -10.5 | 44.4 | -9.4 | -3.4 | -5.2 | 100.0 | 0.3 | too thin |
| dot_compressing_black | 21 | 4 | 19.0 | 3 | 75.0 | 4 | -13.5 | 33.3 | -10.2 | -6.6 | -8.1 | 0.0 |  | too thin |
| control_random_hiatr | 15 | 8 | 53.3 | 7 | 87.5 | 7 | -12.0 | 42.9 | -10.5 | -8.6 | -10.4 | 100.0 |  | too thin |
| dot_fire_after_hot | 14 | 6 | 42.9 | 5 | 83.3 | 5 | -13.4 | 40.0 | -11.1 | -8.6 | -10.1 | 100.0 |  | too thin |
| score_70 | 23 | 11 | 47.8 | 10 | 90.9 | 8 | -12.8 | 40.0 | -11.6 | -6.2 | -8.2 | 100.0 | 0.3 | too thin |
| time_0945-1030 | 48 | 18 | 37.5 | 17 | 94.4 | 10 | -14.0 | 41.2 | -13.2 | -12.4 | -14.3 | 100.0 | 0.3 | too thin |
| screener_top5 | 23 | 9 | 39.1 | 8 | 88.9 | 8 | -19.0 | 37.5 | -16.9 | -10.3 | -12.3 | 100.0 | 0.1 | too thin |
| dot_compressing_hot | 25 | 6 | 24.0 | 6 | 100.0 | 4 | -21.2 | 33.3 | -21.2 | -13.7 | -16.2 |  |  | too thin |
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -25.7 | 0.0 | -25.7 | -25.7 | -26.9 |  |  | too thin |
| mom_run_3plus | 7 | 2 | 28.6 | 2 | 100.0 | 2 | -29.8 | 0.0 | -29.8 | -29.8 | -32.4 |  |  | too thin |
| time_1300-1500 | 3 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | 15.0 | 100.0 | 15.0 | 15.0 | 14.1 |  |  | too thin |
| score_70 | 23 | 5 | 21.7 | 4 | 80.0 | 5 | 15.0 | 100.0 | 12.0 | 10.4 | 8.8 | 0.0 |  | too thin |
| screener_top5 | 23 | 4 | 17.4 | 3 | 75.0 | 4 | 15.0 | 100.0 | 11.2 | 9.3 | 7.9 | 0.0 |  | too thin |
| dot_compressing_hot | 25 | 3 | 12.0 | 2 | 66.7 | 3 | 15.0 | 100.0 | 10.0 | 15.0 | 13.1 | 100.0 |  | too thin |
| mom_run_3plus | 7 | 3 | 42.9 | 2 | 66.7 | 3 | 15.0 | 100.0 | 10.0 | 0.5 | -1.7 | 0.0 |  | too thin |
| control_random_hiatr | 15 | 6 | 40.0 | 6 | 100.0 | 4 | 7.5 | 83.3 | 7.5 | 7.5 | 6.1 |  |  | too thin |
| mom_run_2 | 14 | 2 | 14.3 | 1 | 50.0 | 2 | 15.0 | 100.0 | 7.5 | 3.6 | 1.8 | 0.0 |  | too thin |
| score_setup_70 | 22 | 6 | 27.3 | 5 | 83.3 | 6 | 6.0 | 80.0 | 5.0 | 3.7 | 2.2 | 0.0 |  | too thin |
| dot_fire_after_hot | 14 | 5 | 35.7 | 4 | 80.0 | 5 | 3.8 | 75.0 | 3.0 | 1.5 | -0.2 | 0.0 |  | too thin |
| mom_run_1 | 22 | 5 | 22.7 | 4 | 80.0 | 5 | 3.8 | 75.0 | 3.0 | 6.0 | 4.1 | 100.0 |  | too thin |
| score_85 | 23 | 6 | 26.1 | 4 | 66.7 | 5 | 3.8 | 75.0 | 2.5 | -3.5 | -5.0 | 0.0 |  | too thin |
| time_1030-1130 | 13 | 4 | 30.8 | 3 | 75.0 | 4 | 0.7 | 66.7 | 0.5 | 4.3 | 1.8 | 100.0 |  | too thin |
| control_random | 12 | 3 | 25.0 | 3 | 100.0 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -2.1 |  |  | too thin |
| time_1130-1300 | 12 | 4 | 33.3 | 4 | 100.0 | 3 | -5.2 | 75.0 | -5.2 | -5.2 | -7.4 |  |  | too thin |
| hot_fire_hiatr | 21 | 11 | 52.4 | 10 | 90.9 | 6 | -7.4 | 50.0 | -6.8 | -5.4 | -7.0 | 100.0 |  | too thin |
| time_0945-1030 | 48 | 14 | 29.2 | 12 | 85.7 | 7 | -17.8 | 33.3 | -15.2 | -13.8 | -15.7 | 0.0 |  | too thin |
| dot_compressing_black | 21 | 7 | 33.3 | 4 | 57.1 | 6 | -28.0 | 25.0 | -16.0 | -15.9 | -17.7 | 66.7 |  | too thin |
| score_92 | 15 | 3 | 20.0 | 2 | 66.7 | 3 | -28.9 | 0.0 | -19.3 | -14.3 | -16.2 | 100.0 |  | too thin |
| time_1300-1500 | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -27.2 | 0.0 | -27.2 | -27.2 | -29.1 |  |  | too thin |

