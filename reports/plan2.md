# Plan v2: 6% spread rule + mid-limit entry, on real option quotes

Each forward signal is matched to the entry quote the logger saved (same day, ticker, side, profile and signal time). Spread above 6% -> not traded. The buy is a limit at the mid resting 3 five-minute bars: it fills only if the option dips by half its spread first; if not, no trade (counted as 0). Exits are limit-only (+15% sell limit, -25% stop that becomes a sell limit 5 points lower resting 3 bars, 12:45 PT time stop), with the REAL half-spread.

`avg_per_eligible` is the number that matters for monthly profit: the average option % over every signal the 6% rule allowed, unfilled ones counting 0. `avg_mid_instant` is the same signals if the mid had always filled (the old assumption), `avg_ask_instant` if you had paid the ask. `missed_winners` = share of unfilled signals that would have been winners. Results are option-% from the plan model (leverage x stock move - theta), not fills. Quote spreads are read about 8 minutes after the signal. **Schwab** quotes are real-time and the primary result; **all** adds the Yahoo quotes (delayed about 15 minutes, wider spreads: the pessimistic view).

## Schwab real-time quotes (primary) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 16 | 4 | 25.0 | 3 | 75.0 | 2 | -14.4 | 33.3 | -10.8 | -7.0 | -9.5 | 100.0 |  | too thin |
| immediate | 43 | 15 | 34.9 | 14 | 93.3 | 2 | -13.4 | 35.7 | -12.5 | -11.5 | -13.6 | 100.0 |  | too thin |
| not_confirmed | 27 | 10 | 37.0 | 10 | 100.0 | 2 | -16.1 | 30.0 | -16.1 | -16.1 | -17.9 |  |  | too thin |

## Schwab real-time quotes (primary) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 15 | 1 | 6.7 | 1 | 100.0 | 1 | 4.5 | 100.0 | 4.5 | 4.5 | 1.8 |  |  | too thin |
| immediate | 42 | 5 | 11.9 | 5 | 100.0 | 2 | -13.7 | 40.0 | -13.7 | -13.7 | -15.8 |  |  | too thin |
| not_confirmed | 27 | 3 | 11.1 | 3 | 100.0 | 2 | -13.2 | 33.3 | -13.2 | -13.2 | -15.1 |  |  | too thin |

## All quotes (Schwab + delayed Yahoo) / profile A / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 52 | 15 | 28.8 | 14 | 93.3 | 9 | -15.4 | 35.7 | -14.4 | -10.4 | -12.3 | 100.0 | 0.2 | too thin |
| immediate | 204 | 68 | 33.3 | 63 | 92.6 | 11 | -9.7 | 47.6 | -9.0 | -7.2 | -9.2 | 80.0 | 0.0 | not positive |
| not_confirmed | 152 | 52 | 34.2 | 50 | 96.2 | 11 | -12.7 | 44.0 | -12.2 | -11.8 | -13.8 | 50.0 | 0.0 | not positive |

## All quotes (Schwab + delayed Yahoo) / profile B / all testers pooled (each signal once)

| arm | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| confirm | 51 | 7 | 13.7 | 7 | 100.0 | 6 | -20.8 | 28.6 | -20.8 | -20.8 | -22.6 |  |  | too thin |
| immediate | 203 | 54 | 26.6 | 45 | 83.3 | 11 | -9.2 | 51.1 | -7.7 | -7.0 | -8.9 | 55.6 | 0.2 | not positive |
| not_confirmed | 152 | 46 | 30.3 | 42 | 91.3 | 11 | -12.1 | 45.2 | -11.0 | -10.7 | -12.6 | 75.0 | 0.1 | not positive |

## By tester (all quotes, immediate arm)

### profile A

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| time_1030-1130 | 17 | 8 | 47.1 | 8 | 100.0 | 5 | 4.0 | 75.0 | 4.0 | 4.0 | 1.9 |  |  | too thin |
| control_random | 12 | 3 | 25.0 | 3 | 100.0 | 3 | 1.4 | 66.7 | 1.4 | 1.4 | -0.5 |  |  | too thin |
| time_1130-1300 | 13 | 3 | 23.1 | 3 | 100.0 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -1.6 |  |  | too thin |
| mom_run_1 | 25 | 10 | 40.0 | 10 | 100.0 | 8 | -2.7 | 60.0 | -2.7 | 1.8 | -0.3 |  | 0.8 | too thin |
| score_92 | 17 | 9 | 52.9 | 9 | 100.0 | 6 | -4.1 | 55.6 | -4.1 | 0.9 | -0.9 |  |  | too thin |
| dot_fire_after_hot | 17 | 8 | 47.1 | 7 | 87.5 | 6 | -5.3 | 57.1 | -4.6 | -2.7 | -4.2 | 100.0 |  | too thin |
| score_85 | 26 | 13 | 50.0 | 11 | 84.6 | 8 | -5.8 | 54.5 | -4.9 | 0.8 | -1.0 | 100.0 | 0.4 | too thin |
| hot_fire_hiatr | 25 | 14 | 56.0 | 13 | 92.9 | 8 | -6.0 | 53.8 | -5.5 | -4.5 | -6.2 | 100.0 | 0.3 | too thin |
| score_setup_70 | 24 | 12 | 50.0 | 10 | 83.3 | 9 | -7.9 | 50.0 | -6.6 | -0.4 | -2.2 | 100.0 | 0.4 | too thin |
| mom_run_2 | 15 | 7 | 46.7 | 6 | 85.7 | 6 | -9.1 | 50.0 | -7.8 | -5.7 | -7.5 | 100.0 |  | too thin |
| score_70 | 25 | 13 | 52.0 | 11 | 84.6 | 9 | -10.2 | 45.5 | -8.7 | -2.9 | -4.9 | 100.0 | 0.4 | too thin |
| control_random_hiatr | 17 | 8 | 47.1 | 7 | 87.5 | 7 | -12.0 | 42.9 | -10.5 | -8.6 | -10.4 | 100.0 |  | too thin |
| screener_top5 | 25 | 11 | 44.0 | 9 | 81.8 | 9 | -15.3 | 44.4 | -12.5 | -5.7 | -7.7 | 100.0 | 0.1 | too thin |
| dot_compressing_black | 23 | 5 | 21.7 | 4 | 80.0 | 5 | -17.2 | 25.0 | -13.8 | -10.9 | -12.7 | 0.0 |  | too thin |
| mom_run_3plus | 9 | 3 | 33.3 | 3 | 100.0 | 3 | -14.8 | 33.3 | -14.8 | -14.8 | -16.8 |  |  | too thin |
| time_0945-1030 | 53 | 20 | 37.7 | 19 | 95.0 | 11 | -15.7 | 36.8 | -14.9 | -14.1 | -16.1 | 100.0 | 0.2 | too thin |
| dot_compressing_hot | 28 | 7 | 25.0 | 7 | 100.0 | 5 | -16.0 | 42.9 | -16.0 | -9.6 | -11.9 |  |  | too thin |
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -25.7 | 0.0 | -25.7 | -25.7 | -26.9 |  |  | too thin |
| time_1300-1500 | 3 | 0 | 0.0 | 0 |  | 0 |  |  |  |  |  |  |  | too thin |

