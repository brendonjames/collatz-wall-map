"""Build 588: independent brute force for the half tube, cell by cell, in exact Fractions with explicit open/closed ends.
Positive cell [K, K+1), negative cell [-K-1, -K) (the mirror image of x in (K, K+1], the engine's mirrored cell).  Tube: frac(y) in [0, 1/2), i.e. y in some [n, n + 1/2).
T(cell) = the first t at which no point of the cell has stayed in the tube at every step 0..t.
usage: brute588.py pos|neg K0 K1  -> prints 'hist ...' and 'Tmax T at K' in the same layout as the C engine"""
import sys, math
from fractions import Fraction as F
def inter(iv):                     # iv = (lo, loc, hi, hic): intersect with the union of [n, n + 1/2)
    lo, loc, hi, hic = iv; out = []
    for n in range(math.floor(lo) - 1, math.floor(hi) + 1):
        a, ac, b, bc = F(n), True, n + F(1, 2), False
        if lo > a or (lo == a and not loc): a, ac = lo, loc
        if hi < b or (hi == b and not hic): b, bc = hi, hic
        if a < b or (a == b and ac and bc): out.append((a, ac, b, bc))
    return out
def T(cell):
    alive = inter(cell); t = 0
    while alive:
        t += 1; nxt = []
        for lo, loc, hi, hic in alive: nxt += inter((lo * F(3, 2), loc, hi * F(3, 2), hic))
        alive = nxt
    return t
if __name__ == '__main__':
    side, K0, K1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); h = {}; best = (-1, None)
    for K in range(K0, K1 + 1):
        cell = (F(K), True, F(K + 1), False) if side == 'pos' else (F(-K - 1), True, F(-K), False)
        t = T(cell); h[t] = h.get(t, 0) + 1
        if t > best[0]: best = (t, K)
    print('hist', ' '.join(str(h.get(i, 0)) for i in range(best[0] + 1))); print('Tmax', best[0], 'at', best[1])
