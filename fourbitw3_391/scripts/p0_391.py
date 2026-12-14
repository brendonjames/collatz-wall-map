#!/usr/bin/env python3
"""p0_391.py -- P0 for Build 391.
  P0.1 exact check of the C census candidates (census4bit391.c, KMAX = 400): every four-bit number with ternary digits
       in {0, 1}; the weight-3 ones; the a = 0 / a >= 1 split; pins (h = 0, mod 3, mod 8) checked on every hit.
  P0.2 the hand pins, verified by exhaustive residue arithmetic.
  P0.3 three-bit weight 4 from Build 308's census (k <= 5000): the 10 solutions and their mod-8 pins.
  usage: p0_391.py CENSUS_FILE OUT"""
import sys, itertools
sys.dont_write_bytecode = True

def tern(n):
    d = []
    while n: d.append(n % 3); n //= 3
    return d

def main(cf, outp):
    o = open(outp, 'w')
    def w(x=''): o.write(x + '\n'); print(x)
    w('== P0.1 four-bit census, 0 <= h < i < j < k <= 400 (1,061,326,700 quadruples; C filter on the low 39 ternary digits, exact check here)')
    hits = []
    for line in open(cf):
        if not line.startswith('C '): continue
        h, i, j, k = map(int, line.split()[1:])
        n = 2 ** h + 2 ** i + 2 ** j + 2 ** k; d = tern(n)
        if all(x < 2 for x in d): hits.append((sum(d), n, (h, i, j, k), [e for e, x in enumerate(d) if x]))
    hits.sort()
    from collections import Counter
    w(f'   four-bit numbers with all ternary digits 0/1: {len(hits)}; by ternary weight: {dict(sorted(Counter(h[0] for h in hits).items()))}')
    for wt, n, q, ex in hits:
        w(f'   weight {wt}: {n} = 2^{q[0]} + 2^{q[1]} + 2^{q[2]} + 2^{q[3]} = ' + ' + '.join(f'3^{e}' for e in ex))
    w3 = [h for h in hits if h[0] == 3]
    w(f'   WEIGHT 3: {[h[1] for h in w3]}')
    for wt, n, (h, i, j, k), ex in w3:
        a = ex[0]
        w(f'     {n}: h = {h}, a = {a}, ' + ('a = 0 branch' if a == 0 else f'a >= 1: parities of (i, j, k) = {(i % 2, j % 2, k % 2)}, odd exponents among a, b, c: {sum(e % 2 for e in ex)}'))
    w()
    w('== P0.2 hand pins (exhaustive residue checks)')
    w('   h = 0: three odd numbers sum to an odd number; 2^h + 2^i + 2^j + 2^k is odd only if h = 0.  PROVED.')
    ok = all(((1 + (-1) ** i + (-1) ** j + (-1) ** k) % 3 == 0) == (sorted([i % 2, j % 2, k % 2]) == [0, 1, 1]) for i in range(2) for j in range(2) for k in range(2))
    w(f'   mod 3 (a >= 1): 1 + (-1)^i + (-1)^j + (-1)^k = 0 mod 3  <=>  exactly two of i, j, k odd: {ok}')
    # mod 8 classification over all (i, j, k) classes: LHS mod 8 vs 3 + 2o
    rows = []
    for i in range(1, 6):
        for j in range(i + 1, 7):
            for k in range(j + 1, 9):
                if sorted([i % 2, j % 2, k % 2]) != [0, 1, 1]: continue
                L = (1 + 2 ** i + 2 ** j + 2 ** k) % 8
                os_ = [oo for oo in range(4) if (3 + 2 * oo) % 8 == L]
                rows.append(((i, j, k), L, os_))
    cls = {}
    for (i, j, k), L, os_ in rows:
        key = 'i=1,j=2' if (i, j) == (1, 2) else 'i=1,j>=3' if i == 1 else 'i=2,j>=3' if i == 2 else 'i>=3'
        cls.setdefault(key, set()).add((L, tuple(os_)))
    for key in ['i=1,j=2', 'i=1,j>=3', 'i=2,j>=3', 'i>=3']:
        w(f'   mod 8, {key}: (LHS mod 8, forced o) = {sorted(cls[key])}')
    w('   so: (i, j) = (1, 2) -> o = 2 (k odd); i = 1, j >= 3 -> o = 0; i = 2, j >= 3 -> o = 1 (j, k odd); i >= 3 -> o = 3 (all odd).')
    w('   a = 0 branch: 2^i + 2^j + 2^k = 3^b + 3^c with 1 <= b < c; Build 333: values {28, 82, 84, 324}; 28 = 1 + 27 and 82 = 1 + 81')
    w('   have b = 0 (excluded), 84 = 2^2 + 2^4 + 2^6 = 3 + 81 -> 85, 324 = 2^2 + 2^6 + 2^8 = 81 + 243 -> 325.')
    for v, r in [(28, (2, 3, 4)), (82, (1, 4, 6)), (84, (2, 4, 6)), (324, (2, 6, 8))]:
        assert sum(2 ** e for e in r) == v
        w(f'     {v} = ' + ' + '.join(f'2^{e}' for e in r) + f' = ' + ' + '.join(f'3^{e}' for e, x in enumerate(tern(v)) if x) + f'; ternary digits {tern(v)}')
    w()
    w('== P0.3 three-bit weight 4 (Build 308 census, i < j < k <= 5000, digits 0/1)')
    sols = []
    import glob
    src = glob.glob('/mnt/project-files/*func308/raw/E1_b3_w3_5000.txt')[0]   # Build 308's census folder
    for line in open(src):
        if line.startswith('S '):
            i, j, k = map(int, line.split()[1:]); n = 2 ** i + 2 ** j + 2 ** k; d = tern(n)
            if sum(d) == 4: sols.append((n, (i, j, k), [e for e, x in enumerate(d) if x]))
    w(f'   {len(sols)} three-bit weight-4 values:')
    for n, (i, j, k), ex in sols:
        oo = sum(e % 2 for e in ex)
        w(f'     {n} = 2^{i} + 2^{j} + 2^{k} = ' + ' + '.join(f'3^{e}' for e in ex) + f'   o = {oo}, (i, j) = ({i}, {j})')
    w('   mod-8 pins for weight 4 (four powers of 3, o odd exponents: sum = 4 + 2o mod 8):')
    for oo in range(5):
        L = (4 + 2 * oo) % 8
        opts = sorted(set((min(i, 3), min(j, 4) if i < 3 else None) for i in range(0, 4) for j in range(i + 1, 6) for k in range(j + 1, 8) if (2 ** i + 2 ** j + 2 ** k) % 8 == L and k >= 3))
        w(f'     o = {oo}: sum = {L} mod 8; (i, j) classes with 2^i + 2^j + 2^k = {L} mod 8 (k >= 3): {opts}')
    o.close()

main(sys.argv[1], sys.argv[2])
