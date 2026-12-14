#!/usr/bin/env python3
"""expsolve333: ALL solutions (k, v) >= (0, 0) of   A*2^k + C = B*q^v   (q odd prime, A odd, q not | B, integers A,B > 0, C any).
Exact, self-contained, every step a finite check.  Certificate shape:
  (i)   if k >= K0 and v >= V0:  2-adic pin  B q^v = C (mod 2^K0)       ->  v in a set of classes mod ord_{2^K0}(q)
                                  q-adic pin  A 2^k = -C (mod q^V0)      ->  k in a set of classes mod ord_{q^V0}(2)
        then arc-consistency over primes p with ord_p(2) | Lk and ord_p(q) | Lv: keep k only if A2^k+C (mod p) is hit by
        some allowed v, and vice versa.  An empty side = no solution with k >= K0 and v >= V0.
  (ii)  k < K0: each k gives one target B q^v = A 2^k + C, checked exactly.   v < V0: likewise.
Returns (solutions, certificate dict).  'open' certificate = the sieve did not close; then nothing is claimed."""
from math import gcd
from sympy import n_order, isprime, divisors
def lcm(a, b): return a * b // gcd(a, b)
def vq(n, q):
    c = 0
    while n % q == 0: n //= q; c += 1
    return c
_PC = {}
_ORD = {}
_DL = {}
def smooth_primes(L1, L2, q, bound=10**7, avoid=()):
    key = (L1, L2, q, bound)
    if key not in _PC: _PC[key] = _smooth_primes(L1, L2, q, bound)
    return [p for p in _PC[key] if p not in avoid]
def _smooth_primes(L1, L2, q, bound=10**7, avoid=()):
    """primes p != 2, q with ord_p(2) | L1 and ord_p(q) | L2 (found as divisors-of-(2^d - 1) is too big; scan p = 1 mod small)"""
    out = []
    # p must satisfy ord_p(2) | L1  =>  p | 2^L1 - 1; scan divisors d of L1 and primes p = 1 mod d (p <= bound) cheaply:
    for d in sorted(divisors(L1)):
        if d == 1: continue
        p = d + 1
        while p <= bound:
            if isprime(p) and p not in out and p != q and p not in avoid and pow(2, d, p) == 1 and n_order(2, p) == d and L2 % n_order(q, p) == 0:
                out.append(p)
            p += d
            if p > bound: break
    return sorted(set(out))
def is_pow(n, q):
    if n <= 0: return None
    v = 0
    while n % q == 0: n //= q; v += 1
    return v if n == 1 else None
def expsolve(A, C, B, q, K0=12, V0=None, extra2=None, extraq=None, bound=200000, KMAXSMALL=None, verbose=False):
    assert isprime(q) and q != 2, "q must be an odd prime (the pins need 2 and q to be units at each other)"
    assert A > 0 and B > 0 and A % 2 == 1 and B % q != 0 and A % q != 0
    if V0 is None: V0 = 8 if q == 3 else 5
    sols = set()
    # (ii) small k: B q^v = A 2^k + C
    for k in range(K0):
        t = A * 2 ** k + C
        if t > 0 and t % B == 0:
            v = is_pow(t // B, q)
            if v is not None: sols.add((k, v))
    # (ii) small v: A 2^k = B q^v - C
    for v in range(V0):
        t = B * q ** v - C
        if t > 0 and t % A == 0:
            k = is_pow(t // A, 2)
            if k is not None: sols.add((k, v))
    # (i) both large
    o2 = n_order(q, 2 ** K0) if K0 >= 3 else 1          # = 2^(K0-2) for q = 1 mod 4 or 3 mod 4 (q != +-1 mod 8 cases differ)
    oq = n_order(2, q ** V0)                              # = (q-1) q^(V0-1) when 2 is a primitive root mod q^2
    if extra2 is None: extra2 = 2 ** 6 if q == 3 else 2 ** 6 * 5 ** 2
    if extraq is None: extraq = 3 ** 4 if q == 3 else 5 ** 3
    Lv = lcm(o2, extraq); Lk = lcm(oq, extra2)
    M2 = 2 ** K0; Mq = q ** V0
    V = [v for v in range(Lv) if (B * pow(q, v, M2) - C) % M2 == 0]
    key = (q, V0)
    if key not in _DL:
        tab = {}; x = 1
        for e in range(oq): tab[x] = e; x = x * 2 % Mq
        _DL[key] = tab
    tgt = (-C * pow(A, -1, Mq)) % Mq
    k0 = _DL[key].get(tgt)
    K = [] if k0 is None else [k0 + oq * s_ for s_ in range(Lk // oq)]
    cert = {'K0': K0, 'V0': V0, 'Lk': Lk, 'Lv': Lv, 'k_classes_start': len(K), 'v_classes_start': len(V), 'primes_used': []}
    if K and V:
        P = [p for p in smooth_primes(Lk, Lv, q, bound) if (A * B) % p != 0]
        cert['primes_available'] = len(P)
        changed = True; rounds = 0
        while changed and K and V and rounds < 20:
            changed = False; rounds += 1
            for p in P:
                if p not in _ORD: _ORD[p] = (n_order(2, p), n_order(q, p))
                e2, eq = _ORD[p]
                imgV = {B * pow(q, v % eq, p) % p for v in V}
                K2 = [k for k in K if (A * pow(2, k % e2, p) + C) % p in imgV]
                imgK = {(A * pow(2, k % e2, p) + C) % p for k in K2}
                V2 = [v for v in V if B * pow(q, v % eq, p) % p in imgK]
                if len(K2) < len(K) or len(V2) < len(V):
                    cert['primes_used'].append((p, e2, eq, len(K2), len(V2))); changed = True
                K, V = K2, V2
                if not K or not V: break
    cert['closed'] = (not K) or (not V)
    cert['k_left'] = len(K); cert['v_left'] = len(V)
    return sorted(sols), cert
if __name__ == '__main__':
    import sys
    for (A, C, B, q) in [(1, 17, 1, 3), (1, 11, 1, 3), (1, -1, 1, 3), (1, 1, 1, 3), (1, 1, 1, 5), (1, -1, 1, 5)]:
        s, c = expsolve(A, C, B, q)
        print(f"[primes available {c.get('primes_available')}] {A}*2^k + {C} = {B}*{q}^v : solutions {s}; closed {c['closed']}; start classes k {c['k_classes_start']} v {c['v_classes_start']}; primes used {[p for p, *_ in c['primes_used']]}")
