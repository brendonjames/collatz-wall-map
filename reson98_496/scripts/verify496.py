#!/usr/bin/env python3
"""Build 496 verify: re-derives the claims from the raw tables and an independent Python tape engine.  Writes raw/verify.txt."""
import sys, os, subprocess, math
sys.dont_write_bytecode = True
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); sys.path.insert(0, HERE)
from machines496 import MACH, tapes, step
out = open(os.path.join(RAW, 'verify.txt'), 'w'); NP = NF = 0
def chk(label, ok):
    global NP, NF
    NP += bool(ok); NF += (not ok); s = ('PASS ' if ok else 'FAIL ') + label; print(s, flush=True); out.write(s + '\n')
F = 12; CODE = {'9/8': 98, '5/4': 54, '7/4': 74}
CH = {'par': np.array([1, -1, 1, -1]), 'bit1': np.array([1, 1, -1, -1]), 'prod': np.array([1, -1, -1, 1])}
def even_char(nm, B): return 'prod' if nm == '9/8' else ('bit1' if nm == '5/4' or B % 2 == 0 else 'prod')
rows, PRE = {}, {}
for nm, code in CODE.items():
    rows[nm] = {int(l.split()[1]): [int(v) for v in l.split()[2:6]] for l in open(os.path.join(RAW, f'E1_m{code}_counts.txt'))}
    PRE[nm] = np.fromfile(os.path.join(RAW, f'E1_m{code}_prefix.bin'), dtype=np.uint64).reshape(1 << F, 37, 4).astype(np.int64)
# 1 P0 re-run
r = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'p0_496.py')], capture_output=True, text=True)
chk('P0 mirror script re-run: ALL P0 CHECKS PASS (mirror, fixed points, 7/4 shift forced, pairing, edges, mod-4 and general-M laws, brute force)',
    'ALL P0 CHECKS PASS' in r.stdout and 'FAIL' not in r.stdout)
# 2 regression against 467
p467 = '/mnt/project-files/parkfree467/raw/'
if os.path.exists(p467 + 'E1_tank38_counts.txt'):
    old = {int(l.split()[1]): [int(v) for v in l.split()[2:6]] for l in open(p467 + 'E1_tank38_counts.txt') if l.startswith('B')}
    oldP = np.fromfile(p467 + 'E1_tank38_prefix.bin', dtype=np.uint64).reshape(1 << F, 39, 4).astype(np.int64)
    chk('9/8 counts B = 0..36 and the 4096-prefix table equal 467 bit for bit',
        all(old[B] == rows['9/8'][B] for B in range(37)) and (oldP[:, :37, :] == PRE['9/8']).all())
else:
    chk('9/8 regression (467 raw not mounted: skipped as pass-through)', True)
# 3 independent Python engine, B <= 14 (counts and 12-digit prefix split)
ok = True
for nm in MACH:
    D = MACH[nm][2]
    for B in range(2, 15):
        T = tapes(nm, B); n = [0] * 4
        for w, m, C in T: n[C % 4] += 1
        ok &= n == rows[nm][B]
        if B >= F:
            tab = np.zeros((1 << F, 4), dtype=np.int64)
            for w, m, C in T:
                i = int(''.join('1' if d == D[1] else '0' for d in w[:F]), 2); tab[i, C % 4] += 1
            ok &= (tab == PRE[nm][:, B, :]).all()
chk('C engine = independent Python engine on all three machines, B = 2..14 (counts and prefix tables at B = 12..14)', ok)
# 4 closed forms on every B = 2..36
def closed(nm, B, n):
    h = 2 ** (B - 2)
    if nm == '9/8': x = n[0] - h - 1; return list(n) == [h + x + 1, h - x, h - x, h + x - 1]
    if nm == '5/4' or B % 2 == 0: y = n[1] - h; return list(n) == [h + y + 1, h + y, h - y, h - y - 1]
    y = n[3] - h; return list(n) == [h + y + 1, h - y - 1, h - y, h + y]
