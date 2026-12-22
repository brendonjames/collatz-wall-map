# Build 556 Stages P1 + P2: the rho^4-free shell-cap theorem, its thresholds, and the exact depth-36 trajectories
# (N_eff, character energies C_m, off-diagonal Omega_m, shell masses pi^(x)(F_r)) on five tree variants.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B scripts/p12_556.py HISTDIR
# HISTDIR: hist_B32.bin, hist_B32P.bin (Build 554, full trees) and hist_B32_r3.bin, hist_B32P_r3.bin (root digit 3 only,
# scripts/tree556.c). All u64 HIST[d][u mod 2^14][S], d = 0..36.
# Writes raw/P1.txt, raw/P1.json, raw/P2.txt, raw/P2.json, raw/traj.json.
import os, sys, json, math, time, hashlib
import numpy as np
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
HD = sys.argv[1]; D, UB, SM = 36, 14, 112
t0 = time.time()
T1 = []; T2 = []; O1 = {}; O2 = {}
def r1(s): T1.append(s); print(s, flush=True)
def r2(s): T2.append(s); print(s, flush=True)
M64 = (1 << 64) - 1
def stp(m, y):
    if y & 7 == 3: return ((9*y + 5) & M64) >> 3
    return ((9*y + 9) & M64) >> 3 if m == 'B32' else ((9*y - 7) & M64) >> 3
def frres(m, u, bits, cap):
    k = 0
    while k < cap and bits >= 2 and u & 3 == 3:
        u = stp(m, u & ((1 << bits) - 1)); bits -= 3; k += 1
    return k
def tables(m, k, h):
    memo = {}
    def sub(u, hh, kk):
        if kk == 0: return (1,)
        msk = (1 << (3*kk - 1)) - 1; u &= msk; hh &= msk; key = (u, hh, kk)
        if key in memo: return memo[key]
        c = (3 - (u & 3)) & 3; out = [0] * (3*kk + 1)
        for t in (c, c + 4):
            ch = sub(stp(m, (u + t*hh) & msk), hh*9, kk - 1); pc = bin(t).count('1')
            for i, v in enumerate(ch): out[pc + i] += v
        memo[key] = tuple(out); return memo[key]
    return [sub(u, h, k) for u in range(1 << (3*k - 1))]
def ev(c, w):
    s = F(0); p = F(1)
    for v in c:
        if v: s += v * p
        p *= w
    return s
RHO = {'4/7': F(4, 7), '23/40': F(23, 40), '11/19': F(11, 19), '29/50': F(29, 50)}
# ======================= P1: shell-cap theorem (every phase, so every depth) =======================
r1('P1 shell-cap theorem (PROVED): for any probability law pi on residues u mod 2^(3k-1) with shell masses pi(F_r) (F_r = free run >= r, r <= k),')
r1('   E_pi[M_k(u; x)] = sum_r pi(F_r \\ F_(r+1)) * (shell average) <= sum_r pi(shell r) M^max_(k,r)(x) = M^max_(k,0) + sum_(r=1..k) Delta_(k,r) pi(F_r),')
r1('   Delta_(k,r) = M^max_(k,r) - M^max_(k,r-1). No spreading assumption on pi at all. The maxima below are taken over EVERY phase 9^d, so the bound holds at every depth d.')
r1('P1 numerator (PROVED, pairing inequality on the residue characters): for the rho-tilted law pi at resolution 2^n (n = 3k-1) with character energy C = sum_(h != 0) |pi^(h)|^2,')
r1('   |E_pi[f] - E_U[f]| <= sqrt(C) * sqrt(Var_U f), so E_pi[M_k(rho)] >= abar - sqrt(C * V), abar = ((1+rho)^3/4)^k (uniform mean, every phase), V = max over phases of Var_U M_k(rho).')
P1 = {}
SH = {}
for k in (1, 2, 3, 4):
    n = 3*k - 1; N = 1 << n
    phases = sorted(set(pow(9, d, N) for d in range(0, 1 << max(n - 3, 0))))
    for m in ('B32', 'B32P'):
        shell = [frres(m, u, n, k) for u in range(N)]
        TB = {h: tables(m, k, h) for h in phases}
        SH[(m, k)] = (shell, TB)
        for rn, rho in RHO.items():
            x = rho * rho
            Mmax = [None]*(k + 1); Mmin = [None]*(k + 1); abar_ok = True; V = F(0)
            ab = ((1 + rho)**3 / 4)**k
            for h, T in TB.items():
                vals = {}
                for u in range(N):
                    c = T[u]
                    if c not in vals: vals[c] = (ev(c, rho), ev(c, x))
                    a, b = vals[c]; s = shell[u]
                    if Mmax[s] is None or b > Mmax[s]: Mmax[s] = b
                    if Mmin[s] is None or a < Mmin[s]: Mmin[s] = a
                A = [vals[T[u]][0] for u in range(N)]
                mu = sum(A) / N; abar_ok &= mu == ab
                var = sum((a - mu)**2 for a in A) / N; V = max(V, var)
            Dl = [Mmax[r] - Mmax[r - 1] for r in range(1, k + 1)]
            P1[(m, k, rn)] = dict(Mmax=Mmax, Delta=Dl, abar=ab, V=V, abar_ok=abar_ok, Mmin_rho=Mmin)
