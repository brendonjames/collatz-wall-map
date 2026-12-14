#!/usr/bin/env python3
"""E2.1 hand theorems on rational points, checked exactly (Fractions / integers).
 H1 integers N >= 1, half-open: T(N) = v2(N) + 1 exactly (N <= NMAX).
 H2 integers, closed: N hits frac = 1/2 at t = v2(N) + 1, then survives only if the half-integer's floor is odd; census of T_closed(N).
 H3 P/3^b (3 does not divide P) with v2(P) >= b - 1: dies (half-open) at t <= v2(P) + 1; checked for b <= 8, P <= 3000.
 H4 the exact-half lemma: frac((3/2)^t P/Q) = 1/2 for some t >= 0  <=>  Q = 3^b (a = 0, Q0 = 1) and v2(P) >= b - 1 [t = v2(P) + 1]
    or Q = 2 (t = 0).  Checked on every coprime P/Q with Q <= 300, P < 30 Q, t <= 60.
 C2 critical tube [0,1/3] u [2/3,1): integers and the H3 family hit 1/2 exactly, which is inside the gap (1/3, 2/3)."""
import sys
from fractions import Fraction as F
from math import gcd
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 6
out = []
def P_(s): print(s); out.append(s)
def v2(n):
    c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c
def T(num, den, tube, tmax=400):
    t = 0
    while t < tmax:
        r = num % den
        if tube == 0 and 2 * r >= den: return t
        if tube == 1 and 2 * r > den: return t
        if tube == 2 and 3 * r > den and 3 * r < 2 * den: return t
        num *= 3; den *= 2; t += 1
    return None
bad = sum(1 for N in range(1, NMAX + 1) if T(N, 1, 0) != v2(N) + 1)
P_(f"H1 integers 1..{NMAX}, half-open: T(N) = v2(N) + 1 fails for {bad} N")
from collections import Counter
hc = Counter(); best = (0, 0)
for N in range(1, NMAX + 1):
    tc = T(N, 1, 1); hc[tc - v2(N)] += 1
    if tc > best[0]: best = (tc, N)
P_(f"H2 integers 1..{NMAX}, closed: distribution of T_closed(N) - v2(N): {sorted(hc.items())[:12]} ...; max T_closed = {best[0]} at N = {best[1]} (v2 = {v2(best[1])})")
P_(f"   N = 1 closed: T = {T(1, 1, 1)} (1 -> 3/2 -> 9/4 -> 27/8 -> 81/16 -> 243/32: 19/32 > 1/2)")
bad = 0; cnt = 0
for b in range(1, 9):
    for Pn in range(1, 3001):
        if Pn % 3 == 0 or v2(Pn) < b - 1: continue
        cnt += 1
        if T(Pn, 3 ** b, 0) > v2(Pn) + 1: bad += 1
P_(f"H3 P/3^b, b <= 8, P <= 3000, v2(P) >= b - 1: {cnt} rationals, T > v2(P) + 1 for {bad}")
bad = 0; cnt = 0; hits = 0
for Q in range(1, 301):
    for Pn in range(1, 30 * Q):
        if gcd(Pn, Q) != 1: continue
        cnt += 1
        num, den = Pn, Q; hit = None
        for t in range(61):
            if 2 * (num % den) == den: hit = t; break
            num *= 3; den *= 2
        a = v2(Q); q3 = Q >> a; b = 0
        while q3 % 3 == 0: q3 //= 3; b += 1
        pred = (Q == 2) or (a == 0 and q3 == 1 and v2(Pn) >= b - 1)
        predt = 0 if Q == 2 else (v2(Pn) + 1 if pred else None)
        if (hit is not None) != pred or (pred and hit != predt): bad += 1
        hits += hit is not None
P_(f"H4 exact-half lemma on {cnt} coprime P/Q (Q <= 300, P/Q < 30), t <= 60: {hits} hit 1/2; prediction fails for {bad}")
c2 = [T(N, 1, 2) for N in range(1, 10001)]
P_(f"C2 critical tube, integers 1..10000: max T = {max(c2)}; T = v2(N) + 1 for all: {all(c2[N-1] == v2(N) + 1 for N in range(1, 10001))}")
if len(sys.argv) > 2: open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
