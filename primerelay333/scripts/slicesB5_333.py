#!/usr/bin/env python3
"""Fixed-gap slices of the base-5 two-bit problem, each closed for ALL exponents by expsolve333 (2-adic + 5-adic pins + primes).
  w = 5:        1 + 2^j       = 5^a1 * G,  G = 1 + 5^g1 + 5^g2 + 5^g3 + 5^g4   (0 < g1 < ... < g4 <= D)
  w = 4, i = 2: 2^2 + 2^j     = 5^a1 * G,  G = 1 + 5^g1 + 5^g2 + 5^g3
  w = 4, i >= 3:2^i + 2^j     = 5^a1 * G   (i in [I0, I1])
Each slice has two unknowns (j, a1); 'closed' means every solution is in the printed list.
usage: slicesB5_333.py w5 D | w4i2 D | w4irange D I0 I1"""
import sys
from itertools import combinations
sys.path.insert(0, '/mnt/project-files/primerelay333/scripts')
from expsolve333 import expsolve
mode, D = sys.argv[1], int(sys.argv[2])
def run(C, nfree):
    n = 0; opened = []; sols = []
    for gs in combinations(range(1, D + 1), nfree):
        G = 1 + sum(5 ** g for g in gs)
        s, cert = expsolve(1, C, G, 5)
        n += 1
        if not cert['closed']: opened.append(gs)
        for j, a1 in s: sols.append((j, a1, gs, C + 2 ** j))
    return n, opened, sols
if mode == 'w5':
    n, op, s = run(1, 4); print(f"w=5 (i=0): {n} gap vectors with g4 <= {D}; not closed: {op}; solutions (j, a1, gaps, value): {s}")
elif mode == 'w4i2':
    n, op, s = run(4, 3); print(f"w=4, i=2: {n} gap vectors with g3 <= {D}; not closed: {op}; solutions: {s}")
else:
    I0, I1 = int(sys.argv[3]), int(sys.argv[4]); tot = 0; allop = []; alls = []
    for i in range(I0, I1 + 1):
        n, op, s = run(2 ** i, 3); tot += n; allop += [(i, g) for g in op]; alls += [(i,) + x for x in s]
    print(f"w=4, i in [{I0},{I1}]: {tot} slices (g3 <= {D}); not closed: {allop}; solutions (i, j, a1, gaps, value): {alls}")
