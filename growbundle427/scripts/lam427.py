#!/usr/bin/env python3
"""lam427.py -- E1: top-grouping eigenvalue floors lambda(j, s) for j = 1..7 (406's lam406 extended; same matrix).
C_mu'(y, y') = prod_{i<s} cos(pi mu' (y - y') 3^i / 3^s), y, y' in D_j; lambda(j, s) = min over units mu' mod 3^s of lambda_min(C).
lambda(j, s) is a lower bound for every r >= s (406, PROVED: top-s-factor monotonicity).
Certification: |lambda_true - lambda_float| <= ||C_true - C_float||_2 + backward error <= n * 1e-13 + n * 2^j * 1e-15 (Weyl);
we report  lambda_cert = lambda_float - 1e-9  (far above that slack for n <= 128).
usage: lam427.py OUT"""
import sys, json, numpy as np, time
sys.dont_write_bytecode = True
def Dset(n): return np.array([sum(3**i for i in range(n) if m >> i & 1) for m in range(1 << n)])
o = open(sys.argv[1], 'w')
def say(s): print(s, flush=True); o.write(s + '\n'); o.flush()
res = {}
say('j  s   lambda_cert(j,s)   argmin mu\'   units    secs')
for j in range(1, 8):
    Y = Dset(j); d = Y[:, None] - Y[None, :]
    for s in range(j, j + 3):
        t0 = time.time(); mus = np.array([m for m in range(1, 3**s) if m % 3]); best = (9.0, None)
        ch = max(1, 200000 // (len(Y) ** 2 // 16 + 1))
        for c0 in range(0, len(mus), ch):
            mu = mus[c0:c0 + ch]; C = np.ones((len(mu),) + d.shape)
            for i in range(s): C *= np.cos(np.pi * ((mu[:, None, None] * d[None] * 3**i) % (2 * 3**s)) / 3**s)
            ev = np.linalg.eigvalsh(C)[:, 0]; i0 = int(np.argmin(ev))
            if ev[i0] < best[0]: best = (float(ev[i0]), int(mu[i0]))
        lc = best[0] - 1e-9; res[f'{j},{s}'] = dict(lam=lc, mu=best[1])
        say(f'{j}  {s:2d}   {lc:.8f}        {best[1]:>8d}   {len(mus):6d}   {time.time() - t0:.1f}')
say('ratios lambda(j+1, s=j+1)/lambda(j, s=j): ' + ', '.join(f'{res[f"{j+1},{j+1}"]["lam"] / res[f"{j},{j}"]["lam"]:.4f}' for j in range(1, 7)))
json.dump(res, open(sys.argv[1].replace('.txt', '.json'), 'w'), indent=1)
