#!/usr/bin/env python3
"""Build 439 E2: the half tube [0, 1/2) vs [0, 1/2] for other ratios p/q (map delta -> (p delta - eps)/q, eps in 0..q-1).
Births: the bottom 0 maps to -eps/q, whose fraction is 1 - eps/q; it equals the closed endpoint 1/2 iff q is even and
eps = q/2.  For odd q the bottom never lands on 1/2, and (by the 1/3-type top resonance check below) closed = open.
usage: e2_439.py"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/widthphase439/scripts')
from tube439 import counts
from fractions import Fraction as F
print("== E2 ratios p/q, tube width 1/2, exact class (word) counts")
print(" p/q | N | S_open(N) | S_closed(N) | ratio n = 1..N | increments of the ratio (last 4) | open growth")
for (p, q), N in [((3, 2), 24), ((5, 4), 16), ((5, 3), 16), ((7, 4), 12), ((9, 8), 9)]:
    so, _ = counts(p, q, F(1, 2), False, N); sc, _ = counts(p, q, F(1, 2), True, N)
    r = [sc[n] / so[n] for n in range(N + 1)]
    inc = [r[n] - r[n - 1] for n in range(N - 3, N + 1)]
    print(f" {p}/{q} | {N} | {so[N]} | {sc[N]} | {' '.join(f'{x:.4f}' for x in r[1:])} | {' '.join(f'{x:+.4f}' for x in inc)} | {(so[N] / so[N - 3]) ** (1 / 3):.4f}", flush=True)
