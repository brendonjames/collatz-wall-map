#!/usr/bin/env python3
"""Independent Python pure-cone tree (no shared code with the C engines) for B32 and B5.
Node = word W with least residue r (Kb bits) and exact state z = R^m(r).  Child by letter reads block b so that z + P^U b lands in
the letter's class; keep iff P^U >= 2^Kb (P = 3 for B32, 5 for B5).  Reports per weight: nodes, Emax, maxP, maxL, maxB.
usage: conebrute358.py B32|B5 KMAX"""
import sys
sys.setrecursionlimit(10000)
mac, KMAX = sys.argv[1], int(sys.argv[2])
if mac == 'B32':
    LET = [('H', 1, 0, 1, 0, 0), ('S', 2, 1, 3, 1, 1), ('L', 3, 3, 9, 5, 2), ('l', 3, 7, 9, 9, 2)]; P = 3
else:
    LET = [('H', 1, 0, 1, 0, 0), ('L', 2, 3, 5, 1, 1), ('l', 2, 1, 5, 3, 1)]; P = 5
cnt = [0] * (KMAX + 1); em = [0] * (KMAX + 1); mP = [-1] * (KMAX + 1); mL = [-1] * (KMAX + 1); mB = [-1] * (KMAX + 1)
def rec(z, U, Kb, w, m, nl, nb, inb):
    cnt[w] += 1; em[w] = max(em[w], m); mL[w] = max(mL[w], nl); mB[w] = max(mB[w], nb)
    if nl == m and nb == 1: mP[w] = max(mP[w], nl)
    PU = P ** U
    for name, k, e, mult, c, dU in LET:
        mod = 1 << k
        b = next(b for b in range(mod) if (z + PU * b) % mod == e)
        w2 = w + bin(b).count('1')
        if w2 > KMAX: continue
        U2, K2 = U + dU, Kb + k
        if P ** U2 < 2 ** K2: continue
        t = z + PU * b
        z2 = (mult * t + c) // mod
        lg = name != 'H' and name != 'S'
        rec(z2, U2, K2, w2, m + 1, nl + lg, nb + (1 if lg and not inb else 0), lg)
rec(0, 0, 0, 0, 0, 0, 0, False)
for w in range(KMAX + 1):
    print(f"W {w} nodes {cnt[w]} Emax_w {em[w]} P {mP[w]} L {mL[w]} B {mB[w]}")
