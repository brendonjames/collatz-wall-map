#!/usr/bin/env python3
"""p0_394.py -- P0.1 the 2-part sink law v2(3^L - 1) and the exact shadow residues of the anchors 1, 4, 256;
P0.2 surjectivity of C3 onto Z/(3^L - 1) and onto (C3 mod 3^m) x Z/(3^L - 1), and min weight = S3 (exhaustive DP + random).
usage: p0_394.py OUTDIR"""
import sys, random
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/mixedmod394/scripts')
from lib394 import trits, S3, in_C3, v2, rep, lift_N, shadow

o = open(sys.argv[1] + '/P0.txt', 'w')
def w(x=''): o.write(x + '\n'); print(x, flush=True)
w('== P0.1 v2(3^L - 1)')
w('   L = 2^t: ' + ', '.join(f't={t}: {v2(3 ** (2 ** t) - 1)} (t+2 = {t + 2})' for t in range(1, 13)))
w(f'   law v2(3^(2^t) - 1) = t + 2 for t = 1..12: {all(v2(3 ** (2 ** t) - 1) == t + 2 for t in range(1, 13))};  odd L: v2 = 1 for L = 1..99 odd: {all(v2(3 ** L - 1) == 1 for L in range(1, 100, 2))}')
w(f'   general L = 2^a * odd (a >= 1): v2 = a + 2, checked L <= 400: {all(v2(3 ** L - 1) == v2(L) + 2 for L in range(2, 401, 2))}')
w('   (proof: 3^(2^t) - 1 = (3 - 1)(3 + 1)(3^2 + 1)...(3^(2^(t-1)) + 1); 3^(2^j) + 1 = 2 mod 4 for j >= 1, so v2 = 1 + 2 + (t - 1))')
w('== P0.1b the anchors in the sink: for c < v the class n = c mod ord_odd(2), n >= v lands on the CRT residue X_c (0 mod 2^v, 2^c mod odd part)')
for L in (4, 8, 16, 32, 64, 128, 256, 36, 72, 108):
    M = 3 ** L - 1; v = v2(M); row = []
    for c, val in ((0, 1), (2, 4), (8, 256)):
        if c < v:
            X = shadow(c, L); row.append(f'2^{c}: evicted, S3(X_c) = {S3(X)}')
        else:
            row.append(f'2^{c}: stays, S3 = {S3(val % M)}')
    w(f'   L = {L:3d} (v = {v}): ' + ';  '.join(row))
X = shadow(8, 128); M = 3 ** 128 - 1
w(f'   L = 128 shadow of 256: X = 256 + (3^128 - 1)/2 exactly: {X == 256 + M // 2};  its trits (top..bottom): {"".join(map(str, trits(X, 128)[::-1]))}')
w('== P0.2 surjectivity and min weight')
# DP: min weight of N in C3 with trits at positions 0..K*L-1, per residue mod 3^L - 1
for L in (3, 4, 5, 6, 7, 8):
    M = 3 ** L - 1; K = 3; INF = 10 ** 9
    best = [INF] * M; best[0] = 0          # empty sum allowed in the DP (N = 0)
    for pos in range(K * L):
        p3 = pow(3, pos, M); nb = best[:]
        for r in range(M):
            if best[r] < INF:
                s = (r + p3) % M
                if best[r] + 1 < nb[s]: nb[s] = best[r] + 1
        best = nb
    # positive N: residue 0 needs N > 0; recompute min over N > 0 for residue 0 by forcing one term
    mism = sum(best[X] != S3(X) for X in range(1, M))
    # residue 0 with N > 0: min weight should be 2L
    zero = min(best[(M - pow(3, pos, M)) % M] + 1 for pos in range(K * L))
    w(f'   L = {L}: every residue hit by C3 (lengths <= {K}L): {all(b < INF for b in best)};  min weight == S3(X) for X in [1, M-1]: mismatches {mism};  residue 0 with N > 0: min weight {zero} (2L = {2 * L})')
rng = random.Random(394)
for L in (16, 32, 64, 128):
    M = 3 ** L - 1; bad = 0
    for _ in range(1000):
        X = rng.randrange(1, M); N = lift_N(X, L)
        bad += not (in_C3(N) and S3(N) == S3(X) and N % M == X)
    w(f'   L = {L}: 1000 random X: N(X) in C3 with wt = S3(X) and N(X) = X mod 3^L - 1: failures {bad}')
# carry-drop lower bound: random multisets of powers of 3 reduce to S3(rep) <= w, same parity
bad = 0
for _ in range(3000):
    L = rng.randint(2, 20); M = 3 ** L - 1; k = rng.randint(1, 60)
    N = sum(3 ** rng.randrange(0, 5 * L) for _ in range(k))
    s = S3(rep(N, M)); bad += not (s <= k and (k - s) % 2 == 0)
w(f'   carry-drop: 3000 random multisets of powers of 3: S3(rep) <= weight and same parity: failures {bad}')
# product modulus
for m, L in ((2, 3), (3, 4), (2, 5), (4, 4), (3, 6)):
    Q = 3 ** m; M = 3 ** L - 1; MM = Q * M; K = 4; INF = 10 ** 9
    best = {0: 0}
    for pos in range(K * L + m):
        p3 = pow(3, pos, MM); nb = dict(best)
        for r, c in best.items():
            s = (r + p3) % MM
            if c + 1 < nb.get(s, INF): nb[s] = c + 1
        best = nb
    lowC3 = sum(1 for k in range(Q) if in_C3(k))
    img = len(best)
    # predicted min weight: wt(K) + (0 if Y = 0 else S3(rep(Y)))  with K = X mod 3^m, Y = (X - K) / 3^m mod M
    inv = pow(Q, -1, M); mism = 0
    for X, c in best.items():
        Kk = X % Q; Y = ((X - Kk) * inv) % M
        pred = S3(Kk) + (0 if Y == 0 else S3(Y))
        mism += pred != c
    w(f'   product 3^{m} (3^{L} - 1) = {MM}: image size {img} = {lowC3} x {M} = {lowC3 * M}: {img == lowC3 * M};  min weight formula wt(K) + S3(Y) mismatches {mism}')
o.close()
