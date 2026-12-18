"""Build 414 E2: the diagonal half.  Squared-tilt (rho = 1/4) step law, the phase-free 3-bit landing table, the sharp
TV threshold for N_eff growth, the tree measurements, and why N_eff runs ahead of 729/500.
  Inputs: /tmp/k414/o_<MACH>_28.txt (run_e1.sh): exact rho = 1/2 and rho = 1/4 residue masses mod 4096 at every depth
  and node counts by tilt exponent (so Z_n(rho) is exact)."""
import sys, json, math; sys.dont_write_bytecode = True
import numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import lib414 as L
log = open(f'{L.RAW}/E2.txt', 'w')
def pr(*a):
    s = ' '.join(str(x) for x in a); print(s); log.write(s + '\n'); log.flush()
H, Q = Fr(1, 2), Fr(1, 4)
F = {H: lambda c: 2 * (c == 0) - (c == 3), Q: lambda c: 4 * (c == 0) - (c == 3)}   # X = 2p0 - p3, Y = 4p0 - p3
A0 = {H: Fr(3, 4), Q: Fr(5, 16)}; A1 = {H: Fr(3, 8), Q: Fr(15, 64)}
# ---------------------------------------------------------------- E2.1 the step law (symbolic)
pr('E2.1  step law.  Z_(n+1)(rho) = (1 + rho) sum_nodes rho^(S + pop c), pop(c) = 0,1,1,2 for c = 0..3, so')
for rho in (H, Q):
    # (1 + rho)(p0 + rho (p1 + p2) + rho^2 p3) with p1 + p2 = 1 - p0 - p3
    a0 = (1 + rho) * rho; a_p0 = (1 + rho) * (1 - rho); a_p3 = (1 + rho) * (rho * rho - rho)
    k = A1[rho]; assert a0 == A0[rho] and a_p0 == k * (F[rho](0)) and a_p3 == k * (F[rho](3)), rho
    pr(f'  rho={rho}: ratio = {a0} + {a_p0} p0 - {-a_p3} p3 = {A0[rho]} + {k} ({F[rho](0)} p0 - p3)    [coefficients match the brief exactly]')
