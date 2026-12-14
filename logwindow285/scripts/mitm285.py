"""Build 285 E2: the two-key meet-in-the-middle sumset engine for #406 weight slices.

Question (as Builds 281/282): 2^n = 1 + 3^a1 + ... + 3^a_(w-1), 1 <= a1 < ... < a_(w-1)  (or c*2^n for planted controls).
Pattern E at level k = the exponents <= k; the r = w-1-|E| others are > k and free.  For a prime l with
ord_l(2) = 2^a 3^b (b <= k) the level pins n mod 2*3^k (3-adically) and n mod 2^a is enumerated, so the target
c*2^n - K mod l is known; mod 2^J (n >= J) the target is -K.  The free sum only depends on the exponents mod L
(L = lcm of ord_l(3) and 2^(J-2)), and every r-multiset of residues mod L lifts to distinct integers > k.
So the pattern is dead iff no target lies in the r-fold multiset sumset rA (mod M), A = {3^b : b mod L}.

Engine: M = M1*M2, each key < 2^62 (exact int64).  h-fold multiset sums S_h are built by suffix recursion
(every multiset i1 <= ... <= ih exactly once), sorted by key1.  For r = h + g, a target t is alive iff some
x in S_g has (t - x) in S_h: searchsorted on key1, then key2 confirmed exactly.  No deduplication, no hashing."""
import sys, os, math, time, itertools
from math import gcd
import numpy as np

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
    n = 0 if target % 3 == 1 else 1; mod = 2
    for k in range(2, R + 1):
        for j in range(3):
            c = n + j * mod
            if pow(2, c, 3 ** k) == target % 3 ** k: n = c; break
        else: raise AssertionError('no 3-adic log')
        mod *= 3
    return n

def primes_upto(N):
    s = np.ones(N + 1, dtype=bool); s[:2] = False
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return [int(x) for x in np.nonzero(s)[0]]

def harvest(N, base=3):
    """primes l <= N, l not dividing 6*base, with ord_l(2) = 2^a * base^b; returns {l: (o2, o_base)}"""
    out = {}
    for l in primes_upto(N):
        if l in (2, 3, base): continue
        o2 = mult_order(2, l); x = o2
        while x % 2 == 0: x //= 2
        while x % base == 0: x //= base
        if x == 1: out[l] = (o2, mult_order(base, l))
    return out

