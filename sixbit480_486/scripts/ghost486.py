#!/usr/bin/env python3
"""ghost486.py -- kills the 2-adic ghosts of a genuine solution with a prime whose 3-clock carries a deep power of 2.
A slice that contains a genuine solution with a free exponent below the threshold leaves a ghost class: the forced trit
exponent agrees with the genuine one to 2^v (v = position of the low free bit - 2), so every lock whose 3-clock has 2-part
<= 2^v sees the genuine solution and cannot kill.  A prime p with 2^(v+1) | ord_p(3) separates them.
For each state (e mod MA, x mod 480) and each prime: lift e by fA = lcm(MA, o3)/MA per exponent, x by fX = lcm(480, o2)/480
per exponent, keep sum 3^e - E == sum 2^x (mod p).  NF <= 2 uses a value table (cost fA^W * fX).
usage: ghost486.py STATES(with TAG prefix) OUT p1 [p2 ...]"""
import sys, re, itertools
sys.dont_write_bytecode = True
import numpy as np
from math import gcd
from sympy import n_order
def lcm(a, b): return a * b // gcd(a, b)
sf, outp = sys.argv[1], sys.argv[2]; primes = [int(x) for x in sys.argv[3:]]
o = open(outp, 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
states = []
for line in open(sf):
    m = re.match(r'\s*(F[\d_]+) STATE e=([\d,]+) modA=(\d+) x=([\d,]+) modX=(\d+)', line)
    if m:
        fixed = list(map(int, m.group(1)[1:].split('_'))); E = sum(1 << x for x in fixed)
        states.append((m.group(1), E, tuple(map(int, m.group(2).split(','))), int(m.group(3)), tuple(map(int, m.group(4).split(','))), int(m.group(5))))
w(f'ghost486: {len(states)} states from {sorted(set(s[0] for s in states))}')
PI = {}
for p in primes:
    o3, o2 = n_order(3, p), n_order(2, p); PI[p] = (o3, o2)
    w(f'prime {p}: 3-clock {o3} = 2^{(o3 & -o3).bit_length() - 1} * {o3 // (o3 & -o3)}, 2-clock {o2} = 2^{(o2 & -o2).bit_length() - 1} * {o2 // (o2 & -o2)}')
alive_total = 0; tally = {}
for tag, E, e0, MA, x0, MX in states:
    S = [(e0, MA, x0, MX)]; used = []
    for p in primes:
        if not S: break
        o3, o2 = PI[p]; used.append(p); S2 = []
        for e, MA_, x, MX_ in S:
            fA = lcm(MA_, o3) // MA_; fX = lcm(MX_, o2) // MX_; W = len(e); NF = len(x)
            assert NF <= 2
            lifts = np.arange(fX, dtype=object)
            for la in itertools.product(range(fA), repeat=W):
                ee = tuple(e[t] + MA_ * la[t] for t in range(W)); r = (sum(pow(3, t, p) for t in ee) - E) % p
                # value table of 2^(x_last + MX_ * u) for u < fX
                g = pow(2, MX_, p); vals = {}; v = pow(2, x[-1], p)
                for u in range(fX): vals.setdefault(v, []).append(u); v = v * g % p
                if NF == 1:
                    for u in vals.get(r, []): S2.append((ee, MA_ * fA, (x[0] + MX_ * u,), MX_ * fX))
                else:
                    v0 = pow(2, x[0], p)
                    for u0 in range(fX):
                        for u1 in vals.get((r - v0) % p, []): S2.append((ee, MA_ * fA, (x[0] + MX_ * u0, x[1] + MX_ * u1), MX_ * fX))
                        v0 = v0 * g % p
        S = S2
    tally.setdefault(tag, [0, 0]); tally[tag][0] += 1; tally[tag][1] += bool(S); alive_total += bool(S)
    if S: w(f'  {tag} e={e0} x={x0}: ALIVE with {len(S)} states after {used}')
for tag, (n, a) in sorted(tally.items()): w(f'slice {tag}: {n} states, {n - a} dead, {a} alive')
w(f'ALL DEAD: {alive_total == 0}')
o.close()