for m in ('B32', 'B32P'):
    for k in (1, 2, 3, 4):
        x = P1[(m, k, '4/7')]
        r1(f'  {m:4s} k {k} rho 4/7: abar = {x["abar"]} ({float(x["abar"]):.5f}, uniform mean at every phase: {x["abar_ok"]}), abar^2 = {float(x["abar"]**2):.5f}, V = {float(x["V"]):.5f}; '
           f'M^max_(k,r)(rho^2), r = 0..{k}: ' + ', '.join(f'{float(v):.5f}' for v in x['Mmax']) + '; Delta: ' + ', '.join(f'{float(v):+.5f}' for v in x['Delta']))
# k = 2: the single-scalar threshold.  E[M_2(rho^2)] <= B01 (1 - pi(F_2)) + M2 pi(F_2), B01 = max(M^max_0, M^max_1).
r1('P1 k = 2, single scalar: E_pi2[M_2(rho^2)] <= B01 (1 - pi2(F_2)) + M^max_2 pi2(F_2), B01 = max(M^max_(2,0), M^max_(2,1)). Growth is certified when (abar - sqrt(C V))^2 > that, i.e.')
r1('   pi2(F_2) < tau_2*(C) = ((abar - sqrt(C V))^2 - B01) / (M^max_2 - B01). At C = 0 this is the largest possible threshold.')
TAU = {}
for m in ('B32', 'B32P'):
    for rn in ('4/7', '23/40', '11/19', '29/50'):
        x = P1[(m, 2, rn)]; Mx = x['Mmax']; B01 = max(Mx[0], Mx[1]); ab = x['abar']; V = x['V']
        tau0 = (ab*ab - B01) / (Mx[2] - B01) if Mx[2] > B01 else None
        # the C at which tau hits 0: (abar - sqrt(C V))^2 = B01  ->  C0 = (abar - sqrt(B01))^2 / V ; report a rational lower bound
        sq = F(math.isqrt(int(B01 * 10**24)), 10**12)          # sqrt(B01) rounded down
        while sq * sq > B01: sq -= F(1, 10**12)
        sqU = sq + F(1, 10**12)                                 # > sqrt(B01)
        C0 = (ab - sqU)**2 / V if ab > sqU else F(0)
        TAU[(m, rn)] = dict(B01=B01, M2=Mx[2], tau0=tau0, C0_lower=C0, D1=x['Delta'][0])
        r1(f'  {m:4s} rho {rn:5s}: abar^2 = {float(ab*ab):.5f}; B01 = {float(B01):.5f} (Delta_1 = {float(x["Delta"][0]):+.5f}); M^max_2 = {float(Mx[2]):.5f}; '
           f'tau_2*(C = 0) = {float(tau0) if tau0 is not None else None:.5f}; growth needs C_5(pi^rho) < {float(C0):.5f} even when pi2(F_2) = 0')
