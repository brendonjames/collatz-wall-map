#!/usr/bin/env python3
"""tb389.py -- Build 389: Build 357's engine (copied unchanged) plus a FIXED-i mode (I0 = i fixed, any even or odd w).
Fixed-i mode: Q * 2^I0 = 1 + sum of w-1 powers; the 3-adic leaf becomes a digit filter on Q*2^I0 mod 243, the 2-adic test
uses Q = 3^-a1 (mod 2^N), valid for m >= N (smaller m are covered by the census), and no i classes are split.
Original 357 docstring follows.

tb357.py -- Build 357 engine: two-bit #406 at ternary weight w, closed by a two-stage residue tree.

Equation.  2^i + 2^j = 3^a1 + ... + 3^aw  (0 <= i < j, a1 < ... < aw), m = j - i >= 1.
  a1 = v3(1 + 2^m) (the bracket below is 1 mod 3), Q = (1 + 2^m) / 3^a1, and
        Q * 2^i = 1 + sum_{r=1}^{w-1} 3^{x_r},   1 <= x_1 < ... < x_{w-1}   (relative exponents).
  Odd w forces i = 0 (Build 318), so for w = 9:  Q = 1 + sum of 8 powers.

Relaxation (sound: every true solution survives every test at every level).
  * 3-adic leaf: Q mod 3^5 is known exactly, so the relative exponents below 5 form an exact set E' and the rest are
    "free" (>= 5).  For w = 4, 6 the leaf pins i mod 162 (2 generates the units mod 3^5); for w = 9 the leaf is read
    off the base-3 digits of Q mod 243 (dead unless every digit is 0 or 1).
  * free exponents are residues mod L with no order, size or distinctness constraint (multisets).
  * a prime p is used at a level only if ord_p(3) | L and ord_p(2) | C2 (the 2-power modulus that i and m are known to),
    so every 3^x, 2^i, 2^m it needs is exact.
  * 2-adic: 3^x mod 2^N needs x mod 2^(N-2) | L.  w = 4, 6: valid for i >= N, sum_free = -1 - T (mod 2^N).
    w = 9: valid for m >= N, Q = 3^-a1 (mod 2^N), sum_free = 3^-a1 - 1 - T.
Classes.
  * main: a1 <= 5, i.e. m even (a1 = 0) or m odd with 3^5 not dividing m (a1 = 1 + v3(m)); class = m mod Mm,
    Mm = lcm(C2, 2 * 3^(4 + a1)) (enough for 2^m mod 3^(5 + a1)).
  * tail: m = 3^(a1 - 1) u, a1 >= 6, gcd(u, 6) = 1; class = (a1 mod Ma, u mod Mu).  Q mod 3^5 = u * c5 (mod 3^5)
    with c5 = sum_{n=1..6} 3^(n-1)/n (Build 331's binomial lemma, re-checked in P0); 2^m mod p needs m mod 2^alpha
    (3^(a1-1) u mod 2^alpha) and m mod 3^beta = 0 (beta <= 5 <= a1 - 1).
Standard library + numpy (vectorised meet-in-the-middle).  Exact integer arithmetic throughout.
"""
import sys, math, itertools, time, json
from math import gcd
import numpy as np

def lcm(*a):
    r = 1
    for x in a: r = r * x // gcd(r, x)
    return r
