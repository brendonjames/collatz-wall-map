#!/usr/bin/env python3
"""Build 362 E1 LP: exact strictly-positive dependency among the halving-seed rows a_x = counts(2^W x) - counts(x), x = 1..X.
If lambda > 0 (every x) with sum lambda_x a_x = 0 exactly, then any weights w with Psi(x) <= Psi(2^W x) for all x <= X have
a_x . w = 0 for all those x (a positive sum of non-negative terms is 0); with rank(a) = B^r - B^(r-1) that forces Psi == 0.
Exact rational simplex (smallest-index pivoting, so it cannot cycle): maximise t subject to lambda_x >= t, sum lambda a = 0, sum lambda = 1.
usage: lp362.py B r W X"""
import sys
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/invariance323/scripts')
from invariance323 import diffrow

def simplex_max(A, b, c):
    """max c.z, A z = b, z >= 0 (exact). Returns (value, z) or None if infeasible."""
    m, n = len(A), len(A[0])
    A = [row[:] for row in A]; b = b[:]
    for i in range(m):
        if b[i] < 0: A[i] = [-v for v in A[i]]; b[i] = -b[i]
    # tableau with artificials n..n+m-1
    T = [A[i] + [F(1) if j == i else F(0) for j in range(m)] + [b[i]] for i in range(m)]
    basis = [n + i for i in range(m)]
    def pivot(r, col):
        pv = T[r][col]; T[r] = [v / pv for v in T[r]]
        for i in range(m):
            if i != r and T[i][col] != 0:
                f = T[i][col]; T[i] = [a - f * bb for a, bb in zip(T[i], T[r])]
        basis[r] = col
    def run(obj, allowed):
        while True:
            # reduced costs: obj_j - sum obj_B * T[:, j]
            cb = [obj[basis[i]] for i in range(m)]
            enter = None
            for j in allowed:
                rc = obj[j] - sum(cb[i] * T[i][j] for i in range(m))
                if rc > 0: enter = j; break
            if enter is None: return
            best = None
            for i in range(m):
                if T[i][enter] > 0:
                    ratio = T[i][-1] / T[i][enter]
                    if best is None or ratio < best[0] or (ratio == best[0] and basis[i] < basis[best[1]]): best = (ratio, i)
            if best is None: raise RuntimeError('unbounded')
            pivot(best[1], enter)
    N = n + m
    obj1 = [F(0)] * n + [F(-1)] * m
    run(obj1, list(range(N)))
    if any(T[i][-1] != 0 for i in range(m) if basis[i] >= n): return None
    # drive artificials out where possible
    for i in range(m):
        if basis[i] >= n:
            for j in range(n):
                if T[i][j] != 0: pivot(i, j); break
    obj2 = list(c) + [F(0)] * m
    run(obj2, list(range(n)))
    z = [F(0)] * n
    for i in range(m):
        if basis[i] < n: z[basis[i]] = T[i][-1]
    return sum(c[j] * z[j] for j in range(n)), z

def certificate(B, r, W, X):
    rows = [diffrow(2 ** W * x, x, B, r) for x in range(1, X + 1)]
    cols = sorted({k for rw in rows for k in rw})
    # independent coordinates: pivot columns of the row matrix (exact elimination)
    M = [[F(rw.get(k, 0)) for k in cols] for rw in rows]
    piv = []; R = [row[:] for row in M]; rk = 0
    for j in range(len(cols)):
        p = next((i for i in range(rk, len(R)) if R[i][j] != 0), None)
        if p is None: continue
        R[rk], R[p] = R[p], R[rk]
        for i in range(len(R)):
            if i != rk and R[i][j] != 0:
                f = R[i][j] / R[rk][j]; R[i] = [a - f * bb for a, bb in zip(R[i], R[rk])]
        piv.append(j); rk += 1
    target = B ** r - B ** (r - 1)
    # LP in variables s_x (X of them) and t:  sum_x (s_x + t) a_x[piv] = 0, sum (s_x + t) = 1, maximise t
    A = []; bvec = []
    for j in piv:
        col = [M[i][j] for i in range(X)]
        A.append(col + [sum(col)]); bvec.append(F(0))
    A.append([F(1)] * X + [F(X)]); bvec.append(F(1))
    c = [F(0)] * X + [F(1)]
    res = simplex_max(A, bvec, c)
    if res is None: return dict(rank=rk, target=target, t=None)
    t, z = res
    lam = [z[i] + z[X] for i in range(X)]
    # exact check in ALL raw coordinates
    tot = {}
    for l, rw in zip(lam, rows):
        for k, v in rw.items(): tot[k] = tot.get(k, 0) + l * v
    zero = all(v == 0 for v in tot.values())
    return dict(rank=rk, target=target, t=t, minlam=min(lam), zero=zero, lam=lam)

if __name__ == '__main__':
    B, r, W, X = map(int, sys.argv[1:5])
    d = certificate(B, r, W, X)
    if d['t'] is None:
        print(f"B={B} r={r} W={W} X={X}: rank {d['rank']}/{d['target']}, LP infeasible"); sys.exit()
    lam = d['lam']; den = 1
    import math
    for l in lam: den = den * l.denominator // math.gcd(den, l.denominator)
    ints = [int(l * den) for l in lam]
    g = 0
    for v in ints: g = math.gcd(g, v)
    ints = [v // g for v in ints]
    print(f"B={B} r={r} W={W} X={X}: rank {d['rank']}/{d['target']}; max t = {d['t']} ({'STRICTLY POSITIVE certificate' if d['t'] > 0 else 'no strictly positive dependency on this row set'});"
          f" exact sum lambda_x a_x = 0 in all window coordinates: {d['zero']}; integer weights lambda_x (x = 1..{X}): min {min(ints)}, max {max(ints)}, sum {sum(ints)}")
    if d['t'] > 0 and X <= 40: print("   lambda =", ints)
