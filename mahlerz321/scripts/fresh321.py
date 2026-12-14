# P0.2: fresh-birth pruning for the half-open [0,1/2) tube. For x = 3y/2 with y allowed at t = 0 (frac y < 1/2), x's orbit is
# y's orbit shifted by one step, so depth(x-piece) = depth(y-piece) - 1 exactly. Only x = 3y/2 with frac y in [1/2, 1), i.e.
# x in [3m/2 + 3/4, 3m/2 + 3/2), is "fresh". Check: split every cell [k, k+1/2), k = 2..600, at the fresh/non-fresh boundaries,
# run each sub-piece exactly (generic open/closed-flag engine), and compare non-fresh sub-pieces with their y-preimages.
import sys; sys.path.insert(0, '/mnt/project-files/mahlerz321/scripts')
from zcheck321 import inter
from fractions import Fraction as F
import math
def depth_piece(p, closed=False, cap=300):
    P = [p]; t = 0
    while P and t < cap:
        Q = []
        for q in P:
            for n in range(math.floor(q[0]) - 1, math.floor(q[2]) + 2):
                r = inter(q, F(n), False, F(n) + F(1, 2), not closed)
                if r: Q.append(r)
        if not Q: return t
        P = [(a * F(3, 2), ao, b * F(3, 2), bo) for a, ao, b, bo in Q]; t += 1
    return t
checked = ok = 0; fresh_best = {}; rows = []
for k in range(2, 601):
    a, b = F(k), F(k) + F(1, 2)
    ya, yb = a * F(2, 3), b * F(2, 3)
    # cut points in y: integers m and m + 1/2 inside (ya, yb)
    cuts = sorted({F(m) for m in range(math.floor(ya), math.floor(yb) + 2)} | {F(m) + F(1, 2) for m in range(math.floor(ya), math.floor(yb) + 2)})
    pts = [ya] + [c for c in cuts if ya < c < yb] + [yb]
    for lo, hi in zip(pts, pts[1:]):
        fresh = (lo - math.floor(lo)) >= F(1, 2)
        xp = (lo * F(3, 2), False, hi * F(3, 2), True)
        dx = depth_piece(xp)
        if not fresh:
            dy = depth_piece((lo, False, hi, True)); checked += 1; ok += (dx == dy - 1)
        else:
            fresh_best[k] = max(fresh_best.get(k, 0), dx)
print(f'non-fresh sub-pieces checked: {checked}, depth(x) = depth(3x/2 preimage) - 1 in {ok} of them')
# record holders on [2, 600]: are they all fresh?
best = 0; recs = []
for k in range(2, 601):
    d = depth_piece((F(k), False, F(k) + F(1, 2), True))
    if d > best: best = d; recs.append((k, d, fresh_best.get(k, 0) == d))
print('records (k, depth, set by the fresh part):', recs)
