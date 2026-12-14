# Winners catalog (descriptive only -- never a verdict; pre-registered decisions stay at 60 forward days)

Rebuilt every run by `research/scripts/daily_winners.py`; full rows in `research/results/winners_catalog.csv`.
Direction score = (P1 right-first - wrong-first) / n, 07:00 PT entry, frozen P1 (+/-1.5 % within 16 bars). Paper = mean option return % at real bid/ask.

## Leaderboard so far

| category | stream | days | days won | n | P1 right / wrong | P1 net / signal | P2 net / signal | paper mean ret % |
|---|---|---|---|---|---|---|---|---|
| direction | H9 SPY against the gap (+/-0.5 %) | 12 | 7 | 12 | 7 / 5 | +0.17 |  | |
| direction | H7 top5 not moved > +0.5 % | 14 | 4 | 33 | 11 / 11 | +0.00 | +0.06 | |
| direction | H14 v2 step 3 x2 (>= 5 of 6) | 15 | 3 | 67 | 21 / 23 | -0.03 | +0.06 | |
| direction | OLD top5 (all) | 17 | 2 | 85 | 21 / 33 | -0.14 | -0.14 | |
| direction | H10 V2 all tickers | 5 | 1 | 9 | 3 / 3 | +0.00 | +0.22 | |
| direction | H11 GV-B M1 + VT | 12 | 1 | 159 | 73 / 46 | +0.17 | +0.04 | |
| direction | H13 checklist v2 (>= 4 of 5) | 15 | 1 | 74 | 22 / 25 | -0.04 | +0.01 | |
| direction | H13b checklist v2 exact (5m squeeze) | 15 | 1 | 72 | 21 / 22 | -0.01 | +0.07 | |
| direction | H8 top5 1H orange/red | 13 | 1 | 20 | 3 / 8 | -0.25 | -0.37 | |
| direction | random same-side control | 17 | 1 | 85 | 21 / 39 | -0.21 | -0.09 | |
| direction | H11 GV-A M1 + V2 | 2 | 0 | 2 | 0 / 0 | +0.00 | +0.00 | |
| direction (options flow) | F1 options flow (P1 day after) | 8 | 5 | 160 | 58 / 63 | -0.03 |  | |
| direction (options flow) | F3 options flow (P1 day after) | 7 | 4 | 140 | 57 / 53 | +0.03 |  | |
| paper option P&L | paper P6m | 5 | 2 | 16 |  | | | +9.07 |
| paper option P&L | paper P0c1 | 5 | 1 | 20 |  | | | -4.90 |
| paper option P&L | paper P3 | 4 | 1 | 8 |  | | | -13.98 |
| paper option P&L | paper P4c1 | 5 | 1 | 20 |  | | | -4.90 |
| paper option P&L | paper P4f | 6 | 1 | 91 |  | | | -0.68 |
| paper option P&L | paper P5c1 | 5 | 1 | 20 |  | | | -5.56 |
| paper option P&L | paper P5c2 | 4 | 1 | 24 |  | | | -6.97 |
| paper option P&L | paper P6 | 5 | 1 | 16 |  | | | +9.73 |
| paper option P&L | paper P6mg | 1 | 1 | 5 |  | | | +16.09 |
| paper option P&L | paper P8 | 3 | 1 | 6 |  | | | -17.67 |
| paper option P&L | paper P0 | 4 | 0 | 8 |  | | | -13.81 |
| paper option P&L | paper P0c2 | 4 | 0 | 24 |  | | | -6.26 |
| paper option P&L | paper P0c3 | 2 | 0 | 8 |  | | | -4.53 |
| paper option P&L | paper P0f | 6 | 0 | 95 |  | | | -0.72 |
| paper option P&L | paper P0g | 1 | 0 | 3 |  | | | -9.93 |
| paper option P&L | paper P0gf | 1 | 0 | 19 |  | | | +1.77 |
| paper option P&L | paper P0gw | 1 | 0 | 17 |  | | | +4.95 |
| paper option P&L | paper P0w | 5 | 0 | 43 |  | | | -2.64 |
| paper option P&L | paper P1 | 4 | 0 | 8 |  | | | -13.81 |
| paper option P&L | paper P10 | 2 | 0 | 4 |  | | | -28.20 |
| paper option P&L | paper P10c1 | 5 | 0 | 20 |  | | | -9.18 |
| paper option P&L | paper P10c2 | 4 | 0 | 24 |  | | | -15.28 |
| paper option P&L | paper P10c3 | 2 | 0 | 8 |  | | | -14.26 |
| paper option P&L | paper P10f | 6 | 0 | 95 |  | | | -12.19 |
| paper option P&L | paper P10g | 1 | 0 | 3 |  | | | -37.60 |
| paper option P&L | paper P10gf | 1 | 0 | 19 |  | | | -22.66 |
| paper option P&L | paper P10gw | 1 | 0 | 17 |  | | | -6.63 |
| paper option P&L | paper P10w | 5 | 0 | 43 |  | | | -13.38 |
| paper option P&L | paper P1f | 6 | 0 | 95 |  | | | -0.72 |
| paper option P&L | paper P1m | 2 | 0 | 4 |  | | | -28.20 |
| paper option P&L | paper P1mf | 6 | 0 | 95 |  | | | -12.19 |
| paper option P&L | paper P1mw | 5 | 0 | 43 |  | | | -13.38 |
| paper option P&L | paper P1w | 5 | 0 | 43 |  | | | -2.64 |
| paper option P&L | paper P2 | 4 | 0 | 8 |  | | | -13.81 |
| paper option P&L | paper P2f | 6 | 0 | 95 |  | | | -0.67 |
| paper option P&L | paper P2g | 1 | 0 | 3 |  | | | -9.93 |
| paper option P&L | paper P2gf | 1 | 0 | 19 |  | | | +1.77 |
| paper option P&L | paper P2gw | 1 | 0 | 17 |  | | | +4.95 |
| paper option P&L | paper P2m | 2 | 0 | 4 |  | | | -28.20 |
| paper option P&L | paper P2mf | 6 | 0 | 95 |  | | | -12.19 |
| paper option P&L | paper P2mg | 1 | 0 | 3 |  | | | -37.60 |
| paper option P&L | paper P2mgf | 1 | 0 | 19 |  | | | -22.66 |
| paper option P&L | paper P2mgw | 1 | 0 | 17 |  | | | -6.63 |
| paper option P&L | paper P2mw | 5 | 0 | 43 |  | | | -13.38 |
| paper option P&L | paper P2w | 5 | 0 | 43 |  | | | -2.64 |
| paper option P&L | paper P3f | 6 | 0 | 95 |  | | | -5.18 |
| paper option P&L | paper P3g | 1 | 0 | 3 |  | | | -11.78 |
| paper option P&L | paper P3gf | 1 | 0 | 19 |  | | | -5.21 |
| paper option P&L | paper P3gw | 1 | 0 | 17 |  | | | +5.34 |
| paper option P&L | paper P3m | 2 | 0 | 4 |  | | | -28.20 |
| paper option P&L | paper P3mf | 6 | 0 | 95 |  | | | -13.56 |
| paper option P&L | paper P3mg | 1 | 0 | 3 |  | | | -37.60 |
| paper option P&L | paper P3mgf | 1 | 0 | 19 |  | | | -22.66 |
| paper option P&L | paper P3mgw | 1 | 0 | 17 |  | | | -6.42 |
| paper option P&L | paper P3mw | 5 | 0 | 43 |  | | | -18.13 |
| paper option P&L | paper P3w | 5 | 0 | 43 |  | | | -5.48 |
| paper option P&L | paper P4 | 4 | 0 | 8 |  | | | -13.81 |
| paper option P&L | paper P4c2 | 4 | 0 | 24 |  | | | -6.46 |
| paper option P&L | paper P4c3 | 2 | 0 | 8 |  | | | -4.53 |
| paper option P&L | paper P4g | 1 | 0 | 3 |  | | | -9.93 |
| paper option P&L | paper P4gf | 1 | 0 | 19 |  | | | +1.53 |
| paper option P&L | paper P4gw | 1 | 0 | 17 |  | | | +6.20 |
| paper option P&L | paper P4m | 2 | 0 | 4 |  | | | -28.20 |
| paper option P&L | paper P4mf | 6 | 0 | 93 |  | | | -10.21 |
| paper option P&L | paper P4mg | 1 | 0 | 3 |  | | | -37.60 |
| paper option P&L | paper P4mgf | 1 | 0 | 19 |  | | | -22.66 |
| paper option P&L | paper P4mgw | 1 | 0 | 17 |  | | | -6.63 |
| paper option P&L | paper P4mw | 5 | 0 | 43 |  | | | -13.38 |
| paper option P&L | paper P4w | 5 | 0 | 42 |  | | | -2.35 |
| paper option P&L | paper P5 | 4 | 0 | 8 |  | | | -42.17 |
| paper option P&L | paper P5c3 | 2 | 0 | 8 |  | | | -15.25 |
| paper option P&L | paper P5f | 6 | 0 | 93 |  | | | -6.02 |
| paper option P&L | paper P5m | 2 | 0 | 4 |  | | | -28.20 |
| paper option P&L | paper P5mf | 6 | 0 | 95 |  | | | -16.08 |
| paper option P&L | paper P5mw | 5 | 0 | 43 |  | | | -22.50 |
| paper option P&L | paper P5w | 5 | 0 | 43 |  | | | -3.72 |
| paper option P&L | paper P6g | 1 | 0 | 5 |  | | | +14.69 |
| paper option P&L | paper P7 | 3 | 0 | 6 |  | | | -17.59 |
| paper option P&L | paper P7f | 6 | 0 | 95 |  | | | -0.72 |
| paper option P&L | paper P7g | 1 | 0 | 3 |  | | | -9.93 |
| paper option P&L | paper P7gf | 1 | 0 | 19 |  | | | +1.77 |
| paper option P&L | paper P7gw | 1 | 0 | 17 |  | | | +4.95 |
| paper option P&L | paper P7m | 2 | 0 | 4 |  | | | -28.20 |
| paper option P&L | paper P7mf | 6 | 0 | 95 |  | | | -12.72 |
| paper option P&L | paper P7mg | 1 | 0 | 3 |  | | | -37.60 |
| paper option P&L | paper P7mgf | 1 | 0 | 19 |  | | | -25.31 |
| paper option P&L | paper P7mgw | 1 | 0 | 17 |  | | | -6.63 |
| paper option P&L | paper P7mw | 5 | 0 | 43 |  | | | -13.38 |
| paper option P&L | paper P7w | 5 | 0 | 43 |  | | | -2.64 |
| paper option P&L | paper P8f | 6 | 0 | 95 |  | | | -5.51 |
| paper option P&L | paper P8g | 1 | 0 | 3 |  | | | -13.76 |
| paper option P&L | paper P8gf | 1 | 0 | 19 |  | | | -9.58 |
| paper option P&L | paper P8gw | 1 | 0 | 17 |  | | | -1.23 |
| paper option P&L | paper P8w | 5 | 0 | 43 |  | | | -9.94 |
| paper option P&L | paper P9 | 2 | 0 | 4 |  | | | -9.26 |
| paper option P&L | paper P9f | 6 | 0 | 95 |  | | | -6.52 |
| paper option P&L | paper P9g | 1 | 0 | 3 |  | | | -12.34 |
| paper option P&L | paper P9gf | 1 | 0 | 19 |  | | | -11.72 |
| paper option P&L | paper P9gw | 1 | 0 | 17 |  | | | -1.41 |
| paper option P&L | paper P9w | 5 | 0 | 43 |  | | | -8.98 |
| paper option P&L | paper ST1 | 1 | 0 | 2 |  | | | -7.42 |
| paper option P&L | paper ST2 | 1 | 0 | 2 |  | | | -7.45 |
| shares net % | H16 pullback limit (filled) | 10 | 4 | 28 |  | | | +0.09 |
| shares net % | H17 compression at a level | 10 | 3 | 50 |  | | | +0.19 |
| shares net % | H14 picks (descriptive) | 10 | 2 | 49 |  | | | -0.10 |
| shares net % | H18 RSI(2) 5-day (by signal date) | 3 | 1 | 18 |  | | | +2.63 |
| shares net % | H15 (H13 picks) | 10 | 0 | 50 |  | | | -0.47 |
| shares net % | OLD top 5 (descriptive) | 10 | 0 | 50 |  | | | -0.55 |

