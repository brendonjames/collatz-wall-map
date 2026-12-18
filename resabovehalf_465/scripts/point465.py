#!/usr/bin/env python3
"""Build 465 point sub-automaton: how many letter words keep ONE exact point alive in the closed tube.
A point delta (an exact rational, integer part kept) moves by delta -> (p delta - e)/q, e = 0..q-1, and must keep
frac(delta) in [0, w].  Its future over r steps depends on delta mod q^r, so that is the memo key."""
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as F
from functools import lru_cache

def point_counts(p, q, w, delta, M):
    w = F(w)
    @lru_cache(maxsize=None)
    def c(x, r):
        res = [1] + [0] * r
        if r == 0: return tuple(res)
        Mq = q ** (r - 1)
        for e in range(q):
            y = (p * x - e) / q
            fl = y.numerator // y.denominator
            if y - fl <= w:
                y = y - Mq * (fl // Mq)
                for i, v in enumerate(c(y, r - 1)): res[i + 1] += v
        return tuple(res)
    return list(c(F(delta), M))
