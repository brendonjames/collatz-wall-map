#!/usr/bin/env python3
"""ctrl394.py -- controls.  C1 base 4 product modulus 4^m (4^L - 1); anchors {1, 4, 256} never over-bounded; fake 3-adic roots
(classes c mod 2*3^(m-1) with 2^c mod 3^m in C3 number exactly 2^(m-1)); planted N in C3 (random, and divisible by 512, so
sitting in the L = 128 sink) never over-bounded by the product floor.  usage: ctrl394.py OUTDIR"""
import sys, random
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/mixedmod394/scripts')
from lib394 import S3, in_C3, v2, rep, trits

o = open(sys.argv[1] + '/CTRL.txt', 'w')
def w(x=''): o.write(x + '\n'); print(x, flush=True)
def S4(x):
    s = 0
    while x: s += x % 4; x //= 4
    return s
# C1
for L in (4, 5, 6, 8):
    M = 4 ** L - 1; seen = set(); x = pow(2, 9, M); fl = 10 ** 9
    while x not in seen: seen.add(x); fl = min(fl, S4(x or M)); x = (2 * x) % M
    w(f'C1 base 4, L = {L}: 4^L - 1 = {M} is odd (no 2-part sink there); min S4 over the 2^n orbit (n >= 9) = {fl};'
      f' the sink is 4^m itself: 2^n = 0 mod 4^m for n >= 2m, and 4^k (k >= m) are in C4 and sit IN it')
w(f'   C4 members 4^k for k = 0..200: {all(all(d < 2 for d in [int(c) for c in format(4 ** k, "b")[::2]]) for k in range(201))}'
  f' -> infinitely many true solutions survive every sink; a sink is not an obstruction by itself')
# anchors
m = 13; Q = 3 ** m; bad = 0
for L in (8, 16, 32, 36, 64, 72, 128, 256):
    M = 3 ** L - 1; iq = pow(Q, -1, M)
    for c in (0, 2, 8):
        X = 2 ** c; K = X % Q; Y = ((X - K) * iq) % M
        fl = S3(K) + (0 if X == K else S3(rep(Y, M)))
        bad += fl > S3(X) or S3(rep(X, M)) > S3(X)
w(f'anchors 1, 4, 256 at m = 13, L in {{8..256}}: product floor or S3 residue above their true weight: {bad} times (expect 0)')
# fake roots
for mm in range(2, 13):
    P = 2 * 3 ** (mm - 1); cnt = 0; x = 1
    for c in range(P):
        cnt += in_C3(x); x = (2 * x) % 3 ** mm
    w(f'fake 3-adic roots m = {mm}: classes c mod {P} with 2^c mod 3^{mm} in C3: {cnt} (2^(m-1) = {2 ** (mm - 1)})') if mm in (2, 4, 6, 8, 10, 12) else None
# plants
rng = random.Random(394); bad = 0; n512 = 0; tight = 0
for k in range(3000):
    while True:
        wt = rng.randint(3, 60); pos = rng.sample(range(0, 400), wt); N = sum(3 ** p for p in pos)
        if k % 3 != 0 or N % 512 == 0: break
    n512 += N % 512 == 0
    for L in (16, 72, 128):
        M = 3 ** L - 1; iq = pow(Q, -1, M); K = N % Q; Y = ((N - K) * iq) % M
        fl = S3(K) + (0 if N == K else S3(rep(Y, M)))
        bad += fl > wt; tight += fl == wt
w(f'plants: 3000 random N in C3 ({n512} of them divisible by 512, i.e. in the L = 128 sink), floors at L = 16, 72, 128 above the true weight: {bad}; tight: {tight}')
o.close()