# k = 1: the single scalar is pi2(F_1) (images = 3 mod 4), and the numerator only needs the mod-4 character energy C_2
r1('P1 k = 1, single scalar (PROVED): E_pi2[M_1(rho^2)] = (1 + x) sum_c pi2(coin c) x^pop(c) <= M^max_(1,0) (1 - pi2(F_1)) + M^max_(1,1) pi2(F_1), so growth N_eff(d+1) > N_eff(d) holds when')
r1('   pi2(F_1) < tau_1*(C_2) = ((abar_1 - sqrt(C_2 V_1))^2 - M^max_(1,0)) / (M^max_(1,1) - M^max_(1,0)), C_2 = mod-4 character energy of the rho-law.')
for m in ('B32', 'B32P'):
    for rn in ('4/7', '23/40', '11/19', '29/50'):
        x = P1[(m, 1, rn)]; Mx = x['Mmax']; ab = x['abar']; V = x['V']
        tz = (ab*ab - Mx[0]) / (Mx[1] - Mx[0])
        # C threshold at pi2(F_1) = 1/4 and at 3/10: (abar - sqrt(C V))^2 = M0 + (M1 - M0) p  ->  C = (abar - sqrt(den))^2 / V, reported as a rational lower bound
        cs = []
        for pp in (F(1, 4), F(3, 10)):
            den = Mx[0] + (Mx[1] - Mx[0]) * pp
            sq = F(math.isqrt(int(den * 10**24)) + 1, 10**12)
            cs.append(float((ab - sq)**2 / V) if ab > sq else 0.0)
        TAU[(m, rn, 1)] = dict(tau0=tz)
        r1(f'  {m:4s} rho {rn:5s}: M^max_(1,0) = {Mx[0]} = {float(Mx[0]):.5f}, M^max_(1,1) = {Mx[1]} = {float(Mx[1]):.5f}, abar_1 = {ab}; tau_1*(0) = {float(tz):.5f}; '
           f'C_2 may be as large as {cs[0]:.4f} when pi2(F_1) = 1/4, {cs[1]:.4f} when pi2(F_1) = 3/10')
# the prompt's pointwise claim: M_2(u; rho^2) < abar_1^4 for the residues outside F_2, at every phase
for rn in ('4/7', '23/40', '11/19'):
    rho = RHO[rn]; x = rho*rho; tgt = ((1 + rho)**3 / 4)**4
    shell, TB = SH[('B32', 2)]
    cnt = [sum(1 for u in range(32) if shell[u] < 2 and ev(TB[h][u], x) < tgt) for h in TB]
    r1(f'P1 check of the prompt\'s pointwise claim, B32 rho {rn}: residues u mod 32 outside F_2 with M_2(u; rho^2) < abar_1(rho)^4, per phase: {sorted(set(cnt))} of {sum(1 for u in range(32) if shell[u] < 2)} outside F_2')
O1['P1'] = {f'{m}|{k}|{rn}': dict(Mmax=[str(v) for v in d_['Mmax']], Delta=[str(v) for v in d_['Delta']], abar=str(d_['abar']), V=str(d_['V'])) for (m, k, rn), d_ in P1.items()}
O1['tau'] = {'|'.join(map(str, key)): {kk: (str(v) if v is not None else None) for kk, v in d_.items()} for key, d_ in TAU.items()}
# ======================= measured trajectories from the histograms =======================
def load(name):
    p = os.path.join(HD, name); a = np.fromfile(p, dtype=np.uint64).reshape(D + 1, 1 << UB, SM); return a.astype(np.int64)
HF = {'B32': load('hist_B32.bin'), 'B32P': load('hist_B32P.bin')}
H3 = {'B32': load('hist_B32_r3.bin'), 'B32P': load('hist_B32P_r3.bin')}
okr = all(int(H3[m][d].sum()) == (2**(d - 1) if d >= 1 else 1) for m in H3 for d in range(D + 1))
VAR = ['B32', 'B32 root 3', 'B32P', 'B32P stripped', 'B32P halo-stripped']
def Hd(v, d):
    if v == 'B32': return HF['B32'][d]
    if v == 'B32 root 3': return H3['B32'][d]
    if v == 'B32P': return HF['B32P'][d]
    if v == 'B32P halo-stripped': return H3['B32P'][d]
    a = HF['B32P'][d].copy()
    if d >= 1: a[7, 3] -= 1
    return a
