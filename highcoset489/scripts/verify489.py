#!/usr/bin/env python3
"""Build 489 verifier -> highcoset489/raw/verify.txt only.  Run: python3 -I -B verify489.py [DIR]"""
import os, sys, json, subprocess
sys.dont_write_bytecode = True
import numpy as np
D = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/highcoset489'
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
R = {int(k): v for k, v in json.load(open(D + '/raw/E1_spectrum.json')).items()}
RHO406 = {3: 0.606, 4: 0.504, 5: 0.409, 6: 0.347, 7: 0.293, 8: 0.227, 9: 0.205, 10: 0.164, 11: 0.158, 12: 0.119}
chk('exact rho_k reproduces 406 (k = 3..12, 3 digits)', all(abs(R[k]['rho'] - v) < 6e-4 for k, v in RHO406.items()))
# direct brute-force J at the argmax alpha (independent of the FFT path)
ok = True
for k in range(3, 10):
    M = 3 ** (k + 1); al, A0 = R[k]['arg']
    J = 0
    for t in range(3 ** (k - 1)):
        y = pow(A0 + 3 * t, -1, M); x = al * y % M
        f = np.exp(2j * np.pi * x / M)
        for s in range(2, k + 1): f *= 4 * np.cos(np.pi * (x % 3 ** s) / 3 ** s) ** 2
        J += f
    ok &= abs(abs(J) / 6 ** (k - 1) - R[k]['rho']) < 1e-9
chk('brute-force J at each recorded argmax equals the FFT value (k = 3..9)', ok)
chk('both proved upper bounds (spectral, additive-shift) sit above rho_k at every k, and both GROW with k (no route)', all(R[k]['spec'] >= R[k]['rho'] and R[k]['add'] >= R[k]['rho'] for k in R) and R[14]['spec'] > R[3]['spec'] and R[14]['add'] > R[3]['add'])
chk('moment bounds are valid upper bounds: (|U| mean|J|^2p)^(1/2p) >= rho_k for p = 2, 3, 4', all(R[k]['N'] ** 0.25 * R[k]['l4'] >= R[k]['rho'] - 1e-12 and R[k]['N'] ** (1 / 6) * R[k]['l6'] >= R[k]['rho'] - 1e-12 and R[k]['N'] ** 0.125 * R[k]['l8'] >= R[k]['rho'] - 1e-12 for k in R))
r8 = (R[14]['l8'] / R[10]['l8']) ** 0.25; r4 = (R[14]['l4'] / R[10]['l4']) ** 0.25; rr = (R[14]['rms'] / R[10]['rms']) ** 0.25
chk('per-k decay (k = 10 -> 14): RMS ~ 0.71 (diagonal 2^(-1/2)), L4 < 3^(-1/4) = 0.760, L8 < 3^(-1/8) = 0.872', 0.69 < rr < 0.73 and r4 < 0.760 and r8 < 0.872, f'RMS {rr:.4f}, L4 {r4:.4f}, L8 {r8:.4f}')
chk('new exact maxima: rho_13 = 0.111216, rho_14 = 0.086561', abs(R[13]['rho'] - 0.111216) < 1e-6 and abs(R[14]['rho'] - 0.086561) < 1e-6)
# exact diagonal constant: sum over all x mod 3^k of prod_(s=2..k) (4cos^2(pi x/3^s))^2 = 3^k 6^(k-1)
ok = True
for k in range(3, 11):
    x = np.arange(3 ** k); P = np.ones(len(x))
    for s in range(2, k + 1): P *= (4 * np.cos(np.pi * (x % 3 ** s) / 3 ** s) ** 2) ** 2
    ok &= abs(P.sum() / (3 ** k * 6 ** (k - 1)) - 1) < 1e-9
chk('diagonal identity: sum_x prod (4cos^2)^2 = 3^k 6^(k-1) exactly (k = 3..10)', ok)
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + f'\n{nok}/{nall} PASS\n')
print('\n'.join(out)); print(f'{nok}/{nall} PASS')
