#!/usr/bin/env python3
"""Build 385, P0 + E1.1: contracting past mirrors of the relays, exact.
Relay B32 forward: y' = (9y + e)/8, e = 5 if y = 3 mod 8, e = 9 if y = 7 mod 8 (other residues die).
Past mirror on Z_3:   y_past = (8y - e)/9, tau = (-y) mod 9, e = 9 if tau == 0 else tau. Allowed past digits e in {5, 9}.
Relay B5 forward:  y' = (5y + e)/4, e = 3 if y = 1 mod 4, e = 1 if y = 3 mod 4.
Past mirror on Z_5:   y_past = (4y - e)/5, tau = (-y) mod 5, e = 5 if tau == 0 else tau. Allowed past digits e in {1, 3}.
All arithmetic exact (ints, Fractions)."""
import sys, random, itertools
from fractions import Fraction as F
import numpy as np

class Mirror:
    def __init__(self, a, b, allowed, name):   # y_past = (a y - e)/b, a = b - 1
        self.a, self.b, self.allowed, self.name = a, b, set(allowed), name
    def dig(self, y):
        if isinstance(y, F):
            r = (-y.numerator * pow(y.denominator, -1, self.b)) % self.b
        else:
            r = (-y) % self.b
        return self.b if r == 0 else r
    def step(self, y):
        e = self.dig(y)
        ny = (self.a * y - e) / self.b if isinstance(y, F) else (self.a * y - e) // self.b
        return e, ny
    def encode(self, y, n):
        out = []
        for _ in range(n):
            e, y = self.step(y); out.append(e)
        return out
    def decode(self, digs):
        n = len(digs); y = 0
        for t in range(n - 1, -1, -1):
            M = self.b ** (n - t)
            y = ((self.b * y + digs[t]) * pow(self.a, -1, M)) % M
        return y

