# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 29 | 9 | 31.0 | 9 | 100.0 | 5 | -22.5 | 22.2 | -22.5 | -17.5 | -19.1 |  |  | too thin |
| immediate | 126 | 44 | 34.9 | 40 | 90.9 | 7 | -9.2 | 50.0 | -8.4 | -6.0 | -7.9 | 75.0 |  | too thin |
| not_confirmed | 97 | 35 | 36.1 | 33 | 94.3 | 7 | -12.3 | 48.5 | -11.6 | -11.1 | -13.1 | 50.0 |  | too thin |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 29 | 5 | 17.2 | 5 | 100.0 | 4 | -20.9 | 20.0 | -20.9 | -20.9 | -22.8 |  |  | too thin |
| immediate | 126 | 44 | 34.9 | 36 | 81.8 | 7 | -8.8 | 52.8 | -7.2 | -6.1 | -8.0 | 62.5 |  | too thin |
| not_confirmed | 97 | 38 | 39.2 | 35 | 92.1 | 7 | -13.1 | 45.7 | -12.0 | -10.9 | -12.7 | 100.0 |  | too thin |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_run_2 | 8 | 3 | 37.5 | 2 | 66.7 | 3 | 15.0 | 100.0 | 10.0 | 15.0 | 13.2 | 100.0 |  | too thin |
| dot_fire_after_hot | 9 | 2 | 22.2 | 1 | 50.0 | 2 | 15.0 | 100.0 | 7.5 | 15.0 | 13.3 | 100.0 |  | too thin |
| time_1030-1130 | 8 | 4 | 50.0 | 4 | 100.0 | 3 | 4.2 | 75.0 | 4.2 | 4.2 | 2.0 |  |  | too thin |
| control_random_hiatr | 10 | 5 | 50.0 | 4 | 80.0 | 4 | 4.1 | 75.0 | 3.3 | 6.3 | 4.3 | 100.0 |  | too thin |
| score_70 | 18 | 7 | 38.9 | 6 | 85.7 | 5 | 0.4 | 66.7 | 0.4 | 8.9 | 6.8 | 100.0 |  | too thin |
| score_setup_70 | 18 | 7 | 38.9 | 6 | 85.7 | 5 | 0.4 | 66.7 | 0.4 | 8.9 | 6.8 | 100.0 |  | too thin |
| time_1130-1300 | 10 | 3 | 30.0 | 3 | 100.0 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -1.6 |  |  | too thin |
| hot_fire_hiatr | 17 | 9 | 52.9 | 8 | 88.9 | 4 | -1.3 | 62.5 | -1.2 | 0.5 | -1.6 | 100.0 |  | too thin |
| score_85 | 18 | 6 | 33.3 | 5 | 83.3 | 4 | -2.5 | 60.0 | -2.1 | 7.9 | 5.9 | 100.0 |  | too thin |
| mom_run_1 | 16 | 7 | 43.8 | 7 | 100.0 | 5 | -4.3 | 57.1 | -4.3 | 2.1 | -0.3 |  |  | too thin |
| screener_top5 | 17 | 6 | 35.3 | 5 | 83.3 | 5 | -10.4 | 60.0 | -8.7 | 1.3 | -1.0 | 100.0 |  | too thin |
| dot_compressing_black | 14 | 4 | 28.6 | 3 | 75.0 | 4 | -13.5 | 33.3 | -10.2 | -6.6 | -8.1 | 0.0 |  | too thin |
| score_92 | 11 | 5 | 45.5 | 5 | 100.0 | 3 | -11.1 | 40.0 | -11.1 | -2.1 | -4.2 |  |  | too thin |
| time_0945-1030 | 33 | 14 | 42.4 | 13 | 92.9 | 7 | -16.3 | 38.5 | -15.1 | -14.0 | -15.8 | 100.0 |  | too thin |
| dot_compressing_hot | 20 | 6 | 30.0 | 6 | 100.0 | 4 | -21.2 | 33.3 | -21.2 | -13.7 | -16.2 |  |  | too thin |
| control_random | 8 | 1 | 12.5 | 1 | 100.0 | 1 | -25.7 | 0.0 | -25.7 | -25.7 | -26.9 |  |  | too thin |
| dot_fire_after_black | 2 | 1 | 50.0 | 1 | 100.0 | 1 | -25.7 | 0.0 | -25.7 | -25.7 | -26.9 |  |  | too thin |
| mom_run_3plus | 4 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |
| time_1300-1500 | 3 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control_random | 8 | 2 | 25.0 | 2 | 100.0 | 2 | 15.0 | 100.0 | 15.0 | 15.0 | 13.1 |  |  | too thin |
| dot_fire_after_hot | 9 | 2 | 22.2 | 2 | 100.0 | 2 | 15.0 | 100.0 | 15.0 | 15.0 | 13.5 |  |  | too thin |
| dot_fire_after_black | 2 | 1 | 50.0 | 1 | 100.0 | 1 | 15.0 | 100.0 | 15.0 | 15.0 | 14.1 |  |  | too thin |
| score_setup_70 | 18 | 3 | 16.7 | 3 | 100.0 | 3 | 15.0 | 100.0 | 15.0 | 15.0 | 13.7 |  |  | too thin |
| screener_top5 | 17 | 2 | 11.8 | 2 | 100.0 | 2 | 15.0 | 100.0 | 15.0 | 15.0 | 14.4 |  |  | too thin |
| score_70 | 18 | 3 | 16.7 | 3 | 100.0 | 3 | 15.0 | 100.0 | 15.0 | 15.0 | 13.7 |  |  | too thin |
| mom_run_2 | 8 | 1 | 12.5 | 1 | 100.0 | 1 | 15.0 | 100.0 | 15.0 | 15.0 | 14.3 |  |  | too thin |
| mom_run_1 | 16 | 4 | 25.0 | 3 | 75.0 | 4 | 15.0 | 100.0 | 11.2 | 15.0 | 12.9 | 100.0 |  | too thin |
| score_85 | 18 | 3 | 16.7 | 2 | 66.7 | 2 | 15.0 | 100.0 | 10.0 | 0.5 | -0.7 | 0.0 |  | too thin |
| dot_compressing_hot | 20 | 2 | 10.0 | 1 | 50.0 | 2 | 15.0 | 100.0 | 7.5 | 15.0 | 13.5 | 100.0 |  | too thin |
| mom_run_3plus | 4 | 2 | 50.0 | 1 | 50.0 | 2 | 15.0 | 100.0 | 7.5 | -6.8 | -9.4 | 0.0 |  | too thin |
| control_random_hiatr | 10 | 5 | 50.0 | 5 | 100.0 | 3 | 6.0 | 80.0 | 6.0 | 6.0 | 4.6 |  |  | too thin |
| time_1030-1130 | 8 | 4 | 50.0 | 3 | 75.0 | 4 | 0.7 | 66.7 | 0.5 | 4.3 | 1.8 | 100.0 |  | too thin |
| time_1130-1300 | 10 | 4 | 40.0 | 4 | 100.0 | 3 | -5.2 | 75.0 | -5.2 | -5.2 | -7.4 |  |  | too thin |
| hot_fire_hiatr | 17 | 9 | 52.9 | 8 | 88.9 | 4 | -7.4 | 50.0 | -6.6 | -4.9 | -6.7 | 100.0 |  | too thin |
| dot_compressing_black | 14 | 6 | 42.9 | 3 | 50.0 | 5 | -27.3 | 33.3 | -13.7 | -13.5 | -15.3 | 66.7 |  | too thin |
| score_92 | 11 | 2 | 18.2 | 1 | 50.0 | 2 | -27.9 | 0.0 | -14.0 | -6.5 | -8.8 | 100.0 |  | too thin |
| time_0945-1030 | 33 | 12 | 36.4 | 11 | 91.7 | 6 | -19.8 | 27.3 | -18.2 | -15.8 | -17.6 | 0.0 |  | too thin |
| time_1300-1500 | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -27.2 | 0.0 | -27.2 | -27.2 | -29.1 |  |  | too thin |

