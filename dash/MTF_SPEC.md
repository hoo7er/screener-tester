# Top-down VWAP entry (candidate rule set family "TD", spec v1, owner idea 2026-12-17)

Paper-only until it passes dash/PROTOCOL.md. Every threshold below is a default to be tested, not a tuned value. Puts mirror calls.

0. 1H bias (multi-day): price vs an anchored VWAP (default anchor: first 1-hour bar of the current week; Monday uses the prior week) built from 5-min bars. Long only if the last closed 1H bar is above it and its slope is up; short only if below and sloping down.
1. 15m check: a 15m bar has closed beyond session VWAP, VWAP slope over 30 min agrees, breakout-bar volume >= 1.5x the mean of the prior 10 bars.
2. 5m setup: pullback to within 0.3 % of session VWAP, pullback volume below breakout volume, no 5m close through VWAP, last 5m higher low (lower high for puts) intact.
3. 1m trigger: a 1m touch of VWAP, then a higher 1m low, then a 1m close above the highest high of the pullback bars on volume above its 10-bar mean. Stop: just below the 1m pivot low. Other exits as Live Paper.

Tests before any live use (replay on stored bars, option-return scoring, random control, many-tests correction):
 - Ablation: 0+1+2+3 vs 1+2+3 vs 2+3 vs the current >= 1.6 % floor. A layer stays only if it improves the result.
 - Each layer logged per decision (like vwap_gate_<day>.csv) so a live paper run can be audited.
Known limits: very few trades per day; tight 1m stops vs option spreads; 1m history is short (bar archive started 2026-12-17).
