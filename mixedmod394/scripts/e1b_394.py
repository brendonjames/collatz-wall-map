#!/usr/bin/env python3
"""e1b_394.py -- the product modulus 3^m (3^L - 1) on the rays it can settle exactly.
(1) Sink alone: W(L) <= min over c >= max(9, v) of S3(2^c mod 3^L - 1) (the ray n = c mod P holds n = c + kP); exact caps.
(2) 3^m filter: which small-power rays c in [9, CMAX] have K_c = 2^c mod 3^m with 0/1 trits (they survive the low end).
(3) Product floor on a ray n = c mod lcm(ord_(3^m)(2), P_L), n > 8:  wt(2^n) >= wt(K_c) + S3(rep_[1,M]((X_c - K_c) 3^-m)),
    X_c = 2^n mod 3^L - 1 on the ray (the CRT shadow when c < v).  Exact for the anchors c = 0, 2, 8 and every surviving c.
(4) Sampled bulk: S3(2^n mod 3^L - 1) over random n (MEASURED), L = 64, 72, 128.
usage: e1b_394.py OUTDIR m CMAX NSAMP"""
import sys, random
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/mixedmod394/scripts')
from lib394 import S3, in_C3, v2, rep, shadow

o = open(sys.argv[1] + '/E1_product_floors.txt', 'w')
def w(x=''): o.write(x + '\n'); print(x, flush=True)
m, CMAX, NS = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); Q = 3 ** m
for L in (16, 32, 36, 64, 72, 128, 256):
    M = 3 ** L - 1; v = v2(M); c0 = max(9, v)
    caps = sorted((S3(pow(2, c, M)), c) for c in range(c0, CMAX))[:3]
    w(f'L = {L} (v = {v}): sink alone, smallest S3 on small-power rays c >= {c0}: {caps}  -> W(L) <= {caps[0][0]}')
surv = [c for c in range(9, CMAX) if in_C3(pow(2, c, Q))]
w(f'3^{m} filter: small-power rays c in [9, {CMAX}) with 2^c mod 3^{m} in C3: {surv}')
inv = {}
for L in (72, 128, 256):
    M = 3 ** L - 1; v = v2(M); iq = pow(Q, -1, M)
    rows = []
    for c in [0, 2, 8] + surv:
        K = pow(2, c, Q)
        if not in_C3(K): continue
        X = shadow(c, L) if c < v else pow(2, c, M)
        Y = ((X - K) * iq) % M
        fl = S3(K) + S3(rep(Y, M))
        rows.append((c, S3(K), fl, 'evicted by sink' if c < v else ''))
    w(f'product 3^{m} (3^{L} - 1), v = {v}: ray floors wt(2^n) >= (c, wt(K_c), floor): ' + '; '.join(f'c={c}: {a} -> {f} {t}'.rstrip() for c, a, f, t in rows))
rng = random.Random(394)
for L in (64, 72, 128):
    M = 3 ** L - 1; v = v2(M); vals = []
    for _ in range(NS):
        n = rng.randrange(10 ** 6, 10 ** 40); vals.append(S3(pow(2, n, M)))
    mu = sum(vals) / NS
    w(f'L = {L}: {NS} random n: S3 mean {mu:.2f} (L = {L}), min {min(vals)}, 0.1% quantile {sorted(vals)[NS // 1000]}')
o.close()
