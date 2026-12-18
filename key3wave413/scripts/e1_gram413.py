"""Build 413 E1.  Collision energy of the real tree and the rank-7 certificates.
  E1.0  Z_m(1/2), Z_m(1/4) exact; N_eff(m) = Z_m(1/2)^2 / Z_m(1/4) = 1 / sum_W p_m(W)^2  (identity checked on the full tree)
  E1.1  C_K(m) = 2^K ||pi_m mod 2^K||^2 - 1, K = 3..14, m = 0..28 (exact); shot ratio R_K(m) = C_K(m) N_eff(m) / (2^K - 1)
        (1 = an uncorrelated hash of N_eff weighted balls).  Same for the 8-bucket landing law nu_n.
  E1.2  certificates for TV3(nu_n) < 1/18 (1/12 on B32P), k = 1..4, input pi_(n-k+1) mod 2^(2+3k):
        B1 = sqrt2 sigma~_1 sqrt(C) m(U)/<pi,M>            (rank-7 operator constant, exact denominator)
        B2 = sqrt2 sigma~_1 sqrt(C) / (1 - CV(M) sqrt(C))   (pure collision-energy certificate: input = C only)
        B3 = sqrt(2 sum_j lambda_j E_j(pi)) / <pi,M>          (class-split: energy of pi in frequency class q = j mod 8
                                                               charged only to the j-th singular value; 8 | q charged 0)
        all compared exactly (rational bounds on sqrt2)."""
import sys, json, math; sys.dont_write_bytecode = True
import numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import lib413 as L
RAW = '/mnt/project-files/key3wave413/raw'
P0 = json.load(open(f'{RAW}/P0.json'))
MS = ['B32', 'B52', 'B32P']; BAR = {'B32': Fr(1, 18), 'B52': Fr(1, 18), 'B32P': Fr(1, 12)}
log = open(f'{RAW}/E1.txt', 'w')
def pr(*a):
    s = ' '.join(str(x) for x in a); print(s); log.write(s + '\n'); log.flush()
def fit(ns, ys):
    ns = np.array(ns, float); ys = np.log(np.array(ys, float)); A = np.vstack([ns, np.ones_like(ns)]).T
    return math.exp(np.linalg.lstsq(A, ys, rcond=None)[0][0])
