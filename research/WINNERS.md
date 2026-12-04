# Winners catalog (descriptive only -- never a verdict; pre-registered decisions stay at 60 forward days)

Rebuilt every run by `research/scripts/daily_winners.py`; full rows in `research/results/winners_catalog.csv`.
Direction score = (P1 right-first - wrong-first) / n, 07:00 PT entry, frozen P1 (+/-1.5 % within 16 bars). Paper = mean option return % at real bid/ask.

## Leaderboard so far

| category | stream | days | days won | n | P1 right / wrong | P1 net / signal | P2 net / signal | paper mean ret % |
|---|---|---|---|---|---|---|---|---|
| direction | H9 SPY against the gap (+/-0.5 %) | 8 | 5 | 8 | 5 / 3 | +0.25 |  | |
| direction | H7 top5 not moved > +0.5 % | 10 | 3 | 26 | 10 / 6 | +0.15 | +0.08 | |
| direction | H14 v2 step 3 x2 (>= 5 of 6) | 9 | 2 | 37 | 12 / 10 | +0.05 | +0.09 | |
| direction | OLD top5 (all) | 11 | 2 | 55 | 17 / 15 | +0.04 | -0.06 | |
| direction | H10 V2 all tickers | 3 | 1 | 7 | 3 / 1 | +0.29 | +0.43 | |
| direction | H13b checklist v2 exact (5m squeeze) | 9 | 1 | 42 | 14 / 8 | +0.14 | +0.19 | |
| direction | H11 GV-A M1 + V2 | 2 | 0 | 2 | 0 / 0 | +0.00 | +0.00 | |
| direction | H11 GV-B M1 + VT | 8 | 0 | 140 | 71 / 38 | +0.24 | +0.25 | |
| direction | H13 checklist v2 (>= 4 of 5) | 9 | 0 | 44 | 13 / 12 | +0.02 | +0.10 | |
| direction | H8 top5 1H orange/red | 7 | 0 | 13 | 2 / 4 | -0.15 | -0.80 | |
| direction | random same-side control | 11 | 0 | 55 | 17 / 21 | -0.07 | +0.00 | |
| direction (options flow) | F1 options flow (P1 day after) | 2 | 1 | 40 | 16 / 18 | -0.05 |  | |
| direction (options flow) | F3 options flow (P1 day after) | 1 | 1 | 20 | 13 / 5 | +0.40 |  | |
| paper option P&L | paper P3 | 2 | 1 | 4 |  | | | -10.62 |
| paper option P&L | paper P6 | 1 | 1 | 2 |  | | | -7.72 |
| paper option P&L | paper P8 | 1 | 1 | 2 |  | | | -32.36 |
| paper option P&L | paper P0 | 2 | 0 | 4 |  | | | -17.94 |
| paper option P&L | paper P1 | 2 | 0 | 4 |  | | | -17.94 |
| paper option P&L | paper P2 | 2 | 0 | 4 |  | | | -17.94 |
| paper option P&L | paper P4 | 2 | 0 | 4 |  | | | -17.94 |
| paper option P&L | paper P5 | 2 | 0 | 4 |  | | | -61.69 |
| paper option P&L | paper P7 | 1 | 0 | 2 |  | | | -33.43 |
| shares net % | H16 pullback limit (filled) | 4 | 3 | 7 |  | | | +0.87 |
| shares net % | H14 picks (descriptive) | 4 | 1 | 19 |  | | | -0.00 |
| shares net % | H15 (H13 picks) | 4 | 0 | 20 |  | | | -0.31 |
| shares net % | H17 compression at a level | 4 | 0 | 20 |  | | | +0.31 |
| shares net % | OLD top 5 (descriptive) | 4 | 0 | 20 |  | | | -0.22 |

## Day by day (winner in bold)

