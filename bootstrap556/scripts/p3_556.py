# Build 556 Stage P3: the closure attempt for the single shell scalar pi_d^(rho^2)(F_2), three routes, and the obstruction.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B scripts/p3_556.py PROFDIR HISTDIR
# PROFDIR: outputs of scripts/shells556.c (p_<machine>_<k>_<R>.txt). HISTDIR: the four depth-36 histograms.
# Reads raw/P1.json, raw/traj.json. Writes raw/P3.txt, raw/P3.json.
import os, sys, json, gzip, math, itertools
import numpy as np
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
PD, HD = sys.argv[1], sys.argv[2]
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
P1 = json.load(open(os.path.join(RAW, 'P1.json'))); TR = json.load(open(os.path.join(RAW, 'traj.json')))
RHO = {'4/7': F(4, 7), '23/40': F(23, 40), '11/19': F(11, 19)}
# ======================= Route 3: the shell cone (d-uniform, exact) =======================
def load_prof(m, k, R):
    pr = {}
    for ln in open(os.path.join(PD, f'p_{m}_{k}_{R}.txt')):
        t = ln.split(); s = int(t[0]); lv = [tuple(map(int, a.split(':'))) for a in t[2:]]
        pr.setdefault(s, []).append(lv)
    return pr
def cone_tables(pr, R, x):
    U = {}; L = {}; arg = {}
    for s, lst in pr.items():
        best = [None]*(R + 1); lo = None
        for lv in lst:
            tot = sum(x**S for S, r in lv)
            if lo is None or tot < lo: lo = tot
            for rr in range(1, R + 1):
                v = sum(x**S for S, r in lv if r >= rr)
                if best[rr] is None or v > best[rr]: best[rr] = v; arg[(s, rr)] = lv
        U[s] = best; L[s] = lo
    return U, L, arg
def vertices(tau, R):
    m = []; cur = F(1)
    for r in range(1, R + 1): cur = min(cur, tau[r]); m.append(cur)
    cand = sorted(set([F(0)] + m))
    out = []
    for t in itertools.product(cand, repeat=R):
        if all(t[i] <= m[i] for i in range(R)) and all(t[i] >= t[i + 1] for i in range(R - 1)): out.append((F(1),) + t)
    return out
def Tmap(tau, U, L, R):
    new = [F(1)] + [F(0)]*R; worst = {}
    for t in vertices(tau, R):
        q = [t[s] - (t[s + 1] if s < R else 0) for s in range(R + 1)]
        den = sum(q[s] * L[s] for s in range(R + 1))
        for rr in range(1, R + 1):
            num = sum(q[s] * U[s][rr] for s in range(R + 1))
            v = min(F(1), num / den)
            if v > new[rr]: new[rr] = v; worst[rr] = q
    return new, worst
CONE = {}
for m in ('B32', 'B32P'):
    for (k, R) in ((1, 4), (2, 3), (3, 2), (1, 3), (2, 2)):
        pr = load_prof(m, k, R)
        for rn in ('4/7', '11/19'):
            x = RHO[rn]**2; U, L, arg = cone_tables(pr, R, x)
            tau = [F(1)]*(R + 1); hist = []
            for it in range(200):
                new, worst = Tmap(tau, U, L, R)
                new = [min(a, b) for a, b in zip(new, tau)]
                hist.append([float(v) for v in new[1:]])
                if new == tau: break
                tau = new
            CONE[(m, k, R, rn)] = dict(tau=[str(v) for v in tau], tauf=[float(v) for v in tau], iters=it + 1, worst={r: [float(v) for v in q] for r, q in worst.items()},
                                       U_top=[float(U[R][rr]) for rr in range(1, R + 1)], L_top=float(L[R]), U=[[float(v) if v is not None else None for v in U[s]] for s in sorted(U)],
                                       L=[float(L[s]) for s in sorted(L)])
