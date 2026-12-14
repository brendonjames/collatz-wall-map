# Build 364 shared helpers: exact radicals with a per-number time budget, qualities, trajectory equations.
import math, signal
from sympy import factorint
class TO(Exception): pass
def _h(s, f): raise TO()
def factor(n, secs=20):
    """exact factorization of |n| (dict) or None if it does not finish within secs"""
    n = abs(n)
    if n <= 1: return {}
    signal.signal(signal.SIGALRM, _h); signal.alarm(secs)
    try:
        f = factorint(n); signal.alarm(0); return f
    except TO:
        return None
    finally:
        signal.alarm(0)
def rad_of(f):
    r = 1
    for p in f: r *= p
    return r
def lg(n): return math.log(n) if n < 2 ** 1000 else n.bit_length() * math.log(2) + math.log(n / 2 ** (n.bit_length() - 53) / 2 ** 53) if False else _lg(n)
def _lg(n):
    n = abs(n); b = n.bit_length()
    if b <= 1000: return math.log(n)
    return (b - 60) * math.log(2) + math.log(n >> (b - 60))
def quality(A, B, C, secs=20):
    """A + B = C, positive, coprime. returns (q, rad) or (None, None) if some part did not factor"""
    assert A > 0 and B > 0 and A + B == C and math.gcd(math.gcd(A, B), C) == 1, (A, B, C)
    f = {}
    for x in (A, B, C):
        g = factor(x, secs)
        if g is None: return None, None
        f.update(g)
    r = rad_of(f)
    return _lg(C) / _lg(r), r
def positive_triple(a, b, c):
    """turn a signed identity a + b = c (nonzero ints) into a positive coprime A + B = C (divided by the gcd)"""
    assert a + b == c
    terms = [a, b, -c]                          # a + b - c = 0
    pos = sorted(x for x in terms if x > 0); neg = sorted(-x for x in terms if x < 0)
    if len(pos) == 2: A, B, C = pos[0], pos[1], neg[0]
    else: A, B, C = neg[0], neg[1], pos[0]
    g = math.gcd(math.gcd(A, B), C)
    return A // g, B // g, C // g, g
