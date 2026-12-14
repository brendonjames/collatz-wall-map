#!/usr/bin/env python3
"""Build 378 E1: coalescence census for x and y = x + 2^k under T_m (x/2 even, (m x + 1)/2 odd).
Classes (3x+1): HIGH = first equal value T^s x = T^s y is > 2; BOTTOM = first equal value in {1, 2};
LOCK = both reach {1, 2} out of phase (never equal).  For m = 5, 7: MERGED within the cap, or OPEN.
usage: wave378.py OUTFILE"""
import sys, random
from multiprocessing import Pool

def T(x, m):
    return (m * x + 1) >> 1 if x & 1 else x >> 1

def classify(args):
    x, k, m, cap = args
    y = x + (1 << k)
    for s in range(1, cap + 1):
        x = T(x, m); y = T(y, m)
        if x == y:
            return ('HIGH' if x > 2 else 'BOTTOM', s)
        if m == 3 and x <= 2 and y <= 2:
            return ('LOCK', s)
    return ('OPEN', cap)

def seeds(B, n, sparse, rnd):
    out = []
    for _ in range(n):
        if sparse:
            bits = rnd.sample(range(B - 1), 7)
            out.append((1 << (B - 1)) | sum(1 << b for b in bits))
        else:
            out.append(rnd.randrange(1 << (B - 1), 1 << B))
    return out

def main(fn):
    out = open(fn, 'w'); P = lambda *a: print(*a, file=out, flush=True)
    rnd = random.Random(378)
    P('# E1 coalescence census: x random B-bit (top bit set) or sparse (8 one-bits), y = x + 2^k')
    P('# cap = 12 B steps for m = 3 (enough to reach {1, 2}), 6 B for m = 5, 7')
    with Pool(4) as pool:
        for m in (3, 5, 7):
            for sparse in (False, True):
                for B in (16, 32, 64, 128, 256):
                    n = 10000
                    xs = seeds(B, n, sparse, rnd)
                    for k in (0, 8):
                        if k >= B - 1: continue
                        cap = 12 * B if m == 3 else 6 * B
                        res = pool.map(classify, [(x, k, m, cap) for x in xs], chunksize=200)
                        cnt = {}
                        lags = {}
                        for c, s in res:
                            cnt[c] = cnt.get(c, 0) + 1
                            lags.setdefault(c, []).append(s - k)
                        def med(v):
                            v = sorted(v); return v[len(v) // 2] if v else None
                        P('m=%d %-6s B=%3d k=%d  HIGH %.4f (median lag %s)  BOTTOM %.4f  LOCK %.4f  OPEN %.4f' %
                          (m, 'sparse' if sparse else 'dense', B, k, cnt.get('HIGH', 0) / n, med(lags.get('HIGH', [])),
                           cnt.get('BOTTOM', 0) / n, cnt.get('LOCK', 0) / n, cnt.get('OPEN', 0) / n))

if __name__ == '__main__':
    main(sys.argv[1])
