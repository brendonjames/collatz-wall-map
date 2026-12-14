"""Build 406 E1: certified floor of the low-grouping bundle factor
   Q_j(phi, mu) = sum_{b in D_j} P_j(phi - mu b / 3^j),   P_j(x) = prod_{i<j} 4 cos^2(pi 3^i x) = |sum_{y in D_j} e(y x)|^2,
over all real phi and every unit mu mod 3^j.  Q_j > 0 everywhere (PROVED in build406.md: zeros of P_j are x = odd/(2*3^i), i < j, whose pairwise
differences have 3-part of denominator at most 3^(j-1), but consecutive sample points differ by mu/3^j).  Here: the certified value of min Q_j by
branch-and-bound with a rigorous interval enclosure of cos^2 on short intervals (endpoint values, 0 if the interval holds a half-integer, 1 if it holds
an integer; float slack 1e-12 per factor), plus the float max of Q_j.  Then an mpmath.iv spot enclosure at the minimizer."""
import numpy as np, json, os, mpmath
from mpmath import iv
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../raw/')
out = open(R + 'E1_Qmin.txt', 'w')
def say(s): print(s, flush=True); out.write(s + '\n')
def Dset(n): return [sum(3**i for i in range(n) if m >> i & 1) for m in range(1 << n)]
def Qf(phi, mu, j):
    q = np.zeros_like(phi)
    for b in Dset(j):
        p = np.ones_like(phi)
        for i in range(j): p *= 4 * np.cos(np.pi * 3**i * (phi - mu * b / 3**j))**2
        q += p
    return q
def cos2_iv(a, b):
    fa = np.cos(np.pi * a)**2; fb = np.cos(np.pi * b)**2
    lo = np.minimum(fa, fb); hi = np.maximum(fa, fb)
    half = np.floor(a - 0.5) != np.floor(b - 0.5); integ = np.floor(a) != np.floor(b)
    lo = np.where(half, 0.0, lo); hi = np.where(integ, 1.0, hi)
    return np.maximum(lo - 1e-12, 0), hi + 1e-12
def Qlo(a, b, mu, j):
    s = np.zeros_like(a)
    for bb in Dset(j):
        p = np.ones_like(a)
        for i in range(j):
            lo, _ = cos2_iv(3**i * (a - mu * bb / 3**j), 3**i * (b - mu * bb / 3**j)); p *= 4 * lo
        s += p
    return s
res = {}
say('j  units  float min Q_j (grid 3^(j+7))  certified lower bound  float max Q_j   2^j*4^j   minimizer (phi, mu)   cells refined')
for j in range(1, 5):
    M = 3**j; grid = np.arange(3**(j + 7)) / 3**(j + 7)
    fmin = 1e9; fmax = 0; arg = None
    for mu in range(1, M):
        if mu % 3 == 0: continue
        q = Qf(grid, mu, j); i = int(np.argmin(q))
        if q[i] < fmin: fmin = float(q[i]); arg = (float(grid[i]), mu)
        fmax = max(fmax, float(q.max()))
    target = 0.995 * fmin; cert = 1e9; nref = 0
    for mu in range(1, M):
        if mu % 3 == 0: continue
        a = np.arange(3**(j + 4)) / 3**(j + 4); b = a + 1 / 3**(j + 4)
        while len(a):
            lo = Qlo(a, b, mu, j); nref += len(a)
            ok = lo >= target
            if np.any(ok): cert = min(cert, float(lo[ok].min()))
            a, b = a[~ok], b[~ok]
            if len(a) and (b - a).max() < 1e-10: raise SystemExit('no convergence')
            m = (a + b) / 2; a, b = np.concatenate([a, m]), np.concatenate([m, b])
    cert = min(cert, target)
    # interval spot check at the float minimizer
    phi, mu = arg; s = iv.mpf(0)
    for bb in Dset(j):
        p = iv.mpf(1)
        for i in range(j): p *= 4 * iv.cos(iv.pi * 3**i * (iv.mpf(phi) - iv.mpf(mu * bb) / 3**j))**2
        s += p
    res[j] = dict(fmin=fmin, cert=cert, fmax=fmax, arg=arg, iv=[float(s.a), float(s.b)])
    say(f'{j}  {sum(1 for m in range(1, M) if m % 3):4d}   {fmin:.8f}   {cert:.8f}   {fmax:.6f}   {2**j*4**j:5d}   ({phi:.8f}, {mu})   {nref}   iv at minimizer [{float(s.a):.10f}, {float(s.b):.10f}]')
say('closed form j = 1: Q_1 = 4cos^2(pi phi) + 4cos^2(pi(phi - mu/3)) = 4 + 4 cos(pi mu/3) cos(2 pi phi - pi mu/3) >= 4 - 2 = 2 (PROVED, attained).')
json.dump(res, open(R + 'E1_Qmin.json', 'w'), indent=1)
