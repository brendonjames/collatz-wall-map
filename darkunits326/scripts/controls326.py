"""Build 326 lethal controls for the Route B pools (small k, exact max over alpha).
  p = 3 or 5; digits = '01' (the real problem) or '012' (full alphabet, base 3 only); alpha units, or alpha = 3*unit (non-primitive).
  H(v) = |Q_a(v)| |G_k(v)|, Q_a(v) = sum_{B0 in D_(k-1)} e((v B0 - 2^-1 p^k a v^2 B0^2)/N), G_k(v) = sum_{B1 in D_k} e(v B1 / p^k), N = p^(2k-1).
  Reports tri = max sum_{A in C_k} H / |C_s| and Z2 = max sum_{A in P_k} H^2, with P_k = {1 <= A < p^k, p does not divide A}.
usage: python3 -I controls326.py p digits kmax mode   (mode = unit | nonprim)"""
import sys, itertools, math
import numpy as np
p, digs, kmax, mode = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4]
dset = [int(c) for c in digs]
for k in range(2, kmax + 1):
    N = p ** (2 * k - 1); inv2 = pow(2, -1, N)
    D = lambda m: [sum(e * p ** i for i, e in enumerate(b)) for b in itertools.product(dset, repeat=m)]
    B0s, B1s = D(k - 1), D(k)
    C = [1 + sum(e * p ** i for i, e in enumerate(b, start=1)) for b in itertools.product(dset, repeat=k - 1)]
    P = [A for A in range(1, p ** k) if A % p]
    Cs = len(dset) ** (3 * k - 2)       # |C_s| for s = 3k - 1 (digit 0 fixed)
    alphas = [x for x in range(N) if x % p] if mode == 'unit' else [p * x % N for x in range(N // p) if x % p]
    if len(alphas) > 20000: alphas = alphas[:: len(alphas) // 20000]
    def H(al, A):
        ai = pow(A, -1, N); v = al * ai % N; aa = al * ai * ai % N
        Q = sum(np.exp(2j * np.pi * ((v * b0 - inv2 * p ** k * aa * b0 * b0) % N) / N) for b0 in B0s)
        G = sum(np.exp(2j * np.pi * ((v * b1) % p ** k) / p ** k) for b1 in B1s)
        return abs(Q) * abs(G)
    tri = 0; z2 = 0
    for al in alphas:
        t = sum(H(al, A) for A in C) / Cs; tri = max(tri, t)
        if mode == 'unit' and digs == '01': z2 = max(z2, sum(H(al, A) ** 2 for A in P))
    lam = (4 * p) ** k
    print(f'p = {p}, digits {digs}, {mode} alpha, k = {k} (s = {3*k-1}): max triangle = {tri:.4f}' + (f';  max Z2_pinned = {z2:.1f} = {z2/lam:.4f} * (4p)^k' if z2 else '') + f'  ({len(alphas)} alphas)', flush=True)
