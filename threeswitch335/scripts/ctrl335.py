#!/usr/bin/env python3
"""Build 335 controls (exact). C1 base 4, C2 3/2 lockstep, C3 ghosts and -5 + 8^K t, B5 midpoint, selftest is run separately."""
import sys, math
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/xray322'); sys.path.insert(0, '/mnt/project-files/threeswitch335/scripts')
import universal_seam as U
from bridge335 import relay_z, shadow_interval, side_of_interval, SYS
out = []; P = out.append
P("C1 commensurable base 4: 4^m has base-4 digits {0,1} for m <= 400: %s (2 is not a unit mod 4: no slivering, nothing to bridge)" % all(U.in_digit_set(4 ** m, 4) for m in range(401)))
# C2 lockstep: integer anchors never break; defect identically 0 along every odd u
ok = True
for u in range(3, 2001, 2):
    sig, z = relay_z('C2', u, 80); ok &= len(sig) == 80
P(f"C2 critical 3/2: every odd u in [3, 2000] relays 80 of 80 steps (defect never opens): {ok}")
# C3 ghosts -5 + 8^K t: K L-steps, and their depth-K shadow survives K tube steps
ok = True; cnt = 0
for K in range(1, 25):
    for t in range(1, 25):
        y = -5 + 8 ** K * t; sig, _ = relay_z('B32', y + 7, 400)
        ok &= len(sig) >= K and all(s == -1 for s in sig[:K])
        lo, hi = shadow_interval('B32', y + 7, sig)
        for s in range(len(sig)):
            ok &= side_of_interval(lo * F(9, 8) ** s / 8, hi * F(9, 8) ** s / 8, SYS['B32']['gap']) == sig[s]
        cnt += 1
P(f"C3 polynomial ghosts -5 + 8^K t (K, t <= 24, {cnt} integers): >= K L-steps, shadow on the low side for every relay step: {ok}")
P("C3 ghost shadows: -5 -> Xi = 2 - 2 = 0, -9 -> Xi = -2 + 2 = 0 (bridge335 C3); the brief's 'x = 1/4 fixed point' enters the gap at t = 5")
# B5 midpoint -2
ok = all((5 * y + (1 if y % 4 == 3 else 3)) // 4 + 2 == (5 * (y + 2) + (-1 if y % 4 == 3 else 1)) // 4 for y in range(-3001, 3002, 2))
P(f"B5 midpoint -2: z = y + 2 gives z -> (5z -+ 1)/4 on all odd |y| <= 3001: {ok}; ghosts -1, -3 shadow to Xi = 0; gap edges 2/5, 3/5 exact (bridge335 X1)")
print("\n".join(out))
