#!/usr/bin/env python3
"""E2: for each fixed bottom pair C = 2^i + 2^j (i in {1,2}, i < j <= 17, the range left by jbound333.py), bound
a = v3(C + 2^k) uniformly in k, then solve every (i, j, a) slice exactly with expsolve333 -> ALL solutions.
Mechanics (mirror of jbound333.py with 2 and 3 swapped):
  if 3 | C then C + 2^k is prime to 3 and a = 0.
  else -C is a 3-adic unit, so -C = 2^kappa for a unique kappa in Z_2 x Z_3 (2 generates the units of Z_3), and
  C + 2^k = 2^kappa (2^(k - kappa) - 1) has v3 = 1 + v3(k - kappa) when k = kappa mod 2, else 0.
  So a >= A  ==>  k = kappa (mod 2*3^(A-1)), and for every prime p with ord_p(2) | 2*3^(A-1):
      3^a (1 + 3^c) = C + 2^kappa =: sigma_p (mod p)       (c = b - a >= 1).
  The pairs (a mod ord_p(3), c mod ord_p(3)) are combined over the primes by CRT; an empty set means a < A."""
import sys
sys.path.insert(0, '/mnt/project-files/primerelay333/scripts')
from math import gcd
from sympy import n_order
from expsolve333 import expsolve
PR = [7, 19, 73, 163, 487, 2593, 262657, 87211]       # ord_p(2) | 2*3^5 = 486 for all of these
A = 6; MOD3 = 3 ** A; PER = 2 * 3 ** (A - 1)
O2 = {p: n_order(2, p) for p in PR}; O3 = {p: n_order(3, p) for p in PR}
for p in PR: assert PER % O2[p] == 0, p
log2 = {}
x = 1
for e in range(PER): log2[x] = e; x = x * 2 % MOD3
def pairs_alive(C):
    kap = log2[(-C) % MOD3]
    st, L = {0: {0}}, 1
    for p in sorted(PR, key=lambda q: O3[q]):
        sig = (C + pow(2, kap % O2[p], p)) % p; o = O3[p]; N = L * o // gcd(L, o)
        pw = [pow(3, e, p) for e in range(o)]
        new = {}
        for a0, cs in st.items():
            for s1 in range(N // L):
                a = a0 + L * s1; pa = pw[a % o]; nc = set()
                for c0 in cs:
                    for s2 in range(N // L):
                        c = c0 + L * s2
                        if pa * (1 + pw[c % o]) % p == sig: nc.add(c)
                if nc: new[a] = nc
        st, L = new, N
        if not st: return p
    return None
allsol = set(); rows = []
for i in (1, 2):
    for j in range(i + 1, 18):
        C = 2 ** i + 2 ** j
        if C % 3 == 0: abound, why = 0, '3 | C'
        else:
            kp = pairs_alive(C)
            if kp is None: print(f"  C = {C}: a-bound FAILED (pairs survive)"); abound, why = None, 'open'
            else: abound, why = A - 1, f'a >= {A} dies at p = {kp}'
        found = []
        if abound is not None:
            for a in range(abound + 1):
                s, cert = expsolve(1, C - 3 ** a, 1, 3)
                assert cert['closed'], (i, j, a, cert)
                for k, b in s:
                    if k > j and b > a and C + 2 ** k == 3 ** a + 3 ** b: found.append((i, j, k, a, b, C + 2 ** k))
        allsol.update(found)
        rows.append((i, j, C, why, found))
        print(f"  (i, j) = ({i}, {j:2d})  C = {C:6d}: {why:28s} slices a <= {abound}: solutions {found}")
print("ALL solutions of 2^i + 2^j + 2^k = 3^a + 3^b:", sorted(allsol))