pr(f'  uniform coins: rho=1/2 -> {A0[H] + A1[H] * Fr(1, 4)} = 27/32,  rho=1/4 -> {A0[Q] + A1[Q] * Fr(3, 4)} = 125/256,  N_eff x{(A0[H] + A1[H] * Fr(1, 4)) ** 2 / (A0[Q] + A1[Q] * Fr(3, 4))}')
OUT = {}
for m in L.MS:
    pr(f'\n================ {m} ================')
    R2, R4, CNT = L.read_full(m); P = L.MACH[m]
    Z = {rho: [sum(CNT[n][s] * rho ** s for s in range(90) if CNT[n][s]) for n in range(29)] for rho in (H, Q)}
    RES = {H: (R2, 84), Q: (R4, 168)}
    # ------------------------------------------------ 3-bit landing table
    cp = []
    for b in range(8):
        cs = {(3 - L.step(m, 3 + 4 * b + 32 * kk)) % 4 for kk in range(64)}; assert len(cs) == 1; cp.append(cs.pop())
    # phase-free: the c + 4 child lands in bucket b + h = b + 1 (mod 8) because h = P^n = 1 mod 8
    assert all(pow(P, n, 8) == 1 for n in range(64))
    tab = {rho: [Fr(F[rho](cp[b]) + rho * F[rho](cp[(b + 1) % 8]), 1 + rho) for b in range(8)] for rho in (H, Q)}
    pr(f"E2.2  child coin c'(b) = {cp}   (each coin value appears exactly twice)")
    for rho in (H, Q):
        pr(f'  rho={rho}: table {"x" if rho == H else "y"}(b) = {[str(t) for t in tab[rho]]}  uniform mean {sum(tab[rho]) / 8}  range [{min(tab[rho])}, {max(tab[rho])}]')
    # ------------------------------------------------ exact checks on the tree
    nstep = nland = 0; rows = []
    for n in range(28):
        rec = {}
        for rho in (H, Q):
            R, sc = RES[rho]; v = L.fold(R[n], 5); tot = sum(v)
            assert Fr(tot, 1 << sc) == Z[rho][n]
            p = [Fr(sum(v[z] for z in range(32) if (3 - z) % 4 == c), tot) for c in range(4)]
            Xn = F[rho](0) * p[0] - p[3]
            ratio = Z[rho][n + 1] / Z[rho][n]; nstep += ratio == A0[rho] + A1[rho] * Xn
            h = pow(P, n, 32); nu = [Fr(0)] * 8
            for z in range(32):
                c = (3 - z) % 4; nu[((z + c * h) % 32) >> 2] += v[z] * rho ** L.pop(c)
            s = sum(nu); nu = [x / s for x in nu]
            # next depth's coin statistic predicted from this depth's landing law
            R1, _ = RES[rho]; v1 = L.fold(R1[n + 1], 5); t1 = sum(v1)
            p1 = [Fr(sum(v1[z] for z in range(32) if (3 - z) % 4 == c), t1) for c in range(4)]
            nland += F[rho](0) * p1[0] - p1[3] == sum(a * b for a, b in zip(nu, tab[rho]))
            rec[rho] = {'X': Xn, 'ratio': ratio, 'tv': sum(abs(x - Fr(1, 8)) for x in nu) / 2, 'nu': nu}
        rows.append(rec)
    pr(f'  exact step law on the tree: {nstep}/56 (n = 0..27, both tilts);  landing-table identity X_(n+1), Y_(n+1) = sum_b nu_n(b) table(b): {nland}/56')
    # ------------------------------------------------ E2.3 sharp TV threshold for N_eff growth
    xr = max(tab[H]) - min(tab[H]); yr = max(tab[Q]) - min(tab[Q]); xb = sum(tab[H]) / 8; yb = sum(tab[Q]) / 8
    def worst(d1, d2): return (A0[H] + A1[H] * (xb - d1 * xr)) ** 2 / (A0[Q] + A1[Q] * (yb + d2 * yr))
    def thresh(eta):
        lo, hi = Fr(0), Fr(1)
        for _ in range(60):
            mid = (lo + hi) / 2
            if worst(mid, mid) > 1 + eta: lo = mid
            else: hi = mid
        return lo, hi
    # exact quadratic for eta = 0: (a - b d)^2 = c + e d
    a = A0[H] + A1[H] * xb; b_ = A1[H] * xr; c_ = A0[Q] + A1[Q] * yb; e_ = A1[Q] * yr
    # b^2 d^2 - (2ab + e) d + (a^2 - c) = 0, smaller root
    qa, qb, qc = b_ * b_, -(2 * a * b_ + e_), a * a - c_
    disc = qb * qb - 4 * qa * qc
    dstar = (-qb - math.sqrt(disc)) / (2 * qa)
    lo0, hi0 = thresh(Fr(0)); lo1, hi1 = thresh(Fr(1, 4))
    pr(f'E2.3  worst case over TV3 <= delta (both tilts): ratio >= (3/4 + 3/8(1/4 - {xr} delta))^2 / (5/16 + 15/64(3/4 + {yr} delta))')
    pr(f'  strict growth (ratio > 1) iff delta < delta* = root of {qa} d^2 - {-qb} d + {qc} = 0, delta* = {dstar:.6f}  (bracket [{float(lo0):.6f}, {float(hi0):.6f}])')
    pr(f'  growth >= x1.25 iff delta < {float(lo1):.6f};  at delta = 0: {worst(Fr(0), Fr(0))} = 729/500')
    pr(f'  sharpness: the bound is attained by moving delta mass from argmin to argmax of each table (needs delta <= 1/8 per extreme bucket)')
    # ------------------------------------------------ E2.4 measurements
    pr('E2.4  n: TV3(nu^(1/2)), TV3(nu^(1/4)), X_n, Y_n, Z ratios, N_eff ratio, certified growth (max TV < delta*)')
    cert = 0; Ys = []; lr = []
    for n in range(1, 28):
        r = rows[n]; tvmax = max(r[H]['tv'], r[Q]['tv']); ok = float(tvmax) < dstar and n >= 1; cert += ok
        ner = r[H]['ratio'] ** 2 / r[Q]['ratio']
        if n >= 14: Ys.append(float(r[Q]['X'])); lr.append(math.log(float(r[Q]['ratio'])))
        pr(f'  n={n:2d}  TV(1/2)={float(r[H]["tv"]):.4f}  TV(1/4)={float(r[Q]["tv"]):.4f}  X={float(r[H]["X"]):+.4f}  Y={float(r[Q]["X"]):+.4f}'
           f'  Z(1/2)x{float(r[H]["ratio"]):.4f}  Z(1/4)x{float(r[Q]["ratio"]):.4f}  N_eff x{float(ner):.4f}  {"CERT" if ok else ""}')
    gm = math.exp(np.mean(lr)); Yg = (gm - 5 / 16) * 64 / 15
    pr(f'  n = 14..27: arithmetic mean Y = {np.mean(Ys):.4f} (uniform 3/4), geometric-mean Z(1/4) ratio x{gm:.4f} (= Y of {Yg:.4f}), certified-growth steps {cert}/27')
    OUT[m] = {'cp': cp, 'x': [str(t) for t in tab[H]], 'y': [str(t) for t in tab[Q]], 'dstar': dstar, 'nstep': nstep, 'nland': nland,
              'tvq': [float(rows[n][Q]['tv']) for n in range(28)], 'tvh': [float(rows[n][H]['tv']) for n in range(28)],
              'Y': [str(rows[n][Q]['X']) for n in range(28)], 'X': [str(rows[n][H]['X']) for n in range(28)], 'cert': cert,
              'Ymean': float(np.mean(Ys)), 'Zq_gm': gm}
