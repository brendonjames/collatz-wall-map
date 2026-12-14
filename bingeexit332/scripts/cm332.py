#!/usr/bin/env python3
"""E1.2: C_m(u) = P_m(u) / G(u)^m from the exact polynomials (polym332 output), m = 1..24, both machines; exact rationals
where u is rational, high-precision floats at the irrational saddles.  Also the letter-state view at m <= 20:
coin model says P_m(u, v) = 2 g (g (1 + v))^(m-1), so D_m(u, v) = P_m(u, v) / [2 g (g(1+v))^(m-1)]."""
import sys
from collections import defaultdict
from fractions import Fraction as F
from mpmath import mp, mpf, nstr
mp.dps = 30
def load(fn):
    P = defaultdict(dict); PV = defaultdict(dict)
    for l in open(fn):
        w = l.split()
        if w[0] == 'P': P[int(w[1])][int(w[2])] = int(w[3])
        else: PV[int(w[1])][(int(w[2]), int(w[3]))] = int(w[4])
    return P, PV
for name, fn, d, ustar, uh in (("B_{3,2}", "/tmp/b332/P_B32.txt", 3, mpf('0.21058389003892622'), mpf('0.25683628927737103033')),
                              ("B_5", "/tmp/b332/P_B5.txt", 2, mpf('0.123630684649383498'), mpf('0.14316965842070297512'))):
    P, PV = load(fn)
    uc = mpf(2) ** (mpf(d - 1) / d) - 1
    G = lambda u: (1 + u) ** d / mpf(2) ** (d - 1)
    us = [("u_step*", ustar), ("1/4", mpf(1) / 4), ("1/2", mpf(1) / 2), ("u_c", uc), ("3/4", mpf(3) / 4)]
    print(f"{name}: C_m(u) = P_m(u)/G(u)^m;  G(1/2) = {nstr(G(mpf(1)/2), 10)}")
    print("   m  smin  " + "  ".join("%12s" % a for a, _ in us))
    for m in range(1, 25):
        row = []
        for a, u in us:
            Pm = sum(c * u ** w for w, c in P[m].items()); row.append(Pm / G(u) ** m)
        print("  %2d  %3d  " % (m, min(P[m])) + "  ".join("%12s" % nstr(x, 6) for x in row))
    # handoff / letter-state check at the handoff saddle u_h and v in {0, 1/2, 1, 2}
    g = lambda u: ((1 + u) / 2) ** d
    print("   letter-state ratio D_m(u_h, v) = P_m(u_h, v) / [2 g (g (1+v))^(m-1)]")
    for m in (4, 8, 12, 16, 20):
        row = []
        for v in (mpf(0), mpf(1) / 2, mpf(1), mpf(2)):
            Pm = sum(c * uh ** w * v ** h for (w, h), c in PV[m].items()); row.append(Pm / (2 * g(uh) * (g(uh) * (1 + v)) ** (m - 1)))
        print("  %2d  " % m + "  ".join("v=%s: %s" % (nstr(v, 2), nstr(x, 6)) for v, x in zip((0, 0.5, 1, 2), row)))
    # exact u = 1/2 value at m = 24 (rational)
    Z = sum(F(c, 2 ** w) for w, c in P[24].items()); print("   exact P_24(1/2) =", Z.numerator, "/", Z.denominator, "=", float(Z), "; / G(1/2)^24 =", float(Z / F((3) ** d, 2 ** (2 * d - 1)) ** 24) if d == 3 else float(Z / F(9, 8) ** 24))
