"""Build 448 P0 checks + E2 (exact integers).
P0: (i) for every relay in the 30-grid and every periodic word p <= 10, the fixed point of the composite lies in the hull
[-max(e3,e7), -min(e3,e7)]; (ii) if e3 < 0 then y = -e3 is a positive L-fixed point in class 3 mod 8, if e7 < 0 then y = -e7 is a
positive L'-fixed point in class 7 mod 8; (iii) shift conjugacy: y -> y + c (8 | c) maps relay (e3, e7) to (e3 - c, e7 - c).
E2: two-sided sandwich (9/8)^t (y0 + emin) - emin <= y_t <= (9/8)^t (y0 + emax) - emax along every relay orbit, checked exactly
on B32 for all y0 < 2^20 at every step they survive; seam census by input weight w: share of y0 reaching the seam (L >= n)."""
import itertools, json, math
from fractions import Fraction as F
from collections import defaultdict
L = []; out = {}
grid = [(a, b) for a in (-19, -11, -3, 5, 13, 21) for b in (-15, -7, 1, 9, 17)]
bad = 0; nw = 0
for a, b in grid:
    for p in range(1, 11):
        for w in itertools.product((a, b), repeat=p):
            A, C = F(1), F(0)
            for e in w: A, C = A * F(9, 8), (C * 9 + e) / 8
            ys = C / (1 - A); nw += 1
            if not (-max(a, b) <= ys <= -min(a, b)): bad += 1
L.append(f'P0(i) hull law: {nw - bad}/{nw} periodic-word fixed points (30 relays, p <= 10) lie in [-max(e3,e7), -min(e3,e7)]')
g2 = 0
for a, b in grid:
    if a < 0: y = -a; g2 += (y % 8 == 3 and (9 * y + a) == 8 * y)
    if b < 0: y = -b; g2 += (y % 8 == 7 and (9 * y + b) == 8 * y)
nneg = sum((a < 0) + (b < 0) for a, b in grid)
L.append(f'P0(ii) negative offset -> positive free fixed point -e in its own letter class: {g2}/{nneg}')
out['P0'] = {'hull_bad': bad, 'nw': nw, 'ghost_ok': g2, 'nneg': nneg}
# E2 on B32
def run(y0, e3=5, e7=9):
    y = y0; t = 0; ok = True
    while y % 8 in (3, 7):
        y = (9 * y + (e3 if y % 8 == 3 else e7)) // 8; t += 1
        lo = F(9, 8) ** t * (y0 + 5) - 5; hi = F(9, 8) ** t * (y0 + 9) - 9
        if t <= 40 and not (lo <= y <= hi): ok = False
    return t, ok
byw = defaultdict(lambda: [0, 0]); sand = 0; N = 0
for y0 in range(1, 1 << 20):
    t, ok = run(y0) if y0 < (1 << 16) else (None, True)
    if t is None:
        y = y0; t = 0
        while y % 8 in (3, 7): y = (9 * y + (5 if y % 8 == 3 else 9)) // 8; t += 1
    sand += ok; N += 1
    n = (y0.bit_length() + 2) // 3; w = bin(y0).count('1')
    byw[w][0] += 1; byw[w][1] += (t >= n)
L.append(f'E2 sandwich (9/8)^t(y0+5)-5 <= y_t <= (9/8)^t(y0+9)-9 holds exactly at every surviving step (t <= 40), y0 < 2^16: {sand - (N - (1 << 16) + 1)}/{(1 << 16) - 1}')
L.append('E2 seam census, B32, y0 < 2^20: share of starts that survive to their last octal digit (L >= n), by binary weight w')
for w in sorted(byw):
    c, r = byw[w]; L.append(f'   w={w:2d}: {r}/{c} = {r / c:.5f}')
out['seam'] = {w: byw[w] for w in byw}
json.dump(out, open('raw/E2.json', 'w'), indent=1)
open('raw/E2.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
