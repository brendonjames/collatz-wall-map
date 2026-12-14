#!/usr/bin/env python3
"""Build 361 E2c: pooled fresh-cell survivors (thousands of steps of many phantoms) against the K = 6 look-ahead model."""
import sys, random
import numpy as np
sys.path.insert(0, '/mnt/project-files/defectmeter361/scripts')
from lib361 import SYSD
from e2_361 import pooled, hist, tv
rnd = random.Random(3612)
for name, cells in (('B32', [rnd.randrange(6, 5000) for _ in range(120)]), ('B5', [rnd.randrange(4, 5000) for _ in range(200)])):
    S = SYSD[name]; p, q, ga = S['p'], S['q'], S['ga']; r, h = float(S['r']), float(S['h']); g0, g1 = ga / p, (ga + 1) / p
    D = pooled(name, cells, 260, 30, 60)
    rng = np.random.default_rng(7); N = 1000000; K = 6
    x = rng.uniform(0, 1e6, N); f = x - np.floor(x); alive = (f <= g0) | (f >= g1); s0 = np.where(f <= g0, -1.0, 1.0)
    tau = np.zeros(N); rk = 1.0; xx = x.copy(); s = s0.copy()
    for j in range(K + 1):
        rk *= r; tau += rk * s * h; xx = xx * p / q; ff = xx - np.floor(xx); alive &= (ff <= g0) | (ff >= g1); s = np.where(ff <= g0, -1.0, 1.0)
    for j in range(200):
        rk *= r; tau += rk * h * rng.choice((-1.0, 1.0), N)
    c = np.where(s0 < 0, S['c'][-1], S['c'][1]); Dm = (q * f - c - tau)[alive]
    print(f"{name}: pooled survivors of {len(cells)} fresh cells, n = {len(D)}; TV(pooled, look-ahead K = 6 model) = {tv(hist(name, D, 16), hist(name, Dm, 16)):.4f}")
    nb = 16; hh = hist(name, D, nb); W = float(S['W'])
    print(f"   pooled density at the two central bins {(hh[7] + hh[8]) / 2 / (2 * W / nb):.4f}, peak bin density {hh.max() / (2 * W / nb):.4f}")