class MEngine:
    _cache = {}
    def __init__(self, primes, J, L, pool, base=3):
        self.primes = sorted(primes); self.J = J; self.L = L; self.base = base
        for l in self.primes: assert L % pool[l][1] == 0, (l, pool[l], L)
        if J >= 3: assert L % (1 << (J - 2)) == 0
        self.pool = pool
        # split into two keys, key1 carries 2^J
        k1 = [2 ** J] if J else []; k2 = []
        m1, m2 = 2 ** J, 1
        for l in sorted(self.primes, reverse=True):
            if m1 <= m2 and m1 * l < 2 ** 62: k1.append(l); m1 *= l
            elif m2 * l < 2 ** 62: k2.append(l); m2 *= l
            elif m1 * l < 2 ** 62: k1.append(l); m1 *= l
            else: raise ValueError('modulus too large for two keys')
        self.M1, self.M2 = m1, m2
        self.a1 = np.array([pow(base, b, m1) for b in range(L)], dtype=np.int64)
        self.a2 = np.array([pow(base, b, m2) for b in range(L)], dtype=np.int64)
        self.key = (tuple(self.primes), J, L, base)

    def bits(self): return (self.M1 * self.M2).bit_length()

    def S(self, h):
        """h-fold multiset sums, suffix-ordered: returns (k1, k2, off) with S_h(s) = arrays[off[s]:]."""
        ck = ('S', self.key, h)
        if ck in MEngine._cache: return MEngine._cache[ck]
        L = self.L
        if h == 0:
            r = (np.zeros(1, np.int64), np.zeros(1, np.int64), np.zeros(L + 1, np.int64))
        elif h == 1:
            r = (self.a1.copy(), self.a2.copy(), np.arange(L + 1, dtype=np.int64))
        else:
            p1, p2, poff = self.S(h - 1)
            blocks1 = []; blocks2 = []; off = [0]
            for i in range(L):
                b1 = (p1[poff[i]:] + self.a1[i]) % self.M1
                b2 = (p2[poff[i]:] + self.a2[i]) % self.M2
                blocks1.append(b1); blocks2.append(b2); off.append(off[-1] + len(b1))
            r = (np.concatenate(blocks1), np.concatenate(blocks2), np.array(off, dtype=np.int64))
        MEngine._cache[ck] = r
        return r

    def S_sorted(self, h):
        ck = ('T', self.key, h)
        if ck in MEngine._cache: return MEngine._cache[ck]
        k1, k2, _ = self.S(h)
        o = np.argsort(k1, kind='stable')
        r = (k1[o], k2[o])
        MEngine._cache[ck] = r
        return r

    def size(self, h): return math.comb(self.L + h - 1, h)

    def M0(self):
        """largest divisor of M1 (built from its prime-power factors) not above 2^29, for the bitset prefilter."""
        facs = ([2 ** self.J] if self.J else []) + [l for l in self.primes if self.M1 % l == 0]
        best = 1
        for mask in range(1 << len(facs)):
            m = 1
            for i, f in enumerate(facs):
                if mask >> i & 1: m *= f
            if best < m <= 2 ** 29: best = m
        return best

    def bitset(self, h):
        ck = ('B', self.key, h)
        if ck in MEngine._cache: return MEngine._cache[ck]
        m0 = self.M0()
        k1, _, _ = self.S(h)
        bs = np.zeros(m0, dtype=bool); bs[k1 % m0] = True
        MEngine._cache[ck] = (m0, bs)
        return m0, bs

    def targets(self, K, k, c=1):
        """list of (t1, t2): target residues of the free sum, one per class of n mod 2^A2 (3-adic class pinned)."""
        R = k + 1
        n3 = dlog2_3adic(K * pow(c, -1, 3 ** R) % 3 ** R, R)
        P = [(l, self.pool[l][0]) for l in self.primes]
        A2 = max([vp(o2, 2) for _, o2 in P] + [1])
        out = set()
        for t2 in range(2 ** A2):
            if t2 % 2 != n3 % 2: continue
            res = []
            for (M, isfirst) in ((self.M1, True), (self.M2, False)):
                r_, m = 0, 1
                for (l, o2) in P:
                    if M % l: continue
                    a, b = vp(o2, 2), vp(o2, 3)
                    assert o2 == 2 ** a * 3 ** b and b <= k, (l, o2, k)
                    nn = next(x for x in range(o2) if x % (2 ** a) == t2 % (2 ** a) and x % (3 ** b) == n3 % (3 ** b))
                    tl = (c * pow(2, nn, l) - K) % l
                    r_ = r_ + m * ((tl - r_) * pow(m, -1, l) % l); m *= l
                if isfirst and self.J:
                    q = 2 ** self.J; tq = (-K) % q
                    r_ = r_ + m * ((tq - r_) * pow(m, -1, q) % q); m *= q
                assert m == M
                res.append(r_ % M)
            out.add(tuple(res))
        return sorted(out)

    def alive(self, K, r, k, c=1, first_only=True):
        """number of targets reachable as r-fold multiset sums (0 = dead)."""
        ts = self.targets(K, k, c)
        if r == 0: return sum(1 for (x, y) in ts if x == 0 and y == 0)
        h = (r + 1) // 2; g = r - h
        B1, B2 = self.S_sorted(h)
        s1, s2, _ = self.S(g)
        hits = 0
        m0, bs = self.bitset(h)
        for (t1, t2) in ts:
            found = False
            CH = 1 << 23
            for i0 in range(0, len(s1), CH):
                q1 = (t1 - s1[i0:i0 + CH]) % self.M1
                sel = np.nonzero(bs[q1 % m0])[0]
                if len(sel) == 0: continue
                q1 = q1[sel]; q2 = (t2 - s2[i0:i0 + CH][sel]) % self.M2
                lo = np.searchsorted(B1, q1, 'left'); hi = np.searchsorted(B1, q1, 'right')
                cand = np.nonzero(hi > lo)[0]
                for cc in cand:
                    if (B2[lo[cc]:hi[cc]] == q2[cc]).any(): found = True; break
                if found: break
            hits += found
        return hits

def patterns(w, k, lo=1):
    free = list(range(lo, k + 1))
    for j in range(0, w):
        for comb in itertools.combinations(free, j):
            yield comb

# ------------------------------------------------------------------------------------------------
# Fibered engine: base stage enumerates EVERY surviving r-multiset of exponent residues mod L_b;
# lift stage lifts each residue u to u + L_b v (0 <= v < f, f = L_x / L_b) and checks extra primes
# (ord_l(3) | L_x) by meet-in-the-middle over the lifts.  Sound: a true solution's exponent residues mod L_x
# reduce to a base survivor mod L_b, and that survivor has the lift given by the true exponents.
def decode(eng, h, p):
    out = []
    while h > 0:
        _, _, off = eng.S(h)
        i = int(np.searchsorted(off, p, 'right') - 1)
        q = p - int(off[i]); out.append(i)
        h -= 1
        if h == 0: break
        _, _, offm = eng.S(h)
        p = int(offm[i]) + q
    return tuple(out)

