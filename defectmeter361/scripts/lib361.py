#!/usr/bin/env python3
"""Build 361 library: exact defect coordinates for the B32 and B5 relays and their real tubes.

Centred relays (z = y + midpoint of the two ghosts), from Build 335:
  B32: z -> (9z + 2 s)/8, letters z = 2 (s = -1, L) or 6 (s = +1, l) mod 8; tube x = Xi/8, gap (4/9, 5/9)
  B5 : z -> (5z + s)/4,   letters z = 1 (s = -1)    or 3 (s = +1)    mod 4; tube x = Xi/4, gap (2/5, 3/5)
Shadow identity: (p/q)^t Xi = z_t + tau_t, tau_t = sum_{k>=0} r^(k+1) s_{t+k} h, r = q/p, h = kick/q, |tau| <= M = kick/(p-q).
Defect of ANY real tube point: Z_t = q x_t - tau_t (tau from the point's own sides), D_t = Z_t - (q n_t + c(s_t)),
  where n_t = floor(x_t), c(-1), c(+1) are the letter residues.  |D_t| < W (B32: 32/9, B5: 8/5).
All arithmetic exact: piece endpoints are integers over den_t = p * q^(t+1) (scale grows by q per step, numerators by p)."""
import math
from fractions import Fraction as F

SYSD = {
    'B32': dict(p=9, q=8, kick=2, c={-1: 2, +1: 6}, ga=4, mid=7),
    'B5':  dict(p=5, q=4, kick=1, c={-1: 1, +1: 3}, ga=2, mid=2),
}
for _k, _S in SYSD.items():
    _S['r'] = F(_S['q'], _S['p']); _S['h'] = F(_S['kick'], _S['q']); _S['M'] = F(_S['kick'], _S['p'] - _S['q'])
    _S['W'] = F(_S['q'] * _S['ga'], _S['p'])          # side length in q*frac units = window half-width
    _S['inv'] = {v: k for k, v in _S['c'].items()}

def relay(name, z, cap=10 ** 6):
    """centred integer relay from z: (sigmas, z_stop)"""
    S = SYSD[name]; out = []
    while len(out) < cap and z % S['q'] in S['inv']:
        s = S['inv'][z % S['q']]; out.append(s); z = (S['p'] * z + S['kick'] * s) // S['q']
    return out, z

def y_relay(name, y, cap=10 ** 6):
    return relay(name, y + SYSD[name]['mid'], cap)

def tau_interval(name, sig):
    """tau_0 given the first len(sig) sides, rest free"""
    S = SYSD[name]; r, h, M = S['r'], S['h'], S['M']
    part = F(0); rk = F(1)
    for s in sig:
        rk *= r; part += rk * s * h
    return part - rk * M, part + rk * M

def tau_series(name, sig):
    """tau_t for t = 0..len(sig)-1 by the backward recursion, with the unknown tail set to 0; error r^(len-t) M"""
    S = SYSD[name]; r, h = S['r'], S['h']
    T = len(sig); tau = [F(0)] * (T + 1)
    for t in range(T - 1, -1, -1):
        tau[t] = r * (sig[t] * h + tau[t + 1])
    return tau[:T]

class Tube:
    """exact real tube on pieces; pieces are (a, b, itin_bits, itin_len) with x = a/den"""
    def __init__(self, name, lo, hi):
        S = self.S = SYSD[name]; self.name = name
        # common denominator: den = p * q * L  where lo, hi have denominator dividing L
        L = math.lcm(F(lo).denominator, F(hi).denominator)
        self.den = S['p'] * L; self.unit = L          # unit = den / p
        self.P = [(int(F(lo) * self.den), int(F(hi) * self.den), 0, 0)]
        self.t = 0
    def cut(self):
        S = self.S; den, unit = self.den, self.unit; ga = S['ga']; new = []
        for a, b, it, ln in self.P:
            for n in range(a // den, b // den + 1):
                base = n * den
                for lo, hi, s in ((base, base + ga * unit, -1), (base + (ga + 1) * unit, base + den, +1)):
                    A, B = max(a, lo), min(b, hi)
                    if A <= B: new.append((A, B, it | ((1 if s > 0 else 0) << ln), ln + 1))
        self.P = new
        return len(new)
    def advance(self):
        S = self.S; p, q = S['p'], S['q']
        self.P = [(a * p, b * p, it, ln) for a, b, it, ln in self.P]
        self.den *= q; self.unit *= q; self.t += 1
    def run(self, H):
        """cut at steps 0..H-1 (advancing between); returns step of extinction or None if pieces survive H cuts"""
        for k in range(H):
            if self.cut() == 0: return k
            if k < H - 1: self.advance()
        return None

def bits_to_sig(it, ln):
    return [1 if (it >> i) & 1 else -1 for i in range(ln)]
