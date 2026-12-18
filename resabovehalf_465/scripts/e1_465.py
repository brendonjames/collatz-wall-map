#!/usr/bin/env python3
"""Build 465 E1: resonance classification on base 3/2 for 1/2 < w <= 2/3 (plus the 439 widths below 1/2 as a regression).
For every width of the form m/(2^a 3^b) with small denominator, plus generic widths, run the exact class counter open and closed
to depth N and compare 'closed ever beats open' with the touch-chain predictor.  Writes raw/E1_classify.txt."""
import sys, os, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fractions import Fraction as F
import tube465, predict465
N = int(sys.argv[1]) if len(sys.argv) > 1 else 18
out = open(os.path.join(HERE, '..', 'raw', 'E1_classify.txt'), 'w')
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')
dens = sorted({2 ** a * 3 ** b for a in range(0, 8) for b in range(0, 6) if 2 ** a * 3 ** b <= 256})
ws = set()
for d in dens:
    for m in range(1, d):
        w = F(m, d)
        if F(1, 2) < w <= F(2, 3): ws.add(w)
generic = [F(11, 20), F(13, 25), F(14, 25), F(3, 5), F(4, 7), F(7, 13), F(13, 21), F(5, 9) + F(1, 10 ** 6), F(9, 16) - F(1, 10 ** 6), F(2, 3) - F(1, 10 ** 6)]
below = [F(13, 27), F(35, 81), F(4, 9), F(2, 5), F(12, 25), F(3, 8), F(7, 18), F(1, 2)]
ws = sorted(ws) + generic + below
P(f'E1 resonance classification, base 3/2, depth N = {N}; {len(ws)} widths')
P('w | kind | predicted | observed(closed>open for some n<=N) | first n with closed>open | S_open(N) S_closed(N) ratio | chain')
agree = 0; t0 = time.time(); rows = []
for w in ws:
    pr, k, path = predict465.predict(w)
    so, _ = tube465.counts(3, 2, w, False, N); sc, _ = tube465.counts(3, 2, w, True, N)
    diff = [n for n in range(N + 1) if sc[n] != so[n]]
    obs = bool(diff); agree += (obs == pr)
    first = diff[0] if diff else '-'
    P(f'{w} | {k} | {pr} | {obs} | {first} | {so[N]} {sc[N]} {sc[N] / so[N]:.5f} | ' + ' -> '.join(str(x) for x in path))
P(f'agreement {agree}/{len(ws)}; resonant widths seen: ' + ', '.join(str(w) for w in ws if predict465.predict(w)[0]))
P(f'wall {time.time() - t0:.1f} s')
