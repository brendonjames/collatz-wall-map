#!/usr/bin/env python3
"""p0_426.py -- Build 426 P0: the all-ones adversary beta = -1/2 = 111...1 (base 3).
  V_m(beta) = sum_{A in C_m} |G_m(beta A^-1 mod 3^m)|,  C_m = {1 + sum_{i>=1} e_i 3^i, e_i in {0,1}},
  |G_m(x)| = prod_{t=1..m} |2 cos(pi x / 3^t)|.
  For beta = -1/2 the ridge depth of a base is d(a) = v3(beta^2 - 4a^4) = v3(2a + 1) (proved below), i.e. the length of the
  opening run of 1-trits of a.  Mass split by exact depth d = 1..m, the spine a = (3^j - 1)/2, and a check against 339's
  global V_m (exact discrete-log transform) for m <= 14.
  usage: p0_426.py OUT [MMAX]"""
import sys, os, math, json
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/thetaridge403/scripts')
import numpy as np
from lib339 import Cset, Gabs, Vexact
o = open(sys.argv[1], 'w'); MMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 18
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
def v3(x):
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
w('== P0.1 depth formula for beta = -1/2 (PROVED + checked)')
w('   beta^2 - 4a^4 = (1 - 16 a^4)/4 = (1 - 2a)(1 + 2a)(1 + 4a^2)/4.  For a = 1 mod 3: 1 - 2a = 2, 1 + 4a^2 = 2 (mod 3), so')
w('   v3(beta^2 - 4a^4) = v3(1 + 2a), and 1 + 2a = 0 mod 3^d  <=>  a = -1/2 = 11..1 (d ones) mod 3^d.')
bad = 0; nchk = 0
for m in range(2, 12):
    M = 3 ** m; beta = (M - 1) // 2
    for a in Cset(m):
        a = int(a); d1 = min(v3((beta * beta - 4 * pow(a, 4, M)) % M) if (beta * beta - 4 * pow(a, 4, M)) % M else m, m)
        s = 0; x = a
        while s < m and x % 3 == 1: s += 1; x //= 3
        nchk += 1; bad += (d1 != s)
w(f'   checked on every base for m = 2..11: {nchk} bases, {bad} mismatches')
w('   counting: #{exact depth d} = 2^(m-1-d) for 1 <= d < m, and 1 base (the all-ones spine) at d = m.')
w()
w('== P0.2 exact V_m(-1/2) and mass split by exact depth (float64 sums of exact-reduced products)')
res = {}
for m in range(1, MMAX + 1):
    M = 3 ** m; beta = (M - 1) // 2
    C = Cset(m).astype(np.int64)
    inv = np.array([pow(int(a), -1, M) for a in C], dtype=object)
    x = np.array([int(beta * int(v) % M) for v in inv], dtype=np.float64)
    g = Gabs(x, m)
    # depth of each base = opening run of 1-trits
    dep = np.zeros(len(C), dtype=np.int64); y = C.copy(); alive = np.ones(len(C), dtype=bool)
    for t in range(m):
        one = alive & (y % 3 == 1); dep += one; alive = one; y //= 3
    V = float(g.sum()); split = {int(d): float(g[dep == d].sum()) for d in range(1, m + 1)}
    cnt = {int(d): int((dep == d).sum()) for d in range(1, m + 1)}
    spine = float(g[dep == m].sum())
    res[m] = dict(V=V, split=split, count=cnt, spine=spine)
    glob = ''
    if m <= 14:
        Vg, bg, _ = Vexact(m); glob = f'  global V_m = {Vg:.4f} (beta {bg}); share {V / Vg:.4f}'
    top = sorted(split.items(), key=lambda kv: -kv[1])[:3]
    w(f'   m = {m:2d}: V_m(-1/2) = {V:.6f}  V^(1/m) = {V ** (1 / m):.6f}  per trit sqrt(V^(1/m)/4) = {math.sqrt(V ** (1 / m) / 4):.6f}{glob}')
    w(f'          mass by depth (share): ' + ', '.join(f'd{d}:{split[d] / V:.4f}' for d in range(1, m + 1)))
    w(f'          spine a = (3^{m}-1)/2 alone: {spine:.4f} = {spine / V:.4f} of V_m; heaviest depths: {[(d, round(v / V, 4)) for d, v in top]}')
w()
w('== P0.3 growth ratios V_m / V_(m-1)')
for m in range(2, MMAX + 1): w(f'   m = {m:2d}: {res[m]["V"] / res[m - 1]["V"]:.6f}')
json.dump(res, open(sys.argv[1].replace('.txt', '.json'), 'w'), indent=1)
o.close()
