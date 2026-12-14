"""Build 314 E2: the s = 3k-1 quadratic split of Build 301, F = sum_{A in C_k} chi(A) Q(A) G_k(alpha A^-1).
With v = alpha*A^-1 mod N = 3^(2k-1) and a = alpha^-1 mod 3^(k-1):
   H_a(v) = Q_a(v) * G_k(v),   Q_a(v) = sum_{B0 in D_(k-1)} e((v*B0 - 2^-1 * 3^k * a * v^2 * B0^2) / N),  G_k(v) = prod_{t=1..k} (1 + e(v/3^t)).
Normalised: |C_s| = 2^(3k-2).   Reports per k:
   mu_inf = max_{a, v unit} |H| / 2^(2k-1)            (pointwise bound, r = infinity)
   rho(k, r) = max_a (2^(k-1))^(1-1/r) (sum_{v unit} |H_a(v)|^r)^(1/r) / 2^(3k-2)    (Hoelder over all units)
   tri(k) = max_alpha sum_{A in C_k} |H(alpha A^-1)| / 2^(3k-2)   (the triangle bound; reproduces Build 301's column)
usage: python3 -I qg314.py KMAX"""
import sys, itertools, math, time
import numpy as np
KMAX = int(sys.argv[1])
RAW = '/mnt/project-files/seamslice314/raw'
out = []
def say(s):
    print(s, flush=True); out.append(s); open(f'{RAW}/E2_QG.txt', 'w').write('\n'.join(out) + '\n')

def D(m): return [sum(e << 0 and e * 3 ** i for i, e in enumerate(bits)) for bits in itertools.product((0, 1), repeat=m)]
def cantor(m): return [1 + sum(e * 3 ** i for i, e in enumerate(bits, start=1)) for bits in itertools.product((0, 1), repeat=m - 1)]
RS = [2, 3, 4, 5, 6, 8, 10, 12, 16, 24, 32]
say('# E2: quadratic split H = Q * G_k over all units mod 3^(2k-1)')
rows = {}
for k in range(2, KMAX + 1):
    t0 = time.time()
    N = 3 ** (2 * k - 1); q1 = 3 ** (k - 1)
    v = np.array([x for x in range(N) if x % 3], dtype=np.int64)
    # G_k(v)
    G = np.ones(len(v), dtype=np.complex128)
    for t in range(1, k + 1):
        G *= 1 + np.exp(2j * np.pi * (v % 3 ** t) / 3 ** t)
    inv2 = pow(2, -1, N)
    B0s = D(k - 1)
    avals = [a for a in range(q1) if a % 3] if k > 1 else [1]
    best = dict(mu=0, rho={r: 0 for r in RS}, arg=None)
    v2 = (v * v) % N
    Habs_by_a = {}
    for a in avals:
        Q = np.zeros(len(v), dtype=np.complex128)
        for B0 in B0s:
            c = (v * B0 - (3 ** k * a * inv2 % N) * ((v2 * (B0 * B0 % N)) % N)) % N
            Q += np.exp(2j * np.pi * c / N)
        H = np.abs(Q * G)
        Habs_by_a[a] = H
        i = int(np.argmax(H)); mu = H[i] / 2 ** (2 * k - 1)
        if mu > best['mu']: best['mu'] = mu; best['arg'] = (a, int(v[i]), abs(Q[i]) / 2 ** (k - 1), abs(G[i]) / 2 ** k)
        for r in RS:
            rho = (2 ** (k - 1)) ** (1 - 1 / r) * (np.sum(H ** r)) ** (1 / r) / 2 ** (3 * k - 2)
            best['rho'][r] = max(best['rho'][r], rho)
    # triangle over A, max over alpha units mod N  (alpha = a^-1 mod 3^(k-1) picks the table)
    C = cantor(k); Ainv = [pow(A, -1, N) for A in C]
    idx = {int(x): i for i, x in enumerate(v)}
    tri = 0
    alphas = [al for al in range(N) if al % 3]
    if len(alphas) * len(C) > 4 * 10 ** 6: alphas = alphas[:: max(1, len(alphas) * len(C) // (4 * 10 ** 6))]
    for al in alphas:
        a = pow(al, -1, q1) if k > 1 else 1
        H = Habs_by_a[a % q1 if k > 1 else 1]
        s = sum(H[idx[al * ai % N]] for ai in Ainv)
        tri = max(tri, s / 2 ** (3 * k - 2))
    s = 3 * k - 1
    a_, vv, qn, gn = best['arg']
    say(f'k = {k} (s = {s}): mu_inf = {best["mu"]:.4f} (per trit {best["mu"]**(1/s):.4f}) at a = {a_}, v = {vv} = {np.base_repr(vv, 3)}_3 (|Q|/2^(k-1) = {qn:.4f}, |G|/2^k = {gn:.4f}); triangle over A = {tri:.4f}  [{time.time()-t0:.0f}s]')
    say('    rho(k, r) and per-trit rho^(1/s): ' + ', '.join(f'r={r}: {best["rho"][r]:.4f} ({best["rho"][r]**(1/s):.4f})' for r in RS))
    rows[k] = best
for k in range(3, KMAX + 1):
    say(f'marginal per-trit rate k-1 -> k (s up by 3): mu_inf {(rows[k]["mu"]/rows[k-1]["mu"])**(1/3):.4f}; ' + ', '.join(f'r={r}: {(rows[k]["rho"][r]/rows[k-1]["rho"][r])**(1/3):.4f}' for r in (4, 6, 8, 12, 32)))
say("reference: Build 301's proved 0.925936; its distinctness ceiling 0.9253; Route B CONDITIONAL 0.8491")
