#!/usr/bin/env python3
"""Build 388 P0: the one-step law for the half-tube weight partition function, checked exactly.

usage: python3 -I p0_388.py COUNTS_FILE OUT
COUNTS_FILE lines from halfcount388: 'N m w c0 c1 c2' (c0: digit 1 legal; c1: forced 0, z even; c2: forced 0, z odd).
"""
import sys, math
from fractions import Fraction as F

S2 = lambda n: bin(n).count("1")
RHOS = [F(1), F(1, 2), F(1, 3), F(1, 4), F(1, 8), F(1, 16)]

def load(fn):
    N = {}
    for line in open(fn):
        if not line.startswith("N "): continue
        _, m, w, a, b, c = line.split(); N.setdefault(int(m), {})[int(w)] = (int(a), int(b), int(c))
    return N

def poly(N, m, cls):
    """coefficient dict w -> count for the class set cls at depth m"""
    return {w: sum(t[i] for i in cls) for w, t in N[m].items()}

def ev(p, rho):
    return sum(F(c) * rho ** w for w, c in p.items())

def evf(p, rho):
    return math.fsum(c * rho ** w for w, c in p.items())

def pytree(M):
    """independent re-derivation with the tail-sum legality test (no cells): states (z, r, tails).
    digit d at depth n is legal iff every tail sum a_t = sum_{j >= t} d_j 2^(n-1-j) obeys 2 a_t < 3^(n-t)."""
    out = {}
    states = [(0, 0, [])]; P = 1
    for n in range(1, M + 1):
        L = n - 1; new = []
        for z, x, A in states:
            for d in (0, 1):
                b = (d - z) % 2; v = z + P * b
                A2 = [3 * a + d * (1 << (L - t)) for t, a in enumerate(A)] + [d]
                if all(2 * a < 3 ** (n - t) for t, a in enumerate(A2)):
                    new.append(((3 * v + d) // 2, x + (b << L), A2))
        states = new; P *= 3
        cnt = {}
        for z, x, A in states:
            if not x & 1: continue
            # can digit 1 be appended at depth n?
            A3 = [3 * a + (1 << (n - t)) for t, a in enumerate(A)] + [1]
            one = all(2 * a < 3 ** (n + 1 - t) for t, a in enumerate(A3))
            cls = 0 if one else (1 if z % 2 == 0 else 2)
            c = cnt.setdefault(S2(x), [0, 0, 0]); c[cls] += 1
        out[n] = {w: tuple(c) for w, c in cnt.items()}
    return out

def main():
    N = load(sys.argv[1]); M = max(N); o = open(sys.argv[2], "w"); w = o.write
    w(f"== P0 Build 388: class counts from halfcount388 to m = {M}\n")
    # ---- 0. independent cross-check of the C counts
    MP = 22; T = pytree(MP)
    bad = sum(1 for m in range(1, MP + 1) if T[m] != N[m])
    w(f"P0.0 tail-sum Python tree vs C cell engine, all (m, w, class) counts, m = 1..{MP}: {bad} mismatching depths\n")
    # ---- 1. polynomial identity: Z_{m+1}(rho) = (1 + rho) P1 + E + rho O, coefficientwise
    fails = 0
    for m in range(1, M):
        Z1 = poly(N, m + 1, (0, 1, 2)); P1 = poly(N, m, (0,)); E = poly(N, m, (1,)); O = poly(N, m, (2,))
        rhs = {}
        for d, sh in ((P1, 0), (P1, 1), (E, 0), (O, 1)):
            for k, c in d.items():
                if c: rhs[k + sh] = rhs.get(k + sh, 0) + c
        lhs = {k: c for k, c in Z1.items() if c}
        if lhs != rhs: fails += 1
    w(f"P0.1a coefficientwise identity Z_(m+1) = (1+rho) P1_m + E_m + rho O_m, m = 1..{M-1}: {fails} failures\n")
    # ---- 2. rational identity at six rho, m = 1..28
    fails = 0; nchk = 0
    for rho in RHOS:
        for m in range(1, min(28, M - 1) + 1):
            Z = ev(poly(N, m, (0, 1, 2)), rho); Zn = ev(poly(N, m + 1, (0, 1, 2)), rho)
            P1 = ev(poly(N, m, (0,)), rho); E = ev(poly(N, m, (1,)), rho); O = ev(poly(N, m, (2,)), rho)
            al = P1 / Z; q = E / (E + O) if E + O else F(0)
            if Zn / Z != al * (1 + rho) + (1 - al) * (rho + (1 - rho) * q): fails += 1
            nchk += 1
    w(f"P0.1b exact rational ratio law at rho in {{1, 1/2, 1/3, 1/4, 1/8, 1/16}}, m = 1..28: {nchk} checks, {fails} failures\n")
    # ---- 3. birth/continuation form and the death identity
    fails = 0
    for m in range(1, M):
        for rho in (F(1, 4),):
            Z = ev(poly(N, m, (0, 1, 2)), rho); Zn = ev(poly(N, m + 1, (0, 1, 2)), rho)
            P1 = ev(poly(N, m, (0,)), rho); O = ev(poly(N, m, (2,)), rho)
            if Zn != (Z - O) + rho * (P1 + O): fails += 1
    w(f"P0.1c continuation/birth form Z_(m+1) = (Z_m - O_m) + rho (P1_m + O_m) at rho = 1/4, m = 1..{M-1}: {fails} failures\n")
    # ---- 4. tables of alpha, q, ratio
    for rho in RHOS:
        r = float(rho)
        w(f"\n== rho = {rho}: m, Z_m, alpha_m, q_m, ratio, alpha-only ratio (q=1/2), q-only ratio (alpha=1/2), indep {0.75*(1+r):.5f}\n")
        for m in range(1, M):
            Z = evf(poly(N, m, (0, 1, 2)), r); P1 = evf(poly(N, m, (0,)), r); E = evf(poly(N, m, (1,)), r); O = evf(poly(N, m, (2,)), r)
            Zn = evf(poly(N, m + 1, (0, 1, 2)), r)
            al = P1 / Z; q = E / (E + O) if E + O else 0.5
            Ra = al * (1 + r) + (1 - al) * (1 + r) / 2; Rq = 0.5 * (1 + r) + 0.5 * (r + (1 - r) * q)
            if m in (1, 2, 3, 4, 6, 8, 10, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 59) or m == M - 1:
                w(f"{m:>3} {Z:>14.6g} {al:>9.5f} {q:>9.5f} {Zn / Z:>9.5f} {Ra:>9.5f} {Rq:>9.5f}\n")
    # ---- 5. gap attribution (geometric means of per-step factors), two windows
    w("\n== gap attribution: geometric mean per-step ratio over a window; split of log(R / R_indep) into alpha and q parts (symmetric average of both orders)\n")
    w(f"{'rho':>6} {'window':>9} {'R_meas':>9} {'R_indep':>9} {'mean a':>8} {'mean q':>8} {'alpha part':>11} {'q part':>9}\n")
    for rho in RHOS:
        r = float(rho)
        for lo, hi in ((10, 28), (28, min(59, M - 1)), (40, min(59, M - 1))):
            if hi <= lo: continue
            la = lq = lR = 0.0; sa = sq = 0.0
            for m in range(lo, hi):
                Z = evf(poly(N, m, (0, 1, 2)), r); P1 = evf(poly(N, m, (0,)), r); E = evf(poly(N, m, (1,)), r); O = evf(poly(N, m, (2,)), r)
                al = P1 / Z; q = E / (E + O) if E + O else 0.5
                f = lambda a, qq: a * (1 + r) + (1 - a) * (r + (1 - r) * qq)
                R0 = f(0.5, 0.5); R = f(al, q)
                pa = 0.5 * ((f(al, 0.5) - R0) + (R - f(0.5, q))); pq = 0.5 * ((f(0.5, q) - R0) + (R - f(al, 0.5)))
                # log split proportional to the additive split
                tot = math.log(R / R0)
                if R != R0:
                    la += tot * pa / (R - R0); lq += tot * pq / (R - R0)
                lR += math.log(R); sa += al; sq += q
            n = hi - lo
            w(f"{str(rho):>6} {lo:>3}..{hi:<4} {math.exp(lR / n):>9.5f} {0.75 * (1 + r):>9.5f} {sa / n:>8.4f} {sq / n:>8.4f} {math.exp(la / n):>11.5f} {math.exp(lq / n):>9.5f}\n")
    w("(alpha part x q part = R_meas / R_indep; each is the geometric-mean multiplicative contribution)\n")
    # ---- 6. rate curve and critical rho
    w("\n== per-step rate of Z_m(rho) over the last 12 steps (m = M-12 .. M) on a fine rho grid\n")
    for r in (0.20, 0.25, 0.28, 0.30, 0.32, 1 / 3, 0.34, 0.36, 0.40, 0.5):
        Za = evf(poly(N, M - 12, (0, 1, 2)), r); Zb = evf(poly(N, M, (0, 1, 2)), r)
        Zc = evf(poly(N, M - 24, (0, 1, 2)), r)
        w(f"rho = {r:.4f}: rate(m {M-24}..{M-12}) = {(Za / Zc) ** (1 / 12):.5f}, rate(m {M-12}..{M}) = {(Zb / Za) ** (1 / 12):.5f}\n")
    # ---- 7. summed identity: sum_m Z_m(rho) = sum_K rho^K nodes(K), checked for weights whose whole tree sits below M
    nodes387 = {1: 3, 2: 9, 3: 36, 4: 154, 5: 477}
    w("\n== summed identity: sum over depths of weight-K node counts = 387's nodes(K) (every weight-K node has depth <= H_max(K) - 1)\n")
    for K, v in nodes387.items():
        s = sum(sum(N[m].get(K, (0, 0, 0))) for m in N)
        w(f"K = {K}: sum_m N[m][K] = {s}, 387 nodes(K) = {v}, equal: {s == v}\n")
    # ---- 8. by-weight view: for each weight, the class shares pooled over depths
    w("\n== pooled class shares by weight K (all depths <= M): share 1-legal, share forced-even among forced\n")
    for K in range(1, 13):
        a = b = c = 0
        for m in N:
            t = N[m].get(K)
            if t: a += t[0]; b += t[1]; c += t[2]
        w(f"K = {K:>2}: nodes {a+b+c:>10}  alpha {a/(a+b+c):.4f}  q {b/(b+c):.4f}\n")
    o.close()

main()
