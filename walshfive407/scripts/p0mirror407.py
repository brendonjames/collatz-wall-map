"""Build 407 P0.3: parity of D_1, M_1 under the kernel mirror u' = h - 14 - u (B32; h + 2 - u on B32P; h - 6/17 - u on B52), exact.
Checks 373's reflection D_1(u'; rho) = -rho^3 D_1(u; 1/rho), M_1(u'; rho) = rho^3 M_1(u; 1/rho) at rho = 1/2 (needs the kernel at rho = 2),
and reports the sizes of the mirror-even / mirror-odd parts D+-, M+- (sum of |.| over u)."""
import sys, os
from fractions import Fraction as F
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib407
from lib407 import kernel1, phases
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../raw/')
L = []
def say(s): print(s, flush=True); L.append(s)
def mirror(m, h, u):
    if m == 'B32': return (h - 14 - u) % 32
    if m == 'B32P': return (h + 2 - u) % 32
    return (h - 6 * pow(17, -1, 32) - u) % 32
for m in ('B32', 'B32P', 'B52'):
    for h in phases(m, 5):
        lib407.RHO = F(1, 2); M, D, X = kernel1(m, h)
        lib407.RHO = F(2); M2, D2, X2 = kernel1(m, h); lib407.RHO = F(1, 2)
        mi = [mirror(m, h, u) for u in range(32)]
        okD = all(D[mi[u]] == -F(1, 8) * D2[u] for u in range(32)); okM = all(M[mi[u]] == F(1, 8) * M2[u] for u in range(32))
        Dp = sum(abs(D[u] + D[mi[u]]) / 2 for u in range(32)); Dm = sum(abs(D[u] - D[mi[u]]) / 2 for u in range(32))
        Mp = sum(abs(M[u] + M[mi[u]]) / 2 for u in range(32)); Mm = sum(abs(M[u] - M[mi[u]]) / 2 for u in range(32))
        say(f'{m} h={h:2d}: D(u\') = -rho^3 D(u; 1/rho): {okD}   M(u\') = rho^3 M(u; 1/rho): {okM}   |D+|_1 = {Dp}  |D-|_1 = {Dm}   |M+|_1 = {Mp}  |M-|_1 = {Mm}')
open(R + 'P0_mirror.txt', 'w').write('\n'.join(L) + '\n')
