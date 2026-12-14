"""renewal346.py: the piece-length renewal operator of a critical tube, solved on a grid.

Model (uniform phase): a piece of post-cut length l (0 < l <= 1-g) is stretched to L = lam*l, placed at a uniform phase
u in [0,1) against the gaps (k, k+g), and cut. For L <= 1 the daughters are (PROVED by cases, see build346.md P0.2):
  uniform density 1 on (0, min(L,1-g))            [the piece runs off the right end of an allowed interval]
  uniform density 1 on (max(L-g,0), min(L,1-g))    [it starts inside a gap and comes out]
  uniform density 1 on (0, L-g)  if L > g          [the right daughter of a split]
  an atom at L of mass (1-L-g)+                    [no cut]
  an atom at 1-g of mass (L+g-1)+                  [a whole allowed interval]
Left eigenmeasure nu K = rho nu, power iteration, atom at 1-g kept exactly. Prints rho, mu* = mean length, the atom mass,
and a coarse density table. usage: renewal346.py lam_num lam_den g_num g_den M"""
import sys, numpy as np
from fractions import Fraction as Fr
def solve(lam, g, M, iters=4000, tol=1e-15, verbose=False):
    top = 1 - g; h = top / M
    edges = np.linspace(0, top, M + 1); cen = (edges[:-1] + edges[1:]) / 2
    m = np.full(M, 1.0 / M); A = 0.0; rho = 1.0
    L = lam * cen; LA = lam * top                       # = 1 exactly for a critical tube (lam*(1-g) = 1)
    for it in range(iters):
        # density pieces: list of (a, b, mass density) ; build cumulative masses at the edges with ramp sums
        segs_a = []; segs_b = []; segs_w = []
        A1 = np.minimum(L, top)
        segs_a.append(np.zeros(M)); segs_b.append(A1); segs_w.append(m)
        B0 = np.maximum(L - g, 0); ok = B0 < A1
        segs_a.append(B0[ok]); segs_b.append(A1[ok]); segs_w.append(m[ok])
        ok2 = L > g
        segs_a.append(np.zeros(ok2.sum())); segs_b.append(L[ok2] - g); segs_w.append(m[ok2])
        # the atom at top: L = LA
        a1t = min(LA, top); segs_a.append(np.array([0.0])); segs_b.append(np.array([a1t])); segs_w.append(np.array([A]))
        b0t = max(LA - g, 0)
        if b0t < a1t: segs_a.append(np.array([b0t])); segs_b.append(np.array([a1t])); segs_w.append(np.array([A]))
        if LA > g: segs_a.append(np.array([0.0])); segs_b.append(np.array([LA - g])); segs_w.append(np.array([A]))
        a = np.concatenate(segs_a); b = np.concatenate(segs_b); w = np.concatenate(segs_w)
        def rampsum(x0, wts):   # S(e) = sum wts * max(e - x0, 0) at every edge
            o = np.argsort(x0); xs = x0[o]; ws = wts[o]; c0 = np.concatenate([[0], np.cumsum(ws)]); c1 = np.concatenate([[0], np.cumsum(ws * xs)])
            k = np.searchsorted(xs, edges, side='right'); return edges * c0[k] - c1[k]
        F = rampsum(a, w) - rampsum(b, w)
        new = np.diff(F)
        # atoms at L (uncut): mass m*(1-L-g)+ into the bin holding L
        am = m * np.maximum(1 - L - g, 0); idx = np.minimum((L / h).astype(int), M - 1); np.add.at(new, idx, am)
        newA = float(np.sum(m * np.maximum(L + g - 1, 0))) + A * max(LA + g - 1, 0)
        if 1 - LA - g > 0:   # (not critical) the top atom also maps to an atom at LA
            new[min(int(LA / h), M - 1)] += A * (1 - LA - g)
        tot = new.sum() + newA; rho_new = tot / (m.sum() + A)
        new /= tot; newA /= tot
        diff = np.abs(new - m).sum() + abs(newA - A); m, A = new, newA
        if verbose and it % 200 == 0: print(it, rho_new, diff)
        if diff < tol and it > 50: rho = rho_new; break
        rho = rho_new
    mu = float((m * cen).sum() + A * top)
    return rho, mu, A, m, cen, it
if __name__ == '__main__':
    lam = Fr(int(sys.argv[1]), int(sys.argv[2])); g = Fr(int(sys.argv[3]), int(sys.argv[4])); M = int(sys.argv[5])
    print('lam = %s, g = %s, lam*(1-g) = %s, split threshold g/lam = %s = %.9f' % (lam, g, lam * (1 - g), g / lam, float(g / lam)))
    res = []
    for MM in (M // 4, M // 2, M):
        rho, mu, A, m, cen, it = solve(float(lam), float(g), MM)
        res.append((MM, rho, mu, A)); print('M %6d  rho %.10f  mu* %.10f  atom at 1-g %.8f  (iterations %d)' % (MM, rho, mu, A, it))
    (M1, r1, u1, a1), (M2, r2, u2, a2), (M3, r3, u3, a3) = res
    # two-grid extrapolation assuming error ~ h^p: estimate p from three levels
    p = np.log2(abs(u2 - u1) / abs(u3 - u2)) if u3 != u2 else 2
    ext = u3 + (u3 - u2) / (2 ** p - 1)
    print('convergence order p ~ %.2f ; extrapolated mu* = %.8f ; extrapolated rho = %.10f' % (p, ext, r3 + (r3 - r2) / (2 ** p - 1)))
    rho, mu, A, m, cen, it = solve(float(lam), float(g), M)
    top = float(1 - g); nb = 18; hb = top / nb
    print('density of nu (normalized to total mass 1), %d bins of width %.4f, plus the atom:' % (nb, hb))
    for j in range(nb):
        sel = (cen >= j * hb) & (cen < (j + 1) * hb); print('  [%.4f, %.4f)  mass %.5f  density %.4f' % (j * hb, (j + 1) * hb, m[sel].sum(), m[sel].sum() / hb))
    print('  atom at %.6f  mass %.6f' % (top, A))
    np.save(sys.argv[6] if len(sys.argv) > 6 else '/tmp/nu.npy', np.vstack([cen, m]))
