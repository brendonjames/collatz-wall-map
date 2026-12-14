#!/usr/bin/env python3
"""Build 281, E3.5: the level-k pinned sieve for #406 weight w.

Claim being tested: 2^n = 1 + 3^a1 + ... + 3^a_{w-1}, 1 <= a1 < ... < a_{w-1}, n >= NMIN.

A *pattern* at level k is the set E of exponents that are <= k (|E| <= w-1); the other
r = w-1-|E| exponents are > k and free.  The pattern forces
    2^n = K := 1 + sum_{e in E} 3^e   (mod 3^(k+1)),
which fixes n mod 2*3^k (2 is a primitive root mod 3^(k+1)).  For every prime l in the
chosen set S with ord_l(2) = 2^alpha * 3^beta (beta <= k), 2^n mod l is then known up to
n mod 2^alpha, which is enumerated.  The free exponents only matter mod
L = lcm(ord_l(3), 2^(J-2)).  The conditions are
    sum_{i<=r} 3^{b_i} = 2^n - K  (mod l)  for l in S,    sum 3^{b_i} = -K  (mod 2^J)   (n >= J).
If no r-tuple of residues mod L satisfies them for any admissible n residue, the pattern is DEAD
for n >= J.  Surviving patterns are refined to a deeper level by enumerating the new exponents.
Everything is exact integer arithmetic (numpy int64 only below 2^62).
"""
import sys, math, itertools
from math import gcd
import numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))

