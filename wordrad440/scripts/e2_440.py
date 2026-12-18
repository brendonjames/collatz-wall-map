#!/usr/bin/env python3
"""Build 440 E2: seeded squares on lap triples.  For a lap (p, L, U) the k-lap gap is B_k = |2^(kL) - p^(kU)|.
A prime r (r not 2, p) SEEDS a square at d if r^2 | B_d and r does not divide B_e for any proper divisor e of d.
Lifting (PROVED, the 396 rule): once r | B_d, v_r(B_(dk)) = v_r(B_d) + v_r(k); so a seed at d puts r^2 into EVERY B_(dk),
a permanent q > 1-friendly subsequence along laps (like 11^2 on the -17 cycle's double lap 3^14 - 2^22).
Catalog: p in {3, 5}, 1 <= U, L <= 30 with 2^L != p^U, d <= 12, primes r < 10^4.  Each seed is re-checked by the exact
valuation formula on k = 1..6.
usage: e2_440.py"""
import sys
sys.dont_write_bytecode = True
from sympy import primerange
primes = [r for r in primerange(3, 10000)]
def v(n, r):
    e = 0
    while n % r == 0: n //= r; e += 1
    return e
seeds = []; checks = 0; bad = 0
for p in (3, 5):
    for L in range(1, 31):
        for U in range(1, 31):
            if 2 ** L == p ** U: continue
            for r in primes:
                if r == p: continue
                r2 = r * r
                # order structure: r | B_d iff (2^L / p^U)^d = 1 mod r
                first = None
                for d in range(1, 13):
                    if (pow(2, d * L, r) - pow(p, d * U, r)) % r == 0: first = d; break
                if first is None: continue
                d = first
                if (pow(2, d * L, r2) - pow(p, d * U, r2)) % r2 == 0:
                    Bd = abs(2 ** (d * L) - p ** (d * U)); vd = v(Bd, r)
                    for k in range(1, 7):
                        checks += 1; bad += v(abs(2 ** (d * k * L) - p ** (d * k * U)), r) != vd + v(k, r)
                    seeds.append((p, L, U, d, r, vd))
print(f"== seeded squares: {len(seeds)} seeds (p, L, U, d, r, v_r(B_d)) with r < 10^4, L, U <= 30, d <= 12")
print(f"lifting rule v_r(B_dk) = v_r(B_d) + v_r(k) re-checked on {checks} (seed, k) pairs: failures {bad}")
from collections import Counter
print("by first-appearance lap d:", dict(sorted(Counter(s[3] for s in seeds).items())))
print("by prime r (top 12):", Counter(s[4] for s in seeds).most_common(12))
print("seeds on the known cycle laps:")
for (p, L, U, tag) in [(3, 11, 7, '+-17 cycles'), (3, 3, 2, '-5 / 5 cycles'), (5, 7, 3, '5x+1 13/17, B5 4-cycles'), (5, 5, 2, '5x+1 cycle 1'), (3, 5, 3, 'B3,2 {7,9}, 19/5'), (3, 8, 5, '251/13')]:
    ss = [s for s in seeds if s[:3] == (p, L, U)]
    print(f"  {tag} (p = {p}, L = {L}, U = {U}): {[(s[4], 'd=' + str(s[3]), 'v=' + str(s[5])) for s in ss]}")
print("self-square seeds at d = 1 (r^2 | B_1 itself), first 15:", [(s[0], s[1], s[2], s[4], s[5]) for s in seeds if s[3] == 1][:15])
print("all seeds with d >= 2, first 30:", [(s[0], s[1], s[2], s[3], s[4]) for s in seeds if s[3] >= 2][:30])
