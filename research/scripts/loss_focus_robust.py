import sys
src = open('/home/claude/screener-tester/research/scripts/loss_focus.py').read().split('# ---------- 1) loss anatomy')[0]
sys.argv = ['x', sys.argv[1], sys.argv[1] + '/b5', sys.argv[1] + '/d5', sys.argv[1] + '/mtf/mtf_feat.pkl', sys.argv[1] + '/lf']
exec(src)
import numpy as np, pandas as pd
for con in ['ATM', 'd35', 'd27', 'd20']:
    R = np.where((CON == con) & (nval > 0))[0]
    for nm, kw in [('trail no stop', dict(S_=None)), ('trail S20', {}), ('trail stock1%', dict(stock=1.0, S_=40))]:
        acc, why = sim(R, trail=True, **kw); x = acc - 2.5; m = isS[R] & ~np.isnan(x); xx = x[m]; dd = dates[R][m]
        srt = np.sort(xx)[::-1]; top = srt[:max(1, len(srt) // 100)].sum() / len(xx)
        yr = pd.Series(xx).groupby(pd.Series(dd).str[:4].values).mean().round(1).to_dict()
        # median volume of entry bar and share of entries on bars with < 10 contracts
        print(con, nm, 'n', len(xx), 'mean', round(xx.mean(), 1), 'median', round(np.median(xx), 1), 'mean w/o top1%', round(np.sort(xx)[:-max(1, len(xx)//100)].mean(), 1),
              'top1% share of mean', round(top, 1), 'max', round(xx.max(), 0), 'years', yr, flush=True)
