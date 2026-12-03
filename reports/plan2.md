# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## Schwab real-time quotes (primary) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 7 | 2 | 28.6 | 2 | 100.0 | 1 | -6.5 | 50.0 | -6.5 | -6.5 | -9.1 |  |  | too thin |
| immediate | 20 | 7 | 35.0 | 7 | 100.0 | 1 | -16.4 | 28.6 | -16.4 | -16.4 | -18.5 |  |  | too thin |
| not_confirmed | 13 | 5 | 38.5 | 5 | 100.0 | 1 | -20.8 | 20.0 | -20.8 | -20.8 | -22.8 |  |  | too thin |

## Schwab real-time quotes (primary) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 7 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |
| immediate | 20 | 1 | 5.0 | 1 | 100.0 | 1 | -30.0 | 0.0 | -30.0 | -30.0 | -31.0 |  |  | too thin |
| not_confirmed | 13 | 1 | 7.7 | 1 | 100.0 | 1 | -27.3 | 0.0 | -27.3 | -27.3 | -28.4 |  |  | too thin |

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 40 | 12 | 30.0 | 12 | 100.0 | 7 | -16.7 | 33.3 | -16.7 | -13.0 | -14.8 |  |  | too thin |
| immediate | 166 | 55 | 33.1 | 51 | 92.7 | 9 | -10.9 | 45.1 | -10.1 | -8.2 | -10.2 | 75.0 | 0.0 | not positive |
| not_confirmed | 126 | 43 | 34.1 | 41 | 95.3 | 9 | -14.6 | 41.5 | -13.9 | -13.4 | -15.5 | 50.0 | 0.0 | not positive |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 40 | 6 | 15.0 | 6 | 100.0 | 5 | -25.0 | 16.7 | -25.0 | -25.0 | -26.7 |  |  | too thin |
| immediate | 167 | 49 | 29.3 | 40 | 81.6 | 9 | -8.6 | 52.5 | -7.0 | -6.3 | -8.2 | 55.6 | 0.4 | not positive |
| not_confirmed | 127 | 43 | 33.9 | 39 | 90.7 | 9 | -12.0 | 46.2 | -10.9 | -10.5 | -12.4 | 75.0 | 0.1 | not positive |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 13 | 6 | 46.2 | 6 | 100.0 | 4 | 0.3 | 66.7 | 0.3 | 0.3 | -1.9 |  |  | too thin |
| time_1130-1300 | 12 | 3 | 25.0 | 3 | 100.0 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -1.6 |  |  | too thin |
| mom_run_2 | 12 | 6 | 50.0 | 5 | 83.3 | 5 | -2.8 | 60.0 | -2.3 | 0.2 | -2.0 | 100.0 |  | too thin |
| dot_fire_after_hot | 13 | 5 | 38.5 | 4 | 80.0 | 4 | -6.5 | 50.0 | -5.2 | -2.2 | -4.0 | 100.0 |  | too thin |
| control_random | 10 | 2 | 20.0 | 2 | 100.0 | 2 | -5.4 | 50.0 | -5.4 | -5.4 | -7.2 |  |  | too thin |
| score_setup_70 | 21 | 9 | 42.9 | 8 | 88.9 | 7 | -6.7 | 50.0 | -6.0 | 0.7 | -1.3 | 100.0 |  | too thin |
| score_85 | 22 | 9 | 40.9 | 8 | 88.9 | 6 | -6.7 | 50.0 | -6.0 | 0.7 | -1.2 | 100.0 |  | too thin |
| hot_fire_hiatr | 20 | 11 | 55.0 | 10 | 90.9 | 6 | -6.7 | 50.0 | -6.1 | -4.7 | -6.7 | 100.0 |  | too thin |
| control_random_hiatr | 14 | 7 | 50.0 | 6 | 85.7 | 6 | -7.2 | 50.0 | -6.1 | -4.0 | -6.1 | 100.0 |  | too thin |
| mom_run_1 | 19 | 8 | 42.1 | 8 | 100.0 | 6 | -7.1 | 50.0 | -7.1 | -1.5 | -3.7 |  |  | too thin |
| score_70 | 22 | 10 | 45.5 | 9 | 90.0 | 7 | -9.7 | 44.4 | -8.7 | -2.7 | -4.9 | 100.0 |  | too thin |
| score_92 | 14 | 7 | 50.0 | 7 | 100.0 | 4 | -9.6 | 42.9 | -9.6 | -3.2 | -5.0 |  |  | too thin |
| dot_compressing_black | 19 | 4 | 21.1 | 3 | 75.0 | 4 | -13.5 | 33.3 | -10.2 | -6.6 | -8.1 | 0.0 |  | too thin |
| screener_top5 | 21 | 8 | 38.1 | 7 | 87.5 | 7 | -15.9 | 42.9 | -13.9 | -6.4 | -8.8 | 100.0 |  | too thin |
| time_0945-1030 | 43 | 16 | 37.2 | 15 | 93.8 | 9 | -17.9 | 33.3 | -16.7 | -15.8 | -17.7 | 100.0 | 0.2 | too thin |
| dot_compressing_hot | 23 | 6 | 26.1 | 6 | 100.0 | 4 | -21.2 | 33.3 | -21.2 | -13.7 | -16.2 |  |  | too thin |
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -25.7 | 0.0 | -25.7 | -25.7 | -26.9 |  |  | too thin |
| mom_run_3plus | 7 | 1 | 14.3 | 1 | 100.0 | 1 | -29.5 | 0.0 | -29.5 | -29.5 | -32.1 |  |  | too thin |
| time_1300-1500 | 3 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | 15.0 | 100.0 | 15.0 | 15.0 | 14.1 |  |  | too thin |
| score_70 | 22 | 5 | 22.7 | 4 | 80.0 | 5 | 15.0 | 100.0 | 12.0 | 10.4 | 8.8 | 0.0 |  | too thin |
| screener_top5 | 21 | 4 | 19.0 | 3 | 75.0 | 4 | 15.0 | 100.0 | 11.2 | 9.3 | 7.9 | 0.0 |  | too thin |
| dot_compressing_hot | 23 | 3 | 13.0 | 2 | 66.7 | 3 | 15.0 | 100.0 | 10.0 | 15.0 | 13.1 | 100.0 |  | too thin |
| mom_run_3plus | 7 | 3 | 42.9 | 2 | 66.7 | 3 | 15.0 | 100.0 | 10.0 | 0.5 | -1.7 | 0.0 |  | too thin |
| control_random_hiatr | 14 | 6 | 42.9 | 6 | 100.0 | 4 | 7.5 | 83.3 | 7.5 | 7.5 | 6.1 |  |  | too thin |
| mom_run_2 | 12 | 2 | 16.7 | 1 | 50.0 | 2 | 15.0 | 100.0 | 7.5 | 3.6 | 1.8 | 0.0 |  | too thin |
| score_setup_70 | 21 | 6 | 28.6 | 5 | 83.3 | 6 | 6.0 | 80.0 | 5.0 | 3.7 | 2.2 | 0.0 |  | too thin |
| dot_fire_after_hot | 13 | 5 | 38.5 | 4 | 80.0 | 5 | 3.8 | 75.0 | 3.0 | 1.5 | -0.2 | 0.0 |  | too thin |
| mom_run_1 | 20 | 5 | 25.0 | 4 | 80.0 | 5 | 3.8 | 75.0 | 3.0 | 6.0 | 4.1 | 100.0 |  | too thin |
| score_85 | 22 | 6 | 27.3 | 4 | 66.7 | 5 | 3.8 | 75.0 | 2.5 | -3.5 | -5.0 | 0.0 |  | too thin |
| time_1030-1130 | 13 | 4 | 30.8 | 3 | 75.0 | 4 | 0.7 | 66.7 | 0.5 | 4.3 | 1.8 | 100.0 |  | too thin |
| control_random | 10 | 3 | 30.0 | 3 | 100.0 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -2.1 |  |  | too thin |
| time_1130-1300 | 12 | 4 | 33.3 | 4 | 100.0 | 3 | -5.2 | 75.0 | -5.2 | -5.2 | -7.4 |  |  | too thin |
| hot_fire_hiatr | 20 | 11 | 55.0 | 10 | 90.9 | 6 | -7.4 | 50.0 | -6.8 | -5.4 | -7.0 | 100.0 |  | too thin |
| dot_compressing_black | 19 | 6 | 31.6 | 3 | 50.0 | 5 | -27.3 | 33.3 | -13.7 | -13.5 | -15.3 | 66.7 |  | too thin |
| time_0945-1030 | 43 | 13 | 30.2 | 11 | 84.6 | 6 | -19.8 | 27.3 | -16.8 | -15.2 | -17.1 | 0.0 |  | too thin |
| score_92 | 14 | 3 | 21.4 | 2 | 66.7 | 3 | -28.9 | 0.0 | -19.3 | -14.3 | -16.2 | 100.0 |  | too thin |
| time_1300-1500 | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -27.2 | 0.0 | -27.2 | -27.2 | -29.1 |  |  | too thin |