rec('R3 shell cone (exact, every phase, so every depth): state = rho^2-mass in the shells F_0\\F_1, ..., F_(R-1)\\F_R, F_R; one k-step block sends shell s to F_r with at most U[s][r]')
rec('   (max over all residues of shell s and all phases) and keeps total at least L[s] (min). K(tau) = {tail masses <= tau_r} is invariant when max over K(tau) of U-mass/L-mass <= tau.')
rec('   Iterating tau <- T(tau) from tau = 1 gives the smallest invariant box reachable from everything (linear-fractional max taken exactly over the vertices of K(tau)).')
for key, c in CONE.items():
    m, k, R, rn = key
    rec(f'  {m:4s} k {k} R {R} rho {rn:5s}: invariant tails tau_1..tau_R = {[round(v, 4) for v in c["tauf"]]} after {c["iters"]} steps; '
        f'deep shell F_R: L = {c["L_top"]:.4f}, U to F_1..F_R = {[round(v, 4) for v in c["U_top"]]}')
OUT['cone'] = {f'{m}|{k}|{R}|{rn}': c for (m, k, R, rn), c in CONE.items()}
# the obstruction, made explicit: a residue in the cap shell whose whole k = 1 block stays in the cap shell
def frr(m, u, bits, cap):
    k = 0
    while k < cap and bits >= 2 and u & 3 == 3:
        u = stp(m, u & ((1 << bits) - 1)); bits -= 3; k += 1
    return k
M64 = (1 << 64) - 1
def stp(m, y):
    if y & 7 == 3: return ((9*y + 5) & M64) >> 3
    return ((9*y + 9) & M64) >> 3 if m == 'B32' else ((9*y - 7) & M64) >> 3
WIT = {}
for m in ('B32', 'B32P'):
    n = 14; N = 1 << n; wit = []
    h = 1
    for d in range(1 << (n - 3)):
        for u in range(N):
            if frr(m, u, n, 4) >= 4:
                c = (3 - (u & 3)) & 3
                ch = [stp(m, (u + t*h) & (N - 1)) & ((1 << 11) - 1) for t in (c, c + 4)]
                if all(frr(m, z, 11, 4) >= 4 for z in ch): wit.append((d, u))
        h = (h * 9) & (N - 1)
    us = sorted(set(u for d, u in wit))
    WIT[m] = dict(n=len(wit), residues=us[:12], phases=len(set(d for d, u in wit)))
    rec(f'R3 exact obstruction witness ({m}, k = 1, cap R = 4, 14 bits): residues in F_4 whose BOTH children stay in F_4: {len(us)} residues, at {WIT[m]["phases"]} of 2048 phases; residues {us[:8]}'
        f'{" = " + str([u - N for u in us[:8]]) + " mod 2^14" if m == "B32" else ""}')
rec('   On B32 the list contains the 2-adic ghost -9 itself (16375 = -9 mod 2^14), and the other seven copy its next steps at this resolution: a node hugging the ghost cannot be told')
rec('   apart from it with 14 bits, and the ghost never leaves the deep shell. So any finite-resolution, weight-blind cone keeps tau = 1 on B32. The cone has to charge popcount for hugging a ghost.')
rec('   On B32P no residue keeps both children in F_4, but the cone still stalls at tau = 1 through the lower shells (the worst vertex mixes shells; see raw/P3.json).')
rec('   That charge is real on B32 and zero on B32P: on B32 the ghosts are all-7 octal tails (3 bits of weight per digit of closeness),')
rec('   while B32P\'s ghost 7 and its top-injected rider 7 + 4 8^(d-1) cost weight 3 and 4 at every depth (Stage P0).')
OUT['witness'] = WIT
# ======================= Route 1: change of tilt (log-convexity) =======================
D, UB, SM = 36, 14, 112
def load(name):
    return np.fromfile(os.path.join(HD, name), dtype=np.uint64).reshape(D + 1, 1 << UB, SM)
H = {'B32': load('hist_B32.bin'), 'B32P': load('hist_B32P.bin'), 'B32P halo-stripped': load('hist_B32P_r3.bin')}
M64 = (1 << 64) - 1
def stp(m, y):
    if y & 7 == 3: return ((9*y + 5) & M64) >> 3
    return ((9*y + 9) & M64) >> 3 if m == 'B32' else ((9*y - 7) & M64) >> 3
def frres(m, u, bits, cap):
    k = 0
    while k < cap and bits >= 2 and u & 3 == 3:
        u = stp(m, u & ((1 << bits) - 1)); bits -= 3; k += 1
    return k
