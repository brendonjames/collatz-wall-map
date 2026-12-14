#!/usr/bin/env python3
"""Phantom = frozen zero.  For every admissible primitive periodic word W (L <= 15, half-open tail test < 3/2):
k(W) = -c_W/(3^L - 2^L) (2-adic fixed point), delta(W) = (1/2) sum_s eps_s (2/3)^(s+1) over W^inf (the real offset whose greedy
3/2 digits are W^inf).  Check k(W) + delta(W) = 0 exactly, i.e. every phantom sits at the real point xi = 0."""
from fractions import Fraction as F
from itertools import product
def admissible(w, closed=False):
    L = len(w)
    for s in range(L):
        # exact infinite tail: sum over W^inf from shift s
        tot = sum(int(w[(s + u) % L]) * F(2, 3) ** u for u in range(L)) / (1 - F(2, 3) ** L)
        if (tot > F(3, 2)) if closed else (tot >= F(3, 2)): return False
    return True
def primitive(w):
    L = len(w); return all(w != w[d:] + w[:d] for d in range(1, L) if L % d == 0)
n = 0; bad = 0
for L in range(1, 16):
    for bits in product('01', repeat=L):
        w = ''.join(bits)
        if not primitive(w) or not admissible(w): continue
        c = sum(int(w[s]) * 3 ** (L - 1 - s) * 2 ** s for s in range(L))
        k = F(-c, 3 ** L - 2 ** L)
        d = F(1, 2) * sum(int(w[s]) * F(2, 3) ** (s + 1) for s in range(L)) / (1 - F(2, 3) ** L)
        n += 1; bad += (k + d != 0)
print(f"admissible primitive periodic words L <= 15: {n}; k(W) + delta(W) == 0 exactly for all: {bad == 0}")
