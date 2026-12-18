"""Build 415 E3 verifier: python3 -I key3_round4.py --verify.  Re-checks the P0 algebra from scratch (exact), recomputes
a few tree points from the count dump if present, and checks the stored E1/E2 numbers.  Prints PASS/FAIL per check."""
import sys, json, os, subprocess; sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import lib415 as L
from fractions import Fraction as Fr
res = []
def chk(name, ok): res.append((name, bool(ok))); print(f'[{"PASS" if ok else "FAIL"}] {name}')
H = Fr(1, 2)
# ---- algebra
for rho in L.RHOS + [Fr(1, 3), Fr(3, 5)]:
    pass
ok = all(L.ratio_of(r, (1 - r) / 4) == L.mu(r) for r in L.RHOS + [Fr(1, 3), Fr(3, 5)])
chk('V01 uniform coins give mu(rho) = (1+rho)^3/4 through the general step law (6 tilts, exact)', ok)
ok = all((1 + r) * (p0 + r * (1 - p0 - p3) + r * r * p3) == L.ratio_of(r, p0 - r * p3)
         for r in L.RHOS for p0 in (Fr(0), Fr(1, 5), Fr(1, 2)) for p3 in (Fr(0), Fr(1, 7), Fr(1, 3)))
chk('V02 general step law identity rho(1+rho) + (1-rho^2)(p0 - rho p3), 36 exact instances', ok)
chk('V03 rho = 1/2 reduces to 3/4 + (3/8)(2p0 - p3)', all(L.ratio_of(H, p - H * q) == Fr(3, 4) + Fr(3, 8) * (2 * p - q) for p in (Fr(0), Fr(1, 3)) for q in (Fr(0), Fr(1, 4))))
chk('V04 rho = 1/4 reduces to 5/16 + (15/64)(4p0 - p3) (Build 414)', all(L.ratio_of(Fr(1, 4), p - q / 4) == Fr(5, 16) + Fr(15, 64) * (4 * p - q) for p in (Fr(0), Fr(1, 3)) for q in (Fr(0), Fr(1, 4))))
chk('V05 every landing table has uniform mean (1 - rho)/4, all machines, 5 tilts', all(sum(L.xtab(m, r)) / 8 == (1 - r) / 4 for m in L.MS for r in L.RHOS + [Fr(1, 4)]))
chk('V06 each child coin appears exactly twice in c\'(b), all machines', all(sorted(L.child_coins(m)) == [0, 0, 1, 1, 2, 2, 3, 3] for m in L.MS))
chk('V07 theta3(1/2) = 5/36 on B32, B52 and 5/24 on B32P (Build 407 X-bar reproduced)', L.theta3('B32', H) == Fr(5, 36) == L.theta3('B52', H) and L.theta3('B32P', H) == Fr(5, 24))
chk('V08 theta3 exact values 759/17500, 41/1452, 109/7200 at 9/16, 4/7, 11/19 (B32)', [L.theta3('B32', r) for r in L.RHOS[1:]] == [Fr(759, 17500), Fr(41, 1452), Fr(109, 7200)])
chk('V09 theta3 falls monotonically to 0 as rho -> 2^(2/3) - 1 (B32, 20 rational tilts)', all(L.theta3('B32', Fr(k, 40)) > L.theta3('B32', Fr(k + 1, 40)) for k in range(10, 23)) and L.theta3('B32', Fr(47, 80)) < 0)
chk('V10 k = 1 constants kappa = 5/9, CV^2 = 19/81 at rho = 1/2 (Build 413)', L.kappa_cv2(H) == (Fr(5, 9), Fr(19, 81)))
chk('V11 mu(rho) < 1 at 4/7 and 11/19, > 1 at 3/5', L.mu(Fr(4, 7)) < 1 and L.mu(Fr(11, 19)) < 1 and L.mu(Fr(3, 5)) > 1)
chk('V12 g_eff(rho^2) < 1 at rho = 1/2 and 9/16 (outside window), > 1 at 4/7 and 11/19 (inside), exact', L.geff(Fr(1, 4)) < 1 and L.geff(Fr(81, 256)) < 1 and L.geff(Fr(16, 49)) > 1 and L.geff(Fr(121, 361)) > 1)
chk('V13 g_eff(1/4) = 15625/19652 exactly (queue number)', L.geff(Fr(1, 4)) == Fr(15625, 19652))
chk('V14 window edges: g_eff(0.56977^2) < 1 < g_eff(0.56979^2) and mu(0.58740) < 1 < mu(0.58741)', L.geff(Fr(56977, 100000) ** 2) < 1 < L.geff(Fr(56979, 100000) ** 2) and L.mu(Fr(58740, 100000)) < 1 < L.mu(Fr(58741, 100000)))
# ---- stored tree data
E = json.load(open(f'{L.RAW}/E1.json'))['E1']; E2 = json.load(open(f'{L.RAW}/E2.json'))
chk('V15 exact step law 56/56 and landing identity 56/56 for all 12 (machine, tilt) runs', all(E[k]['nstep'] == 56 and E[k]['nland'] == 56 for k in E))
chk('V16 N_eff(28) at rho = 1/2: B32 328,586, B52 266,832 (Build 413/414 reproduced)', round(E['B32_1/2']['N1_28']) == 328586 and round(E['B52_1/2']['N1_28']) == 266832)
chk('V17 rho = 1/2 N_eff growth certified on 4/27 (B32) and 5/27 (B52) (Build 414 reproduced)', E['B32_1/2']['certN'] == 4 and E['B52_1/2']['certN'] == 5)
chk('V18 golden tilts raise certified N_eff growth to >= 13/27 on B32 (4/7: 14, 11/19: 14)', E['B32_4/7']['certN'] == 14 and E['B32_11/19']['certN'] == 14)
chk('V19 but 9/16, outside the window, already gets 13/27: the window edge is not the cause', E['B32_9/16']['certN'] == 13)
chk('V20 Z contraction certified most at rho = 1/2 (B32 21/27) and least at 11/19 (12/27)', E['B32_1/2']['certZ_tv'] == 21 and E['B32_11/19']['certZ_tv'] == 12)
chk('V21 B32P: 0 certified levels of either kind at every tilt (control)', all(E[f'B32P_{r}']['certZ_tv'] == 0 and E[f'B32P_{r}']['certN'] == 0 for r in L.RHOS))
chk('V22 squared-tilt ball count grows on B32 at rho = 1/2 (x1.197) despite mean-field 0.795', 1.19 < E['B32_1/2']['N2rate'] < 1.21)
chk('V23 squared-tilt ball count frozen on B32P at every tilt (< x1.0)', all(E[f'B32P_{r}']['N2rate'] < 1.0 for r in L.RHOS))
chk('V24 node-uniform split certificate is weak: < 120 balls on B32 and B52 at every tilt', all(E2[m][r]['cert'] < 120 for m in ('B32', 'B52') for r in E2[m] if r != 'exact_ok'))
chk('V25 max split a reaches > 0.99 at some depth on B32 (rho = 1/2)', max(E2['B32']['1/2']['amax']) > 0.99)
chk('V26 argmax splits re-derived exactly at depths 14..27 on all machines', all(E2[m]['exact_ok'] == 14 for m in L.MS))
# ---- fresh recomputation from the dump, if present
if os.path.exists(f'{L.TMP}/cnt_B32.bin'):
    v, _ = L.law('B32', 28, H); chk('V27 fresh: TV3(nu_28^(1/2)) on B32 matches stored', abs(float(L.tv(L.landing('B32', 28, H, v))) - E['B32_1/2']['tv'][28]) < 1e-12)
    chk('V28 fresh: Z_28(4/7) on B32 matches stored exact rational', str(L.Z('B32', 28, Fr(4, 7))) == E['B32_4/7']['Zexact28'])
else:
    print('(count dump absent: run run_tree415.sh for V27-V28)')
# ---- name scan
p = subprocess.run([sys.executable, '-I', f'{L.PF}/reposync411/scripts/namescan411.py', f'{L.ROOT}/build415.md'], capture_output=True, text=True)
chk('V29 namescan411 on build415.md: 0 hits', 'NAME SCAN CLEAN' in p.stdout)
n = sum(ok for _, ok in res); print(f'\n{n}/{len(res)} checks passed'); sys.exit(0 if n == len(res) else 1)
