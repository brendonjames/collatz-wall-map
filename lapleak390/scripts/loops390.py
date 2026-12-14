#!/usr/bin/env python3
"""loops390.py -- shared machinery for Build 390: B_{3,2} and B_5 letter loops, their periodic points and weight tax.

A word W composes to y = (P^U X + C) / 2^Kb.  Its periodic point is x(W) = C / D, D = 2^Kb - P^U (> 0 for a
contracting word); 2-adically x(W) is the unique point that follows W forever.  Reduce: g = gcd(C, D), Dr = D / g,
a = C / g.  If Dr = 1, x(W) is a nonnegative integer and its binary tape ends in 0^inf (zero tax).  If Dr > 1, the tape
is eventually periodic: after the preperiod the remainders are k/Dr with -Dr < k < 0, k = r - Dr, r running over the
coset a<2^-1> = a<2> in (Z/Dr)^x, and the emitted bit is 1 exactly when r is EVEN.  So the one-density of the tape is
    rho(W) = #{even r in the coset of a} / ord_Dr(2),
an exact rational, and shadowing W for R laps costs rho(W) * Kb * R + O(1) one-bits of seed weight."""
import sys
sys.dont_write_bytecode = True
from fractions import Fraction
from math import gcd

LET32 = {'H': (1, 0, 1, 0, 0), 'S': (2, 1, 3, 1, 1), 'L': (3, 3, 9, 5, 2), 'l': (3, 7, 9, 9, 2)}   # bits, residue, mult, const, U
LET5 = {'H': (1, 0, 1, 0, 0), 'L': (2, 3, 5, 1, 1), 'l': (2, 1, 5, 3, 1)}

def compose(word, LET):
    K = 0; U = 0; C = 0; P = None
    for ch in word:
        b, r, m, c, u = LET[ch]
        C = m * C + c * 2 ** K; K += b; U += u
    return K, U, C

def step32(y):
    if y % 2 == 0: return 'H', y // 2
    if y % 4 == 1: return 'S', (3 * y + 1) // 4
    if y % 8 == 3: return 'L', (9 * y + 5) // 8
    return 'l', (9 * y + 9) // 8

def step5(y):
    if y % 2 == 0: return 'H', y // 2
    if y % 4 == 3: return 'L', (5 * y + 1) // 4
    return 'l', (5 * y + 3) // 4

def S2(n): return bin(n).count('1')

def ord2(D):
    if D == 1: return 1
    k, t = 1, 2 % D
    while t != 1: t = t * 2 % D; k += 1
    return k

class CosetTable:
    """exact one-density for every coset of <2> in (Z/Dr)^x (Dr odd, small enough to enumerate)"""
    def __init__(self, Dr):
        self.Dr = Dr; self.lab = {} if Dr > 5 * 10 ** 7 else bytearray(0)
        self.lab = [0] * Dr if Dr <= 2 * 10 ** 7 else None
        self.rho = {}; self.size = {}
        self.inv2 = pow(2, -1, Dr)
    def density(self, a):
        a %= self.Dr
        if self.lab is not None and self.lab[a]:
            cid = self.lab[a]; return self.rho[cid], self.size[cid]
        cid = len(self.rho) + 1; r = a; n = 0; ev = 0
        while True:
            if self.lab is not None: self.lab[r] = cid
            n += 1; ev += (r % 2 == 0); r = r * 2 % self.Dr
            if r == a: break
        self.rho[cid] = Fraction(ev, n); self.size[cid] = n
        return self.rho[cid], n

def periodic_point(word, LET=LET32, P=3):
    K, U, C = compose(word, LET)
    D = 2 ** K - P ** U
    g = gcd(C, D); return K, U, C, D, g, D // g, C // g

def tape(C, D, nbits):
    """low nbits of the 2-adic point C/D (D odd)"""
    M = 2 ** nbits
    return C * pow(D, -1, M) % M

def run_letters(X, nsteps, step=step32):
    out = []; y = X
    for _ in range(nsteps):
        ch, y = step(y); out.append(ch)
    return ''.join(out), y
