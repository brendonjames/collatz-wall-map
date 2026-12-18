#!/usr/bin/env python3
"""Build 465 P0/E1: the drip ratio c_closed/c_open at resonant widths above 1/2 (5/9 deep), the non-resonant checks for
14/27 and 16/27 deeper, and the point sub-automaton growth on base 3/2.  Writes raw/E1_ratio.txt.
usage: ratio465.py N59 Nother"""
import sys, os, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fractions import Fraction as F
from decimal import Decimal, getcontext
getcontext().prec = 40
import tube465
N59 = int(sys.argv[1]); NO = int(sys.argv[2])
out = open(os.path.join(HERE, '..', 'raw', 'E1_ratio.txt'), 'w')
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n'); out.flush()

from point465 import point_counts

def drip(p, q, w, N, tag):
    t = time.time()
    so, a = tube465.counts(p, q, w, False, N); sc, b = tube465.counts(p, q, w, True, N)
    P(f'--- {tag}: p/q = {p}/{q}, w = {w}, N = {N}, memo {a}/{b}, {time.time() - t:.1f} s')
    rat = [Decimal(sc[n]) / Decimal(so[n]) for n in range(N + 1)]
    inc = [rat[n] - rat[n - 1] for n in range(1, N + 1)]
    for n in range(max(1, N - 9), N + 1):
        g = (inc[n - 1] / inc[n - 2]) if n >= 2 and inc[n - 2] != 0 else Decimal(0)
        P(f'  n={n}: S_open {so[n]}  S_closed {sc[n]}  ratio {rat[n]:.12f}  inc {inc[n - 1]:+.3e}  inc ratio {g:.4f}  open growth {so[n] / so[n - 1]:.5f}')
    return so, sc, rat, inc

def aitken(seq):
    a, b, c = seq[-3], seq[-2], seq[-1]
    den = (c - b) - (b - a)
    return c - (c - b) ** 2 / den if den != 0 else c

so, sc, rat, inc = drip(3, 2, F(5, 9), N59, '5/9 deep')
# increments are geometric (inc ratio settles); extrapolate with Aitken on the last three, and a second pass on the even/odd tails
ait = [aitken(rat[:n + 1]) for n in range(N59 - 6, N59 + 1)]
P('  Aitken on the ratio, last 7 depths: ' + ', '.join(f'{x:.12f}' for x in ait))
est = ait[-1]; spread = max(ait[-4:]) - min(ait[-4:])
P(f'  ESTIMATE c_closed/c_open(5/9) = {est:.10f}  (spread of the last 4 Aitken values {spread:.1e})')
# point sub-automaton at 5/9: born points are integers (top touch lands a right end on an integer)
M = 22
pc_int = [point_counts(3, 2, F(5, 9), d, M)[M] for d in range(0, 8)]
P(f'  point trees from integer starts d = 0..7, words of length {M}: {pc_int}; growth per step ~ {max(pc_int) ** (1 / M):.4f} (max) / 2w = {float(2 * F(5, 9)):.4f}')
pc_seq = point_counts(3, 2, F(5, 9), 0, 40)
P('  point tree from 0, lengths 30..40: ' + ' '.join(str(x) for x in pc_seq[30:]) + f'; ratio per step {pc_seq[40] / pc_seq[39]:.4f}, (count)^(1/40) = {pc_seq[40] ** (1 / 40):.4f}')
P(f'  predicted drip convergence factor = point growth / open growth ~ {pc_seq[40] ** (1 / 40) / (so[N59] / so[N59 - 1]):.4f}; observed increment ratio {inc[-1] / inc[-2]:.4f}')
for w, tag in [(F(14, 27), '14/27 (predicted non-resonant)'), (F(16, 27), '16/27 (predicted non-resonant)'),
               (F(9, 16), '9/16 (predicted resonant, bottom edge)'), (F(2, 3), '2/3 (predicted resonant, top edge)'),
               (F(47, 81), '47/81 (predicted resonant)'), (F(17, 27), '17/27 (predicted non-resonant)')]:
    s1, s2, r, i = drip(3, 2, w, NO, tag)
    P(f'  closed == open for every n <= {NO}: {s1 == s2}')
