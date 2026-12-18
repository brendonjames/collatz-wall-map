#!/usr/bin/env python3
"""translate488.py -- the third-period translates of the window and the twin symmetry, rigorously.
(a) Twin (PROVED): F_(d+1)(-1 - theta + u 3^d; u) = F_(d+1)(theta; u)   (from R_d(-1-y) = R_d(y), 3^d-periodicity, a <-> b swap).
(b) Translates (PROVED + rigorous numbers): for w in [-1,0], k = +-1:
      F_(d+1)(w + k 3^d; u) = a(w) R_d(w/3 + k 3^(d-1)) + b(w) R_d((w-2)/3 + (k - u) 3^(d-1)),
    and for k = +-1 both arguments are window points slid by a nonzero multiple of 3^(d-1) mod 3^d (k - u in {-3,..,0}: when
    k - u == 0 mod 3 the second copy is NOT slid).  So F <= c a R_d(w/3) + [c or 1] b R_d((w-2)/3) <= beta_d * K_(c, c') with
    K_(c,c') = rigorous max of c a g(w/3) + c' b g((w-2)/3).  Ratio to lam_+^(d+1) = beta_d K / lam_+^(d+1).
usage: translate488.py WINDOW_JSON OUT"""
import sys, json
sys.dont_write_bytecode = True
import numpy as np
W = json.load(open(sys.argv[1])); o = open(sys.argv[2], 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
K = 128000; x = np.linspace(-1, 0, K + 1); A = np.abs(2 * np.cos(np.pi * x / 3)); B = np.abs(2 * np.cos(np.pi * (x - 2) / 3)); g = np.ones_like(x)
for it in range(400):
    Lg = A * np.interp(x / 3, x, g) + B * np.interp((x - 2) / 3, x, g); g2 = Lg / Lg.max()
    if np.abs(g2 - g).max() < 1e-15: g = g2; break
    g = g2
def cmax(lo, hi):
    va = np.abs(2 * np.cos(np.pi * lo)); vb = np.abs(2 * np.cos(np.pi * hi)); return np.where(np.floor(hi) > np.floor(lo), 2.0, np.maximum(va, vb)) * (1 + 1e-12) + 1e-15
def gmax(lo, hi):
    i0 = np.clip(np.searchsorted(x, lo, 'right') - 1, 0, K - 1); m = np.maximum(np.interp(lo, x, g), np.interp(hi, x, g))
    for s in range(4):
        j = np.clip(i0 + 1 + s, 0, K); m = np.where((x[j] > lo) & (x[j] < hi), np.maximum(m, g[j]), m)
    return m
a0, b0 = x[:-1], x[1:]
def Kcc(c1, c2): return float((c1 * cmax(a0 / 3, b0 / 3) * gmax(a0 / 3, b0 / 3) + c2 * cmax((a0 - 2) / 3, (b0 - 2) / 3) * gmax((a0 - 2) / 3, (b0 - 2) / 3)).max()) * (1 + 1e-12)
lamp = W['lamp']; out = {}
for d in (7, 13):
    beta = W['res'][str(d)]['beta']; c = 0.734974
    for u in (1, 2):
        for k in (1, -1):
            slid2 = (k - u) % 3 != 0
            r = beta * Kcc(c, c if slid2 else 1.0) / lamp ** (d + 1)
            out[f'{d},{u},{k}'] = r
            w(f'd1 = {d}, u = {u}, translate k = {k:+d}: first copy slid, second copy {"slid" if slid2 else "NOT slid"}  ->  sup F / lam_+^(d+1) <= {r:.6f}' + ('' if r < 1 else '  (no bound)'))
w('These hold for every d >= d1 (beta_d <= lam_+^(d - d1) beta_d1 and the slide constant is valid for d >= 7).')
json.dump(out, open(sys.argv[2].replace('.txt', '.json'), 'w'), indent=1)
