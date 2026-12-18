"""Build 458 E2 part 2: the third-period slide lemma and the defect ratio from the eigenfunction.
  Slide ratio S_d(theta) = R_d(theta + s 3^(d-1)) / R_d(theta), s = +-1, R_d = F_d(.; 2).
  (a) PROVED: for d >= 2, R_d(theta + s3^(d-1)) = a(theta) R_(d-1)(theta/3 + s3^(d-2)) + b(theta) R_(d-1)((theta-2)/3 + s3^(d-2)),
      so S_d(theta) is a convex combination of S_(d-1) at the two preimages; [-1,0] maps into itself, so
      sup_[-1,0] S_d <= sup_[-1,0] S_(d-1) and inf_[-1,0] S_d >= inf_[-1,0] S_(d-1).
  (b) cell-rigorous base: sup over [-1,0] of S_d0 for d0 = 2..7 (upper bound of Q over the cell / lower bound of R over the cell,
      each from the 2^d0 path products with per-factor interval max/min).
  (c) point values of the band [inf, sup] S_d on [-1,0] for d = 1..16 (it shrinks onto c3 = 0.73190...).
  (d) kappa(c) = max_[-1,0] [a h(theta/3) + c b h((theta-2)/3)] / (lambda max h)   (h = top eigenfunction) for c = c3 and the
      rigorous base values: the defect ratio of 426 (0.8673) is kappa(c3).
  usage: slide458.py OUT"""
import sys, math, json
sys.dont_write_bytecode = True
import numpy as np
o = open(sys.argv[1], 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
def Fv(th, n):
    if n == 0: return np.ones_like(th)
    return np.abs(2 * np.cos(np.pi * th / 3)) * Fv(th / 3, n - 1) + np.abs(2 * np.cos(np.pi * (th - 2) / 3)) * Fv((th - 2) / 3, n - 1)
def cint(lo, hi):   # [min, max] of |2cos(pi u)| over [lo, hi], width < 1
    va = np.abs(2 * np.cos(np.pi * lo)); vb = np.abs(2 * np.cos(np.pi * hi))
    mx = np.where(np.floor(hi) > np.floor(lo), 2.0, np.maximum(va, vb))
    mn = np.where(np.floor(hi - 0.5) > np.floor(lo - 0.5), 0.0, np.minimum(va, vb))
    return mn * (1 - 1e-12), mx * (1 + 1e-12) + 1e-15
def Fint(lo, hi, n):  # interval [min, max] of F_n(.;2) over [lo, hi] (path products with interval factors)
    if n == 0: return np.ones_like(lo), np.ones_like(lo)
    a = cint(lo / 3, hi / 3); b = cint((lo - 2) / 3, (hi - 2) / 3)
    A = Fint(lo / 3 - 1e-13, hi / 3 + 1e-13, n - 1); B = Fint((lo - 2) / 3 - 1e-13, (hi - 2) / 3 + 1e-13, n - 1)
    return a[0] * A[0] + b[0] * B[0], a[1] * A[1] + b[1] * B[1]
w('== (b) cell-rigorous sup over [-1,0] of the slide ratio S_d0 (K = 400000 cells)')
K = 400000; lo = -1 + np.arange(K) / K; hi = lo + 1 / K
base = {}
for d0 in range(2, 8):
    Rl, Rh = Fint(lo, hi, d0); out = []
    for s in (1, -1):
        Ql, Qh = Fint(lo + s * 3 ** (d0 - 1), hi + s * 3 ** (d0 - 1), d0); out.append(float((Qh / Rl).max()))
    base[d0] = max(out)
    w(f'   d0 = {d0}: sup S <= {out[0]:.6f} (slide +3^(d0-1)), {out[1]:.6f} (slide -3^(d0-1))   (min of R on the window >= {Rl.min():.4f})')
w('   => by (a), for EVERY d >= d0 and theta in [-1,0]:  R_d(theta +- 3^(d-1)) <= c R_d(theta) with c = the d0 row (PROVED, computer-assisted base).')
w()
w('== (c) the band [inf, sup] of S_d on [-1,0] (dense points, 20001)')
th = np.linspace(-1, 0, 20001); band = {}
for d in range(1, 17):
    R = Fv(th, d); S = Fv(th + 3 ** (d - 1), d) / R; band[d] = (float(S.min()), float(S.max()))
    w(f'   d = {d:2d}: [{S.min():.6f}, {S.max():.6f}]  width {S.max() - S.min():.2e}' + (f'  (width ratio {(S.max() - S.min()) / (band[d - 1][1] - band[d - 1][0]):.4f})' if d > 1 else ''))
c3 = 0.5 * (band[16][0] + band[16][1])
w(f'   slide constant c3 = {c3:.6f} (+- {0.5 * (band[16][1] - band[16][0]):.1e})')
w()
w('== (d) the defect ratio from the eigenfunction: kappa(c) = max_[-1,0] [a h(theta/3) + c b h((theta-2)/3)] / (lambda max h)')
Kx = 128000; x = np.linspace(-1, 0, Kx + 1); w1 = np.abs(2 * np.cos(np.pi * x / 3)); w2 = np.abs(2 * np.cos(np.pi * (x - 2) / 3)); h = np.ones_like(x)
for it in range(80):
    Lh = w1 * np.interp(x / 3, x, h) + w2 * np.interp((x - 2) / 3, x, h); lam = Lh.max() / h.max(); h = Lh / Lh.max()
kap = {}
for name, c in [('c3 (limit)', c3)] + [(f'rigorous base d0 = {d0}', base[d0]) for d0 in sorted(base)] + [('c = 1 (ridge, sanity)', 1.0)]:
    D = w1 * np.interp(x / 3, x, h) + c * w2 * np.interp((x - 2) / 3, x, h)
    kap[name] = float(D.max() / (lam * h.max()))
    w(f'   {name:24s} c = {c:.6f}: kappa = {kap[name]:.6f}  at theta = {x[np.argmax(D)]:+.5f}')
w('   426 measured T_(d+1)[exact d] / T_(d+1)(2) = 0.86734 / 0.86730 / 0.86726 / 0.86732 (d = 11..14): kappa(c3) = %.5f' % kap['c3 (limit)'])
json.dump(dict(base=base, band={str(k): v for k, v in band.items()}, c3=c3, kappa=kap, lam=lam), open(sys.argv[1].replace('.txt', '.json'), 'w'), indent=1)
o.close()
