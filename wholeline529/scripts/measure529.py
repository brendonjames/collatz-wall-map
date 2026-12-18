"""Build 529: measured ridge on the whole period vs the window, d <= DMAX, exact recursion (2^d path terms, float64).
R_d(y) = a(y) R_(d-1)(y/3) + b(y) R_(d-1)((y-2)/3), R_0 = 1, a = |2cos(pi y/3)|, b = |2cos(pi (y-2)/3)|; period 3^d.
Samples: a uniform grid of M points on the window [-1, 0] and a uniform grid of M points on the full period [-1, 3^d - 1),
then a local refinement (golden search) around the 20 best whole-period points.
usage: measure529.py DMAX M OUT.txt OUT.json   (also checks the no-wrap lemma: I_d = [-3^d - 1, 0] maps into I_(d-1))"""
import sys, json, math, time
import numpy as np
DMAX, M = int(sys.argv[1]), int(sys.argv[2]); out = []; say = lambda s: (print(s, flush=True), out.append(s))
LAMP = 3.188113720
def R(y, d):
    if d == 0: return np.ones_like(y)
    return np.abs(2 * np.cos(np.pi * y / 3)) * R(y / 3, d - 1) + np.abs(2 * np.cos(np.pi * (y - 2) / 3)) * R((y - 2) / 3, d - 1)
rows = []
for d in range(1, DMAX + 1):
    P = 3 ** d
    yw = np.linspace(-1, 0, M); rw = R(yw, d); W = rw.max()
    yl = np.linspace(-1, P - 1, M, endpoint=False); rl = R(yl, d)
    best = yl[np.argsort(rl)[-20:]]; h = P / M; Lmax = rl.max(); ywh = yl[np.argmax(rl)]
    for c in best:
        z = np.linspace(c - h, c + h, 4001); rz = R(z, d)
        if rz.max() > Lmax: Lmax = rz.max(); ywh = z[np.argmax(rz)]
    zres = float(np.mod(ywh + 1, 3 ** 0 + 0) if False else ywh)
    rows.append(dict(d=d, window_max=float(W), line_max=float(Lmax), ratio=float(Lmax / W), at=float(ywh), W_over_lam=float(W / LAMP ** d), L_over_lam=float(Lmax / LAMP ** d)))
    say(f'd = {d:2d}: window max R_d = {W:.6e} ({W / LAMP ** d:.6f} lam_+^d); whole-period max = {Lmax:.6e} ({Lmax / LAMP ** d:.6f} lam_+^d) at y = {ywh:.5f} (mod 3 = {ywh % 3:.5f}); line / window = {Lmax / W:.6f}')
# no-wrap lemma, exact rational endpoints
ok = True
for d in range(1, 40):
    lo, hi = -(3 ** d) - 1, 0
    for s_ in (0, 2):
        a_, b_ = (lo - s_) / 3, (hi - s_) / 3   # exact: compare as fractions
        from fractions import Fraction as F
        a_, b_ = F(lo - s_, 3), F(hi - s_, 3)
        ok &= (a_ >= -(3 ** (d - 1)) - 1) and (b_ <= 0)
say(f'no-wrap lemma: for d = 1..39 both images of I_d = [-3^d - 1, 0] lie inside I_(d-1) (exact fractions): {ok}')
json.dump(dict(rows=rows, nowrap=ok), open(sys.argv[4], 'w'), indent=1)
open(sys.argv[3], 'w').write('\n'.join(out) + '\n')
