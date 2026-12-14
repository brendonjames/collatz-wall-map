"""Build 369: quadratic fiber sup over ALL units mu mod 3^2k and the realizable nu = mu a^-1 (a in C_k) mod 3^k, k = 2, 3 (float scan)."""
import sys, json, numpy as np
sys.path.insert(0, '/mnt/project-files/thetacouple369/scripts')
from lib339 import Dset, Cset
def tables(k, N):
    n = 2 * k; P = 3**n; th = np.arange(P * N) / N
    g = np.ones(P * N)
    for s in range(1, n + 1): g *= np.abs(2 * np.cos(np.pi * th / 3**s))
    return g, P, N
for k in (2, 3):
    N = 32; g, P, N = tables(k, N); D = Dset(2 * k); L = P * N
    best = (0, None); bestlin = (0, None); rows = []
    Ck = [int(a) for a in Cset(k)]
    for mu in range(1, P):
        if mu % 3 == 0: continue
        lin = np.zeros(L)
        for x in (mu * D) % P: lin += np.roll(g, int(x) * N)
        lv = lin.max()
        if lv > bestlin[0]: bestlin = (lv, mu)
        for a in Ck:
            nu = mu * pow(a, -1, 3**k) % 3**k
            tot = np.zeros(L)
            for x in (mu * D - 3**k * nu * D * D) % P: tot += np.roll(g, int(x) * N)
            v = tot.max()
            if v > best[0]: best = (v, (mu, nu, a))
    row = dict(k=k, linear_sup=bestlin[0], linear_rate=bestlin[0]**(1 / (2 * k)), linear_argmu=bestlin[1],
               quad_sup_realizable=best[0], quad_rate=best[0]**(1 / (2 * k)), quad_arg=best[1], per_trit=(best[0]**(1 / (2 * k)) / 4)**0.5)
    print(json.dumps(row), flush=True)