class Relay:
    def __init__(self, p, q, table, name):     # forward y' = (p y + e)/q, e = table[y mod q] (None = death)
        self.p, self.q, self.table, self.name = p, q, table, name
    def res(self, y):
        if isinstance(y, F):
            return (y.numerator * pow(y.denominator, -1, self.q)) % self.q
        return y % self.q
    def step(self, y):
        e = self.table.get(self.res(y))
        if e is None: return None, None
        return e, ((self.p * y + e) / self.q if isinstance(y, F) else (self.p * y + e) // self.q)

RM = Mirror(8, 9, {5, 9}, "B32 past mirror (8y - e)/9 on Z_3")
BM = Mirror(4, 5, {1, 3}, "B5 past mirror (4y - e)/5 on Z_5")
RF = Relay(9, 8, {3: 5, 7: 9}, "B32 relay (9y + e)/8")
BF = Relay(5, 4, {1: 3, 3: 1}, "B5 relay (5y + e)/4")

def survivors_numpy(M, lo, hi, steps):
    y = np.arange(lo, hi + 1, dtype=np.int64); alive = np.ones_like(y, dtype=bool)
    z = y.copy()
    for _ in range(steps):
        r = (-z) % M.b; e = np.where(r == 0, M.b, r)
        ok = np.isin(e, list(M.allowed)); alive &= ok
        z = (M.a * z - e) // M.b
    return y[alive], z

def P0(w):
    rng = random.Random(385)
    for M, kmax in ((RM, 5), (BM, 7)):
        w(f"== P0.1 {M.name}\n")
        bad = 0
        for k in range(1, kmax + 1):
            seen = set(tuple(M.encode(x, k)) for x in range(M.b ** k))
            per = all(M.encode(x, k) == M.encode(x + M.b ** k * rng.randrange(-10**6, 10**6), k) for x in range(0, M.b ** k, 37))
            if len(seen) != M.b ** k or not per: bad += 1
        w(f"prefix bijection Z/{M.b}^k <-> {{1..{M.b}}}^k (digit {M.b} plays the role of 0), k = 1..{kmax}, and words depend only on y mod {M.b}^k: failures {bad}\n")
        bad = 0; n = 30; Q = M.b ** n
        for _ in range(3000):
            x = rng.randrange(Q)
            if M.decode(M.encode(x, n)) != x: bad += 1
        w(f"decode(encode(x)) = x mod {M.b}^30 on 3,000 random x: failures {bad}\n")
        bad = 0
        for _ in range(2000):
            a, b_, c = (rng.randrange(Q) for _ in range(3))
            A, B, C = (M.encode(v, n) for v in (a, b_, c))
            # transported operations: words -> residues -> words
            add = lambda u, v: M.encode((M.decode(u) + M.decode(v)) % Q, n)
            mul = lambda u, v: M.encode((M.decode(u) * M.decode(v)) % Q, n)
            chk = [add(add(A, B), C) == add(A, add(B, C)), mul(mul(A, B), C) == mul(A, mul(B, C)),
                   mul(A, add(B, C)) == add(mul(A, B), mul(A, C)), add(A, B) == add(B, A), mul(A, B) == mul(B, A)]
            bad += chk.count(False)
        w(f"transported ring axioms (assoc +, assoc x, distributive, comm +, comm x), 2,000 random triples, depth 30: failures {bad}\n")
        zero = M.encode(0, 8); w(f"zero has word {zero}... ; fixed points y = -e for each digit e: "
                                f"{[(-e, M.step(-e)) for e in range(1, M.b + 1)]}\n")
        # box: |y'| <= (a|y| + b)/b < |y| iff |y| > b
        bound = M.b
        w(f"box: |y_past| <= (a|y| + {M.b})/{M.b}, strictly smaller than |y| whenever |y| > {bound}; so every orbit enters [-{bound}, {bound}] and stays\n")
        surv, z = survivors_numpy(M, -10**6, 10**6, 200)
        w(f"exhaustive y in [-10^6, 10^6], 200 past steps, all digits in {sorted(M.allowed)}: survivors {surv.tolist()}\n")
        # orbits of the full mirror: where do they land after 200 steps?
        land = sorted(set(z.tolist()))
        w(f"full-alphabet mirror: endpoints after 200 steps of every y in [-10^6, 10^6]: {land}\n")
        # hand table in the box
        w("hand table on [-15, 10]:\n")
        for y in range(-15, 11):
            orb = []; yy = y
            for _ in range(12):
                e, ny = M.step(yy); orb.append((yy, e))
                if e not in M.allowed: break
                if ny == yy: orb.append(('fixed',)); break
                yy = ny
            w(f"  y = {y:4d}: " + " -> ".join(f"{o[0]}[{o[1]}]" if len(o) == 2 else "fixed" for o in orb) + "\n")
        w("\n")

def C_of(W, p, q):
    L = len(W); return sum(p ** (L - 1 - j) * q ** j * W[j] for j in range(L))

def E11(w):
    for name, R, M, p, q, alph in (("B32", RF, RM, 9, 8, (5, 9)), ("B5", BF, BM, 5, 4, (1, 3))):
        bad_f = bad_b = bad_int = 0; nw = 0; ints = []; signs = {"neg": 0, "pos": 0, "zero": 0}
        for L in range(1, 13):
            for W in itertools.product(alph, repeat=L):
                nw += 1
                r = F(-C_of(W, p, q), p ** L - q ** L)
                signs["neg" if r < 0 else "pos" if r > 0 else "zero"] += 1
                if r.denominator % 2 == 0 or r.denominator % M.b == 0: bad_int += 1
                # forward, 2-adic: two full periods, exact return
                y = r; ok = True
                for rep in range(2):
                    for j in range(L):
                        e, y = R.step(y)
                        if e != W[j]: ok = False; break
                    if not ok: break
                if not ok or y != r: bad_f += 1
                # backward, q'-adic past mirror: reversed word, exact return
                y = r; ok = True; rw = W[::-1]
                for rep in range(2):
                    for j in range(L):
                        e, y = M.step(y)
                        if e != rw[j]: ok = False; break
                    if not ok: break
                if not ok or y != r: bad_b += 1
                if r.denominator == 1: ints.append((W, int(r)))
        constw = [(W, v) for W, v in ints]
        w(f"== E1.1 {name}: every word W over {alph}, L = 1..12 ({nw} words): r_W = -C_W/({p}^L - {q}^L)\n")
        w(f"  r_W in Z_2 and Z_{M.b}: failures {bad_int}; forward relay word W^inf (two periods, exact return): failures {bad_f}; "
          f"past mirror word (rev W)^inf (two periods, exact return): failures {bad_b}\n")
        w(f"  signs of r_W: {signs}; integer r_W: {sorted(set(v for _, v in constw))} "
          f"(from {len(constw)} words, all constant: {all(len(set(W)) == 1 for W, _ in constw)})\n")

if __name__ == "__main__":
    out = open(sys.argv[1], "w")
    def w(s): out.write(s); out.flush()
    P0(w); E11(w)
