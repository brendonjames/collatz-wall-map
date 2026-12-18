#!/usr/bin/env python3
"""Build 465 copy of the 439 class-count engine (copied, not imported, so 439 stays untouched): exact class counts for the ratio-p/q tube of width w, open [0, w) or closed [0, w].
A class (residue class of k0 mod q^n) is the same as its letter word eps_0..eps_{n-1} (eps = (-p k) mod q, all q letters
occur among the q lifts because p is a unit mod q).  A real point k + delta follows delta -> (p delta - eps)/q and must keep
frac(delta) in the tube.  The live set of a word is a finite union of intervals and isolated points (delta keeps its
integer part: a piece at integer offset d is a point of a neighbouring cell riding this class's word).
S(n) = number of words of length n with a nonempty live set.  Exact Fractions only.
Memo: the future of a piece over r more steps depends on delta mod q^r only, so pieces are reduced mod q^r in the key.
usage (library): counts(p, q, w, closed, N) -> [S(0), ..., S(N)]"""
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as F
from functools import lru_cache
import math
sys.setrecursionlimit(100000)

def make(p, q, w, closed):
    w = F(w)
    def tube_cut(lo, hi, lc, hc):
        """intersect the interval <lo, hi> (lc/hc = endpoint included) with the union over d of [d, d + w) or [d, d + w]"""
        out = []
        for d in range(math.floor(lo) - 1, math.floor(hi) + 1):
            a, b = F(d), d + w
            ac, bc = True, closed
            # intersection
            if lo > a or (lo == a and not lc): L, Lc = lo, lc
            else: L, Lc = a, ac
            if lo == a: Lc = lc and ac
            if hi < b or (hi == b and not hc): H, Hc = hi, hc
            else: H, Hc = b, bc
            if hi == b: Hc = hc and bc
            if L < H or (L == H and Lc and Hc): out.append((L, H, Lc, Hc))
        return out
    def step(pieces, e):
        out = []
        for lo, hi, lc, hc in pieces:
            out += tube_cut((p * lo - e) / q, (p * hi - e) / q, lc, hc)
        return tuple(out)
    def reduce(pieces, r):
        M = q ** r; out = []
        for lo, hi, lc, hc in pieces:
            s = M * math.floor(lo / M); out.append((lo - s, hi - s, lc, hc))
        return tuple(sorted(out))
    @lru_cache(maxsize=None)
    def cnt(pieces, r):
        """number of alive words of each length 0..r from this live set: tuple"""
        res = [1] + [0] * r
        if r == 0: return tuple(res)
        for e in range(q):
            nx = step(pieces, e)
            if not nx: continue
            sub = cnt(reduce(nx, r - 1), r - 1)
            for i, v in enumerate(sub): res[i + 1] += v
        return tuple(res)
    return cnt, w

def counts(p, q, w, closed, N):
    cnt, w = make(p, q, w, closed)
    start = ((F(0), F(w), True, bool(closed)),)
    return list(cnt(start, N)), cnt.cache_info().currsize

if __name__ == '__main__':
    import time
    t = time.time(); so, a = counts(3, 2, F(1, 2), False, 30); sc, b = counts(3, 2, F(1, 2), True, 30)
    print(so[:12], sc[:12], so[30], sc[30], a, b, round(time.time() - t, 1))
