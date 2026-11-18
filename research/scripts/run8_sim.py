import numpy as np
SL = 2.5   # exit slippage (half of a 5% spread) on market exits; resting-limit targets fill exactly at the target only if the high clears target+2.5
class P:
    def __init__(self, z, atr):
        self.O, self.H, self.L, self.C, self.SC = z['O'], z['H'], z['L'], z['C'], z['SC']
        self.NXT, self.TIME, self.BD, self.MIN = z['NXT'], z['TIME'], z['BD'], z['MIN']
        self.valid = ~np.isnan(self.O); self.n = self.valid.sum(1); self.N, self.Lmax = self.O.shape
        self.e = self.O[:, 0]; self.atr = atr
        self.r = lambda px: (px / self.e - 1) * 100

def sim(p, be=None, retj=False, T=None, S=None, act=None, tr=None, pf=0.0, pT=None, be_after=None, tod=None, katr=None, matr=None, start=0, e=None):
    """Return per-trade % (strict fills, exit slippage included, entry cost NOT included).
    T: full target %; S: initial stop % (close-trigger, next-slot open fill); act/tr: trailing stop (activate at +act% on close, exit if close < peak*(1-tr));
    pf,pT: sell fraction pf at +pT% (limit), rest continues; be_after: after partial, stop moves to entry;
    tod=(bd, minute): exit at the first bar with BD>=bd and MIN>=minute (open); katr/matr: stock-based stop/target in ATR multiples;
    start: entry bar index (delayed entry), e: entry price vector override."""
    N = p.N; e = p.O[np.arange(N), start] if e is None else e
    rr = lambda px: (px / e - 1) * 100
    out = np.full(N, np.nan); rem = np.ones(N); acc = np.zeros(N); done = np.isnan(e).copy()
    exj = np.full(N, -1); be_on = np.zeros(N, bool)
    peak = e.copy(); trail_on = np.zeros(N, bool); part_done = np.zeros(N, bool)
    s0 = p.SC[np.arange(N), start]; sgn = p.sg
    last = p.n - 1
    for j in range(start, p.Lmax):
        a = ~done & p.valid[:, j]
        if not a.any() and j > last.max():
            break
        o, h, c = p.O[:, j], p.H[:, j], p.C[:, j]
        # time stop / time-of-day exit at this bar's open
        tx = a & p.TIME[:, j]
        if tod is not None:
            tx |= a & (p.BD[:, j] >= tod[0]) & (p.MIN[:, j] >= tod[1])
        if tx.any():
            acc[tx] += rem[tx] * (rr(o)[tx] - SL); exj[tx & (exj < 0)] = j; done |= tx; a &= ~tx
        # partial target
        if pT is not None:
            pm = a & ~part_done & (h >= e * (1 + (pT + SL) / 100))
            acc[pm] += pf * pT; rem[pm] -= pf; part_done |= pm
            if be_after:
                pass
        # full target
        if T is not None:
            tm = a & (h >= e * (1 + (T + SL) / 100))
            acc[tm] += rem[tm] * T; exj[tm & (exj < 0)] = j; done |= tm; a &= ~tm
        # stock ATR target (exit at next-slot open / close)
        cr = rr(c)
        stop_hit = np.zeros(N, bool)
        if matr is not None:
            mv = sgn * (p.SC[:, j] / s0 - 1) * 100
            stop_hit |= a & (mv >= matr * p.atr)
        if katr is not None:
            mv = sgn * (p.SC[:, j] / s0 - 1) * 100
            stop_hit |= a & (mv <= -katr * p.atr)
        # trailing
        if tr is not None:
            peak = np.where(a, np.fmax(peak, c), peak)
            trail_on |= a & (cr >= (act or 0)) if act is not None else a
            if pT is not None and act is None:
                trail_on = part_done.copy()
            stop_hit |= a & trail_on & (c <= peak * (1 - tr / 100))
        if be is not None:
            stop_hit |= a & be_on & (cr <= 0)
            be_on |= a & (cr >= be)
        if S is not None:
            lvl = np.where(part_done & bool(be_after), 0.0, -S)
            stop_hit |= a & ~trail_on & (cr <= lvl) if tr is not None else a & (cr <= lvl)
        elif be_after:
            stop_hit |= a & part_done & (cr <= 0)
        if stop_hit.any():
            nxt = p.NXT[:, j] & (j + 1 < p.Lmax)
            fill = np.where(nxt, p.O[:, min(j + 1, p.Lmax - 1)], c)
            fill = np.where(np.isnan(fill), c, fill)
            acc[stop_hit] += rem[stop_hit] * (rr(fill)[stop_hit] - SL); exj[stop_hit & (exj < 0)] = j; done |= stop_hit; a &= ~stop_hit
        # end of path -> exit at last close
        eop = a & (j == last)
        if eop.any():
            acc[eop] += rem[eop] * (cr[eop] - SL); exj[eop & (exj < 0)] = j; done |= eop
    acc[~done] = np.nan
    return (acc, exj) if retj else acc