# ---------------------------------------------------------------- E2.5 why N_eff runs ahead of 729/500
pr('\nE2.5  mean-field closure: uniform residues are a fixed point of the tilted transfer (PROVED, checked below),')
pr('      so any model that replaces the tree by its residue law gives exactly 729/500.  Checked: closure growth rates at 2..11 bits.')
def closure(m, rho, k):
    P = L.MACH[m]; N = 1 << k; N8 = N << 3; zt = np.arange(N8, dtype=np.int64); c = (3 - zt) % 4; v = np.full(N, Fr(1, N), dtype=object)
    for n in range(3):
        h = pow(P, n, N8); w = np.tile(v, 8) / 8; out = np.zeros(N, dtype=object); out[:] = Fr(0)
        for q in (0, 1):
            t = c + 4 * q; z2 = L.step_np(m, (zt + t * h) % N8) % N
            for i in range(N8): out[z2[i]] += w[i] * rho ** int(L.POP[t[i]])
        g = sum(out); assert all(x == g / N for x in out), (m, k)
        v = out / g
    return g
for m in L.MS:
    pr(f'  {m}: ' + ', '.join(f'{k} bits: Z(1/2) x{closure(m, H, k)}, Z(1/4) x{closure(m, Q, k)}' for k in (2, 5, 8)))
pr('  (exact rationals; the uniform vector is reproduced exactly at every step)')
pr('\n  quenched cascade (i.i.d. fair coins, population sampling, 2,000,000 samples, float; HEURISTIC model):')
rng = np.random.default_rng(414); N = 2_000_000; POPc = np.array([0, 1, 1, 2]); Zh = np.ones(N); Zq = np.ones(N); Lg = []; QS = {}
for mm in range(1, 81):
    i = rng.integers(0, N, N); k = rng.integers(0, N, N); c = rng.integers(0, 4, N)
    Zh, Zq = 0.5 ** POPc[c] * (Zh[i] + 0.5 * Zh[k]), 0.25 ** POPc[c] * (Zq[i] + 0.25 * Zq[k])
    ln = np.log(Zh ** 2 / Zq); Lg.append((np.mean(np.log(Zh)), np.mean(np.log(Zq)), np.mean(ln)))
    if mm in (16, 20, 25, 28): QS[mm] = [float(math.exp(x)) for x in np.quantile(ln, [0.05, 0.5, 0.95])]
for a_, b_ in ((14, 28), (28, 40), (40, 60), (60, 80)):
    g = [math.exp((Lg[b_ - 1][t] - Lg[a_ - 1][t]) / (b_ - a_)) for t in range(3)]
    pr(f'    levels {a_}..{b_}: typical Z(1/2) x{g[0]:.4f}  Z(1/4) x{g[1]:.4f}  N_eff x{g[2]:.4f}')
E1 = {mm: L.split_table(L.read_lca(mm)[28])[0] for mm in L.MS}
for mm, q in QS.items():
    trees = {mc: float(L.split_table(L.read_lca(mc)[mm])[0]) for mc in ('B32', 'B52')}
    pr(f'    N_eff({mm}): cascade 5% / 50% / 95% = {q[0]:,.0f} / {q[1]:,.0f} / {q[2]:,.0f};  tree B32 {trees["B32"]:,.0f}, B52 {trees["B52"]:,.0f}')
beta = 2; x = 2.0 ** -beta; f = 3 * math.log(1 + x) - math.log(4); fp = -3 * math.log(2) * x / (1 + x)
pr(f'  high-temperature check at rho = 1/4 (weights 2^(-2 pop t)): f - beta f\' = {f - beta * fp:.4f} > 0, so the normalized squared-tilt mass has a')
pr('  nonzero limit in the fair-coin cascade and the long-run typical rate is the uniform one: the x1.5 is a finite-depth transient.')
OUT['cascade'] = {'Q': QS, 'rates': [[a_, b_] for a_, b_ in ((14, 28), (28, 40), (40, 60), (60, 80))]}
json.dump(OUT, open(f'{L.RAW}/E2.json', 'w'), indent=0)
