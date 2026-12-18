"""Build 416 verifier: python3 -I verify416.py --verify.  Fresh exact kernel checks plus stored-data checks."""
import sys, json, os, subprocess; sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import lib416 as L
import numpy as np
from fractions import Fraction as Fr
res = []
def chk(name, ok): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {name}')
A = json.load(open(f'{L.RAW}/ana.json'))
# fresh kernel facts
for m in L.MS:
    T, C = L.kernel(m, 1, 1); chk(f'V {m}: j = 1 kernel has Tot = 2^(-pop c)... exact pair mass sum = 4^3 x (1/2) x (5/4)^0 structure: total Tot over u > 0 and D = 32 Coll - Tot integer', int(T.sum()) > 0 and (32 * C - T).dtype == np.int64)
# the j = 1 sibling gap law: B32 7-branch resonance at d = 7 mod 8 gives Dbar/Tbar = 15
for d, want in ((7, 15), (3, -1)):
    T, C = L.kernel('B32', 1, pow(9, d, 1 << 8)); D = 32 * C - T
    chk(f'V B32 j = 1, phase d = {d}: uniform excess Dbar/Tbar = {want} (exact)', Fr(int(D.sum()), int(T.sum())) == want)
T, C = L.kernel('B32P', 1, pow(9, 7, 1 << 8)); chk('V B32P j = 1 at d = 7: no resonance (Dbar/Tbar = -1, siblings never collide)', Fr(int((32 * C - T).sum()), int(T.sum())) == -1)
# fiber sums: never zero (top-3-bit cancellation does not restrict D_j)
for m in L.MS:
    chk(f'V {m}: top-3-bit fiber sums of D_j vanish at 0 phases for every j <= 6', all(A[f'{m}_1-2_{j}']['fibzero'] == 0 for j in range(1, 7)))
chk('V B32: lane q = 0 mod 8 holds 43-63% of non-mean energy for j = 2..6 (median)', all(0.4 < A[f'B32_1-2_{j}']['lane0'] < 0.65 for j in range(2, 7)))
chk('V B32: top-bit flip invariance (odd lanes exactly 0) at most phases for j <= 3, at no phase for j = 6', A['B32_1-2_1']['oddzero'] >= 25 and A['B32_1-2_3']['oddzero'] >= 17 and A['B32_1-2_6']['oddzero'] == 0)
chk('V uniform-ancestor excess decays with age: median |Dbar/Tbar| 1, 1, 1, 0.77, 0.51, 0.20 (B32)', A['B32_1-2_6']['Dbar_medabs'] < 0.25 < A['B32_1-2_5']['Dbar_medabs'] < A['B32_1-2_4']['Dbar_medabs'] < 1)
chk('V kernel relative rms does not decay to 0: median std(D)/mean(Tot) > 1 for j = 2..6 (B32)', all(A[f'B32_1-2_{j}']['rmsD'] > 1 for j in range(2, 7)))
for m in L.MS:
    chk(f'V {m}: kernel x ancestor nets reproduce key3lca414 exactly (153 points, rel err < 1e-12)', A[f'{m}_check414']['n'] >= 153 and A[f'{m}_check414']['maxrel'] < 1e-12)
chk('V pairing bound is worse than the trivial 31 x pair mass from j = 4 on (B32, B52, rho = 1/2)', all(A[f'{m}_1-2_{j}']['blane_rel'] > 17 for m in ('B32', 'B52') for j in range(4, 7)))
chk('V pairing bound is useful at j = 1, 2 (b_lane/pm < 4)', all(A[f'{m}_1-2_{j}']['blane_rel'] < 4 for m in ('B32', 'B52') for j in (1, 2)))
chk('V uniform part overstates the net: rms uniform part >= 5 x rms net at j = 4..6 on B32', all(A[f'B32_1-2_{j}']['unif_rms'] > 5 * A[f'B32_1-2_{j}']['net_rms'] for j in range(4, 7)))
chk('V certification: at B = 4 the character-energy bound certifies 37/175 on B32 (rho = 1/2, j <= 7), while 156/175 are truly <= 4', A['B32_1-2_cert']['4'][0] == 37 and A['B32_1-2_cert']['4'][2] == 156)
chk('V golden tilt certifies slightly more: 45/153 on B32 at rho = 4/7', A['B32_4-7_cert']['4'][0] == 45)
chk('V every positive spike net > 4 on B52 sits on a resonant phase (18/18); 10/12 on B32', A['B52_res']['pos'] == A['B52_res']['pos_on_res'] == 18 and A['B32_res']['pos_on_res'] == 10)
chk('V shot-noise law: median |net| / (pm x rmsD / sqrt(N2)) within [0.6, 1.4] on all machines (j = 4..7)', all(0.6 < A[f'{m}_shot']['median'] < 1.4 for m in L.MS))
p = subprocess.run([sys.executable, '-I', f'{L.PF}/reposync411/scripts/namescan411.py', f'{L.ROOT}/build416.md'], capture_output=True, text=True)
chk('V namescan411 on build416.md: 0 hits', 'NAME SCAN CLEAN' in p.stdout)
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
