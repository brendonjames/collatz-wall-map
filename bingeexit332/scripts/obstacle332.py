#!/usr/bin/env python3
"""Exact one-step identity (PROVED): from a node whose image is z_m = a (mod 2^d) the two children have digits
b_L = (t_L - a) mod 2^d, b_L' = (t_L' - a) mod 2^d (the multiplier p^m is 1 mod 2^d for p = 9, 5), so
   P_{m+1}(u) = sum_a  Pz_m(u; a) * phi(a),  phi(a) = u^{S2(b_L)} + u^{S2(b_L')},  and  avg_a phi(a) = G(u).
Hence  C_{m+1}/C_m = sum_a pi_m(a) phi(a) / G(u)  with  pi_m(a) = Pz_m(u; a) / P_m(u)  (the u-weighted residue law of the
image).  A bound P_m <= C G^m is exactly a bound on the drift  sum_m log(sum_a pi_m(a) phi(a)/G).  This prints pi_m and the
one-step factor at u = 1/2 and u = u_c."""
from collections import defaultdict
from mpmath import mp, mpf, nstr
mp.dps = 25
for name, fn, d, tg in (("B_{3,2}", "/tmp/b332/P_B32.txt", 3, (3, 7)), ("B_5", "/tmp/b332/P_B5.txt", 2, (3, 1))):
    PZ = defaultdict(lambda: defaultdict(int))
    for l in open(fn):
        w = l.split()
        if w[0] == 'PZ': PZ[int(w[1])][(int(w[2]), int(w[3]))] += int(w[4])
    B = 2 ** d; uc = mpf(2) ** (mpf(d - 1) / d) - 1
    for uname, u in (("1/2", mpf(1) / 2), ("u_c", uc)):
        G = (1 + u) ** d / mpf(2) ** (d - 1)
        phi = [u ** bin((tg[0] - a) % B).count('1') + u ** bin((tg[1] - a) % B).count('1') for a in range(B)]
        print(f"{name} at u = {uname}: phi(a) = " + ", ".join(nstr(x, 5) for x in phi) + f";  G = {nstr(G, 8)}")
        for m in (1, 2, 4, 8, 12, 16, 20, 23):
            tot = [mpf(0)] * B
            for (w, a), c in PZ[m].items(): tot[a] += c * u ** w
            S = sum(tot); pi = [t / S for t in tot]
            f = sum(p * x for p, x in zip(pi, phi)) / G
            print(f"   m={m:2d}  pi_m = [" + ", ".join("%.4f" % float(p) for p in pi) + f"]   one-step factor C_(m+1)/C_m = {nstr(f, 8)}")
