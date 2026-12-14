#!/usr/bin/env python3
"""p01_395.py -- P0.1: (1) the exact mod-2048 table for three pairs: sum_r 3^x_r (3^c_r - 1) = -512 mod 2048 (the left side
2^9 (2^a - 1) at depth 11, a >= 1458), counted over (x_r, c_r) mod 512 by valuation pattern (v2(c_1), v2(c_2), v2(c_3)), c mod 512
(v = 9 means c = 0 mod 512, a null pair); (2) the lens primes of clocks E = 512, 1536, 2560, 3840, 7680: every prime p < 5e7 with
ord_p(3) | E and ord_p(2) | E, read off gcd(3^E - 1, 2^E - 1); the 2-parts of their 3-clocks (top = 2-part of E).
usage: p01_395.py OUTDIR"""
import sys, math
sys.dont_write_bytecode = True
import numpy as np
from sympy import primerange, n_order
o = open(sys.argv[1] + '/P01.txt', 'w')
def w(x=''): o.write(x + '\n'); print(x, flush=True)
def v2(c, cap=9):
    if c == 0: return cap
    v = 0
    while c % 2 == 0: c //= 2; v += 1
    return v
M = 2048
H = {v: np.zeros(M, dtype=np.int64) for v in range(10)}
for c in range(512):
    t = (pow(3, c, M) - 1) % M; hv = H[v2(c)]
    for x in range(512): hv[(pow(3, x, M) * t) % M] += 1
def conv(a, b):
    out = np.zeros(M, dtype=np.int64)
    for s in np.nonzero(a)[0]: out += a[s] * np.roll(b, s)
    return out
pair = {}
for v1 in range(10):
    for v2_ in range(v1, 10): pair[(v1, v2_)] = conv(H[v1], H[v2_])
tot_all = 512 ** 6; target = (-512) % M
rows = []
for v1 in range(10):
    for v2_ in range(v1, 10):
        for v3 in range(v2_, 10):
            P = pair[(v1, v2_)]; cnt = int(sum(int(P[(target - s) % M]) * int(H[v3][s]) for s in np.nonzero(H[v3])[0]))
            if cnt: rows.append((v1, v2_, v3, cnt))
w('== P0.1a three pairs mod 2048 (x, c mod 512): patterns (v2 c1, v2 c2, v2 c3) [unordered, 9 = null pair] with solutions of sum = -512')
w(f'   total solutions over all {tot_all} tuples: {sum(int(conv(conv(sum(H.values()), sum(H.values())), sum(H.values()))[target]) for _ in [0])}')
for r in rows: w(f'   {r[:3]}: {r[3]}')
w(f'   half-turn shape (8,8,8): {"ALIVE" if any(r[:3] == (8, 8, 8) for r in rows) else "DEAD (0 solutions)"};  quarter-turn (7,7,7): {[r[3] for r in rows if r[:3] == (7, 7, 7)]}')
# per-pair residues mod 2048 for v2(c) = 7 and 8
for v in (7, 8):
    vals = sorted(set(int(s) for s in np.nonzero(H[v])[0]))
    w(f'   v2(c) = {v}: 3^x (3^c - 1) mod 2048 takes the values {vals}')
w('== P0.1b lens primes p < 5e7 with ord_p(3) | E and ord_p(2) | E')
plist = list(primerange(5, 5 * 10 ** 7))
for E in (512, 1536, 2560, 3840, 7680):
    g = math.gcd(3 ** E - 1, 2 ** E - 1)
    ps = [p for p in plist if g % p == 0]
    e2 = 1 << v2(E, 20)
    info = []
    for p in ps:
        d3 = n_order(3, p); d2 = n_order(2, p); t = 1 << v2(d3, 20)
        info.append((p, d3, d2, t))
    tops = [p for p, d3, d2, t in info if t == e2]; half = [p for p, d3, d2, t in info if t == e2 // 2]
    w(f'   E = {E} (2-part {e2}): {len(ps)} primes: ' + ', '.join(f'{p}[3:{d3},2:{d2}]' for p, d3, d2, t in info))
    w(f'      top primes (3-clock 2-part {e2}): {tops};  2-part {e2 // 2}: {half}')
o.close()
