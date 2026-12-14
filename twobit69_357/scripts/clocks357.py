#!/usr/bin/env python3
"""clocks357.py -- primes p < PLIM whose 2-clock ord_p(2) and 3-clock ord_p(3) are both of the form 2^a 3^b with
b <= 5 and a <= AMAX.  These are the only primes a residue sieve on exponents mod 2^a 3^b can use exactly."""
import sys
import numpy as np
def primes_upto(n):
    s = np.ones(n // 2, dtype=bool); s[0] = False
    for k in range(3, int(n ** 0.5) + 1, 2):
        if s[k // 2]: s[k * k // 2::k] = False
    return (2 * np.nonzero(s)[0] + 1).tolist()
def smooth_order(a, p, AMAX):
    B = 2 ** AMAX * 243
    if pow(a, B, p) != 1: return None
    o = B
    for q in (2, 3):
        while o % q == 0 and pow(a, o // q, p) == 1: o //= q
    return o
def table(PLIM=2 * 10 ** 6, AMAX=20):
    out = []
    for p in primes_upto(PLIM):
        if p < 5: continue
        o2 = smooth_order(2, p, AMAX)
        if o2 is None: continue
        o3 = smooth_order(3, p, AMAX)
        if o3 is None: continue
        out.append((p, o2, o3))
    return out
if __name__ == '__main__':
    T = table(int(sys.argv[1]) if len(sys.argv) > 1 else 2 * 10 ** 6)
    for p, o2, o3 in T: print(p, o2, o3)
