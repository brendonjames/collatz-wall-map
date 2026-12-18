#!/usr/bin/env python3
"""Build 467 E1 analysis: x_B for B = 2..38 from the exact counts, its size against sqrt(2^B), the law check on every B,
and the B = 25 autopsy by tape prefix (first 12 digits) from the per-prefix table.  Writes raw/E1_xB.txt."""
import sys, os, math
sys.dont_write_bytecode = True
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
out = open(os.path.join(RAW, 'E1_xB.txt'), 'w')
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')
rows = {}
for l in open(os.path.join(RAW, 'E1_tank38_counts.txt')):
    p = l.split()
    if p[0] == 'B': rows[int(p[1])] = [int(x) for x in p[2:6]]
BMAX = max(rows); F = 12
P('B   n0 n1 n2 n3 | law (n0-n3 = 2, n1 = n2) | x_B | x_B / sqrt(2^B)')
xs = {}
for B in range(2, BMAX + 1):
    n = rows[B]; assert sum(n) == 2 ** B
    law = (n[0] - n[3] == 2 and n[1] == n[2]); x = n[0] - 2 ** (B - 2) - 1; xs[B] = x
    P(f'{B:2d} {n} | {law} | {x} | {x / math.sqrt(2 ** B):+.3f}')
P(f'law holds on every B = 2..{BMAX}: {all(rows[B][0] - rows[B][3] == 2 and rows[B][1] == rows[B][2] for B in range(2, BMAX + 1))}')
big = [(B, xs[B] / math.sqrt(2 ** B)) for B in xs if abs(xs[B]) / math.sqrt(2 ** B) > 1.0]
P('boxes with |x_B| > sqrt(2^B): ' + ', '.join(f'B={B} ({z:+.2f})' for B, z in big))
# prefix autopsy
PRE = np.fromfile(os.path.join(RAW, 'E1_tank38_prefix.bin'), dtype=np.uint64).reshape(1 << F, BMAX + 1, 4).astype(np.int64)
for B in (24, 25, 26, 33, 35, 38):
    n0 = PRE[:, B, 0]; n3 = PRE[:, B, 3]; n1 = PRE[:, B, 1]
    # per-prefix tilt: (n0 + n3 - n1 - n2)/4 = the prefix's share of 2 x_B (+ 0); expected 0
    tilt = (PRE[:, B, 0] + PRE[:, B, 3] - PRE[:, B, 1] - PRE[:, B, 2]) // 2
    tot = tilt.sum()
    order = np.argsort(-np.abs(tilt))
    cum = np.cumsum(np.abs(tilt[order])) / max(1, np.abs(tilt).sum())
    k50 = int(np.searchsorted(cum, 0.5)) + 1
    sd = math.sqrt(2 ** (B - F))  # coin scale of a prefix's tilt
    P(f'--- B={B}: sum of prefix tilts = {tot} (= 2 x_B = {2 * xs[B]}); positive prefixes {int((tilt > 0).sum())}, negative {int((tilt < 0).sum())}; '
      f'tilt sd {tilt.std():.1f} vs coin {sd:.1f}; half of |tilt| in the top {k50} of {1 << F} prefixes')
    top = order[:6]
    P('    top prefixes (digits, first digit leftmost; 3/7): ' + '; '.join(''.join('7' if (i >> (F - 1 - t)) & 1 else '3' for t in range(F)) + f' {int(tilt[i]):+d}' for i in top))
    # by the first k digits
    for k in (1, 2, 3, 4):
        g = tilt.reshape(1 << k, -1).sum(axis=1)
        P(f'    by first {k} digit(s): ' + ' '.join(f'{int(v):+d}' for v in g))
    # by the LAST prefix digits (digits 9..12)
    g = np.zeros(16, dtype=np.int64)
    for i in range(1 << F): g[i & 15] += tilt[i]
    P('    by digits 9..12 of the prefix: ' + ' '.join(f'{int(v):+d}' for v in g))
# hidden resonance: per-prefix tilt spread against the coin scale, for every B >= 14, next to (9/8)^B and its distance to Z
P('--- per-B: x_B/sqrt(2^B) | prefix-tilt sd / coin sd | (9/8)^B | distance of (9/8)^B to the nearest integer (and to Z/2)')
from fractions import Fraction as Fr
for B in range(14, BMAX + 1):
    tilt = (PRE[:, B, 0] + PRE[:, B, 3] - PRE[:, B, 1] - PRE[:, B, 2]) // 2
    r = tilt.std() / math.sqrt(2 ** (B - F))
    q = (9 / 8) ** B
    P(f'B={B:2d}  {xs[B] / math.sqrt(2 ** B):+7.3f}  {r:6.3f}  {q:10.4f}  {abs(q - round(q)):.4f}  {abs(2 * q - round(2 * q)) / 2:.4f}')
