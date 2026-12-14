"""Exact tilted residue vectors from tree407.c counts: pit(n, K) = sum_w C[n][w][z mod 2^K] * 2^(90 - w) as Python ints (rho = 1/2, scaled by 2^90)."""
import numpy as np
W = 90
_cache = {}
def counts(m):
    if m not in _cache: _cache[m] = np.fromfile(f'/tmp/w407/C_{m}.bin', dtype=np.uint64).reshape(29, W, 2048)
    return _cache[m]
def pit(m, n, K):
    C = counts(m)[n]; out = [0] * (1 << K)
    for w in range(W):
        row = C[w]
        if not row.any(): continue
        s = 1 << (W - w)
        red = row.reshape(-1, 1 << K).sum(axis=0) if K < 11 else row
        for u in np.nonzero(red)[0]: out[int(u)] += int(red[u]) * s
    return out
