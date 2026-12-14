"""e2theory375.py: the one-step width variance v(l) and the critical tail constant C = 2 h0 / sigma*^2.

v(l) := Var_u( Sum of daughter widths | l ), u uniform in [0,1), L = lam*l <= 1, gaps (k, k+g).
Sum of daughter widths = L - G(u), G(u) = |[u, u+L] cap gaps|, a trapezoid in u.  Three branches (PROVED by the trapezoid):
   L <= g        : v = g(1-g) L^2 - L^3/3
   g <= L <= 1-g : v = g^2 L(1-L) - g^3/3
   1-g <= L <= 1 : v = g(1-g)(1-L)^2 - (1-L)^3/3
Check 1: exact rational integration over u (the overlap is piecewise linear, so midpoint-free exact sums over breakpoints).
Check 2: the first branch at g = 1/9 is 8 L^2/81 - L^3/3 (Build 307's g(w)).
Then sigma*^2 = <nu, v>/<nu, l> on the uniform-phase stationary law nu (grid solver of Build 346), h0 = 1/p, C = 2 h0/sigma*^2.
"""
import sys, numpy as np, random
from fractions import Fraction as Fr
sys.path.insert(0, '.')
from renewal346 import solve
def v_exact(L, g):
    if L <= g: return g*(1-g)*L**2 - L**3/3
    if L <= 1-g: return g**2*L*(1-L) - g**3/3
    return g*(1-g)*(1-L)**2 - (1-L)**3/3
def overlap(u, L, g):          # |[u,u+L] cap union_k (k, k+g)|, u in [0,1), L <= 1
    s = 0
    for k in (0, 1):
        lo = max(u, k); hi = min(u + L, k + g)
        if hi > lo: s += hi - lo
    return s
def var_by_integration(L, g):  # G is piecewise linear in u: integrate G and G^2 exactly between breakpoints
    bps = sorted(set([Fr(0), Fr(1)] + [x for x in (g, g - L, 1 - L, 1 + g - L) if 0 < x < 1]))
    m1 = Fr(0); m2 = Fr(0)
    for a, b in zip(bps, bps[1:]):
        ga = overlap(a, L, g); gb = overlap(b, L, g)  # linear on [a,b]
        m1 += (b - a) * (ga + gb) / 2; m2 += (b - a) * (ga * ga + ga * gb + gb * gb) / 3
    return m2 - m1 * m1, m1
out = []
random.seed(375)
for (p, q) in ((9, 8), (5, 4), (3, 2)):
    g = Fr(1, p); fails = 0
    for i in range(3000):
        L = Fr(random.randint(0, 10**6), 10**6)
        v, m1 = var_by_integration(L, g)
        if v != v_exact(L, g) or m1 != L * g: fails += 1
    for L in (g, 1 - g, Fr(1), Fr(0)):
        v, m1 = var_by_integration(L, g)
        if v != v_exact(L, g): fails += 1
    out.append('(%d,%d): v(l) three-branch formula vs exact rational integration on 3004 lengths: %d failures' % (p, q, fails))
w = Fr(1, 11); out.append("branch 1 at g = 1/9 equals 8w^2/81 - w^3/3 at w = 1/11: %s" % (v_exact(w, Fr(1, 9)) == 8 * w**2 / 81 - w**3 / 3))
for (p, q, name) in ((9, 8, 'B32'), (5, 4, 'B5'), (3, 2, 'C2')):
    lam = p / q; g = 1 / p; res = []
    for M in (1000, 2000, 4000):
        rho, mu, A, m, cen, it = solve(lam, g, M)
        v = np.array([v_exact(lam * c, g) for c in cen]); vA = v_exact(lam * (1 - g), g)
        nv = float((m * v).sum() + A * vA); nl = mu
        res.append((M, nv, nl, nv / nl))
    (M1, a1, b1, s1), (M2, a2, b2, s2), (M3, a3, b3, s3) = res
    sx = s3 + (s3 - s2) / 3      # second-order extrapolation
    h0 = 1 / p
    out.append('%s: <nu,v> %.8f  <nu,l> %.8f  sigma*^2 = %.8f (M=1000/2000/4000: %.8f %.8f %.8f; extrapolated %.8f)  h0 = 1/%d  C = 2 h0/sigma*^2 = %.3f' % (name, a3, b3, s3, s1, s2, s3, sx, p, 2 * h0 / sx))
print('\n'.join(out))
