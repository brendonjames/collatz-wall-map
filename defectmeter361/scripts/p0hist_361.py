#!/usr/bin/env python3
"""Build 361 P0.1b: distribution of Delta = Z_m - z_m (so D_0 = r^m Delta) and of D_m over the real survivors of
stopped integers' shadows, weighted by surviving length. usage: p0hist_361.py NAME YMAX H NB"""
import sys, math
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/defectmeter361/scripts')
from lib361 import SYSD, y_relay, Tube, bits_to_sig, tau_interval
name, YMAX, H, NB = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
S = SYSD[name]; q, M, W, r = S['q'], S['M'], S['W'], S['r']
hE = [0.0] * NB; hD = [0.0] * NB; tot = 0.0; ni = 0
for y in range(1, YMAX):
    sig, zm = y_relay(name, y)
    if not sig: continue
    ni += 1
    T = Tube(name, F(zm - M, q), F(zm + M, q)); T.run(H); fac = r ** T.t
    for a, b, it, ln in T.P:
        lo, hi = F(a, T.den) * fac, F(b, T.den) * fac; sg = bits_to_sig(it, ln); s0 = sg[0]
        tl, th = tau_interval(name, sg); tm = (tl + th) / 2
        n = math.floor(lo) if s0 < 0 else math.ceil(hi) - 1
        xm = (lo + hi) / 2; w = float(hi - lo)
        E = float(q * xm - zm - tm); D = float(q * (xm - n) - S['c'][s0] - tm)
        hE[min(NB - 1, max(0, int((E + 2 * float(M)) / (4 * float(M)) * NB)))] += w
        hD[min(NB - 1, max(0, int((D + float(W)) / (2 * float(W)) * NB)))] += w
        tot += w
print(f"{name}: {ni} relaying integers y0 < {YMAX}, survivors after H = {H}; total surviving x_m-length {tot:.4f}")
print(f"Delta on [-{2*M}, {2*M}] in {NB} bins (density, integrates to 1):")
print("  " + " ".join(f"{h / tot / (4 * float(M) / NB):.3f}" for h in hE))
print(f"D_m on (-{W}, {W}) in {NB} bins (density):")
print("  " + " ".join(f"{h / tot / (2 * float(W) / NB):.3f}" for h in hD))
mid = NB // 2
print(f"density of Delta next to 0 (two central bins): {(hE[mid - 1] + hE[mid]) / tot / (2 * 4 * float(M) / NB):.4f}")