| date | category | stream | n | P1 right / wrong | P1 net / signal | P2 net / signal (scored) | paper mean ret % | picks |
|---|---|---|---|---|---|---|---|---|
| 2026-12-04 | direction | H11 GV-B M1 + VT | 18 | 16 / 2 | +0.78 | pending | | ANET-P APH-P ARM-P BE-P CRWV-P GLW-P HPE-P INTC-P KLAC-P LRCX-P MRVL-P NBIS-P NVDA-P NXPI-P ORCL-P QCOM-P SMCI-P VRT-P |
| 2026-12-04 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 3 / 2 | +0.20 | pending | | COHR-P BE-P MRVL-P RKLB-P NFLX-C |
| 2026-12-04 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 3 / 2 | +0.20 | pending | | RKLB-P HPE-P PLTR-P BE-P NFLX-C |
| 2026-12-04 | direction | H14 v2 step 3 x2 (>= 5 of 6) | 5 | 3 / 2 | +0.20 | pending | | COHR-P BE-P MRVL-P RKLB-P NFLX-C |
| 2026-12-04 | direction | **H7 top5 not moved > +0.5 %** | 2 | 2 / 0 | +1.00 | pending | | BE-P MRVL-P |
| 2026-12-04 | direction | H8 top5 1H orange/red | 3 | 2 / 0 | +0.67 | pending | | SPCX-P BE-P SMCI-P |
| 2026-12-04 | direction | H9 SPY against the gap (+/-0.5 %) | 1 | 0 / 1 | -1.00 | pending | | SPY-L gap -0.67% 13:00 -0.82% |
| 2026-12-04 | direction | OLD top5 (all) | 5 | 3 / 0 | +0.60 | pending | | SPCX-P BE-P MRVL-P SMCI-P TJX-C |
| 2026-12-04 | direction | random same-side control | 5 | 3 / 0 | +0.60 | pending | | ADBE-P GILD-P PLTR-P TJX-C MSTR-P |
| 2026-12-04 | direction (options flow) | F1 options flow (P1 day after) | 20 | 9 / 9 | +0.00 | n/a | | MSTR-L COIN-L NFLX-L IBM-L NBIS-L KLAC-L CSCO-L NVDA-L CRM-L MRVL-L BA-S NKE-S CRWD-S ABBV-S ACN-S ARM-S RKLB-S TJX-S QCOM-S NXPI-S |
| 2026-12-04 | direction (options flow) | **F3 options flow (P1 day after)** | 20 | 13 / 5 | +0.40 | n/a | | MSTR-S CRWD-S CRM-S SMCI-S ARM-S COIN-S NBIS-S MRVL-S NKE-S MS-S CSCO-L ANET-L IBM-L BE-L ADBE-L ORCL-L RKLB-L BKNG-L SPCX-L VRT-L |
| 2026-12-04 | shares | H14 picks (descriptive) | 5 | | | | +0.00 | COHR-P BE-P MRVL-P RKLB-P NFLX-C |
| 2026-12-04 | shares | H15 (H13 picks) | 5 | | | | +0.00 | COHR-P BE-P MRVL-P RKLB-P NFLX-C |
| 2026-12-04 | shares | **H16 pullback limit (filled)** | 3 | | | | +0.54 | COHR-P MRVL-P RKLB-P |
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
| 2026-12-03 | shares | OLD top 5 (descriptive) | 5 | | | | -0.14 | C-P UBER-P MS-P GILD-P CRWV-P |
| 2026-12-02 | direction | H13 checklist v2 (>= 4 of 5) | 5 | 1 / 1 | +0.00 | -0.20 (5) | | ADBE-C SMCI-P GILD-C AMZN-C HOOD-P |
| 2026-12-02 | direction | H13b checklist v2 exact (5m squeeze) | 5 | 1 / 1 | +0.00 | +0.00 (5) | | ADBE-C SMCI-P GOOG-P MCD-C ABBV-C |
| 2026-12-02 | direction | **H14 v2 step 3 x2 (>= 5 of 6)** | 5 | 2 / 1 | +0.20 | +0.20 (5) | | ADBE-C SMCI-P GILD-C HOOD-P NBIS-P |
| 2026-12-02 | direction | H7 top5 not moved > +0.5 % | 4 | 1 / 1 | +0.00 | +0.00 (4) | | AMZN-C ADBE-C HOOD-P NBIS-P |
| 2026-12-02 | direction | OLD top5 (all) | 5 | 1 / 2 | -0.20 | +0.20 (5) | | AMZN-C NVDA-P ADBE-C HOOD-P NBIS-P |
| 2026-12-02 | direction | random same-side control | 5 | 0 / 3 | -0.60 | -0.20 (5) | | GILD-P GLW-C ADBE-C APH-C SHOP-C |
| 2026-12-02 | paper | **paper P6** | 2 | | | | -7.72 | RKLB-ATM RKLB-d30 |
| 2026-12-02 | shares | **H14 picks (descriptive)** | 5 | | | | +0.23 | ADBE-C SMCI-P GILD-C HOOD-P NBIS-P |
| 2026-12-02 | shares | H15 (H13 picks) | 5 | | | | +0.02 | ADBE-C SMCI-P GILD-C AMZN-C HOOD-P |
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
| 2026-12-01 | shares | **H16 pullback limit (filled)** | 2 | | | | +1.81 | MSTR-C BE-C |
| 2026-12-01 | shares | H17 compression at a level | 5 | | | | +0.41 | SHOP-L ORCL-L NOW-S MRNA-L KLAC-L |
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
