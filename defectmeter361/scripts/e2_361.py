#!/usr/bin/env python3
"""Build 361 E2: the stationary density of the defect D on (-W, W).
Model (uniform phase, independent future): D = V - r*tau, V uniform on [-W/2, W/2], tau = sum_{k>=1} r^k s_k h with fair signs.
  (Derivation: on side s, D = q*frac - c_s - tau_t and tau_t = r (s h + tau_(t+1)); q*frac - c_s + r s h is uniform on an
   interval of length W centred at 0 for either side, and tau_(t+1) has the fair-sign series law.)
Data: D_t along xi***, xi**, xi_B5* (published digits) and pooled long survivors of fresh cells (exact tube pieces).
usage: e2_361.py NB NMC"""
import sys, math, random
import numpy as np
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/defectmeter361/scripts')
from lib361 import SYSD, Tube
from e1_361 import orbit, defects, records


def model(name, nb, n):
    S = SYSD[name]; r, h, W = float(S['r']), float(S['h']), float(S['W'])
    rng = np.random.default_rng(361)
    tau = np.zeros(n); rk = 1.0
    for k in range(1, 200):
        rk *= r; tau += rk * h * rng.choice((-1.0, 1.0), n)
    D = rng.uniform(-W / 2, W / 2, n) - r * tau
    hist, _ = np.histogram(D, bins=nb, range=(-W, W))
    return hist / n

def hist(name, D, nb):
    W = float(SYSD[name]['W'])
    h, _ = np.histogram(np.array(D), bins=nb, range=(-W, W))
    return h / max(1, len(D))

def pooled(name, cells, H, t0, margin):
    S = SYSD[name]; q = S['q']; out = []
    for c in cells:
        T = Tube(name, F(c, q), F(c + 1, q))
        if T.run(H) is not None: continue
        for a, b, it, ln in T.P[:: max(1, len(T.P) // 4)]:
            x = F(a + b, 2 * T.den) * S['r'] ** T.t
            xi = q * x
            sides, fr = orbit(name, xi.numerator, xi.denominator, T.t + 1)
            D = defects(name, sides, fr, margin)
            out.extend(D[t0:])
    return out

def tv(a, b): return 0.5 * float(np.abs(np.array(a) - np.array(b)).sum())

if __name__ == '__main__':
    NB, NMC = int(sys.argv[1]), int(sys.argv[2])
    res = records(150, open('/dev/null', 'w'))
    sets = {'B32': {}, 'B5': {}}
    sets['B32']['xi***'] = res['xi*** [122224,122225] D']
    sets['B32']['xi**'] = res['xi** [4171,4172] D']
    sets['B5']['xi_B5*'] = res['xi_B5* [108252,108253] D']
    rnd = random.Random(361)
    sets['B32']['pooled fresh cells'] = pooled('B32', [670, 4171] + [rnd.randrange(6, 5000) for _ in range(150)], 260, 30, 60)
    sets['B5']['pooled fresh cells'] = pooled('B5', [rnd.randrange(4, 5000) for _ in range(300)], 260, 30, 60)
    for name in ('B32', 'B5'):
        S = SYSD[name]; W = float(S['W'])
        mdl = model(name, NB, NMC)
        print(f"== {name}: D on (-{S['W']}, {S['W']}) in {NB} bins (fractions)")
        print(f"   model (uniform phase, fair future): {' '.join(f'{v:.4f}' for v in mdl)}")
        for k, D in sets[name].items():
            hh = hist(name, D, NB)
            print(f"   {k:20s} n = {len(D):6d}: {' '.join(f'{v:.4f}' for v in hh)}   TV to model {tv(hh, mdl):.4f}")
            print(f"   {'':20s} mean {np.mean(D):+.4f}, sd {np.std(D):.4f} (model sd {math.sqrt(W ** 2 / 12 + float(S['r']) ** 2 * float(S['h']) ** 2 * (float(S['r']) ** 2) / (1 - float(S['r']) ** 2)):.4f}), min |D| {np.min(np.abs(D)):.2e}")
        ks = list(sets[name])
        for i in range(len(ks)):
            for j in range(i + 1, len(ks)):
                print(f"   TV({ks[i]}, {ks[j]}) = {tv(hist(name, sets[name][ks[i]], NB), hist(name, sets[name][ks[j]], NB)):.4f}")
