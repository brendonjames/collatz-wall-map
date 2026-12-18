"""Build 422 E1 controls and kill attribution for the pinned shadow-ray sieve (clock 3144960).
 (1) attribution: which lens kills each lifted tuple first (order: mod 1024, then 257, then the rest by size);
 (2) lethal control: with the 2-adic target set to 0 (a = 0, the padded 2^8 itself) the trivial tuple u_i = r_i, E = e
     MUST survive every odd lens (it is an exact integer solution);
 (3) window check: the 8 shadow moduli pairwise have gcd >= 6, so one residue per zero (min gcd printed)."""
import sys, itertools, collections
sys.dont_write_bytecode = True
from math import lcm, gcd
from sympy import primerange, n_order
M_RAY = 163966154111079463951335996286866622653415831762847135191645545483286770432000
CLK = 3144960
Ls = [72, 78, 84, 90, 96, 108, 120, 144]
print('min pairwise gcd of the shadow moduli:', min(gcd(a, b) for a in Ls for b in Ls if a < b), ' lcm =', lcm(*Ls))
lens = [p for p in primerange(5, 3 * 10 ** 6) if pow(3, CLK, p) == 1 and pow(2, M_RAY, p) == 1 and 393120 % n_order(3, p)]
FAM = {11: [((0, 1), 2)], 12: [((0, 1, 2), 3), ((-1, -1, -1), 1)], 13: [((0, 1, 2, 3), 4), ((-1, -1, -1, 1), 2), ((0, 0, 0, 0), 2)]}
def inner(E, uu, m): return (pow(3, E, m) - 1 - 2 * sum(pow(3, u, m) for u in uu)) % m
for Z, fams in FAM.items():
    for rs, e in fams:
        kill = collections.Counter(); triv_ok = None
        Es = [e + 786240 * j for j in range(CLK // 786240)]
        Us = [[(r % 393120) + 393120 * j for j in range(CLK // 393120)] for r in rs]
        for E in Es:
            for uu in itertools.product(*Us):
                if pow(3, 13, 1024) * inner(E, uu, 1024) % 1024 != 512: kill['1024'] += 1; continue
                for p in lens:
                    if inner(E, uu, p): kill[p] += 1; break
                else: kill['ALIVE'] += 1
        # lethal control: a = 0 (left side 0 everywhere), trivial tuple
        E0, u0 = e, tuple(r % 393120 for r in rs)
        triv_ok = inner(E0, u0, 1024) % 1024 == 0 and all(inner(E0, u0, p) == 0 for p in lens)
        print(f'|Z| = {Z} {rs} e = {e}: first killers {dict(kill.most_common(6))};  a = 0 control (trivial tuple survives all lenses): {triv_ok}')
