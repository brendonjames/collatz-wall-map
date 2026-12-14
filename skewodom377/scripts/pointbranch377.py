#!/usr/bin/env python3
"""Point branches of 334's closed half tube are half-integer riders: find the point branch in a cell and read off
how many skew digits its integer m shares with m* = T^{-1}(g*).
A point branch is born when xi_t = k (an odd integer, delta = 0): then xi_{t+1} = m + 1/2 with m = (3k - 1)/2,
and it survives exactly as long as the ceiling-chart string of m agrees with g* (delta_0 = 1/2 forces g*).
usage: pointbranch377.py k0 [extra]"""
import sys
from fractions import Fraction as F
sys.path.insert(0, __import__('os').path.dirname(__file__))
from odom377 import gstar, R32

def closed_life(xi, cap):
    """steps t >= 0 with frac((3/2)^t xi) <= 1/2 (floor rounding), counted until the first failure"""
    v = xi
    for t in range(cap):
        fr = v - (v.numerator // v.denominator)
        if fr > F(1, 2): return t
        v = v * F(3, 2)
    return cap

def open_life(xi, cap):
    v = xi
    for t in range(cap):
        fr = v - (v.numerator // v.denominator)
        if fr >= F(1, 2): return t
        v = v * F(3, 2)
    return cap

if __name__ == '__main__':
    gs, rs = gstar(400)
    k0 = int(sys.argv[1])
    print('cell k0 =', k0)
    # follow the exact closed survivor set of the cell; a point branch shows up as a degenerate segment
    lam = F(3, 2)
    segs = [(F(k0), F(k0) + F(1, 2), True, True)]
    births = {}
    best = None
    for tt in range(1, 400):
        sc = lam ** tt; new = []
        for (a, b, ai, bi) in segs:
            A, B = a * sc, b * sc
            for n in range(A.numerator // A.denominator, B.numerator // B.denominator + 1):
                lo, hi = F(n), F(n) + F(1, 2)
                L, Li = (A, ai) if A > lo else ((lo, True) if A < lo else (A, ai))
                H, Hi = (B, bi) if B < hi else ((hi, True) if B > hi else (B, bi))
                if L < H or (L == H and Li and Hi): new.append((L / sc, H / sc, Li, Hi))
        segs = new
        if not segs:
            break
        for (a, b, ai, bi) in segs:
            if a == b:
                births.setdefault(a, tt)
        alive_t = tt
    print('closed life of the cell (last step with survivors): %d' % alive_t)
    pts = [p for p in births]
    for xi in pts:
        L = closed_life(xi, 400)
        # birth step: first t where (3/2)^t xi is an odd integer
        v = xi; t = 0
        while not (v.denominator == 1 and v.numerator % 2 == 1): v *= F(3, 2); t += 1
        k = v.numerator
        if best is None or L > best[0]: best = (L, t, k, xi)
    L, t, k, xi = best
    m = (3 * k - 1) // 2
    dm = R32.enc(m, 300)
    agree = 0
    while agree < 300 and dm[agree] == gs[agree]: agree += 1
    print('longest point branch: born at t = %d from xi_t = k = %d (odd); closed life %d' % (t, k, L))
    print('m = (3k-1)/2 = %d ; ceiling-chart digits of m agree with g* for %d digits' % (m, agree))
    print('check: life = t + 1 + (agreement) + slack ->  %d = %d + 1 + %d + %d' % (L, t, agree, L - t - 1 - agree))
