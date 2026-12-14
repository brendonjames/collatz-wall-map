"""Build 373 analysis.  Kernel dumps come from kernel373 (DUMP mode); tree histograms from tree373.
A. Kernel facts per phase (exact integers): sum_u D = 0, sum_u X = sum_u M / 4, sum_u M = 2^(2+k) 27^k, M reads only u mod 2^(3k-1);
   per-phase ranges and the two reduction thresholds (total-variation form and bad-ball form).
B. Exact identity d_m = sum pi D / sum pi M in Fractions (k <= 3, m <= 22), all three machines.
C. Measured total variation of the tilted law of z mod 2^K, the bound it gives, the actual d_m, and the bad-set mass.
D. Mirror: full-path check of u -> h - 14 - u (B32), u -> h + 2 - u (B32P) with s -> 1 - s, c -> 3 - c; tree symmetry at rho = 1 and 1/2."""
import sys, os, subprocess, json, numpy as np
from fractions import Fraction as Fr
KER = '/tmp/w373/kernel2'; T = '/tmp/w373/T_'; RAW = '/mnt/project-files/mirrorodd373/raw/'
def dump(mach, k, n):
    fn = f'/tmp/w373/d_{mach}_{k}_{n}.bin'
    if not os.path.exists(fn): subprocess.run([KER, 'DUMP', mach, str(k), str(n), fn], check=True, capture_output=True)
    K = 2 + 3 * k; N = 1 << K; a = np.fromfile(fn, dtype=np.int64, count=4 * N); ct = np.fromfile(fn, dtype=np.int8, offset=32 * N).reshape(N, 1 << k)
    return a[:N], a[N:2 * N], a[2 * N:3 * N], a[3 * N:], ct