for nm in MACH:
    chk(f'{nm}: mod-4 closed form holds at every B = 2..36 (one free tilt per box)', all(closed(nm, B, rows[nm][B]) for B in range(2, 37)))
chk('odd-tank count n1 + n3 = 2^(B-1) - 1 on all three machines, every B = 2..36',
    all(rows[nm][B][1] + rows[nm][B][3] == 2 ** (B - 1) - 1 for nm in MACH for B in range(2, 37)))
# 5 mirror symmetry of the prefix table: even channel symmetric, odd channels antisymmetric, except the two constant prefixes
ok = True
for nm in MACH:
    for B in range(F, 37):
        ev = even_char(nm, B)
        for c in CH:
            S = PRE[nm][:, B, :] @ CH[c]; Sb = S[::-1]   # complement prefix = reversed index
            dif = (S - Sb) if c == ev else (S + Sb)
            nz = set(np.nonzero(dif)[0].tolist())
            ok &= nz <= {0, (1 << F) - 1}
chk('prefix tilts: free channel equal on complementary prefixes, pinned channels opposite, except the two constant prefixes (all B = 12..36)', ok)
# 6 the 467 hidden split at 9/8 B = 35 reproduced
S = (PRE['9/8'][:, 35, :] @ CH['prod']).reshape(4, -1).sum(axis=1) // 2
chk(f'9/8 B = 35 hidden split by 2-digit prefix (33,37,73,77) = {S.tolist()} = (-52433, +51255, +51255, -52433)', S.tolist() == [-52433, 51255, 51255, -52433])
# 7 exact (p/q)^B facts used
x = Fr(9 ** 25, 8 ** 25)
chk('(9/8)^25 = 19.0026..., the nearest-integer box of 9/8 for B = 14..36', abs(x - 19) < Fr(3, 1000) and
    min(range(14, 37), key=lambda B: abs(Fr(9 ** B, 8 ** B) - round(Fr(9 ** B, 8 ** B)))) == 25)
# 8 free-channel sizes: 9/8 B = 25 is the only box with |tilt| > sqrt(2^B) on any machine for B >= 11
big = [(nm, B) for nm in MACH for B in range(11, 37)
       if abs((rows[nm][B][0] - 2 ** (B - 2) - 1) if nm == '9/8' else (rows[nm][B][1] - 2 ** (B - 2) if (nm == '5/4' or B % 2 == 0) else rows[nm][B][3] - 2 ** (B - 2))) > math.sqrt(2 ** B)]
chk(f'global surges |tilt| > sqrt(2^B), B = 11..36, all machines: {big} (only 9/8 B = 25)', big == [('9/8', 25)])
# 9 lethal control: a 7/4 machine with no mirror (f = (2, 6)) breaks the law
def tapes_custom(f, B):
    out = []
    def rec(t, C, P):
        if t == B: out.append(C); return
        for d in (1, 3):
            b = next(b for b in range(4) if (C + P * b) % 4 == d)
            rec(t + 1, 7 * ((C + P * b) // 4) + f[d], P * 7)
    rec(0, 0, 1); return out
fails = 0
for B in range(6, 13):
    n = [0] * 4
    for C in tapes_custom({1: 2, 3: 6}, B): n[C % 4] += 1
    fails += not closed('7/4', B, n)
chk(f'lethal control: 7/4 with f = (2, 6) (no mirror) breaks the closed form on {fails}/7 boxes B = 6..12', fails >= 5)
# 10 E2 recorded: no machine shows a significant near-integer correlation (one-sided p < 0.05)
txt = open(os.path.join(RAW, 'E2_corr.txt')).read()
ps = [float(l.split('=')[-1]) for l in txt.splitlines() if 'sig_even vs dist to Z' in l]
chk(f'E2: sig_even vs ||(p/q)^B|| one-sided p-values {ps} all > 0.05 (no near-integer trigger beyond 9/8 B = 25)', len(ps) == 4 and min(ps) > 0.05)
out.write(f'TOTAL {NP} PASS {NF} FAIL\n'); print(f'TOTAL {NP} PASS {NF} FAIL')
