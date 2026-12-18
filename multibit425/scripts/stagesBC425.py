#!/usr/bin/env python3
"""stagesBC425.py -- E1 stages B and C of the five-bit telescope, both branches (a = 0 and a >= 1) in one run each.
  Stage B: h fixed (1..17), bound i <= 17:  (1 + 2^h) + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c, NF = 3.
  Stage C: (h, i) fixed (h < i <= 17), bound j <= 17:  (1 + 2^h + 2^i) + 2^j + 2^k = ..., NF = 2.
  Parity data (P0 pins), as (cell parity CP, ODDMASK over the number of odd free exponents); the a = 0 branch
  (h <= 2, two odd among h, i, j, k) is merged in by OR-ing its mask; for (h, i) = (1, 2) its cell is {b, c} with the ghost
  on 3^0, which the odd-pair cells cover.
  usage: stagesBC425.py B|C OUTFILE [h list]"""
import sys, subprocess, os
sys.dont_write_bytecode = True
D = '/mnt/project-files/multibit425/scripts/drive425.py'
def maskB(h):
    if h == 1: return 0, 9 | 2
    if h == 2: return 0, 2 | 4
    return 1, (2 if h % 2 == 0 else 9)
def maskC(h, i):
    c0 = h % 2 + i % 2
    if (h, i) == (1, 2): return 1, 1 | 2
    if h == 1: return 0, (5 if i % 2 else 3)
    if h == 2: return 0, (3 if i % 2 else 6)
    return 1, {0: 2, 1: 1, 2: 4}[c0]
def ghosts(E, CP):
    out = []
    for a in range(0, 40):
        for b in range(a, 40):
            R = E - 3 ** a - 3 ** b
            if R > 0:
                g = 0; t = R
                while t % 3 == 0: t //= 3; g += 1
                if t == 1: out.append((a, b, g))
    return out
mode, outp = sys.argv[1], sys.argv[2]; o = open(outp, 'a')
jobs = []
if mode == 'B':
    hs = [int(x) for x in sys.argv[3:]] or list(range(1, 18))
    for h in hs: CP, M = maskB(h); jobs.append((f'h = {h}', 1 + 2 ** h, 3, CP, M))
else:
    for h in range(1, 18):
        for i in range(h + 1, 18): CP, M = maskC(h, i); jobs.append((f'(h, i) = ({h}, {i})', 1 + 2 ** h + 2 ** i, 2, CP, M))
for name, E, NF, CP, M in jobs:
    r = subprocess.run(['python3', '-I', D, str(NF), str(M), str(CP), str(E)], capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
    lines = r.stdout.splitlines()
    surv = [l for l in lines if l.startswith('SURVIVOR')]
    summ = [l for l in lines if l.startswith('stage-1') or l.startswith('cells')]
    o.write(f'== {name}: E = {E}, NF = {NF}, CP = {CP}, ODDMASK = {M}; rational ghosts (a, b, g) with E - 3^a - 3^b = 3^g: {ghosts(E, CP)}\n')
    for l in summ + surv: o.write('   ' + l + '\n')
    o.flush(); print(name, summ[-1] if summ else r.stderr[-300:], len(surv), flush=True)
o.close()
