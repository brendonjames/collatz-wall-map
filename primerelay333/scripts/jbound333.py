#!/usr/bin/env python3
"""E2: a uniform bound on the middle exponent j in  2^i + 2^j + 2^k = 3^a + 3^b  (i in {1,2}, i < j < k, a < b), ALL a, b.
Mechanics (each line PROVED in build333.md):
  R := 2^i - 3^a.  Then 2^j + 2^k = 3^b - R, so j = v2(3^b - R).
  If R is not 1 or 3 mod 8, 3^b - R is not 0 mod 8 and j <= 2.  Otherwise R = 3^beta in Z_2 for a unique 2-adic beta, and
  3^b - R = 3^beta (3^(b - beta) - 1), so j = 2 + v2(b - beta) (j >= 3), i.e.  b = beta (mod 2^(j-2)).
  For a prime p with ord_p(3) = 2^t, t <= j - 2:  3^b = 3^(beta mod 2^t) (mod p), so
      rho_p := 3^a + 3^beta - 2^i (mod p)  must equal 2^j + 2^k (mod p):  rho_p - 2^j must lie in <2> mod p.
  rho_p depends on a only through a mod 2^T (T = max t used), and 2^j mod p on j mod ord_p(2).
So: if for every (i, a mod 2^T, j mod Lambda) some prime fails, then j <= T + 1 for EVERY solution, all a, b, k."""
import sys
from sympy import n_order
from math import gcd
PR = [(5, 2), (17, 4), (41, 3), (193, 4), (257, 8), (59393, 11), (65537, 16)]   # (p, t) with ord_p(3) = 2^t
T = max(t for _, t in PR); MOD = 1 << (T + 2)
Lam = 1
for p, t in PR:
    assert n_order(3, p) == 2 ** t
    o = n_order(2, p); Lam = Lam * o // gcd(Lam, o)
# 2-adic discrete log base 3 on {1, 3 mod 8} mod 2^(T+2): 3 has order 2^T there
log3 = {}; x = 1
for e in range(1 << T): log3[x] = e; x = x * 3 % MOD
H = {p: {pow(2, e, p) for e in range(n_order(2, p))} for p, _ in PR}
O2 = {p: n_order(2, p) for p, _ in PR}
def allowed(p, rh):
    o = O2[p]; return {j for j in range(o) if (rh - pow(2, j, p)) % p not in H[p]}
# precompute per prime: for each residue rho mod p, the set of BAD j mod ord_p(2) -> we need GOOD sets
GOOD = {p: {} for p, _ in PR}
def good(p, rh):
    g = GOOD[p].get(rh)
    if g is None:
        g = frozenset(j for j in range(O2[p]) if (rh - pow(2, j, p)) % p in H[p]); GOOD[p][rh] = g
    return g
order = sorted(PR, key=lambda pt: O2[pt[0]])
# joint test on (j, d = k - j): 2^j (1 + 2^d) = rho_p (mod p).  State: dict j-residue -> set of d-residues, both mod L.
def cell(i, a, prs, E=0):
    R = (2 ** i - pow(3, a, MOD) - E) % MOD
    beta = log3[R]
    st, L = {0: {0}}, 1
    for p, t in prs:
        rh = (pow(3, a % (2 ** t), p) + pow(3, beta % (2 ** t), p) + E - 2 ** i) % p
        o = O2[p]; N = L * o // gcd(L, o)
        pw = [pow(2, e, p) for e in range(o)]
        new = {}
        for j0, ds in st.items():
            for s1 in range(N // L):
                j = j0 + L * s1; pj = pw[j % o]
                nd = set()
                for d0 in ds:
                    for s2 in range(N // L):
                        d = d0 + L * s2
                        if pj * (1 + pw[d % o]) % p == rh: nd.add(d)
                if nd: new[j] = nd
        st, L = new, N
        if not st: return p, None, L
    return None, st, L
def sweep(E=0, only=None):
  surv = []; killer = {}; ncell = 0
  for i in (1, 2):
    for a in (range(1 << T) if only is None else [only[1] % (1 << T)]):
        if only is not None and i != only[0]: continue
        R = (2 ** i - pow(3, a, MOD) - E) % MOD
        if R % 8 not in (1, 3): continue
        ncell += 1
        # fast pre-test on j alone (necessary condition), then the joint (j, d) test on what is left
        cur, L = {0}, 1; dead = None
        for p, t in order:
            rh = (pow(3, a % (2 ** t), p) + pow(3, log3[R] % (2 ** t), p) + E - 2 ** i) % p
            o = O2[p]; N = L * o // gcd(L, o)
            g = {j for j in range(o) if (rh - pow(2, j, p)) % p in H[p]}
            cur = {r + L * s_ for r in cur for s_ in range(N // L) if (r + L * s_) % o in g}; L = N
            if not cur: dead = p; break
        if dead: killer[('j-only', dead)] = killer.get(('j-only', dead), 0) + 1; continue
        small = [pt for pt in order if O2[pt[0]] <= 32]          # the power-of-2-order primes 5, 17, 257, 65537
        kp, st, L = cell(i, a, small, E)
        if kp: killer[('joint', kp)] = killer.get(('joint', kp), 0) + 1; continue
        surv.append((i, a, L, len(st), sum(len(v) for v in st.values()), st))
  return surv, killer, ncell
if __name__ == '__main__':
  surv, killer, ncell = sweep()
  print(f"primes (p, ord_p(3) = 2^t, ord_p(2)): {[(p, 2 ** t, O2[p]) for p, t in PR]}")
  print(f"T = {T}: a runs mod 2^{T}; j runs mod Lambda = {Lam}; claim covers every solution with j >= T + 2 = {T + 2}")
  print(f"(i, a mod 2^T) cells with R = 1,3 mod 8: {ncell}; cells whose every j-class dies, by the prime that emptied them: {dict(sorted(killer.items()))}")
  print(f"surviving (i, a) cells: {len(surv)}")
  for s in surv[:60]: print("  survivor (i, a mod 2^T, modulus, #j classes, #(j,d) pairs)", s)