## Day by day (winner in bold)

| date | category | stream | n | P1 right / wrong | P1 net / signal | P2 net / signal (scored) | paper mean ret % | picks |
|---|---|---|---|---|---|---|---|---|
| 2026-12-14 | direction | H11 GV-B M1 + VT | 3 | 1 / 1 | +0.00 | pending | | MCD-C ORCL-C RKLB-C |
| 2026-12-14 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 2 / 3 | -0.20 | pending | | MRVL-C GLW-C GOOG-C BKNG-P MRNA-P |
| 2026-12-14 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 1 / 4 | -0.60 | pending | | GLW-C APH-C VRT-C MRNA-P GOOG-C |
| 2026-12-14 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 1 / 4 | -0.60 | pending | | MRVL-C GLW-C GOOG-C BKNG-P BE-C |
| 2026-12-14 | direction | **H7 top5 not moved > +0.5 %** | 1 | 1 / 0 | +1.00 | pending | | MRNA-P |
| 2026-12-14 | direction | H8 top5 1H orange/red | 1 | 0 / 1 | -1.00 | pending | | MRVL-C |
| 2026-12-14 | direction | H9 SPY against the gap (+/-0.5 %) | 1 | 0 / 1 | -1.00 | pending | | SPY-S gap +0.31% 13:00 +1.43% |
| 2026-12-14 | direction | OLD top5 (all) | 5 | 1 / 3 | -0.40 | pending | | SPCX-C SHOP-C MRVL-C GOOG-C MRNA-P |
| 2026-12-14 | direction | random same-side control | 5 | 0 / 5 | -1.00 | pending | | ACN-C INTC-C ADBE-C COHR-C HOOD-P |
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
| 2026-12-14 | paper | **paper P4f** | 7 | | | | +19.64 | ARM-d30 ARM-ATM VRT-ATM MRVL-ATM MRVL-d30 PLTR-ATM COHR-ATM |
| 2026-12-14 | paper | paper P4mf | 9 | | | | +16.18 | ARM-ATM ARM-d30 PLTR-ATM VRT-ATM COHR-ATM MRVL-ATM MRVL-d30 CRWD-ATM NBIS-ATM |
| 2026-12-14 | paper | paper P4mw | 3 | | | | -21.88 | KLAC-ATM BE-ATM BE-d30 |
| 2026-12-14 | paper | paper P4w | 2 | | | | -23.94 | BE-ATM BE-d30 |
| 2026-12-14 | paper | paper P5c1 | 5 | | | | -13.26 | INTC-d30 INTC-ATM NVDA-ATM NVDA-d30 PLTR-ATM |
| 2026-12-14 | paper | paper P5f | 9 | | | | +10.35 | ARM-d30 ARM-ATM VRT-ATM MRVL-ATM MRVL-d30 PLTR-ATM IBM-ATM IBM-d30 COHR-ATM |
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
| 2026-12-14 | shares | H14 picks (descriptive) | 5 | | | | +0.16 | MRVL-C GLW-C GOOG-C BKNG-P BE-C |
| 2026-12-14 | shares | H15 (H13 picks) | 5 | | | | +0.39 | MRVL-C GLW-C GOOG-C BKNG-P MRNA-P |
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
| 2026-12-11 | shares | **H17 compression at a level** | 5 | | | | +0.12 | ADBE-S UBER-S MRNA-S NXPI-L GILD-S |
| 2026-12-11 | shares | OLD top 5 (descriptive) | 5 | | | | -1.20 | INTC-P QCOM-P BE-P HOOD-P BA-C |
| 2026-12-10 | direction | H11 GV-B M1 + VT | 5 | 0 / 5 | -1.00 | -0.60 (5) | | ADBE-P C-P INTC-P LRCX-P QCOM-P |
| 2026-12-10 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 0 / 4 | -0.80 | -1.00 (5) | | GOOG-C LRCX-C C-C UBER-C NBIS-C |
| 2026-12-10 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 2 / 3 | -0.20 | -0.20 (5) | | GOOG-C LRCX-C NOW-P NBIS-C COIN-P |
| 2026-12-10 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 1 / 3 | -0.40 | -0.60 (5) | | GOOG-C LRCX-C C-C UBER-C COIN-P |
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
| 2026-12-10 | shares | **H14 picks (descriptive)** | 5 | | | | +0.07 | GOOG-C LRCX-C C-C UBER-C COIN-P |
| 2026-12-10 | shares | H15 (H13 picks) | 5 | | | | -1.34 | GOOG-C LRCX-C C-C UBER-C NBIS-C |
| 2026-12-10 | shares | H16 pullback limit (filled) | 4 | | | | -1.80 | GOOG-C LRCX-C C-C NBIS-C |
| 2026-12-10 | shares | H17 compression at a level | 5 | | | | -0.06 | GILD-S CRM-S LRCX-S GLW-L NVDA-L |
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
| 2026-12-08 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 1 / 2 | -0.20 | +0.00 (5) | | PLTR-C AMZN-C NFLX-C RKLB-C NOW-C |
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
| 2026-12-07 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 2 / 2 | +0.00 | +0.00 (5) | | NXPI-P XOM-C MRVL-P MRNA-P RKLB-P |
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
| 2026-12-07 | shares | H15 (H13 picks) | 5 | | | | -0.78 | NXPI-P XOM-C MRVL-P MRNA-P RKLB-P |
| 2026-12-07 | shares | **H16 pullback limit (filled)** | 2 | | | | +0.70 | NXPI-P XOM-C |
| 2026-12-07 | shares | H17 compression at a level | 5 | | | | -1.50 | C-S MRK-L COIN-S PLTR-S MSTR-S |
| 2026-12-07 | shares | H18 RSI(2) 5-day (by signal date) | 1 | | | | -11.29 | SHOP-- |
| 2026-12-07 | shares | OLD top 5 (descriptive) | 5 | | | | -0.64 | QCOM-P BE-P MRVL-P RKLB-P XOM-C |
| 2026-12-04 | direction | H11 GV-B M1 + VT | 18 | 16 / 2 | +0.78 | -1.00 (18) | | ANET-P APH-P ARM-P BE-P CRWV-P GLW-P HPE-P INTC-P KLAC-P LRCX-P MRVL-P NBIS-P NVDA-P NXPI-P ORCL-P QCOM-P SMCI-P VRT-P |
| 2026-12-04 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 3 / 2 | +0.20 | +0.20 (5) | | BE-P COHR-P MRVL-P RKLB-P NFLX-C |
| 2026-12-04 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 3 / 2 | +0.20 | +0.60 (5) | | RKLB-P HPE-P PLTR-P BE-P NFLX-C |
| 2026-12-04 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 3 / 2 | +0.20 | +0.20 (5) | | BE-P COHR-P MRVL-P RKLB-P NFLX-C |
| 2026-12-04 | direction | **H7 top5 not moved > +0.5 %** | 2 | 2 / 0 | +1.00 | +1.00 (2) | | BE-P MRVL-P |
| 2026-12-04 | direction | H8 top5 1H orange/red | 3 | 2 / 0 | +0.67 | +1.00 (3) | | SPCX-P BE-P SMCI-P |
| 2026-12-04 | direction | H9 SPY against the gap (+/-0.5 %) | 1 | 0 / 1 | -1.00 | pending | | SPY-L gap -0.67% 13:00 -0.82% |
| 2026-12-04 | direction | OLD top5 (all) | 5 | 3 / 0 | +0.60 | +0.60 (5) | | SPCX-P BE-P MRVL-P SMCI-P TJX-C |
| 2026-12-04 | direction | random same-side control | 5 | 3 / 0 | +0.60 | +0.40 (5) | | ADBE-P GILD-P PLTR-P TJX-C MSTR-P |
| 2026-12-04 | direction (options flow) | F1 options flow (P1 day after) | 20 | 9 / 9 | +0.00 | n/a | | MSTR-L COIN-L NFLX-L IBM-L NBIS-L KLAC-L CSCO-L NVDA-L CRM-L MRVL-L BA-S NKE-S CRWD-S ABBV-S ACN-S ARM-S RKLB-S TJX-S QCOM-S NXPI-S |
| 2026-12-04 | direction (options flow) | **F3 options flow (P1 day after)** | 20 | 13 / 5 | +0.40 | n/a | | MSTR-S CRWD-S CRM-S SMCI-S ARM-S COIN-S NBIS-S MRVL-S NKE-S MS-S CSCO-L ANET-L IBM-L BE-L ADBE-L ORCL-L RKLB-L BKNG-L SPCX-L VRT-L |
| 2026-12-04 | shares | H14 picks (descriptive) | 5 | | | | +0.00 | BE-P COHR-P MRVL-P RKLB-P NFLX-C |
| 2026-12-04 | shares | H15 (H13 picks) | 5 | | | | +0.00 | BE-P COHR-P MRVL-P RKLB-P NFLX-C |
| 2026-12-04 | shares | **H16 pullback limit (filled)** | 3 | | | | +0.54 | COHR-P MRVL-P RKLB-P |
| 2026-12-04 | shares | H17 compression at a level | 5 | | | | -0.16 | BA-S CRWD-L XOM-S IBM-L NOW-S |
| 2026-12-04 | shares | OLD top 5 (descriptive) | 5 | | | | +0.36 | SPCX-P BE-P MRVL-P SMCI-P TJX-C |
| 2026-12-03 | direction | H11 GV-B M1 + VT | 8 | 2 / 2 | +0.00 | -0.25 (8) | | BKNG-P C-P COIN-P MS-P MSTR-P NOW-P NVDA-P XOM-P |
| 2026-12-03 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 2 / 0 | +0.40 | +0.40 (5) | | C-P BKNG-P MS-P HPE-C VRT-C |
| 2026-12-03 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 0 / 2 | -0.40 | -0.40 (5) | | GOOG-P C-P CRWV-P BE-P BKNG-P |
| 2026-12-03 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 0 / 2 | -0.40 | -0.40 (5) | | C-P BKNG-P MS-P CRWV-P BE-P |
| 2026-12-03 | direction | H7 top5 not moved > +0.5 % | 4 | 0 / 1 | -0.25 | +0.00 (4) | | C-P MS-P GILD-P CRWV-P |
| 2026-12-03 | direction | H8 top5 1H orange/red | 2 | 0 / 0 | +0.00 | -0.50 (2) | | UBER-P GILD-P |
| 2026-12-03 | direction | **H9 SPY against the gap (+/-0.5 %)** | 1 | 1 / 0 | +1.00 | pending | | SPY-L gap -0.77% 13:00 +0.81% |
| 2026-12-03 | direction | OLD top5 (all) | 5 | 0 / 1 | -0.20 | -0.20 (5) | | C-P UBER-P MS-P GILD-P CRWV-P |
| 2026-12-03 | direction | random same-side control | 5 | 1 / 3 | -0.40 | -0.20 (5) | | MRVL-P KLAC-P HPE-P AMZN-P NOW-C |
| 2026-12-03 | direction (options flow) | **F1 options flow (P1 day after)** | 20 | 7 / 9 | -0.10 | n/a | | NFLX-L ACN-L MRVL-L NVDA-L CRWD-L APH-L ORCL-L NBIS-L NOW-L CRWV-L MRNA-S SHOP-S BA-S MSTR-S COIN-S BE-S ANET-S VRT-S ADBE-S NXPI-S |
| 2026-12-03 | shares | H14 picks (descriptive) | 5 | | | | -0.24 | C-P BKNG-P MS-P CRWV-P BE-P |
| 2026-12-03 | shares | H15 (H13 picks) | 5 | | | | -0.30 | C-P BKNG-P MS-P HPE-C VRT-C |
| 2026-12-03 | shares | H16 pullback limit (filled) | 2 | | | | +0.44 | HPE-C VRT-C |
| 2026-12-03 | shares | **H17 compression at a level** | 5 | | | | +1.08 | INTC-L MRK-L SPCX-L RKLB-L XOM-S |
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
