"""PAIRED RETIREMENT rule for the live-paper rule sets (owner OK 2026-12-22: 'yes' to faster retiring; registered in LEDGER 'Registration 2026-12-22 (b)').
A rule set X that changes ONE parameter of P0 is compared with its sibling that keeps P0's parameter under the same timing / day-filter suffix:
  P<k><suffix>   vs P0<suffix>    (k = 1..5, 7..11; P6 = different entries, skipped)
  P12a/b/c       vs P2f           (their own registration: P2f twins with a VWAP buffer)
  STP<k><suffix> vs STP0<suffix>
X is retired (no NEW entries; open positions still managed) when, on the days both have filled trades (>= MIN_DAYS), X's daily mean ret_pct is below the sibling's
on >= SHARE of the days AND a one-sided sign-flip test of the daily differences gives p < ALPHA. P0 sets, controls and ST_* sets are never retired by this rule.
Sticky: once retired, a set stays retired. Used by colab_paper_trader.py at start-up (paired_retired(trades_csv, tokens)); also runnable alone:
Usage: python -I paired_retire.py <trades.csv> [X:Y ...]   (prints the comparison table; extra X:Y pairs are reported too, e.g. P0f9:P0f -- report only, never retire)"""
import re, sys, itertools, numpy as np, pandas as pd

MIN_DAYS, SHARE, ALPHA = 10, 0.70, 0.01


def partner(tok, tokens):
    m = re.match(r'^(STP|P)(\d+)([a-z0-9]*)$', tok)
    if m:
        pre, k, suf = m.groups()
        if k == '12' and pre == 'P' and suf in ('a', 'b', 'c'): return 'P2f' if 'P2f' in tokens else None
        if k in ('0', '6', '12'): return None
        cand = f'{pre}0{suf}'
        return cand if cand in tokens else None
    return None


def signflip_p(d):
    d = np.asarray(d, float); n = len(d); obs = d.mean()
    if n <= 16:
        sums = [np.mean(d * np.array(s)) for s in itertools.product((1, -1), repeat=n)]
    else:
        rng = np.random.default_rng(0); sums = (d * rng.choice((1, -1), size=(20000, n))).mean(1)
    return float((np.array(sums) <= obs + 1e-12).mean())          # one-sided: X worse than the sibling


def compare(trades, tokens):
    t = trades[trades.ret_pct.notna()].copy()
    t['rs'] = t.variant.astype(str).str.split(' ').str[0]
    dm = t.groupby(['rs', 'day']).ret_pct.mean()
    rows = []
    for x in sorted(tokens):
        y = partner(x, tokens)
        if y is None or x not in dm.index.get_level_values(0) or y not in dm.index.get_level_values(0): continue
        a, b = dm.loc[x], dm.loc[y]; c = a.index.intersection(b.index)
        if len(c) < 2: continue
        diff = (a.loc[c] - b.loc[c]).values
        p = signflip_p(diff); share = float((diff < 0).mean())
        rows.append(dict(set=x, sibling=y, days=len(c), mean_x=float(a.loc[c].mean()), mean_sibling=float(b.loc[c].mean()), mean_diff=float(diff.mean()),
                         share_worse=share, p=p, retire=bool(len(c) >= MIN_DAYS and share >= SHARE and p < ALPHA)))
    return pd.DataFrame(rows)


def paired_retired(trades_csv, tokens):
    try:
        R = compare(pd.read_csv(trades_csv), set(tokens))
        return R, sorted(R[R.retire].set) if len(R) else []
    except Exception as ex:
        print('paired retirement check failed (nothing retired by it):', type(ex).__name__, str(ex)[:120], flush=True)
        return pd.DataFrame(), []


if __name__ == '__main__':
    T = pd.read_csv(sys.argv[1]); toks = set(T.variant.astype(str).str.split(' ').str[0])
    R = compare(T, toks)
    extra = [a.split(':') for a in sys.argv[2:] if ':' in a]
    if extra:
        t = T[T.ret_pct.notna()].assign(rs=T.variant.astype(str).str.split(' ').str[0]); dm = t.groupby(['rs', 'day']).ret_pct.mean(); have = set(dm.index.get_level_values(0))
        for x, y in extra:
            if x not in have or y not in have: print(f'pair {x} vs {y}: no common trades yet'); continue
            c = dm.loc[x].index.intersection(dm.loc[y].index); d = (dm.loc[x].loc[c] - dm.loc[y].loc[c]).values
            nx = int((t.rs == x).sum())
            print(f'pair {x} vs {y}: {len(c)} common days, {nx} {x} trades, mean {dm.loc[x].loc[c].mean():+.2f} vs {dm.loc[y].loc[c].mean():+.2f} %, daily diff {d.mean():+.2f} pt, '
                  f'{x} better on {(d > 0).mean() * 100:.0f} % of days' + (f', one-sided p (better) {1 - signflip_p(d) if len(c) > 1 else float("nan"):.3f}' if len(c) > 1 else ''))
    pd.set_option('display.width', 200)
    print(R.sort_values('p').round(3).to_string(index=False) if len(R) else 'no pairs')
    print('would retire:', sorted(R[R.retire].set) if len(R) else [])
