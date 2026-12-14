#!/usr/bin/env python3
"""words392.py -- the closed 3/2 half tube as a language of binary words (exact).
Class <-> word: a class k0 mod 2^n is the same as its carry word eps_0..eps_{n-1} (eps_t = parity of the formal integer part
k_t, k_{t+1} = (3 k_t + eps_t)/2; a bijection).  Along that word:
  * the open window is [0, b) with b in (0, 1/2]; start b = 1/2; letter 0: b -> min(3b/2, 1/2); letter 1: b -> (3b - 1)/2,
    alive iff b > 0.  (Its left edge is always 0.)
  * whenever the open window is alive and the letter is 1, a POINT is born: the left edge 0 lands on frac exactly 1/2 of
    the integer one below.  A point at frac f follows its own parity: it needs carry 1 if 3f > 1, else 0, and f -> (3f - e)/2
    (f is dyadic, never 1/3, so exactly one carry works).  Its integer part sits d below the class's formal one (d = 1 at
    birth, d -> (3d + eps - e)/2), so the class letter it needs is e XOR (d mod 2).  That is ONE universal infinite word U.
  * a class is alive in the closed tube iff its open window is alive or some point is alive.
Functions: greedy digits, the universal point word U, the exact automaton DP for S_open, S_closed."""
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as F

def greedy(n):
    """the forced word from b = 1/2 (letter 1 whenever b > 1/3) and d_j = [reset possible at step j] (= g_j)"""
    b = F(1, 2); g = []
    for _ in range(n):
        if b > F(1, 3): g.append(1); b = (3 * b - 1) / 2
        else: g.append(0); b = 3 * b / 2
    return g

def point_word(n):
    """U[1..n]: the class letters a point must see after its birth; also the point's own carries and d's"""
    f = F(1, 2); d = 1; U = []; own = []; ds = []
    for _ in range(n):
        e = 1 if 3 * f > 1 else 0
        eps = e ^ (d & 1)
        U.append(eps); own.append(e); ds.append(d)
        f = (3 * f - e) / 2; d = (3 * d + eps - e) // 2
        assert (3 * ds[-1] + eps - e) % 2 == 0 and 0 <= f <= F(1, 2)
    return U, own, ds

def step_open(b, x):
    if x == 0: return min(3 * b / 2, F(1, 2))
    nb = (3 * b - 1) / 2
    return nb if nb > 0 else None

def dp_counts(N, U=None):
    """exact S_open(n), S_closed(n), number of (class, point) pairs P(n), point-only classes, n = 0..N"""
    if U is None: U = point_word(N + 2)[0]
    st = {(F(1, 2), ()): 1}
    So = []; Sc = []; P = []; Ponly = []
    for n in range(N + 1):
        so = sum(c for (b, a), c in st.items() if b is not None)
        sc = sum(c for (b, a), c in st.items() if b is not None or a)
        So.append(so); Sc.append(sc); P.append(sum(c * len(a) for (b, a), c in st.items()))
        Ponly.append(sum(c for (b, a), c in st.items() if b is None and a))
        if n == N: break
        nst = {}
        for (b, ages), c in st.items():
            for x in (0, 1):
                nb = step_open(b, x) if b is not None else None
                na = [r + 1 for r in ages if U[r] == x]
                if b is not None and x == 1: na.append(0)   # birth: age 0 = born this step, next letter must be U[0]
                if nb is None and not na: continue
                key = (nb, tuple(sorted(na)))
                nst[key] = nst.get(key, 0) + c
        st = nst
    return So, Sc, P, Ponly, len(st)
