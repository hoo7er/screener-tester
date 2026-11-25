"""Forward tally for H9 (pre-registered 2026-11-19 09:10 PT, forward only; rule text in LEDGER.md, frozen):
on days after 2026-11-19 when SPY opens with a gap >= 0.25 % vs the prior close, trade SPY AGAINST the gap at the 06:30 PT open.
Score: +/-0.5 % from the open within 16 fifteen-min bars (same session), right-first vs wrong-first (both in one bar = neither);
also SPY's 13:00 PT close vs the open, signed in the trade direction. Decision only at >= 60 qualifying days ('too early' before).
SPY bars: any index_bars_*.csv.gz (columns time, ticker, Open, High, Low, Close) -- e.g. SPY rows of the Schwab 5-min pull;
5-min bars are grouped into 15-min bars (16 x 15 min = 06:30-10:30 PT). Prior close = last regular-session bar close of the prior day.
Read-only; never used for tuning. Usage: python -I h9_fwd.py <index_bars_dir> <out_csv>"""
import sys, glob, numpy as np, pandas as pd
IX, OUT = sys.argv[1:3]
NY = 'America/New_York'; START = '2026-11-19'
ix = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{IX}/index_bars_*.csv.gz'))], ignore_index=True)
ix = ix[ix.ticker == 'SPY'].copy(); ix['et'] = pd.to_datetime(ix.time, utc=True).dt.tz_convert(NY)
ix = ix.sort_values('et').drop_duplicates('et'); mm = ix.et.dt.hour * 60 + ix.et.dt.minute
ix = ix[(mm >= 570) & (mm < 960)].copy(); ix['d'] = ix.et.dt.date.astype(str)
days = sorted(ix.d.unique()); rows = []
for i, d in enumerate(days):
    if d <= START or i == 0: continue
    g = ix[ix.d == d]; p = ix[ix.d == days[i - 1]]
    if g.et.iloc[0].hour * 60 + g.et.iloc[0].minute != 570: continue
    o = g.Open.iloc[0]; pc = p.Close.iloc[-1]; gap = (o / pc - 1) * 100
    complete = (g.et.iloc[-1].hour * 60 + g.et.iloc[-1].minute) >= 955
    r = dict(date=d, spy_open=o, prior_close=pc, gap_pct=round(gap, 3), qualifies=abs(gap) >= 0.25, side=None, P1_r=np.nan, P1_w=np.nan, close1300_signed_pct=np.nan)
    if abs(gap) >= 0.25 and complete:
        sgn = -1 if gap > 0 else 1; r['side'] = 'LONG' if sgn > 0 else 'SHORT'
        b = g.set_index('et')[['High', 'Low', 'Close']].resample('15min', origin='start_day', offset='30min').agg({'High': 'max', 'Low': 'min', 'Close': 'last'}).dropna()
        b = b[b.index.hour * 60 + b.index.minute >= 570].iloc[:16]
        up = b.High.values >= o * 1.005; dn = b.Low.values <= o * 0.995
        right = up if sgn > 0 else dn; wrong = dn if sgn > 0 else up
        res = (0, 0)
        for rr, ww in zip(right, wrong):
            if rr and ww: res = (0, 0); break
            if rr: res = (1, 0); break
            if ww: res = (0, 1); break
        r['P1_r'], r['P1_w'] = res
        c13 = g[g.et.dt.hour * 60 + g.et.dt.minute <= 955].Close.iloc[-1]
        r['close1300_signed_pct'] = round(sgn * (c13 / o - 1) * 100, 3)
    rows.append(r)
out = pd.DataFrame(rows); out.to_csv(OUT, index=False)
q = out[out.qualifies & out.P1_r.notna()]
print(out.to_string())
print(f'H9: {len(out)} days checked, {len(q)} qualifying; right-first {q.P1_r.sum():.0f}, wrong-first {q.P1_w.sum():.0f}; '
      f'mean 13:00 PT signed {q.close1300_signed_pct.mean() if len(q) else float("nan"):.2f} %; status: ' + ('too early, no conclusion' if len(q) < 60 else 'decision due'))