def mult_order(a, p):
    n = p - 1; o = n; m = n; q = 2; fac = []
    while q*q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0: m //= q
        q += 1
    if m > 1: fac.append(m)
    for q in fac:
        while o % q == 0 and pow(a, o//q, p) == 1: o //= q
    return o

def dlog2_3adic(target, R):
    n = 0 if target % 3 == 1 else 1; mod = 2
    for k in range(2, R+1):
        for j in range(3):
            c = n + j*mod
            if pow(2, c, 3**k) == target % 3**k: n = c; break
        else: raise AssertionError
        mod *= 3
    return n, mod

def v(x, p):
    c = 0
    while x % p == 0: x //= p; c += 1
    return c

class Sieve:
    def __init__(self, primes, J, k, c=1):
        self.k = k; self.J = J; self.c = c
        self.P = []
        for l in primes:
            o2 = mult_order(2, l); o3 = mult_order(3, l)
            a, b = v(o2, 2), v(o2, 3)
            assert o2 == 2**a * 3**b and b <= k, (l, o2, k)
            self.P.append((l, o2, o3, a, b))
        self.A2 = max([a for (_, _, _, a, _) in self.P] + [1])
        L = 1
        for (_, _, o3, _, _) in self.P: L = L*o3//gcd(L, o3)
        if J >= 3: L = L * 2**(J-2) // gcd(L, 2**(J-2))
        self.L = L
        M = 1
        for (l, *_ ) in self.P: M *= l
        M *= 2**J
        self.M = M
        self.pw = [pow(3, b, M) for b in range(L)]
        self.big = M >= 2**62

    def targets(self, K):
        c = self.c
        n3, mod3 = dlog2_3adic(K * pow(c, -1, 3**(self.k+1)) % 3**(self.k+1), self.k + 1)      # n mod 2*3^k  (c*2^n = K)
        ts = set()
        for t2 in range(2**self.A2):
            if t2 % 2 != n3 % 2: continue
            r, m = 0, 1
            for (l, o2, o3, a, b) in self.P:
                # n mod o2 from n mod 2^a (t2) and n mod 3^b (n3)
                na = t2 % 2**a if a else 0
                nb = n3 % 3**b if b else 0
                nn = 0
                for cand in range(o2):
                    if (a == 0 or cand % 2**a == na) and (b == 0 or cand % 3**b == nb): nn = cand; break
                tl = (c * pow(2, nn, l) - K) % l
                r = r + m * ((tl - r) * pow(m, -1, l) % l); m *= l
            if self.J:
                q = 2**self.J; tq = (-K) % q
                r = r + m * ((tq - r) * pow(m, -1, q) % q); m *= q
            ts.add(r % m)
        return sorted(ts)

    def count(self, K, r, need_count=False):
        """number of ordered r-tuples of residues mod L meeting the conditions (or >0 flag)."""
        M = self.M; ts = self.targets(K)
        if M <= 4 * 10**7 and r >= 1:
            # exact reachability DP over Z/M (any r): reach_j = reach_{j-1} + {3^b}
            vals = sorted(set(self.pw))
            reach = np.zeros(M, dtype=bool); reach[0] = True
            for _ in range(r):
                nxt = np.zeros(M, dtype=bool)
                for x in vals: nxt |= np.roll(reach, x)
                reach = nxt
            return sum(int(reach[t % M]) for t in ts)
        if r == 0:
            return sum(1 for t in ts if t % M == 0)
        if self.big:
            V = set(self.pw); tot = 0
            if r == 1:
                return sum(1 for t in ts if t in V)
            if r == 2:
                for t in ts:
                    for x in self.pw:
                        if (t - x) % M in V:
                            tot += 1
                            if not need_count: return tot
                return tot
            if r == 3:
                for t in ts:
                    for x in self.pw:
                        for y in self.pw:
                            if (t - x - y) % M in V:
                                tot += 1
                                if not need_count: return tot
                return tot
            raise ValueError('modulus too big for r >= 4')
        v = np.array(self.pw, dtype=np.int64); vs = np.sort(v); tot = 0
        def member(arr):
            lo = np.searchsorted(vs, arr, 'left'); hi = np.searchsorted(vs, arr, 'right')
            return hi - lo
        if r == 1:
            for t in ts: tot += int(member(np.array([t % M], dtype=np.int64)).sum())
            return tot
        if r == 2:
            for t in ts: tot += int(member((t - v) % M).sum())
            return tot
        if r == 3:
            for t in ts:
                for x in self.pw:
                    tot += int(member((t - x - v) % M).sum())
                    if tot and not need_count: return tot
            return tot
        pair = np.sort(((v[:, None] + v[None, :]) % M).ravel())
        def pmember(arr):
            lo = np.searchsorted(pair, arr, 'left'); hi = np.searchsorted(pair, arr, 'right')
            return hi - lo
        if r == 4:
            for t in ts:
                tot += int(pmember((t - pair) % M).sum())
                if tot and not need_count: return tot
            return tot
        if r == 5:
            for t in ts:
                for x in self.pw:
                    tot += int(pmember((t - x - pair) % M).sum())
                    if tot and not need_count: return tot
            return tot
        raise ValueError

def patterns(w, k, base=(), lo=1):
    """all E with base subset E, new exponents in [lo, k], |E| <= w-1"""
    free = list(range(lo, k+1))
    for j in range(0, w - len(base)):
        for comb in itertools.combinations(free, j):
            yield tuple(base) + comb

def run(w, schedule, log=print, need_count=False):
    """schedule: list of (k, primes, J). Level 0 patterns are refined level by level."""
    alive = [()]; prev_k = 0
    record = []
    for (k, primes, J) in schedule:
        S = Sieve(primes, J, k)
        log(f'  level k={k}: primes {primes}, J={J}, L={S.L}, modulus {"~2^%d" % S.M.bit_length()}')
        new_alive = []; nd = 0; nt = 0
        for E in alive:
            for E2 in patterns(w, k, E, prev_k + 1):
                K = 1 + sum(3**e for e in E2); r = w - 1 - len(E2)
                c = S.count(K, r, need_count)
                nt += 1
                if c: new_alive.append(E2)
                else: nd += 1
                record.append((k, E2, r, c))
        log(f'    patterns tested {nt}, dead {nd}, alive {len(new_alive)}: {new_alive[:40]}{" ..." if len(new_alive) > 40 else ""}')
        alive = new_alive; prev_k = k
        if not alive: break
    return alive, record

if __name__ == '__main__':
    pass
