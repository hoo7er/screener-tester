# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 33 | 9 | 27.3 | 9 | 100.0 | 5 | -22.5 | 22.2 | -22.5 | -17.5 | -19.1 |  |  | too thin |
| immediate | 146 | 47 | 32.2 | 43 | 91.5 | 8 | -10.6 | 46.5 | -9.7 | -7.5 | -9.4 | 75.0 | 0.0 | not positive |
| not_confirmed | 113 | 38 | 33.6 | 36 | 94.7 | 8 | -13.7 | 44.4 | -13.0 | -12.5 | -14.5 | 50.0 | 0.0 | not positive |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 33 | 6 | 18.2 | 6 | 100.0 | 5 | -25.0 | 16.7 | -25.0 | -25.0 | -26.7 |  |  | too thin |
| immediate | 147 | 47 | 32.0 | 38 | 80.9 | 7 | -8.7 | 52.6 | -7.0 | -6.2 | -8.1 | 55.6 |  | too thin |
| not_confirmed | 114 | 41 | 36.0 | 37 | 90.2 | 7 | -12.3 | 45.9 | -11.1 | -10.7 | -12.6 | 75.0 |  | too thin |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 10 | 4 | 40.0 | 4 | 100.0 | 3 | 4.2 | 75.0 | 4.2 | 4.2 | 2.0 |  |  | too thin |
| mom_run_2 | 11 | 4 | 36.4 | 3 | 75.0 | 4 | 0.3 | 66.7 | 0.2 | 4.0 | 2.0 | 100.0 |  | too thin |
| time_1130-1300 | 12 | 3 | 25.0 | 3 | 100.0 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -1.6 |  |  | too thin |
| control_random_hiatr | 11 | 6 | 54.5 | 5 | 83.3 | 5 | -2.6 | 60.0 | -2.2 | 0.3 | -1.7 | 100.0 |  | too thin |
| score_setup_70 | 20 | 8 | 40.0 | 7 | 87.5 | 6 | -3.9 | 57.1 | -3.4 | 4.1 | 1.9 | 100.0 |  | too thin |
| score_70 | 20 | 8 | 40.0 | 7 | 87.5 | 6 | -3.9 | 57.1 | -3.4 | 4.1 | 1.9 | 100.0 |  | too thin |
| hot_fire_hiatr | 18 | 10 | 55.6 | 9 | 90.0 | 5 | -4.5 | 55.6 | -4.0 | -2.5 | -4.6 | 100.0 |  | too thin |
| mom_run_1 | 18 | 7 | 38.9 | 7 | 100.0 | 5 | -4.3 | 57.1 | -4.3 | 2.1 | -0.3 |  |  | too thin |
| dot_fire_after_hot | 12 | 3 | 25.0 | 2 | 66.7 | 3 | -7.3 | 50.0 | -4.8 | 0.2 | -1.8 | 100.0 |  | too thin |
| score_85 | 19 | 7 | 36.8 | 6 | 85.7 | 5 | -7.0 | 50.0 | -6.0 | 2.6 | 0.5 | 100.0 |  | too thin |
| dot_compressing_black | 16 | 4 | 25.0 | 3 | 75.0 | 4 | -13.5 | 33.3 | -10.2 | -6.6 | -8.1 | 0.0 |  | too thin |
| score_92 | 11 | 5 | 45.5 | 5 | 100.0 | 3 | -11.1 | 40.0 | -11.1 | -2.1 | -4.2 |  |  | too thin |
| screener_top5 | 19 | 7 | 36.8 | 6 | 85.7 | 6 | -13.6 | 50.0 | -11.7 | -3.1 | -5.4 | 100.0 |  | too thin |
| time_0945-1030 | 38 | 15 | 39.5 | 14 | 93.3 | 8 | -17.1 | 35.7 | -16.0 | -15.0 | -16.9 | 100.0 | 0.3 | too thin |
| dot_compressing_hot | 22 | 6 | 27.3 | 6 | 100.0 | 4 | -21.2 | 33.3 | -21.2 | -13.7 | -16.2 |  |  | too thin |
| control_random | 9 | 1 | 11.1 | 1 | 100.0 | 1 | -25.7 | 0.0 | -25.7 | -25.7 | -26.9 |  |  | too thin |
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -25.7 | 0.0 | -25.7 | -25.7 | -26.9 |  |  | too thin |
| mom_run_3plus | 6 | 1 | 16.7 | 1 | 100.0 | 1 | -29.5 | 0.0 | -29.5 | -29.5 | -32.1 |  |  | too thin |
| time_1300-1500 | 3 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | 15.0 | 100.0 | 15.0 | 15.0 | 14.1 |  |  | too thin |
| mom_run_1 | 19 | 4 | 21.1 | 3 | 75.0 | 4 | 15.0 | 100.0 | 11.2 | 15.0 | 12.9 | 100.0 |  | too thin |
| score_70 | 20 | 4 | 20.0 | 3 | 75.0 | 4 | 15.0 | 100.0 | 11.2 | 9.3 | 7.6 | 0.0 |  | too thin |
| score_setup_70 | 20 | 4 | 20.0 | 3 | 75.0 | 4 | 15.0 | 100.0 | 11.2 | 9.3 | 7.6 | 0.0 |  | too thin |
| dot_fire_after_hot | 12 | 3 | 25.0 | 2 | 66.7 | 3 | 15.0 | 100.0 | 10.0 | 7.4 | 5.4 | 0.0 |  | too thin |
| screener_top5 | 19 | 3 | 15.8 | 2 | 66.7 | 3 | 15.0 | 100.0 | 10.0 | 7.4 | 6.0 | 0.0 |  | too thin |
| dot_compressing_hot | 22 | 3 | 13.6 | 2 | 66.7 | 3 | 15.0 | 100.0 | 10.0 | 15.0 | 13.1 | 100.0 |  | too thin |
| score_85 | 19 | 4 | 21.1 | 2 | 50.0 | 3 | 15.0 | 100.0 | 7.5 | -1.6 | -3.2 | 0.0 |  | too thin |
| mom_run_3plus | 6 | 2 | 33.3 | 1 | 50.0 | 2 | 15.0 | 100.0 | 7.5 | -6.8 | -9.4 | 0.0 |  | too thin |
| mom_run_2 | 11 | 2 | 18.2 | 1 | 50.0 | 2 | 15.0 | 100.0 | 7.5 | 3.6 | 1.8 | 0.0 |  | too thin |
| control_random_hiatr | 11 | 5 | 45.5 | 5 | 100.0 | 3 | 6.0 | 80.0 | 6.0 | 6.0 | 4.6 |  |  | too thin |
| time_1030-1130 | 10 | 4 | 40.0 | 3 | 75.0 | 4 | 0.7 | 66.7 | 0.5 | 4.3 | 1.8 | 100.0 |  | too thin |
| control_random | 9 | 3 | 33.3 | 3 | 100.0 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -2.1 |  |  | too thin |
| time_1130-1300 | 12 | 4 | 33.3 | 4 | 100.0 | 3 | -5.2 | 75.0 | -5.2 | -5.2 | -7.4 |  |  | too thin |
| hot_fire_hiatr | 18 | 9 | 50.0 | 8 | 88.9 | 4 | -7.4 | 50.0 | -6.6 | -4.9 | -6.7 | 100.0 |  | too thin |
| dot_compressing_black | 16 | 6 | 37.5 | 3 | 50.0 | 5 | -27.3 | 33.3 | -13.7 | -13.5 | -15.3 | 66.7 |  | too thin |
| score_92 | 11 | 2 | 18.2 | 1 | 50.0 | 2 | -27.9 | 0.0 | -14.0 | -6.5 | -8.8 | 100.0 |  | too thin |
| time_0945-1030 | 38 | 13 | 34.2 | 11 | 84.6 | 6 | -19.8 | 27.3 | -16.8 | -15.2 | -17.1 | 0.0 |  | too thin |
| time_1300-1500 | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -27.2 | 0.0 | -27.2 | -27.2 | -29.1 |  |  | too thin |

