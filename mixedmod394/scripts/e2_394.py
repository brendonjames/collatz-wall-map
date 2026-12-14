#!/usr/bin/env python3
"""e2_394.py -- can a radius-2 cyclic base-3 window functional beat S3 on Z/(3^L - 1)?
psi(X) = sum_i w[d_i][d_(i+1 mod L)] on the L trits of the representative in [1, M] (M = 3^L - 1, the zero class = 22..2).
(A) best weight lower bound: maximise min over the orbit O = {2^n mod M, n >= 9} of psi, subject to psi(X) <= minweight(X) = S3(X)
    for every X (P0.2), radius 1 and radius 2.  Then: maximise sum_X psi subject to the same, and test whether psi == S3.
(B) separation at weight w: psi >= 0 on {S3 <= w} (exactly the residues reachable by C3 numbers of weight <= w, P0.2), psi <= -1 on O.
Solved with scipy HiGHS, then every reported optimum is re-checked in exact rationals; infeasibility is certified exactly by an orbit
point with S3 <= w.  usage: e2_394.py OUTDIR L1,L2"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/mixedmod394/scripts')
import numpy as np
from fractions import Fraction as F
from scipy.optimize import linprog
from lib394 import trits, S3, v2, rep

o = open(sys.argv[1] + '/E2_window_lp.txt', 'w')
def w_(x=''): o.write(x + '\n'); print(x, flush=True)

def feats(X, L, r):
    d = trits(X, L); f = np.zeros(3 ** r)
    for i in range(L):
        idx = 0
        for j in range(r): idx = idx * 3 + d[(i + j) % L]
        f[idx] += 1
    return f

for L in map(int, sys.argv[2].split(',')):
    M = 3 ** L - 1; v = v2(M)
    xs = list(range(1, M + 1)); s3 = np.array([S3(x) for x in xs], dtype=float)
    x0 = pow(2, max(9, v), M); Oset = set(); x = x0
    while x not in Oset: Oset.add(x); x = (2 * x) % M                  # the full cycle (n >= v is periodic)
    O = sorted(y or M for y in Oset)
    mo = min(S3(x) for x in O)
    w_(f'== L = {L}: M = {M}, orbit of 2^n (n >= 9) has {len(O)} residues, min S3 on it = {mo}')
    for r in (1, 2):
        Fm = np.array([feats(x, L, r) for x in xs]); FO = np.array([feats(x, L, r) for x in O]); nv = 3 ** r
        rk = np.linalg.matrix_rank(Fm)
        w_(f'   radius {r}: feature rank {rk} of {nv}; functions that vanish identically form a {nv - rk}-dim space'
           f' (telescoping terms f(a) - f(b) on windows ab: {3 - 1 if r == 2 else 0} dims)')
        # (A) max t: t <= psi(o) for o in O ; psi(X) <= S3(X)
        c = np.zeros(nv + 1); c[-1] = -1
        A = np.vstack([np.hstack([Fm, np.zeros((len(xs), 1))]), np.hstack([-FO, np.ones((len(O), 1))])])
        b = np.concatenate([s3, np.zeros(len(O))])
        res = linprog(c, A_ub=A, b_ub=b, bounds=[(None, None)] * (nv + 1), method='highs')
        wts = [F(x).limit_denominator(1000) for x in res.x[:nv]]
        psi = lambda X: sum(wt * int(fv) for wt, fv in zip(wts, feats(X, L, r)))
        ok = all(psi(x) <= S3(x) for x in xs)
        w_(f'   radius {r}: (A) best min over orbit of a valid lower bound = {-res.fun:.6f} (min S3 on orbit {mo}); rational weights valid exactly: {ok}, value {min(psi(x) for x in O)}')
        # uniqueness: maximise sum psi
        res2 = linprog(-Fm.sum(axis=0), A_ub=Fm, b_ub=s3, bounds=[(None, None)] * nv, method='highs')
        wts2 = [F(x).limit_denominator(1000) for x in res2.x]
        eq = all(sum(wt * int(fv) for wt, fv in zip(wts2, feats(x, L, r))) == S3(x) for x in xs)
        w_(f'      maximal valid psi: weights {[str(x) for x in wts2]}; psi == S3 on all {M} residues: {eq}')
        # (B) separation thresholds
        feas = []
        for wt in range(0, 2 * L + 1):
            R = [i for i, x in enumerate(xs) if s3[i] <= wt]
            if any(S3(x) <= wt for x in O): feas.append('x'); continue          # exact: an orbit point is reachable
            A2 = np.vstack([-Fm[R], FO]); b2 = np.concatenate([np.zeros(len(R)), -np.ones(len(O))])
            rr = linprog(np.zeros(nv), A_ub=A2, b_ub=b2, bounds=[(None, None)] * nv, method='highs')
            feas.append('S' if rr.status == 0 else '?')
        w_(f'      (B) separation at weight w = 0..{2 * L}: ' + ''.join(feas) + '   (S separable, x impossible: an orbit point has S3 <= w)')
o.close()