mach = {'B32': 'B32', 'B32 root 3': 'B32', 'B32P': 'B32P', 'B32P stripped': 'B32P', 'B32P halo-stripped': 'B32P'}
r2(f'P2 the root-digit-3 trees hold 2^(d-1) nodes at every depth d >= 1 (half the tree): {okr}')
FR11 = {m: np.array([frres(m, u, 11, 4) for u in range(1 << 11)]) for m in ('B32', 'B32P')}
TRJ = {}
MEAS_R = ('4/7', '23/40', '11/19', '29/50')
for v in VAR:
    for rn in MEAS_R:
        rho = RHO[rn]; p, q = rho.numerator, rho.denominator
        w1 = np.array([p**S * q**(2*SM - S) for S in range(SM)], dtype=object)              # rho^S * q^(2SM)
        w2 = np.array([p**(2*S) * q**(2*SM - 2*S) for S in range(SM)], dtype=object)        # rho^(2S) * q^(2SM)
        rows = []
        for d in range(1, D + 1):
            A = Hd(v, d).reshape(8, 1 << 11, SM).sum(axis=0).astype(object)
            L1 = A.dot(w1); L2 = A.dot(w2)
            Z1 = sum(L1); Z2 = sum(L2)
            # both sums carry the scale q^(2SM), so N_eff = Z1^2 / Z2 / q^(2SM)
            neff = F(Z1 * Z1, Z2 * q**(2*SM))
            C = {}
            for mm in (2, 3, 5, 8, 11):
                Lm = L1.reshape(-1, 1 << mm).sum(axis=0) if mm < 11 else L1
                C[mm] = F((1 << mm) * sum(int(x)*int(x) for x in Lm), Z1 * Z1) - 1
            fr_ = FR11[mach[v]]
            pf = {r: F(int(sum(L2[fr_ >= r])), Z2) for r in range(1, 5)}
            pf1 = {r: F(int(sum(L1[fr_ >= r])), Z1) for r in range(1, 5)}
            rows.append(dict(d=d, Neff=neff, C=C, Om={mm: C[mm] * neff - ((1 << mm) - 1) for mm in C}, pF2=pf, pF1=pf1, Z1=F(Z1, q**(2*SM)), Z2=F(Z2, q**(2*SM))))
        TRJ[(v, rn)] = rows
    r2(f'  trajectories {v} done ({time.time() - t0:.0f}s)')
# m = 14 at d = 24, 36 (full resolution)
C14 = {}
for v in VAR:
    for rn in ('4/7', '11/19'):
        rho = RHO[rn]; p, q = rho.numerator, rho.denominator
        w1 = np.array([p**S * q**(SM - S) for S in range(SM)], dtype=object)
        for d in (24, 36):
            L1 = Hd(v, d).astype(object).dot(w1); Z1 = sum(L1)
            C14[(v, rn, d)] = F((1 << 14) * sum(int(x)*int(x) for x in L1), Z1 * Z1) - 1
# ---- report P2 trajectories
r2('P2 exact N_eff(d), C_m(pi_d^(rho)) and Omega_m(d) = N_eff C_m - (2^m - 1) (exact Fractions; floats shown), rho = 4/7, selected depths:')
for v in VAR:
    rows = TRJ[(v, '4/7')]
    r2(f'  {v:20s} d:N_eff/Omega_3/Omega_5/Omega_8  ' + '  '.join(f"{x['d']}:{float(x['Neff']):.3g}/{float(x['Om'][3]):.2f}/{float(x['Om'][5]):.2f}/{float(x['Om'][8]):.1f}" for x in rows if x['d'] in (4, 8, 12, 16, 20, 24, 28, 32, 36)))
r2('P2 C_5(pi_d^(rho)) at rho = 4/7 (d = 16..36) and C_14 at d = 24, 36:')
for v in VAR:
    rows = TRJ[(v, '4/7')]
    r2(f'  {v:20s} C_5: ' + ' '.join(f"{float(x['C'][5]):.4f}" for x in rows if x['d'] >= 16) + f';  C_14(24) = {float(C14[(v, "4/7", 24)]):.4g}, C_14(36) = {float(C14[(v, "4/7", 36)]):.4g}')
# ---- P1 against the measurements
r1('P1 measured pi_d^(rho^2)(F_2) against tau_2*(C) with the measured C = C_5(pi_d^(rho)), d = 16..36 (k = 2):')
CERT = {}
for v in VAR:
    m = mach[v]
    for rn in MEAS_R:
        tt = TAU[(m, rn)]; x = P1[(m, 2, rn)]; ab, V = x['abar'], x['V']; B01, M2 = tt['B01'], tt['M2']
        res = []
        for row in TRJ[(v, rn)]:
            C = row['C'][5]; pf2 = row['pF2'][2]
            # exact test without square roots: need abar - sqrt(C V) > sqrt(den), den = B01 (1 - pf2) + M2 pf2
            den = B01 * (1 - pf2) + M2 * pf2
            ok = False
            if C * V < ab * ab:
                # (abar - sqrt(CV))^2 > den  <=>  abar^2 + CV - den > 2 abar sqrt(CV)  (both sides >= 0 required)
                lhs = ab*ab + C*V - den
                ok = lhs > 0 and lhs*lhs > 4*ab*ab*C*V and ab*ab > C*V
            res.append(dict(d=row['d'], C=float(C), pF2=float(pf2), den=float(den), cert=ok))
        CERT[(v, rn)] = res
        win = [r for r in res if r['d'] >= 16]
        r1(f'  {v:20s} rho {rn:5s}: tau_2*(0) = {float(tt["tau0"]):.4f}; pi2(F_2) over d = 16..36 in [{min(r["pF2"] for r in win):.4f}, {max(r["pF2"] for r in win):.4f}]; '
           f'C_5 in [{min(r["C"] for r in win):.4f}, {max(r["C"] for r in win):.4f}] (needs < {float(tt["C0_lower"]):.4f}); certified depths {sum(r["cert"] for r in win)}/21')