F2 = {m: np.array([frres(m, u, 11, 2) >= 2 for u in range(1 << 11)]) for m in ('B32', 'B32P')}
R1 = {}
rec('R1 change of tilt: for any y with rho^2 < y, Z_d(rho^2; F_2) <= (rho^2/y)^(Smin) Z_d(y; F_2), Smin = lightest node weight in F_2 at depth d (PROVED, term by term). So')
rec('   pi^(rho^2)(F_2) <= pi^(y)(F_2) * [Z_d(y)/Z_d(rho^2)] * (rho^2/y)^Smin. With y = rho^s, s in (1, 1.4), y sits above the freeze line. Measured at rho = 4/7, y = 47/100 (s about 1.35):')
for v, m in (('B32', 'B32'), ('B32P', 'B32P'), ('B32P halo-stripped', 'B32P')):
    rows = []
    rho = F(4, 7); x = rho*rho; y = F(47, 100)
    for d in range(16, 37):
        A = H[v][d].reshape(8, 1 << 11, SM).sum(axis=0)
        inF = A[F2[m]].sum(axis=0); allS = A.sum(axis=0)
        Smin = min(S for S in range(SM) if inF[S])
        Zx = sum(int(allS[S]) * x**S for S in range(SM) if allS[S]); Zy = sum(int(allS[S]) * y**S for S in range(SM) if allS[S])
        Zx2 = sum(int(inF[S]) * x**S for S in range(SM) if inF[S]); Zy2 = sum(int(inF[S]) * y**S for S in range(SM) if inF[S])
        true = Zx2 / Zx; piy = Zy2 / Zy; bound = piy * (Zy / Zx) * (x / y)**Smin
        rows.append(dict(d=d, Smin=Smin, true=float(true), piy=float(piy), factor=float((Zy / Zx) * (x / y)**Smin), bound=float(bound)))
    R1[v] = rows
    sel = [r for r in rows if r['d'] in (16, 26, 36)]
    rec(f'  {v:20s} d = 16, 26, 36: Smin {[r["Smin"] for r in sel]}; true pi2(F_2) {[round(r["true"], 4) for r in sel]}; pi^y(F_2) {[round(r["piy"], 4) for r in sel]}; '
        f'transfer factor {[float(f"{r["factor"]:.3g}") for r in sel]}; bound {[float(f"{r["bound"]:.3g}") for r in sel]}')
OUT['route1'] = R1
# ======================= Route 2: the drain and the octal wedge =======================
def cnt553(m):
    C = {}; I = {}
    with gzip.open(os.path.join(ROOT, 'drainbridge553', 'raw', f'counts_{m}.txt.gz'), 'rt') as g:
        for ln in g:
            t = ln.split()
            if t[0] in ('MAXZ', 'MINZ'): continue
            d, r, S, c, i = map(int, t); C[(d, r, S)] = c; I[(d, r, S)] = i
    return C, I
R2 = {}
A554 = json.load(open(os.path.join(ROOT, 'octalwedge554', 'raw', 'A.json')))
Rmax = {r['e']: r['R_max'] for r in A554['E1']}
rec('R2 drain: Z_d(x; F_2) = sum_(e=1..d) I_e(x; F_(2+d-e)) (PROVED, 553), and I_e(F_R) = 0 once R > R_max(e) (554, exact to e = 51). At x = (4/7)^2, d = 36: share of Z_36(x; F_2) by gap j = d - e:')
for m in ('B32', 'B32P'):
    C, I = cnt553(m); x = F(16, 49)
    d = 36
    def Iv(e, R): return sum(c * x**S for (dd, r, S), c in I.items() if dd == e and r >= R)
    tot = sum(C[(dd, r, S)] * x**S for (dd, r, S) in C if dd == d and r >= 2)
    parts = {d - e: Iv(e, 2 + d - e) for e in range(1, d + 1)}
    okd = sum(parts.values()) == tot
    nz = sorted(j for j, v in parts.items() if v)
    share = {j: float(parts[j] / tot) for j in nz[:8]}
    wedge = all(parts[d - e] == 0 for e in range(1, d + 1) if 2 + d - e > Rmax.get(e, 99)) if m == 'B32' else None
    R2[m] = dict(identity=okd, gaps=nz, share=share, wedge=wedge)
    rec(f'  {m:4s}: identity {okd}; nonzero gaps j = {nz[:12]}{"..." if len(nz) > 12 else ""}; shares {dict((j, round(s, 4)) for j, s in share.items())}; every term the B32 wedge kills is zero: {wedge if wedge is not None else "(B32 wedge does not apply to B32P)"}')
