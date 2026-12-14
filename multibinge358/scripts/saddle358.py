#!/usr/bin/env python3
"""Coin-model saddle for the long-step content of cone words (B_{3,2} and B_5).
Coin model: every letter reads a uniformly random block of its width (H 1 bit, S 2, L/L' 3 on B_{3,2}; H 1, L/L' 2 on B_5),
independently.  Expected number of words with letter counts (h, s, l) (l = #L + #L', both kinds) and weight <= K is
  multinomial(n; h, s, l) * 2^l * P(Bin(Kb, 1/2) <= K),   Kb = h + 2s + 3l   (B_5: Kb = h + 2l, no S).
Per unit K, log2 of that is  E(h,s,l) = n H(h/n, s/n, l/n) + l - Kb (1 - H2(1/Kb))   (for Kb >= 2; H2 binary entropy).
Cone: l*(2 log2 3 - 3) - h - s*(2 - log2 3) >= 0    (B_5 pure cone: l*(log2 5 - 2) - h >= 0).
Records: lmax = sup{ l : E >= 0 and cone }, nmax = sup{ n : ... } (the depth saddle), pure binge (h = s = 0), and the
same with NO cone (unconstrained).  Optimised by dense grids + local refinement (numpy), no imported bounds."""
import numpy as np, sys
LOG3 = np.log2(3.0); LOG5 = np.log2(5.0)
def H2(p):
    p = np.clip(p, 1e-300, 1 - 1e-16); return -(p * np.log2(p) + (1 - p) * np.log2(1 - p))
def ent(parts):
    n = sum(parts); out = 0.0
    for x in parts:
        out = out - np.where(x > 0, x * np.log2(np.where(x > 0, x, 1) / np.where(n > 0, n, 1)), 0.0)
    return out
def E(mac, h, s, l):
    if mac == 'B32': Kb = h + 2 * s + 3 * l
    else: Kb = h + 2 * l
    tail = np.where(Kb > 2, -Kb * (1 - H2(1.0 / np.maximum(Kb, 2))), 0.0)
    return ent([h, s, l]) + l + tail
def slack(mac, h, s, l):
    if mac == 'B32': return l * (2 * LOG3 - 3) - h - s * (2 - LOG3)
    return l * (LOG5 - 2) - h
HI = float(sys.argv[2]) if len(sys.argv) > 2 else 12.0
def best(mac, target, cone, iters=9):
    # maximise target(h,s,l) over the region E >= 0 (and cone >= 0); grid on (h, s, l) with refinement
    lo = np.array([0.0, 0.0, 0.0]); hi = np.array([HI, HI if mac == "B32" else 0.0, HI]); bestv = -1; arg = None
    for it in range(iters):
        g = [np.linspace(lo[i], hi[i], 81) if hi[i] > lo[i] else np.array([lo[i]]) for i in range(3)]
        h, s, l = np.meshgrid(*g, indexing='ij')
        ok = E(mac, h, s, l) >= 0
        if cone: ok &= slack(mac, h, s, l) >= 0
        val = np.where(ok, target(h, s, l), -1)
        i = np.unravel_index(np.argmax(val), val.shape)
        if val[i] > bestv: bestv = float(val[i]); arg = (float(h[i]), float(s[i]), float(l[i]))
        w = (hi - lo) / 8
        lo = np.maximum(0, np.array(arg) - w); hi = np.array(arg) + w
        if mac == 'B5': lo[1] = hi[1] = 0
    return bestv, arg
out = []
def P(x): print(x); out.append(x)
for mac in ('B32', 'B5'):
    P(f"== {mac}")
    # pure binge: h = s = 0 -> largest l with l + E_tail >= 0
    ls = np.linspace(0.3, 12, 2000001); hs = np.zeros_like(ls)
    ok = E(mac, hs, hs, ls) >= 0; lp = ls[ok].max()
    P(f"  pure single binge: max l/K = {lp:.6f}  (K/l = {1/lp:.6f}; compare c_step)")
    for cone in (True, False):
        v, a = best(mac, lambda h, s, l: l, cone)
        n = sum(a)
        P(f"  {'cone' if cone else 'no cone'}: max long steps per weight l/K = {v:.5f} (K/l = {1/v:.5f}) at h,s,l = {a[0]:.4f},{a[1]:.4f},{a[2]:.4f}; n = {n:.4f}; slack {slack(mac, *a):+.4f}")
        v2, a2 = best(mac, lambda h, s, l: h + s + l, cone)
        P(f"  {'cone' if cone else 'no cone'}: max depth per weight n/K = {v2:.5f} (K/n = {1/v2:.5f}) at h,s,l = {a2[0]:.4f},{a2[1]:.4f},{a2[2]:.4f}; long share {a2[2]/v2:.4f}")
    P(f"  ratio cone l/K over pure-binge l/K = {best(mac, lambda h, s, l: l, True)[0] / lp:.4f}")
if len(sys.argv) > 1: open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
