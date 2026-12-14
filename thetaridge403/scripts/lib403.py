"""Build 403 helpers: ridge root, depth, classes, exact fiber values."""
import numpy as np, math, itertools
from lib339 import Dset, Cset, Gabs
def v3(x):
    if x == 0: return 10**9
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
def rho(beta, r):
    """unique rho = 1 mod 3 with rho^4 = beta^2/4 mod 3^r (lifted trit by trit)."""
    M = 3**r; t = beta * beta * pow(4, -1, M) % M; x = 1
    for k in range(1, r):
        P = 3**(k + 1)
        for c in range(3):
            y = x + c * 3**k
            if (pow(y, 4, P) - t) % P == 0: x = y; break
        else: raise ValueError
    assert (pow(x, 4, M) - t) % M == 0
    return x
def inC(x, r):
    """x mod 3^r in C_r: trit 0 equal 1, others in {0,1}"""
    x %= 3**r
    if x % 3 != 1: return False
    x //= 3
    for _ in range(r - 1):
        if x % 3 == 2: return False
        x //= 3
    return True
def ell(beta, R):
    """last r <= R with rho_r(beta) in C_r (beta read mod 3^R)"""
    L = 0
    for r in range(1, R + 1):
        if inC(rho(beta, r), r): L = r
        else: break
    return L
def depth(beta, a, j):
    """d(a) = v3(beta^2 - 4 a^4) read mod 3^j (capped at j)"""
    return min(v3((beta * beta - 4 * pow(a, 4)) % 3**j), j)
def fiber(theta_num, den_pow, mu, n):
    """exact-reduced F_n(theta; mu) with theta = theta_num / 3^den_pow (integer numerator), float product."""
    s = 0.0
    for Ap in Dset(n):
        num = theta_num - 3**den_pow * mu * int(Ap); p = 1.0
        for t in range(1, n + 1):
            P = 3**(den_pow + t); p *= abs(2 * math.cos(math.pi * (num % (2 * P)) / P))
        s += p
    return s
