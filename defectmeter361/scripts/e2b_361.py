#!/usr/bin/env python3
"""Build 361 E2b: uniform-phase model with K exact look-ahead steps.
Sample x uniform (large range), keep it if it sits on a side now and survives the next K real tube steps; its first K future sides are
then exact and the rest of tau is a fair-sign series. K = 0 is the independent model of e2_361.py; K -> infinity is the uniform-phase
quasi-stationary law of the real tube. usage: e2b_361.py NB N KMAX"""
import sys
import numpy as np
sys.path.insert(0, '/mnt/project-files/defectmeter361/scripts')
from lib361 import SYSD
from e2_361 import hist, tv
from e1_361 import records
NB, N, KMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
res = records(150, open('/dev/null', 'w'))
data = {'B32': res['xi*** [122224,122225] D'], 'B5': res['xi_B5* [108252,108253] D']}
for name in ('B32', 'B5'):
    S = SYSD[name]; p, q, ga = S['p'], S['q'], S['ga']; r, h, W = float(S['r']), float(S['h']), float(S['W'])
    g0, g1 = ga / p, (ga + 1) / p
    rng = np.random.default_rng(3610)
    print(f"== {name}: TV(model_K, record) with {NB} bins; record = {'xi***' if name == 'B32' else 'xi_B5*'} ({len(data[name])} certified steps)")
    hrec = hist(name, data[name], NB)
    for K in range(0, KMAX + 1):
        x = rng.uniform(0, 1e6, N); f = x - np.floor(x)
        alive = (f <= g0) | (f >= g1)
        s0 = np.where(f <= g0, -1.0, 1.0)
        tau = np.zeros(N); rk = 1.0; xx = x.copy(); s = s0.copy()
        for j in range(K + 1):
            rk *= r; tau += rk * s * h
            xx = xx * p / q; ff = xx - np.floor(xx)
            alive &= (ff <= g0) | (ff >= g1)
            s = np.where(ff <= g0, -1.0, 1.0)
        # tail after the K exact look-ahead sides: fair signs
        for j in range(200):
            rk *= r; tau += rk * h * rng.choice((-1.0, 1.0), N)
        c = np.where(s0 < 0, S['c'][-1], S['c'][1])
        D = (q * f - c - tau)[alive]
        hm = hist(name, D, NB)
        print(f"   K = {K}: kept {alive.mean():.3f}, sd {D.std():.4f}, TV to record {tv(hm, hrec):.4f}   {' '.join(f'{v:.3f}' for v in hm)}")
    print(f"   record: sd {np.std(data[name]):.4f}   {' '.join(f'{v:.3f}' for v in hrec)}")
