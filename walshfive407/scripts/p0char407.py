"""Build 407 P0.1: character spectra of (D_1, X_1, M_1) on Z/32, both bases, all phases; exact LP thresholds; character-norm thresholds.
Exact zero tests: binary characters by the integer +-1 transform; cyclic characters in Z[x]/(x^16 + 1) (x = e(1/32))."""
import sys, os, json
from fractions import Fraction as F
import numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib407 import kernel1, phases, MACH
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../raw/')
L = []; JS = {}
def say(s): print(s, flush=True); L.append(s)
def xor_spec(f):   # f: list of 32 Fractions -> list of 32 Fractions (sum_u f(u) (-1)^{<xi,u>})
    return [sum(f[u] * (-1)**bin(xi & u).count('1') for u in range(32)) for xi in range(32)]
def cyc_nonzero(f):  # exact: q -> is sum_u f(u) x^{qu} nonzero in Z[x]/(x^16+1)?
    den = 1
    for v in f: den = den * v.denominator // np.gcd(den, v.denominator)
    g = [int(v * den) for v in f]; nz = []
    for q in range(32):
        poly = [0] * 16
        for u in range(32):
            e = q * u % 32
            if e < 16: poly[e] += g[u]
            else: poly[e - 16] -= g[u]
        nz.append(any(poly))
    return nz
def cyc_abs(f): return np.abs(np.fft.fft(np.array([float(v) for v in f])))   # |sum f(u) e(-qu/32)| = |sum f(u) e(qu/32)| conj
def lp_threshold(g):
    """min TV(pi, U) over pi in the simplex with <pi, g> >= 0 (exact).  <U, g> < 0 assumed.  Optimal: add mass T at argmax g,
    remove mass from the smallest g values (at most 1/32 each).  Returns exact T and the optimal law."""
    base = sum(g) / 32
    if base >= 0: return F(0), None
    gmax = max(g); order = sorted(range(32), key=lambda u: g[u]); need = -base; T = F(0); gain = F(0)
    for u in order:
        if g[u] >= gmax: break
        slope = gmax - g[u]        # gain per unit of mass moved from u to argmax
        cap = F(1, 32)
        if gain + slope * cap >= need:
            T += (need - gain) / slope; return T, (gmax, u)
        gain += slope * cap; T += cap
    return None, None
for m in ('B32', 'B32P', 'B52'):
    say(f'=== {m}: phases h mod 32 = {phases(m, 5)}')
    JS[m] = {}
    for h in phases(m, 5):
        M, D, X = kernel1(m, h)
        rec = {}
        for name, f in (('M', M), ('D', D), ('X', X)):
            xs = xor_spec(f); xnz = [i for i in range(32) if xs[i] != 0]
            cn = cyc_nonzero(f); cnz = [q for q in range(32) if cn[q]]
            rec[name] = dict(values=[str(v) for v in f], xor_support=xnz, cyc_support=cnz)
            say(f'  h={h:2d} {name}: values {" ".join(str(v) for v in f)}')
            say(f'        binary-character support ({len(xnz)} modes incl. 0): {xnz}')
            say(f'        cyclic-character support ({len(cnz)} modes incl. 0): {cnz}')
        mean = lambda f: sum(f) / 32
        say(f'        means: M {mean(M)} (27/32 = {F(27,32)}), D {mean(D)}, X {mean(X)} (= M/4: {mean(X) == mean(M)/4})')
        # LP thresholds
        gD = [D[u] - M[u] / 9 for u in range(32)]; gX = [X[u] - F(2, 3) * M[u] for u in range(32)]
        tD, argD = lp_threshold(gD); tX, argX = lp_threshold(gX)
        th373 = F(27, 32) / (9 * (max(D) - min(D)) + (max(M) - min(M))); th373x = F(27, 32) / (F(12, 5) * (max([X[u] - M[u] / 4 for u in range(32)]) - min([X[u] - M[u] / 4 for u in range(32)])) + (max(M) - min(M)))
        # character-norm thresholds: beta = max_{q != 0} |pi_hat(q)| (pi_hat(0) = 1)
        GD = cyc_abs(gD); GX = cyc_abs(gX); sD = GD[1:].sum(); sX = GX[1:].sum()
        WD = np.abs(np.array([float(v) for v in xor_spec(gD)])); WX = np.abs(np.array([float(v) for v in xor_spec(gX)]))
        bD = 3 / sD; bX = 32 * float(-sum(gX) / 32) / sX; bDw = 3 / WD[1:].sum(); bXw = 32 * float(-sum(gX) / 32) / WX[1:].sum()
        say(f'        LP threshold d < 1/9: theta_LP = {tD} = {float(tD):.6f} (move mass to g_max = {argD[0]}; 373 formula {float(th373):.6f})')
        say(f'        LP threshold X < 2/3: theta_LP = {tX} = {float(tX):.6f}  (373-style formula {float(th373x):.6f})')
        say(f'        character-norm thresholds (max nonzero-mode bias of pi): cyclic d: {bD:.6f}  X: {bX:.6f};  binary d: {bDw:.6f}  X: {bXw:.6f}')
        rec.update(thetaLP_D=str(tD), thetaLP_X=str(tX), theta373=float(th373), beta_cyc_D=bD, beta_cyc_X=bX, beta_bin_D=bDw, beta_bin_X=bXw)
        JS[m][h] = rec
    worst = min(F(JS[m][h]['thetaLP_D']) for h in JS[m]); worstX = min(F(JS[m][h]['thetaLP_X']) for h in JS[m])
    say(f'  {m} worst phase: theta_LP(d) = {worst} = {float(worst):.6f};  theta_LP(X) = {worstX} = {float(worstX):.6f};  373 worst-phase theta = {min(JS[m][h]["theta373"] for h in JS[m]):.6f}')
json.dump(JS, open(R + 'P0_char.json', 'w'), indent=1)
open(R + 'P0_char.txt', 'w').write('\n'.join(L) + '\n')
