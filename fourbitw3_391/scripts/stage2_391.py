#!/usr/bin/env python3
"""stage2_391.py -- E1 stage 2: for each fixed i in 1..17 (a >= 1 branch), bound j <= 17 in
   (1 + 2^i) + 2^j + 2^k = 3^a + 3^b + 3^c  with the ghost-cell sieve (ibound391, NF = 2) and refine391 on survivors.
   Branch data (P0 pins):  i = 1: o = 0, a, b, c even, (j, k) one odd one even;  i = 2: o = 1, cells (a, b) even, c odd,
   j, k both odd;  i >= 3: o = 3, all odd, (j, k) one odd one even if i is odd, both odd if i is even.
   Rational ghosts are listed exactly: least representatives (a, b) with E - 3^a - 3^b = 3^g > 0.
   usage: stage2_391.py OUTDIR [i list]"""
import sys, subprocess, os
sys.dont_write_bytecode = True
ps = [5, 17, 41, 193, 257, 59393, 65537]
outd = sys.argv[1]; IS = [int(x) for x in sys.argv[2:]] or list(range(1, 18))
for i in IS:
    E = 1 + 2 ** i
    if i == 1: PAT, CP = 2, 0
    elif i == 2: PAT, CP = 3, 0
    else: PAT, CP = (2 if i % 2 else 3), 1
    # rational ghosts among small exponents
    gh = []
    for a in range(CP, 40, 2):
        for b in range(a, 40, 2):
            R = E - 3 ** a - 3 ** b
            if R > 0:
                g = 0; t = R
                while t % 3 == 0: t //= 3; g += 1
                if t == 1: gh.append((a, b, g))
    args = ['/tmp/ibound391', '2', str(PAT), str(CP), str(E % 2 ** 18)] + [str(E % p) for p in ps] + [str(E)]
    r = subprocess.run(args, capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS='4'))
    fn = f'{outd}/E1_stage2_i{i:02d}.txt'
    open(fn, 'w').write(f'# i = {i}, E = 1 + 2^{i} = {E}, NF = 2, PAT = {PAT}, cell parity {CP}; rational ghosts (a, b, g) with E - 3^a - 3^b = 3^g: {gh}\n' + r.stdout)
    surv = [l for l in r.stdout.splitlines() if l.startswith('SURVIVOR')]
    last = [l for l in r.stdout.splitlines() if l.startswith('cells') or l.startswith('stage-1')]
    print(f'i = {i:>2}: {" | ".join(last)}; survivors {len(surv)}; rational ghosts {gh}', flush=True)
