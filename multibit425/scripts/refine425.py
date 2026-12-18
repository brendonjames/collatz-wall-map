#!/usr/bin/env python3
"""refine425.py -- lifts surviving states of ibound425 onto further primes (391's refinement idea, rebuilt for any NF).
State: (a, b, c) mod MA and the free 2-exponent tuple x mod MX.  A prime p with 3-clock o3, 2-clock o2 lifts
MA -> lcm(MA, o3), MX -> lcm(MX, o2) and keeps the states with 3^a + 3^b + 3^c - E = sum 2^x (mod p).
Primes are chosen greedily by expected growth (lift_A^3 * lift_X^NF / p), among primes < PMAX.
usage: refine425.py E STATES_FILE OUT [plant a b c x1 .. xNF]  (STATES_FILE: ibound425 'STATE' lines)"""
import sys, re, itertools
sys.dont_write_bytecode = True
from math import gcd
from sympy import n_order, primerange
def lcm(a, b): return a * b // gcd(a, b)
E = int(sys.argv[1]); sf, outp = sys.argv[2], sys.argv[3]
plant = None
if len(sys.argv) > 4 and sys.argv[4] == 'plant':
    v = list(map(int, sys.argv[5:])); plant = (v[:3], v[3:])
    E = 3 ** v[0] + 3 ** v[1] + 3 ** v[2] - sum(2 ** x for x in v[3:])
o = open(outp, 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
groups = {}
for line in open(sf):
    m = re.match(r'STATE a=(\d+) b=(\d+) c=(\d+) modA=(\d+) x=([-\d,]+) modX=(\d+)', line)
    if not m: continue
    a, b, c, MA = map(int, m.groups()[:4]); xs = tuple(int(t) for t in m.group(5).split(',') if int(t) >= 0); MX = int(m.group(6))
    key = tuple(sorted([a % 65536, b % 65536, c % 65536]))
    groups.setdefault(key, {'MA': MA, 'MX': MX, 'S': set()})['S'].add(((a, b, c), xs))
NF = len(next(iter(groups.values()))['S'].__iter__().__next__()[1])
w(f'refine425: E = {"planted" if plant else E}, NF = {NF}, {len(groups)} cell triples')
pool = []
for p in primerange(5, 200000):
    if p in (5, 17, 41, 193, 257, 59393, 65537): continue
    o2 = n_order(2, p); o3 = n_order(3, p)
    pool.append((p, o2, o3))
w(f'prime pool: {len(pool)} primes below 200000')
alldead = True
for key, G in groups.items():
    MA, MX, S = G['MA'], G['MX'], G['S']; used = []
    for step in range(40):
        if not S: break
        best = None
        for p, o2, o3 in pool:
            if p in used: continue
            fA = lcm(MA, o3) // MA; fX = lcm(MX, o2) // MX
            gr = fA ** 3 * fX ** NF / p
            if fA ** 3 * fX ** NF * len(S) > 3_000_000: continue
            if best is None or gr < best[0]: best = (gr, p, o2, o3, fA, fX)
        if best is None: w(f'  {key}: no affordable prime left, {len(S)} states'); break
        gr, p, o2, o3, fA, fX = best; used.append(p)
        MA2, MX2 = MA * fA, MX * fX; S2 = set()
        Em = E % p
        for (a, b, c), xs in S:
            for la, lb, lc in itertools.product(range(fA), repeat=3):
                A, B, C = a + MA * la, b + MA * lb, c + MA * lc
                lhs = (pow(3, A, p) + pow(3, B, p) + pow(3, C, p) - Em) % p
                for lx in itertools.product(range(fX), repeat=NF):
                    y = tuple(xs[t] + MX * lx[t] for t in range(NF))
                    if sum(pow(2, t, p) for t in y) % p == lhs: S2.add(((A, B, C), y))
        w(f'  {key}: prime {p} (2-clock {o2}, 3-clock {o3}; lifts {fA}^3 x {fX}^{NF}, growth {gr:.4f}): states {len(S)} -> {len(S2)}')
        S, MA, MX = S2, MA2, MX2
    if S: alldead = False
    w(f'  {key}: {"DEAD" if not S else f"ALIVE with {len(S)} states mod ({MA}, {MX})"} after primes {used}')
    if plant:
        (pa, pb, pc), px = plant
        trip = {(pa % MA, pb % MA, pc % MA)}
        w(f'  plant consistency: planted exponents present in final states: {any(tuple(sorted(st[0])) == tuple(sorted(t)) for st in S for t in trip)}')
w(f'ALL DEAD: {alldead}')
o.close()
