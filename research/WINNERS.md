# Winners catalog (descriptive only -- never a verdict; pre-registered decisions stay at 60 forward days)

Rebuilt every run by `research/scripts/daily_winners.py`; full rows in `research/results/winners_catalog.csv`.
Direction score = (P1 right-first - wrong-first) / n, 07:00 PT entry, frozen P1 (+/-1.5 % within 16 bars). Paper = mean option return % at real bid/ask.

## Leaderboard so far

| category | stream | days | days won | n | P1 right / wrong | P1 net / signal | P2 net / signal | paper mean ret % |
|---|---|---|---|---|---|---|---|---|
| direction | H9 SPY against the gap (+/-0.5 %) | 19 | 10 | 19 | 10 / 8 | +0.11 |  | |
| direction | H11 GV-B M1 + VT | 19 | 5 | 227 | 101 / 64 | +0.16 | -0.00 | |
| direction | H7 top5 not moved > +0.5 % | 26 | 5 | 63 | 19 / 16 | +0.05 | +0.07 | |
| direction | H14 v2 step 3 x2 (>= 5 of 6) | 27 | 4 | 124 | 34 / 42 | -0.06 | -0.03 | |
| direction | random same-side control | 29 | 3 | 145 | 42 / 49 | -0.05 | -0.07 | |
| direction | H13b checklist v2 exact (5m squeeze) | 27 | 2 | 131 | 39 / 39 | +0.00 | +0.00 | |
| direction | H8 top5 1H orange/red | 22 | 2 | 38 | 5 / 11 | -0.16 | -0.24 | |
| direction | OLD top5 (all) | 29 | 2 | 145 | 37 / 51 | -0.10 | -0.12 | |
| direction | H10 V2 all tickers | 6 | 1 | 10 | 3 / 3 | +0.00 | +0.20 | |
| direction | H13 checklist v2 (>= 4 of 5) | 27 | 1 | 134 | 37 / 47 | -0.07 | -0.05 | |
| direction | H11 GV-A M1 + V2 | 2 | 0 | 2 | 0 / 0 | +0.00 | +0.00 | |
| direction (options flow) | F1 options flow (P1 day after) | 19 | 13 | 380 | 112 / 126 | -0.04 |  | |
| direction (options flow) | F3 options flow (P1 day after) | 18 | 7 | 360 | 116 / 125 | -0.03 |  | |
| paper option P&L | paper RC | 8 | 3 | 14 |  | | | -0.51 |
| paper option P&L | paper P4mf | 10 | 2 | 126 |  | | | -8.57 |
| paper option P&L | paper P6m | 6 | 2 | 19 |  | | | +7.73 |
| paper option P&L | paper STC | 9 | 2 | 27 |  | | | -9.44 |
| paper option P&L | paper P0c1 | 7 | 1 | 29 |  | | | -6.82 |
| paper option P&L | paper P0f9 | 2 | 1 | 3 |  | | | +2.51 |
| paper option P&L | paper P10f | 10 | 1 | 126 |  | | | -11.54 |
| paper option P&L | paper P12a | 4 | 1 | 10 |  | | | +5.07 |
| paper option P&L | paper P1mf | 11 | 1 | 128 |  | | | -11.54 |
| paper option P&L | paper P2mf | 10 | 1 | 126 |  | | | -11.54 |
| paper option P&L | paper P3 | 5 | 1 | 9 |  | | | -14.72 |
| paper option P&L | paper P3mf | 10 | 1 | 126 |  | | | -13.85 |
| paper option P&L | paper P4c1 | 7 | 1 | 29 |  | | | -6.74 |
| paper option P&L | paper P4gf | 3 | 1 | 38 |  | | | -3.79 |
| paper option P&L | paper P4mgw | 2 | 1 | 23 |  | | | -3.64 |
| paper option P&L | paper P4mw | 8 | 1 | 58 |  | | | -11.41 |
| paper option P&L | paper P5c1 | 7 | 1 | 29 |  | | | -6.06 |
| paper option P&L | paper P5c2 | 7 | 1 | 37 |  | | | -8.32 |
| paper option P&L | paper P5f | 12 | 1 | 129 |  | | | -6.93 |
| paper option P&L | paper P5mf | 11 | 1 | 128 |  | | | -15.33 |
| paper option P&L | paper P6 | 7 | 1 | 22 |  | | | +6.37 |
| paper option P&L | paper P6mg | 1 | 1 | 5 |  | | | +16.09 |
| paper option P&L | paper P7mf | 10 | 1 | 126 |  | | | -11.94 |
| paper option P&L | paper P8 | 4 | 1 | 7 |  | | | -18.20 |
| paper option P&L | paper P9f | 10 | 1 | 126 |  | | | -7.43 |
| paper option P&L | paper ST_dcb | 3 | 1 | 4 |  | | | -2.31 |
| paper option P&L | paper ST_dch | 5 | 1 | 14 |  | | | -1.81 |
| paper option P&L | paper ST_mom1 | 3 | 1 | 6 |  | | | +5.87 |
| paper option P&L | paper P0 | 5 | 0 | 9 |  | | | -14.56 |
| paper option P&L | paper P0c2 | 8 | 0 | 38 |  | | | -6.56 |
| paper option P&L | paper P0c3 | 4 | 0 | 15 |  | | | -6.04 |
| paper option P&L | paper P0f | 12 | 0 | 133 |  | | | -2.09 |
| paper option P&L | paper P0g | 1 | 0 | 3 |  | | | -9.93 |
| paper option P&L | paper P0gf | 3 | 0 | 38 |  | | | -2.80 |
| paper option P&L | paper P0gw | 2 | 0 | 23 |  | | | +3.31 |
| paper option P&L | paper P0w | 10 | 0 | 62 |  | | | -3.54 |
| paper option P&L | paper P1 | 5 | 0 | 9 |  | | | -14.56 |
| paper option P&L | paper P10 | 3 | 0 | 5 |  | | | -25.71 |
| paper option P&L | paper P10c1 | 7 | 0 | 29 |  | | | -8.03 |
| paper option P&L | paper P10c2 | 7 | 0 | 37 |  | | | -13.25 |
| paper option P&L | paper P10c3 | 4 | 0 | 15 |  | | | -11.79 |
| paper option P&L | paper P10g | 1 | 0 | 3 |  | | | -37.60 |
| paper option P&L | paper P10gf | 3 | 0 | 38 |  | | | -15.93 |
| paper option P&L | paper P10gw | 2 | 0 | 23 |  | | | -4.57 |
| paper option P&L | paper P10w | 8 | 0 | 58 |  | | | -10.83 |
| paper option P&L | paper P11 | 1 | 0 | 1 |  | | | -12.06 |
| paper option P&L | paper P12b | 4 | 0 | 10 |  | | | +3.58 |
| paper option P&L | paper P12c | 4 | 0 | 10 |  | | | +3.58 |
| paper option P&L | paper P1f | 13 | 0 | 135 |  | | | -2.13 |
| paper option P&L | paper P1m | 3 | 0 | 5 |  | | | -25.71 |
| paper option P&L | paper P1mw | 8 | 0 | 58 |  | | | -10.83 |
| paper option P&L | paper P1w | 10 | 0 | 62 |  | | | -3.54 |
| paper option P&L | paper P2 | 5 | 0 | 9 |  | | | -14.56 |
| paper option P&L | paper P2f | 12 | 0 | 133 |  | | | -2.05 |
| paper option P&L | paper P2g | 1 | 0 | 3 |  | | | -9.93 |
| paper option P&L | paper P2gf | 3 | 0 | 38 |  | | | -2.80 |
| paper option P&L | paper P2gw | 2 | 0 | 23 |  | | | +3.31 |
| paper option P&L | paper P2m | 3 | 0 | 5 |  | | | -25.71 |
| paper option P&L | paper P2mg | 1 | 0 | 3 |  | | | -37.60 |
| paper option P&L | paper P2mgf | 3 | 0 | 38 |  | | | -15.93 |
| paper option P&L | paper P2mgw | 2 | 0 | 23 |  | | | -4.57 |
| paper option P&L | paper P2mw | 8 | 0 | 58 |  | | | -10.83 |
| paper option P&L | paper P2w | 10 | 0 | 62 |  | | | -3.54 |
| paper option P&L | paper P3f | 12 | 0 | 133 |  | | | -5.56 |
| paper option P&L | paper P3g | 1 | 0 | 3 |  | | | -11.78 |
| paper option P&L | paper P3gf | 3 | 0 | 38 |  | | | -7.19 |
| paper option P&L | paper P3gw | 2 | 0 | 23 |  | | | +3.82 |
| paper option P&L | paper P3m | 3 | 0 | 5 |  | | | -25.71 |
| paper option P&L | paper P3mg | 1 | 0 | 3 |  | | | -37.60 |
| paper option P&L | paper P3mgf | 3 | 0 | 38 |  | | | -18.59 |
| paper option P&L | paper P3mgw | 2 | 0 | 23 |  | | | -4.67 |
| paper option P&L | paper P3mw | 8 | 0 | 58 |  | | | -15.56 |
| paper option P&L | paper P3w | 10 | 0 | 62 |  | | | -5.31 |
| paper option P&L | paper P4 | 5 | 0 | 9 |  | | | -14.56 |
| paper option P&L | paper P4c2 | 7 | 0 | 37 |  | | | -6.74 |
| paper option P&L | paper P4c3 | 4 | 0 | 15 |  | | | -6.04 |
| paper option P&L | paper P4f | 11 | 0 | 127 |  | | | -1.77 |
| paper option P&L | paper P4g | 1 | 0 | 3 |  | | | -9.93 |
| paper option P&L | paper P4gw | 2 | 0 | 23 |  | | | +2.15 |
| paper option P&L | paper P4m | 3 | 0 | 5 |  | | | -25.71 |
| paper option P&L | paper P4mg | 1 | 0 | 3 |  | | | -37.60 |
| paper option P&L | paper P4mgf | 3 | 0 | 38 |  | | | -15.48 |
| paper option P&L | paper P4w | 8 | 0 | 58 |  | | | -5.81 |
| paper option P&L | paper P5 | 5 | 0 | 9 |  | | | -39.77 |
| paper option P&L | paper P5c3 | 4 | 0 | 15 |  | | | -11.53 |
| paper option P&L | paper P5m | 3 | 0 | 5 |  | | | -25.71 |
| paper option P&L | paper P5mw | 8 | 0 | 58 |  | | | -20.98 |
| paper option P&L | paper P5w | 8 | 0 | 58 |  | | | -6.41 |
| paper option P&L | paper P6g | 1 | 0 | 5 |  | | | +14.69 |
| paper option P&L | paper P7 | 4 | 0 | 7 |  | | | -18.03 |
| paper option P&L | paper P7f | 12 | 0 | 133 |  | | | -2.09 |
| paper option P&L | paper P7g | 1 | 0 | 3 |  | | | -9.93 |
| paper option P&L | paper P7gf | 3 | 0 | 38 |  | | | -2.80 |
| paper option P&L | paper P7gw | 2 | 0 | 23 |  | | | +3.31 |
| paper option P&L | paper P7m | 3 | 0 | 5 |  | | | -25.71 |
| paper option P&L | paper P7mg | 1 | 0 | 3 |  | | | -37.60 |
| paper option P&L | paper P7mgf | 3 | 0 | 38 |  | | | -17.26 |
| paper option P&L | paper P7mgw | 2 | 0 | 23 |  | | | -4.57 |
| paper option P&L | paper P7mw | 8 | 0 | 58 |  | | | -10.83 |
| paper option P&L | paper P7w | 10 | 0 | 62 |  | | | -3.54 |
| paper option P&L | paper P8f | 10 | 0 | 126 |  | | | -6.76 |
| paper option P&L | paper P8g | 1 | 0 | 3 |  | | | -13.76 |
| paper option P&L | paper P8gf | 3 | 0 | 38 |  | | | -9.83 |
| paper option P&L | paper P8gw | 2 | 0 | 23 |  | | | -1.43 |
| paper option P&L | paper P8w | 10 | 0 | 62 |  | | | -8.73 |
| paper option P&L | paper P9 | 3 | 0 | 5 |  | | | -11.50 |
| paper option P&L | paper P9g | 1 | 0 | 3 |  | | | -12.34 |
| paper option P&L | paper P9gf | 3 | 0 | 38 |  | | | -11.29 |
| paper option P&L | paper P9gw | 2 | 0 | 23 |  | | | -1.49 |
| paper option P&L | paper P9w | 10 | 0 | 62 |  | | | -7.74 |
| paper option P&L | paper ST1 | 11 | 0 | 36 |  | | | -5.60 |
| paper option P&L | paper ST2 | 9 | 0 | 19 |  | | | -6.09 |
| paper option P&L | paper STP0 | 5 | 0 | 13 |  | | | +0.54 |
| paper option P&L | paper STP1 | 5 | 0 | 13 |  | | | +0.54 |
| paper option P&L | paper STP10 | 2 | 0 | 5 |  | | | +0.00 |
| paper option P&L | paper STP11 | 5 | 0 | 13 |  | | | -2.20 |
| paper option P&L | paper STP12a | 5 | 0 | 13 |  | | | +0.54 |
| paper option P&L | paper STP12b | 5 | 0 | 13 |  | | | +0.54 |
| paper option P&L | paper STP12c | 5 | 0 | 13 |  | | | +0.54 |
| paper option P&L | paper STP1m | 2 | 0 | 5 |  | | | +0.00 |
| paper option P&L | paper STP2 | 5 | 0 | 13 |  | | | +0.54 |
| paper option P&L | paper STP2m | 2 | 0 | 5 |  | | | +0.00 |
| paper option P&L | paper STP3 | 5 | 0 | 13 |  | | | +0.54 |
| paper option P&L | paper STP3m | 2 | 0 | 5 |  | | | +0.00 |
| paper option P&L | paper STP4 | 1 | 0 | 2 |  | | | +19.91 |
| paper option P&L | paper STP5 | 1 | 0 | 2 |  | | | +19.91 |
| paper option P&L | paper STP7 | 5 | 0 | 13 |  | | | +0.54 |
| paper option P&L | paper STP7m | 2 | 0 | 5 |  | | | +0.00 |
| paper option P&L | paper STP8 | 5 | 0 | 13 |  | | | +0.27 |
| paper option P&L | paper STP9 | 5 | 0 | 13 |  | | | -3.68 |
| paper option P&L | paper ST_dfb | 1 | 0 | 2 |  | | | -30.20 |
| paper option P&L | paper ST_hiatr | 6 | 0 | 12 |  | | | -6.54 |
| paper option P&L | paper ST_mom2 | 3 | 0 | 5 |  | | | +4.77 |
| paper option P&L | paper ST_s70 | 7 | 0 | 16 |  | | | -2.51 |
| paper option P&L | paper ST_s85 | 7 | 0 | 15 |  | | | -2.07 |
| paper option P&L | paper ST_s92 | 4 | 0 | 7 |  | | | -11.87 |
| paper option P&L | paper ST_su70 | 6 | 0 | 14 |  | | | -1.30 |
| paper option P&L | paper ST_t0945 | 2 | 0 | 3 |  | | | -10.89 |
| paper option P&L | paper ST_t1030 | 2 | 0 | 4 |  | | | +3.66 |
| paper option P&L | paper ST_t1130 | 6 | 0 | 13 |  | | | -3.22 |
| shares net % | H16 pullback limit (filled) | 20 | 8 | 50 |  | | | +0.23 |
| shares net % | H18 RSI(2) 5-day (by signal date) | 12 | 6 | 42 |  | | | +0.82 |
| shares net % | H14 picks (descriptive) | 22 | 3 | 106 |  | | | -0.23 |
| shares net % | H17 compression at a level | 22 | 3 | 110 |  | | | +0.03 |
| shares net % | H15 (H13 picks) | 22 | 1 | 110 |  | | | -0.31 |
| shares net % | OLD top 5 (descriptive) | 22 | 1 | 110 |  | | | -0.31 |

## Day by day (winner in bold)