out = {}
for m in MS:
    T = L.Tree(m); D = {'Neff': [], 'NeffL': [], 'C': {}, 'R': {}, 'tv3': [], 'Eout': [], 'Rout': [], 'cert': {}}
    pr(f'\n================ {m} ================')
    X14 = [T.res(n, 14) for n in range(29)]
    # ---- E1.0
    pr('E1.0  m, Z_m(1/2), Z_m(1/4), N_eff(m), N_eff ratio, (729/500)^m, N_eff of the landing atoms')
    for n in range(29):
        zh, zq = T.Z(n, Fr(1, 2)), T.Z(n, Fr(1, 4)); assert sum(X14[n]) == zh * 2 ** 84
        ne = zh * zh / zq; D['Neff'].append(ne)
        zl, zlq = T.Z(n, Fr(1, 2), True), T.Z(n, Fr(1, 4), True); D['NeffL'].append(zl * zl / zlq)
        r = float(ne / D['Neff'][n - 1]) if n else float('nan')
        if n % 2 == 0 or n >= 24 or n <= 4:
            pr(f'  m={n:2d}  Z(1/2)={float(zh):.6e}  Z(1/4)={float(zq):.6e}  N_eff={float(ne):12.2f}  x{r:.4f}  (729/500)^m={1.458 ** n:12.2f}  N_eff(landing)={float(D["NeffL"][n]):12.2f}')
    # exact identity sum p^2 = Z(1/4)/Z(1/2)^2 on the full tree (enumerated tilts): sum_S CNT[S] (2^-S/Z)^2
    for n in (10, 28):
        zh = T.Z(n, Fr(1, 2)); s = sum(int(T.CNT[n][S]) * Fr(1, 2 ** S) ** 2 for S in range(L.W) if T.CNT[n][S]) / (zh * zh)
        assert s == T.Z(n, Fr(1, 4)) / zh ** 2
    rat = [float(D['Neff'][n] / D['Neff'][n - 1]) for n in range(1, 29)]
    pr(f'  per-level N_eff ratio: mean over m=15..28 = {np.mean(rat[14:]):.5f}, geometric fit m=14..28 = {fit(range(14, 29), [float(x) for x in D["Neff"][14:]]):.5f}   (729/500 = 1.458)')
    pr(f'  N_eff(25) = {float(D["Neff"][25]):.1f}   (729/500)^25 = {float(Fr(729, 500) ** 25):.1f}')
    # ---- E1.1 collision excess and shot ratio
    pr('E1.1  collision excess C_K(m) and shot ratio R_K(m) = C_K N_eff/(2^K - 1)')
    for K in range(3, 15):
        Cs, Rs = [], []
        for n in range(29):
            x = X14[n]; msk = (1 << K) - 1; v = [0] * (1 << K)
            for u, a in enumerate(x): v[u & msk] += a
            tot = sum(v); C = Fr((1 << K) * sum(a * a for a in v), tot * tot) - 1
            Cs.append(C); Rs.append(C * D['Neff'][n] / ((1 << K) - 1))
        D['C'][K] = Cs; D['R'][K] = Rs
    for K in range(3, 15):
        pr(f'  K={K:2d}  C_K at m=12,16,20,24,28: ' + ', '.join(f'{float(D["C"][K][n]):.3e}' for n in (12, 16, 20, 24, 28)) +
           '   R_K: ' + ', '.join(f'{float(D["R"][K][n]):.3f}' for n in (12, 16, 20, 24, 28)))
    # ---- landing law nu_n (k = 1 operator on pi_n mod 32)
    for n in range(29):
        h = L.phase(m, n, 5); Lm = L.landing(m, 1, h); v = [0] * 32
        for u, a in enumerate(X14[n]): v[u & 31] += a
        nu = [sum(v[u] * int(Lm[u, b]) for u in range(32)) for b in range(8)]; S = sum(nu)
        tv = Fr(sum(abs(8 * a - S) for a in nu), 16 * S); E = Fr(8 * sum(a * a for a in nu), S * S) - 1
        D['tv3'].append(tv); D['Eout'].append(E); D['Rout'].append(E * D['NeffL'][n] / 7)
    pr('  landing law: n, TV3, E_out = 8||nu - U||^2, shot ratio E_out N_eff(landing)/7')
    for n in range(8, 29, 2): pr(f'    n={n:2d}  TV3={float(D["tv3"][n]):.5f}  E_out={float(D["Eout"][n]):.3e}  R_out={float(D["Rout"][n]):.3f}')
    rng = range(14, 29)
    fits = {'TV3': fit(rng, [float(D['tv3'][n]) for n in rng]), 'sqrtEout': fit(rng, [float(D['Eout'][n]) ** .5 for n in rng]),
            'sqrtC3': fit(rng, [float(D['C'][3][n]) ** .5 for n in rng]), 'sqrtC5': fit(rng, [float(D['C'][5][n]) ** .5 for n in rng]),
            'Neff^-1/2': fit(rng, [float(D['Neff'][n]) ** -.5 for n in rng]), 'NeffL^-1/2': fit(rng, [float(D['NeffL'][n]) ** -.5 for n in rng])}
    D['fits'] = fits
    pr('  per-level decay factors, fit n=14..28: ' + ', '.join(f'{a} x{b:.4f}' for a, b in fits.items()) + f'   [10 sqrt5/27 = {10 * 5 ** .5 / 27:.5f}]')
    for lo, hi in ((14, 20), (20, 28), (22, 28)):
        r2 = range(lo, hi + 1); pr(f'    window {lo}..{hi}: TV3 x{fit(r2, [float(D["tv3"][n]) for n in r2]):.4f}   sqrt(E_out) x{fit(r2, [float(D["Eout"][n]) ** .5 for n in r2]):.4f}')
    # ---- E1.2 certificates
    pr('E1.2  certificates (bar = %s): per k, #certified tree points for B1 / B2 / B3 and the first certified n' % BAR[m])
    bar = BAR[m]
    for k in range(1, 5):
        K = 2 + 3 * k; N = 1 << K; mu = L.mU(k); rows = P0['gram'][f'{m}_k{k}']; byd = {r['depth']: r for r in rows}
        scale = (8 * (1 << (3 * k - 1))) ** 2
        cert = []
        for n in range(k - 1, 29):
            d = n - k + 1; r = byd[d]; h = L.phase(m, d, K)
            msk = N - 1; v = [0] * N
            for u, a in enumerate(X14[d]): v[u & msk] += a
            tot = sum(v); C = D['C'][K][d]
            Mint = L.landing(m, k, h, np.arange(1 << (3 * k - 1), dtype=np.int64)).sum(1)   # M constant on fibers
            Mpi = Fr(sum(v[u] * int(Mint[u & ((1 << (3 * k - 1)) - 1)]) for u in range(N)), tot * (1 << (3 * k - 1)))
            s1sq = Fr(r['s1_hi']); cv2 = Fr(r['cv2'])
            # B1: TV <= sqrt2 s1 sqrt(C) mu/Mpi  ->  certified iff 2 s1^2 C mu^2 < bar^2 Mpi^2
            B1 = (2 * float(s1sq) * float(C)) ** .5 * float(mu / Mpi); c1 = 2 * s1sq * C * mu * mu < bar * bar * Mpi * Mpi
            # B2: denominator lower bound mu (1 - cv sqrt C), needs cv^2 C < 1
            dl = 1 - (float(cv2) * float(C)) ** .5; B2 = (2 * float(s1sq) * float(C)) ** .5 / dl if dl > 0 else float('inf')
            c2 = False
            if cv2 * C < 1:
                # exact: sqrt(2 s1^2 C) < bar (1 - sqrt(cv2 C))  <=>  sqrt(2 s1^2 C) + bar sqrt(cv2 C) < bar ; use rational upper sqrt bounds
                def sqrt_hi(q):
                    q = Fr(q); p = int(q * 10 ** 24); s = math.isqrt(p) + 1; return Fr(s, 10 ** 12)
                c2 = sqrt_hi(2 * s1sq * C) + bar * sqrt_hi(cv2 * C) < bar
            # B3: class split.  E_j = (1/8) [circulant eigen-form of R(d)] of pi; lambda_j real = int / scale
            R = L.autocorr_top(v, K); Ej = L.circ_eigs(R); lam = {j: tuple(Fr(x) for x in L.circ_eigs([int(y) for y in r['g']])[j]) for j in range(1, 8)}
            acc_a = acc_b = Fr(0)
            for j in range(1, 8):
                a1, b1 = lam[j]; a2, b2 = Ej[j]
                acc_a += a1 * a2 + 2 * b1 * b2; acc_b += a1 * b2 + b1 * a2
            acc_a /= scale * 8 * tot * tot; acc_b /= scale * 8 * tot * tot     # sum_j lambda_j E_j (real units)
            B3 = (2 * max(0.0, float(acc_a) + float(acc_b) * 2 ** .5)) ** .5 / float(Mpi)
            c3 = 2 * L.qs2_hi(acc_a, acc_b) < bar * bar * Mpi * Mpi
            tv = float(D['tv3'][n])
            assert B3 >= tv - 1e-12 and B1 >= B3 - 1e-12, (m, k, n, tv, B1, B3)
            cert.append({'n': n, 'tv3': tv, 'C': float(C), 'B1': B1, 'B2': B2, 'B3': B3, 'c1': bool(c1), 'c2': bool(c2), 'c3': bool(c3), 'Mpi_over_mU': float(Mpi / mu)})
        D['cert'][k] = cert
        n1 = [c['n'] for c in cert if c['c1']]; n2 = [c['n'] for c in cert if c['c2']]; n3 = [c['n'] for c in cert if c['c3']]
        pr(f'  k={k}: B1 {len(n1)}/{len(cert)} (from n={min(n1) if n1 else "-"}),  B2 {len(n2)}/{len(cert)} (from n={min(n2) if n2 else "-"}),'
           f'  B3 {len(n3)}/{len(cert)} (from n={min(n3) if n3 else "-"})')
        for c in cert:
            if c['n'] in (12, 16, 20, 24, 28):
                pr(f'      n={c["n"]:2d}  TV3={c["tv3"]:.5f}  B3={c["B3"]:.5f}  B1={c["B1"]:.5f}  B2={c["B2"]:.5f}   C_{K}={c["C"]:.3e}   B3/TV3={c["B3"] / c["tv3"]:.2f}  B1/TV3={c["B1"] / c["tv3"]:.2f}')
    out[m] = {'Neff': [str(x) for x in D['Neff']], 'NeffL': [str(x) for x in D['NeffL']],
              'C': {K: [str(x) for x in v] for K, v in D['C'].items()}, 'R': {K: [float(x) for x in v] for K, v in D['R'].items()},
              'tv3': [str(x) for x in D['tv3']], 'Eout': [str(x) for x in D['Eout']], 'Rout': [float(x) for x in D['Rout']],
              'fits': fits, 'cert': D['cert']}
json.dump(out, open(f'{RAW}/E1.json', 'w'), indent=0)