### profile B

| variant | quoted | eligible | share_6pct | filled | fill_rate | days | avg_filled | win_filled | avg_per_eligible | avg_mid_instant | avg_ask_instant | missed_winners | p_luck | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dot_fire_after_black | 3 | 1 | 33.3 | 1 | 100.0 | 1 | 15.0 | 100.0 | 15.0 | 15.0 | 14.1 |  |  | too thin |
| score_70 | 25 | 6 | 24.0 | 5 | 83.3 | 6 | 15.0 | 100.0 | 12.5 | 11.2 | 9.4 | 0.0 |  | too thin |
| screener_top5 | 25 | 5 | 20.0 | 4 | 80.0 | 5 | 15.0 | 100.0 | 12.0 | 10.4 | 8.8 | 0.0 |  | too thin |
| dot_compressing_hot | 27 | 4 | 14.8 | 3 | 75.0 | 4 | 15.0 | 100.0 | 11.2 | 15.0 | 12.9 | 100.0 |  | too thin |
| mom_run_3plus | 9 | 3 | 33.3 | 2 | 66.7 | 3 | 15.0 | 100.0 | 10.0 | 0.5 | -1.7 | 0.0 |  | too thin |
| control_random_hiatr | 17 | 6 | 35.3 | 6 | 100.0 | 4 | 7.5 | 83.3 | 7.5 | 7.5 | 6.1 |  |  | too thin |
| mom_run_2 | 15 | 2 | 13.3 | 1 | 50.0 | 2 | 15.0 | 100.0 | 7.5 | 3.6 | 1.8 | 0.0 |  | too thin |
| score_setup_70 | 24 | 7 | 29.2 | 6 | 85.7 | 7 | 7.5 | 83.3 | 6.4 | 5.3 | 3.6 | 0.0 |  | too thin |
| mom_run_1 | 24 | 6 | 25.0 | 5 | 83.3 | 6 | 6.0 | 80.0 | 5.0 | 7.5 | 5.5 | 100.0 |  | too thin |
| dot_fire_after_hot | 17 | 5 | 29.4 | 4 | 80.0 | 5 | 3.8 | 75.0 | 3.0 | 1.5 | -0.2 | 0.0 |  | too thin |
| score_85 | 26 | 6 | 23.1 | 4 | 66.7 | 5 | 3.8 | 75.0 | 2.5 | -3.5 | -5.0 | 0.0 |  | too thin |
| time_1030-1130 | 17 | 4 | 23.5 | 3 | 75.0 | 4 | 0.7 | 66.7 | 0.5 | 4.3 | 1.8 | 100.0 |  | too thin |
| control_random | 12 | 3 | 25.0 | 3 | 100.0 | 3 | 0.0 | 66.7 | 0.0 | 0.0 | -2.1 |  |  | too thin |
| hot_fire_hiatr | 25 | 11 | 44.0 | 10 | 90.9 | 6 | -7.4 | 50.0 | -6.8 | -5.4 | -7.0 | 100.0 |  | too thin |
| time_1130-1300 | 13 | 5 | 38.5 | 5 | 100.0 | 4 | -9.8 | 60.0 | -9.8 | -9.8 | -12.0 |  |  | too thin |
| dot_compressing_black | 23 | 7 | 30.4 | 4 | 57.1 | 6 | -28.0 | 25.0 | -16.0 | -15.9 | -17.7 | 66.7 |  | too thin |
| time_0945-1030 | 53 | 15 | 28.3 | 13 | 86.7 | 8 | -18.7 | 30.8 | -16.2 | -14.9 | -16.8 | 0.0 | 0.2 | too thin |
| score_92 | 17 | 3 | 17.6 | 2 | 66.7 | 3 | -28.9 | 0.0 | -19.3 | -14.3 | -16.2 | 100.0 |  | too thin |
| time_1300-1500 | 3 | 1 | 33.3 | 1 | 100.0 | 1 | -27.2 | 0.0 | -27.2 | -27.2 | -29.1 |  |  | too thin |

