"""Build 353 library: subtractive skew rings on the q-adic integers, x' = (p x - tau)/q, tau = p x mod q.

For p a unit mod q the prefix map Z/q^n -> {0..q-1}^n is a bijection (shifting x by q^t d shifts x_t by p^t d,
so tau_t moves by p^(t+1) d, a unit multiple of d).  Exact integers / Fractions only.
"""
from fractions import Fraction as F
import math

class SubRing:
    def __init__(self, p, q, name=None):
        self.p, self.q = p, q
        self.name = name or f"M_{p}/{q} on Z_{q}"
        self.unit = math.gcd(p, q) == 1

    def digit(self, x):
        """x an int or a Fraction with denominator prime to q."""
        if isinstance(x, F):
            a, b = x.numerator, x.denominator
            return (self.p * a * pow(b, -1, self.q)) % self.q
        return (self.p * x) % self.q

    def step(self, x):
        d = self.digit(x)
        nx = (self.p * x - d) / self.q if isinstance(x, F) else (self.p * x - d) // self.q
        return d, nx

    def encode(self, x, n):
        out = []
        for _ in range(n):
            d, x = self.step(x); out.append(d)
        return out

    def orbit(self, x, n):
        xs = [x]
        for _ in range(n):
            x = self.step(x)[1]; xs.append(x)
        return xs

    def decode(self, digs):
        """triangular lifting: x_t = (q x_(t+1) + tau_t) p^-1 mod q^(n-t)."""
        n = len(digs); x = 0
        for t in range(n - 1, -1, -1):
            M = self.q ** (n - t)
            x = ((self.q * x + digs[t]) * pow(self.p, -1, M)) % M
        return x

    # transported ring operations on words of length n
    def add(self, a, b):
        n = len(a); return self.encode((self.decode(a) + self.decode(b)) % self.q ** n, n)
    def mul(self, a, b):
        n = len(a); return self.encode((self.decode(a) * self.decode(b)) % self.q ** n, n)
    def neg(self, a):
        n = len(a); return self.encode((-self.decode(a)) % self.q ** n, n)

def periodic_point(R, word):
    """x with T(x) = word^inf: q^L x = p^L x - sum_j p^(L-1-j) q^j tau_j."""
    L = len(word)
    C = sum(R.p ** (L - 1 - j) * R.q ** j * word[j] for j in range(L))
    return F(-C, R.q ** L - R.p ** L)

def ceil32_word(x, n):
    """M_3/2^+ (2-adic ceiling ring) digits of a 2-adic integer x (int or Fraction, odd denominator)."""
    out = []
    for _ in range(n):
        if isinstance(x, F):
            d = (x.numerator * pow(x.denominator, -1, 2)) % 2
        else:
            d = x % 2
        out.append(d); x = (3 * x + d) / 2 if isinstance(x, F) else (3 * x + d) // 2
    return out
