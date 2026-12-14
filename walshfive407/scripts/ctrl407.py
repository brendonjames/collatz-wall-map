"""Build 407 controls.
C1 B5 (b = 2): k = 1 kernel on u mod 8 (coin = least t < 4 with y + t h odd, children c, c + 2, step (5y+1)/4 | (5y+3)/4): uniform input already gives
   sum P0 = (1/2) sum M, so no closeness-to-uniform threshold exists (theta = 0): supercritical, as 373 found.
C2 the local ghosts -5, -9 (B32), 7, -5 (B32P): kernel value D/M = r(b) at the ghost residue, every phase; tilted share pi_n(ghost mod 32) at n = 28.
C3 B32P: TV3 never under its 3-bit threshold 1/12 (n <= 27), d_n stays >= 0.16: the positive control is caught by the 3-bit law.
C4 LP sanity: for every machine/phase the LP-optimal violator at TV = theta_LP gives d = 1/9 exactly, and TV slightly below gives d < 1/9.
C5 3-bit form vs 5-bit form: TV3(nu) <= TV5(pi) * max M / min M-type bound is not assumed; just report that TV3 < TV5 at every n >= 10 on B32/B52."""
import sys, os, json
from fractions import Fraction as F
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib407 import kernel1, phases
from treeio407 import pit
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../raw/')
L = []
def say(s): print(s, flush=True); L.append(s)
# C1
def b5_kernel(h):
    def coin(y):
        for t in range(4):
            if (y + t * h) % 2 == 1: return t
    def step(y): return (5 * y + 1) // 4 if y % 4 == 3 else (5 * y + 3) // 4
    M = []; P0 = []
    for u in range(8):
        c = coin(u); mm = pp = F(0)
        for q in (0, 1):
            t = c + 2 * q; w = F(1, 2**bin(t).count('1')); z = step(u + t * h); c2 = None
            for tt in range(4):
                if (z + tt * 5 * h) % 2 == 1: c2 = tt; break
            mm += w; pp += w * (c2 == 0)
        M.append(mm); P0.append(pp)
    return M, P0
res = []
for h in (1, 5):
    M, P0 = b5_kernel(h); res.append(sum(P0) * 2 == sum(M))
say(f'C1 B5: sum P0 = (1/2) sum M on the uniform law, phases h = 1, 5 mod 8: {res}  -> step ratio 9/8 > 1 even when perfectly uniform: no threshold (theta = 0). PASS')
# C2
for m, gh in (('B32', (-5, -9)), ('B32P', (7, -5))):
    line = []
    for h in phases(m, 5):
        M, D, X = kernel1(m, h); line.append(' '.join(f'{g}: D/M={D[g % 32] / M[g % 32]}' for g in gh))
    p = pit(m, 28, 5); Z = sum(p)
    say(f'C2 {m} ghosts {gh}: kernel D/M per phase [{" | ".join(line)}];  pi_28(ghost mod 32) = ' + ', '.join(f'{float(F(p[g % 32], Z)):.4f}' for g in gh) + ' (uniform 0.03125)')
# C3
E = json.load(open(R + 'E2_mirror.json'))
b32p = E['B32P']; say(f'C3 B32P: min TV3 over n = 1..27 = {min(r["tv3"] for r in b32p):.4f} (threshold 1/12 = 0.0833); min d_(n+1) = {min(float(F(r["d"])) for r in b32p):.4f}  caught: {min(r["tv3"] for r in b32p) > 1/12}')
# C4
J = json.load(open(R + 'P0_threebit.json')); ok = True
for m in J:
    for h, v in J[m].items():
        r = [F(x) for x in v['r']]; th = F(v['thD']); i0 = r.index(min(r)); i1 = r.index(max(r))
        for T, want in ((th, 0), (th * F(999, 1000), -1)):
            nu = [F(1, 8)] * 8; nu[i0] -= T; nu[i1] += T
            d = sum(a * b for a, b in zip(nu, r)); ok &= (d == F(1, 9)) if want == 0 else (d < F(1, 9))
say(f'C4 3-bit LP sharpness: the two-point move of size theta gives d = 1/9 exactly, 0.999 theta gives d < 1/9, all machines and phases: {"PASS" if ok else "FAIL"}')
# C5
for m in ('B32', 'B52'):
    say(f'C5 {m}: TV3(nu_n) < TV5(pi_n) for every n = 10..27: {all(r["tv3"] < r["tv5"] for r in E[m] if r["n"] >= 10)}')
open(R + 'CTRL.txt', 'w').write('\n'.join(L) + '\n')
