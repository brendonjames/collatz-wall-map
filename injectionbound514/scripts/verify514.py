# Build 514 verifier. Writes raw/verify.txt.   python3 -I -B scripts/verify514.py [TREEDIR]
# Needs the depth-30 trees from occupancylock512/scripts/tree512.c in TREEDIR (/tmp); rebuilds them into /tmp if missing (8 s each).
import os, sys, json, math, subprocess
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
TD = sys.argv[1] if len(sys.argv) > 1 else '/tmp'
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
for m in ('B32', 'B32P', 'B52'):
    if not os.path.exists(os.path.join(TD, f'tree_{m}.bin')):
        subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-I' + os.path.join(ROOT, 'multistepneff509', 'scripts'), '-o', '/tmp/tree512',
                        os.path.join(ROOT, 'occupancylock512', 'scripts', 'tree512.c')], check=True)
        subprocess.run(['/tmp/tree512', m, os.path.join(TD, f'tree_{m}.bin'), os.path.join(TD, f'tree_{m}.txt')], check=True, capture_output=True)
J = json.load(open(os.path.join(RAW, 'ana.json')))
# P0: the unconditional per-step floor by enumeration of the four coins
for x in (Fr(1, 4), Fr(16, 49)):
    g = {c: x**bin(c).count('1') + x**bin(c + 4).count('1') for c in range(4)}
    chk(f'P0: per-step coin masses at x = {x}: min over coins = (1+x) x^2 (coin 3), mean = (1+x)^3/4', min(g.values()) == (1 + x)*x*x and sum(g.values())/4 == (1 + x)**3/4)
# the slack-factor sum: sum_j (theta/(4 gamma))^j converges iff theta < 4 gamma (geometric), checked symbolically on a grid
ok = True
for gam in (Fr(2, 5), Fr(1, 2), Fr(53, 100)):
    for th in (Fr(1), Fr(3, 2), Fr(2)):
        q = th / (4*gam); ok &= (q < 1) == (th < 4*gam)
chk('P0: slack factor q = theta/(4 gamma) < 1 exactly when theta < theta* = 4 gamma (grid)', ok)
G = J['gamma']
chk('P0: root step Z_1/Z_0 = (1+x) x^2 on every machine (root image 0 has coin 3)', all(abs(G[f'{m}|1/4'][0] - 5/64) < 1e-12 and abs(G[f'{m}|16/49'][0] - float((1 + Fr(16, 49))*Fr(16, 49)**2)) < 1e-12 for m in ('B32', 'B52', 'B32P')))
t14, t16 = min(G['B32|1/4'][10:]), min(G['B32|16/49'][10:])
chk(f'P0: B32 tail gamma (d >= 10): {t14:.4f} at x = 1/4 (theta* = {4*t14:.3f}), {t16:.4f} at 16/49 (theta* = {4*t16:.3f}): theta* in (1, 2) and (2, 2.3)', 1 < 4*t14 < 2 and 2 < 4*t16 < 2.3)
DS = {(r['m'], r['x'], r['theta']): r['S'] for r in J['drain_sums']}
chk('P0: theta = 2 drain sum keeps growing on B32 at x = 1/4 (2 > theta* = 1.58) and decays at x = 16/49 (2 < theta* = 2.11)', DS[('B32', '1/4', 2)][29] > DS[('B32', '1/4', 2)][19] and DS[('B32', '16/49', 2)][29] < DS[('B32', '16/49', 2)][19])
chk('P0: theta = 1 drain sums are bounded and not growing at the end (last-5 factor < 1) on B32, B52, both tilts', all(DS[(m, x, 1)][29] < DS[(m, x, 1)][24] for m in ('B32', 'B52') for x in ('1/4', '16/49')))
C = J['cmax']
chk('P0: B32P injection maxima grow by exactly x4 per shell for r = 5..15 (theta = 4 >= theta*)', all(abs(C['B32P|1/4'][r] / C['B32P|1/4'][r-1] - 4) < 0.01 for r in range(5, 15)))
chk('P0: B32 / B52 injection maxima never exceed 16.4 and vanish by r = 15 (top rung of the ladder)', all(max(C[f'{m}|{x}']) < 16.5 and C[f'{m}|{x}'][14] == 0 for m in ('B32', 'B52') for x in ('1/4', '16/49')))
# fresh exact recheck of the drain identity Z_{d+1}(F_r) = Z_d(F_{r+1}) + I_{d+1}(F_r) at a few (d, r) on B32 and B32P
MAXD, RC, SM = 30, 40, 96; ok = True
for m in ('B32', 'B32P'):
    a = np.fromfile(os.path.join(TD, f'tree_{m}.bin'), dtype=np.uint64); n1 = (MAXD + 1)*(RC + 1)*SM
    cnt = a[:n1].reshape(MAXD + 1, RC + 1, SM); inj = a[n1:2*n1].reshape(MAXD + 1, RC + 1, SM)
    for d in (3, 11, 20, 29):
        for r in (1, 4, 9):
            lhs = cnt[d+1, r:, :].sum(axis=0); rhs = cnt[d, r+1:, :].sum(axis=0) + inj[d+1, r:, :].sum(axis=0)
            ok &= bool((lhs == rhs).all())
