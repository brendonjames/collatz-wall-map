"""Build 405 P0.1: complete prime factorizations of 3^L - 1 for every L used, certified (every factor passes a strong
probable-prime test AND a deterministic proof via sympy.isprime for < 2^64 or a recursive p-1 certificate for larger ones),
and the exact order o_L of 2 modulo the odd part of 3^L - 1 (2^o = 1 and 2^(o/p) != 1 for every prime p | o)."""
import sys, json, math
from sympy import factorint, isprime, primefactors, cyclotomic_poly, divisors
R = '/mnt/project-files/raykiller405/raw/'
out = open(R + 'P0_fact.txt', 'w')
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')
def pminus1_cert(p, depth=0):
    """recursive certificate: find a with a^(p-1) = 1, a^((p-1)/q) != 1 for all q | p-1; q certified recursively"""
    if p < 2**64: return isprime(p)
    f = factorint(p - 1)
    for q in f:
        if not pminus1_cert(q, depth + 1): return False
    for a in range(2, 200):
        if pow(a, p - 1, p) != 1: return False
        if all(pow(a, (p - 1) // q, p) != 1 for q in f): return True
    return False
res = {}
for L in (40, 45, 48, 54, 60, 66, 72, 78, 84, 90, 96, 108):
    M = 3**L - 1; f = {}
    for d in divisors(L):
        phi_d = int(cyclotomic_poly(d, 3))
        for p, e in factorint(phi_d).items(): f[p] = f.get(p, 0) + e
    prod = 1
    for p, e in f.items(): prod *= p**e
    assert prod == M, L
    cert = all(pminus1_cert(p) for p in f)
    odd = M >> ((M & -M).bit_length() - 1)
    # order of 2 mod odd part = lcm of orders mod p^e
    o = 1
    for p, e in f.items():
        if p == 2: continue
        lam = (p - 1) * p**(e - 1); op = lam
        for q in primefactors(lam):
            while op % q == 0 and pow(2, op // q, p**e) == 1: op //= q
        o = o * op // math.gcd(o, op)
    ok = pow(2, o, odd) == 1 and all(pow(2, o // q, odd) != 1 for q in primefactors(o))
    res[L] = dict(factors={str(p): e for p, e in sorted(f.items())}, order=str(o), v2=(M & -M).bit_length() - 1)
    big = max(f); say(f'L = {L:3d}: 3^L-1 = ' + ' * '.join(f'{p}' + (f'^{e}' if e > 1 else '') for p, e in sorted(f.items())))
    say(f'        product check OK; all {len(f)} primes certified: {cert}; largest {len(str(big))} digits; v2 = {res[L]["v2"]}; o_L = {o} (exact order verified: {ok}); 257 | 3^L-1: {(M % 257) == 0}; 16 | o_L: {o % 16 == 0}')
json.dump(res, open(R + 'P0_fact.json', 'w'), indent=1)
say(f'ord_257(3) = {next(k for k in range(1, 257) if pow(3, k, 257) == 1)}, ord_257(2) = {next(k for k in range(1, 257) if pow(2, k, 257) == 1)}; 3^16 - 1 = {3**16-1} = {factorint(3**16-1)}')
