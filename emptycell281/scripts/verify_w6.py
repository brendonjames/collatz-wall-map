#!/usr/bin/env python3
"""Build 281, E3.5 independent re-check of every DEAD pattern of the level-k pinned sieve.
Method (independent of pinsieve281.Sieve): for each pattern, an explicit representative n is found by
direct search; for each choice of the first r-1 free exponents mod L, the last exponent is solved
prime by prime with discrete-log lookup tables, and the resulting congruences are tested for
pairwise compatibility (a congruence system is solvable iff it is pairwise compatible)."""
import sys, itertools, math
from math import gcd
import numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))

def order(a, m):
    x, k = a % m, 1
    while x != 1: x = x*a % m; k += 1
    return k

def reps(K, k, mods_extra, c=1):
    """all n in [0, N) with 2^n = K mod 3^(k+1), N = lcm(2*3^k, mods_extra) -> residues mod N"""
    N = 2*3**k
    for m in mods_extra: N = N*m//gcd(N, m)
    M3 = 3**(k+1)
    base = [n for n in range(2*3**k) if c * pow(2, n, M3) % M3 == K % M3]
    assert len(base) == 1
    return [base[0] + j*2*3**k for j in range(N//(2*3**k))], N

def check(w, k, E, primes, J, c=1):
    K = 1 + sum(3**e for e in E); r = w - 1 - len(E)
    o2 = {l: order(2, l) for l in primes}; o3 = {l: order(3, l) for l in primes}
    L = 1
    for l in primes: L = L*o3[l]//gcd(L, o3[l])
    if J >= 3: L = L*2**(J-2)//gcd(L, 2**(J-2))
    ns, N = reps(K, k, [o2[l] for l in primes], c)
    # dlog tables
    tab = {}
    for l in primes:
        t = np.full(l, -1, dtype=np.int64); x = 1
        for e in range(o3[l]): t[x] = e; x = x*3 % l
        tab[l] = t
    q = 2**J if J >= 3 else None
    mods = [(l, o3[l]) for l in primes]
    if q:
        t2 = np.full(q, -1, dtype=np.int64); x = 1
        for e in range(2**(J-2)): t2[x] = e; x = x*3 % q
        mods.append((q, 2**(J-2)))
    tgts = set()
    for n in ns:
        tgts.add(tuple((c * pow(2, n, l) - K) % l for l in primes) + (((-K) % q,) if q else ()))
    survivors = 0
    b = np.arange(L, dtype=np.int64)
    pw = {m: np.array([pow(3, int(e), m) for e in range(L)], dtype=np.int64) for m, _ in mods}
    for tg in tgts:
        # iterate over the first r-1 exponents (all residue tuples) in vectorised blocks
        if r == 0:
            survivors += all(t == 0 for t in tg); continue
        heads = itertools.product(range(L), repeat=max(0, r-2))
        for head in heads:
            # last two: b_{r-1} vectorised over all L values, b_r solved
            sols = []
            ok = np.ones(L if r >= 2 else 1, dtype=bool)
            for (m, om), t in zip(mods, tg):
                s = (t - sum(int(pw[m][h]) for h in head)) % m
                if r >= 2: need = (s - pw[m]) % m
                else: need = np.array([s], dtype=np.int64)
                d = t2[need] if (q and m == q) else tab[m][need]
                ok &= d >= 0
                sols.append((d, om))
            # pairwise compatibility
            for i in range(len(sols)):
                for j in range(i+1, len(sols)):
                    g = gcd(sols[i][1], sols[j][1])
                    ok &= ((sols[i][0] - sols[j][0]) % g == 0) | (sols[i][0] < 0) | (sols[j][0] < 0)
            survivors += int(ok.sum())
            if survivors: return survivors
    return survivors

CERT = [  # (level k, pattern E, primes, J)
    (2, (), [5, 73], 4), (2, (1,), [7, 73], 3),
    (5, (2,), [13, 109, 3889], 0), (5, (2, 3), [109, 3889], 0), (5, (2, 4), [73], 4), (5, (2, 5), [73], 3),
    (5, (2, 3, 4), [13], 0), (5, (2, 3, 5), [5], 3), (5, (2, 4, 5), [73], 3), (5, (2, 3, 4, 5), [13], 0),
    (5, (1, 2, 3), [13], 0), (5, (1, 2, 4), [3889], 0), (5, (1, 2, 5), [13], 0), (5, (1, 2, 3, 4), [13], 0),
    (5, (1, 2, 3, 5), [13], 0), (5, (1, 2, 4, 5), [13], 0), (5, (1, 2, 3, 4, 5), [13], 0),
    (6, (1, 2), [487, 37, 163], 3), (6, (1, 2, 6), [487, 13], 0)]

def coverage():
    """the patterns in CERT partition every exponent set: check on all 5-subsets of {1..14}"""
    import itertools
    for A in itertools.combinations(range(1, 15), 5):
        hits = 0
        for k, E, P, J in CERT:
            if tuple(a for a in A if a <= k) == E: hits += 1
        assert hits == 1, (A, hits)
    return True

if __name__ == '__main__':
    print('coverage of all 5-subsets of {1..14} by exactly one certificate pattern:', coverage())
    for k, E, P, J in CERT:
        s = check(6, k, E, P, J)
        print(f'w=6 level {k} pattern {E} primes {P} J={J}: survivors {s}', flush=True)
        assert s == 0
    print('ALL CERTIFICATE PATTERNS RE-CHECKED INDEPENDENTLY: 0 survivors each')
