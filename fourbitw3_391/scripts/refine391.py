#!/usr/bin/env python3
"""refine391.py -- second-stage refinement for cells that survive the 2^16 ghost-cell sieve.
State: exponent residues (a, b, c) mod MA (start: the cell, MA = 2^16, c = gamma) and the free 2-exponents mod MI
(start: every tuple mod 13920 that survives 65537, 257, 17, 5, 41, 193, 59393, rebuilt here from scratch).
New primes p bring 3-clock o3 and 2-clock o2; MA -> lcm(MA, o3), MI -> lcm(MI, o2); states are lifted and filtered by
    3^a + 3^b + 3^c - E = (sum of 2^x over the free tuple)  (mod p).
A cell is dead when its state set empties.  Exact integer arithmetic throughout.
usage: refine391.py NF PAT E CELLS_FILE OUT [MAXSTATES]   (CELLS_FILE: lines 'SURVIVOR a=.. b=.. gamma=..')"""
import sys, re, itertools
sys.dont_write_bytecode = True
from math import gcd
from sympy import n_order, primerange

def lcm(a, b): return a * b // gcd(a, b)

def patok(x, NF, PAT):
    ev = sum(1 for t in x if t % 2 == 0)
    if NF == 3: return ev == 1
    return {2: ev == 1, 3: ev == 0, 4: ev == 2}[PAT]

def main():
    NF, PAT, E, cf, outp = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
    MAXS = int(sys.argv[6]) if len(sys.argv) > 6 else 2_000_000
    o = open(outp, 'w')
    def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
    cells = []
    for line in open(cf):
        m = re.match(r'SURVIVOR a=(\d+) b=(\d+) gamma=(\d+)', line)
        if m: cells.append(tuple(map(int, m.groups())))
    # one representative per unordered triple {a, b, gamma}
    seen = set(); reps = []
    for a, b, g in cells:
        key = tuple(sorted((a, b, g)))
        if key not in seen: seen.add(key); reps.append((a, b, g))
    w(f'{len(cells)} surviving cells, {len(reps)} distinct triples (a, b, c) mod 2^16')
    base = [65537, 257, 17, 5, 41, 193, 59393]
    # candidate extra primes: 3-clock = 2^s * m with m | 3^2*5*7*29 (small), 2-clock small
    extra = []
    for p in primerange(7, 200000):
        if p in base: continue
        o3 = n_order(3, p); o2 = n_order(2, p)
        m3 = o3
        while m3 % 2 == 0: m3 //= 2
        if o3 // m3 > 2 ** 16: continue
        if m3 > 45 or o2 > 400: continue
        extra.append((p, o2, o3))
    w(f'extra primes available (3-clock = 2^s m, m <= 45; 2-clock <= 400): {len(extra)}')
    alldead = True
    for a0, b0, g0 in reps:
        # initial free tuples mod 13920
        MI = 32
        tup = [x for x in itertools.combinations_with_replacement(range(32), NF) if patok(x, NF, PAT)]
        def rho(p, a, b, c): return (pow(3, a, p) + pow(3, b, p) + pow(3, c, p) - E) % p
        def tv(p, x): return sum(pow(2, t, p) for t in x) % p
        for p in [65537, 257, 17, 5]:
            r = rho(p, a0, b0, g0); tup = [x for x in tup if tv(p, x) == r]
        for p, L2 in [(41, 160), (193, 480), (59393, 13920)]:
            f = L2 // MI; r = rho(p, a0, b0, g0); new = []
            for x in tup:
                for ls in itertools.product(range(f), repeat=NF):
                    y = tuple(t + MI * l for t, l in zip(x, ls))
                    if tv(p, y) == r: new.append(y)
            tup = new; MI = L2
        states = [((a0, b0, g0), x) for x in tup]
        MA = 2 ** 16
        w(f'cell {(a0, b0, g0)}: {len(states)} states at MA = 2^16, MI = 13920')
        used = []
        avail = list(extra)
        while states:
            # choose the prime with the smallest expected growth
            best = None
            for p, o2, o3 in avail:
                MA2 = lcm(MA, o3); MI2 = lcm(MI, o2)
                g = (MA2 // MA) ** 3 * (MI2 // MI) ** NF / p
                if best is None or g < best[0]: best = (g, p, o2, o3)
            if best is None or best[0] * len(states) > MAXS: w(f'   stuck: {len(states)} states, next growth {best[0] if best else None}'); alldead = False; break
            g, p, o2, o3 = best; avail.remove((p, o2, o3))
            MA2 = lcm(MA, o3); MI2 = lcm(MI, o2); fa = MA2 // MA; fi = MI2 // MI
            new = []
            for (a, b, c), x in states:
                lifts_x = [tuple(t + MI * l for t, l in zip(x, ls)) for ls in itertools.product(range(fi), repeat=NF)]
                tvals = {}
                for y in lifts_x: tvals.setdefault(tv(p, y), []).append(y)
                for la, lb, lc in itertools.product(range(fa), repeat=3):
                    aa, bb, cc = a + MA * la, b + MA * lb, c + MA * lc
                    r = rho(p, aa, bb, cc)
                    for y in tvals.get(r, []): new.append(((aa, bb, cc), y))
            states = new; MA, MI = MA2, MI2; used.append(p)
            w(f'   + p = {p} (2-clock {o2}, 3-clock {o3}): MA = {MA}, MI = {MI}, states {len(states)}')
        if not states: w(f'   DEAD after primes {used}')
    w('ALL CELLS DEAD' if alldead else 'SOME CELLS REMAIN')
    o.close()

main()
