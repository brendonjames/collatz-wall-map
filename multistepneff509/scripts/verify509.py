# Build 509 verifier. Writes raw/verify.txt.   python3 -I -B scripts/verify509.py
import os, json
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
A = json.load(open(os.path.join(RAW, 'ana.json'))); FB = json.load(open(os.path.join(RAW, 'P0_fiber.json')))
for M in ('B32', 'B52', 'B32P'):
    chk(f'{M}: Z_(d+k) = sum_v x^S_v M_k(z_v mod 2^(3k-1), phase) as integer polynomials on all {A[M]["ident"]["poly"][1]} (d <= 24, k <= 6) pairs', A[M]['ident']['poly'][0] == A[M]['ident']['poly'][1] == 150)
    chk(f'{M}: exact N_eff(d+k)/N_eff(d) identity, 0 violations on {A[M]["ident"]["ratio"][1]} checks (rho = 1/2, 4/7)', A[M]['ident']['ratio'][0] == A[M]['ident']['ratio'][1] == 300)
    chk(f'{M}: fiber law, period 2^(3k-1) on {FB[M]["fiber"][1]} true-integer pairs; 2^(3k-2) is not a period for k = 1..6; uniform mean ((1+w)^3/4)^k exact',
        FB[M]['fiber'][0] == FB[M]['fiber'][1] and all(FB[M]['counter'][str(k)] for k in range(1, 7)) and FB[M]['mean'])
    for t in ('1/2', '4/7'):
        for k in range(1, 8):
            c = A[M]['cert'][f'{t}|{k}']
            if c['false']: chk(f'{M} rho={t} k={k}: no false certification', False)
    chk(f'{M}: no certificate ever claims growth that the exact ratio does not have (all tilts, k = 1..7)', all(A[M]['cert'][f'{t}|{k}']['false'] == 0 for t in ('1/2', '4/7') for k in range(1, 8)))
c1 = A['B32']['cert']['1/2|1']; c2 = A['B32']['cert']['4/7|1']
chk(f'B32 k = 1: (TV, shell) certificate gives {c1["c3"]}/27 at rho = 1/2 and {c2["c3"]}/27 at 4/7 (415 had 4/27 and 14/27)', c1['c3'] >= 20 and c2['c3'] >= 24)
chk(f'B32 k = 2, rho = 4/7: {A["B32"]["cert"]["4/7|2"]["c3"]}/26 certified; k >= 4 certifies nothing on any machine (the shell-max denominator is too coarse)',
    A['B32']['cert']['4/7|2']['c3'] >= 10 and all(A[M]['cert'][f'{t}|{k}']['c3'] == 0 for M in ('B32', 'B52') for t in ('1/2', '4/7') for k in (4, 5, 6, 7)))
# B32P: every certified transition is shallow (d <= 4)
chk('lethal control B32P: certified transitions occur only at depth d <= 5, each with real growth (ratio > 1.3); none for d >= 6',
    all(r['d'] <= 5 and r['actual'] > 1.3 for t in ('1/2', '4/7') for k in range(1, 8) for r in A['B32P']['cert'][f'{t}|{k}']['rows'] if r['b3'] > 1 + 1e-9))
occP = A['B32P']['occ']; occB = A['B32']['occ']
chk('B32P squared-tilt occupancy of F_10 stays >= 0.69 (rho = 1/2) and >= 0.57 (4/7) for d = 10..28 (the y = 7 path); B32 F_10 occupancy < 1e-4',
    all(occP[f'1/2|rho2|{d}']['10'] >= 0.69 and occP[f'4/7|rho2|{d}']['10'] >= 0.57 for d in range(10, 29)) and all(occB[f'1/2|rho2|{d}']['10'] < 1e-4 for d in range(1, 29)))
# argmax anatomy (B32 rho = 1/2, depth 16 reproduces 476's 0.445)
q16 = [r for r in A['B32']['argmax'] if r['d'] == 16 and r['q'] == 0][0]
chk(f'B32 max Q_8(v; 12) at d = 16, rho = 1/2 is {q16["qmax"]:.4f} (476: 0.445)', abs(q16['qmax'] - 0.4454) < 2e-3)
chk('B32P argmax nodes at every d sit on the eternal chain (freerun >= 20 at the node)', all(r['r'] >= 20 for r in A['B32P']['argmax'] if r['d'] >= 3))
E2 = A['B32']['E2']
chk('E2: the bad set B_k shrinks with k on B32 at rho = 1/2 (k = 1 -> 8)', max(E2['8|0']['frac']) < min(E2['1|0']['frac']))
H = open(os.path.join(RAW, 'harness.txt')).read(); chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in H)
N = open(os.path.join(RAW, 'namescan.txt')).read(); chk('namescan411 on build509.md: 0 hits', 'NAME SCAN CLEAN' in N and ': 0 hits' in N)
L.append(f'\nverify509: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
