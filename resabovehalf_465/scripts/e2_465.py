#!/usr/bin/env python3
"""Build 465 E2: the point-only branching automaton at width 1/2 on ratios 5/4 and 9/8 (and 3/2, 7/4 for contrast).
Claim (proved in build465.md): with p odd, q even, w = 1/2, a NON-integer point has exactly q/2 surviving children, all
non-integer; an integer point has q/2 + 1, exactly one of them an integer.  So a non-integer point carries (q/2)^m words of
length m, and an integer point carries 1 + (q/2) + ... + (q/2)^m.  rho_pt = q/2.
Checks it by brute enumeration over many exact starting points, then compares rho_pt with the open growth and the drip's
increment ratio (predicted to settle at rho_pt / open growth = q/p).  Writes raw/E2_points.txt."""
import sys, os, time, random
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fractions import Fraction as F
from point465 import point_counts
import tube465
out = open(os.path.join(HERE, '..', 'raw', 'E2_points.txt'), 'w')
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n'); out.flush()
random.seed(465)
W = F(1, 2)
for (p, q, M) in [(5, 4, 12), (9, 8, 7), (7, 4, 12), (3, 2, 30)]:
    h = q // 2
    pts = [F(-1, 2)] + [F(random.randrange(-50, 50), 2 * q ** random.randrange(0, 4)) for _ in range(60)]
    bad = 0; nonint = 0; ints = 0
    for d in pts:
        pc = point_counts(p, q, W, d, M)
        if d.denominator == 1:
            ints += 1; want = [sum(h ** j for j in range(m + 1)) for m in range(M + 1)]
        else:
            nonint += 1; want = [h ** m for m in range(M + 1)]
        bad += (pc != want)
    P(f'{p}/{q}: point trees for {nonint} non-integer and {ints} integer exact starts, lengths 0..{M}: mismatches with the formula = {bad}')
    pc = point_counts(p, q, W, F(-1, 2), M)
    P(f'   the born point -1/2 (bottom edge 0 read with e = q/2): counts {pc[:8]}... rho_pt = {h}')
# drips at w = 1/2: increment ratio vs the predicted q/p
for (p, q, N) in [(5, 4, 14), (9, 8, 8), (7, 4, 11)]:
    t = time.time()
    so, _ = tube465.counts(p, q, W, False, N); sc, _ = tube465.counts(p, q, W, True, N)
    rat = [sc[n] / so[n] for n in range(N + 1)]; inc = [rat[n] - rat[n - 1] for n in range(1, N + 1)]
    P(f'{p}/{q} drip to N = {N} ({time.time() - t:.1f} s): ratio {rat[N]:.6f}; open growth {so[N] / so[N - 1]:.4f} vs rho_pt {q // 2}')
    P('   last increment ratios: ' + ', '.join(f'{inc[i] / inc[i - 1]:.4f}' for i in range(max(1, N - 6), N) if inc[i - 1]) + f'   (predicted limit q/p = {q / p:.4f})')
    lim = rat[N] + inc[-1] * (q / p) / (1 - q / p)
    P(f'   geometric-tail estimate with factor q/p: {lim:.5f}')
