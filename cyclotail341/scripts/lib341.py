"""Build 341 helpers: exact factorization of 3^L - 1 through its cyclotomic pieces, multiplicative orders, ternary digit sums."""
from sympy import factorint, cyclotomic_poly, divisors, n_order
from math import gcd
from functools import reduce
def S3(x):
    s = 0
    while x: x, d = divmod(x, 3); s += d
    return s
def S3fast(x, L):
    # digit sum of x < 3^L via 3^9-chunks
    s = 0; B = 3**9
    while x:
        x, r = divmod(x, B)
        while r: r, d = divmod(r, 3); s += d
    return s
def tern(x, L): 
    d = []
    for _ in range(L): x, r = divmod(x, 3); d.append(r)
    return ''.join(map(str, reversed(d)))
def lcm(a, b): return a // gcd(a, b) * b
def factor_3L(L):
    """returns dict prime -> exponent for 3^L - 1, assembled from Phi_d(3), d | L, each factored and checked."""
    F = {}; prod = 1
    for d in divisors(L):
        v = int(cyclotomic_poly(d, 3)); prod *= v
        for p, e in factorint(v).items(): F[p] = F.get(p, 0) + e
    assert prod == 3**L - 1
    chk = 1
    for p, e in F.items(): chk *= p**e
    assert chk == 3**L - 1
    return dict(sorted(F.items()))
def ord2(F):
    """order of 2 modulo the odd part of prod p^e (F without p = 2), plus per-prime orders."""
    per = {}
    for p, e in F.items():
        if p == 2: continue
        per[p] = n_order(2, p**e)
    return reduce(lcm, per.values(), 1), per
def v3(x):
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