def base_survivors(eng, t1, t2, r, cap=200000):
    """all r-multisets (as sorted tuples of residues mod L) whose sum = (t1, t2) mod (M1, M2)."""
    h = (r + 1) // 2; g = r - h
    k1, k2, _ = eng.S(h)
    ck = ('O', eng.key, h)
    if ck not in MEngine._cache:
        MEngine._cache[ck] = np.argsort(k1, kind='stable')
    o = MEngine._cache[ck]
    B1 = k1[o]; B2 = k2[o]
    s1, s2, _ = eng.S(g)
    found = set()
    CH = 1 << 23
    m0, bs = eng.bitset(h)
    for i0 in range(0, len(s1), CH):
        q1 = (t1 - s1[i0:i0 + CH]) % eng.M1
        sel = np.nonzero(bs[q1 % m0])[0]
        if len(sel) == 0: continue
        q1 = q1[sel]; q2 = (t2 - s2[i0:i0 + CH][sel]) % eng.M2
        lo = np.searchsorted(B1, q1, 'left'); hi = np.searchsorted(B1, q1, 'right')
        for cc0 in np.nonzero(hi > lo)[0]:
            cc = int(sel[cc0])
            for pp in range(int(lo[cc0]), int(hi[cc0])):
                if B2[pp] == q2[cc0]:
                    mh = decode(eng, h, int(o[pp])); mg = decode(eng, g, i0 + int(cc)) if g else ()
                    found.add(tuple(sorted(mh + mg)))
                    if len(found) > cap: return found, True
    return found, False

def lift_alive(u, Lb, Lx, tx, Mx, base=3):
    """does some lift e_i = u_i + Lb v_i (0 <= v_i < Lx/Lb) give sum base^e_i = tx (mod Mx)?  Mx < 2^62."""
    assert Mx < 2 ** 62
    f = Lx // Lb; r = len(u)
    r1 = r // 2
    def half(us):
        acc = np.zeros(1, dtype=np.int64)
        for uu in us:
            opts = np.array([pow(base, uu + Lb * v, Mx) for v in range(f)], dtype=np.int64)
            acc = ((acc[:, None] + opts[None, :]) % Mx).ravel()
        return acc
    A1s = np.sort(half(u[:r1])); A2 = half(u[r1:])
    q = (tx - A2) % Mx
    i = np.searchsorted(A1s, q); i[i >= len(A1s)] = 0
    return bool((A1s[i] == q).any())

def class_list(K, k, c, primes, pool):
    """the n-classes the sieve distinguishes: (t2 = n mod 2^A2, n3 = n mod 2*3^k)."""
    R = k + 1
    n3 = dlog2_3adic(K * pow(c, -1, 3 ** R) % 3 ** R, R)
    A2 = max([vp(pool[l][0], 2) for l in primes] + [1])
    return [(t2, n3, A2) for t2 in range(2 ** A2) if t2 % 2 == n3 % 2]

def residue_for(l, o2, cls, K, c):
    t2, n3, A2 = cls
    a, b = vp(o2, 2), vp(o2, 3)
    nn = next(x for x in range(o2) if x % (2 ** a) == t2 % (2 ** a) and x % (3 ** b) == n3 % (3 ** b))
    return (c * pow(2, nn, l) - K) % l

def crt_target(mods_primes, J, cls, K, c, pool):
    r_, m = 0, 1
    for l in mods_primes:
        tl = residue_for(l, pool[l][0], cls, K, c)
        r_ = r_ + m * ((tl - r_) * pow(m, -1, l) % l); m *= l
    if J:
        q = 2 ** J; tq = (-K) % q
        r_ = r_ + m * ((tq - r_) * pow(m, -1, q) % q); m *= q
    return r_ % m, m

def fiber_alive(eng, extras, Jx, Lx, K, k, c=1, cap=200000, log=None):
    """base engine eng (primes, J_b, L_b) + extra primes (ord_3 | Lx) and 2-adic 2^Jx (Jx >= eng.J, 2^(Jx-2) | Lx).
    returns (alive_count, stats). alive_count = number of (class, base survivor) pairs with a valid lift."""
    pool = eng.pool
    for l in extras: assert Lx % pool[l][1] == 0 and vp(pool[l][0], 3) <= k
    if Jx >= 3: assert Lx % (2 ** (Jx - 2)) == 0
    assert Lx % eng.L == 0
    allp = list(eng.primes) + list(extras)
    k1p = [l for l in eng.primes if eng.M1 % l == 0]; k2p = [l for l in eng.primes if eng.M2 % l == 0]
    r = None
    stats = dict(classes=0, survivors=0, lifted=0)
    return allp, k1p, k2p

def fiber_run(eng, extras, Jx, Lx, K, k, r, c=1, cap=200000):
    pool = eng.pool
    allp, k1p, k2p = fiber_alive(eng, extras, Jx, Lx, K, k, c)
    nsurv = 0; nlift = 0; ncls = 0
    for cls in class_list(K, k, c, allp, pool):
        ncls += 1
        t1, m1 = crt_target(k1p, eng.J, cls, K, c, pool); assert m1 == eng.M1
        t2, m2 = crt_target(k2p, 0, cls, K, c, pool); assert m2 == eng.M2
        surv, over = base_survivors(eng, t1, t2, r, cap)
        if over: return None, dict(classes=ncls, survivors=len(surv), overflow=True)
        nsurv += len(surv)
        if not surv: continue
        tx, Mx = crt_target(list(extras), Jx, cls, K, c, pool)
        for u in surv:
            if lift_alive(u, eng.L, Lx, tx, Mx, eng.base): nlift += 1
    return nlift, dict(classes=ncls, survivors=nsurv, lifted=nlift)
