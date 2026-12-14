# Build 395 controls: (a) 363 triple witness vs mod 1024 / mod 2048, (b) 395 quarter-turn witness at E=7680,
# (c) independent brute count of three-pair solutions mod 2^D (direct triple loop over pair-value histogram) vs P0.1a total,
# (d) base-4 one-run control: every 2^n has exactly one base-4 digit run, and no lens prime < 2000 kills R=1 in base 4.
import sys
sys.dont_write_bytecode = True
import numpy as np
out = []
def P(s): out.append(s); print(s)
def lhs(x, c, m): return sum(pow(3, xi, m) * (pow(3, ci, m) - 1) for xi, ci in zip(x, c)) % m
for name, x, c in [('363 triple (E=3840)', (0, 0, 176), (1920,) * 3), ('395 quarter-turn (E=7680)', (0, 1, 224), (1920,) * 3)]:
    for m in (1024, 2048):
        v = lhs(x, c, m); P(f'{name} mod {m}: lhs={v} target={(-512) % m} -> {"PASS" if v == (-512) % m else "DIE"}')
# (c) brute counts: pairs (x,c) in (Z/E)^2, histogram of values mod 2^D, then count triples hitting -512 by explicit cyclic convolution
for E, D in [(32, 7), (96, 7), (512, 11)]:
    m = 2 ** D
    h = np.zeros(m, dtype=object)
    for x in range(E):
        for c in range(E):
            h[pow(3, x, m) * (pow(3, c, m) - 1) % m] += 1
    hi = [int(t) for t in h]
    nz = [v for v in range(m) if hi[v]]
    tgt = (-512) % m
    tot = 0
    for v1 in nz:
        for v2 in nz:
            tot += hi[v1] * hi[v2] * hi[(tgt - v1 - v2) % m]
    P(f'brute E={E} mod {m}: triples={tot}  (of {E**6}; fraction {tot * m}/{E**6} x 1/{m})')
# (d) base-4 one-run control
bad = 0
for n in range(1, 4001):
    v = 2 ** n; d = []
    while v: d.append(v % 4); v //= 4
    runs = 1 + sum(1 for i in range(1, len(d)) if (d[i] != 0) != (d[i - 1] != 0) and d[i] != 0)
    nzr = 0; prev = 0
    for t in reversed(d):
        if t and not prev: nzr += 1
        prev = t
    if nzr != 1: bad += 1
P(f'base-4: 2^n for n=1..4000 with nonzero-run count != 1: {bad}')
from sympy import primerange
kills = 0
for p in primerange(5, 2000):
    o2 = 1
    while pow(2, o2, p) != 1: o2 += 1
    S = {(d * pow(4, e, p)) % p for d in (1, 2) for e in range(o2)}
    if any(pow(2, n, p) not in S for n in range(o2)): kills += 1
P(f'base-4 R=1 lens kills over primes 5..2000: {kills} (must be 0)')
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
