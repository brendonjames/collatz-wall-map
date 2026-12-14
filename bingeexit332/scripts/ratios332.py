#!/usr/bin/env python3
"""E1.1: N(K) (= nodes of T_<=K, root included) from Build 319's raw files vs the coin-model pole lambda = 1/u_c.
Coin-model count: sum_K N_coin(K) u^K = 1 / ((1-u)(1-G(u))), G = (1+u)^d / 2^(d-1) (root + all words, weight <= K).
Poles of 1/(1-G): (1+u)^d = 2^(d-1)  ->  1 + u = 2^((d-1)/d) * w, w^d = 1.  The complex pair decays relative to u_c as
(u_c/|u_w|)^K, which decides whether it can explain any wobble in N(K)/N(K-1)."""
import re, glob
from mpmath import mp, mpf, mpc, exp, pi, nstr, log
mp.dps = 30
def load(pat, rx):
    N = {}
    for fn in glob.glob(pat):
        k = int(re.search(rx, fn).group(1))
        l = open(fn).readline().split(); N[k] = int(l[3])
    return dict(sorted(N.items()))
for name, d, pat, rx in (("B_{3,2}", 3, "/mnt/project-files/pingpongtree319/raw/tree_K*.txt", r"tree_K(\d+)"),
                         ("B_5", 2, "/mnt/project-files/pingpongtree319/raw/B5_K*.txt", r"B5_K(\d+)")):
    N = load(pat, rx); Ks = sorted(N)
    uc = mpf(2) ** (mpf(d - 1) / d) - 1; lam = 1 / uc
    # coin model series
    from fractions import Fraction as Fr
    KM = max(Ks); G = [Fr(0)] * (KM + 1)
    from math import comb
    for k in range(d + 1):
        if k <= KM: G[k] = Fr(comb(d, k), 2 ** (d - 1))
    # 1/(1-G) series; G has constant term G[0] = 1/2^(d-1) (a zero-cost child), so divide by 1 - G[0]
    inv = [Fr(0)] * (KM + 1); inv[0] = 1 / (1 - G[0])
    for n in range(1, KM + 1): inv[n] = sum(G[k] * inv[n - k] for k in range(1, min(d, n) + 1)) / (1 - G[0])
    Nc = [sum(inv[:n + 1]) for n in range(KM + 1)]
    # residue constant of the coin model: N_coin(K) ~ Cc lambda^K, Cc = 1/((1-u_c) u_c G'(u_c))
    Gp = d * (1 + uc) ** (d - 1) / mpf(2) ** (d - 1); Cc = 1 / ((1 - uc) * uc * Gp)
    print(f"   coin-model constant N_coin(K) u_c^K -> {nstr(Cc, 10)}")
    print(f"{name}: lambda = {nstr(lam, 12)}")
    print("   K        N(K)        N(K)/N(K-1)   minus lambda    dN ratio      N(K) u_c^K     N_coin(K)/N(K)")
    prev = None; prevd = None
    for K in Ks:
        r = N[K] / N[K - 1] if K - 1 in N else None
        dN = N[K] - N[K - 1] if K - 1 in N else None
        dr = dN / prevd if (dN is not None and prevd) else None
        print("  %3d %14d   %s   %s   %s   %s   %s" % (K, N[K], ("%.9f" % r) if r else "     -     ", ("%+.2e" % (r - float(lam))) if r else "    -    ",
              ("%.7f" % dr) if dr else "    -    ", nstr(N[K] * uc ** K, 10), "%.6f" % (float(Nc[K]) / N[K])))
        prevd = dN
    # complex poles
    for j in range(1, d):
        w = exp(2j * pi * j / d); uw = mpf(2) ** (mpf(d - 1) / d) * w - 1
        pass
    # period-3 test on the residual rho_K = N(K) u_c^K / mean - 1 over K >= 20
    import statistics
    tail = [K for K in Ks if K >= 20]
    vals = {K: float(N[K] * uc ** K) for K in tail}; mu = statistics.mean(vals.values())
    res = {K: vals[K] / mu - 1 for K in tail}
    for q in (2, 3, 4):
        cls = [statistics.mean([res[K] for K in tail if K % q == c]) for c in range(q)]
        print(f"   residual mean by K mod {q}: " + ", ".join("%+.2e" % x for x in cls) + f"   (spread of the residual itself: {statistics.pstdev(res.values()):.2e})")
    for j in range(1, d):
        w = exp(2j * pi * j / d); uw = mpf(2) ** (mpf(d - 1) / d) * w - 1
        print(f"   complex pole u = {nstr(uw, 10)}, |u| = {nstr(abs(uw), 10)}: relative decay per K = u_c/|u| = {nstr(uc / abs(uw), 8)}, "
              f"size at K = {Ks[-1]}: {nstr((uc / abs(uw)) ** Ks[-1], 4)}")
