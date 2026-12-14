#!/usr/bin/env python3
"""Build 282 E3: the level-k pinned sieve with a sumset engine.

Same question as pinsieve281: 2^n = 1 + 3^a1 + ... + 3^a_(w-1), 1 <= a1 < ... < a_(w-1).
Pattern E at level k = the exponents <= k; the r = w-1-|E| others are > k and free.
Free exponents matter only mod L, and ANY r-tuple of residues mod L lifts to strictly increasing
integers > k (add multiples of L).  So the reachable free sums mod M are exactly the r-fold sumset
  rA,  A = {3^b mod M : 0 <= b < L},  with repeats allowed.
rA does not depend on the pattern, only on (primes, J): it is computed ONCE and cached.
Two exact engines for "is target t in rA":
  dense : boolean table of Z/M, built by r rounds of cyclic shift-OR (M up to a few 1e8);
  sparse: sorted int64 array of hA (h = ceil(r/2)), and t - (r-h)A is looked up in it (any M < 2^62).
Targets are the same as pinsieve281.Sieve.targets (n mod 2*3^k from the pattern, n mod 2^a enumerated).
"""
import sys, os, math, itertools, time
from math import gcd
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))

def factor(n):
    f = {}; q = 2
    while q * q <= n:
        while n % q == 0: f[q] = f.get(q, 0) + 1; n //= q
        q += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def mult_order(a, p):
    o = p - 1
    for q in factor(p - 1):
        while o % q == 0 and pow(a, o // q, p) == 1: o //= q
    return o

def vp(x, p):
    c = 0
    while x % p == 0: x //= p; c += 1
    return c

def dlog2_3adic(target, R):
    """n mod 2*3^(R-1) with 2^n = target mod 3^R (2 is a primitive root mod 3^R)"""
    n = 0 if target % 3 == 1 else 1; mod = 2
    for k in range(2, R + 1):
        for j in range(3):
            c = n + j * mod
            if pow(2, c, 3**k) == target % 3**k: n = c; break
        else: raise AssertionError('no 3-adic log')
        mod *= 3
    return n

class Engine:
    _cache = {}
    def __init__(self, primes, J, k, c=1, dense_cap=4 * 10**8):
        self.k, self.J, self.c = k, J, c
        self.P = []
        for l in primes:
            o2, o3 = mult_order(2, l), mult_order(3, l)
            a, b = vp(o2, 2), vp(o2, 3)
            assert o2 == 2**a * 3**b and b <= k, (l, o2, k)
            self.P.append((l, o2, o3, a, b))
        L = 1
        for (_, _, o3, _, _) in self.P: L = L * o3 // gcd(L, o3)
        if J >= 3: L = L * 2**(J - 2) // gcd(L, 2**(J - 2))
        self.L = L
        M = 1
        for (l, *_) in self.P: M *= l
        M *= 2**J
        self.M = M; assert M < 2**62
        self.A = np.array(sorted({pow(3, b, M) for b in range(L)}), dtype=np.int64)
        self.A2 = max([a for (_, _, _, a, _) in self.P] + [1])
        self.dense_cap = dense_cap
        self.key = (tuple(sorted(primes)), J)

    # ---- targets: identical recipe to pinsieve281 ----
    def targets(self, K):
        c = self.c; R = self.k + 1
        n3 = dlog2_3adic(K * pow(c, -1, 3**R) % 3**R, R)
        ts = set()
        for t2 in range(2**self.A2):
            if t2 % 2 != n3 % 2: continue
            r, m = 0, 1
            for (l, o2, o3, a, b) in self.P:
                na = t2 % 2**a if a else 0; nb = n3 % 3**b if b else 0
                nn = next(x for x in range(o2) if (a == 0 or x % 2**a == na) and (b == 0 or x % 3**b == nb))
                tl = (c * pow(2, nn, l) - K) % l
                r = r + m * ((tl - r) * pow(m, -1, l) % l); m *= l
            if self.J:
                q = 2**self.J; tq = (-K) % q
                r = r + m * ((tq - r) * pow(m, -1, q) % q); m *= q
            ts.add(r % m)
        return sorted(ts)

    # ---- sumsets ----
    def dense(self, h):
        key = ('D', self.key, h)
        if key in Engine._cache: return Engine._cache[key]
        M = self.M
        if h == 0:
            t = np.zeros(M, dtype=bool); t[0] = True
        else:
            prev = self.dense(h - 1)
            if prev.all(): t = prev
            else:
                t = np.zeros(M, dtype=bool)
                for a in self.A.tolist():
                    if a == 0: t |= prev; continue
                    t[a:] |= prev[:M - a]; t[:a] |= prev[M - a:]
        Engine._cache[key] = t
        return t

    def sparse(self, h):
        key = ('S', self.key, h)
        if key in Engine._cache: return Engine._cache[key]
        if h == 0: s = np.zeros(1, dtype=np.int64)
        else:
            prev = self.sparse(h - 1); M = self.M; parts = []
            # (prev + a) mod M for every a, in chunks, then unique
            acc = np.empty(0, dtype=np.int64)
            for i in range(0, len(self.A), 64):
                blk = ((prev[None, :] + self.A[i:i+64, None]) % M).ravel()
                acc = np.unique(np.concatenate([acc, blk]))
            s = acc
        Engine._cache[key] = s
        return s

    def sparse_size_bound(self, h):
        return math.comb(len(self.A) + h - 1, h)

    def alive(self, K, r, ts=None):
        """number of targets reachable by r free exponents (0 = pattern dead)"""
        ts = self.targets(K) if ts is None else ts
        M = self.M
        if r == 0: return sum(1 for t in ts if t % M == 0)
        if M <= self.dense_cap:
            T = self.dense(r)
            return sum(int(T[t]) for t in ts)
        h = (r + 1) // 2; g = r - h
        big = self.sparse(h); small = self.sparse(g)
        n = 0
        for t in ts:
            q = (t - small) % M
            i = np.searchsorted(big, q); i[i >= len(big)] = 0
            if (big[i] == q).any(): n += 1
        return n

    def feasible(self, r, sparse_limit=3 * 10**7):
        if r == 0 or self.M <= self.dense_cap: return True
        return self.sparse_size_bound((r + 1) // 2) <= sparse_limit

def patterns(w, k, base=(), lo=1):
    free = list(range(lo, k + 1))
    for j in range(0, w - len(base)):
        for comb in itertools.combinations(free, j):
            yield tuple(base) + comb

def harvest(bound, kmax=14):
    """primes l < bound (l > 3) with ord_l(2) = 2^a 3^b; returns list of (l, ord2, ord3)"""
    sieve = bytearray([1]) * bound; sieve[0:2] = b'\x00\x00'
    for i in range(2, int(bound**0.5) + 1):
        if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
    res = []
    for l in range(5, bound):
        if not sieve[l]: continue
        o2 = mult_order(2, l)
        x = o2
        while x % 2 == 0: x //= 2
        while x % 3 == 0: x //= 3
        if x == 1 and vp(o2, 3) <= kmax: res.append((l, o2, mult_order(3, l)))
    return res

# ---------------------------------------------------------------------------------------------
# Two-key engine: modulus M = M1 * M2 (coprime, each < 2^61), so the joint modulus can reach ~2^120.
# Every element is the pair (x mod M1, x mod M2). The r-fold sumset is never deduplicated: the
# h-fold part is the full list of multiset sums (i1 <= ... <= ih), sorted by the first key; the
# g-fold part is streamed. Exact integer arithmetic throughout.
class BigEngine:
    def __init__(self, primes1, primes2, J, k, c=1):
        self.k, self.J, self.c = k, J, c
        self.E1 = Engine(primes1, J, k, c=c)          # carries the 2-adic place
        self.E2 = Engine(primes2, 0, k, c=c)
        g = gcd(self.E1.L, self.E2.L); self.L = self.E1.L * self.E2.L // g
        self.M1, self.M2 = self.E1.M, self.E2.M
        b = np.arange(self.L)
        self.a1 = np.array([pow(3, int(x), self.M1) for x in range(self.L)], dtype=np.int64)
        self.a2 = np.array([pow(3, int(x), self.M2) for x in range(self.L)], dtype=np.int64)
        self.primes = sorted(primes1) + sorted(primes2)

    def targets(self, K):
        # n-classes enumerated jointly so the two halves stay consistent: rebuild one Engine over all primes'
        # target recipe but keep the result as a pair
        R = self.k + 1; c = self.c
        n3 = dlog2_3adic(K * pow(c, -1, 3**R) % 3**R, R)
        P = self.E1.P + self.E2.P
        A2 = max([a for (_, _, _, a, _) in P] + [1])
        ts = set()
        for t2 in range(2**A2):
            if t2 % 2 != n3 % 2: continue
            res = []
            for EE in (self.E1, self.E2):
                r_, m = 0, 1
                for (l, o2, o3, a, b) in EE.P:
                    na = t2 % 2**a if a else 0; nb = n3 % 3**b if b else 0
                    nn = next(x for x in range(o2) if (a == 0 or x % 2**a == na) and (b == 0 or x % 3**b == nb))
                    tl = (c * pow(2, nn, l) - K) % l
                    r_ = r_ + m * ((tl - r_) * pow(m, -1, l) % l); m *= l
                if EE.J:
                    q = 2**EE.J; tq = (-K) % q
                    r_ = r_ + m * ((tq - r_) * pow(m, -1, q) % q); m *= q
                res.append(r_ % m)
            ts.add(tuple(res))
        return sorted(ts)

    def multisums(self, h):
        """all multisets of size h from range(L): returns (key1, key2, index tuples) sorted by key1"""
        L = self.L
        idx = [np.arange(L, dtype=np.int64)]
        # build nondecreasing index tuples iteratively
        tup = np.arange(L, dtype=np.int64)[:, None]
        for _ in range(h - 1):
            last = tup[:, -1]
            reps = L - last
            base = np.repeat(tup, reps, axis=0)
            nxt = np.concatenate([np.arange(s, L, dtype=np.int64) for s in last])
            tup = np.concatenate([base, nxt[:, None]], axis=1)
        k1 = np.zeros(len(tup), dtype=np.int64); k2 = np.zeros(len(tup), dtype=np.int64)
        for j in range(h):
            k1 = (k1 + self.a1[tup[:, j]]) % self.M1; k2 = (k2 + self.a2[tup[:, j]]) % self.M2
        o = np.argsort(k1, kind='stable')
        return k1[o], k2[o], tup[o]

    def alive(self, K, r, want_witness=False):
        ts = self.targets(K)
        if r == 0:
            return sum(1 for (x, y) in ts if x == 0 and y == 0), []
        h = (r + 1) // 2; g = r - h
        b1, b2, bt = self.multisums(h)
        if g: s1, s2, st = self.multisums(g)
        else: s1, s2, st = np.zeros(1, np.int64), np.zeros(1, np.int64), np.zeros((1, 0), np.int64)
        hits = 0; wit = []
        n = len(b1)
        for (t1, t2) in ts:
            q1 = (t1 - s1) % self.M1; q2 = (t2 - s2) % self.M2
            i = np.searchsorted(b1, q1, 'left'); j = np.searchsorted(b1, q1, 'right')
            cand = np.nonzero(j > i)[0]
            found = False
            for c_ in cand:
                for p in range(i[c_], j[c_]):
                    if b2[p] == q2[c_]:
                        found = True
                        if want_witness: wit.append(((t1, t2), tuple(int(x) for x in bt[p]) + tuple(int(x) for x in st[c_])))
                        break
                if found and not want_witness: break
            hits += found
        return hits, wit

def alive_peel(be, K, r, log=None):
    """BigEngine test for r >= 3 when L is too large for a 3-fold table: loop over the first free residue b0,
    meet in the middle on the remaining r-1 with h = ceil((r-1)/2) tables. Returns (#targets alive, witnesses)."""
    ts = be.targets(K)
    rest = r - 1; h = (rest + 1) // 2; g = rest - h
    b1, b2, bt = be.multisums(h)
    s1, s2, st = be.multisums(g) if g else (np.zeros(1, np.int64), np.zeros(1, np.int64), np.zeros((1, 0), np.int64))
    hits = 0; wit = []
    for (t1, t2) in ts:
        found = None
        for b0 in range(be.L):
            u1 = (t1 - be.a1[b0]) % be.M1; u2 = (t2 - be.a2[b0]) % be.M2
            q1 = (u1 - s1) % be.M1; q2 = (u2 - s2) % be.M2
            i = np.searchsorted(b1, q1, 'left'); j = np.searchsorted(b1, q1, 'right')
            for c_ in np.nonzero(j > i)[0]:
                for p in range(i[c_], j[c_]):
                    if b2[p] == q2[c_]:
                        found = (b0,) + tuple(int(x) for x in bt[p]) + tuple(int(x) for x in st[c_]); break
                if found: break
            if found: break
        if found: hits += 1; wit.append(((int(t1), int(t2)), found))
    return hits, wit