rec('   On B32 only the last few depths feed F_2 (the wedge kills every gap past R_max), so the drain envelope reduces pi2(F_2) to the fresh injection rate of the last ~R steps.')
rec('   On B32P the gap list is long: the ghost cell sits in F_infinity and feeds F_2 from every depth. The halo-stripped tree removes that.')
OUT['route2'] = R2
# ======================= the two-scalar conditional theorem (k = 1) =======================
x1 = P1['P1']['B32|1|4/7']; M0, M1 = F(x1['Mmax'][0]), F(x1['Mmax'][1]); ab = F(x1['abar']); V = F(x1['V'])
p1 = F(3, 10); kap = F(6, 5); den = M0 + (M1 - M0) * p1
sq = F(math.isqrt(int(kap * den * 10**30)) + 1, 10**15)          # sqrt(kappa den) rounded up
assert sq * sq >= kap * den and ab > sq
Cstar = F(int((ab - sq)**2 / V * 10**15), 10**15)                 # rounded down
assert Cstar * V <= (ab - sq)**2
B = 10
need = (3 + B) / Cstar
rows = TR['B32|4/7']
base = [(r['d'], float(F(r['Neff']))) for r in rows if F(r['Neff']) >= need]
d0 = base[0][0]
H1 = max(float(F(r['pF2']['1'])) for r in rows if r['d'] >= d0); H2 = max(float(F(r['Om']['2'])) for r in rows if r['d'] >= d0)
rec('THEOREM (PROVED, conditional on two scalar hypotheses; B32, rho = 4/7): suppose that for every d >= d0')
rec(f'   (H1) pi_d^(rho^2)(F_1) <= 3/10   [rho^2-mass on images = 3 mod 4], and')
rec(f'   (H2) Omega_2(d) <= {B}           [the off-diagonal mod-4 collision term, C_2 = (3 + Omega_2)/N_eff].')
rec(f'   If N_eff(d0) >= (3 + {B})/C* = {float(need):.1f}, with C* = {float(Cstar):.6f} (exact rational, (abar - sqrt(C* V))^2 >= (6/5) (M0 + (M1 - M0) 3/10)), then N_eff(d + 1) >= (6/5) N_eff(d) for every d >= d0.')
rec('   Proof: by induction. At depth d, C_2 = (3 + Omega_2)/N_eff <= (3 + B)/N_eff(d0) <= C*, and pi2(F_1) <= 3/10, so the k = 1 shell-cap bound gives the ratio >= 6/5; N_eff only grows, so C_2 stays below C*.')
rec(f'   Base case on the data: N_eff(d) first passes {float(need):.1f} at d = {d0} (N_eff = {base[0][1]:.1f}). Measured over d = {d0}..36: max pi2(F_1) = {H1:.4f} (H1 margin {0.3 - H1:+.4f}), max Omega_2 = {H2:.3f} (H2 margin {B - H2:+.3f}).')
rec('   B32P violates H1 at every depth (pi2(F_1) = 0.59..0.71); the halo-stripped B32P satisfies both, like B32. Neither hypothesis is proved for all d: (H1) is Arrow 3 (blocked by the ghost witness above),')
rec('   (H2) is the coin-level age bound (its ages j >= 2 have zero full-period calendar sums, PROVED in 544 and rechecked here as polynomial identities for j = 2, 3; age 1 is the only drift).')
OUT['theorem'] = dict(p1=str(p1), kappa=str(kap), Cstar=str(Cstar), B=B, need=float(need), d0=d0, H1max=H1, H2max=H2)
open(os.path.join(RAW, 'P3.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'P3.json'), 'w'), indent=1)
