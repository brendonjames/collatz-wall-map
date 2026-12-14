"""Build 407 P0.1b: the 5-bit kernel is a 3-bit kernel in disguise (PROVED + exhaustive check).
For P = 1 mod 8 phases h (h = 1 mod 8): c = (3 - u) mod 4, landing point y = u + c h = 3 mod 4, and the child images step(y + 4 q h) mod 4 depend only on
(y + 4q) mod 32 (because 4 q h = 4 q mod 32).  So both child signs are functions of b = y >> 2 mod 8, and
   D_1(u) = M_1(u) * r_h(b),  X_1(u) = M_1(u) * x_h(b),  r = (s0 + rho s1)/(1 + rho),  x = (2[c0'=0] - [c0'=3] + rho(...))/(1+rho),
with b = (u >> 2) + c (h - 1)/4 mod 8.  Hence d = E_nu[r(b)], X = E_nu[x(b)], nu = the M-weighted law of b: an 8-point condition.
Prints r_h, x_h for all machines/phases, checks the factorization on all 32 u, and the sharp 3-bit TV thresholds:
  d < 1/9  <=  TV(nu, U_8) < (1/9 - E_U r)/(r_max - r_min);   X < 2/3  <=  TV(nu, U_8) < (2/3 - E_U x)/(x_max - x_min)  (sharp: two-point move)."""
import sys, os, json
from fractions import Fraction as F
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib407 import kernel1, phases, MACH, children, coin, RHO
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../raw/')
L = []; JS = {}
def say(s): print(s, flush=True); L.append(s)
for m in ('B32', 'B32P', 'B52'):
    JS[m] = {}
    for h in phases(m, 5):
        M, D, X = kernel1(m, h); kap = (h - 1) // 4 % 8
        r = {}; x = {}; ok = True
        for u in range(32):
            c = (3 - u) % 4; b = ((u >> 2) + c * kap) % 8
            rr = D[u] / M[u]; xx = X[u] / M[u]
            if b in r and (r[b] != rr or x[b] != xx): ok = False
            r[b] = rr; x[b] = xx
        rv = [r[b] for b in range(8)]; xv = [x[b] for b in range(8)]
        Er = sum(rv) / 8; Ex = sum(xv) / 8
        tD = (F(1, 9) - Er) / (max(rv) - min(rv)); tX = (F(2, 3) - Ex) / (max(xv) - min(xv))
        say(f'{m} h={h:2d} kappa={kap}: factorization D = M r(b), X = M x(b) on all 32 u: {ok}')
        say(f'   r_h(b), b = 0..7: {" ".join(str(v) for v in rv)}   mean {Er}')
        say(f'   x_h(b), b = 0..7: {" ".join(str(v) for v in xv)}   mean {Ex}')
        say(f'   sharp 3-bit thresholds on nu: d < 1/9 iff-margin TV < {tD} = {float(tD):.6f};  X < 2/3: TV < {tX} = {float(tX):.6f}')
        JS[m][h] = dict(ok=ok, r=[str(v) for v in rv], x=[str(v) for v in xv], thD=str(tD), thX=str(tX))
    say(f'{m} worst phase: 3-bit thresholds d {min(F(v["thD"]) for v in JS[m].values())}, X {min(F(v["thX"]) for v in JS[m].values())}')
json.dump(JS, open(R + 'P0_threebit.json', 'w'), indent=1); open(R + 'P0_threebit.txt', 'w').write('\n'.join(L) + '\n')
