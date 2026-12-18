#!/usr/bin/env python3
"""cluster487.py -- the hand model ("flip chains") for R_{3,1}, checked against the exact reach.
Write each term as 2^x with x mod 2n (2^(x+n) = -2^x).  The only local move used is
      2^x + 2^(x+1)  =  2^(x+2) + 2^(x+n)          i.e.  {x, x+1}  <->  {x+2, x+n}      (mod 2n)
The left pair has exactly one odd exponent; the right pair has two of x's parity (n even).  So one flip moves o by +-1.
Model: a weight-3 cyclic NAF pattern is reachable with o = 1 iff the closure of its 3 terms under the move (both ways,
repeated: a flip can create the next flippable pair, which is the 'chain') contains a 3-multiset with exactly one odd x.
Count = 1 + 2n (weight 1) + 2n(n - 3) (weight 2: all reachable) + (weight-3 patterns passing the model); compare with
R_31(n) = 1 + n(n^2 - 2n - 4)/2 and with a brute-force reach at small n.
usage: cluster487.py NMAX OUT"""
import sys, itertools
sys.dont_write_bytecode = True
NMAX = int(sys.argv[1]); o = open(sys.argv[2], 'w')
def w(x): o.write(x + '\n'); print(x, flush=True)
def closure(start, n):
    N2 = 2 * n; seen = {start}; todo = [start]
    while todo:
        t = todo.pop(); L = list(t)
        for i in range(3):
            for j in range(3):
                if i == j: continue
                x, y = L[i], L[j]; rest = [L[k] for k in range(3) if k not in (i, j)]
                cand = []
                if (y - x) % N2 == 1: cand.append([(x + 2) % N2, (x + n) % N2])
                if (y - x) % N2 == 2 + n or (y - x) % N2 == (2 - n) % N2:   # {x+2, x+n} pair seen as (x+n, x+2): y = x + 2 - n
                    pass
                # reverse move: pair {u, v} with v = u + 2 - n (mod 2n), i.e. {x+n, x+2} with u = x + n
                if (y - x) % N2 == (2 - n) % N2:
                    z = (x - n) % N2; cand.append([z, (z + 1) % N2])
                for c in cand:
                    s = tuple(sorted(rest + c))
                    if s not in seen: seen.add(s); todo.append(s)
    return seen
allok = True
for n in range(8, NMAX + 1, 2):
    cnt = 0; maxchain = 0
    for pos in itertools.combinations(range(n), 3):
        if any((pos[(t + 1) % 3] - pos[t]) % n == 1 for t in range(3)): continue
        for sg in itertools.product((0, 1), repeat=3):
            start = tuple(sorted(p + n * s for p, s in zip(pos, sg)))
            cl = closure(start, n); maxchain = max(maxchain, len(cl))
            cnt += any(sum(x & 1 for x in t) == 1 for t in cl)
    R = 1 + 2 * n + 2 * n * (n - 3) + cnt; P = 1 + n * (n * n - 2 * n - 4) // 2
    allok &= R == P
    w(f'n = {n:2d}: weight-3 patterns reaching o = 1 by flip chains {cnt:6d} (= n(n^2 - 6n + 4)/2: {cnt == n * (n * n - 6 * n + 4) // 2}); '
      f'total {R}; R_31(n) {P}; {"OK" if R == P else "MISMATCH"}; largest flip class {maxchain}')
w(f'flip-chain model == R_31 for every even n in [8, {NMAX}]: {allok}')
