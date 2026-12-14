#!/usr/bin/env python3
"""Build 361 controls.
C1 base 4: the relay z -> (4z + ...)? Base 4 has 2 not a unit mod 4: every 4^m is a {0,1}-digit number; no lottery, no defect.
C2 critical 3/2 lockstep (z -> (3z +- 1)/2 on odd z): every odd z relays forever, so D_t = 0 for all t; the window holds 1 odd integer.
C3 ghosts -5, -9 (B32) and -1, -3 (B5): infinite relays, shadow xi = 0, D = 0 forever; polynomials -5 + 8^K t: relay >= K steps,
   exact-shadow defect 0 before the stop, then D_m = -(z' - z_m), an integer of size 1..3.
usage: ctrl361.py"""
import sys, math
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/defectmeter361/scripts'); sys.path.insert(0, '/mnt/project-files/threeswitch335/scripts')
from lib361 import SYSD, y_relay, relay, tau_interval
from bridge335 import relay_z

print("C1 base 4: 4^m in base 4 is 1 followed by zeros, a {0,1} digit word for every m <= 400:",
      all(set(format(4 ** m, 'b')[1:]) <= {'0'} for m in range(401)), "(2 is not a unit mod 4: the slivering lottery never starts)")
ok = all(len(relay_z('C2', z, 80)[0]) == 80 for z in range(1, 2001, 2))
print(f"C2 critical 3/2: every odd z in [1, 2000] relays 80 of 80 steps: {ok}. Window: side [0, 1/3] of the gap (1/3, 2/3) is 4/3 in z-units,"
      f" |D| < 4/3, and the only odd integer within 4/3 of the legal residue is the legal one, so D = 0 locks on forever")
for name, gh in (('B32', (-5, -9)), ('B5', (-1, -3))):
    for g in gh:
        sig, zm = y_relay(name, g, 200); z0 = g + SYSD[name]['mid']; lo, hi = tau_interval(name, sig)
        print(f"C3 {name} ghost {g}: relays {len(sig)} of 200 steps (letters {set(sig)}), shadow interval [{float(z0 + lo):.2e}, {float(z0 + hi):.2e}] around xi = 0")
bad = 0; seen = {}
for K in range(1, 13):
    for t in range(1, 13):
        y = -5 + 8 ** K * t
        sig, zm = y_relay('B32', y); m = len(sig)
        if m < K: bad += 1
        rho = zm % 8
        offs = sorted({c - rho + 8 * k for c in (2, 6) for k in (-1, 0, 1) if abs(c - rho + 8 * k) <= 3})
        seen.setdefault(rho, set()).update(offs)
print(f"C3 polynomials -5 + 8^K t (K, t <= 12): relay shorter than K on {bad}; stopping residues and the legal offsets z' - z_m within reach: "
      + ", ".join(f"{r}: {sorted(v)}" for r, v in sorted(seen.items())) + "  -> at the stop the exact shadow has |D_m| = |z' - z_m| in {1, 2, 3}, never 0")