def v2(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k
def v3(n):
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k

CLOCKS = [(5, 4, 4), (7, 3, 6), (13, 12, 3), (17, 8, 16), (19, 18, 18), (37, 36, 18), (73, 9, 12), (97, 48, 48),
          (109, 36, 27), (163, 162, 162), (193, 96, 16), (257, 16, 256), (433, 72, 27), (487, 243, 486), (577, 144, 48),
          (769, 384, 48), (1153, 288, 576), (1297, 648, 162), (2593, 81, 648), (3457, 576, 1728), (3889, 648, 81),
          (10369, 1296, 5184), (12289, 6144, 512), (18433, 2304, 4608), (65537, 32, 65536), (147457, 18432, 18432),
          (331777, 5184, 1728), (786433, 393216, 65536), (995329, 165888, 13824), (1179649, 294912, 589824),
          (1769473, 294912, 55296), (1990657, 31104, 31104), (2654209, 110592, 147456)]
for p, o2, o3 in CLOCKS:
    assert pow(2, o2, p) == 1 and pow(3, o3, p) == 1

# exponent modulus L and 2-power modulus C2 per level; primes come from CLOCKS
BASE_LEVELS = [(36, 36), (144, 144), (288, 288), (864, 288), (2592, 2592), (7776, 7776)]
COLD_LEVELS = [(36, 36), (108, 108), (324, 324), (1296, 1296), (2592, 2592), (7776, 7776)]   # independent ordering
COLD9_LEVELS = [(36, 36), (72, 72), (144, 144), (432, 432), (864, 864), (2592, 2592), (7776, 7776)]   # weight 9 (8 free exponents)
def tower_levels(smax):
    return BASE_LEVELS + [(7776 * 2 ** s, 7776 * 2 ** s) for s in range(1, smax + 1)]
def primes_at(L, C2, maxbits=62):
    return [p for p, o2, o3 in CLOCKS if L % o3 == 0 and C2 % o2 == 0]
def N_at(L): return 2 + v2(L)

def c5_exact():
    from fractions import Fraction
    s = sum(Fraction(3 ** (n - 1), n) for n in range(1, 7))
    return s.numerator * pow(s.denominator, -1, 3 ** 5) % 3 ** 5
C5 = c5_exact()

def dlog2_mod243():
    t = {}; v = 1
    for e in range(162): t[v] = e; v = v * 2 % 243
    return t
DL243 = dlog2_mod243()

class Problem:
    def __init__(self, w, smax=8, base=None, I0=None):
        assert w in (4, 6, 8, 9, 10, 11)   # Build 423: weight 10 added (even path, same as 4, 6, 8)
        self.I0 = 0 if w in (9, 11) else I0
        self.fixed = self.I0 is not None
        self.w = w; self.levels = (base or BASE_LEVELS) + [(7776 * 2 ** s, 7776 * 2 ** s) for s in range(1, smax + 1)]
    # ---- class moduli at a level
    def C2(self, lev): return self.levels[lev][1]
    def L(self, lev): return self.levels[lev][0]
    def Mi(self, lev): return lcm(self.C2(lev), 162)
    def Mm(self, lev, a1): return lcm(self.C2(lev), 2 * 3 ** (4 + a1))
    def Ma(self, lev):
        L, C2 = self.levels[lev]; ps = primes_at(L, C2)
        al = v2(C2); per = 1 if al <= 1 else (2 if al == 2 else 2 ** (al - 2))
        o3s = [o3 for p, o2, o3 in CLOCKS if p in ps]
        Na = N_at(L) - 2 if self.fixed else 0
        return lcm(per, 2 ** Na, *o3s) if o3s else lcm(per, 2 ** Na)
    def Mu(self, lev): return lcm(2 ** v2(self.C2(lev)), 243)

    # ---- Q, 2^i, targets
    @staticmethod
    def m_mod(cls, mod):
        assert cls[0] != 'P'
        """m mod `mod` (mod must divide what the class knows)"""
        if cls[0] == 'M':
            _, a1, mres, Mm = cls; assert Mm % mod == 0; return mres % mod
        _, ares, Ma, ures, Mu = cls
        al, b = v2(mod), v3(mod); assert mod == 2 ** al * 3 ** b and b <= 5
        r2 = pow(3, (ares - 1) % Ma, 2 ** al) * ures % 2 ** al if al else 0
        # combine m = 0 mod 3^b and m = r2 mod 2^al
        M2, M3 = 2 ** al, 3 ** b
        return (r2 * M3 * pow(M3, -1, M2) % (M2 * M3)) if al else 0
    def a1_mod(self, cls, mod):
        if cls[0] == 'M': return cls[1] % mod
        if cls[0] == 'P': return cls[2] % mod
        assert cls[2] % mod == 0; return cls[1] % mod
    def Q_mod_p(self, cls, p, o2, o3):
        if cls[0] == 'P': return PLANT[cls[1]](p)
        m = self.m_mod(cls, o2)
        a = self.a1_mod(cls, o3)
        return (1 + pow(2, m, p)) * pow(3, -a, p) % p
    def Q_mod_243(self, cls):
        if cls[0] == 'P': return PLANT[cls[1]](243)
        if cls[0] == 'M':
            _, a1, mres, Mm = cls
            mm = mres if mres > 0 else Mm
            x = (1 + pow(2, mm, 3 ** (5 + a1))) % 3 ** (5 + a1)
            assert x % 3 ** a1 == 0 and (x // 3 ** a1) % 3 != 0
            return x // 3 ** a1 % 243
        return cls[3] * C5 % 243
    def Q_mod_2N(self, cls, N):
        a = self.a1_mod(cls, max(1, 2 ** (N - 2)))
        return pow(3, -a, 2 ** N)

    # ---- leaves
    def leaves(self, cls, lev):
        """yield (E', i_res or None): exact low relative exponents and the pinned i classes mod Mi"""
        Q3 = self.Q_mod_243(cls)
        if self.fixed:
            d, q = [], Q3 * pow(2, self.I0, 243) % 243
            for _ in range(5): d.append(q % 3); q //= 3
            if d[0] != 1 or any(x > 1 for x in d[1:]): return
            E = tuple(k for k in range(1, 5) if d[k] == 1)
            if len(E) <= self.w - 1: yield E, None
            return
        Mi = self.Mi(lev)
        for r in range(0, min(4, self.w - 1) + 1):
            for E in itertools.combinations(range(1, 5), r):
                T = sum(3 ** x for x in E)
                U = (1 + T) * pow(Q3, -1, 243) % 243
                i0 = DL243[U]
                for i in range(i0, Mi, 162): yield E, i

    def targets(self, cls, E, i, ps, N):
        """residue the free sum must hit, per prime in ps and mod 2^N"""
        T = sum(3 ** x for x in E); out = {}
        for p in ps:
            o2, o3 = CL[p]
            Q = self.Q_mod_p(cls, p, o2, o3)
            if self.fixed: out[p] = (Q * pow(2, self.I0, p) - 1 - T) % p
            else: out[p] = (Q * pow(2, i, p) - 1 - T) % p
        if self.fixed: out[2 ** N] = (self.Q_mod_2N(cls, N) * pow(2, self.I0, 2 ** N) - 1 - T) % 2 ** N
        else: out[2 ** N] = (-1 - T) % 2 ** N
        return out

CL = {p: (o2, o3) for p, o2, o3 in CLOCKS}
PLANT = {}     # planted controls: id -> function M -> Q mod M (M odd)

def crt(res):
    """res: {modulus: residue} with pairwise coprime moduli -> (R, r)"""
    R, r = 1, 0
    for M, x in res.items():
        r = r + R * ((x - r) * pow(R, -1, M) % M); R *= M
    return R, r % R

def pow3_table(L, R):
    return np.array([pow(3, x, R) for x in range(L)], dtype=np.int64)

def msets(L, h):
    if h == 0: return np.zeros((1, 0), dtype=np.int64)
    return np.array(list(itertools.combinations_with_replacement(range(L), h)), dtype=np.int64)

def sums_mod(P3, rows, R):
    if rows.shape[1] == 0: return np.zeros(rows.shape[0], dtype=np.int64)
    s = np.zeros(rows.shape[0], dtype=np.int64)
    for c in range(rows.shape[1]): s = (s + P3[rows[:, c]]) % R
    return s

def mitm(S1, rows1, S2, rows2, t, R):
    """all (a, b) with S1[a] + S2[b] = t mod R; S1 sorted with rows1 aligned"""
    keys = (t - S2) % R
    lo = np.searchsorted(S1, keys, 'left'); hi = np.searchsorted(S1, keys, 'right')
    hitb = np.nonzero(hi > lo)[0]
    out = []
    for b in hitb:
        for a in range(lo[b], hi[b]): out.append(tuple(sorted(int(x) for x in tuple(rows1[a]) + tuple(rows2[b]))))
    return out

# ------------------------------------------------------------------ stage 1 (level 0)
def main_classes(P, lev):
    out = []
    for a1 in range(0, 6):
        Mm = P.Mm(lev, a1)
        for m in range(Mm):
            mm = m if m > 0 else Mm
            if a1 == 0:
                if mm % 2: continue
            else:
                if mm % 2 == 0 or v3(mm) != a1 - 1: continue
            out.append(('M', a1, m, Mm))
    return out
def tail_classes(P, lev):
    Ma, Mu = P.Ma(lev), P.Mu(lev)
    return [('T', a, Ma, u, Mu) for a in range(Ma) for u in range(Mu) if u % 2 and u % 3]

def stage1(P, classes, log=print, lev=0):
    L, C2 = P.levels[lev]; ps = primes_at(L, C2); N = N_at(L)
    Rm = {p: p for p in ps}; Rm[2 ** N] = 2 ** N
    R = 1
    for M in Rm: R *= M
    P3 = pow3_table(L, R)
    tabs = {}
    def tab(h):
        if h not in tabs:
            rows = msets(L, h); s = sums_mod(P3, rows, R); o = np.argsort(s, kind='stable')
            tabs[h] = (s[o], rows[o])
        return tabs[h]
    surv = []; nq = 0; t0 = time.time()
    for cls in classes:
        for E, i in P.leaves(cls, lev):
            f = P.w - 1 - len(E)
            if f < 0: continue
            nq += 1
            tg = P.targets(cls, E, i, ps, N)
            _, t = crt(tg)
            h1 = f // 2; h2 = f - h1
            S1, r1 = tab(h1); S2, r2 = tab(h2)
            for fr in set(mitm(S1, r1, S2, r2, t, R)):
                surv.append((cls, E, i, fr))
    log(f'stage 1: level L={L} C2={C2} primes={ps} N={N} R={R}: {len(classes)} classes, {nq} queries, '
        f'{len(surv)} relaxed survivors, {time.time() - t0:.1f} s')
    return surv

# ------------------------------------------------------------------ lift one level
def class_children(P, cls, lev2):
    if cls[0] == 'P': return [cls]          # planted control: an exact synthetic Q (no gap behind it)
    if cls[0] == 'M':
        _, a1, m, Mm = cls; M2 = P.Mm(lev2, a1)
        return [('M', a1, m + Mm * t, M2) for t in range(M2 // Mm)]
    _, a, Ma, u, Mu = cls; Ma2, Mu2 = P.Ma(lev2), P.Mu(lev2)
    assert Ma2 % Ma == 0 and Mu2 % Mu == 0
    return [('T', a + Ma * s, Ma2, u + Mu * t, Mu2) for s in range(Ma2 // Ma) for t in range(Mu2 // Mu)]

def lift_rows(A, L0, k):
    if not A: return np.zeros((1, 0), dtype=np.int64)
    return np.array([[x + L0 * t for x, t in zip(A, ts)] for ts in itertools.product(range(k), repeat=len(A))], dtype=np.int64)

def lift(P, states, lev, log=print):
    """states at level lev-1 -> survivors at level lev"""
    L0, C20 = P.levels[lev - 1]; L, C2 = P.levels[lev]
    ps_old = set(primes_at(L0, C20)); ps = [p for p in primes_at(L, C2) if p not in ps_old]
    N = N_at(L)
    key_ps, ver_ps, R = [], [], 2 ** N          # MITM key modulus <= 2^62; the rest is verified per candidate
    for p in ps:
        if R * p < 2 ** 62: key_ps.append(p); R *= p
        else: ver_ps.append(p)
    P3 = pow3_table(L, R); k = L // L0
    out = set(); t0 = time.time(); nq = 0
    Mi0, Mi = (P.Mi(lev - 1), P.Mi(lev)) if not P.fixed else (None, None)
    for cls, E, i, fr in states:
        f = len(fr); h1 = f // 2
        A, B = fr[:h1], fr[h1:]
        rowsA, rowsB = lift_rows(A, L0, k), lift_rows(B, L0, k)
        SA = sums_mod(P3, rowsA, R); o = np.argsort(SA, kind='stable'); SA, rowsA = SA[o], rowsA[o]
        SB = sums_mod(P3, rowsB, R)
        ichildren = [None] if P.fixed else [i + Mi0 * t for t in range(Mi // Mi0)]
        for c2 in class_children(P, cls, lev):
            for i2 in ichildren:
                nq += 1
                tg = P.targets(c2, E, i2, ps, N)
                _, t = crt({M: tg[M] for M in key_ps + [2 ** N]})
                for fr2 in mitm(SA, rowsA, SB, rowsB, t, R):
                    if all(sum(pow(3, x, p) for x in fr2) % p == tg[p] for p in ver_ps):
                        out.add((c2, E, i2, fr2))
    out = sorted(out, key=repr)
    log(f'lift to level {lev}: L={L} C2={C2} new primes={ps} (verified after the match: {ver_ps}) N={N}: {len(states)} -> {len(out)} '
        f'({nq} class/i children, {time.time() - t0:.1f} s)')
    return out

def run(P, classes, levels_to, log=print):
    st = stage1(P, classes, log)
    hist = [len(st)]
    for lev in range(1, levels_to + 1):
        if not st: break
        st = lift(P, st, lev, log); hist.append(len(st))
    return st, hist
