#!/usr/bin/env python3
"""stageB486.py -- six-bit weight 3, a >= 1, stage B: g <= 17 fixed, the four free bits h < i < j < k all >= 18.
E = 1 + 2^g.  mod 3 pin: odd count among {g, h, i, j, k} is 0 or 3.  mod 8 pin (g >= 3): a, b, c odd -> cells of odd
pairs; for g in {1, 2} the pin does not apply and cells are pairs of any parity (4x the work).
usage: stageB486.py OUT"""
import sys, subprocess, time
sys.dont_write_bytecode = True
BIN = '/tmp/sieve486'; MM = 5 * 17 * 257 * 65537; T = 18
o = open(sys.argv[1], 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
def line(tag, E, m): return f'{tag} {m} {E % (1 << T)} {E % MM} {E % 41} {E % 193} {E % 97} {E % 414721} {E % 23041}\n'
for cp, gs in ((1, range(3, 18)), (-1, (1, 2))):
    jobs = ''
    for g in gs:
        m = sum(1 << n for n in range(5) if n + (g & 1) in (0, 3)); jobs += line(f'g{g}', 1 + (1 << g), m)
    t0 = time.time()
    r = subprocess.run([BIN, '3', '4', str(T), '0', str(cp), 'batch'], input=jobs, capture_output=True, text=True, check=True).stdout
    for l in r.splitlines():
        if l.startswith('JOB') or 'STATE' in l: w(l)
    w(f'cell parity {cp}: g in {list(gs)} done in {time.time() - t0:.0f} s')
o.close()
