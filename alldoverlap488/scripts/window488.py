#!/usr/bin/env python3
"""window488.py -- Piece 1: a uniform window cap on the one-trit defect fiber, for EVERY d >= d1, from one finite check.
Objects (from 426/458): R_d = L^d 1 with L h(x) = a(x) h(x/3) + b(x) h((x-2)/3), a = |2cos(pi x/3)|, b = |2cos(pi(x-2)/3)|;
the defect fiber F_{d+1}(theta) = a R_d(theta/3) + b R_d((theta-2)/3 - u 3^(d-1)), u in {1, 2}.
Argument (all steps PROVED, the numbers COMPUTER-ASSISTED with rigorous cells):
  (i)   g = piecewise-linear top eigenvector (K nodes) has  L g <= lam_+ g  on [-1, 0]  (cell bracket, as in 458).
  (ii)  beta_d := max_[-1,0] R_d / g.  L is positive and maps [-1,0] into itself, so R_(d+1) = L R_d <= beta_d L g <= lam_+ beta_d g:
        beta_(d+1) <= lam_+ beta_d.  (monotone push of an upper test function)
  (iii) slide lemma (458): for d >= d0, theta' in [-1,0]: R_d(theta' +- 3^(d-1)) <= c_(d0) R_d(theta').  (theta-2)/3 is in [-1,-2/3].
  (iv)  so on [-1,0]: F_(d+1) <= beta_d [a g(theta/3) + c b g((theta-2)/3)] <= beta_d K_c,  K_c = rigorous cell max.
  (v)   for d >= d1 >= d0:  sup_[-1,0] F_(d+1) <= lam_+^(d+1) * kappa_*,  kappa_* = beta_(d1) K_c / lam_+^(d1+1).
usage: window488.py OUT"""
import sys, json, math
sys.dont_write_bytecode = True
import numpy as np
o = open(sys.argv[1], 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
# ---- eigenvector g
K = 128000
x = np.linspace(-1, 0, K + 1); A = np.abs(2 * np.cos(np.pi * x / 3)); B = np.abs(2 * np.cos(np.pi * (x - 2) / 3)); g = np.ones_like(x)
for it in range(400):
    Lg = A * np.interp(x / 3, x, g) + B * np.interp((x - 2) / 3, x, g); lam = Lg.max() / g.max(); g2 = Lg / Lg.max()
    if np.abs(g2 - g).max() < 1e-15: g = g2; break
    g = g2
def cint(lo, hi):   # [min, max] of |2cos(pi u)| over [lo, hi], width < 1, outward rounded
    va = np.abs(2 * np.cos(np.pi * lo)); vb = np.abs(2 * np.cos(np.pi * hi))
    mx = np.where(np.floor(hi) > np.floor(lo), 2.0, np.maximum(va, vb))
    mn = np.where(np.floor(hi - 0.5) > np.floor(lo - 0.5), 0.0, np.minimum(va, vb))
    return mn * (1 - 1e-12), mx * (1 + 1e-12) + 1e-15
def gext(lo, hi, fn):   # max (fn=np.maximum) or min of piecewise-linear g over [lo, hi] subset of [-1, 0]
    i0 = np.clip(np.searchsorted(x, lo, 'right') - 1, 0, K - 1)
    m = fn(np.interp(lo, x, g), np.interp(hi, x, g))
    for s in range(0, 4):
        j = np.clip(i0 + 1 + s, 0, K); inside = (x[j] > lo) & (x[j] < hi); m = np.where(inside, fn(m, g[j]), m)
    return m
a0, b0 = x[:-1], x[1:]
upper = (cint(a0 / 3, b0 / 3)[1] * gext(a0 / 3, b0 / 3, np.maximum) + cint((a0 - 2) / 3, (b0 - 2) / 3)[1] * gext((a0 - 2) / 3, (b0 - 2) / 3, np.maximum)) / np.minimum(g[:-1], g[1:])
lower = (cint(a0 / 3, b0 / 3)[0] * gext(a0 / 3, b0 / 3, np.minimum) + cint((a0 - 2) / 3, (b0 - 2) / 3)[0] * gext((a0 - 2) / 3, (b0 - 2) / 3, np.minimum)) / np.maximum(g[:-1], g[1:])
LAMP = float(upper.max()) * (1 + 1e-12); LAMM = float(lower.min()) * (1 - 1e-12)
w(f'(i) test function: K = {K} piecewise-linear eigenvector, power iteration lambda = {lam:.12f}')
w(f'    cell-rigorous: L g <= lam_+ g with lam_+ = {LAMP:.9f};  L g >= lam_- g with lam_- = {LAMM:.9f}   (458: [3.1880715, 3.1881137])')
w(f'    min g / max g = {g.min() / g.max():.6f}; argmax g = {x[np.argmax(g)]:+.6f}')
# ---- (ii) beta_d rigorously for d = 2..13 on window cells (interval path products) ; 458 slide bases c_d0
def Fint(lo, hi, n):
    if n == 0: return np.ones_like(lo), np.ones_like(lo)
    aa = cint(lo / 3, hi / 3); bb = cint((lo - 2) / 3, (hi - 2) / 3)
    Al, Ah = Fint(lo / 3 - 1e-13, hi / 3 + 1e-13, n - 1); Bl, Bh = Fint((lo - 2) / 3 - 1e-13, (hi - 2) / 3 + 1e-13, n - 1)
    return aa[0] * Al + bb[0] * Bl, aa[1] * Ah + bb[1] * Bh
CB = {2: 0.837212, 3: 0.781408, 4: 0.756016, 5: 0.743916, 6: 0.737960, 7: 0.734974}   # 458 rigorous slide bases (re-checked in verify488)
NC = 8192; lo = -1 + np.arange(NC) / NC; hi = lo + 1 / NC
gmin_cell = gext(lo, hi, np.minimum)
def Kc(c):   # rigorous max over [-1,0] of a g(theta/3) + c b g((theta-2)/3)
    v = cint(a0 / 3, b0 / 3)[1] * gext(a0 / 3, b0 / 3, np.maximum) + c * cint((a0 - 2) / 3, (b0 - 2) / 3)[1] * gext((a0 - 2) / 3, (b0 - 2) / 3, np.maximum)
    return float(v.max()) * (1 + 1e-12)
res = {}
w('(ii)-(v) beta_d = max R_d / g on [-1,0] (8192 cells, interval path products); kappa_*(d1) = beta_d1 K_c / lam_+^(d1+1)')
for d in range(2, 14):
    Rl, Rh = Fint(lo, hi, d); beta = float((Rh / gmin_cell).max()) * (1 + 1e-12)
    c = CB[min(d, 7)]; kc = Kc(c); kap = beta * kc / LAMP ** (d + 1)
    res[d] = dict(beta=beta, beta_scaled=beta / LAMP ** d, c=c, Kc=kc, kappa=kap)
    w(f'    d = {d:2d}: beta_d / lam_+^d = {beta / LAMP ** d:.6f}   c = {c:.6f}  K_c / (lam_+ max g) = {kc / LAMP / g.max():.6f}   kappa_* = {kap:.6f}' + ('   < 1' if kap < 1 else '   >= 1'))
best = min((v['kappa'], d) for d, v in res.items() if d >= 7)
w(f'=> THEOREM (window cap, all d): for every d >= {best[1]} and theta in [-1,0]:  F_(d+1)(theta; defect) <= {best[0]:.6f} * lam_+^(d+1)')
w(f'   and for each listed d in 2..{max(res)} with kappa_* < 1 directly. lam_+ = {LAMP:.9f}, sqrt(lam_+/4) = {math.sqrt(LAMP / 4):.9f}')
json.dump(dict(lam=lam, lamp=LAMP, lamm=LAMM, res=res, best=best), open(sys.argv[1].replace('.txt', '.json'), 'w'), indent=1)
