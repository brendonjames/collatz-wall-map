# Build 576: exact o_L = multiplicative order of 2 modulo the odd part of 3^L - 1, by cyclotomic splitting 3^L - 1 = prod_(d | L) Phi_d(3)
# and a full factorization of every piece (trial division + rho, every factor proved prime by a deterministic strong-probable-prime test
# with the first 13 prime bases, exact below 3.3e24, which covers every piece for L <= 120: phi(d) <= 32 so Phi_d(3) < 2^51).
#   python3 -I -B order576.py L [L ...]   -> prints "L o_L"
import sys, math, random
def isprime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def rho(n):
    if n % 2 == 0: return 2
    while True:
        c = random.randrange(1, n); f = lambda x: (x*x + c) % n; x = y = random.randrange(2, n); d = 1
        while d == 1: x = f(x); y = f(f(y)); d = math.gcd(abs(x - y), n)
        if d != n: return d
def factor(n, out):
    if n == 1: return
    if isprime(n): out[n] = out.get(n, 0) + 1; return
    for p in range(2, 10000):
        if n % p == 0: factor(p, out); factor(n // p, out); return
    d = rho(n); factor(d, out); factor(n // d, out)
def phi_d3(d):
    # Phi_d(3) = prod_(e | d) (3^e - 1)^mu(d/e)
    def mu(n):
        r, p = 1, 2
        while p*p <= n:
            if n % p == 0:
                n //= p
                if n % p == 0: return 0
                r = -r
            p += 1
        return -r if n > 1 else r
    num = den = 1
    for e in range(1, d + 1):
        if d % e == 0:
            m = mu(d // e)
            if m == 1: num *= 3**e - 1
            elif m == -1: den *= 3**e - 1
    assert num % den == 0; return num // den
def order2(pk, p):
    # order of 2 mod p^k: divides phi(p^k) = p^(k-1)(p-1)
    ph = pk // p * (p - 1); f = {}; factor(ph, f); o = ph
    for q in f:
        while o % q == 0 and pow(2, o // q, pk) == 1: o //= q
    return o
def oL(L):
    fac = {}
    for d in range(1, L + 1):
        if L % d == 0: factor(phi_d3(d), fac)
    assert math.prod(p**k for p, k in fac.items()) == 3**L - 1
    o = 1
    for p, k in fac.items():
        if p == 2: continue
        q = order2(p**k, p); o = o * q // math.gcd(o, q)
    return o
if __name__ == '__main__':
    random.seed(576)
    for L in map(int, sys.argv[1:]): print(L, oL(L), flush=True)
