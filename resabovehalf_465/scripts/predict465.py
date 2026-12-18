#!/usr/bin/env python3
"""Build 465 resonance predictor for the base-3/2 tube of width w (open [0,w) vs closed [0,w]).
Rule (derived in build465.md):
 * closed and open can only differ after a TOUCH: a right end landing exactly on an integer, or a left end landing exactly on d + w.
 * left ends are always dyadic; right ends are (3/2)^j (d + w) + dyadic.  So w outside Z[1/6] never touches.
 * TOP touch: a right end with fraction 1/3 or 2/3 (and <= w) plus the matching letter.  The only right-end fractions that can
   ever have a pure power of 3 as denominator lie on ONE forward chain from w: r -> (3r + e)/2 mod 1 with e chosen to keep the
   2-power away.  Resonant (top) iff that chain reaches 1/3 or 2/3 while staying inside (0, w].
 * BOTTOM touch (dyadic w only): every dyadic fraction has ONE dyadic predecessor x = (2y + j)/3 mod 1.  Resonant (bottom) iff the
   backward chain from w reaches 0 while every intermediate stays inside [0, w).
 * mixed widths m/(2^a 3^b), a, b >= 1, never touch.
"""
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as F

def v(n, p):
    c = 0
    while n % p == 0: n //= p; c += 1
    return c

def kind(w):
    w = F(w); d = w.denominator; a = v(d, 2); b = v(d, 3)
    if d != 2 ** a * 3 ** b: return 'generic'
    if a and b: return 'mixed'
    if b: return 'pure3'
    return 'dyadic'

def top_chain(w):
    w = F(w); r = w; path = [r]
    while True:
        if r.denominator == 3: return (r <= w), path
        if r.denominator % 2 == 0 or r.denominator == 1: return False, path
        nxt = None
        for e in (0, 1):
            t = (3 * r + e) / 2
            if t.denominator % 2: nxt = t - (t.numerator // t.denominator); break
        r = nxt; path.append(r)
        if r == 0 or r > w: return False, path

def bottom_chain(w):
    w = F(w); y = w; path = [y]
    while y != 0:
        for j in range(3):
            x = (2 * y + j) / 3
            if x.denominator % 3 == 0: continue
            x = x - (x.numerator // x.denominator); break
        y = x; path.append(y)
        if y != 0 and y >= w: return False, path
    return True, path

def predict(w):
    k = kind(w)
    if k in ('generic', 'mixed'): return False, k, []
    if k == 'pure3': ok, p = top_chain(w); return ok, k, p
    ok, p = bottom_chain(w); return ok, k, p

if __name__ == '__main__':
    for w in [F(1, 2), F(5, 9), F(14, 27), F(16, 27), F(2, 3), F(13, 27), F(35, 81), F(4, 9), F(9, 16), F(5, 8), F(7, 12)]:
        print(w, predict(w))
