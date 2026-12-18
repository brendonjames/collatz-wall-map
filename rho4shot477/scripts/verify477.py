# Build 477 verifier. Writes raw/verify.txt.  python3 -I -B scripts/verify477.py
import os, json, math
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
A = json.load(open(os.path.join(RAW, 'ana.json')))
# 1. the bound holds at every archived point, and our Z(rho^2), Dbar reproduce 446
tot = sum(len(v['rows']) for v in A.values()); viol = sum(v['viol'] for v in A.values())
chk(f'rho^4 shot bound >= exact shot at all {tot} (machine, tilt, m, j) points (violations {viol})', viol == 0 and tot == 774)
chk('Z_n(rho^2) and Dbar_j(d) from this build agree with ballcov446 on all 6 (machine, tilt) runs', all(v['zok'] and v['dok'] for v in A.values()))
# 2. independent exact check of Z_n(rho^4) at rho = 1/2 by a fresh Python tree (B32 and B32P, n <= 12)
def tree_Z(m, n, pw):
    P = 9
    def step(y):
        if m == 'B32': return (9*y + 5) >> 3 if y & 7 == 3 else (9*y + 9) >> 3
        return (9*y + 5) >> 3 if y & 7 == 3 else (9*y - 7) >> 3
    lev = [(0, 0)]; Z = [Fr(1)]
    for d in range(n):
        nxt = []
        for S, z in lev:
            c = (3 - (z & 3)) & 3
            nxt.append((S + bin(c).count('1'), step(z + c * P**d))); nxt.append((S + bin(c + 4).count('1'), step(z + (c + 4) * P**d)))
        lev = nxt; Z.append(sum(Fr(1, 2**(pw*S)) for S, z in lev))
    return Z
for m in ('B32', 'B32P'):
    Z4 = tree_Z(m, 12, 4); Z2 = tree_Z(m, 12, 2); ok = True
    for l in open(os.path.join(RAW, f'bound_{m}_1-2.txt')):
        t = l.split()
        if t[0] == 'Z' and int(t[1]) <= 12:
            n = int(t[1]); ok &= abs(float(Z2[n]) - float(t[2])) <= 1e-14 * float(Z2[n]) and abs(float(Z4[n]) - float(t[3])) <= 1e-14 * float(Z4[n])
    chk(f'{m}: Z_n(rho^2), Z_n(rho^4) at rho = 1/2 equal exact Fractions from an independent tree to 1e-14 relative, n <= 12', ok)
# 3. starvation drives the decay; the ghost does not decay
b = A['B32_1-2']; g = A['B32P_1-2']
chk(f'B32 rho=1/2: ball count N_d grows x{b["nrate"]:.3f}/level (> 1.2), so the bound shrinks x{b["nrate"]**-0.5:.3f}/level at fixed j', b['nrate'] > 1.2)
chk(f'B52 both tilts and B32 rho=4/7: N_d growth > 1.15/level', all(A[k]['nrate'] > 1.15 for k in ('B52_1-2', 'B52_4-7', 'B32_4-7')))
chk(f'lethal control B32P: N_d flat (x{g["nrate"]:.4f} and x{A["B32P_4-7"]["nrate"]:.4f}), bound does not decay', abs(g['nrate'] - 1) < 0.01 and abs(A['B32P_4-7']['nrate'] - 1) < 0.01)
r = {x['m']: x for x in b['rows'] if x['j'] == 2}
chk('B32 rho=1/2, j = 2: bound falls from m = 12 to m = 24 (2.80 -> 0.58)', r[24]['bound'] < 0.25 * r[12]['bound'])
rg = {x['m']: x for x in g['rows'] if x['j'] == 2}
chk('B32P rho=1/2, j = 2: bound is flat and nearly tight (within 4% of the exact shot at m = 24)', abs(rg[24]['bound'] - rg[12]['bound']) < 0.02 and rg[24]['bound'] < 1.04 * rg[24]['shot'])
chk('the bound is loose by a growing factor in j on B32 (bound/shot > 50 at j = 6, m = 16)', [x for x in b['rows'] if x['j'] == 6 and x['m'] == 16][0]['bound'] > 50 * [x for x in b['rows'] if x['j'] == 6 and x['m'] == 16][0]['shot'])
# 4. root-trunk split
for k in ('B32_1-2', 'B32_4-7', 'B52_1-2', 'B52_4-7'):
    t = A[k]['trunk']
    chk(f'{k}: excising the top 4 trunk levels cuts pooled sum|cross| from {A[k]["cross_all_abs"]:.2f} to {t["4"]["deep_abs"]:.2f} shot units (< 1.2, < half)',
        t['4']['deep_abs'] < 1.2 and t['4']['deep_abs'] < 0.5 * A[k]['cross_all_abs'])
    chk(f'{k}: worst single point deep sum|cross|/shot^2 at r0 = 4 is {t["4"]["worst_point"]:.2f} <= 3.5 (and decreasing in r0)',
        t['4']['worst_point'] <= 3.5 and t['0']['worst_point'] >= t['2']['worst_point'] >= t['4']['worst_point'] >= t['6']['worst_point'])
chk('B32P: cross terms negligible at every r0 (sum|cross| < 0.1 shot units)', A['B32P_1-2']['cross_all_abs'] < 0.1 and A['B32P_4-7']['cross_all_abs'] < 0.1)
# 5. calendar
C = json.load(open(os.path.join(RAW, 'E2_calendar.json')))
for M in ('B32', 'B52', 'B32P'):
    js = sorted(int(j) for j in C[M])
    chk(f'{M}: exact period 8^j for j = {js}', all(C[M][str(j)]['period_is_8j'] for j in js) and 5 in js)
    chk(f'{M}: exact zero phase sum of Dbar_j over one period, j = {js}', all(C[M][str(j)]['phase_sum_zero'] for j in js))
    chk(f'{M}: j = 2..4 calendar identical to ballcov446 (period, resonant list, never-collide count, max)', all(C[M][str(j)].get('match446') for j in (2, 3, 4)))
L.append(f'\nverify477: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