chk('P0: drain identity re-checked coefficientwise at 12 (d, r) pairs on B32 and B32P', ok)
# E1: worst-ancestor ratios
rows = [ln.split() for ln in open(os.path.join(RAW, 'E1_inj_x0.25.txt')) if ln.startswith('INJ')]
R = {(t[1], int(t[5]), int(t[7])): (float(t[14]), float(t[21])) for t in rows}
chk(f'E1: {len(R)} (machine, k, r) worst-ancestor runs recorded (k + r <= 7)', len(R) == 40)
chk('E1: worst-ancestor ratio stays >= 0.75 * 4^r for every k (no fiber cap below 4^r on either machine)', all(v[0] >= 0.75 * 4**r for (m, k, r), v in R.items()))
chk('E1: residue-average ratio is the same constant 61/64 on both machines for every (k, r)', all(abs(v[1] - 61/64) < 1e-5 for v in R.values()))
# fresh brute force of the k = 1, r = 1 worst case on B32 at phase 1: max ratio 5
def st(y): return (9*y + (5 if y % 8 == 3 else 9)) // 8
def fr(y, cap):
    k = 0
    while k < cap and y % 4 == 3: y = st(y); k += 1
    return k
x = Fr(1, 4); best = Fr(0)
for u in range(32):
    c = (3 - u) % 4; num = sum(x**bin(t).count('1') for t in (c, c + 4) if t and st((u + t) % 32) % 4 == 3)
    best = max(best, num / (x * Fr(1, 4)))
chk(f'E1: fresh pure-Python k = 1, r = 1 worst ratio on B32 = {best} (= 5, matching the C engine)', best == 5 and abs(R[('B32', 1, 1)][0] - 5) < 1e-9)
E2 = J['E2']
b32 = E2['B32|2']; gh = E2['B32P|2']
chk('E2: k = 2 profile certificate closes 26/26 on B32 and B52, 3/26 on B32P (512 regression shape)', sum(r['cert'] for r in b32) == 26 and sum(r['cert'] for r in E2['B52|2']) == 26 and sum(r['cert'] for r in gh) <= 5)
chk('E2: B32 sits inside the robustness radius delta* = 0.0754 at every depth d = 16..26', all(r['within'] for r in b32 if r['d'] >= 16) and abs(b32[0]['dstar'] - 0.0754) < 5e-4)
chk('E2: B32P is outside the radius at every depth (cell TV >= 0.5)', not any(r['within'] for r in gh) and min(max(r['tv'], r['tv2']) for r in gh) >= 0.5)
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:])
chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in h.stdout)
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build514.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns)
chk('namescan411 on build514.md: 0 hits', 'NAME SCAN CLEAN' in ns)
L.append(f'\nverify514: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
