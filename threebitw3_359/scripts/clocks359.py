#!/usr/bin/env python3
"""Primes p < PMAX in which 3 has order dividing 2^16 (so 3^x mod p depends only on x mod 2^16), with ord_p(3), ord_p(2).
Orders computed from scratch (smallest divisor d of p-1 with g^d = 1)."""
import sys
import numpy as np
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20_000_000
s = np.ones(PMAX, bool); s[:2] = False
for i in range(2, int(PMAX ** .5) + 1):
    if s[i]: s[i * i::i] = False
def order(g, p):
    n = p - 1; o = n
    f = []; m = n; d = 2
    while d * d <= m:
        if m % d == 0:
            f.append(d)
            while m % d == 0: m //= d
        d += 1
    if m > 1: f.append(m)
    for q in f:
        while o % q == 0 and pow(g, o // q, p) == 1: o //= q
    return o
out = []
for p in np.nonzero(s)[0]:
    p = int(p)
    if p < 5: continue
    if pow(3, 65536, p) == 1:
        o3 = order(3, p); o2 = order(2, p); out.append((p, o3, o2))
        print(f"p {p} ord3 {o3} ord2 {o2}  ord2^2/p {o2*o2/p:.4f}")