def order(k): K = 2 + 3 * k; return 1 << (K - 3)
out = {}; L = []
def pr(s): print(s); L.append(s)
# ---------------- A
pr('A. kernel facts and thresholds (rho = 1/2; integer units 2^(3k))')
A = {}
for mach in ('B32', 'B32P', 'B52'):
    for k in (1, 2, 3, 4, 5):
        phases = range(order(k)) if k <= 4 else range(0, order(k), order(k) // 64)
        fails = 0; thD = None; thX = None; thB = None; fracB = []; Mbar = Fr(27, 32)**k; sc = 8**k
        for n in phases:
            M, D, X, P0, ct = dump(mach, k, n)
            if D.sum() != 0 or 4 * X.sum() != M.sum() or M.sum() != 2**(2 + k) * 27**k: fails += 1
            K = 2 + 3 * k
            if not np.array_equal(M, M[np.arange(1 << K) % (1 << (3 * k - 1))]): fails += 1
            RD = Fr(int(D.max() - D.min()), sc); RM = Fr(int(M.max() - M.min()), sc); Xp = 4 * X - M; RX = Fr(int(Xp.max() - Xp.min()), 4 * sc)
            t1 = Mbar / (9 * RD + RM); t2 = Fr(5, 12) * Mbar / (RX + Fr(5, 12) * RM)
            bad = 2 * X >= M                                   # X/M >= 1/2 = 2/3 - 1/6
            ib = np.nonzero(bad)[0]; j = ib[np.argmax(X[ib] / M[ib])] if bad.any() else None
            a = Fr(int(X[j]), int(M[j])) if bad.any() else Fr(0)
            tb = Fr(1, 12) * Fr(int(M.min()), int(M[bad].max())) / (a - Fr(1, 2)) if bad.any() else Fr(1)
            fracB.append(bad.mean())
            thD = t1 if thD is None else min(thD, t1); thX = t2 if thX is None else min(thX, t2); thB = tb if thB is None else min(thB, tb)
        A[(mach, k)] = dict(thD=thD, thX=thX, thB=thB)
        pr(f'  {mach} k={k} phases={len(phases)}: identity failures {fails};  theta_TV(d<1/9) = {float(thD):.5f}  theta_TV(X<2/3) = {float(thX):.5f}  '
           f'bad-ball theta (X/M>=1/2 set) = {float(thB):.3e}, bad fraction of residues {min(fracB):.3f}..{max(fracB):.3f}')
# ---------------- B
pr('B. exact identity d_m = sum pi D / sum pi M (Fractions, exact tree counts mod 2^11)')
for mach in ('B32', 'B32P', 'B52'):
    C = np.fromfile(T + mach + '_C.bin', dtype=np.uint64).reshape(-1, 72, 2048)
    def law(m, K):
        num = {}
        for w in range(72):
            row = C[m, w]
            if not row.any(): continue
            r = row.reshape(-1, 1 << K).sum(axis=0) if K < 11 else row
            for u in np.nonzero(r)[0]: num[int(u)] = num.get(int(u), 0) + Fr(int(r[u]), 2**w)
        return num
    ok = 0; tot = 0
    for k in (1, 2, 3):
        K = 2 + 3 * k
        for n in range(1, 23 - k, 3):
            m = n + k; M, D, X, P0, ct = dump(mach, k, n % order(k))
            pin = law(n, K); pm = law(m, 2)
            pred = sum(v * int(D[u]) for u, v in pin.items()) / sum(v * int(M[u]) for u, v in pin.items())
            Z = sum(pm.values()); true = (pm.get(3, 0) - pm.get(0, 0)) / Z        # coin 0 <-> z = 3 mod 4, coin 3 <-> z = 0 mod 4
            tot += 1; ok += (pred == true)
    pr(f'  {mach}: {ok}/{tot} exact equalities (k = 1,2,3; n = 1,4,7,...; m <= 22)')
# ---------------- C
pr('C. measured total variation of z mod 2^K under the tilt, the bound, actual d, and bad-set mass (B32, B32P, B52; m <= 28)')
Cres = {}
for mach in ('B32', 'B32P', 'B52'):
    Hp = np.fromfile(T + mach + '_Hp.bin', dtype=np.float64).reshape(-1, 1 << 17)
    for m in (12, 16, 20, 24, 28):
        pm = Hp[m] / Hp[m].sum(); f4 = pm.reshape(-1, 4).sum(axis=0); dtrue = f4[3] - f4[0]
        row = [f'  {mach} m={m}: d={dtrue:+.5f}']
        for k in (1, 2, 3, 4, 5):
            n = m - k; K = 2 + 3 * k; pi = Hp[n].reshape(-1, 1 << K).sum(axis=0); pi /= pi.sum()
            tv = 0.5 * np.abs(pi - 2.0**-K).sum()
            M, D, X, P0, ct = dump(mach, k, n % order(k))
            sc = 8.0**k; Mb = (27 / 32)**k
            RD = (D.max() - D.min()) / sc; RM = (M.max() - M.min()) / sc
            bound = tv * RD / (Mb - tv * RM) if Mb > tv * RM else float('inf')
            dk = float((pi * D).sum() / (pi * M).sum())
            badmass = pi[2 * X >= M].sum()
            Cres[(mach, m, k)] = dict(tv=tv, bound=bound, d_via_kernel=dk, badmass=badmass, theta=float(A[(mach, k)]['thD']) if (mach, k) in A else None)
            row.append(f'k={k}: TV {tv:.4f} (theta {float(A[(mach, k)]["thD"]):.4f}) bound {bound:.3f} kernel-d {dk:+.5f} bad-mass {badmass:.3f}')
        pr(' | '.join(row))
# ---------------- D
pr('D. mirror on the kernel (full coin paths, Python re-implementation, k <= 3 all phases; k = 4 first 64 phases)')
def stepf(mach, y):
    if mach == 'B32': return (9 * y + 5) >> 3 if y % 8 == 3 else (9 * y + 9) >> 3
    if mach == 'B32P': return (9 * y + 5) >> 3 if y % 8 == 3 else (9 * y - 7) >> 3
def path(mach, u, s, h, k):
    cs = []; y = u
    for j in range(k + 1):
        c = (3 - y) % 4; cs.append(c)
        if j == k: break
        t = c + 4 * ((s >> j) & 1); y = stepf(mach, y + t * h); h *= 9
    return cs
for mach, off in (('B32', -14), ('B32P', 2)):
    for k in (1, 2, 3, 4):
        K = 2 + 3 * k; N = 1 << K; bad = 0; tot = 0
        rng = np.random.default_rng(k)
        phases = range(order(k)) if k <= 3 else range(64)
        for n in phases:
            h = pow(9, n, 1 << 64)
            us = range(N) if k <= 2 else rng.integers(0, N, 64)
            for u in us:
                u = int(u)
                for s in range(1 << k):
                    a = path(mach, u, s, h, k); b = path(mach, (h + off - u) % N + N * 4, (~s) & ((1 << k) - 1), h, k)
                    tot += 1; bad += any(x + y != 3 for x, y in zip(a, b))
        pr(f'  {mach} mirror u -> h{off:+d} - u, s -> 1-s: k={k}: {tot} paths, {bad} violations of c -> 3 - c')
pr('D2. tree symmetry: counts (rho = 1) and tilted mass (rho = 1/2) at u vs mirror u\' = 9^n + off - u mod 2^17')
for mach, off in (('B32', -14), ('B32P', 2), ('B52', None)):
    Hc = np.fromfile(T + mach + '_Hc.bin', dtype=np.uint64).reshape(-1, 1 << 17); Hp = np.fromfile(T + mach + '_Hp.bin', dtype=np.float64).reshape(-1, 1 << 17)
    for n in (8, 16, 24, 28):
        if off is None:
            # B52: no integer mirror; test the best constant offset mod 2^11 at rho = 1
            K = 11; c = Hc[n].reshape(-1, 1 << K).sum(axis=0).astype(np.int64); h = pow(25, n, 1 << K)
            best = min(range(1 << K), key=lambda o: int(np.abs(c - c[(o - np.arange(1 << K)) % (1 << K)]).sum()))
            dev = int(np.abs(c - c[(best - np.arange(1 << K)) % (1 << K)]).sum())
            pr(f'  B52 n={n}: no integer mirror; best reflection u -> o - u mod 2^11 (o={best}) still mismatches {dev} of {int(c.sum())} counts')
            continue
        h = pow(9, n, 1 << 17); u = np.arange(1 << 17); up = (h + off - u) % (1 << 17)
        cm = int(np.abs(Hc[n].astype(np.int64) - Hc[n][up].astype(np.int64)).sum())
        p = Hp[n] / Hp[n].sum(); l1 = np.abs(p - p[up]).sum()
        pr(f'  {mach} n={n}: rho=1 count mismatch {cm} (of {int(Hc[n].sum())}); rho=1/2 L1(pi - pi o mirror) = {l1:.4f}')
open(RAW + 'ANA373.txt', 'w').write('\n'.join(L) + '\n')
json.dump({f'{a}|{b}|{c}': v for (a, b, c), v in Cres.items()}, open(RAW + 'ANA373_C.json', 'w'), indent=1)
