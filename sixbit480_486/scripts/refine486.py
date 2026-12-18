#!/usr/bin/env python3
"""refine486.py -- greedy prime refinement of sieve486 STATE lines (any W, any NF).
State: trit exponents e mod MA and free exponents x mod MX.  A prime p (3-clock o3, 2-clock o2) lifts MA -> lcm(MA, o3),
MX -> lcm(MX, o2) and keeps states with sum 3^e - E == sum 2^x (mod p).  Primes are picked greedily by expected growth
(lift_A^W * lift_X^NF / p).  Each state is refined on its own; it is DEAD when no lift survives.
usage: refine486.py E STATES_FILE OUT"""
import sys, re, itertools
sys.dont_write_bytecode = True
from math import gcd
from sympy import n_order, primerange
def lcm(a, b): return a * b // gcd(a, b)
E = int(sys.argv[1]); sf, outp = sys.argv[2], sys.argv[3]
o = open(outp, 'w')
def w(x=''): o.write(x + '\n'); o.flush()
USED0 = {5, 17, 41, 97, 193, 257, 23041, 65537, 414721}
pool = [(p, n_order(2, p), n_order(3, p)) for p in primerange(7, 200000) if p not in USED0]
states = []
for line in open(sf):
    m = re.match(r'STATE e=([\d,]+) modA=(\d+) x=([\d,]+) modX=(\d+)', line)
    if m: states.append((tuple(map(int, m.group(1).split(','))), int(m.group(2)), tuple(map(int, m.group(3).split(','))), int(m.group(4))))
w(f'refine486: E = {E}, {len(states)} states, prime pool {len(pool)} primes below 200000')
alldead = True
for (e0, MA, x0, MX) in states:
    W, NF = len(e0), len(x0); S = {(e0, x0)}; used = []
    for step in range(30):
        if not S: break
        best = None
        for p, o2, o3 in pool:
            if p in used: continue
            fA = lcm(MA, o3) // MA; fX = lcm(MX, o2) // MX
            cost = fA ** W * fX ** NF * len(S)
            if cost > 2_000_000: continue
            gr = fA ** W * fX ** NF / p
            if best is None or gr < best[0]: best = (gr, p, o2, o3, fA, fX)
        if best is None: w(f'  {e0} {x0}: no affordable prime, {len(S)} states'); break
        gr, p, o2, o3, fA, fX = best; used.append(p); S2 = set(); Em = E % p
        p2 = [pow(2, t, p) for t in range(o2)]; p3 = [pow(3, t, p) for t in range(o3)]
        for es, xs in S:
            for la in itertools.product(range(fA), repeat=W):
                ee = tuple(es[t] + MA * la[t] for t in range(W)); lhs = (sum(p3[t % o3] for t in ee) - Em) % p
                for lx in itertools.product(range(fX), repeat=NF):
                    y = tuple(xs[t] + MX * lx[t] for t in range(NF))
                    if sum(p2[t % o2] for t in y) % p == lhs: S2.add((ee, y))
        w(f'  {e0} x {x0}: prime {p} (2-clock {o2}, 3-clock {o3}; lifts {fA}^{W} x {fX}^{NF}, growth {gr:.4f}): states {len(S)} -> {len(S2)}')
        S, MA, MX = S2, MA * fA, MX * fX
    if S: alldead = False
    w(f'  {e0} x {x0}: {"DEAD" if not S else f"ALIVE ({len(S)} states)"} after primes {used}')
w(f'ALL DEAD: {alldead}')
o.close(); print(open(outp).read())
