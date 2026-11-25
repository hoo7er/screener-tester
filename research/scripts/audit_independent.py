"""Stage A1 audit (pre-registered 2026-11-25 PT): INDEPENDENT re-implementation of the frozen P1 / P2 scoring for forward screener_top5 and
control_random signals (07:00 PT entry, delay 0). Written from the rule text, not from top5_fwd_h8.py's score():
  entry = close of the 15-min bar that ENDS at decision_end;
  P1 = first of +/-1.5 % hit within the next 16 fifteen-min bars of the same session (cut at the close); right-first / wrong-first;
       touching both sides in the same bar = neither; no hit and window not complete = pending.
  P2 = same with +/-2 % through the next trading day's close (pending if that day is missing / incomplete and nothing hit yet).
Usage: python -I audit_independent.py <data_dir> <out_csv> [only_date_after=2026-11-18]"""
import sys, glob, pandas as pd, numpy as np
D, OUT = sys.argv[1], sys.argv[2]; AFTER = sys.argv[3] if len(sys.argv) > 3 else '2026-11-18'
NY = 'America/New_York'
bars = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/bars/*.csv.gz'))], ignore_index=True)
bars['start'] = pd.to_datetime(bars.time, utc=True).dt.tz_convert(NY)
bars = bars.drop_duplicates(['ticker', 'start']).sort_values(['ticker', 'start'])
bars['end'] = bars.start + pd.Timedelta(minutes=15); bars['day'] = bars.start.dt.strftime('%Y-%m-%d')
bars['is_close_bar'] = (bars.start.dt.hour == 15) & (bars.start.dt.minute == 45)
BY = {k: g.reset_index(drop=True) for k, g in bars.groupby('ticker')}
tr = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/trades/*.csv'))], ignore_index=True)
sig = tr[(tr.kind == 'forward') & tr.variant.isin(['screener_top5', 'control_random'])].drop_duplicates(['date', 'ticker', 'side', 'decision_end', 'variant'])
sig = sig[sig.date.isin(sig[sig.variant == 'screener_top5'].date.unique()) & (sig.date > AFTER)]

def first_touch(win, entry, pct, up_is_right):
    """returns (right, wrong) as 1/0, or None if no touch in win"""
    for r in win.itertuples():
        up = r.High >= entry * (1 + pct / 100); dn = r.Low <= entry * (1 - pct / 100)
        if up or dn:
            if up and dn: return (0, 0)
            right = up if up_is_right else dn
            return (1, 0) if right else (0, 1)
    return None

out = []
for s in sig.itertuples():
    g = BY.get(s.ticker); res = dict(date=s.date, ticker=s.ticker, side=s.side, decision_end=s.decision_end, variant=s.variant)
    if g is None: out.append(res); continue
    de = pd.Timestamp(s.decision_end).tz_convert(NY)
    hit = g.index[g.end == de]
    if len(hit) == 0: out.append(res); continue
    i = hit[0]; entry = g.Close[i]; day = g.day[i]; call = s.side == 'CALL'
    after = g.iloc[i + 1:]
    same = after[after.day == day]
    w1 = same.iloc[:16]
    complete1 = len(w1) >= 16 or w1.is_close_bar.any() or bool(g.is_close_bar[i])
    t = first_touch(w1, entry, 1.5, call)
    if t is not None: res['a_p1_r'], res['a_p1_w'] = t
    elif complete1: res['a_p1_r'], res['a_p1_w'] = 0, 0
    later_days = sorted(d for d in after.day.unique() if d > day)
    if later_days:
        nd = later_days[0]; w2 = after[after.day <= nd]
        complete2 = w2[w2.day == nd].is_close_bar.any()
        t = first_touch(w2, entry, 2.0, call)
        if t is not None: res['a_p2_r'], res['a_p2_w'] = t
        elif complete2: res['a_p2_r'], res['a_p2_w'] = 0, 0
    out.append(res)
pd.DataFrame(out).to_csv(OUT, index=False)
print(len(out), 'signals scored independently')