O1['cert'] = {f'{v}|{rn}': r for (v, rn), r in CERT.items()}
# all shells, k = 1..4: E[M_k(rho^2)] <= sum_r pi2(shell r) M^max_(k,r) with the measured shell masses, numerator with C_(3k-1)
r1('P1 every k = 1..4 with every measured shell mass (the multi-scalar version): certified when (abar - sqrt(C_(3k-1) V))^2 > sum_r pi2(F_r \\ F_(r+1)) M^max_(k,r); depths certified out of d = 16..36:')
CK = {}
for v in VAR:
    m = mach[v]
    line = []
    for rn in MEAS_R:
        parts = []
        for k in (1, 2, 3, 4):
            x = P1[(m, k, rn)]; ab, V, Mx = x['abar'], x['V'], x['Mmax']; n = 3*k - 1
            cnt = 0; best = None
            for row in TRJ[(v, rn)]:
                if row['d'] < 16: continue
                C = row['C'][n]; pf = [F(1)] + [row['pF2'][r] for r in range(1, k + 1)] + [F(0)]
                den = sum((pf[r] - pf[r + 1]) * Mx[r] for r in range(k + 1))
                lhs = ab*ab + C*V - den
                ok = ab*ab > C*V and lhs > 0 and lhs*lhs > 4*ab*ab*C*V
                cnt += ok
                marg = float((ab - F(math.isqrt(int(C*V*10**20)), 10**10) - F(1, 10**10))**2 / den) if ab*ab > C*V else 0.0
                best = marg if best is None else min(best, marg)
            parts.append(f'k{k} {cnt}/21 (worst ratio bound {best:.3f})')
            CK[f'{v}|{rn}|{k}'] = dict(cert=cnt, worst=best)
        line.append(f'rho {rn}: ' + ', '.join(parts))
    r1(f'  {v:20s} ' + ' | '.join(line))
O1['cert_allk'] = CK
r1('P1 measured k = 1 inputs over d = 16..36: pi2(F_1) and C_2(pi^rho):')
for v in VAR:
    for rn in ('4/7', '11/19'):
        win = [r for r in TRJ[(v, rn)] if r['d'] >= 16]
        r1(f'  {v:20s} rho {rn:5s}: pi2(F_1) in [{float(min(r["pF2"][1] for r in win)):.4f}, {float(max(r["pF2"][1] for r in win)):.4f}] (tau_1*(0) = {float(TAU[(mach[v], rn, 1)]["tau0"]):.4f}); '
           f'C_2 in [{float(min(r["C"][2] for r in win)):.2e}, {float(max(r["C"][2] for r in win)):.2e}]')
def ser(o):
    if isinstance(o, F): return str(o)
    raise TypeError
traj = {f'{v}|{rn}': [dict(d=x['d'], Neff=str(x['Neff']), C={str(k): str(c) for k, c in x['C'].items()}, Om={str(k): str(c) for k, c in x['Om'].items()},
                           pF2={str(k): str(c) for k, c in x['pF2'].items()}, pF1={str(k): str(c) for k, c in x['pF1'].items()}, Z1=str(x['Z1']), Z2=str(x['Z2'])) for x in rows]
        for (v, rn), rows in TRJ.items()}
json.dump(traj, open(os.path.join(RAW, 'traj.json'), 'w'))
O2['C14'] = {f'{v}|{rn}|{d}': str(c) for (v, rn, d), c in C14.items()}
O2['root3_ok'] = okr
open(os.path.join(RAW, 'P1.txt'), 'w').write('\n'.join(T1) + '\n'); json.dump(O1, open(os.path.join(RAW, 'P1.json'), 'w'), indent=1, default=ser)
open(os.path.join(RAW, 'P2.txt'), 'w').write('\n'.join(T2) + '\n'); json.dump(O2, open(os.path.join(RAW, 'P2.json'), 'w'), indent=1, default=ser)
r2(f'wall {time.time() - t0:.0f}s')
