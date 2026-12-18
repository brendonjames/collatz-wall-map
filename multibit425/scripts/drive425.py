#!/usr/bin/env python3
"""drive425.py -- computes the residues of E (or of a planted E') and calls ibound425.
usage: drive425.py NF ODDMASK CP E [STEP] [plant a b c x1 .. xNF | cell a b]   (plant: E' = 3^a + 3^b + 3^c - sum 2^x, cell {a, b})"""
import sys, subprocess, os
sys.dont_write_bytecode = True
PS = [65537, 257, 5, 17, 41, 193, 59393, 97, 414721]
NF, MASK, CP, E = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
STEP = sys.argv[5] if len(sys.argv) > 5 else '1'; extra = []
if len(sys.argv) > 6 and sys.argv[6] == 'plant':
    a, b, c = map(int, sys.argv[7:10]); xs = list(map(int, sys.argv[10:10 + NF]))
    E = 3 ** a + 3 ** b + 3 ** c - sum(2 ** x for x in xs)
    extra = [str(a % 65536), str(b % 65536)]; STEP = '1'
elif len(sys.argv) > 6 and sys.argv[6] == 'cell':
    extra = [sys.argv[7], sys.argv[8]]; STEP = '1'
args = ['/tmp/ib425', str(NF), str(MASK), str(CP), str(E % 2 ** 18)] + [str(E % p) for p in PS] + [STEP] + extra
r = subprocess.run(args, capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS=os.environ.get('OMP_NUM_THREADS', '3')))
print(r.stdout, end=''); print(r.stderr, end='', file=sys.stderr)