| date | category | stream | n | P1 right / wrong | P1 net / signal | P2 net / signal (scored) | paper mean ret % | picks |
|---|---|---|---|---|---|---|---|---|
| 2026-12-31 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 1 / 2 | -0.20 | pending | | MSTR-C RKLB-C MCD-P GOOG-C MRNA-P |
| 2026-12-31 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 0 / 3 | -0.60 | pending | | MCD-P GOOG-C MSTR-C RKLB-C HOOD-C |
| 2026-12-31 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 0 / 3 | -0.60 | pending | | MSTR-C RKLB-C MCD-P GOOG-C HOOD-C |
| 2026-12-31 | direction | H7 top5 not moved > +0.5 % | 4 | 2 / 1 | +0.25 | pending | | MRK-P RKLB-C KLAC-P SMCI-P |
| 2026-12-31 | direction | H8 top5 1H orange/red | 1 | 0 / 0 | +0.00 | pending | | MRK-P |
| 2026-12-31 | direction | OLD top5 (all) | 5 | 3 / 1 | +0.40 | pending | | MRK-P MRNA-P RKLB-C KLAC-P SMCI-P |
| 2026-12-31 | direction | **random same-side control** | 5 | 3 / 0 | +0.60 | pending | | MRNA-P ARM-P ABBV-P SHOP-P GILD-P |
| 2026-12-31 | direction (options flow) | F1 options flow (P1 day after) | 20 | 6 / 9 | -0.15 | n/a | | COIN-L MSTR-L CRM-L HOOD-L NVDA-L APH-L MRNA-L SPCX-L NFLX-L SMCI-L CSCO-S BA-S PLTR-S AMZN-S MS-S CRWV-S ACN-S XOM-S INTC-S RKLB-S |
| 2026-12-31 | direction (options flow) | **F3 options flow (P1 day after)** | 20 | 8 / 7 | +0.05 | n/a | | CSCO-S GILD-S LRCX-S SHOP-S SPCX-S IBM-S INTC-S GLW-S MRNA-S NFLX-S APH-L NBIS-L NKE-L RKLB-L NOW-L HOOD-L NXPI-L BA-L SMCI-L GOOG-L |
| 2026-12-31 | paper | paper P0w | 3 | | | | +2.31 | CRWV-d30 CRWV-ATM ARM-ATM |
| 2026-12-31 | paper | paper P1w | 3 | | | | +2.31 | CRWV-d30 CRWV-ATM ARM-ATM |
| 2026-12-31 | paper | paper P2w | 3 | | | | +2.31 | CRWV-d30 CRWV-ATM ARM-ATM |
| 2026-12-31 | paper | paper P3w | 3 | | | | +3.06 | CRWV-d30 ARM-ATM CRWV-ATM |
| 2026-12-31 | paper | paper P6 | 3 | | | | +2.31 | CRWV-d30 CRWV-ATM ARM-ATM |
| 2026-12-31 | paper | paper P7w | 3 | | | | +2.31 | CRWV-d30 CRWV-ATM ARM-ATM |
| 2026-12-31 | paper | paper P8w | 3 | | | |  | CRWV-ATM CRWV-d30 ARM-ATM |
| 2026-12-31 | paper | paper P9w | 3 | | | |  | CRWV-ATM CRWV-d30 ARM-ATM |
| 2026-12-31 | paper | **paper RC** | 2 | | | | +16.93 | HOOD-d30 HOOD-ATM |
| 2026-12-31 | paper | paper ST1 | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper ST2 | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper STC | 2 | | | | -11.78 | MU-ATM MU-d30 |
| 2026-12-31 | paper | paper STP0 | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper STP1 | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper STP11 | 2 | | | | -9.90 | QCOM-ATM NXPI-ATM |
| 2026-12-31 | paper | paper STP12a | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper STP12b | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper STP12c | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper STP2 | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper STP3 | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper STP7 | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper STP8 | 2 | | | | -24.95 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper STP9 | 2 | | | | -23.92 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper ST_dcb | 1 | | | | -14.12 | QCOM-ATM |
| 2026-12-31 | paper | paper ST_hiatr | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper ST_s70 | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper ST_s85 | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper ST_s92 | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper ST_su70 | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | paper | paper ST_t1130 | 2 | | | | -12.61 | NXPI-ATM QCOM-ATM |
| 2026-12-31 | shares | H14 picks (descriptive) | 5 | | | | -0.40 | MSTR-C RKLB-C MCD-P GOOG-C HOOD-C |
| 2026-12-31 | shares | H15 (H13 picks) | 5 | | | | -0.01 | MSTR-C RKLB-C MCD-P GOOG-C MRNA-P |
| 2026-12-31 | shares | H16 pullback limit (filled) | 2 | | | | -1.08 | MSTR-C MCD-P |
| 2026-12-31 | shares | H17 compression at a level | 5 | | | | +0.48 | NVDA-S MRK-S GILD-S ABBV-S GOOG-S |
| 2026-12-31 | shares | **OLD top 5 (descriptive)** | 5 | | | | +0.52 | MRK-P MRNA-P RKLB-C KLAC-P SMCI-P |
| 2026-12-30 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 0 / 2 | -0.40 | -0.40 (5) | | NOW-C NKE-P GLW-C BKNG-C C-P |
| 2026-12-30 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 0 / 2 | -0.40 | -0.80 (5) | | BKNG-C C-P HOOD-C AMZN-C SHOP-C |
| 2026-12-30 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 0 / 3 | -0.60 | -0.40 (5) | | NOW-C NKE-P GLW-C HOOD-C TJX-P |
| 2026-12-30 | direction | H7 top5 not moved > +0.5 % | 2 | 0 / 0 | +0.00 | +0.50 (2) | | MS-P C-P |
| 2026-12-30 | direction | H8 top5 1H orange/red | 2 | 0 / 0 | +0.00 | +0.50 (2) | | NKE-P C-P |
| 2026-12-30 | direction | OLD top5 (all) | 5 | 0 / 1 | -0.20 | +0.20 (5) | | ACN-C MS-P IBM-C NKE-P C-P |
| 2026-12-30 | direction | **random same-side control** | 5 | 2 / 1 | +0.20 | +0.20 (5) | | BKNG-P CSCO-C PLTR-P MRNA-C LRCX-P |
| 2026-12-30 | direction (options flow) | F1 options flow (P1 day after) | 20 | 3 / 8 | -0.25 | n/a | | MSTR-L RKLB-L HOOD-L SPCX-L GOOG-L NBIS-L GLW-L NFLX-L ORCL-L SMCI-L CSCO-S ANET-S PLTR-S BA-S MS-S NXPI-S XOM-S ABBV-S GILD-S AMZN-S |
| 2026-12-30 | direction (options flow) | **F3 options flow (P1 day after)** | 20 | 7 / 5 | +0.10 | n/a | | APH-S NBIS-S MSTR-S NXPI-S NOW-S NKE-S CRWV-S GOOG-S COHR-S NFLX-S CSCO-L GILD-L RKLB-L VRT-L C-L INTC-L SMCI-L UBER-L ABBV-L KLAC-L |
| 2026-12-30 | paper | paper P0f | 1 | | | | +16.08 | INTC-ATM |
| 2026-12-30 | paper | **paper P0f9** | 1 | | | | +16.22 | INTC-ATM |
| 2026-12-30 | paper | paper P12a | 1 | | | | +16.08 | INTC-ATM |
| 2026-12-30 | paper | paper P12b | 1 | | | | +16.08 | INTC-ATM |
| 2026-12-30 | paper | paper P12c | 1 | | | | +16.08 | INTC-ATM |
| 2026-12-30 | paper | paper P1f | 1 | | | | +16.08 | INTC-ATM |
| 2026-12-30 | paper | paper P2f | 1 | | | | +16.08 | INTC-ATM |
| 2026-12-30 | paper | paper P3f | 1 | | | | +16.08 | INTC-ATM |
| 2026-12-30 | paper | paper P4f | 1 | | | | +16.08 | INTC-ATM |
| 2026-12-30 | paper | paper P5f | 1 | | | | +16.08 | INTC-ATM |
| 2026-12-30 | paper | paper P7f | 1 | | | | +16.08 | INTC-ATM |
| 2026-12-30 | paper | paper RC | 2 | | | | -1.39 | NVDA-ATM NVDA-d30 |
| 2026-12-30 | paper | paper ST1 | 4 | | | | -7.18 | AMD-ATM AMD-d30 TER-ATM TER-d30 |
| 2026-12-30 | paper | paper STC | 5 | | | | -7.57 | AAPL-ATM ANET-ATM NEE-d30 META-ATM META-d30 |
| 2026-12-30 | paper | paper ST_dch | 5 | | | | -7.00 | ETN-ATM AMD-ATM AMD-d30 TER-ATM TER-d30 |
| 2026-12-30 | paper | paper ST_mom1 | 2 | | | | -2.02 | ETN-ATM COHR-ATM |
| 2026-12-30 | paper | paper ST_s70 | 2 | | | | -11.02 | TER-ATM TER-d30 |
| 2026-12-30 | paper | paper ST_s85 | 2 | | | | -11.02 | TER-ATM TER-d30 |
| 2026-12-30 | paper | paper ST_t1130 | 2 | | | | -11.02 | TER-ATM TER-d30 |
| 2026-12-30 | shares | H14 picks (descriptive) | 5 | | | | +0.07 | NOW-C NKE-P GLW-C HOOD-C TJX-P |
| 2026-12-30 | shares | H15 (H13 picks) | 5 | | | | +0.06 | NOW-C NKE-P GLW-C BKNG-C C-P |
| 2026-12-30 | shares | H16 pullback limit (filled) | 1 | | | | +0.43 | C-P |
| 2026-12-30 | shares | **H17 compression at a level** | 5 | | | | +1.68 | APH-S RKLB-S CRWV-S NXPI-L ARM-S |
| 2026-12-30 | shares | OLD top 5 (descriptive) | 5 | | | | +0.19 | ACN-C MS-P IBM-C NKE-P C-P |
| 2026-12-29 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 1 / 0 | +0.20 | -0.20 (5) | | ADBE-P BA-C MRNA-C NOW-P MS-C |
| 2026-12-29 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 1 / 0 | +0.20 | +0.00 (5) | | MS-C BKNG-P C-C AMZN-P GILD-P |
| 2026-12-29 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 0 / 0 | +0.00 | -0.20 (5) | | ADBE-P BA-C NOW-P AMZN-P GILD-P |
| 2026-12-29 | direction | **H7 top5 not moved > +0.5 %** | 2 | 1 / 0 | +0.50 | +1.00 (2) | | CRWD-C NFLX-P |
| 2026-12-29 | direction | H8 top5 1H orange/red | 1 | 0 / 0 | +0.00 | +1.00 (1) | | CRWD-C |
| 2026-12-29 | direction | OLD top5 (all) | 5 | 1 / 1 | +0.00 | +0.00 (5) | | CRWD-C NFLX-P NBIS-C ADBE-P NKE-C |
| 2026-12-29 | direction | random same-side control | 5 | 1 / 0 | +0.20 | -0.20 (5) | | ANET-P QCOM-C PLTR-C NOW-P ACN-P |
| 2026-12-29 | paper | paper ST1 | 2 | | | | +4.56 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper ST2 | 2 | | | | +4.56 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper STC | 2 | | | | -3.78 | COST-d30 AMD-ATM |
| 2026-12-29 | paper | paper STP0 | 2 | | | | +19.91 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper STP1 | 2 | | | | +19.91 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper STP11 | 2 | | | | +20.36 | HOOD-d30 HOOD-ATM |
| 2026-12-29 | paper | paper STP12a | 2 | | | | +19.91 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper STP12b | 2 | | | | +19.91 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper STP12c | 2 | | | | +19.91 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper STP2 | 2 | | | | +19.91 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper STP3 | 2 | | | | +19.91 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper STP4 | 2 | | | | +19.91 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper STP5 | 2 | | | | +19.91 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper STP7 | 2 | | | | +19.91 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper STP8 | 2 | | | |  | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper STP9 | 2 | | | |  | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | **paper ST_dch** | 2 | | | | +20.84 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper ST_hiatr | 2 | | | | +4.56 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | **paper ST_mom1** | 2 | | | | +20.84 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper ST_mom2 | 2 | | | | +19.91 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper ST_s70 | 2 | | | | +19.91 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper ST_s85 | 2 | | | | +19.91 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper ST_su70 | 2 | | | | +19.91 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper ST_t1030 | 2 | | | | +19.91 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | paper | paper ST_t1130 | 2 | | | | +4.56 | HOOD-ATM HOOD-d30 |
| 2026-12-29 | shares | H14 picks (descriptive) | 5 | | | | -0.07 | ADBE-P BA-C NOW-P AMZN-P GILD-P |
| 2026-12-29 | shares | **H15 (H13 picks)** | 5 | | | | +0.65 | ADBE-P BA-C MRNA-C NOW-P MS-C |
| 2026-12-29 | shares | H17 compression at a level | 5 | | | | -0.60 | NVDA-L MS-L APH-L SPCX-S GILD-L |
| 2026-12-29 | shares | OLD top 5 (descriptive) | 5 | | | | -0.03 | CRWD-C NFLX-P NBIS-C ADBE-P NKE-C |
| 2026-12-28 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 1 / 0 | +0.20 | +0.00 (5) | | MRNA-P HPE-P SPCX-P AMZN-P COIN-P |
| 2026-12-28 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 1 / 1 | +0.00 | -0.20 (5) | | HPE-P AMZN-P SPCX-P ABBV-C CRWV-P |
| 2026-12-28 | direction | **H14 v2 step 3 x2 (>= 5 of 6)** | 5 | 2 / 0 | +0.40 | +0.00 (5) | | MRNA-P HPE-P SPCX-P AMZN-P HOOD-P |
| 2026-12-28 | direction | H7 top5 not moved > +0.5 % | 3 | 0 / 0 | +0.00 | +0.33 (3) | | ABBV-C COHR-P AMZN-P |
| 2026-12-28 | direction | H8 top5 1H orange/red | 2 | 0 / 0 | +0.00 | -1.00 (2) | | MRNA-P ORCL-P |
| 2026-12-28 | direction | OLD top5 (all) | 5 | 0 / 0 | +0.00 | -0.20 (5) | | ABBV-C MRNA-P ORCL-P COHR-P AMZN-P |
| 2026-12-28 | direction | random same-side control | 5 | 1 / 0 | +0.20 | +0.20 (5) | | ADBE-C PLTR-P ANET-P SMCI-C LRCX-C |
| 2026-12-28 | direction (options flow) | **F1 options flow (P1 day after)** | 20 | 1 / 1 | +0.00 | n/a | | MSTR-L SMCI-L ADBE-L COIN-L HOOD-L MRNA-L NVDA-L COHR-L QCOM-L NFLX-L AMZN-S ABBV-S CSCO-S CRWD-S PLTR-S NXPI-S ANET-S ARM-S BA-S MCD-S |
| 2026-12-28 | direction (options flow) | F3 options flow (P1 day after) | 20 | 2 / 3 | -0.05 | n/a | | TJX-S GILD-S CRWD-S MRK-S C-S VRT-S NKE-S LRCX-S ANET-S NVDA-S CRWV-L COHR-L MRNA-L NBIS-L KLAC-L MSTR-L QCOM-L GLW-L RKLB-L ARM-L |
| 2026-12-28 | paper | paper RC | 1 | | | | -20.87 | COIN-ATM |
| 2026-12-28 | paper | **paper STC** | 1 | | | | -7.13 | SMCI-ATM |
| 2026-12-28 | shares | **H14 picks (descriptive)** | 5 | | | | -0.44 | MRNA-P HPE-P SPCX-P AMZN-P HOOD-P |
| 2026-12-28 | shares | H15 (H13 picks) | 5 | | | | -0.49 | MRNA-P HPE-P SPCX-P AMZN-P COIN-P |
| 2026-12-28 | shares | H17 compression at a level | 5 | | | | -0.54 | ARM-S CRWV-L ANET-L NXPI-L IBM-L |
| 2026-12-28 | shares | OLD top 5 (descriptive) | 5 | | | | -0.59 | ABBV-C MRNA-P ORCL-P COHR-P AMZN-P |
| 2026-12-24 | direction | **H11 GV-B M1 + VT** | 3 | 3 / 0 | +1.00 | +1.00 (3) | | COIN-C HOOD-C MSTR-C |
| 2026-12-24 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 1 / 1 | +0.00 | -0.40 (5) | | COHR-C ADBE-C MS-C GOOG-C COIN-C |
| 2026-12-24 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 1 / 3 | -0.40 | -0.80 (5) | | COHR-C GOOG-C NBIS-C LRCX-C COIN-C |
| 2026-12-24 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 0 / 1 | -0.20 | -0.20 (5) | | COHR-C ADBE-C MS-C GOOG-C XOM-P |
| 2026-12-24 | direction | H7 top5 not moved > +0.5 % | 3 | 1 / 0 | +0.33 | -0.33 (3) | | COIN-C MS-C GOOG-C |
| 2026-12-24 | direction | H8 top5 1H orange/red | 3 | 0 / 0 | +0.00 | +0.00 (3) | | ADBE-C MS-C GOOG-C |
| 2026-12-24 | direction | H9 SPY against the gap (+/-0.5 %) | 1 | 0 / 1 | -1.00 | pending | | SPY-S gap +0.29% 13:00 -0.39% |
| 2026-12-24 | direction | OLD top5 (all) | 5 | 1 / 1 | +0.00 | -0.40 (5) | | COIN-C COHR-C ADBE-C MS-C GOOG-C |
| 2026-12-24 | direction | random same-side control | 5 | 0 / 1 | -0.20 | -0.40 (5) | | NOW-C ORCL-C PLTR-C AMZN-C BA-P |
| 2026-12-24 | direction (options flow) | **F1 options flow (P1 day after)** | 20 | 4 / 3 | +0.05 | n/a | | MRNA-L MSTR-L COIN-L SMCI-L MRVL-L NBIS-L NVDA-L RKLB-L NFLX-L SPCX-L ANET-S BA-S CSCO-S PLTR-S UBER-S ADBE-S CRM-S SHOP-S AMZN-S MCD-S |
| 2026-12-24 | direction (options flow) | F3 options flow (P1 day after) | 20 | 4 / 6 | -0.10 | n/a | | KLAC-S MRNA-S HPE-S CRWV-S ARM-S IBM-S NBIS-S COIN-S APH-S NFLX-S CSCO-L MRK-L SMCI-L CRWD-L GILD-L ANET-L LRCX-L COHR-L TJX-L C-L |
| 2026-12-24 | paper | **paper RC** | 2 | | | | +27.06 | MSTR-ATM MSTR-d30 |
| 2026-12-24 | paper | paper ST1 | 4 | | | | -2.04 | COIN-ATM COIN-d30 BE-ATM BE-d30 |
| 2026-12-24 | paper | paper ST2 | 2 | | | | -3.79 | COIN-ATM COIN-d30 |
| 2026-12-24 | paper | paper STC | 3 | | | | -8.36 | CRWD-ATM AVGO-ATM QCOM-ATM |
| 2026-12-24 | paper | paper STP0 | 4 | | | | -2.23 | COIN-ATM COIN-d30 BE-ATM BE-d30 |
| 2026-12-24 | paper | paper STP1 | 4 | | | | -2.23 | COIN-ATM COIN-d30 BE-ATM BE-d30 |
| 2026-12-24 | paper | paper STP11 | 4 | | | | -4.76 | COIN-ATM COIN-d30 BE-ATM BE-d30 |
| 2026-12-24 | paper | paper STP12a | 4 | | | | -2.23 | COIN-ATM COIN-d30 BE-ATM BE-d30 |
| 2026-12-24 | paper | paper STP12b | 4 | | | | -2.23 | COIN-ATM COIN-d30 BE-ATM BE-d30 |
| 2026-12-24 | paper | paper STP12c | 4 | | | | -2.23 | COIN-ATM COIN-d30 BE-ATM BE-d30 |
| 2026-12-24 | paper | paper STP2 | 4 | | | | -2.23 | COIN-ATM COIN-d30 BE-ATM BE-d30 |
| 2026-12-24 | paper | paper STP3 | 4 | | | | -2.23 | COIN-ATM COIN-d30 BE-ATM BE-d30 |
| 2026-12-24 | paper | paper STP7 | 4 | | | | -2.23 | COIN-ATM COIN-d30 BE-ATM BE-d30 |
| 2026-12-24 | paper | paper STP8 | 4 | | | |  | COIN-ATM COIN-d30 BE-ATM BE-d30 |
| 2026-12-24 | paper | paper STP9 | 4 | | | |  | COIN-ATM COIN-d30 BE-ATM BE-d30 |
| 2026-12-24 | paper | paper ST_dch | 2 | | | | -0.29 | BE-ATM BE-d30 |
| 2026-12-24 | paper | paper ST_hiatr | 2 | | | | -3.79 | COIN-ATM COIN-d30 |
| 2026-12-24 | paper | paper ST_s70 | 4 | | | | -2.23 | COIN-ATM COIN-d30 BE-ATM BE-d30 |
| 2026-12-24 | paper | paper ST_s85 | 4 | | | | -2.23 | COIN-ATM COIN-d30 BE-ATM BE-d30 |
| 2026-12-24 | paper | paper ST_s92 | 2 | | | | -3.79 | COIN-ATM COIN-d30 |
| 2026-12-24 | paper | paper ST_su70 | 4 | | | | -2.23 | COIN-ATM COIN-d30 BE-ATM BE-d30 |
| 2026-12-24 | paper | paper ST_t0945 | 2 | | | | -3.79 | COIN-ATM COIN-d30 |
| 2026-12-24 | paper | paper ST_t1130 | 2 | | | | -0.29 | BE-ATM BE-d30 |
| 2026-12-24 | shares | H14 picks (descriptive) | 5 | | | | -0.19 | COHR-C ADBE-C MS-C GOOG-C XOM-P |
| 2026-12-24 | shares | H15 (H13 picks) | 5 | | | | -0.04 | COHR-C ADBE-C MS-C GOOG-C COIN-C |
| 2026-12-24 | shares | H16 pullback limit (filled) | 1 | | | | +0.25 | MS-C |
| 2026-12-24 | shares | **H17 compression at a level** | 5 | | | | +0.59 | APH-S CSCO-S BA-L LRCX-S KLAC-S |
| 2026-12-24 | shares | OLD top 5 (descriptive) | 5 | | | | -0.04 | COIN-C COHR-C ADBE-C MS-C GOOG-C |
| 2026-12-23 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 2 / 2 | +0.00 | +0.40 (5) | | BE-C TJX-C NBIS-C RKLB-C CRWD-C |
| 2026-12-23 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 3 / 1 | +0.40 | +0.80 (5) | | CRM-C NBIS-C BE-C VRT-C CRWD-C |
| 2026-12-23 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 1 / 0 | +0.20 | +0.20 (5) | | BE-C TJX-C NOW-C CRM-C BA-P |
| 2026-12-23 | direction | H7 top5 not moved > +0.5 % | 3 | 0 / 0 | +0.00 | +0.33 (3) | | NKE-C TJX-C MS-C |
| 2026-12-23 | direction | **H8 top5 1H orange/red** | 2 | 1 / 0 | +0.50 | +1.00 (2) | | BE-C NKE-C |
| 2026-12-23 | direction | OLD top5 (all) | 5 | 1 / 1 | +0.00 | +0.60 (5) | | NBIS-C BE-C NKE-C TJX-C MS-C |
| 2026-12-23 | direction | random same-side control | 5 | 1 / 1 | +0.00 | +0.40 (5) | | VRT-P NOW-C APH-C NKE-C NXPI-C |
| 2026-12-23 | direction (options flow) | **F1 options flow (P1 day after)** | 20 | 3 / 3 | +0.00 | n/a | | KLAC-L MSTR-L NXPI-L COIN-L COHR-L LRCX-L XOM-L NVDA-L GLW-L NFLX-L SHOP-S PLTR-S CSCO-S BA-S VRT-S ANET-S GILD-S IBM-S MRK-S ABBV-S |
| 2026-12-23 | direction (options flow) | F3 options flow (P1 day after) | 20 | 1 / 5 | -0.20 | n/a | | COHR-S CSCO-S SMCI-S MRK-S LRCX-S ADBE-S CRM-S SHOP-S CRWV-S ANET-S HPE-L MSTR-L RKLB-L KLAC-L MRVL-L APH-L ABBV-L GILD-L ARM-L GOOG-L |
| 2026-12-23 | paper | paper P0c2 | 1 | | | | -1.64 | NBIS-ATM |
| 2026-12-23 | paper | paper P0f | 6 | | | | -3.19 | MRVL-ATM RKLB-d30 MSTR-d30 MSTR-ATM NBIS-ATM NBIS-d30 |
| 2026-12-23 | paper | paper P0f9 | 2 | | | | -4.34 | MRVL-ATM MSTR-ATM |
| 2026-12-23 | paper | paper P0w | 1 | | | | -2.44 | NBIS-ATM |
| 2026-12-23 | paper | **paper P12a** | 6 | | | | +0.46 | RKLB-d30 MSTR-d30 MSTR-ATM MRVL-ATM NBIS-ATM NBIS-d30 |
| 2026-12-23 | paper | paper P12b | 6 | | | | -2.02 | MSTR-d30 RKLB-d30 MSTR-ATM MRVL-ATM NBIS-ATM NBIS-d30 |
| 2026-12-23 | paper | paper P12c | 6 | | | | -2.02 | MSTR-d30 RKLB-d30 MSTR-ATM MRVL-ATM NBIS-ATM NBIS-d30 |
| 2026-12-23 | paper | paper P1f | 6 | | | | -3.19 | MRVL-ATM RKLB-d30 MSTR-d30 MSTR-ATM NBIS-ATM NBIS-d30 |
| 2026-12-23 | paper | paper P1w | 1 | | | | -2.44 | NBIS-ATM |
| 2026-12-23 | paper | paper P2f | 6 | | | | -3.19 | MRVL-ATM RKLB-d30 MSTR-d30 MSTR-ATM NBIS-ATM NBIS-d30 |
| 2026-12-23 | paper | paper P2w | 1 | | | | -2.44 | NBIS-ATM |
| 2026-12-23 | paper | paper P3f | 6 | | | | -2.02 | MSTR-d30 RKLB-d30 MSTR-ATM MRVL-ATM NBIS-ATM NBIS-d30 |
| 2026-12-23 | paper | paper P3w | 1 | | | | -2.44 | NBIS-ATM |
| 2026-12-23 | paper | paper P7f | 6 | | | | -3.19 | MRVL-ATM RKLB-d30 MSTR-d30 MSTR-ATM NBIS-ATM NBIS-d30 |
| 2026-12-23 | paper | paper P7w | 1 | | | | -2.44 | NBIS-ATM |
| 2026-12-23 | paper | paper P8w | 1 | | | | -7.86 | NBIS-ATM |
| 2026-12-23 | paper | paper P9w | 1 | | | |  | NBIS-ATM |
| 2026-12-23 | paper | paper RC | 2 | | | | -14.89 | GOOG-ATM GOOG-d30 |
| 2026-12-23 | paper | paper ST1 | 1 | | | | -17.08 | BE-ATM |
| 2026-12-23 | paper | paper ST2 | 1 | | | | -17.08 | BE-ATM |
| 2026-12-23 | paper | paper STC | 2 | | | | -23.88 | SMCI-ATM SMCI-d30 |
| 2026-12-23 | paper | paper ST_dcb | 2 | | | | -6.19 | TSLA-ATM TSLA-d30 |
| 2026-12-23 | paper | paper ST_dch | 2 | | | | -28.94 | CRWD-ATM CRWD-d30 |
| 2026-12-23 | paper | paper ST_hiatr | 1 | | | | -17.08 | BE-ATM |
| 2026-12-23 | paper | paper ST_mom1 | 2 | | | | -1.21 | TSLA-ATM TSLA-d30 |
| 2026-12-23 | paper | paper ST_mom2 | 2 | | | | -3.42 | TSLA-ATM TSLA-d30 |
| 2026-12-23 | shares | H14 picks (descriptive) | 5 | | | | -0.49 | BE-C TJX-C NOW-C CRM-C BA-P |
| 2026-12-23 | shares | H15 (H13 picks) | 5 | | | | -0.53 | BE-C TJX-C NBIS-C RKLB-C CRWD-C |
| 2026-12-23 | shares | H16 pullback limit (filled) | 3 | | | | +0.27 | NBIS-C RKLB-C CRWD-C |
| 2026-12-23 | shares | H17 compression at a level | 5 | | | | -0.46 | CRM-S NVDA-S VRT-S ORCL-S NXPI-S |
| 2026-12-23 | shares | **H18 RSI(2) 5-day (by signal date)** | 1 | | | | +6.63 | COIN-- |
| 2026-12-23 | shares | OLD top 5 (descriptive) | 5 | | | | -0.60 | NBIS-C BE-C NKE-C TJX-C MS-C |
| 2026-12-22 | direction | **H11 GV-B M1 + VT** | 15 | 8 / 1 | +0.47 | +0.87 (15) | | ANET-P APH-P BE-P COHR-P GLW-P HPE-P INTC-P KLAC-P LRCX-P NVDA-P NXPI-P ORCL-P QCOM-P SMCI-P VRT-P |
| 2026-12-22 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 2 / 2 | +0.00 | +0.40 (5) | | SMCI-P RKLB-P VRT-P ORCL-P NBIS-P |
| 2026-12-22 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 2 / 0 | +0.40 | -0.40 (5) | | APH-P COIN-P HPE-P HOOD-P SPCX-P |
| 2026-12-22 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 2 / 2 | +0.00 | +0.00 (5) | | SMCI-P RKLB-P VRT-P ORCL-P MRNA-C |
| 2026-12-22 | direction | H7 top5 not moved > +0.5 % | 3 | 1 / 0 | +0.33 | +0.33 (3) | | NVDA-P ORCL-P ABBV-C |
| 2026-12-22 | direction | H8 top5 1H orange/red | 3 | 1 / 0 | +0.33 | +0.33 (3) | | NVDA-P ORCL-P ABBV-C |
| 2026-12-22 | direction | H9 SPY against the gap (+/-0.5 %) | 1 | 0 / 1 | -1.00 | pending | | SPY-L gap -0.36% 13:00 -0.03% |
| 2026-12-22 | direction | OLD top5 (all) | 5 | 2 / 1 | +0.20 | +0.60 (5) | | NVDA-P ORCL-P ABBV-C NBIS-P RKLB-P |
| 2026-12-22 | direction | random same-side control | 5 | 1 / 0 | +0.20 | +0.00 (5) | | NKE-C SPCX-P PLTR-C MCD-P BKNG-P |
| 2026-12-22 | direction (options flow) | **F1 options flow (P1 day after)** | 20 | 3 / 5 | -0.10 | n/a | | UBER-L NFLX-L NKE-L GOOG-L CRM-L NVDA-L NOW-L COIN-L MRK-L NBIS-L ANET-S PLTR-S CSCO-S ABBV-S NXPI-S COHR-S AMZN-S SPCX-S MSTR-S IBM-S |
| 2026-12-22 | direction (options flow) | F3 options flow (P1 day after) | 20 | 3 / 6 | -0.15 | n/a | | BKNG-S HPE-S RKLB-S GILD-S GLW-S MRVL-S MRNA-S ABBV-S CRWD-S MRK-S CRWV-L LRCX-L COHR-L CSCO-L UBER-L SHOP-L NBIS-L CRM-L NOW-L PLTR-L |
| 2026-12-22 | paper | paper P0f | 1 | | | | -17.58 | SMCI-d30 |
| 2026-12-22 | paper | paper P10f | 1 | | | | +16.05 | SMCI-d30 |
| 2026-12-22 | paper | paper P12a | 1 | | | | -3.03 | SMCI-d30 |
| 2026-12-22 | paper | paper P12b | 1 | | | | -3.03 | SMCI-d30 |
| 2026-12-22 | paper | paper P12c | 1 | | | | -3.03 | SMCI-d30 |
| 2026-12-22 | paper | paper P1f | 1 | | | | -17.58 | SMCI-d30 |
| 2026-12-22 | paper | paper P1mf | 1 | | | | +16.05 | SMCI-d30 |
| 2026-12-22 | paper | paper P2f | 1 | | | | -17.58 | SMCI-d30 |
| 2026-12-22 | paper | paper P2mf | 1 | | | | +16.05 | SMCI-d30 |
| 2026-12-22 | paper | paper P3f | 1 | | | | -3.03 | SMCI-d30 |
| 2026-12-22 | paper | paper P3mf | 1 | | | | +16.05 | SMCI-d30 |
| 2026-12-22 | paper | paper P4f | 1 | | | | -17.58 | SMCI-d30 |
| 2026-12-22 | paper | paper P4mf | 1 | | | | +16.05 | SMCI-d30 |
| 2026-12-22 | paper | paper P5f | 1 | | | | -20.00 | SMCI-d30 |
| 2026-12-22 | paper | paper P5mf | 1 | | | | +16.05 | SMCI-d30 |
| 2026-12-22 | paper | paper P7f | 1 | | | | -17.58 | SMCI-d30 |
| 2026-12-22 | paper | paper P7mf | 1 | | | | +16.05 | SMCI-d30 |
| 2026-12-22 | paper | paper P8f | 1 | | | | -20.00 | SMCI-d30 |
| 2026-12-22 | paper | paper P9f | 1 | | | | -18.52 | SMCI-d30 |
| 2026-12-22 | paper | paper RC | 1 | | | | -4.53 | GOOG-ATM |
| 2026-12-22 | paper | paper ST1 | 2 | | | | -12.96 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper ST2 | 2 | | | | -12.96 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper STC | 1 | | | | -5.07 | ANET-ATM |
| 2026-12-22 | paper | paper STP0 | 2 | | | | -12.59 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper STP1 | 2 | | | | -12.59 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper STP10 | 2 | | | |  | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper STP11 | 2 | | | | -10.86 | COIN-d30 COIN-ATM |
| 2026-12-22 | paper | paper STP12a | 2 | | | | -12.59 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper STP12b | 2 | | | | -12.59 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper STP12c | 2 | | | | -12.59 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper STP1m | 2 | | | |  | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper STP2 | 2 | | | | -12.59 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper STP2m | 2 | | | |  | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper STP3 | 2 | | | | -12.59 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper STP3m | 2 | | | |  | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper STP7 | 2 | | | | -12.59 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper STP7m | 2 | | | |  | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper STP8 | 2 | | | |  | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper STP9 | 2 | | | |  | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | **paper ST_dcb** | 1 | | | | +17.26 | COIN-ATM |
| 2026-12-22 | paper | paper ST_hiatr | 2 | | | | -12.96 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper ST_s70 | 2 | | | | -12.59 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper ST_s85 | 2 | | | | -12.59 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper ST_s92 | 2 | | | | -12.59 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper ST_su70 | 2 | | | | -12.59 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper ST_t1030 | 2 | | | | -12.59 | COIN-ATM COIN-d30 |
| 2026-12-22 | paper | paper ST_t1130 | 2 | | | | -14.85 | COIN-ATM COIN-d30 |
| 2026-12-22 | shares | H14 picks (descriptive) | 5 | | | | -0.10 | SMCI-P RKLB-P VRT-P ORCL-P MRNA-C |
| 2026-12-22 | shares | H15 (H13 picks) | 5 | | | | +0.16 | SMCI-P RKLB-P VRT-P ORCL-P NBIS-P |
| 2026-12-22 | shares | H16 pullback limit (filled) | 1 | | | | +2.01 | RKLB-P |
| 2026-12-22 | shares | H17 compression at a level | 5 | | | | +0.12 | UBER-L CRM-S C-L BKNG-L IBM-L |
| 2026-12-22 | shares | **H18 RSI(2) 5-day (by signal date)** | 1 | | | | +4.41 | UBER-- |
| 2026-12-22 | shares | OLD top 5 (descriptive) | 5 | | | | +0.13 | NVDA-P ORCL-P ABBV-C NBIS-P RKLB-P |
| 2026-12-21 | direction | **H11 GV-B M1 + VT** | 5 | 2 / 0 | +0.40 | +1.00 (5) | | GOOG-C NOW-C NVDA-C ORCL-C RKLB-C |
| 2026-12-21 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 1 / 3 | -0.40 | -0.60 (5) | | NBIS-P HOOD-P BE-P MRNA-P MRVL-P |
| 2026-12-21 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 2 / 2 | +0.00 | -0.40 (5) | | HOOD-P MRNA-P CSCO-P COHR-P MS-P |
| 2026-12-21 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 1 / 3 | -0.40 | -0.60 (5) | | NBIS-P HOOD-P BE-P MRNA-P MRVL-P |
| 2026-12-21 | direction | H7 top5 not moved > +0.5 % | 2 | 0 / 1 | -0.50 | -1.00 (2) | | GOOG-C NKE-P |
| 2026-12-21 | direction | H9 SPY against the gap (+/-0.5 %) | 1 | 0 / 0 | +0.00 | pending | | SPY-S gap +0.55% 13:00 -0.03% |
| 2026-12-21 | direction | OLD top5 (all) | 5 | 0 / 4 | -0.80 | -1.00 (5) | | ARM-P CRWD-P HOOD-P GOOG-C NKE-P |
| 2026-12-21 | direction | random same-side control | 5 | 2 / 2 | +0.00 | +0.00 (5) | | CSCO-P UBER-P COHR-P CRWD-P BKNG-C |
| 2026-12-21 | direction (options flow) | **F1 options flow (P1 day after)** | 20 | 6 / 5 | +0.05 | n/a | | MRNA-L SMCI-L NVDA-L NFLX-L SPCX-L RKLB-L TJX-L IBM-L CRWD-L HOOD-L BA-S BKNG-S GILD-S MS-S ABBV-S ACN-S NKE-S UBER-S KLAC-S SHOP-S |
| 2026-12-21 | direction (options flow) | F3 options flow (P1 day after) | 20 | 5 / 8 | -0.15 | n/a | | NKE-S APH-S TJX-S CSCO-S NVDA-S CRWV-S NBIS-S SMCI-S QCOM-S MSTR-S HPE-L SHOP-L MRNA-L GILD-L CRWD-L RKLB-L GLW-L HOOD-L COHR-L MRVL-L |
| 2026-12-21 | paper | paper P0c2 | 2 | | | | -7.21 | SPCX-ATM SPCX-d30 |
| 2026-12-21 | paper | paper P0f | 2 | | | | +17.44 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper P0w | 3 | | | | -1.24 | NKE-ATM HOOD-ATM HOOD-d30 |
| 2026-12-21 | paper | paper P10c2 | 2 | | | | -13.61 | SPCX-ATM SPCX-d30 |
| 2026-12-21 | paper | **paper P10f** | 2 | | | | +19.51 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper P10w | 3 | | | | +2.39 | HOOD-ATM NKE-ATM HOOD-d30 |
| 2026-12-21 | paper | paper P12a | 2 | | | | +17.44 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper P12b | 2 | | | | +17.44 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper P12c | 2 | | | | +17.44 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper P1f | 2 | | | | +17.44 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | **paper P1mf** | 2 | | | | +19.51 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper P1mw | 3 | | | | +2.39 | HOOD-ATM NKE-ATM HOOD-d30 |
| 2026-12-21 | paper | paper P1w | 3 | | | | -1.24 | NKE-ATM HOOD-ATM HOOD-d30 |
| 2026-12-21 | paper | paper P2f | 2 | | | | +17.44 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | **paper P2mf** | 2 | | | | +19.51 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper P2mw | 3 | | | | +2.39 | HOOD-ATM NKE-ATM HOOD-d30 |
| 2026-12-21 | paper | paper P2w | 3 | | | | -1.24 | NKE-ATM HOOD-ATM HOOD-d30 |
| 2026-12-21 | paper | paper P3f | 2 | | | | +17.44 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | **paper P3mf** | 2 | | | | +19.51 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper P3mw | 3 | | | | +2.39 | HOOD-ATM NKE-ATM HOOD-d30 |
| 2026-12-21 | paper | paper P3w | 3 | | | | -1.24 | NKE-ATM HOOD-ATM HOOD-d30 |
| 2026-12-21 | paper | paper P4c2 | 2 | | | | +17.49 | SPCX-ATM SPCX-d30 |
| 2026-12-21 | paper | paper P4f | 2 | | | | +17.44 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | **paper P4mf** | 2 | | | | +19.51 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper P4mw | 3 | | | | -15.97 | HOOD-ATM NKE-ATM HOOD-d30 |
| 2026-12-21 | paper | paper P4w | 3 | | | | -18.51 | NKE-ATM HOOD-ATM HOOD-d30 |
| 2026-12-21 | paper | paper P5c2 | 2 | | | | -21.00 | SPCX-d30 SPCX-ATM |
| 2026-12-21 | paper | paper P5f | 2 | | | | +17.44 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | **paper P5mf** | 2 | | | | +19.51 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper P5mw | 3 | | | | -15.97 | HOOD-ATM NKE-ATM HOOD-d30 |
| 2026-12-21 | paper | paper P5w | 3 | | | | -12.36 | NKE-ATM HOOD-d30 HOOD-ATM |
| 2026-12-21 | paper | paper P7f | 2 | | | | +17.44 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | **paper P7mf** | 2 | | | | +19.51 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper P7mw | 3 | | | | +2.39 | HOOD-ATM NKE-ATM HOOD-d30 |
| 2026-12-21 | paper | paper P7w | 3 | | | | -1.24 | NKE-ATM HOOD-ATM HOOD-d30 |
| 2026-12-21 | paper | paper P8f | 2 | | | | +17.44 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper P8w | 3 | | | | +0.65 | HOOD-ATM NKE-ATM HOOD-d30 |
| 2026-12-21 | paper | **paper P9f** | 2 | | | | +19.51 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper P9w | 3 | | | | +2.39 | HOOD-ATM NKE-ATM HOOD-d30 |
| 2026-12-21 | paper | paper ST1 | 3 | | | | +8.53 | NKE-ATM NKE-d30 CRM-d30 |
| 2026-12-21 | paper | paper STC | 8 | | | | -11.02 | NVDA-ATM NVDA-d30 TSLA-d30 XOM-ATM META-ATM META-d30 PLTR-ATM PLTR-d30 |
| 2026-12-21 | paper | paper STP0 | 3 | | | | +8.83 | NKE-ATM NKE-d30 CRM-d30 |
| 2026-12-21 | paper | paper STP1 | 3 | | | | +8.83 | NKE-ATM NKE-d30 CRM-d30 |
| 2026-12-21 | paper | paper STP10 | 3 | | | |  | CRM-d30 NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper STP11 | 3 | | | | -2.93 | CRM-d30 NKE-d30 NKE-ATM |
| 2026-12-21 | paper | paper STP12a | 3 | | | | +8.83 | NKE-ATM NKE-d30 CRM-d30 |
| 2026-12-21 | paper | paper STP12b | 3 | | | | +8.83 | NKE-ATM NKE-d30 CRM-d30 |
| 2026-12-21 | paper | paper STP12c | 3 | | | | +8.83 | NKE-ATM NKE-d30 CRM-d30 |
| 2026-12-21 | paper | paper STP1m | 3 | | | |  | CRM-d30 NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper STP2 | 3 | | | | +8.83 | NKE-ATM NKE-d30 CRM-d30 |
| 2026-12-21 | paper | paper STP2m | 3 | | | |  | CRM-d30 NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper STP3 | 3 | | | | +8.83 | NKE-ATM NKE-d30 CRM-d30 |
| 2026-12-21 | paper | paper STP3m | 3 | | | |  | CRM-d30 NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper STP7 | 3 | | | | +8.83 | NKE-ATM NKE-d30 CRM-d30 |
| 2026-12-21 | paper | paper STP7m | 3 | | | |  | CRM-d30 NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper STP8 | 3 | | | | +17.80 | CRM-d30 NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper STP9 | 3 | | | |  | CRM-d30 NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper ST_dch | 3 | | | | +8.83 | NKE-ATM NKE-d30 CRM-d30 |
| 2026-12-21 | paper | paper ST_mom2 | 1 | | | | -9.11 | CRM-d30 |
| 2026-12-21 | paper | paper ST_s70 | 3 | | | | +8.83 | NKE-ATM NKE-d30 CRM-d30 |
| 2026-12-21 | paper | paper ST_s85 | 2 | | | | +17.80 | NKE-ATM NKE-d30 |
| 2026-12-21 | paper | paper ST_su70 | 3 | | | | +8.83 | NKE-ATM NKE-d30 CRM-d30 |
| 2026-12-21 | paper | paper ST_t1130 | 3 | | | | +8.83 | NKE-ATM NKE-d30 CRM-d30 |
| 2026-12-21 | shares | H14 picks (descriptive) | 5 | | | | -0.95 | NBIS-P HOOD-P BE-P MRNA-P MRVL-P |
| 2026-12-21 | shares | H15 (H13 picks) | 5 | | | | -0.95 | NBIS-P HOOD-P BE-P MRNA-P MRVL-P |
| 2026-12-21 | shares | **H16 pullback limit (filled)** | 4 | | | | +0.32 | NBIS-P HOOD-P BE-P MRVL-P |
| 2026-12-21 | shares | H17 compression at a level | 5 | | | | +0.30 | CRM-L NOW-L SMCI-L HPE-L CRWV-L |
| 2026-12-21 | shares | H18 RSI(2) 5-day (by signal date) | 3 | | | | -1.21 | XOM-- BA-- C-- |
| 2026-12-21 | shares | OLD top 5 (descriptive) | 5 | | | | -0.90 | ARM-P CRWD-P HOOD-P GOOG-C NKE-P |
| 2026-12-18 | direction | H10 V2 all tickers | 1 | 0 / 0 | +0.00 | +0.00 (1) | | GILD-C |
| 2026-12-18 | direction | **H11 GV-B M1 + VT** | 3 | 3 / 0 | +1.00 | +0.33 (3) | | ARM-P COIN-P NKE-P |
| 2026-12-18 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 2 / 2 | +0.00 | -0.40 (5) | | ACN-C ORCL-P MCD-C VRT-P TJX-C |
| 2026-12-18 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 1 / 2 | -0.20 | -0.40 (5) | | ACN-C ORCL-P VRT-P TJX-C ABBV-C |
| 2026-12-18 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 3 / 2 | +0.20 | +0.00 (5) | | ACN-C ORCL-P MCD-C RKLB-C MRNA-P |
| 2026-12-18 | direction | H7 top5 not moved > +0.5 % | 3 | 2 / 1 | +0.33 | +0.33 (3) | | VRT-P XOM-C AMZN-C |
| 2026-12-18 | direction | **H9 SPY against the gap (+/-0.5 %)** | 1 | 1 / 0 | +1.00 | pending | | SPY-L gap -0.29% 13:00 +1.44% |
| 2026-12-18 | direction | OLD top5 (all) | 5 | 3 / 1 | +0.40 | +0.20 (5) | | VRT-P TJX-C CRWD-C XOM-C AMZN-C |
| 2026-12-18 | direction | random same-side control | 5 | 4 / 1 | +0.60 | +0.60 (5) | | APH-C COHR-C MRVL-C HOOD-C GILD-C |
| 2026-12-18 | direction (options flow) | **F1 options flow (P1 day after)** | 20 | 10 / 8 | +0.10 | n/a | | COIN-L KLAC-L NVDA-L MSTR-L ARM-L CRWV-L GOOG-L SMCI-L NFLX-L MRVL-L BA-S CRM-S NKE-S RKLB-S UBER-S HOOD-S VRT-S XOM-S GILD-S SHOP-S |
| 2026-12-18 | direction (options flow) | F3 options flow (P1 day after) | 20 | 9 / 8 | +0.05 | n/a | | SHOP-S GILD-S CRWD-S COIN-S NFLX-S UBER-S IBM-S KLAC-S ADBE-S GLW-S NKE-L BKNG-L SMCI-L APH-L ARM-L MSTR-L ACN-L NVDA-L GOOG-L LRCX-L |
| 2026-12-18 | paper | paper RC | 2 | | | | -26.12 | SPCX-ATM SPCX-d30 |
| 2026-12-18 | paper | **paper STC** | 3 | | | | -4.25 | BE-ATM BE-d30 OXY-ATM |
| 2026-12-18 | paper | paper ST_dfb | 2 | | | | -30.20 | NFLX-ATM NFLX-d30 |
| 2026-12-18 | shares | H14 picks (descriptive) | 5 | | | | -0.49 | ACN-C ORCL-P MCD-C RKLB-C MRNA-P |
| 2026-12-18 | shares | H15 (H13 picks) | 5 | | | | +0.08 | ACN-C ORCL-P MCD-C VRT-P TJX-C |
| 2026-12-18 | shares | H16 pullback limit (filled) | 2 | | | | -0.60 | ORCL-P VRT-P |
| 2026-12-18 | shares | H17 compression at a level | 5 | | | | -0.34 | KLAC-L SPCX-L GLW-L CRM-S MRVL-L |
| 2026-12-18 | shares | **H18 RSI(2) 5-day (by signal date)** | 3 | | | | +0.97 | GOOG-- HOOD-- MS-- |
| 2026-12-18 | shares | OLD top 5 (descriptive) | 5 | | | | +0.77 | VRT-P TJX-C CRWD-C XOM-C AMZN-C |
| 2026-12-17 | direction | H11 GV-B M1 + VT | 26 | 6 / 7 | -0.04 | -0.46 (26) | | ACN-C AMZN-C ANET-C APH-C ARM-C C-C COIN-C CRWV-C GLW-C HOOD-C INTC-C KLAC-C LRCX-C MRK-C MRNA-C MRVL-C MS-C MSTR-C NBIS-C NVDA-C NXPI-C ORCL-C PLTR-C QCOM-C VRT-C XOM-C |
| 2026-12-17 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 2 / 1 | +0.20 | +0.60 (5) | | MSTR-C COIN-C HOOD-C BA-C XOM-C |
| 2026-12-17 | direction | **H13b checklist v2 exact (5m squeeze)** | 5 | 4 / 0 | +0.80 | +1.00 (5) | | COIN-C BA-C COHR-C C-C CSCO-C |
| 2026-12-17 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 2 / 1 | +0.20 | +0.60 (5) | | MSTR-C COIN-C HOOD-C BA-C XOM-C |
| 2026-12-17 | direction | H7 top5 not moved > +0.5 % | 1 | 0 / 0 | +0.00 | -1.00 (1) | | MCD-P |
| 2026-12-17 | direction | H9 SPY against the gap (+/-0.5 %) | 1 | 0 / 1 | -1.00 | pending | | SPY-S gap +1.26% 13:00 -2.01% |
| 2026-12-17 | direction | OLD top5 (all) | 5 | 3 / 1 | +0.40 | +0.20 (5) | | MCD-P PLTR-C MSTR-C COIN-C HOOD-C |
| 2026-12-17 | direction | random same-side control | 5 | 3 / 0 | +0.60 | +0.60 (5) | | ANET-C ACN-C SPCX-P KLAC-C PLTR-C |
| 2026-12-17 | direction (options flow) | **F1 options flow (P1 day after)** | 20 | 6 / 6 | +0.00 | n/a | | GILD-L NVDA-L ACN-L COIN-L KLAC-L INTC-L CRWV-L NBIS-L MSTR-L NFLX-L BA-S COHR-S SPCX-S NKE-S SHOP-S NXPI-S PLTR-S LRCX-S UBER-S CRWD-S |
| 2026-12-17 | direction (options flow) | F3 options flow (P1 day after) | 20 | 6 / 8 | -0.10 | n/a | | BKNG-S CSCO-S RKLB-S MSTR-S ACN-S ARM-S SMCI-S COHR-S GOOG-S MRNA-S TJX-L COIN-L KLAC-L CRWV-L PLTR-L NBIS-L ANET-L APH-L CRWD-L ORCL-L |
| 2026-12-17 | paper | paper P0gf | 2 | | | | -4.57 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | paper P10gf | 2 | | | | -11.74 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | paper P1f | 2 | | | | -4.57 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | paper P1mf | 2 | | | | -11.74 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | paper P2gf | 2 | | | | -4.57 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | paper P2mgf | 2 | | | | -11.74 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | paper P3gf | 2 | | | | -4.57 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | paper P3mgf | 2 | | | | -11.74 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | **paper P4gf** | 2 | | | | -2.07 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | paper P4mgf | 2 | | | | -3.11 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | **paper P5f** | 2 | | | | -2.07 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | paper P5mf | 2 | | | | -3.11 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | paper P7gf | 2 | | | | -4.57 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | paper P7mgf | 2 | | | | -11.74 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | paper P8gf | 2 | | | | -14.98 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | paper P9gf | 2 | | | | -13.86 | RKLB-ATM SMCI-ATM |
| 2026-12-17 | paper | paper ST1 | 5 | | | | -13.13 | COIN-d30 BE-ATM BE-d30 HOOD-ATM HOOD-d30 |
| 2026-12-17 | paper | paper ST2 | 3 | | | | -3.92 | COIN-d30 HOOD-ATM HOOD-d30 |
| 2026-12-17 | paper | paper ST_hiatr | 3 | | | | -3.92 | COIN-d30 HOOD-ATM HOOD-d30 |
| 2026-12-17 | paper | paper ST_s70 | 1 | | | | -25.10 | COIN-d30 |
| 2026-12-17 | paper | paper ST_s85 | 1 | | | | -25.10 | COIN-d30 |
| 2026-12-17 | paper | paper ST_s92 | 1 | | | | -25.10 | COIN-d30 |
| 2026-12-17 | paper | paper ST_su70 | 1 | | | | -25.10 | COIN-d30 |
| 2026-12-17 | paper | paper ST_t0945 | 1 | | | | -25.10 | COIN-d30 |
| 2026-12-17 | shares | H14 picks (descriptive) | 5 | | | | +0.66 | MSTR-C COIN-C HOOD-C BA-C XOM-C |
| 2026-12-17 | shares | H15 (H13 picks) | 5 | | | | +0.66 | MSTR-C COIN-C HOOD-C BA-C XOM-C |
| 2026-12-17 | shares | **H16 pullback limit (filled)** | 2 | | | | +1.50 | MSTR-C XOM-C |
| 2026-12-17 | shares | H17 compression at a level | 5 | | | | -0.45 | NFLX-S CRM-S GILD-S BKNG-S NKE-S |
| 2026-12-17 | shares | H18 RSI(2) 5-day (by signal date) | 10 | | | | -1.69 | NVDA-- INTC-- CRWV-- LRCX-- QCOM-- VRT-- SMCI-- GLW-- ARM-- HPE-- |
| 2026-12-17 | shares | OLD top 5 (descriptive) | 5 | | | | +0.63 | MCD-P PLTR-C MSTR-C COIN-C HOOD-C |
| 2026-12-16 | direction | H11 GV-B M1 + VT | 15 | 6 / 9 | -0.20 | -1.00 (15) | | ANET-C APH-C ARM-C BE-C CRWV-C GLW-C HPE-C KLAC-C LRCX-C MRVL-C NBIS-C NXPI-C QCOM-C SMCI-C VRT-C |
| 2026-12-16 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 0 / 5 | -1.00 | -1.00 (5) | | RKLB-P SHOP-P PLTR-P MRNA-P AMZN-P |
| 2026-12-16 | direction | H13b checklist v2 exact (5m squeeze) | 4 | 0 / 3 | -0.75 | +0.00 (4) | | RKLB-P PLTR-P CRWD-P NFLX-C |
| 2026-12-16 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 3 | 0 / 3 | -1.00 | -1.00 (3) | | RKLB-P SHOP-P PLTR-P |
| 2026-12-16 | direction | H7 top5 not moved > +0.5 % | 1 | 0 / 1 | -1.00 | -1.00 (1) | | HPE-C |
| 2026-12-16 | direction | H8 top5 1H orange/red | 2 | 0 / 2 | -1.00 | -1.00 (2) | | AMZN-P HPE-C |
| 2026-12-16 | direction | **H9 SPY against the gap (+/-0.5 %)** | 1 | 1 / 0 | +1.00 | pending | | SPY-S gap +0.49% 13:00 -0.61% |
| 2026-12-16 | direction | OLD top5 (all) | 5 | 0 / 5 | -1.00 | -1.00 (5) | | AMZN-P RKLB-P MRNA-P HPE-C SHOP-P |
| 2026-12-16 | direction | random same-side control | 5 | 1 / 3 | -0.40 | -0.60 (5) | | BE-P CRM-P LRCX-P SHOP-P NBIS-P |
| 2026-12-16 | direction (options flow) | F1 options flow (P1 day after) | 20 | 6 / 11 | -0.25 | n/a | | COHR-L NVDA-L COIN-L ORCL-L CRWV-L NFLX-L CRWD-L BE-L MRVL-L NBIS-L BA-S MCD-S ANET-S MRNA-S VRT-S SHOP-S HPE-S IBM-S ACN-S NXPI-S |
| 2026-12-16 | direction (options flow) | **F3 options flow (P1 day after)** | 20 | 7 / 10 | -0.15 | n/a | | KLAC-S SMCI-S CRWV-S APH-S COIN-S QCOM-S NBIS-S UBER-S C-S SHOP-S RKLB-L BKNG-L MRK-L MSTR-L CSCO-L COHR-L HPE-L ARM-L ADBE-L NVDA-L |
| 2026-12-16 | paper | paper P0 | 1 | | | | -20.62 | PLTR-ATM |
| 2026-12-16 | paper | paper P0c1 | 3 | | | | -15.04 | PLTR-ATM HOOD-ATM IBM-ATM |
| 2026-12-16 | paper | paper P0c2 | 5 | | | | -6.04 | HOOD-ATM SPCX-d30 CRWV-ATM SPCX-ATM SHOP-ATM |
| 2026-12-16 | paper | paper P0c3 | 2 | | | | -8.12 | HOOD-ATM CRWV-ATM |
| 2026-12-16 | paper | paper P0f | 11 | | | | -8.41 | MRVL-ATM NVDA-ATM NVDA-d30 COIN-ATM HOOD-ATM BE-ATM PLTR-ATM PLTR-d30 SPCX-ATM NBIS-ATM GOOG-ATM |
| 2026-12-16 | paper | paper P0w | 6 | | | | -16.42 | PLTR-ATM SPCX-ATM SPCX-d30 SMCI-ATM ORCL-ATM SHOP-ATM |
| 2026-12-16 | paper | paper P1 | 1 | | | | -20.62 | PLTR-ATM |
| 2026-12-16 | paper | paper P10 | 1 | | | | -15.75 | PLTR-ATM |
| 2026-12-16 | paper | paper P10c1 | 3 | | | | -19.56 | PLTR-ATM HOOD-ATM IBM-ATM |
| 2026-12-16 | paper | paper P10c2 | 5 | | | | -20.66 | SPCX-ATM SPCX-d30 CRWV-ATM SHOP-ATM HOOD-ATM |
| 2026-12-16 | paper | paper P10c3 | 2 | | | | -20.66 | CRWV-ATM HOOD-ATM |
| 2026-12-16 | paper | paper P10f | 11 | | | | -18.17 | NVDA-ATM NVDA-d30 COIN-ATM PLTR-ATM PLTR-d30 BE-ATM SPCX-ATM GOOG-ATM MRVL-ATM HOOD-ATM NBIS-ATM |
| 2026-12-16 | paper | paper P10w | 6 | | | | -11.22 | PLTR-ATM SPCX-ATM SPCX-d30 SHOP-ATM SMCI-ATM ORCL-ATM |
| 2026-12-16 | paper | paper P11 | 1 | | | | -12.06 | PLTR-ATM |
| 2026-12-16 | paper | paper P1f | 11 | | | | -8.41 | MRVL-ATM NVDA-ATM NVDA-d30 COIN-ATM HOOD-ATM BE-ATM PLTR-ATM PLTR-d30 SPCX-ATM NBIS-ATM GOOG-ATM |
| 2026-12-16 | paper | paper P1m | 1 | | | | -15.75 | PLTR-ATM |
| 2026-12-16 | paper | paper P1mf | 11 | | | | -18.17 | NVDA-ATM NVDA-d30 COIN-ATM PLTR-ATM PLTR-d30 BE-ATM SPCX-ATM GOOG-ATM MRVL-ATM HOOD-ATM NBIS-ATM |
| 2026-12-16 | paper | paper P1mw | 6 | | | | -11.22 | PLTR-ATM SPCX-ATM SPCX-d30 SHOP-ATM SMCI-ATM ORCL-ATM |
| 2026-12-16 | paper | paper P1w | 6 | | | | -16.42 | PLTR-ATM SPCX-ATM SPCX-d30 SMCI-ATM ORCL-ATM SHOP-ATM |
| 2026-12-16 | paper | paper P2 | 1 | | | | -20.62 | PLTR-ATM |
| 2026-12-16 | paper | paper P2f | 11 | | | | -8.41 | MRVL-ATM NVDA-ATM NVDA-d30 COIN-ATM HOOD-ATM BE-ATM PLTR-ATM PLTR-d30 SPCX-ATM NBIS-ATM GOOG-ATM |
| 2026-12-16 | paper | paper P2m | 1 | | | | -15.75 | PLTR-ATM |
| 2026-12-16 | paper | paper P2mf | 11 | | | | -18.17 | NVDA-ATM NVDA-d30 COIN-ATM PLTR-ATM PLTR-d30 BE-ATM SPCX-ATM GOOG-ATM MRVL-ATM HOOD-ATM NBIS-ATM |
| 2026-12-16 | paper | paper P2mw | 6 | | | | -11.22 | PLTR-ATM SPCX-ATM SPCX-d30 SHOP-ATM SMCI-ATM ORCL-ATM |
| 2026-12-16 | paper | paper P2w | 6 | | | | -16.42 | PLTR-ATM SPCX-ATM SPCX-d30 SMCI-ATM ORCL-ATM SHOP-ATM |
| 2026-12-16 | paper | paper P3 | 1 | | | | -20.62 | PLTR-ATM |
| 2026-12-16 | paper | paper P3f | 11 | | | | -10.71 | BE-ATM COIN-ATM NVDA-ATM NVDA-d30 HOOD-ATM PLTR-ATM PLTR-d30 SPCX-ATM MRVL-ATM NBIS-ATM GOOG-ATM |
| 2026-12-16 | paper | paper P3m | 1 | | | | -15.75 | PLTR-ATM |
| 2026-12-16 | paper | paper P3mf | 11 | | | | -23.64 | COIN-ATM NVDA-ATM NVDA-d30 BE-ATM SPCX-ATM PLTR-ATM PLTR-d30 GOOG-ATM MRVL-ATM HOOD-ATM NBIS-ATM |
| 2026-12-16 | paper | paper P3mw | 6 | | | | -21.95 | PLTR-ATM SPCX-ATM SPCX-d30 SHOP-ATM SMCI-ATM ORCL-ATM |
| 2026-12-16 | paper | paper P3w | 6 | | | | -15.62 | PLTR-ATM SPCX-ATM SPCX-d30 SMCI-ATM ORCL-ATM SHOP-ATM |
| 2026-12-16 | paper | paper P4 | 1 | | | | -20.62 | PLTR-ATM |
| 2026-12-16 | paper | paper P4c1 | 3 | | | | -15.04 | PLTR-ATM HOOD-ATM IBM-ATM |
| 2026-12-16 | paper | paper P4c2 | 5 | | | | -6.04 | HOOD-ATM SPCX-d30 CRWV-ATM SPCX-ATM SHOP-ATM |
| 2026-12-16 | paper | paper P4c3 | 2 | | | | -8.12 | HOOD-ATM CRWV-ATM |
| 2026-12-16 | paper | paper P4f | 11 | | | | -8.41 | MRVL-ATM NVDA-ATM NVDA-d30 COIN-ATM HOOD-ATM BE-ATM PLTR-ATM PLTR-d30 SPCX-ATM NBIS-ATM GOOG-ATM |
| 2026-12-16 | paper | paper P4m | 1 | | | | -15.75 | PLTR-ATM |
| 2026-12-16 | paper | paper P4mf | 11 | | | | -18.17 | NVDA-ATM NVDA-d30 COIN-ATM PLTR-ATM PLTR-d30 BE-ATM SPCX-ATM GOOG-ATM MRVL-ATM HOOD-ATM NBIS-ATM |
| 2026-12-16 | paper | paper P4mw | 6 | | | | -11.22 | PLTR-ATM SPCX-ATM SPCX-d30 SHOP-ATM SMCI-ATM ORCL-ATM |
| 2026-12-16 | paper | paper P4w | 6 | | | | -16.42 | PLTR-ATM SPCX-ATM SPCX-d30 SMCI-ATM ORCL-ATM SHOP-ATM |
| 2026-12-16 | paper | paper P5 | 1 | | | | -20.62 | PLTR-ATM |
| 2026-12-16 | paper | paper P5c1 | 3 | | | | -22.03 | PLTR-ATM HOOD-ATM IBM-ATM |
| 2026-12-16 | paper | paper P5c2 | 5 | | | | -9.63 | HOOD-ATM SPCX-d30 SPCX-ATM CRWV-ATM SHOP-ATM |
| 2026-12-16 | paper | paper P5c3 | 2 | | | | -1.18 | HOOD-ATM CRWV-ATM |
| 2026-12-16 | paper | paper P5f | 11 | | | | -10.47 | BE-ATM PLTR-d30 COIN-ATM NVDA-d30 PLTR-ATM HOOD-ATM NVDA-ATM SPCX-ATM MRVL-ATM NBIS-ATM GOOG-ATM |
| 2026-12-16 | paper | paper P5m | 1 | | | | -15.75 | PLTR-ATM |
| 2026-12-16 | paper | paper P5mf | 11 | | | | -23.63 | COIN-ATM NVDA-d30 PLTR-d30 BE-ATM SPCX-ATM NVDA-ATM PLTR-ATM GOOG-ATM MRVL-ATM HOOD-ATM NBIS-ATM |
| 2026-12-16 | paper | paper P5mw | 6 | | | | -21.95 | PLTR-ATM SPCX-ATM SPCX-d30 SHOP-ATM SMCI-ATM ORCL-ATM |
| 2026-12-16 | paper | paper P5w | 6 | | | | -15.20 | PLTR-ATM SPCX-ATM SPCX-d30 SMCI-ATM ORCL-ATM SHOP-ATM |
| 2026-12-16 | paper | paper P6 | 3 | | | | -7.54 | SPCX-ATM SPCX-d30 SMCI-ATM |
| 2026-12-16 | paper | paper P6m | 3 | | | | +0.62 | SPCX-ATM SPCX-d30 SMCI-ATM |
| 2026-12-16 | paper | paper P7 | 1 | | | | -20.62 | PLTR-ATM |
| 2026-12-16 | paper | paper P7f | 11 | | | | -8.41 | MRVL-ATM NVDA-ATM NVDA-d30 COIN-ATM HOOD-ATM BE-ATM PLTR-ATM PLTR-d30 SPCX-ATM NBIS-ATM GOOG-ATM |
| 2026-12-16 | paper | paper P7m | 1 | | | | -15.75 | PLTR-ATM |
| 2026-12-16 | paper | paper P7mf | 11 | | | | -18.17 | NVDA-ATM NVDA-d30 COIN-ATM PLTR-ATM PLTR-d30 BE-ATM SPCX-ATM GOOG-ATM MRVL-ATM HOOD-ATM NBIS-ATM |
| 2026-12-16 | paper | paper P7mw | 6 | | | | -11.22 | PLTR-ATM SPCX-ATM SPCX-d30 SHOP-ATM SMCI-ATM ORCL-ATM |
| 2026-12-16 | paper | paper P7w | 6 | | | | -16.42 | PLTR-ATM SPCX-ATM SPCX-d30 SMCI-ATM ORCL-ATM SHOP-ATM |
| 2026-12-16 | paper | paper P8 | 1 | | | | -21.40 | PLTR-ATM |
| 2026-12-16 | paper | paper P8f | 11 | | | | -16.54 | MRVL-ATM NVDA-ATM NVDA-d30 COIN-ATM HOOD-ATM BE-ATM PLTR-ATM PLTR-d30 SPCX-ATM GOOG-ATM NBIS-ATM |
| 2026-12-16 | paper | paper P8w | 6 | | | | -16.05 | PLTR-ATM SPCX-ATM SPCX-d30 SMCI-ATM SHOP-ATM ORCL-ATM |
| 2026-12-16 | paper | paper P9 | 1 | | | | -20.47 | PLTR-ATM |
| 2026-12-16 | paper | paper P9f | 11 | | | | -14.42 | MRVL-ATM NVDA-ATM NVDA-d30 COIN-ATM HOOD-ATM BE-ATM PLTR-ATM PLTR-d30 SPCX-ATM GOOG-ATM NBIS-ATM |
| 2026-12-16 | paper | paper P9w | 6 | | | | -15.02 | PLTR-ATM SPCX-ATM SPCX-d30 SMCI-ATM SHOP-ATM ORCL-ATM |
| 2026-12-16 | paper | **paper RC** | 2 | | | | +7.51 | NVDA-ATM NVDA-d30 |
| 2026-12-16 | paper | paper ST1 | 6 | | | | -5.42 | BE-ATM F-ATM INTC-ATM INTC-d30 ANET-ATM FCX-ATM |
| 2026-12-16 | paper | paper ST2 | 3 | | | | -1.93 | BE-ATM AMD-d30 ANET-ATM |
| 2026-12-16 | shares | H14 picks (descriptive) | 3 | | | | -2.45 | RKLB-P SHOP-P PLTR-P |
| 2026-12-16 | shares | H15 (H13 picks) | 5 | | | | -1.87 | RKLB-P SHOP-P PLTR-P MRNA-P AMZN-P |
| 2026-12-16 | shares | H16 pullback limit (filled) | 5 | | | | -0.08 | RKLB-P SHOP-P PLTR-P MRNA-P AMZN-P |
| 2026-12-16 | shares | H17 compression at a level | 5 | | | | -1.15 | BKNG-S HOOD-S NBIS-L NKE-S CRWD-L |
| 2026-12-16 | shares | **H18 RSI(2) 5-day (by signal date)** | 1 | | | | +0.26 | MRVL-- |
| 2026-12-16 | shares | OLD top 5 (descriptive) | 5 | | | | -1.53 | AMZN-P RKLB-P MRNA-P HPE-C SHOP-P |
| 2026-12-15 | direction | H11 GV-B M1 + VT | 1 | 0 / 1 | -1.00 | -1.00 (1) | | ORCL-C |
| 2026-12-15 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 3 / 1 | +0.40 | +0.60 (5) | | HPE-C MCD-P GLW-P BKNG-P RKLB-C |
| 2026-12-15 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 2 / 1 | +0.20 | +0.40 (5) | | CSCO-P ADBE-P TJX-P MCD-P MRNA-P |
| 2026-12-15 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 4 | 2 / 1 | +0.25 | +0.50 (4) | | HPE-C MCD-P MRVL-P RKLB-C |
| 2026-12-15 | direction | H7 top5 not moved > +0.5 % | 3 | 1 / 1 | +0.00 | -0.33 (3) | | GLW-P C-P TJX-P |
| 2026-12-15 | direction | H8 top5 1H orange/red | 2 | 0 / 1 | -0.50 | -1.00 (2) | | IBM-P GLW-P |
| 2026-12-15 | direction | **H9 SPY against the gap (+/-0.5 %)** | 1 | 1 / 0 | +1.00 | pending | | SPY-S gap +0.53% 13:00 +1.80% |
| 2026-12-15 | direction | OLD top5 (all) | 5 | 2 / 1 | +0.20 | -0.20 (5) | | IBM-P GLW-P C-P BKNG-P TJX-P |
| 2026-12-15 | direction | random same-side control | 5 | 2 / 1 | +0.20 | -0.40 (5) | | BKNG-P TJX-P KLAC-P NBIS-C QCOM-P |
| 2026-12-15 | direction (options flow) | **F1 options flow (P1 day after)** | 20 | 6 / 4 | +0.10 | n/a | | MRK-L GILD-L ORCL-L NOW-L NFLX-L MRVL-L GOOG-L RKLB-L ARM-L QCOM-L MRNA-S SHOP-S ACN-S CSCO-S NXPI-S ANET-S NKE-S AMZN-S BKNG-S BA-S |
| 2026-12-15 | direction (options flow) | F3 options flow (P1 day after) | 20 | 7 / 6 | +0.05 | n/a | | NKE-S MRK-S RKLB-S ADBE-S CRWD-S CRM-S C-S LRCX-S BA-S XOM-S BKNG-L TJX-L CSCO-L SMCI-L GLW-L MSTR-L KLAC-L QCOM-L NBIS-L HPE-L |
| 2026-12-15 | paper | paper P0c1 | 6 | | | | -9.12 | PLTR-ATM PLTR-d30 BE-ATM SMCI-ATM INTC-ATM GOOG-ATM |
| 2026-12-15 | paper | paper P0c2 | 6 | | | | -8.80 | PLTR-ATM PLTR-d30 BE-ATM MRVL-ATM SMCI-ATM GLW-ATM |
| 2026-12-15 | paper | paper P0c3 | 5 | | | | -7.61 | GOOG-d30 PLTR-ATM BE-ATM SMCI-ATM MRVL-ATM |
| 2026-12-15 | paper | paper P0f | 17 | | | | -7.71 | PLTR-ATM BE-ATM COHR-ATM NBIS-ATM SPCX-ATM MRVL-ATM INTC-ATM INTC-d30 SMCI-ATM SMCI-d30 ANET-ATM NVDA-ATM NVDA-d30 IBM-ATM CRWV-ATM AMZN-ATM VRT-ATM |
| 2026-12-15 | paper | paper P0gf | 17 | | | | -7.71 | PLTR-ATM BE-ATM COHR-ATM NBIS-ATM SPCX-ATM MRVL-ATM INTC-ATM INTC-d30 SMCI-ATM SMCI-d30 ANET-ATM NVDA-ATM NVDA-d30 IBM-ATM CRWV-ATM AMZN-ATM VRT-ATM |
| 2026-12-15 | paper | paper P0gw | 6 | | | | -1.33 | BE-ATM PLTR-d30 NBIS-d30 PLTR-ATM CRWD-ATM VRT-ATM |
| 2026-12-15 | paper | paper P0w | 6 | | | | -1.33 | BE-ATM PLTR-d30 NBIS-d30 PLTR-ATM CRWD-ATM VRT-ATM |
| 2026-12-15 | paper | paper P10c1 | 6 | | | | +1.58 | PLTR-ATM PLTR-d30 BE-ATM INTC-ATM GOOG-ATM SMCI-ATM |
| 2026-12-15 | paper | paper P10c2 | 6 | | | | +1.19 | PLTR-ATM PLTR-d30 BE-ATM SMCI-ATM MRVL-ATM GLW-ATM |
| 2026-12-15 | paper | paper P10c3 | 5 | | | | -4.27 | PLTR-ATM GOOG-d30 BE-ATM SMCI-ATM MRVL-ATM |
| 2026-12-15 | paper | paper P10f | 17 | | | | -8.91 | PLTR-ATM AMZN-ATM CRWV-ATM BE-ATM ANET-ATM VRT-ATM INTC-d30 MRVL-ATM SMCI-ATM SMCI-d30 IBM-ATM INTC-ATM NBIS-ATM NVDA-ATM NVDA-d30 COHR-ATM SPCX-ATM |
| 2026-12-15 | paper | paper P10gf | 17 | | | | -8.91 | PLTR-ATM AMZN-ATM CRWV-ATM BE-ATM ANET-ATM VRT-ATM INTC-d30 MRVL-ATM SMCI-ATM SMCI-d30 IBM-ATM INTC-ATM NBIS-ATM NVDA-ATM NVDA-d30 COHR-ATM SPCX-ATM |
| 2026-12-15 | paper | paper P10gw | 6 | | | | +1.29 | BE-ATM PLTR-d30 VRT-ATM PLTR-ATM NBIS-d30 CRWD-ATM |
| 2026-12-15 | paper | paper P10w | 6 | | | | +1.29 | BE-ATM PLTR-d30 VRT-ATM PLTR-ATM NBIS-d30 CRWD-ATM |
| 2026-12-15 | paper | paper P1f | 17 | | | | -7.71 | PLTR-ATM BE-ATM COHR-ATM NBIS-ATM SPCX-ATM MRVL-ATM INTC-ATM INTC-d30 SMCI-ATM SMCI-d30 ANET-ATM NVDA-ATM NVDA-d30 IBM-ATM CRWV-ATM AMZN-ATM VRT-ATM |
| 2026-12-15 | paper | paper P1mf | 17 | | | | -8.91 | PLTR-ATM AMZN-ATM CRWV-ATM BE-ATM ANET-ATM VRT-ATM INTC-d30 MRVL-ATM SMCI-ATM SMCI-d30 IBM-ATM INTC-ATM NBIS-ATM NVDA-ATM NVDA-d30 COHR-ATM SPCX-ATM |
| 2026-12-15 | paper | paper P1mw | 6 | | | | +1.29 | BE-ATM PLTR-d30 VRT-ATM PLTR-ATM NBIS-d30 CRWD-ATM |
| 2026-12-15 | paper | paper P1w | 6 | | | | -1.33 | BE-ATM PLTR-d30 NBIS-d30 PLTR-ATM CRWD-ATM VRT-ATM |
| 2026-12-15 | paper | paper P2f | 17 | | | | -7.71 | PLTR-ATM BE-ATM COHR-ATM NBIS-ATM SPCX-ATM MRVL-ATM INTC-ATM INTC-d30 SMCI-ATM SMCI-d30 ANET-ATM NVDA-ATM NVDA-d30 IBM-ATM CRWV-ATM AMZN-ATM VRT-ATM |
| 2026-12-15 | paper | paper P2gf | 17 | | | | -7.71 | PLTR-ATM BE-ATM COHR-ATM NBIS-ATM SPCX-ATM MRVL-ATM INTC-ATM INTC-d30 SMCI-ATM SMCI-d30 ANET-ATM NVDA-ATM NVDA-d30 IBM-ATM CRWV-ATM AMZN-ATM VRT-ATM |
| 2026-12-15 | paper | paper P2gw | 6 | | | | -1.33 | BE-ATM PLTR-d30 NBIS-d30 PLTR-ATM CRWD-ATM VRT-ATM |
| 2026-12-15 | paper | paper P2mf | 17 | | | | -8.91 | PLTR-ATM AMZN-ATM CRWV-ATM BE-ATM ANET-ATM VRT-ATM INTC-d30 MRVL-ATM SMCI-ATM SMCI-d30 IBM-ATM INTC-ATM NBIS-ATM NVDA-ATM NVDA-d30 COHR-ATM SPCX-ATM |
| 2026-12-15 | paper | paper P2mgf | 17 | | | | -8.91 | PLTR-ATM AMZN-ATM CRWV-ATM BE-ATM ANET-ATM VRT-ATM INTC-d30 MRVL-ATM SMCI-ATM SMCI-d30 IBM-ATM INTC-ATM NBIS-ATM NVDA-ATM NVDA-d30 COHR-ATM SPCX-ATM |
| 2026-12-15 | paper | paper P2mgw | 6 | | | | +1.29 | BE-ATM PLTR-d30 VRT-ATM PLTR-ATM NBIS-d30 CRWD-ATM |
| 2026-12-15 | paper | paper P2mw | 6 | | | | +1.29 | BE-ATM PLTR-d30 VRT-ATM PLTR-ATM NBIS-d30 CRWD-ATM |
| 2026-12-15 | paper | paper P2w | 6 | | | | -1.33 | BE-ATM PLTR-d30 NBIS-d30 PLTR-ATM CRWD-ATM VRT-ATM |
| 2026-12-15 | paper | paper P3f | 17 | | | | -9.71 | BE-ATM PLTR-ATM MRVL-ATM NVDA-ATM NVDA-d30 SPCX-ATM AMZN-ATM ANET-ATM COHR-ATM CRWV-ATM IBM-ATM INTC-ATM INTC-d30 NBIS-ATM SMCI-ATM SMCI-d30 VRT-ATM |
| 2026-12-15 | paper | paper P3gf | 17 | | | | -9.71 | BE-ATM PLTR-ATM MRVL-ATM NVDA-ATM NVDA-d30 SPCX-ATM AMZN-ATM ANET-ATM COHR-ATM CRWV-ATM IBM-ATM INTC-ATM INTC-d30 NBIS-ATM SMCI-ATM SMCI-d30 VRT-ATM |
| 2026-12-15 | paper | paper P3gw | 6 | | | | -0.49 | PLTR-d30 PLTR-ATM BE-ATM CRWD-ATM NBIS-d30 VRT-ATM |
| 2026-12-15 | paper | paper P3mf | 17 | | | | -14.85 | AMZN-ATM CRWV-ATM BE-ATM ANET-ATM PLTR-ATM VRT-ATM IBM-ATM NVDA-ATM NVDA-d30 MRVL-ATM SPCX-ATM COHR-ATM INTC-ATM INTC-d30 NBIS-ATM SMCI-ATM SMCI-d30 |
| 2026-12-15 | paper | paper P3mgf | 17 | | | | -14.85 | AMZN-ATM CRWV-ATM BE-ATM ANET-ATM PLTR-ATM VRT-ATM IBM-ATM NVDA-ATM NVDA-d30 MRVL-ATM SPCX-ATM COHR-ATM INTC-ATM INTC-d30 NBIS-ATM SMCI-ATM SMCI-d30 |
| 2026-12-15 | paper | paper P3mgw | 6 | | | | +0.28 | BE-ATM PLTR-d30 VRT-ATM PLTR-ATM CRWD-ATM NBIS-d30 |
| 2026-12-15 | paper | paper P3mw | 6 | | | | +0.28 | BE-ATM PLTR-d30 VRT-ATM PLTR-ATM CRWD-ATM NBIS-d30 |
| 2026-12-15 | paper | paper P3w | 6 | | | | -0.49 | PLTR-d30 PLTR-ATM BE-ATM CRWD-ATM NBIS-d30 VRT-ATM |
| 2026-12-15 | paper | paper P4c1 | 6 | | | | -8.74 | PLTR-ATM PLTR-d30 BE-ATM SMCI-ATM INTC-ATM GOOG-ATM |
| 2026-12-15 | paper | paper P4c2 | 6 | | | | -16.56 | PLTR-ATM PLTR-d30 BE-ATM MRVL-ATM SMCI-ATM GLW-ATM |
| 2026-12-15 | paper | paper P4c3 | 5 | | | | -7.61 | GOOG-d30 PLTR-ATM BE-ATM SMCI-ATM MRVL-ATM |
| 2026-12-15 | paper | paper P4f | 17 | | | | -9.94 | PLTR-ATM BE-ATM COHR-ATM NBIS-ATM SPCX-ATM MRVL-ATM INTC-ATM INTC-d30 SMCI-ATM SMCI-d30 ANET-ATM NVDA-ATM NVDA-d30 IBM-ATM CRWV-ATM AMZN-ATM VRT-ATM |
| 2026-12-15 | paper | paper P4gf | 17 | | | | -9.94 | PLTR-ATM BE-ATM COHR-ATM NBIS-ATM SPCX-ATM MRVL-ATM INTC-ATM INTC-d30 SMCI-ATM SMCI-d30 ANET-ATM NVDA-ATM NVDA-d30 IBM-ATM CRWV-ATM AMZN-ATM VRT-ATM |
| 2026-12-15 | paper | paper P4gw | 6 | | | | -9.31 | BE-ATM PLTR-d30 NBIS-d30 PLTR-ATM VRT-ATM CRWD-ATM |
| 2026-12-15 | paper | paper P4mf | 17 | | | | -8.91 | PLTR-ATM AMZN-ATM CRWV-ATM BE-ATM ANET-ATM VRT-ATM INTC-d30 MRVL-ATM SMCI-ATM SMCI-d30 IBM-ATM INTC-ATM NBIS-ATM NVDA-ATM NVDA-d30 COHR-ATM SPCX-ATM |
| 2026-12-15 | paper | paper P4mgf | 17 | | | | -8.91 | PLTR-ATM AMZN-ATM CRWV-ATM BE-ATM ANET-ATM VRT-ATM INTC-d30 MRVL-ATM SMCI-ATM SMCI-d30 IBM-ATM INTC-ATM NBIS-ATM NVDA-ATM NVDA-d30 COHR-ATM SPCX-ATM |
| 2026-12-15 | paper | **paper P4mgw** | 6 | | | | +4.83 | BE-ATM PLTR-d30 VRT-ATM PLTR-ATM NBIS-d30 CRWD-ATM |
| 2026-12-15 | paper | **paper P4mw** | 6 | | | | +4.83 | BE-ATM PLTR-d30 VRT-ATM PLTR-ATM NBIS-d30 CRWD-ATM |
| 2026-12-15 | paper | paper P4w | 6 | | | | -9.31 | BE-ATM PLTR-d30 NBIS-d30 PLTR-ATM VRT-ATM CRWD-ATM |
| 2026-12-15 | paper | paper P5c1 | 6 | | | | +0.25 | PLTR-ATM PLTR-d30 INTC-ATM SMCI-ATM BE-ATM GOOG-ATM |
| 2026-12-15 | paper | paper P5c2 | 6 | | | | -8.42 | PLTR-ATM PLTR-d30 SMCI-ATM MRVL-ATM GLW-ATM BE-ATM |
| 2026-12-15 | paper | paper P5c3 | 5 | | | | -9.71 | GOOG-d30 PLTR-ATM SMCI-ATM MRVL-ATM BE-ATM |
| 2026-12-15 | paper | paper P5f | 17 | | | | -13.73 | COHR-ATM PLTR-ATM INTC-d30 NVDA-d30 MRVL-ATM NVDA-ATM ANET-ATM SPCX-ATM AMZN-ATM SMCI-ATM SMCI-d30 INTC-ATM BE-ATM CRWV-ATM VRT-ATM IBM-ATM NBIS-ATM |
| 2026-12-15 | paper | paper P5mf | 17 | | | | -13.16 | AMZN-ATM CRWV-ATM ANET-ATM PLTR-ATM VRT-ATM IBM-ATM NVDA-d30 INTC-d30 SPCX-ATM MRVL-ATM SMCI-ATM SMCI-d30 NVDA-ATM INTC-ATM NBIS-ATM BE-ATM COHR-ATM |
| 2026-12-15 | paper | paper P5mw | 6 | | | | -11.59 | BE-ATM PLTR-d30 VRT-ATM PLTR-ATM CRWD-ATM NBIS-d30 |
| 2026-12-15 | paper | paper P5w | 6 | | | | -13.91 | PLTR-d30 PLTR-ATM BE-ATM CRWD-ATM NBIS-d30 VRT-ATM |
| 2026-12-15 | paper | paper P7f | 17 | | | | -7.71 | PLTR-ATM BE-ATM COHR-ATM NBIS-ATM SPCX-ATM MRVL-ATM INTC-ATM INTC-d30 SMCI-ATM SMCI-d30 ANET-ATM NVDA-ATM NVDA-d30 IBM-ATM CRWV-ATM AMZN-ATM VRT-ATM |
| 2026-12-15 | paper | paper P7gf | 17 | | | | -7.71 | PLTR-ATM BE-ATM COHR-ATM NBIS-ATM SPCX-ATM MRVL-ATM INTC-ATM INTC-d30 SMCI-ATM SMCI-d30 ANET-ATM NVDA-ATM NVDA-d30 IBM-ATM CRWV-ATM AMZN-ATM VRT-ATM |
| 2026-12-15 | paper | paper P7gw | 6 | | | | -1.33 | BE-ATM PLTR-d30 NBIS-d30 PLTR-ATM CRWD-ATM VRT-ATM |
| 2026-12-15 | paper | paper P7mf | 17 | | | | -8.91 | PLTR-ATM AMZN-ATM CRWV-ATM BE-ATM ANET-ATM VRT-ATM INTC-d30 MRVL-ATM SMCI-ATM SMCI-d30 IBM-ATM INTC-ATM NBIS-ATM NVDA-ATM NVDA-d30 COHR-ATM SPCX-ATM |
| 2026-12-15 | paper | paper P7mgf | 17 | | | | -8.91 | PLTR-ATM AMZN-ATM CRWV-ATM BE-ATM ANET-ATM VRT-ATM INTC-d30 MRVL-ATM SMCI-ATM SMCI-d30 IBM-ATM INTC-ATM NBIS-ATM NVDA-ATM NVDA-d30 COHR-ATM SPCX-ATM |
| 2026-12-15 | paper | paper P7mgw | 6 | | | | +1.29 | BE-ATM PLTR-d30 VRT-ATM PLTR-ATM NBIS-d30 CRWD-ATM |
| 2026-12-15 | paper | paper P7mw | 6 | | | | +1.29 | BE-ATM PLTR-d30 VRT-ATM PLTR-ATM NBIS-d30 CRWD-ATM |
| 2026-12-15 | paper | paper P7w | 6 | | | | -1.33 | BE-ATM PLTR-d30 NBIS-d30 PLTR-ATM CRWD-ATM VRT-ATM |
| 2026-12-15 | paper | paper P8f | 17 | | | | -9.52 | PLTR-ATM BE-ATM CRWV-ATM COHR-ATM ANET-ATM SPCX-ATM MRVL-ATM INTC-ATM INTC-d30 NBIS-ATM SMCI-ATM SMCI-d30 VRT-ATM IBM-ATM NVDA-ATM NVDA-d30 AMZN-ATM |
| 2026-12-15 | paper | paper P8gf | 17 | | | | -9.52 | PLTR-ATM BE-ATM CRWV-ATM COHR-ATM ANET-ATM SPCX-ATM MRVL-ATM INTC-ATM INTC-d30 NBIS-ATM SMCI-ATM SMCI-d30 VRT-ATM IBM-ATM NVDA-ATM NVDA-d30 AMZN-ATM |
| 2026-12-15 | paper | paper P8gw | 6 | | | | -1.97 | BE-ATM VRT-ATM PLTR-d30 PLTR-ATM NBIS-d30 CRWD-ATM |
| 2026-12-15 | paper | paper P8w | 6 | | | | -1.97 | BE-ATM VRT-ATM PLTR-d30 PLTR-ATM NBIS-d30 CRWD-ATM |
| 2026-12-15 | paper | paper P9f | 17 | | | | -10.50 | PLTR-ATM BE-ATM AMZN-ATM CRWV-ATM COHR-ATM ANET-ATM SPCX-ATM MRVL-ATM INTC-ATM INTC-d30 NBIS-ATM SMCI-ATM VRT-ATM SMCI-d30 IBM-ATM NVDA-ATM NVDA-d30 |
| 2026-12-15 | paper | paper P9gf | 17 | | | | -10.50 | PLTR-ATM BE-ATM AMZN-ATM CRWV-ATM COHR-ATM ANET-ATM SPCX-ATM MRVL-ATM INTC-ATM INTC-d30 NBIS-ATM SMCI-ATM VRT-ATM SMCI-d30 IBM-ATM NVDA-ATM NVDA-d30 |
| 2026-12-15 | paper | paper P9gw | 6 | | | | -1.73 | BE-ATM PLTR-d30 VRT-ATM PLTR-ATM NBIS-d30 CRWD-ATM |
| 2026-12-15 | paper | paper P9w | 6 | | | | -1.73 | BE-ATM PLTR-d30 VRT-ATM PLTR-ATM NBIS-d30 CRWD-ATM |
| 2026-12-15 | paper | paper ST1 | 5 | | | | -3.62 | TSLA-ATM TSLA-d30 AMZN-ATM F-ATM HOOD-ATM |
| 2026-12-15 | paper | paper ST2 | 2 | | | | -8.27 | TSLA-ATM F-ATM |
| 2026-12-15 | shares | H14 picks (descriptive) | 4 | | | | +0.01 | HPE-C MCD-P MRVL-P RKLB-C |
| 2026-12-15 | shares | H15 (H13 picks) | 5 | | | | +0.21 | HPE-C MCD-P GLW-P BKNG-P RKLB-C |
| 2026-12-15 | shares | **H16 pullback limit (filled)** | 2 | | | | +2.23 | GLW-P RKLB-C |
| 2026-12-15 | shares | H17 compression at a level | 5 | | | | -0.82 | INTC-S CRWD-S ANET-S LRCX-S TJX-L |
| 2026-12-15 | shares | H18 RSI(2) 5-day (by signal date) | 2 | | | | +0.25 | ORCL-- IBM-1 |
| 2026-12-15 | shares | OLD top 5 (descriptive) | 5 | | | | +0.19 | IBM-P GLW-P C-P BKNG-P TJX-P |
| 2026-12-14 | direction | H11 GV-B M1 + VT | 3 | 1 / 1 | +0.00 | -0.67 (3) | | MCD-C ORCL-C RKLB-C |
| 2026-12-14 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 2 / 3 | -0.20 | -0.20 (5) | | MRVL-C GLW-C BKNG-P GOOG-C MRNA-P |
| 2026-12-14 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 2 / 3 | -0.20 | -0.20 (5) | | GLW-C APH-C VRT-C MRNA-P BKNG-P |
| 2026-12-14 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 1 / 4 | -0.60 | -0.60 (5) | | MRVL-C GLW-C BKNG-P GOOG-C BE-C |
| 2026-12-14 | direction | **H7 top5 not moved > +0.5 %** | 1 | 1 / 0 | +1.00 | +1.00 (1) | | MRNA-P |
| 2026-12-14 | direction | H8 top5 1H orange/red | 1 | 0 / 1 | -1.00 | -1.00 (1) | | MRVL-C |
| 2026-12-14 | direction | H9 SPY against the gap (+/-0.5 %) | 1 | 0 / 1 | -1.00 | pending | | SPY-S gap +0.31% 13:00 +1.43% |
| 2026-12-14 | direction | OLD top5 (all) | 5 | 1 / 3 | -0.40 | -0.20 (5) | | SPCX-C SHOP-C MRVL-C GOOG-C MRNA-P |
| 2026-12-14 | direction | random same-side control | 5 | 0 / 5 | -1.00 | -1.00 (5) | | ACN-C INTC-C ADBE-C COHR-C HOOD-P |
| 2026-12-14 | direction (options flow) | **F1 options flow (P1 day after)** | 20 | 7 / 10 | -0.15 | n/a | | SMCI-L COIN-L MSTR-L NFLX-L NVDA-L NBIS-L MRNA-L MRVL-L SPCX-L GLW-L BA-S C-S MS-S UBER-S CSCO-S SHOP-S ABBV-S NXPI-S HPE-S NKE-S |
| 2026-12-14 | direction (options flow) | **F3 options flow (P1 day after)** | 20 | 7 / 10 | -0.15 | n/a | | BKNG-S TJX-S MSTR-S HPE-S GLW-S KLAC-S CSCO-S BE-S NBIS-S COHR-S NKE-L C-L MRNA-L SMCI-L ACN-L CRM-L ARM-L XOM-L MRK-L CRWD-L |
| 2026-12-14 | paper | paper P0c1 | 5 | | | | +1.20 | INTC-ATM INTC-d30 NVDA-ATM NVDA-d30 PLTR-ATM |
| 2026-12-14 | paper | paper P0f | 11 | | | | +9.96 | ARM-d30 ARM-ATM VRT-ATM MRVL-ATM MRVL-d30 PLTR-ATM COHR-ATM CRWD-ATM IBM-ATM IBM-d30 NBIS-ATM |
| 2026-12-14 | paper | paper P0w | 3 | | | | -16.28 | BE-ATM BE-d30 KLAC-ATM |
| 2026-12-14 | paper | paper P10c1 | 5 | | | | -7.32 | PLTR-ATM INTC-ATM INTC-d30 NVDA-ATM NVDA-d30 |
| 2026-12-14 | paper | paper P10f | 11 | | | | -0.05 | ARM-ATM ARM-d30 PLTR-ATM VRT-ATM COHR-ATM MRVL-ATM MRVL-d30 CRWD-ATM NBIS-ATM IBM-ATM IBM-d30 |
| 2026-12-14 | paper | paper P10w | 3 | | | | -21.88 | KLAC-ATM BE-ATM BE-d30 |
| 2026-12-14 | paper | paper P1f | 11 | | | | +9.96 | ARM-d30 ARM-ATM VRT-ATM MRVL-ATM MRVL-d30 PLTR-ATM COHR-ATM CRWD-ATM IBM-ATM IBM-d30 NBIS-ATM |
| 2026-12-14 | paper | paper P1mf | 11 | | | | -0.05 | ARM-ATM ARM-d30 PLTR-ATM VRT-ATM COHR-ATM MRVL-ATM MRVL-d30 CRWD-ATM NBIS-ATM IBM-ATM IBM-d30 |
| 2026-12-14 | paper | paper P1mw | 3 | | | | -21.88 | KLAC-ATM BE-ATM BE-d30 |
| 2026-12-14 | paper | paper P1w | 3 | | | | -16.28 | BE-ATM BE-d30 KLAC-ATM |
| 2026-12-14 | paper | paper P2f | 11 | | | | +9.96 | ARM-d30 ARM-ATM VRT-ATM MRVL-ATM MRVL-d30 PLTR-ATM COHR-ATM CRWD-ATM IBM-ATM IBM-d30 NBIS-ATM |
| 2026-12-14 | paper | paper P2mf | 11 | | | | -0.05 | ARM-ATM ARM-d30 PLTR-ATM VRT-ATM COHR-ATM MRVL-ATM MRVL-d30 CRWD-ATM NBIS-ATM IBM-ATM IBM-d30 |
| 2026-12-14 | paper | paper P2mw | 3 | | | | -21.88 | KLAC-ATM BE-ATM BE-d30 |
| 2026-12-14 | paper | paper P2w | 3 | | | | -16.28 | BE-ATM BE-d30 KLAC-ATM |
| 2026-12-14 | paper | paper P3f | 11 | | | | +9.96 | ARM-d30 ARM-ATM VRT-ATM MRVL-ATM MRVL-d30 PLTR-ATM COHR-ATM CRWD-ATM IBM-ATM IBM-d30 NBIS-ATM |
| 2026-12-14 | paper | paper P3mf | 11 | | | | -0.05 | ARM-ATM ARM-d30 PLTR-ATM VRT-ATM COHR-ATM MRVL-ATM MRVL-d30 CRWD-ATM NBIS-ATM IBM-ATM IBM-d30 |
| 2026-12-14 | paper | paper P3mw | 3 | | | | -21.88 | KLAC-ATM BE-ATM BE-d30 |
| 2026-12-14 | paper | paper P3w | 3 | | | | -14.78 | BE-ATM BE-d30 KLAC-ATM |
| 2026-12-14 | paper | paper P4c1 | 5 | | | | +1.20 | INTC-ATM INTC-d30 NVDA-ATM NVDA-d30 PLTR-ATM |
| 2026-12-14 | paper | paper P4f | 11 | | | | +18.37 | ARM-d30 ARM-ATM VRT-ATM MRVL-ATM MRVL-d30 PLTR-ATM COHR-ATM CRWD-ATM IBM-ATM IBM-d30 NBIS-ATM |
| 2026-12-14 | paper | **paper P4mf** | 11 | | | | +28.35 | ARM-ATM ARM-d30 PLTR-ATM VRT-ATM COHR-ATM MRVL-ATM MRVL-d30 CRWD-ATM NBIS-ATM IBM-ATM IBM-d30 |
| 2026-12-14 | paper | paper P4mw | 3 | | | | -21.88 | KLAC-ATM BE-ATM BE-d30 |
| 2026-12-14 | paper | paper P4w | 3 | | | | -25.34 | BE-ATM BE-d30 KLAC-ATM |
| 2026-12-14 | paper | paper P5c1 | 5 | | | | -13.26 | INTC-d30 INTC-ATM NVDA-ATM NVDA-d30 PLTR-ATM |
| 2026-12-14 | paper | paper P5f | 11 | | | | +7.40 | ARM-d30 ARM-ATM VRT-ATM MRVL-ATM MRVL-d30 PLTR-ATM IBM-ATM IBM-d30 COHR-ATM CRWD-ATM NBIS-ATM |
| 2026-12-14 | paper | paper P5mf | 11 | | | | -0.88 | ARM-ATM ARM-d30 PLTR-ATM VRT-ATM COHR-ATM MRVL-ATM MRVL-d30 CRWD-ATM NBIS-ATM IBM-ATM IBM-d30 |
| 2026-12-14 | paper | paper P5mw | 3 | | | | -21.88 | KLAC-ATM BE-ATM BE-d30 |
| 2026-12-14 | paper | paper P5w | 3 | | | | -23.50 | BE-d30 BE-ATM KLAC-ATM |
| 2026-12-14 | paper | paper P7f | 11 | | | | +9.96 | ARM-d30 ARM-ATM VRT-ATM MRVL-ATM MRVL-d30 PLTR-ATM COHR-ATM CRWD-ATM IBM-ATM IBM-d30 NBIS-ATM |
| 2026-12-14 | paper | paper P7mf | 11 | | | | -0.05 | ARM-ATM ARM-d30 PLTR-ATM VRT-ATM COHR-ATM MRVL-ATM MRVL-d30 CRWD-ATM NBIS-ATM IBM-ATM IBM-d30 |
| 2026-12-14 | paper | paper P7mw | 3 | | | | -21.88 | KLAC-ATM BE-ATM BE-d30 |
| 2026-12-14 | paper | paper P7w | 3 | | | | -16.28 | BE-ATM BE-d30 KLAC-ATM |
| 2026-12-14 | paper | paper P8f | 11 | | | | +3.69 | ARM-d30 ARM-ATM VRT-ATM COHR-ATM MRVL-ATM MRVL-d30 NBIS-ATM PLTR-ATM CRWD-ATM IBM-ATM IBM-d30 |
| 2026-12-14 | paper | paper P8w | 3 | | | | -23.54 | KLAC-ATM BE-ATM BE-d30 |
| 2026-12-14 | paper | paper P9f | 11 | | | | -0.05 | ARM-ATM ARM-d30 PLTR-ATM VRT-ATM COHR-ATM MRVL-ATM MRVL-d30 CRWD-ATM NBIS-ATM IBM-ATM IBM-d30 |
| 2026-12-14 | paper | paper P9w | 3 | | | | -22.69 | KLAC-ATM BE-ATM BE-d30 |
| 2026-12-14 | paper | paper ST1 | 2 | | | | -7.42 | MCHP-ATM ON-ATM |
| 2026-12-14 | paper | paper ST2 | 2 | | | | -7.45 | MCHP-ATM ON-ATM |
| 2026-12-14 | shares | H14 picks (descriptive) | 5 | | | | +0.16 | MRVL-C GLW-C BKNG-P GOOG-C BE-C |
| 2026-12-14 | shares | H15 (H13 picks) | 5 | | | | +0.39 | MRVL-C GLW-C BKNG-P GOOG-C MRNA-P |
| 2026-12-14 | shares | **H16 pullback limit (filled)** | 2 | | | | +1.55 | BKNG-P MRNA-P |
| 2026-12-14 | shares | H17 compression at a level | 5 | | | | +1.37 | LRCX-S IBM-S PLTR-S NVDA-S MRNA-S |
| 2026-12-14 | shares | OLD top 5 (descriptive) | 5 | | | | -0.11 | SPCX-C SHOP-C MRVL-C GOOG-C MRNA-P |
| 2026-12-11 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 0 / 4 | -0.80 | -0.80 (5) | | HOOD-P NXPI-P MSTR-P BE-P BA-C |
| 2026-12-11 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 0 / 4 | -0.80 | -0.80 (5) | | NXPI-P RKLB-P MSTR-P MCD-C NBIS-P |
| 2026-12-11 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 0 / 5 | -1.00 | -0.80 (5) | | HOOD-P NXPI-P MSTR-P SPCX-P RKLB-P |
| 2026-12-11 | direction | H8 top5 1H orange/red | 1 | 0 / 1 | -1.00 | -1.00 (1) | | QCOM-P |
| 2026-12-11 | direction | OLD top5 (all) | 5 | 0 / 4 | -0.80 | -0.80 (5) | | INTC-P QCOM-P BE-P HOOD-P BA-C |
| 2026-12-11 | direction | **random same-side control** | 5 | 1 / 3 | -0.40 | -1.00 (5) | | VRT-P INTC-P ARM-P BA-C BE-P |
| 2026-12-11 | direction (options flow) | F1 options flow (P1 day after) | 20 | 7 / 7 | +0.00 | n/a | | MSTR-L KLAC-L NFLX-L NVDA-L SPCX-L CRM-L NBIS-L NOW-L ACN-L ADBE-L BA-S MS-S NKE-S UBER-S LRCX-S GLW-S QCOM-S PLTR-S SMCI-S MCD-S |
| 2026-12-11 | direction (options flow) | **F3 options flow (P1 day after)** | 20 | 10 / 8 | +0.10 | n/a | | APH-S GILD-S QCOM-S ARM-S MRNA-S NBIS-S COIN-S PLTR-S SPCX-S MS-S BKNG-L KLAC-L VRT-L NXPI-L CSCO-L COHR-L HOOD-L MRK-L GLW-L ANET-L |
| 2026-12-11 | paper | **paper P0c1** | 3 | | | | -3.87 | NVDA-ATM NVDA-d30 GLW-ATM |
| 2026-12-11 | paper | paper P0c2 | 4 | | | | -12.96 | HOOD-ATM MSTR-ATM CRWD-ATM CRWD-d30 |
| 2026-12-11 | paper | paper P0f | 26 | | | | -4.26 | BE-ATM BE-d30 INTC-ATM NVDA-ATM NVDA-d30 MRVL-d30 MRVL-ATM GOOG-ATM CRWV-ATM NBIS-ATM NBIS-d30 HOOD-ATM HOOD-d30 ARM-ATM COIN-ATM COIN-d30 AMZN-ATM AMZN-d30 CRWD-ATM VRT-ATM HPE-ATM SMCI-ATM SMCI-d30 RKLB-d30 MS-ATM ANET-ATM |
| 2026-12-11 | paper | paper P0w | 8 | | | | -9.11 | AMZN-ATM AMZN-d30 CRWD-d30 NVDA-d30 NVDA-ATM RKLB-ATM MS-ATM QCOM-ATM |
| 2026-12-11 | paper | paper P10c1 | 3 | | | | -14.89 | NVDA-ATM NVDA-d30 GLW-ATM |
| 2026-12-11 | paper | paper P10c2 | 4 | | | | -25.40 | HOOD-ATM MSTR-ATM CRWD-d30 CRWD-ATM |
| 2026-12-11 | paper | paper P10f | 26 | | | | -11.36 | BE-ATM BE-d30 CRWD-ATM AMZN-ATM AMZN-d30 MRVL-ATM MRVL-d30 NVDA-d30 NVDA-ATM GOOG-ATM ARM-ATM ANET-ATM NBIS-ATM NBIS-d30 INTC-ATM COIN-ATM COIN-d30 HOOD-d30 HOOD-ATM SMCI-ATM SMCI-d30 CRWV-ATM HPE-ATM MS-ATM RKLB-d30 VRT-ATM |
| 2026-12-11 | paper | paper P10w | 8 | | | | -21.57 | AMZN-ATM AMZN-d30 CRWD-d30 NVDA-ATM NVDA-d30 QCOM-ATM RKLB-ATM MS-ATM |
| 2026-12-11 | paper | paper P1f | 26 | | | | -4.26 | BE-ATM BE-d30 INTC-ATM NVDA-ATM NVDA-d30 MRVL-d30 MRVL-ATM GOOG-ATM CRWV-ATM NBIS-ATM NBIS-d30 HOOD-ATM HOOD-d30 ARM-ATM COIN-ATM COIN-d30 AMZN-ATM AMZN-d30 CRWD-ATM VRT-ATM HPE-ATM SMCI-ATM SMCI-d30 RKLB-d30 MS-ATM ANET-ATM |
| 2026-12-11 | paper | paper P1mf | 26 | | | | -11.36 | BE-ATM BE-d30 CRWD-ATM AMZN-ATM AMZN-d30 MRVL-ATM MRVL-d30 NVDA-d30 NVDA-ATM GOOG-ATM ARM-ATM ANET-ATM NBIS-ATM NBIS-d30 INTC-ATM COIN-ATM COIN-d30 HOOD-d30 HOOD-ATM SMCI-ATM SMCI-d30 CRWV-ATM HPE-ATM MS-ATM RKLB-d30 VRT-ATM |
| 2026-12-11 | paper | paper P1mw | 8 | | | | -21.57 | AMZN-ATM AMZN-d30 CRWD-d30 NVDA-ATM NVDA-d30 QCOM-ATM RKLB-ATM MS-ATM |
| 2026-12-11 | paper | paper P1w | 8 | | | | -9.11 | AMZN-ATM AMZN-d30 CRWD-d30 NVDA-d30 NVDA-ATM RKLB-ATM MS-ATM QCOM-ATM |
| 2026-12-11 | paper | paper P2f | 26 | | | | -4.26 | BE-ATM BE-d30 INTC-ATM NVDA-ATM NVDA-d30 MRVL-d30 MRVL-ATM GOOG-ATM CRWV-ATM NBIS-ATM NBIS-d30 HOOD-ATM HOOD-d30 ARM-ATM COIN-ATM COIN-d30 AMZN-ATM AMZN-d30 CRWD-ATM VRT-ATM HPE-ATM SMCI-ATM SMCI-d30 RKLB-d30 MS-ATM ANET-ATM |
| 2026-12-11 | paper | paper P2mf | 26 | | | | -11.36 | BE-ATM BE-d30 CRWD-ATM AMZN-ATM AMZN-d30 MRVL-ATM MRVL-d30 NVDA-d30 NVDA-ATM GOOG-ATM ARM-ATM ANET-ATM NBIS-ATM NBIS-d30 INTC-ATM COIN-ATM COIN-d30 HOOD-d30 HOOD-ATM SMCI-ATM SMCI-d30 CRWV-ATM HPE-ATM MS-ATM RKLB-d30 VRT-ATM |
| 2026-12-11 | paper | paper P2mw | 8 | | | | -21.57 | AMZN-ATM AMZN-d30 CRWD-d30 NVDA-ATM NVDA-d30 QCOM-ATM RKLB-ATM MS-ATM |
| 2026-12-11 | paper | paper P2w | 8 | | | | -9.11 | AMZN-ATM AMZN-d30 CRWD-d30 NVDA-d30 NVDA-ATM RKLB-ATM MS-ATM QCOM-ATM |
| 2026-12-11 | paper | paper P3f | 26 | | | | -8.19 | BE-ATM BE-d30 INTC-ATM MRVL-d30 MRVL-ATM NVDA-d30 NVDA-ATM GOOG-ATM CRWV-ATM ARM-ATM AMZN-ATM AMZN-d30 HPE-ATM RKLB-d30 HOOD-ATM HOOD-d30 ANET-ATM COIN-ATM COIN-d30 CRWD-ATM MS-ATM NBIS-ATM NBIS-d30 SMCI-ATM SMCI-d30 VRT-ATM |
| 2026-12-11 | paper | paper P3mf | 26 | | | | -15.72 | BE-ATM BE-d30 CRWD-ATM AMZN-ATM AMZN-d30 MRVL-ATM MRVL-d30 NVDA-d30 NVDA-ATM GOOG-ATM ARM-ATM ANET-ATM INTC-ATM COIN-ATM COIN-d30 CRWV-ATM HOOD-ATM HOOD-d30 HPE-ATM RKLB-d30 MS-ATM NBIS-ATM NBIS-d30 SMCI-ATM SMCI-d30 VRT-ATM |
| 2026-12-11 | paper | paper P3mw | 8 | | | | -21.57 | AMZN-ATM AMZN-d30 CRWD-d30 NVDA-ATM NVDA-d30 QCOM-ATM RKLB-ATM MS-ATM |
| 2026-12-11 | paper | paper P3w | 8 | | | | -12.82 | NVDA-d30 NVDA-ATM AMZN-ATM AMZN-d30 CRWD-d30 RKLB-ATM MS-ATM QCOM-ATM |
| 2026-12-11 | paper | **paper P4c1** | 3 | | | | -3.87 | NVDA-ATM NVDA-d30 GLW-ATM |
| 2026-12-11 | paper | paper P4c2 | 4 | | | | -12.96 | HOOD-ATM MSTR-ATM CRWD-ATM CRWD-d30 |
| 2026-12-11 | paper | paper P4f | 26 | | | | -4.26 | BE-ATM BE-d30 INTC-ATM NVDA-ATM NVDA-d30 MRVL-d30 MRVL-ATM GOOG-ATM CRWV-ATM NBIS-ATM NBIS-d30 HOOD-ATM HOOD-d30 ARM-ATM COIN-ATM COIN-d30 AMZN-ATM AMZN-d30 CRWD-ATM VRT-ATM HPE-ATM SMCI-ATM SMCI-d30 RKLB-d30 MS-ATM ANET-ATM |
| 2026-12-11 | paper | paper P4mf | 26 | | | | -11.36 | BE-ATM BE-d30 CRWD-ATM AMZN-ATM AMZN-d30 MRVL-ATM MRVL-d30 NVDA-d30 NVDA-ATM GOOG-ATM ARM-ATM ANET-ATM NBIS-ATM NBIS-d30 INTC-ATM COIN-ATM COIN-d30 HOOD-d30 HOOD-ATM SMCI-ATM SMCI-d30 CRWV-ATM HPE-ATM MS-ATM RKLB-d30 VRT-ATM |
| 2026-12-11 | paper | paper P4mw | 8 | | | | -21.57 | AMZN-ATM AMZN-d30 CRWD-d30 NVDA-ATM NVDA-d30 QCOM-ATM RKLB-ATM MS-ATM |
| 2026-12-11 | paper | paper P4w | 8 | | | | -9.11 | AMZN-ATM AMZN-d30 CRWD-d30 NVDA-d30 NVDA-ATM RKLB-ATM MS-ATM QCOM-ATM |
| 2026-12-11 | paper | paper P5c1 | 3 | | | | -7.78 | NVDA-d30 NVDA-ATM GLW-ATM |
| 2026-12-11 | paper | paper P5c2 | 4 | | | | -11.71 | CRWD-ATM CRWD-d30 MSTR-ATM HOOD-ATM |
| 2026-12-11 | paper | paper P5f | 26 | | | | -10.94 | BE-ATM BE-d30 INTC-ATM MRVL-d30 MRVL-ATM NVDA-d30 NVDA-ATM GOOG-ATM ARM-ATM AMZN-d30 HPE-ATM AMZN-ATM CRWD-ATM HOOD-d30 RKLB-d30 HOOD-ATM SMCI-d30 NBIS-d30 CRWV-ATM ANET-ATM MS-ATM VRT-ATM SMCI-ATM COIN-ATM COIN-d30 NBIS-ATM |
| 2026-12-11 | paper | paper P5mf | 26 | | | | -19.35 | BE-ATM BE-d30 CRWD-ATM AMZN-ATM AMZN-d30 MRVL-ATM MRVL-d30 NVDA-d30 NVDA-ATM GOOG-ATM ARM-ATM ANET-ATM INTC-ATM COIN-ATM COIN-d30 HOOD-ATM HOOD-d30 HPE-ATM NBIS-d30 RKLB-d30 CRWV-ATM MS-ATM SMCI-d30 VRT-ATM SMCI-ATM NBIS-ATM |
| 2026-12-11 | paper | paper P5mw | 8 | | | | -21.57 | AMZN-ATM AMZN-d30 CRWD-d30 NVDA-ATM NVDA-d30 QCOM-ATM RKLB-ATM MS-ATM |
| 2026-12-11 | paper | paper P5w | 8 | | | | -13.44 | AMZN-d30 CRWD-d30 NVDA-d30 AMZN-ATM NVDA-ATM RKLB-ATM MS-ATM QCOM-ATM |
| 2026-12-11 | paper | paper P6 | 1 | | | | -11.98 | QCOM-ATM |
| 2026-12-11 | paper | paper P6m | 1 | | | |  | QCOM-ATM |
| 2026-12-11 | paper | paper P7f | 26 | | | | -4.26 | BE-ATM BE-d30 INTC-ATM NVDA-ATM NVDA-d30 MRVL-d30 MRVL-ATM GOOG-ATM CRWV-ATM NBIS-ATM NBIS-d30 HOOD-ATM HOOD-d30 ARM-ATM COIN-ATM COIN-d30 AMZN-ATM AMZN-d30 CRWD-ATM VRT-ATM HPE-ATM SMCI-ATM SMCI-d30 RKLB-d30 MS-ATM ANET-ATM |
| 2026-12-11 | paper | paper P7mf | 26 | | | | -11.36 | BE-ATM BE-d30 CRWD-ATM AMZN-ATM AMZN-d30 MRVL-ATM MRVL-d30 NVDA-d30 NVDA-ATM GOOG-ATM ARM-ATM ANET-ATM NBIS-ATM NBIS-d30 INTC-ATM COIN-ATM COIN-d30 HOOD-d30 HOOD-ATM SMCI-ATM SMCI-d30 CRWV-ATM HPE-ATM MS-ATM RKLB-d30 VRT-ATM |
| 2026-12-11 | paper | paper P7mw | 8 | | | | -21.57 | AMZN-ATM AMZN-d30 CRWD-d30 NVDA-ATM NVDA-d30 QCOM-ATM RKLB-ATM MS-ATM |
| 2026-12-11 | paper | paper P7w | 8 | | | | -9.11 | AMZN-ATM AMZN-d30 CRWD-d30 NVDA-d30 NVDA-ATM RKLB-ATM MS-ATM QCOM-ATM |
| 2026-12-11 | paper | paper P8f | 26 | | | | -4.68 | BE-ATM BE-d30 INTC-ATM CRWD-ATM AMZN-ATM AMZN-d30 MRVL-d30 MRVL-ATM NVDA-d30 NVDA-ATM GOOG-ATM ARM-ATM ANET-ATM CRWV-ATM HOOD-ATM HOOD-d30 NBIS-d30 NBIS-ATM COIN-ATM COIN-d30 VRT-ATM HPE-ATM SMCI-ATM SMCI-d30 RKLB-d30 MS-ATM |
| 2026-12-11 | paper | paper P8w | 8 | | | | -18.67 | CRWD-d30 NVDA-ATM NVDA-d30 AMZN-ATM AMZN-d30 QCOM-ATM RKLB-ATM MS-ATM |
| 2026-12-11 | paper | paper P9f | 26 | | | | -6.87 | BE-ATM BE-d30 INTC-ATM CRWD-ATM AMZN-ATM AMZN-d30 MRVL-ATM MRVL-d30 NVDA-d30 NVDA-ATM GOOG-ATM ARM-ATM ANET-ATM CRWV-ATM HOOD-ATM HOOD-d30 NBIS-d30 NBIS-ATM COIN-ATM COIN-d30 VRT-ATM HPE-ATM SMCI-ATM SMCI-d30 RKLB-d30 MS-ATM |
| 2026-12-11 | paper | paper P9w | 8 | | | | -9.80 | AMZN-ATM AMZN-d30 CRWD-d30 NVDA-ATM NVDA-d30 QCOM-ATM RKLB-ATM MS-ATM |
| 2026-12-11 | shares | H14 picks (descriptive) | 5 | | | | -1.26 | HOOD-P NXPI-P MSTR-P SPCX-P RKLB-P |
| 2026-12-11 | shares | H15 (H13 picks) | 5 | | | | -1.18 | HOOD-P NXPI-P MSTR-P BE-P BA-C |
| 2026-12-11 | shares | H16 pullback limit (filled) | 5 | | | | -0.26 | HOOD-P NXPI-P MSTR-P BE-P BA-C |
| 2026-12-11 | shares | H17 compression at a level | 5 | | | | +0.12 | ADBE-S UBER-S MRNA-S NXPI-L GILD-S |
| 2026-12-11 | shares | **H18 RSI(2) 5-day (by signal date)** | 1 | | | | +0.98 | NFLX-- |
| 2026-12-11 | shares | OLD top 5 (descriptive) | 5 | | | | -1.20 | INTC-P QCOM-P BE-P HOOD-P BA-C |
| 2026-12-10 | direction | H11 GV-B M1 + VT | 5 | 0 / 5 | -1.00 | -0.60 (5) | | ADBE-P C-P INTC-P LRCX-P QCOM-P |
| 2026-12-10 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 0 / 4 | -0.80 | -1.00 (5) | | LRCX-C GOOG-C UBER-C C-C NBIS-C |
| 2026-12-10 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 2 / 3 | -0.20 | -0.20 (5) | | LRCX-C GOOG-C NOW-P NBIS-C COIN-P |
| 2026-12-10 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 1 / 3 | -0.40 | -0.60 (5) | | LRCX-C GOOG-C UBER-C C-C COIN-P |
| 2026-12-10 | direction | H7 top5 not moved > +0.5 % | 1 | 0 / 1 | -1.00 | -1.00 (1) | | BKNG-C |
| 2026-12-10 | direction | H8 top5 1H orange/red | 1 | 0 / 1 | -1.00 | -1.00 (1) | | COHR-C |
| 2026-12-10 | direction | **H9 SPY against the gap (+/-0.5 %)** | 1 | 1 / 0 | +1.00 | pending | | SPY-L gap -0.92% 13:00 -2.02% |
| 2026-12-10 | direction | OLD top5 (all) | 5 | 0 / 5 | -1.00 | -1.00 (5) | | NBIS-C COHR-C ARM-C VRT-C BKNG-C |
| 2026-12-10 | direction | random same-side control | 5 | 2 / 3 | -0.20 | -0.20 (5) | | COIN-P ACN-P INTC-C VRT-C C-C |
| 2026-12-10 | direction (options flow) | **F1 options flow (P1 day after)** | 20 | 9 / 9 | +0.00 | n/a | | BKNG-L NFLX-L ADBE-L UBER-L COIN-L NBIS-L SPCX-L MSTR-L GOOG-L SMCI-L MRNA-S IBM-S CRWD-S ACN-S SHOP-S MCD-S PLTR-S AMZN-S ANET-S NXPI-S |
| 2026-12-10 | direction (options flow) | F3 options flow (P1 day after) | 20 | 6 / 10 | -0.20 | n/a | | TJX-S CRWV-S IBM-S CSCO-S BKNG-S MRK-S ABBV-S XOM-S NXPI-S ANET-S GILD-L SHOP-L COIN-L QCOM-L NFLX-L NBIS-L MRNA-L HPE-L BE-L NVDA-L |
| 2026-12-10 | paper | paper P0 | 3 | | | | -9.93 | GOOG-ATM NBIS-ATM NBIS-d30 |
| 2026-12-10 | paper | paper P0c1 | 5 | | | | -5.05 | NBIS-ATM NBIS-d30 LRCX-ATM CRWV-d30 CRWD-ATM |
| 2026-12-10 | paper | paper P0c2 | 8 | | | | -10.97 | BE-ATM BE-d30 PLTR-ATM PLTR-d30 GOOG-ATM GOOG-d30 COIN-ATM CRWV-d30 |
| 2026-12-10 | paper | paper P0c3 | 5 | | | | -5.50 | BE-ATM BE-d30 GOOG-ATM CRWV-ATM MRVL-d30 |
| 2026-12-10 | paper | paper P0f | 19 | | | | +1.77 | NVDA-ATM NVDA-d30 AMZN-d30 BE-ATM BE-d30 SMCI-ATM CRWV-ATM NBIS-d30 NBIS-ATM GOOG-ATM HOOD-ATM LRCX-ATM COIN-ATM QCOM-ATM ARM-ATM ARM-d30 MRVL-ATM RKLB-ATM CRWD-d30 |
| 2026-12-10 | paper | paper P0g | 3 | | | | -9.93 | GOOG-ATM NBIS-ATM NBIS-d30 |
| 2026-12-10 | paper | paper P0gf | 19 | | | | +1.77 | NVDA-ATM NVDA-d30 AMZN-d30 BE-ATM BE-d30 SMCI-ATM CRWV-ATM NBIS-d30 NBIS-ATM GOOG-ATM HOOD-ATM LRCX-ATM COIN-ATM QCOM-ATM ARM-ATM ARM-d30 MRVL-ATM RKLB-ATM CRWD-d30 |
| 2026-12-10 | paper | paper P0gw | 17 | | | | +4.95 | GOOG-ATM NBIS-ATM NBIS-d30 BE-ATM BE-d30 CRWV-ATM VRT-d30 NVDA-d30 PLTR-d30 VRT-ATM MRVL-ATM PLTR-ATM INTC-d30 NVDA-ATM ANET-ATM COIN-ATM INTC-ATM |
| 2026-12-10 | paper | paper P0w | 17 | | | | +4.95 | GOOG-ATM NBIS-ATM NBIS-d30 BE-ATM BE-d30 CRWV-ATM VRT-d30 NVDA-d30 PLTR-d30 VRT-ATM MRVL-ATM PLTR-ATM INTC-d30 NVDA-ATM ANET-ATM COIN-ATM INTC-ATM |
| 2026-12-10 | paper | paper P1 | 3 | | | | -9.93 | GOOG-ATM NBIS-ATM NBIS-d30 |
| 2026-12-10 | paper | paper P10 | 3 | | | | -37.60 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P10c1 | 5 | | | | -12.43 | CRWD-ATM LRCX-ATM NBIS-ATM NBIS-d30 CRWV-d30 |
| 2026-12-10 | paper | paper P10c2 | 8 | | | | -30.42 | COIN-ATM BE-ATM BE-d30 PLTR-ATM PLTR-d30 GOOG-d30 CRWV-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P10c3 | 5 | | | | -22.82 | BE-ATM BE-d30 CRWV-ATM MRVL-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P10f | 19 | | | | -22.66 | NVDA-ATM BE-ATM BE-d30 CRWV-ATM NBIS-ATM NBIS-d30 NVDA-d30 SMCI-ATM AMZN-d30 GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 RKLB-ATM LRCX-ATM QCOM-ATM CRWD-d30 MRVL-ATM COIN-ATM |
| 2026-12-10 | paper | paper P10g | 3 | | | | -37.60 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P10gf | 19 | | | | -22.66 | NVDA-ATM BE-ATM BE-d30 CRWV-ATM NBIS-ATM NBIS-d30 NVDA-d30 SMCI-ATM AMZN-d30 GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 RKLB-ATM LRCX-ATM QCOM-ATM CRWD-d30 MRVL-ATM COIN-ATM |
| 2026-12-10 | paper | paper P10gw | 17 | | | | -6.63 | BE-ATM BE-d30 NBIS-ATM NBIS-d30 COIN-ATM PLTR-ATM PLTR-d30 VRT-ATM VRT-d30 ANET-ATM MRVL-ATM NVDA-d30 CRWV-ATM INTC-d30 INTC-ATM NVDA-ATM GOOG-ATM |
| 2026-12-10 | paper | paper P10w | 17 | | | | -6.63 | BE-ATM BE-d30 NBIS-ATM NBIS-d30 COIN-ATM PLTR-ATM PLTR-d30 VRT-ATM VRT-d30 ANET-ATM MRVL-ATM NVDA-d30 CRWV-ATM INTC-d30 INTC-ATM NVDA-ATM GOOG-ATM |
| 2026-12-10 | paper | paper P1f | 19 | | | | +1.77 | NVDA-ATM NVDA-d30 AMZN-d30 BE-ATM BE-d30 SMCI-ATM CRWV-ATM NBIS-d30 NBIS-ATM GOOG-ATM HOOD-ATM LRCX-ATM COIN-ATM QCOM-ATM ARM-ATM ARM-d30 MRVL-ATM RKLB-ATM CRWD-d30 |
| 2026-12-10 | paper | paper P1m | 3 | | | | -37.60 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P1mf | 19 | | | | -22.66 | NVDA-ATM BE-ATM BE-d30 CRWV-ATM NBIS-ATM NBIS-d30 NVDA-d30 SMCI-ATM AMZN-d30 GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 RKLB-ATM LRCX-ATM QCOM-ATM CRWD-d30 MRVL-ATM COIN-ATM |
| 2026-12-10 | paper | paper P1mw | 17 | | | | -6.63 | BE-ATM BE-d30 NBIS-ATM NBIS-d30 COIN-ATM PLTR-ATM PLTR-d30 VRT-ATM VRT-d30 ANET-ATM MRVL-ATM NVDA-d30 CRWV-ATM INTC-d30 INTC-ATM NVDA-ATM GOOG-ATM |
| 2026-12-10 | paper | paper P1w | 17 | | | | +4.95 | GOOG-ATM NBIS-ATM NBIS-d30 BE-ATM BE-d30 CRWV-ATM VRT-d30 NVDA-d30 PLTR-d30 VRT-ATM MRVL-ATM PLTR-ATM INTC-d30 NVDA-ATM ANET-ATM COIN-ATM INTC-ATM |
| 2026-12-10 | paper | paper P2 | 3 | | | | -9.93 | GOOG-ATM NBIS-ATM NBIS-d30 |
| 2026-12-10 | paper | paper P2f | 19 | | | | +1.77 | NVDA-ATM NVDA-d30 AMZN-d30 BE-ATM BE-d30 SMCI-ATM CRWV-ATM NBIS-d30 NBIS-ATM GOOG-ATM HOOD-ATM LRCX-ATM COIN-ATM QCOM-ATM ARM-ATM ARM-d30 MRVL-ATM RKLB-ATM CRWD-d30 |
| 2026-12-10 | paper | paper P2g | 3 | | | | -9.93 | GOOG-ATM NBIS-ATM NBIS-d30 |
| 2026-12-10 | paper | paper P2gf | 19 | | | | +1.77 | NVDA-ATM NVDA-d30 AMZN-d30 BE-ATM BE-d30 SMCI-ATM CRWV-ATM NBIS-d30 NBIS-ATM GOOG-ATM HOOD-ATM LRCX-ATM COIN-ATM QCOM-ATM ARM-ATM ARM-d30 MRVL-ATM RKLB-ATM CRWD-d30 |
| 2026-12-10 | paper | paper P2gw | 17 | | | | +4.95 | GOOG-ATM NBIS-ATM NBIS-d30 BE-ATM BE-d30 CRWV-ATM VRT-d30 NVDA-d30 PLTR-d30 VRT-ATM MRVL-ATM PLTR-ATM INTC-d30 NVDA-ATM ANET-ATM COIN-ATM INTC-ATM |
| 2026-12-10 | paper | paper P2m | 3 | | | | -37.60 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P2mf | 19 | | | | -22.66 | NVDA-ATM BE-ATM BE-d30 CRWV-ATM NBIS-ATM NBIS-d30 NVDA-d30 SMCI-ATM AMZN-d30 GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 RKLB-ATM LRCX-ATM QCOM-ATM CRWD-d30 MRVL-ATM COIN-ATM |
| 2026-12-10 | paper | paper P2mg | 3 | | | | -37.60 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P2mgf | 19 | | | | -22.66 | NVDA-ATM BE-ATM BE-d30 CRWV-ATM NBIS-ATM NBIS-d30 NVDA-d30 SMCI-ATM AMZN-d30 GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 RKLB-ATM LRCX-ATM QCOM-ATM CRWD-d30 MRVL-ATM COIN-ATM |
| 2026-12-10 | paper | paper P2mgw | 17 | | | | -6.63 | BE-ATM BE-d30 NBIS-ATM NBIS-d30 COIN-ATM PLTR-ATM PLTR-d30 VRT-ATM VRT-d30 ANET-ATM MRVL-ATM NVDA-d30 CRWV-ATM INTC-d30 INTC-ATM NVDA-ATM GOOG-ATM |
| 2026-12-10 | paper | paper P2mw | 17 | | | | -6.63 | BE-ATM BE-d30 NBIS-ATM NBIS-d30 COIN-ATM PLTR-ATM PLTR-d30 VRT-ATM VRT-d30 ANET-ATM MRVL-ATM NVDA-d30 CRWV-ATM INTC-d30 INTC-ATM NVDA-ATM GOOG-ATM |
| 2026-12-10 | paper | paper P2w | 17 | | | | +4.95 | GOOG-ATM NBIS-ATM NBIS-d30 BE-ATM BE-d30 CRWV-ATM VRT-d30 NVDA-d30 PLTR-d30 VRT-ATM MRVL-ATM PLTR-ATM INTC-d30 NVDA-ATM ANET-ATM COIN-ATM INTC-ATM |
| 2026-12-10 | paper | paper P3 | 3 | | | | -11.78 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P3f | 19 | | | | -5.21 | CRWV-ATM NVDA-ATM NVDA-d30 BE-ATM BE-d30 AMZN-d30 SMCI-ATM NBIS-d30 NBIS-ATM GOOG-ATM HOOD-ATM LRCX-ATM RKLB-ATM ARM-ATM ARM-d30 MRVL-ATM COIN-ATM CRWD-d30 QCOM-ATM |
| 2026-12-10 | paper | paper P3g | 3 | | | | -11.78 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P3gf | 19 | | | | -5.21 | CRWV-ATM NVDA-ATM NVDA-d30 BE-ATM BE-d30 AMZN-d30 SMCI-ATM NBIS-d30 NBIS-ATM GOOG-ATM HOOD-ATM LRCX-ATM RKLB-ATM ARM-ATM ARM-d30 MRVL-ATM COIN-ATM CRWD-d30 QCOM-ATM |
| 2026-12-10 | paper | paper P3gw | 17 | | | | +5.34 | NBIS-ATM NBIS-d30 GOOG-ATM BE-ATM BE-d30 VRT-d30 NVDA-d30 PLTR-d30 VRT-ATM MRVL-ATM PLTR-ATM INTC-d30 NVDA-ATM ANET-ATM COIN-ATM CRWV-ATM INTC-ATM |
| 2026-12-10 | paper | paper P3m | 3 | | | | -37.60 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P3mf | 19 | | | | -22.66 | NVDA-ATM BE-ATM BE-d30 CRWV-ATM NBIS-ATM NBIS-d30 NVDA-d30 SMCI-ATM AMZN-d30 GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 RKLB-ATM LRCX-ATM QCOM-ATM CRWD-d30 MRVL-ATM COIN-ATM |
| 2026-12-10 | paper | paper P3mg | 3 | | | | -37.60 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P3mgf | 19 | | | | -22.66 | NVDA-ATM BE-ATM BE-d30 CRWV-ATM NBIS-ATM NBIS-d30 NVDA-d30 SMCI-ATM AMZN-d30 GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 RKLB-ATM LRCX-ATM QCOM-ATM CRWD-d30 MRVL-ATM COIN-ATM |
| 2026-12-10 | paper | paper P3mgw | 17 | | | | -6.42 | NBIS-ATM NBIS-d30 COIN-ATM PLTR-ATM PLTR-d30 BE-ATM BE-d30 VRT-ATM VRT-d30 ANET-ATM MRVL-ATM NVDA-d30 INTC-d30 INTC-ATM NVDA-ATM CRWV-ATM GOOG-ATM |
| 2026-12-10 | paper | paper P3mw | 17 | | | | -6.42 | NBIS-ATM NBIS-d30 COIN-ATM PLTR-ATM PLTR-d30 BE-ATM BE-d30 VRT-ATM VRT-d30 ANET-ATM MRVL-ATM NVDA-d30 INTC-d30 INTC-ATM NVDA-ATM CRWV-ATM GOOG-ATM |
| 2026-12-10 | paper | paper P3w | 17 | | | | +5.34 | NBIS-ATM NBIS-d30 GOOG-ATM BE-ATM BE-d30 VRT-d30 NVDA-d30 PLTR-d30 VRT-ATM MRVL-ATM PLTR-ATM INTC-d30 NVDA-ATM ANET-ATM COIN-ATM CRWV-ATM INTC-ATM |
| 2026-12-10 | paper | paper P4 | 3 | | | | -9.93 | GOOG-ATM NBIS-ATM NBIS-d30 |
| 2026-12-10 | paper | paper P4c1 | 5 | | | | -5.05 | NBIS-ATM NBIS-d30 LRCX-ATM CRWV-d30 CRWD-ATM |
| 2026-12-10 | paper | paper P4c2 | 8 | | | | -10.97 | BE-ATM BE-d30 PLTR-ATM PLTR-d30 GOOG-ATM GOOG-d30 COIN-ATM CRWV-d30 |
| 2026-12-10 | paper | paper P4c3 | 5 | | | | -5.50 | BE-ATM BE-d30 GOOG-ATM CRWV-ATM MRVL-d30 |
| 2026-12-10 | paper | paper P4f | 19 | | | | +1.53 | NVDA-ATM NVDA-d30 AMZN-d30 BE-ATM BE-d30 SMCI-ATM CRWV-ATM NBIS-d30 NBIS-ATM GOOG-ATM HOOD-ATM LRCX-ATM COIN-ATM QCOM-ATM ARM-ATM ARM-d30 MRVL-ATM RKLB-ATM CRWD-d30 |
| 2026-12-10 | paper | paper P4g | 3 | | | | -9.93 | GOOG-ATM NBIS-ATM NBIS-d30 |
| 2026-12-10 | paper | paper P4gf | 19 | | | | +1.53 | NVDA-ATM NVDA-d30 AMZN-d30 BE-ATM BE-d30 SMCI-ATM CRWV-ATM NBIS-d30 NBIS-ATM GOOG-ATM HOOD-ATM LRCX-ATM COIN-ATM QCOM-ATM ARM-ATM ARM-d30 MRVL-ATM RKLB-ATM CRWD-d30 |
| 2026-12-10 | paper | paper P4gw | 17 | | | | +6.20 | GOOG-ATM NBIS-ATM NBIS-d30 BE-ATM BE-d30 CRWV-ATM VRT-d30 NVDA-d30 PLTR-d30 VRT-ATM MRVL-ATM PLTR-ATM INTC-d30 NVDA-ATM ANET-ATM INTC-ATM COIN-ATM |
| 2026-12-10 | paper | paper P4m | 3 | | | | -37.60 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P4mf | 19 | | | | -22.66 | NVDA-ATM BE-ATM BE-d30 CRWV-ATM NBIS-ATM NBIS-d30 NVDA-d30 SMCI-ATM AMZN-d30 GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 RKLB-ATM LRCX-ATM QCOM-ATM CRWD-d30 MRVL-ATM COIN-ATM |
| 2026-12-10 | paper | paper P4mg | 3 | | | | -37.60 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P4mgf | 19 | | | | -22.66 | NVDA-ATM BE-ATM BE-d30 CRWV-ATM NBIS-ATM NBIS-d30 NVDA-d30 SMCI-ATM AMZN-d30 GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 RKLB-ATM LRCX-ATM QCOM-ATM CRWD-d30 MRVL-ATM COIN-ATM |
| 2026-12-10 | paper | paper P4mgw | 17 | | | | -6.63 | BE-ATM BE-d30 NBIS-ATM NBIS-d30 COIN-ATM PLTR-ATM PLTR-d30 VRT-ATM VRT-d30 ANET-ATM MRVL-ATM NVDA-d30 CRWV-ATM INTC-d30 INTC-ATM NVDA-ATM GOOG-ATM |
| 2026-12-10 | paper | paper P4mw | 17 | | | | -6.63 | BE-ATM BE-d30 NBIS-ATM NBIS-d30 COIN-ATM PLTR-ATM PLTR-d30 VRT-ATM VRT-d30 ANET-ATM MRVL-ATM NVDA-d30 CRWV-ATM INTC-d30 INTC-ATM NVDA-ATM GOOG-ATM |
| 2026-12-10 | paper | paper P4w | 17 | | | | +6.20 | GOOG-ATM NBIS-ATM NBIS-d30 BE-ATM BE-d30 CRWV-ATM VRT-d30 NVDA-d30 PLTR-d30 VRT-ATM MRVL-ATM PLTR-ATM INTC-d30 NVDA-ATM ANET-ATM INTC-ATM COIN-ATM |
| 2026-12-10 | paper | paper P5 | 3 | | | | -23.26 | GOOG-ATM NBIS-ATM NBIS-d30 |
| 2026-12-10 | paper | paper P5c1 | 5 | | | | -5.85 | NBIS-d30 NBIS-ATM LRCX-ATM CRWV-d30 CRWD-ATM |
| 2026-12-10 | paper | paper P5c2 | 8 | | | | -16.64 | PLTR-d30 BE-d30 BE-ATM PLTR-ATM COIN-ATM GOOG-ATM GOOG-d30 CRWV-d30 |
| 2026-12-10 | paper | paper P5c3 | 5 | | | | -7.27 | BE-d30 BE-ATM GOOG-ATM MRVL-d30 CRWV-ATM |
| 2026-12-10 | paper | paper P5f | 19 | | | | -3.85 | BE-d30 NVDA-d30 BE-ATM NVDA-ATM CRWV-ATM SMCI-ATM AMZN-d30 NBIS-d30 NBIS-ATM GOOG-ATM HOOD-ATM LRCX-ATM ARM-ATM ARM-d30 MRVL-ATM RKLB-ATM COIN-ATM QCOM-ATM CRWD-d30 |
| 2026-12-10 | paper | paper P5m | 3 | | | | -37.60 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P5mf | 19 | | | | -23.73 | NVDA-ATM BE-ATM BE-d30 CRWV-ATM NBIS-ATM NBIS-d30 NVDA-d30 SMCI-ATM AMZN-d30 GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 RKLB-ATM LRCX-ATM QCOM-ATM CRWD-d30 MRVL-ATM COIN-ATM |
| 2026-12-10 | paper | paper P5mw | 17 | | | | -6.74 | NBIS-ATM NBIS-d30 COIN-ATM PLTR-ATM PLTR-d30 BE-d30 VRT-ATM VRT-d30 ANET-ATM MRVL-ATM NVDA-d30 BE-ATM INTC-d30 INTC-ATM NVDA-ATM CRWV-ATM GOOG-ATM |
| 2026-12-10 | paper | paper P5w | 17 | | | | +5.40 | GOOG-ATM NBIS-ATM NBIS-d30 BE-d30 BE-ATM VRT-d30 NVDA-d30 PLTR-d30 VRT-ATM MRVL-ATM PLTR-ATM INTC-d30 NVDA-ATM CRWV-ATM ANET-ATM COIN-ATM INTC-ATM |
| 2026-12-10 | paper | paper P6 | 5 | | | | +14.69 | VRT-d30 VRT-ATM INTC-d30 ANET-ATM INTC-ATM |
| 2026-12-10 | paper | paper P6g | 5 | | | | +14.69 | VRT-d30 VRT-ATM INTC-d30 ANET-ATM INTC-ATM |
| 2026-12-10 | paper | **paper P6m** | 5 | | | | +16.09 | VRT-ATM VRT-d30 ANET-ATM INTC-d30 INTC-ATM |
| 2026-12-10 | paper | **paper P6mg** | 5 | | | | +16.09 | VRT-ATM VRT-d30 ANET-ATM INTC-d30 INTC-ATM |
| 2026-12-10 | paper | paper P7 | 3 | | | | -9.93 | GOOG-ATM NBIS-ATM NBIS-d30 |
| 2026-12-10 | paper | paper P7f | 19 | | | | +1.77 | NVDA-ATM NVDA-d30 AMZN-d30 BE-ATM BE-d30 SMCI-ATM CRWV-ATM NBIS-d30 NBIS-ATM GOOG-ATM HOOD-ATM LRCX-ATM COIN-ATM QCOM-ATM ARM-ATM ARM-d30 MRVL-ATM RKLB-ATM CRWD-d30 |
| 2026-12-10 | paper | paper P7g | 3 | | | | -9.93 | GOOG-ATM NBIS-ATM NBIS-d30 |
| 2026-12-10 | paper | paper P7gf | 19 | | | | +1.77 | NVDA-ATM NVDA-d30 AMZN-d30 BE-ATM BE-d30 SMCI-ATM CRWV-ATM NBIS-d30 NBIS-ATM GOOG-ATM HOOD-ATM LRCX-ATM COIN-ATM QCOM-ATM ARM-ATM ARM-d30 MRVL-ATM RKLB-ATM CRWD-d30 |
| 2026-12-10 | paper | paper P7gw | 17 | | | | +4.95 | GOOG-ATM NBIS-ATM NBIS-d30 BE-ATM BE-d30 CRWV-ATM VRT-d30 NVDA-d30 PLTR-d30 VRT-ATM MRVL-ATM PLTR-ATM INTC-d30 NVDA-ATM ANET-ATM COIN-ATM INTC-ATM |
| 2026-12-10 | paper | paper P7m | 3 | | | | -37.60 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P7mf | 19 | | | | -25.31 | NVDA-ATM BE-ATM BE-d30 CRWV-ATM NBIS-ATM NBIS-d30 NVDA-d30 SMCI-ATM AMZN-d30 LRCX-ATM GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 RKLB-ATM MRVL-ATM QCOM-ATM CRWD-d30 COIN-ATM |
| 2026-12-10 | paper | paper P7mg | 3 | | | | -37.60 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P7mgf | 19 | | | | -25.31 | NVDA-ATM BE-ATM BE-d30 CRWV-ATM NBIS-ATM NBIS-d30 NVDA-d30 SMCI-ATM AMZN-d30 LRCX-ATM GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 RKLB-ATM MRVL-ATM QCOM-ATM CRWD-d30 COIN-ATM |
| 2026-12-10 | paper | paper P7mgw | 17 | | | | -6.63 | BE-ATM BE-d30 NBIS-ATM NBIS-d30 COIN-ATM PLTR-ATM PLTR-d30 VRT-ATM VRT-d30 ANET-ATM MRVL-ATM NVDA-d30 CRWV-ATM INTC-d30 INTC-ATM NVDA-ATM GOOG-ATM |
| 2026-12-10 | paper | paper P7mw | 17 | | | | -6.63 | BE-ATM BE-d30 NBIS-ATM NBIS-d30 COIN-ATM PLTR-ATM PLTR-d30 VRT-ATM VRT-d30 ANET-ATM MRVL-ATM NVDA-d30 CRWV-ATM INTC-d30 INTC-ATM NVDA-ATM GOOG-ATM |
| 2026-12-10 | paper | paper P7w | 17 | | | | +4.95 | GOOG-ATM NBIS-ATM NBIS-d30 BE-ATM BE-d30 CRWV-ATM VRT-d30 NVDA-d30 PLTR-d30 VRT-ATM MRVL-ATM PLTR-ATM INTC-d30 NVDA-ATM ANET-ATM COIN-ATM INTC-ATM |
| 2026-12-10 | paper | paper P8 | 3 | | | | -13.76 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P8f | 19 | | | | -9.58 | NVDA-ATM NVDA-d30 BE-ATM BE-d30 SMCI-ATM AMZN-d30 CRWV-ATM NBIS-ATM NBIS-d30 GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 LRCX-ATM COIN-ATM QCOM-ATM CRWD-d30 MRVL-ATM RKLB-ATM |
| 2026-12-10 | paper | paper P8g | 3 | | | | -13.76 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P8gf | 19 | | | | -9.58 | NVDA-ATM NVDA-d30 BE-ATM BE-d30 SMCI-ATM AMZN-d30 CRWV-ATM NBIS-ATM NBIS-d30 GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 LRCX-ATM COIN-ATM QCOM-ATM CRWD-d30 MRVL-ATM RKLB-ATM |
| 2026-12-10 | paper | paper P8gw | 17 | | | | -1.23 | NBIS-ATM NBIS-d30 GOOG-ATM BE-ATM BE-d30 COIN-ATM PLTR-ATM PLTR-d30 VRT-ATM VRT-d30 CRWV-ATM MRVL-ATM NVDA-d30 INTC-d30 NVDA-ATM ANET-ATM INTC-ATM |
| 2026-12-10 | paper | paper P8w | 17 | | | | -1.23 | NBIS-ATM NBIS-d30 GOOG-ATM BE-ATM BE-d30 COIN-ATM PLTR-ATM PLTR-d30 VRT-ATM VRT-d30 CRWV-ATM MRVL-ATM NVDA-d30 INTC-d30 NVDA-ATM ANET-ATM INTC-ATM |
| 2026-12-10 | paper | paper P9 | 3 | | | | -12.34 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P9f | 19 | | | | -11.72 | NVDA-ATM NVDA-d30 BE-ATM BE-d30 SMCI-ATM AMZN-d30 CRWV-ATM NBIS-ATM NBIS-d30 GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 RKLB-ATM LRCX-ATM COIN-ATM QCOM-ATM CRWD-d30 MRVL-ATM |
| 2026-12-10 | paper | paper P9g | 3 | | | | -12.34 | NBIS-ATM NBIS-d30 GOOG-ATM |
| 2026-12-10 | paper | paper P9gf | 19 | | | | -11.72 | NVDA-ATM NVDA-d30 BE-ATM BE-d30 SMCI-ATM AMZN-d30 CRWV-ATM NBIS-ATM NBIS-d30 GOOG-ATM HOOD-ATM ARM-ATM ARM-d30 RKLB-ATM LRCX-ATM COIN-ATM QCOM-ATM CRWD-d30 MRVL-ATM |
| 2026-12-10 | paper | paper P9gw | 17 | | | | -1.41 | NBIS-ATM NBIS-d30 GOOG-ATM BE-ATM BE-d30 COIN-ATM PLTR-ATM PLTR-d30 VRT-ATM VRT-d30 CRWV-ATM ANET-ATM MRVL-ATM NVDA-d30 INTC-d30 INTC-ATM NVDA-ATM |
| 2026-12-10 | paper | paper P9w | 17 | | | | -1.41 | NBIS-ATM NBIS-d30 GOOG-ATM BE-ATM BE-d30 COIN-ATM PLTR-ATM PLTR-d30 VRT-ATM VRT-d30 CRWV-ATM ANET-ATM MRVL-ATM NVDA-d30 INTC-d30 INTC-ATM NVDA-ATM |
| 2026-12-10 | shares | **H14 picks (descriptive)** | 5 | | | | +0.07 | LRCX-C GOOG-C UBER-C C-C COIN-P |
| 2026-12-10 | shares | H15 (H13 picks) | 5 | | | | -1.34 | LRCX-C GOOG-C UBER-C C-C NBIS-C |
| 2026-12-10 | shares | H16 pullback limit (filled) | 4 | | | | -1.80 | LRCX-C GOOG-C C-C NBIS-C |
| 2026-12-10 | shares | H17 compression at a level | 5 | | | | -0.06 | GILD-S CRM-S LRCX-S GLW-L NVDA-L |
| 2026-12-10 | shares | H18 RSI(2) 5-day (by signal date) | 2 | | | | -3.98 | MRNA-1 GILD-1 |
| 2026-12-10 | shares | OLD top 5 (descriptive) | 5 | | | | -1.67 | NBIS-C COHR-C ARM-C VRT-C BKNG-C |
| 2026-12-09 | direction | H10 V2 all tickers | 1 | 0 / 1 | -1.00 | -1.00 (1) | | SPCX-C |
| 2026-12-09 | direction | **H11 GV-B M1 + VT** | 1 | 1 / 0 | +1.00 | -1.00 (1) | | CRWD-P |
| 2026-12-09 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 2 / 0 | +0.40 | -0.20 (5) | | COHR-C SMCI-C BKNG-C NKE-C MS-C |
| 2026-12-09 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 1 / 0 | +0.20 | -0.60 (5) | | KLAC-C CRWV-C BKNG-C NBIS-C NKE-C |
| 2026-12-09 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 2 / 0 | +0.40 | -0.20 (5) | | COHR-C SMCI-C BKNG-C NKE-C MS-C |
| 2026-12-09 | direction | H8 top5 1H orange/red | 2 | 0 / 1 | -0.50 | -1.00 (2) | | BKNG-C NFLX-C |
| 2026-12-09 | direction | **H9 SPY against the gap (+/-0.5 %)** | 1 | 1 / 0 | +1.00 | pending | | SPY-L gap -0.30% 13:00 +0.34% |
| 2026-12-09 | direction | OLD top5 (all) | 5 | 1 / 1 | +0.00 | -0.60 (5) | | SMCI-C KLAC-C NKE-C BKNG-C NFLX-C |
| 2026-12-09 | direction | random same-side control | 5 | 1 / 3 | -0.40 | -0.60 (5) | | PLTR-C HPE-C COHR-P ARM-C MRK-C |
| 2026-12-09 | direction (options flow) | F1 options flow (P1 day after) | 20 | 6 / 6 | +0.00 | n/a | | NFLX-L CRWV-L CSCO-L NOW-L ORCL-L HPE-L SPCX-L NBIS-L MRVL-L ADBE-L CRWD-S MRNA-S BA-S MCD-S MS-S ACN-S SMCI-S APH-S ANET-S XOM-S |
| 2026-12-09 | direction (options flow) | **F3 options flow (P1 day after)** | 20 | 8 / 4 | +0.20 | n/a | | SHOP-S QCOM-S COHR-S MRK-S NFLX-S CRWD-S HOOD-S LRCX-S ANET-S COIN-S BKNG-L TJX-L MSTR-L CSCO-L IBM-L ABBV-L ORCL-L RKLB-L CRWV-L SPCX-L |
| 2026-12-09 | paper | paper P0 | 1 | | | | -8.91 | CRWV-ATM |
| 2026-12-09 | paper | paper P0c1 | 6 | | | | -8.67 | AMZN-d30 LRCX-ATM LRCX-d30 PLTR-ATM PLTR-d30 ANET-ATM |
| 2026-12-09 | paper | paper P0c2 | 4 | | | | -3.47 | NVDA-ATM NVDA-d30 CSCO-ATM ANET-ATM |
| 2026-12-09 | paper | paper P0c3 | 3 | | | | -2.92 | NVDA-ATM NVDA-d30 ANET-ATM |
| 2026-12-09 | paper | paper P0f | 18 | | | | -4.91 | BE-d30 BE-ATM INTC-ATM INTC-d30 CRWV-ATM NBIS-d30 NVDA-ATM NVDA-d30 MRVL-ATM ARM-ATM CRM-ATM PLTR-ATM PLTR-d30 ANET-ATM LRCX-d30 RKLB-ATM VRT-ATM HPE-ATM |
| 2026-12-09 | paper | paper P0w | 7 | | | | -4.66 | CRWV-ATM TJX-d30 NBIS-ATM NVDA-ATM NVDA-d30 TJX-ATM RKLB-ATM |
| 2026-12-09 | paper | paper P1 | 1 | | | | -8.91 | CRWV-ATM |
| 2026-12-09 | paper | paper P10 | 1 | | | |  | CRWV-ATM |
| 2026-12-09 | paper | paper P10c1 | 6 | | | | -6.69 | PLTR-ATM PLTR-d30 LRCX-ATM LRCX-d30 AMZN-d30 ANET-ATM |
| 2026-12-09 | paper | paper P10c2 | 4 | | | | -0.45 | ANET-ATM NVDA-ATM NVDA-d30 CSCO-ATM |
| 2026-12-09 | paper | paper P10c3 | 3 | | | |  | ANET-ATM NVDA-ATM NVDA-d30 |
| 2026-12-09 | paper | paper P10f | 18 | | | | -11.49 | CRM-ATM BE-d30 ANET-ATM RKLB-ATM BE-ATM LRCX-d30 MRVL-ATM NVDA-ATM NVDA-d30 ARM-ATM PLTR-ATM PLTR-d30 VRT-ATM CRWV-ATM HPE-ATM INTC-ATM INTC-d30 NBIS-d30 |
| 2026-12-09 | paper | paper P10w | 7 | | | | -12.48 | CRWV-ATM NBIS-ATM TJX-ATM TJX-d30 NVDA-ATM NVDA-d30 RKLB-ATM |
| 2026-12-09 | paper | paper P1f | 18 | | | | -4.91 | BE-d30 BE-ATM INTC-ATM INTC-d30 CRWV-ATM NBIS-d30 NVDA-ATM NVDA-d30 MRVL-ATM ARM-ATM CRM-ATM PLTR-ATM PLTR-d30 ANET-ATM LRCX-d30 RKLB-ATM VRT-ATM HPE-ATM |
| 2026-12-09 | paper | paper P1m | 1 | | | |  | CRWV-ATM |
| 2026-12-09 | paper | paper P1mf | 18 | | | | -11.49 | CRM-ATM BE-d30 ANET-ATM RKLB-ATM BE-ATM LRCX-d30 MRVL-ATM NVDA-ATM NVDA-d30 ARM-ATM PLTR-ATM PLTR-d30 VRT-ATM CRWV-ATM HPE-ATM INTC-ATM INTC-d30 NBIS-d30 |
| 2026-12-09 | paper | paper P1mw | 7 | | | | -12.48 | CRWV-ATM NBIS-ATM TJX-ATM TJX-d30 NVDA-ATM NVDA-d30 RKLB-ATM |
| 2026-12-09 | paper | paper P1w | 7 | | | | -4.66 | CRWV-ATM TJX-d30 NBIS-ATM NVDA-ATM NVDA-d30 TJX-ATM RKLB-ATM |
| 2026-12-09 | paper | paper P2 | 1 | | | | -8.91 | CRWV-ATM |
| 2026-12-09 | paper | paper P2f | 18 | | | | -4.91 | BE-d30 BE-ATM INTC-ATM INTC-d30 CRWV-ATM NBIS-d30 NVDA-ATM NVDA-d30 MRVL-ATM ARM-ATM CRM-ATM PLTR-ATM PLTR-d30 ANET-ATM LRCX-d30 RKLB-ATM VRT-ATM HPE-ATM |
| 2026-12-09 | paper | paper P2m | 1 | | | |  | CRWV-ATM |
| 2026-12-09 | paper | paper P2mf | 18 | | | | -11.49 | CRM-ATM BE-d30 ANET-ATM RKLB-ATM BE-ATM LRCX-d30 MRVL-ATM NVDA-ATM NVDA-d30 ARM-ATM PLTR-ATM PLTR-d30 VRT-ATM CRWV-ATM HPE-ATM INTC-ATM INTC-d30 NBIS-d30 |
| 2026-12-09 | paper | paper P2mw | 7 | | | | -12.48 | CRWV-ATM NBIS-ATM TJX-ATM TJX-d30 NVDA-ATM NVDA-d30 RKLB-ATM |
| 2026-12-09 | paper | paper P2w | 7 | | | | -4.66 | CRWV-ATM TJX-d30 NBIS-ATM NVDA-ATM NVDA-d30 TJX-ATM RKLB-ATM |
| 2026-12-09 | paper | paper P3 | 1 | | | | -33.99 | CRWV-ATM |
| 2026-12-09 | paper | paper P3f | 18 | | | | -16.58 | BE-d30 CRM-ATM NVDA-ATM NVDA-d30 ANET-ATM ARM-ATM BE-ATM CRWV-ATM HPE-ATM INTC-ATM INTC-d30 LRCX-d30 MRVL-ATM NBIS-d30 PLTR-ATM PLTR-d30 RKLB-ATM VRT-ATM |
| 2026-12-09 | paper | paper P3m | 1 | | | |  | CRWV-ATM |
| 2026-12-09 | paper | paper P3mf | 18 | | | | -20.23 | CRM-ATM BE-d30 ANET-ATM RKLB-ATM LRCX-d30 MRVL-ATM ARM-ATM PLTR-ATM PLTR-d30 VRT-ATM BE-ATM CRWV-ATM HPE-ATM INTC-ATM INTC-d30 NBIS-d30 NVDA-ATM NVDA-d30 |
| 2026-12-09 | paper | paper P3mw | 7 | | | | -37.06 | CRWV-ATM NBIS-ATM TJX-ATM TJX-d30 RKLB-ATM NVDA-ATM NVDA-d30 |
| 2026-12-09 | paper | paper P3w | 7 | | | | -16.12 | TJX-d30 TJX-ATM RKLB-ATM CRWV-ATM NBIS-ATM NVDA-ATM NVDA-d30 |
| 2026-12-09 | paper | paper P4 | 1 | | | | -8.91 | CRWV-ATM |
| 2026-12-09 | paper | paper P4c1 | 6 | | | | -8.67 | AMZN-d30 LRCX-ATM LRCX-d30 PLTR-ATM PLTR-d30 ANET-ATM |
| 2026-12-09 | paper | paper P4c2 | 4 | | | | -3.47 | NVDA-ATM NVDA-d30 CSCO-ATM ANET-ATM |
| 2026-12-09 | paper | paper P4c3 | 3 | | | | -2.92 | NVDA-ATM NVDA-d30 ANET-ATM |
| 2026-12-09 | paper | paper P4f | 18 | | | | -4.91 | BE-d30 BE-ATM INTC-ATM INTC-d30 CRWV-ATM NBIS-d30 NVDA-ATM NVDA-d30 MRVL-ATM ARM-ATM CRM-ATM PLTR-ATM PLTR-d30 ANET-ATM LRCX-d30 RKLB-ATM VRT-ATM HPE-ATM |
| 2026-12-09 | paper | paper P4m | 1 | | | |  | CRWV-ATM |
| 2026-12-09 | paper | paper P4mf | 18 | | | | -8.05 | CRM-ATM BE-d30 ANET-ATM RKLB-ATM BE-ATM LRCX-d30 MRVL-ATM NVDA-ATM NVDA-d30 ARM-ATM PLTR-ATM PLTR-d30 VRT-ATM CRWV-ATM INTC-ATM INTC-d30 NBIS-d30 HPE-ATM |
| 2026-12-09 | paper | paper P4mw | 7 | | | | -12.48 | CRWV-ATM NBIS-ATM TJX-ATM TJX-d30 NVDA-ATM NVDA-d30 RKLB-ATM |
| 2026-12-09 | paper | paper P4w | 7 | | | | -4.66 | CRWV-ATM TJX-d30 NBIS-ATM NVDA-ATM NVDA-d30 TJX-ATM RKLB-ATM |
| 2026-12-09 | paper | paper P5 | 1 | | | | -20.79 | CRWV-ATM |
| 2026-12-09 | paper | paper P5c1 | 6 | | | | -2.40 | LRCX-d30 AMZN-d30 ANET-ATM LRCX-ATM PLTR-ATM PLTR-d30 |
| 2026-12-09 | paper | paper P5c2 | 4 | | | | -20.24 | CSCO-ATM ANET-ATM NVDA-ATM NVDA-d30 |
| 2026-12-09 | paper | paper P5c3 | 3 | | | | -28.56 | ANET-ATM NVDA-ATM NVDA-d30 |
| 2026-12-09 | paper | paper P5f | 18 | | | | -19.80 | BE-d30 INTC-d30 CRM-ATM ANET-ATM CRWV-ATM BE-ATM MRVL-ATM NBIS-d30 NVDA-ATM NVDA-d30 PLTR-ATM PLTR-d30 VRT-ATM ARM-ATM LRCX-d30 RKLB-ATM INTC-ATM HPE-ATM |
| 2026-12-09 | paper | paper P5m | 1 | | | |  | CRWV-ATM |
| 2026-12-09 | paper | paper P5mf | 18 | | | | -25.06 | CRM-ATM BE-d30 ANET-ATM RKLB-ATM LRCX-d30 MRVL-ATM ARM-ATM PLTR-ATM PLTR-d30 VRT-ATM CRWV-ATM INTC-d30 BE-ATM NVDA-ATM INTC-ATM NBIS-d30 NVDA-d30 HPE-ATM |
| 2026-12-09 | paper | paper P5mw | 7 | | | | -51.76 | CRWV-ATM NBIS-ATM TJX-ATM TJX-d30 RKLB-ATM NVDA-ATM NVDA-d30 |
| 2026-12-09 | paper | paper P5w | 7 | | | | -15.31 | TJX-d30 TJX-ATM RKLB-ATM CRWV-ATM NVDA-ATM NVDA-d30 NBIS-ATM |
| 2026-12-09 | paper | **paper P6** | 4 | | | | +1.00 | TJX-d30 NVDA-ATM NVDA-d30 TJX-ATM |
| 2026-12-09 | paper | paper P6m | 4 | | | | -12.48 | TJX-ATM TJX-d30 NVDA-ATM NVDA-d30 |
| 2026-12-09 | paper | paper P7 | 1 | | | | -8.91 | CRWV-ATM |
| 2026-12-09 | paper | paper P7f | 18 | | | | -4.91 | BE-d30 BE-ATM INTC-ATM INTC-d30 CRWV-ATM NBIS-d30 NVDA-ATM NVDA-d30 MRVL-ATM ARM-ATM CRM-ATM PLTR-ATM PLTR-d30 ANET-ATM LRCX-d30 RKLB-ATM VRT-ATM HPE-ATM |
| 2026-12-09 | paper | paper P7m | 1 | | | |  | CRWV-ATM |
| 2026-12-09 | paper | paper P7mf | 18 | | | | -11.49 | CRM-ATM BE-d30 ANET-ATM RKLB-ATM BE-ATM LRCX-d30 MRVL-ATM NVDA-ATM NVDA-d30 ARM-ATM PLTR-ATM PLTR-d30 VRT-ATM CRWV-ATM HPE-ATM INTC-ATM INTC-d30 NBIS-d30 |
| 2026-12-09 | paper | paper P7mw | 7 | | | | -12.48 | CRWV-ATM NBIS-ATM TJX-ATM TJX-d30 NVDA-ATM NVDA-d30 RKLB-ATM |
| 2026-12-09 | paper | paper P7w | 7 | | | | -4.66 | CRWV-ATM TJX-d30 NBIS-ATM NVDA-ATM NVDA-d30 TJX-ATM RKLB-ATM |
| 2026-12-09 | paper | paper P8 | 1 | | | |  | CRWV-ATM |
| 2026-12-09 | paper | paper P8f | 18 | | | | -6.47 | CRM-ATM BE-d30 ANET-ATM BE-ATM RKLB-ATM LRCX-d30 INTC-ATM INTC-d30 CRWV-ATM MRVL-ATM NBIS-d30 NVDA-ATM NVDA-d30 ARM-ATM PLTR-ATM PLTR-d30 VRT-ATM HPE-ATM |
| 2026-12-09 | paper | paper P8w | 7 | | | | -15.51 | CRWV-ATM NBIS-ATM TJX-ATM TJX-d30 NVDA-ATM NVDA-d30 RKLB-ATM |
| 2026-12-09 | paper | paper P9 | 1 | | | |  | CRWV-ATM |
| 2026-12-09 | paper | paper P9f | 18 | | | | -5.67 | CRM-ATM BE-d30 ANET-ATM BE-ATM RKLB-ATM LRCX-d30 INTC-ATM INTC-d30 CRWV-ATM MRVL-ATM NBIS-d30 NVDA-ATM NVDA-d30 ARM-ATM PLTR-ATM PLTR-d30 VRT-ATM HPE-ATM |
| 2026-12-09 | paper | paper P9w | 7 | | | | -12.81 | CRWV-ATM NBIS-ATM TJX-ATM TJX-d30 NVDA-ATM NVDA-d30 RKLB-ATM |
| 2026-12-09 | shares | H14 picks (descriptive) | 5 | | | | -0.15 | COHR-C SMCI-C BKNG-C NKE-C MS-C |
| 2026-12-09 | shares | H15 (H13 picks) | 5 | | | | -0.15 | COHR-C SMCI-C BKNG-C NKE-C MS-C |
| 2026-12-09 | shares | H16 pullback limit (filled) | 4 | | | | -0.62 | SMCI-C BKNG-C NKE-C MS-C |
| 2026-12-09 | shares | **H17 compression at a level** | 5 | | | | +0.41 | UBER-S KLAC-S C-S AMZN-L LRCX-S |
| 2026-12-09 | shares | OLD top 5 (descriptive) | 5 | | | | -0.62 | SMCI-C KLAC-C NKE-C BKNG-C NFLX-C |
| 2026-12-08 | direction | H10 V2 all tickers | 1 | 0 / 1 | -1.00 | +0.00 (1) | | C-P |
| 2026-12-08 | direction | **H13 checklist v2 (>= 4 of 5)** | 5 | 2 / 1 | +0.20 | +0.80 (5) | | SPCX-C MCD-P NVDA-C PLTR-C RKLB-C |
| 2026-12-08 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 1 / 2 | -0.20 | +0.00 (5) | | PLTR-C NFLX-C AMZN-C RKLB-C NOW-C |
| 2026-12-08 | direction | **H14 v2 step 3 x2 (>= 5 of 6)** | 5 | 2 / 1 | +0.20 | +0.80 (5) | | SPCX-C MCD-P NVDA-C PLTR-C RKLB-C |
| 2026-12-08 | direction | H7 top5 not moved > +0.5 % | 3 | 0 / 2 | -0.67 | +0.33 (3) | | NVDA-C ANET-C MCD-P |
| 2026-12-08 | direction | H8 top5 1H orange/red | 1 | 0 / 0 | +0.00 | +1.00 (1) | | GOOG-P |
| 2026-12-08 | direction | OLD top5 (all) | 5 | 1 / 2 | -0.20 | +0.60 (5) | | NVDA-C GOOG-P ANET-C SPCX-C MCD-P |
| 2026-12-08 | direction | random same-side control | 5 | 0 / 3 | -0.60 | -0.40 (5) | | COIN-C AMZN-C CSCO-P GOOG-C GLW-C |
| 2026-12-08 | direction (options flow) | **F1 options flow (P1 day after)** | 20 | 6 / 7 | -0.05 | n/a | | NFLX-L CRWV-L COIN-L NBIS-L SPCX-L MSTR-L GOOG-L UBER-L MRVL-L VRT-L CRWD-S MRNA-S BA-S ACN-S NXPI-S MCD-S NKE-S SMCI-S IBM-S C-S |
| 2026-12-08 | direction (options flow) | F3 options flow (P1 day after) | 20 | 6 / 9 | -0.15 | n/a | | NBIS-S SMCI-S NKE-S ORCL-S NFLX-S INTC-S MRNA-S ABBV-S CSCO-S KLAC-S MSTR-L BKNG-L HOOD-L COIN-L SHOP-L QCOM-L CRWD-L BA-L C-L HPE-L |
| 2026-12-08 | paper | paper P0c2 | 8 | | | | +0.41 | CRWV-ATM NBIS-ATM NBIS-d30 PLTR-ATM PLTR-d30 ARM-d30 ARM-ATM MRVL-d30 |
| 2026-12-08 | paper | paper P0f | 13 | | | | +1.35 | BE-ATM BE-d30 NXPI-ATM NBIS-ATM NBIS-d30 NVDA-ATM NVDA-d30 ARM-d30 CRWV-ATM GOOG-ATM ARM-ATM VRT-ATM VRT-d30 |
| 2026-12-08 | paper | paper P0w | 8 | | | | -5.44 | PLTR-ATM PLTR-d30 BE-ATM BE-d30 CRWV-ATM CRWD-d30 HPE-ATM MRVL-d30 |
| 2026-12-08 | paper | paper P10c2 | 8 | | | | -2.50 | CRWV-ATM NBIS-ATM NBIS-d30 MRVL-d30 ARM-ATM ARM-d30 PLTR-ATM PLTR-d30 |
| 2026-12-08 | paper | paper P10f | 13 | | | | -4.97 | NXPI-ATM NBIS-ATM BE-ATM BE-d30 NBIS-d30 ARM-ATM ARM-d30 CRWV-ATM VRT-ATM VRT-d30 NVDA-ATM GOOG-ATM NVDA-d30 |
| 2026-12-08 | paper | paper P10w | 8 | | | | -17.16 | PLTR-ATM PLTR-d30 CRWD-d30 HPE-ATM CRWV-ATM MRVL-d30 BE-ATM BE-d30 |
| 2026-12-08 | paper | paper P1f | 13 | | | | +1.35 | BE-ATM BE-d30 NXPI-ATM NBIS-ATM NBIS-d30 NVDA-ATM NVDA-d30 ARM-d30 CRWV-ATM GOOG-ATM ARM-ATM VRT-ATM VRT-d30 |
| 2026-12-08 | paper | paper P1mf | 13 | | | | -4.97 | NXPI-ATM NBIS-ATM BE-ATM BE-d30 NBIS-d30 ARM-ATM ARM-d30 CRWV-ATM VRT-ATM VRT-d30 NVDA-ATM GOOG-ATM NVDA-d30 |
| 2026-12-08 | paper | paper P1mw | 8 | | | | -17.16 | PLTR-ATM PLTR-d30 CRWD-d30 HPE-ATM CRWV-ATM MRVL-d30 BE-ATM BE-d30 |
| 2026-12-08 | paper | paper P1w | 8 | | | | -5.44 | PLTR-ATM PLTR-d30 BE-ATM BE-d30 CRWV-ATM CRWD-d30 HPE-ATM MRVL-d30 |
| 2026-12-08 | paper | paper P2f | 13 | | | | +1.35 | BE-ATM BE-d30 NXPI-ATM NBIS-ATM NBIS-d30 NVDA-ATM NVDA-d30 ARM-d30 CRWV-ATM GOOG-ATM ARM-ATM VRT-ATM VRT-d30 |
| 2026-12-08 | paper | paper P2mf | 13 | | | | -4.97 | NXPI-ATM NBIS-ATM BE-ATM BE-d30 NBIS-d30 ARM-ATM ARM-d30 CRWV-ATM VRT-ATM VRT-d30 NVDA-ATM GOOG-ATM NVDA-d30 |
| 2026-12-08 | paper | paper P2mw | 8 | | | | -17.16 | PLTR-ATM PLTR-d30 CRWD-d30 HPE-ATM CRWV-ATM MRVL-d30 BE-ATM BE-d30 |
| 2026-12-08 | paper | paper P2w | 8 | | | | -5.44 | PLTR-ATM PLTR-d30 BE-ATM BE-d30 CRWV-ATM CRWD-d30 HPE-ATM MRVL-d30 |
| 2026-12-08 | paper | paper P3f | 13 | | | | +6.15 | ARM-d30 NBIS-d30 NBIS-ATM ARM-ATM VRT-ATM VRT-d30 BE-ATM BE-d30 CRWV-ATM GOOG-ATM NVDA-ATM NVDA-d30 NXPI-ATM |
| 2026-12-08 | paper | paper P3mf | 13 | | | | +9.13 | NXPI-ATM ARM-ATM ARM-d30 CRWV-ATM VRT-ATM VRT-d30 NBIS-d30 GOOG-ATM NBIS-ATM BE-d30 BE-ATM NVDA-ATM NVDA-d30 |
| 2026-12-08 | paper | paper P3mw | 8 | | | | -21.61 | PLTR-ATM PLTR-d30 CRWD-d30 HPE-ATM CRWV-ATM MRVL-d30 BE-ATM BE-d30 |
| 2026-12-08 | paper | paper P3w | 8 | | | | -8.35 | CRWD-d30 HPE-ATM BE-ATM BE-d30 CRWV-ATM MRVL-d30 PLTR-ATM PLTR-d30 |
| 2026-12-08 | paper | paper P4c2 | 8 | | | | -0.19 | CRWV-ATM NBIS-ATM NBIS-d30 PLTR-ATM PLTR-d30 ARM-d30 MRVL-d30 ARM-ATM |
| 2026-12-08 | paper | paper P4f | 13 | | | | +1.35 | BE-ATM BE-d30 NXPI-ATM NBIS-ATM NBIS-d30 NVDA-ATM NVDA-d30 ARM-d30 CRWV-ATM GOOG-ATM ARM-ATM VRT-ATM VRT-d30 |
| 2026-12-08 | paper | paper P4mf | 13 | | | | -4.97 | NXPI-ATM NBIS-ATM BE-ATM BE-d30 NBIS-d30 ARM-ATM ARM-d30 CRWV-ATM VRT-ATM VRT-d30 NVDA-ATM GOOG-ATM NVDA-d30 |
| 2026-12-08 | paper | paper P4mw | 8 | | | | -17.16 | PLTR-ATM PLTR-d30 CRWD-d30 HPE-ATM CRWV-ATM MRVL-d30 BE-ATM BE-d30 |
| 2026-12-08 | paper | paper P4w | 8 | | | | -6.33 | PLTR-ATM PLTR-d30 BE-ATM BE-d30 CRWV-ATM CRWD-d30 HPE-ATM MRVL-d30 |
| 2026-12-08 | paper | **paper P5c2** | 8 | | | | +11.70 | NBIS-d30 NBIS-ATM ARM-d30 ARM-ATM MRVL-d30 PLTR-d30 CRWV-ATM PLTR-ATM |
| 2026-12-08 | paper | paper P5f | 13 | | | | +5.93 | ARM-d30 NBIS-d30 NXPI-ATM NBIS-ATM ARM-ATM VRT-ATM VRT-d30 GOOG-ATM BE-ATM BE-d30 NVDA-ATM NVDA-d30 CRWV-ATM |
| 2026-12-08 | paper | paper P5mf | 13 | | | | +3.62 | NXPI-ATM ARM-ATM ARM-d30 CRWV-ATM VRT-ATM VRT-d30 NBIS-d30 GOOG-ATM NBIS-ATM BE-d30 BE-ATM NVDA-ATM NVDA-d30 |
| 2026-12-08 | paper | paper P5mw | 8 | | | | -31.55 | PLTR-ATM PLTR-d30 CRWD-d30 HPE-ATM CRWV-ATM MRVL-d30 BE-d30 BE-ATM |
| 2026-12-08 | paper | paper P5w | 8 | | | | +4.17 | CRWD-d30 BE-d30 HPE-ATM BE-ATM MRVL-d30 PLTR-ATM PLTR-d30 CRWV-ATM |
| 2026-12-08 | paper | paper P6 | 2 | | | | -2.58 | CRWD-d30 HPE-ATM |
| 2026-12-08 | paper | paper P6m | 2 | | | |  | CRWD-d30 HPE-ATM |
| 2026-12-08 | paper | paper P7f | 13 | | | | +1.35 | BE-ATM BE-d30 NXPI-ATM NBIS-ATM NBIS-d30 NVDA-ATM NVDA-d30 ARM-d30 CRWV-ATM GOOG-ATM ARM-ATM VRT-ATM VRT-d30 |
| 2026-12-08 | paper | paper P7mf | 13 | | | | -4.97 | NXPI-ATM NBIS-ATM BE-ATM BE-d30 NBIS-d30 ARM-ATM ARM-d30 CRWV-ATM VRT-ATM VRT-d30 NVDA-ATM GOOG-ATM NVDA-d30 |
| 2026-12-08 | paper | paper P7mw | 8 | | | | -17.16 | PLTR-ATM PLTR-d30 CRWD-d30 HPE-ATM CRWV-ATM MRVL-d30 BE-ATM BE-d30 |
| 2026-12-08 | paper | paper P7w | 8 | | | | -5.44 | PLTR-ATM PLTR-d30 BE-ATM BE-d30 CRWV-ATM CRWD-d30 HPE-ATM MRVL-d30 |
| 2026-12-08 | paper | paper P8f | 13 | | | | -5.09 | BE-ATM BE-d30 NXPI-ATM NBIS-ATM NBIS-d30 ARM-ATM ARM-d30 CRWV-ATM NVDA-ATM NVDA-d30 VRT-ATM VRT-d30 GOOG-ATM |
| 2026-12-08 | paper | paper P8w | 8 | | | | -9.74 | CRWD-d30 PLTR-ATM PLTR-d30 HPE-ATM MRVL-d30 BE-ATM BE-d30 CRWV-ATM |
| 2026-12-08 | paper | paper P9f | 13 | | | | -4.10 | BE-ATM BE-d30 NXPI-ATM NBIS-ATM NBIS-d30 ARM-ATM ARM-d30 CRWV-ATM NVDA-ATM NVDA-d30 VRT-ATM VRT-d30 GOOG-ATM |
| 2026-12-08 | paper | paper P9w | 8 | | | | -15.77 | PLTR-ATM PLTR-d30 CRWD-d30 HPE-ATM CRWV-ATM MRVL-d30 BE-ATM BE-d30 |
| 2026-12-08 | shares | H14 picks (descriptive) | 5 | | | | -0.35 | SPCX-C MCD-P NVDA-C PLTR-C RKLB-C |
| 2026-12-08 | shares | H15 (H13 picks) | 5 | | | | -0.35 | SPCX-C MCD-P NVDA-C PLTR-C RKLB-C |
| 2026-12-08 | shares | **H16 pullback limit (filled)** | 3 | | | | +1.18 | SPCX-C MCD-P PLTR-C |
| 2026-12-08 | shares | H17 compression at a level | 5 | | | | +0.31 | VRT-S SMCI-S BA-S LRCX-S ARM-S |
| 2026-12-08 | shares | OLD top 5 (descriptive) | 5 | | | | -0.40 | NVDA-C GOOG-P ANET-C SPCX-C MCD-P |
| 2026-12-07 | direction | H11 GV-B M1 + VT | 10 | 0 / 2 | -0.20 | -0.20 (10) | | ARM-P BA-P BE-P GLW-P HPE-P INTC-P NVDA-P ORCL-P SMCI-P VRT-P |
| 2026-12-07 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 2 / 2 | +0.00 | +0.00 (5) | | NXPI-P XOM-C MRNA-P RKLB-P MRVL-P |
| 2026-12-07 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 2 / 1 | +0.20 | +0.60 (5) | | CRWD-P NXPI-P XOM-C COIN-C GOOG-C |
| 2026-12-07 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 3 / 0 | +0.60 | +0.80 (5) | | NXPI-P XOM-C AMZN-C MSTR-C COIN-C |
| 2026-12-07 | direction | H7 top5 not moved > +0.5 % | 2 | 0 / 2 | -1.00 | -1.00 (2) | | MRVL-P RKLB-P |
| 2026-12-07 | direction | **H8 top5 1H orange/red** | 1 | 1 / 0 | +1.00 | +1.00 (1) | | QCOM-P |
| 2026-12-07 | direction | H9 SPY against the gap (+/-0.5 %) | 1 | 0 / 1 | -1.00 | pending | | SPY-L gap -0.45% 13:00 -0.53% |
| 2026-12-07 | direction | OLD top5 (all) | 5 | 1 / 3 | -0.40 | -0.40 (5) | | QCOM-P BE-P MRVL-P RKLB-P XOM-C |
| 2026-12-07 | direction | random same-side control | 5 | 0 / 1 | -0.20 | +0.40 (5) | | CSCO-P MRNA-C XOM-C MCD-P SMCI-P |
| 2026-12-07 | direction (options flow) | **F1 options flow (P1 day after)** | 20 | 7 / 6 | +0.05 | n/a | | COIN-L MSTR-L SMCI-L NVDA-L NFLX-L ORCL-L MRNA-L NBIS-L MRVL-L SPCX-L BA-S IBM-S MCD-S CRWD-S ACN-S MS-S ABBV-S RKLB-S NKE-S LRCX-S |
| 2026-12-07 | direction (options flow) | F3 options flow (P1 day after) | 20 | 7 / 7 | +0.00 | n/a | | MSTR-S CSCO-S HOOD-S BKNG-S BE-S CRWV-S NVDA-S ORCL-S BA-S C-S NKE-L NBIS-L COHR-L NFLX-L MRK-L ACN-L GLW-L LRCX-L INTC-L GILD-L |
| 2026-12-07 | paper | paper P0c1 | 1 | | | | -15.06 | ANET-ATM |
| 2026-12-07 | paper | paper P0f | 8 | | | | -3.80 | APH-ATM CRWD-d30 MRVL-d30 CRWV-ATM CRWV-d30 NBIS-ATM LRCX-d30 MRVL-ATM |
| 2026-12-07 | paper | paper P10c1 | 1 | | | |  | ANET-ATM |
| 2026-12-07 | paper | paper P10f | 8 | | | | -19.95 | NBIS-ATM APH-ATM LRCX-d30 MRVL-ATM MRVL-d30 CRWV-ATM CRWV-d30 CRWD-d30 |
| 2026-12-07 | paper | paper P1f | 8 | | | | -3.80 | APH-ATM CRWD-d30 MRVL-d30 CRWV-ATM CRWV-d30 NBIS-ATM LRCX-d30 MRVL-ATM |
| 2026-12-07 | paper | paper P1mf | 8 | | | | -19.95 | NBIS-ATM APH-ATM LRCX-d30 MRVL-ATM MRVL-d30 CRWV-ATM CRWV-d30 CRWD-d30 |
| 2026-12-07 | paper | paper P2f | 8 | | | | -3.11 | APH-ATM CRWD-d30 MRVL-d30 CRWV-ATM CRWV-d30 NBIS-ATM LRCX-d30 MRVL-ATM |
| 2026-12-07 | paper | paper P2mf | 8 | | | | -19.95 | NBIS-ATM APH-ATM LRCX-d30 MRVL-ATM MRVL-d30 CRWV-ATM CRWV-d30 CRWD-d30 |
| 2026-12-07 | paper | paper P3f | 8 | | | | -8.88 | MRVL-d30 APH-ATM LRCX-d30 CRWD-d30 CRWV-ATM CRWV-d30 MRVL-ATM NBIS-ATM |
| 2026-12-07 | paper | paper P3mf | 8 | | | | -25.34 | NBIS-ATM APH-ATM LRCX-d30 MRVL-ATM MRVL-d30 CRWD-d30 CRWV-ATM CRWV-d30 |
| 2026-12-07 | paper | paper P4c1 | 1 | | | | -15.06 | ANET-ATM |
| 2026-12-07 | paper | paper P4f | 8 | | | | -5.82 | APH-ATM CRWD-d30 MRVL-d30 CRWV-ATM CRWV-d30 NBIS-ATM LRCX-d30 MRVL-ATM |
| 2026-12-07 | paper | paper P4mf | 8 | | | | -19.95 | NBIS-ATM APH-ATM LRCX-d30 MRVL-ATM MRVL-d30 CRWV-ATM CRWV-d30 CRWD-d30 |
| 2026-12-07 | paper | **paper P5c1** | 1 | | | | +22.01 | ANET-ATM |
| 2026-12-07 | paper | paper P5f | 8 | | | | -2.06 | MRVL-d30 CRWV-d30 CRWD-d30 APH-ATM CRWV-ATM LRCX-d30 NBIS-ATM MRVL-ATM |
| 2026-12-07 | paper | paper P5mf | 8 | | | | -19.95 | NBIS-ATM APH-ATM LRCX-d30 MRVL-ATM MRVL-d30 CRWV-ATM CRWV-d30 CRWD-d30 |
| 2026-12-07 | paper | paper P7f | 8 | | | | -3.80 | APH-ATM CRWD-d30 MRVL-d30 CRWV-ATM CRWV-d30 NBIS-ATM LRCX-d30 MRVL-ATM |
| 2026-12-07 | paper | paper P7mf | 8 | | | | -19.95 | NBIS-ATM APH-ATM LRCX-d30 MRVL-ATM MRVL-d30 CRWV-ATM CRWV-d30 CRWD-d30 |
| 2026-12-07 | paper | paper P8f | 8 | | | | -9.71 | NBIS-ATM APH-ATM LRCX-d30 MRVL-ATM MRVL-d30 CRWD-d30 CRWV-ATM CRWV-d30 |
| 2026-12-07 | paper | paper P9f | 8 | | | | -7.82 | NBIS-ATM APH-ATM LRCX-d30 MRVL-ATM MRVL-d30 CRWD-d30 CRWV-ATM CRWV-d30 |
| 2026-12-07 | shares | H14 picks (descriptive) | 5 | | | | +0.56 | NXPI-P XOM-C AMZN-C MSTR-C COIN-C |
| 2026-12-07 | shares | H15 (H13 picks) | 5 | | | | -0.78 | NXPI-P XOM-C MRNA-P RKLB-P MRVL-P |
| 2026-12-07 | shares | **H16 pullback limit (filled)** | 2 | | | | +0.70 | NXPI-P XOM-C |
| 2026-12-07 | shares | H17 compression at a level | 5 | | | | -1.50 | C-S MRK-L COIN-S PLTR-S MSTR-S |
| 2026-12-07 | shares | H18 RSI(2) 5-day (by signal date) | 1 | | | | -11.29 | SHOP-- |
| 2026-12-07 | shares | OLD top 5 (descriptive) | 5 | | | | -0.64 | QCOM-P BE-P MRVL-P RKLB-P XOM-C |
| 2026-12-04 | direction | H11 GV-B M1 + VT | 18 | 16 / 2 | +0.78 | -1.00 (18) | | ANET-P APH-P ARM-P BE-P CRWV-P GLW-P HPE-P INTC-P KLAC-P LRCX-P MRVL-P NBIS-P NVDA-P NXPI-P ORCL-P QCOM-P SMCI-P VRT-P |
| 2026-12-04 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 3 / 2 | +0.20 | +0.20 (5) | | COHR-P BE-P SMCI-P RKLB-P NFLX-C |
| 2026-12-04 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 3 / 2 | +0.20 | +0.60 (5) | | RKLB-P HPE-P PLTR-P BE-P NFLX-C |
| 2026-12-04 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 3 / 2 | +0.20 | +0.20 (5) | | COHR-P BE-P SMCI-P RKLB-P NFLX-C |
| 2026-12-04 | direction | **H7 top5 not moved > +0.5 %** | 2 | 2 / 0 | +1.00 | +1.00 (2) | | BE-P MRVL-P |
| 2026-12-04 | direction | H8 top5 1H orange/red | 3 | 2 / 0 | +0.67 | +1.00 (3) | | SPCX-P BE-P SMCI-P |
| 2026-12-04 | direction | H9 SPY against the gap (+/-0.5 %) | 1 | 0 / 1 | -1.00 | pending | | SPY-L gap -0.67% 13:00 -0.82% |
| 2026-12-04 | direction | OLD top5 (all) | 5 | 3 / 0 | +0.60 | +0.60 (5) | | SPCX-P BE-P MRVL-P SMCI-P TJX-C |
| 2026-12-04 | direction | random same-side control | 5 | 3 / 0 | +0.60 | +0.40 (5) | | ADBE-P GILD-P PLTR-P TJX-C MSTR-P |
| 2026-12-04 | direction (options flow) | F1 options flow (P1 day after) | 20 | 9 / 9 | +0.00 | n/a | | MSTR-L COIN-L NFLX-L IBM-L NBIS-L KLAC-L CSCO-L NVDA-L CRM-L MRVL-L BA-S NKE-S CRWD-S ABBV-S ACN-S ARM-S RKLB-S TJX-S QCOM-S NXPI-S |
| 2026-12-04 | direction (options flow) | **F3 options flow (P1 day after)** | 20 | 13 / 5 | +0.40 | n/a | | MSTR-S CRWD-S CRM-S SMCI-S ARM-S COIN-S NBIS-S MRVL-S NKE-S MS-S CSCO-L ANET-L IBM-L BE-L ADBE-L ORCL-L RKLB-L BKNG-L SPCX-L VRT-L |
| 2026-12-04 | shares | H14 picks (descriptive) | 5 | | | | -0.01 | COHR-P BE-P SMCI-P RKLB-P NFLX-C |
| 2026-12-04 | shares | H15 (H13 picks) | 5 | | | | -0.01 | COHR-P BE-P SMCI-P RKLB-P NFLX-C |
| 2026-12-04 | shares | **H16 pullback limit (filled)** | 3 | | | | +0.53 | COHR-P SMCI-P RKLB-P |
| 2026-12-04 | shares | H17 compression at a level | 5 | | | | -0.16 | BA-S CRWD-L XOM-S IBM-L NOW-S |
| 2026-12-04 | shares | OLD top 5 (descriptive) | 5 | | | | +0.36 | SPCX-P BE-P MRVL-P SMCI-P TJX-C |
| 2026-12-03 | direction | H11 GV-B M1 + VT | 8 | 2 / 2 | +0.00 | -0.25 (8) | | BKNG-P C-P COIN-P MS-P MSTR-P NOW-P NVDA-P XOM-P |
| 2026-12-03 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 1 / 1 | +0.00 | +0.00 (5) | | C-P BKNG-P MS-P HPE-C CRWV-P |
| 2026-12-03 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 0 / 2 | -0.40 | -0.40 (5) | | GOOG-P C-P CRWV-P BE-P BKNG-P |
| 2026-12-03 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 0 / 2 | -0.40 | -0.40 (5) | | C-P BKNG-P MS-P CRWV-P BE-P |
| 2026-12-03 | direction | H7 top5 not moved > +0.5 % | 4 | 0 / 1 | -0.25 | +0.00 (4) | | C-P MS-P GILD-P CRWV-P |
| 2026-12-03 | direction | H8 top5 1H orange/red | 2 | 0 / 0 | +0.00 | -0.50 (2) | | UBER-P GILD-P |
| 2026-12-03 | direction | **H9 SPY against the gap (+/-0.5 %)** | 1 | 1 / 0 | +1.00 | pending | | SPY-L gap -0.77% 13:00 +0.81% |
| 2026-12-03 | direction | OLD top5 (all) | 5 | 0 / 1 | -0.20 | -0.20 (5) | | C-P UBER-P MS-P GILD-P CRWV-P |
| 2026-12-03 | direction | random same-side control | 5 | 1 / 3 | -0.40 | -0.20 (5) | | MRVL-P KLAC-P HPE-P AMZN-P NOW-C |
| 2026-12-03 | direction (options flow) | **F1 options flow (P1 day after)** | 20 | 7 / 9 | -0.10 | n/a | | NFLX-L ACN-L MRVL-L NVDA-L CRWD-L APH-L ORCL-L NBIS-L NOW-L CRWV-L MRNA-S SHOP-S BA-S MSTR-S COIN-S BE-S ANET-S VRT-S ADBE-S NXPI-S |
| 2026-12-03 | shares | H14 picks (descriptive) | 5 | | | | -0.24 | C-P BKNG-P MS-P CRWV-P BE-P |
| 2026-12-03 | shares | H15 (H13 picks) | 5 | | | | -0.21 | C-P BKNG-P MS-P HPE-C CRWV-P |
| 2026-12-03 | shares | **H16 pullback limit (filled)** | 1 | | | | +1.45 | HPE-C |
| 2026-12-03 | shares | H17 compression at a level | 5 | | | | +1.08 | INTC-L MRK-L SPCX-L RKLB-L XOM-S |
| 2026-12-03 | shares | H18 RSI(2) 5-day (by signal date) | 1 | | | | -2.57 | GILD-1 |
| 2026-12-03 | shares | OLD top 5 (descriptive) | 5 | | | | -0.14 | C-P UBER-P MS-P GILD-P CRWV-P |
| 2026-12-02 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 1 / 1 | +0.00 | -0.20 (5) | | SMCI-P ADBE-C GILD-C AMZN-C HOOD-P |
| 2026-12-02 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 1 / 1 | +0.00 | +0.00 (5) | | SMCI-P ADBE-C GOOG-P MCD-C ABBV-C |
| 2026-12-02 | direction | **H14 v2 step 3 x2 (>= 5 of 6)** | 5 | 2 / 1 | +0.20 | +0.20 (5) | | SMCI-P ADBE-C GILD-C HOOD-P NBIS-P |
| 2026-12-02 | direction | H7 top5 not moved > +0.5 % | 4 | 1 / 1 | +0.00 | +0.00 (4) | | AMZN-C ADBE-C HOOD-P NBIS-P |
| 2026-12-02 | direction | OLD top5 (all) | 5 | 1 / 2 | -0.20 | +0.20 (5) | | AMZN-C NVDA-P ADBE-C HOOD-P NBIS-P |
| 2026-12-02 | direction | random same-side control | 5 | 0 / 3 | -0.60 | -0.20 (5) | | GILD-P GLW-C ADBE-C APH-C SHOP-C |
| 2026-12-02 | paper | paper P6 | 4 | | | | +23.86 | RKLB-ATM RKLB-d30 CRWV-ATM CRWV-d30 |
| 2026-12-02 | paper | **paper P6m** | 4 | | | | +28.64 | RKLB-ATM RKLB-d30 CRWV-ATM CRWV-d30 |
| 2026-12-02 | shares | **H14 picks (descriptive)** | 5 | | | | +0.23 | SMCI-P ADBE-C GILD-C HOOD-P NBIS-P |
| 2026-12-02 | shares | H15 (H13 picks) | 5 | | | | +0.02 | SMCI-P ADBE-C GILD-C AMZN-C HOOD-P |
| 2026-12-02 | shares | H16 pullback limit (filled) | 1 | | | | -0.58 | GILD-C |
| 2026-12-02 | shares | H17 compression at a level | 5 | | | | -0.10 | CRWV-L UBER-S TJX-S PLTR-L ANET-L |
| 2026-12-02 | shares | OLD top 5 (descriptive) | 5 | | | | -0.04 | AMZN-C NVDA-P ADBE-C HOOD-P NBIS-P |
| 2026-12-01 | direction | H11 GV-B M1 + VT | 7 | 2 / 2 | +0.00 | +0.57 (7) | | BE-C C-C COIN-C HOOD-C MS-C MSTR-C XOM-C |
| 2026-12-01 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 0 / 2 | -0.40 | -0.20 (5) | | QCOM-P NKE-P XOM-P MSTR-C BE-C |
| 2026-12-01 | direction | **H13b checklist v2 exact (5m squeeze)** | 5 | 2 / 0 | +0.40 | +0.20 (5) | | QCOM-P NKE-P XOM-P SHOP-P MRNA-C |
| 2026-12-01 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 4 | 1 / 0 | +0.25 | +0.00 (4) | | QCOM-P NKE-P XOM-P SHOP-P |
| 2026-12-01 | direction | H8 top5 1H orange/red | 1 | 0 / 1 | -1.00 | -1.00 (1) | | MRK-C |
| 2026-12-01 | direction | H9 SPY against the gap (+/-0.5 %) | 1 | 0 / 1 | -1.00 | pending | | SPY-S gap +0.47% 13:00 -0.48% |
| 2026-12-01 | direction | OLD top5 (all) | 5 | 0 / 3 | -0.60 | -0.60 (5) | | NVDA-C ADBE-P BE-C MRK-C XOM-P |
| 2026-12-01 | direction | random same-side control | 5 | 2 / 3 | -0.20 | +0.20 (5) | | COIN-P AMZN-P GLW-P BA-C HOOD-P |
| 2026-12-01 | shares | H14 picks (descriptive) | 4 | | | | -0.01 | QCOM-P NKE-P XOM-P SHOP-P |
| 2026-12-01 | shares | H15 (H13 picks) | 5 | | | | -1.04 | QCOM-P NKE-P XOM-P MSTR-C BE-C |
| 2026-12-01 | shares | H16 pullback limit (filled) | 2 | | | | +1.81 | MSTR-C BE-C |
| 2026-12-01 | shares | H17 compression at a level | 5 | | | | +0.41 | SHOP-L ORCL-L NOW-S MRNA-L KLAC-L |
| 2026-12-01 | shares | **H18 RSI(2) 5-day (by signal date)** | 16 | | | | +3.83 | INTC-- GOOG-- MRVL-- CRWV-- XOM-- CSCO-- KLAC-- HOOD-- MCD-1 ABBV-1 BA-- VRT-- RKLB-- C-- SMCI-- GLW-- |
| 2026-12-01 | shares | OLD top 5 (descriptive) | 5 | | | | -1.05 | NVDA-C ADBE-P BE-C MRK-C XOM-P |
| 2026-11-30 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 2 / 2 | +0.00 | -0.20 (5) | | CRWV-C NBIS-C VRT-C ORCL-C GOOG-C |
| 2026-11-30 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 3 / 1 | +0.40 | +0.60 (5) | | NVDA-C CRM-P NBIS-C VRT-C GOOG-C |
| 2026-11-30 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 2 / 2 | +0.00 | -0.20 (5) | | CRWV-C NBIS-C VRT-C ORCL-C GOOG-C |
| 2026-11-30 | direction | **H7 top5 not moved > +0.5 %** | 1 | 1 / 0 | +1.00 | +1.00 (1) | | NVDA-C |
| 2026-11-30 | direction | OLD top5 (all) | 5 | 3 / 1 | +0.40 | +0.60 (5) | | NBIS-C CRWV-C NVDA-C GOOG-C ABBV-P |
| 2026-11-30 | direction | random same-side control | 5 | 1 / 1 | +0.00 | +0.20 (5) | | AMZN-C INTC-C ADBE-P ARM-C C-C |
| 2026-11-30 | paper | paper P0 | 2 | | | | -33.43 | ORCL-ATM ORCL-d30 |
| 2026-11-30 | paper | paper P1 | 2 | | | | -33.43 | ORCL-ATM ORCL-d30 |
| 2026-11-30 | paper | paper P2 | 2 | | | | -33.43 | ORCL-ATM ORCL-d30 |
| 2026-11-30 | paper | paper P3 | 2 | | | | -33.43 | ORCL-ATM ORCL-d30 |
| 2026-11-30 | paper | paper P4 | 2 | | | | -33.43 | ORCL-ATM ORCL-d30 |
| 2026-11-30 | paper | paper P5 | 2 | | | | -33.43 | ORCL-ATM ORCL-d30 |
| 2026-11-30 | paper | paper P7 | 2 | | | | -33.43 | ORCL-ATM ORCL-d30 |
| 2026-11-30 | paper | **paper P8** | 2 | | | | -32.36 | ORCL-ATM ORCL-d30 |
| 2026-11-27 | direction | H11 GV-B M1 + VT | 27 | 0 / 17 | -0.63 | -0.67 (27) | | AMZN-C ANET-C APH-C ARM-C BA-C BE-C C-C COHR-C COIN-C CSCO-C GLW-C GOOG-C HOOD-C HPE-C INTC-C KLAC-C LRCX-C MRVL-C MS-C MSTR-C ORCL-C PLTR-C QCOM-C RKLB-C SHOP-C SPCX-C VRT-C |
| 2026-11-27 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 0 / 1 | -0.20 | +0.60 (5) | | TJX-P ACN-P ADBE-P ABBV-P GILD-P |
| 2026-11-27 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 0 / 1 | -0.20 | +0.60 (5) | | TJX-P ACN-P ADBE-P ABBV-P GILD-P |
| 2026-11-27 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 0 / 1 | -0.20 | +0.60 (5) | | TJX-P ACN-P ADBE-P ABBV-P GILD-P |
| 2026-11-27 | direction | H7 top5 not moved > +0.5 % | 3 | 0 / 1 | -0.33 | +0.67 (3) | | ACN-P ADBE-P GILD-P |
| 2026-11-27 | direction | **H9 SPY against the gap (+/-0.5 %)** | 1 | 1 / 0 | +1.00 | pending | | SPY-S gap +1.27% 13:00 -0.71% |
| 2026-11-27 | direction | OLD top5 (all) | 5 | 0 / 1 | -0.20 | +0.60 (5) | | TJX-P ACN-P ADBE-P ABBV-P GILD-P |
| 2026-11-27 | direction | random same-side control | 5 | 3 / 0 | +0.60 | +0.80 (5) | | COIN-C MRK-P KLAC-C BA-C LRCX-C |
| 2026-11-25 | direction | H11 GV-B M1 + VT | 32 | 31 / 1 | +0.94 | +1.00 (32) | | AMZN-P ANET-P APH-P ARM-P BE-P C-P COHR-P COIN-P CRWD-P CRWV-P CSCO-P GLW-P GOOG-P HOOD-P HPE-P INTC-P KLAC-P LRCX-P MRVL-P MS-P MSTR-P NBIS-P NFLX-P NVDA-P NXPI-P ORCL-P PLTR-P QCOM-P SHOP-P SMCI-P SPCX-P VRT-P |
| 2026-11-25 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 3 / 1 | +0.40 | +0.40 (5) | | COHR-P CRWV-P BE-P XOM-C MCD-P |
| 2026-11-25 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 3 / 1 | +0.40 | +0.40 (5) | | COHR-P CRWV-P BE-P XOM-C MCD-P |
| 2026-11-25 | direction | **H14 v2 step 3 x2 (>= 5 of 6)** | 3 | 3 / 0 | +1.00 | +1.00 (3) | | COHR-P CRWV-P BE-P |
| 2026-11-25 | direction | **H7 top5 not moved > +0.5 %** | 5 | 5 / 0 | +1.00 | +0.20 (5) | | NBIS-P ANET-P SPCX-P PLTR-P NFLX-P |
| 2026-11-25 | direction | H9 SPY against the gap (+/-0.5 %) | 1 | 0 / 1 | -1.00 | pending | | SPY-L gap -2.17% 13:00 +1.93% |
| 2026-11-25 | direction | **OLD top5 (all)** | 5 | 5 / 0 | +1.00 | +0.20 (5) | | NBIS-P ANET-P SPCX-P PLTR-P NFLX-P |
| 2026-11-25 | direction | random same-side control | 5 | 3 / 1 | +0.40 | +0.40 (5) | | ACN-C MRK-C NXPI-P C-P SMCI-P |
| 2026-11-24 | direction | H10 V2 all tickers | 2 | 0 / 0 | +0.00 | +0.00 (2) | | INTC-P NFLX-C |
| 2026-11-24 | direction | H11 GV-A M1 + V2 | 1 | 0 / 0 | +0.00 | -1.00 (1) | | INTC-P |
| 2026-11-24 | direction | H11 GV-B M1 + VT | 9 | 2 / 7 | -0.56 | -1.00 (9) | | ARM-P HPE-P INTC-P KLAC-P LRCX-P NVDA-P NXPI-P QCOM-P SMCI-P |
| 2026-11-24 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 3 / 1 | +0.40 | +0.20 (5) | | NKE-C MRNA-C ANET-P ACN-C BA-C |
| 2026-11-24 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 2 / 0 | +0.40 | +0.20 (5) | | NFLX-C ACN-C CRM-C NKE-C RKLB-P |
| 2026-11-24 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 4 | 1 / 2 | -0.25 | -0.50 (4) | | NKE-C BKNG-C MS-C NFLX-C |
| 2026-11-24 | direction | H7 top5 not moved > +0.5 % | 1 | 0 / 0 | +0.00 | +1.00 (1) | | MCD-C |
| 2026-11-24 | direction | H8 top5 1H orange/red | 2 | 0 / 0 | +0.00 | -1.00 (2) | | CRM-C ADBE-C |
| 2026-11-24 | direction | **H9 SPY against the gap (+/-0.5 %)** | 1 | 1 / 0 | +1.00 | pending | | SPY-L gap -1.00% 13:00 +0.51% |
| 2026-11-24 | direction | OLD top5 (all) | 5 | 1 / 1 | +0.00 | -0.60 (5) | | CRM-C ADBE-C MCD-C MRNA-C BA-C |
| 2026-11-24 | direction | random same-side control | 5 | 0 / 4 | -0.80 | -1.00 (5) | | INTC-C RKLB-C APH-C ACN-P MSTR-C |
| 2026-11-24 | paper | paper P0 | 2 | | | | -2.44 | RKLB-ATM RKLB-d30 |
| 2026-11-24 | paper | paper P1 | 2 | | | | -2.44 | RKLB-ATM RKLB-d30 |
| 2026-11-24 | paper | paper P2 | 2 | | | | -2.44 | RKLB-ATM RKLB-d30 |
| 2026-11-24 | paper | **paper P3** | 2 | | | | +12.18 | RKLB-ATM RKLB-d30 |
| 2026-11-24 | paper | paper P4 | 2 | | | | -2.44 | RKLB-ATM RKLB-d30 |
| 2026-11-24 | paper | paper P5 | 2 | | | | -89.95 | RKLB-ATM RKLB-d30 |
| 2026-11-23 | direction | H10 V2 all tickers | 3 | 1 / 1 | +0.00 | +1.00 (3) | | CRWD-P GLW-C HPE-P |
| 2026-11-23 | direction | H11 GV-A M1 + V2 | 1 | 0 / 0 | +0.00 | +1.00 (1) | | GLW-C |
| 2026-11-23 | direction | H11 GV-B M1 + VT | 36 | 18 / 4 | +0.39 | +0.58 (36) | | AMZN-C ANET-C APH-C ARM-C BA-C BE-C BKNG-C C-C COHR-C COIN-C CRWV-C CSCO-C GLW-C GOOG-C HOOD-C HPE-C IBM-C INTC-C KLAC-C LRCX-C MRNA-C MRVL-C MS-C NBIS-C NFLX-C NOW-C NVDA-C NXPI-C ORCL-C PLTR-C QCOM-C RKLB-C SHOP-C SMCI-C UBER-C VRT-C |
| 2026-11-23 | direction | H13 checklist v2 (>= 4 of 5) | 4 | 0 / 1 | -0.25 | +0.25 (4) | | CRWD-P TJX-P MRK-C XOM-P |
| 2026-11-23 | direction | H13b checklist v2 exact (5m squeeze) | 2 | 0 / 0 | +0.00 | -0.50 (2) | | TJX-P XOM-P |
| 2026-11-23 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 1 | 0 / 0 | +0.00 | +1.00 (1) | | MRK-C |
| 2026-11-23 | direction | H7 top5 not moved > +0.5 % | 2 | 0 / 1 | -0.50 | -0.50 (2) | | XOM-P NKE-P |
| 2026-11-23 | direction | H8 top5 1H orange/red | 2 | 0 / 0 | +0.00 | -0.50 (2) | | TJX-P XOM-P |
| 2026-11-23 | direction | **H9 SPY against the gap (+/-0.5 %)** | 1 | 1 / 0 | +1.00 | pending | | SPY-S gap +4.86% 13:00 +0.27% |
| 2026-11-23 | direction | OLD top5 (all) | 5 | 0 / 2 | -0.40 | -0.40 (5) | | TJX-P CRWD-P XOM-P NKE-P NFLX-P |
| 2026-11-23 | direction | random same-side control | 5 | 0 / 2 | -0.40 | -0.40 (5) | | UBER-P NOW-P XOM-C IBM-P ADBE-P |
| 2026-11-20 | direction | **H10 V2 all tickers** | 2 | 2 / 0 | +1.00 | +0.00 (2) | | IBM-C NOW-C |
| 2026-11-20 | direction | H11 GV-B M1 + VT | 3 | 0 / 3 | -1.00 | +1.00 (3) | | ARM-P MRVL-P SPCX-P |
| 2026-11-20 | direction | H7 top5 not moved > +0.5 % | 2 | 1 / 0 | +0.50 | +0.00 (2) | | MCD-C COIN-P |
| 2026-11-20 | direction | H8 top5 1H orange/red | 1 | 0 / 1 | -1.00 | -1.00 (1) | | MRNA-C |
| 2026-11-20 | direction | **H9 SPY against the gap (+/-0.5 %)** | 1 | 1 / 0 | +1.00 | pending | | SPY-L gap -0.31% 13:00 -3.19% |
| 2026-11-20 | direction | OLD top5 (all) | 5 | 2 / 1 | +0.20 | -0.20 (5) | | ANET-P ACN-C MCD-C COIN-P MRNA-C |
| 2026-11-20 | direction | random same-side control | 5 | 3 / 0 | +0.60 | +0.80 (5) | | MRK-P NFLX-P GILD-P CRWV-P CSCO-P |
| 2026-11-19 | direction | H7 top5 not moved > +0.5 % | 2 | 0 / 2 | -1.00 | -1.00 (2) | | KLAC-C HOOD-C |
| 2026-11-19 | direction | H8 top5 1H orange/red | 2 | 0 / 2 | -1.00 | -1.00 (2) | | KLAC-C INTC-C |
| 2026-11-19 | direction | **OLD top5 (all)** | 5 | 2 / 3 | -0.20 | -0.20 (5) | | RKLB-P KLAC-C INTC-C HOOD-C BKNG-P |
| 2026-11-19 | direction | random same-side control | 5 | 1 / 4 | -0.60 | -0.60 (5) | | LRCX-C CSCO-C BKNG-C NFLX-C C-P |
