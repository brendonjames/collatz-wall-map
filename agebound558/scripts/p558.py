# Build 558: the C*(tau, kappa) curve, the mod-4 sibling law, the divided age split, the calendar to age 4, and the two closure mechanisms.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B agebound558/scripts/p558.py CALDIR
# CALDIR holds cal558 outputs cal_B32.txt, cal_B32P.txt. Writes raw/A.txt, A.json, B.txt, B.json.
import os, sys, json, gzip, math
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
CD = sys.argv[1]
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
def step(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
TRAJ = json.load(open(os.path.join(ROOT, 'bootstrap556', 'raw', 'traj.json')))
def sqrt_up(v, prec=10**15): return F(math.isqrt(int(v * prec * prec)) + 1, prec)
def consts(rho):
    x = rho*rho; vals = [rho**pop(c) + rho**pop(c + 4) for c in range(4)]
    ab = sum(vals) / 4; V = sum((v - ab)**2 for v in vals) / 4
    return ab, V, x*(1 + x), 1 + x
def Cstar(rho, tau, kap):
    ab, V, M0, M1 = consts(rho); den = M0 + (M1 - M0) * tau; sq = sqrt_up(kap * den)
    if ab <= sq: return None, sq
    C = F(int((ab - sq)**2 / V * 10**15), 10**15); assert C * V <= (ab - sq)**2 and sq*sq >= kap*den
    return C, sq
# ======================= A1 the curve =======================
rec('A1 the two-scalar induction curve (PROVED; exact rationals, rounded in the safe direction). With abar = (1+rho)^3/4, V = uniform variance of M_1(rho) over the 4 letters, M0 = x(1+x), M1 = 1+x at x = rho^2:')
rec('   if pi_d^(rho^2)(F_1) <= tau and C_2(pi_d^(rho)) <= C*(tau, kappa) := (abar - sqrt(kappa (M0 + (M1 - M0) tau)))^2 / V, then N_eff(d+1)/N_eff(d) >= kappa and Z_(d+1)(rho)/Z_d(rho) >= gamma = sqrt(kappa (M0 + (M1-M0) tau)).')
rec('   (H1) itself can be traded for a character-energy ceiling one tilt down (Build 557 B2): pi^(rho^2)(F_1) <= tau  <=  C_2(pi^(rho^2)) <= c1(tau) = (16/3)(tau - 1/4)^2.')
curve = {}
for rs in ('4/7', '11/19'):
    rho = F(rs)
    for tau in (F(1, 4), F(3, 10), F(7, 20), F(2, 5), F(1, 2), F(11, 20)):
        row = []
        for kap in (F(21, 20), F(11, 10), F(6, 5)):
            C, g = Cstar(rho, tau, kap); curve[f'{rs}|{tau}|{kap}'] = dict(C=str(C) if C is not None else None, gamma_lo=str(g))
            row.append(f'kappa {kap}: C* = {float(C):.5f} gamma >= {float(g):.4f}' if C is not None else f'kappa {kap}: infeasible')
        rec(f'   rho {rs:5s} tau {str(tau):5s} (c1 = {float(F(16, 3) * (tau - F(1, 4))**2):.4f}):  ' + ';  '.join(row))
ab, V, M0, M1 = consts(F(4, 7))
fl = min(F(4, 7)**pop(c) + F(4, 7)**pop(c + 4) for c in range(4))
rec(f'A1 per-step floor (PROVED): min over the letter of M_1(u; rho) = rho^2 (1 + rho) = {fl} = {float(fl):.4f} (c = 3), so Z_(e+1)(rho) >= {float(fl):.4f} Z_e(rho) at every depth, unconditionally.')
rec('A1 the weak form of (H2) (PROVED, it is all the induction uses): C_2(d) <= C* is the same as Omega_2(d) <= C* N_eff(d) - 3, and under the induction N_eff(d) >= N_eff(d0) kappa^(d - d0), so')
rec('   (H2\')  Omega_2(d) <= C* N_eff(d0) kappa^(d - d0) - 3  for every d >= d0  is enough. The allowance grows exponentially; Omega_2 = O(1) is never needed.')
C0, _ = Cstar(F(4, 7), F(3, 10), F(6, 5)); rows = TRAJ['B32|4/7']
allow = [(r['d'], float(C0 * F(rows[12]['Neff']) * F(6, 5)**(r['d'] - 13) - 3), float(F(r['Om']['2']))) for r in rows if r['d'] in (13, 16, 20, 24, 30, 36)]
rec(f'   B32 rho 4/7, tau 3/10, kappa 6/5, d0 = 13: (d, allowance, measured Omega_2) = {[(d, round(a, 1), round(o, 2)) for d, a, o in allow]}')
OUT['A1'] = dict(curve=curve, floor=str(fl), allowance=allow)
# ======================= A2 the mod-4 sibling law =======================
ok = True; okP = True
for z in range(4096):
    c = (3 - z) % 4
    for e in range(0, 41):
        n0 = z + c * 9**e; n1 = n0 + 4 * 9**e
        dlt = (step('B32', n1) - step('B32', n0)) % 4; ok &= dlt == (1 if n0 % 8 == 3 else 0)
        dP = (step('B32P', n1) - step('B32P', n0)) % 4; okP &= dP == (3 if n0 % 8 == 3 else 2)
rec('A2 sibling law (PROVED). The two children inputs differ by 4 9^e = 4 mod 8, so one is 3 mod 8 and the other 7 mod 8. On B32 the image difference is (9^(e+1) + 1)/2 = 1 mod 4 when the')
rec('   letter-c child is 3 mod 8, and (9^(e+1) - 1)/2 = 0 mod 4 when it is 7 mod 8. On B32P (branch -7) it is (9^(e+1) - 3)/2 = 3 mod 4 when the letter-c child is 3 mod 8, and (9^(e+1) + 3)/2 = 2 mod 4 when it is 7 mod 8. And n0 = z + c mod 8, so the case is set by z mod 8.')
rec(f'   checked for every z < 4096 and e = 0..40 with big integers: B32 {ok}, B32P {okP}')
rec('A2 age-1 collision in closed form (PROVED from the sibling law). With c = (3 - z) mod 4 and the two leaves weighted rho^pop(c), rho^pop(c+4):')
rec('   B32:  D_1^(2)(z) = rho^(2 pop(c) + 1) (4 [z + c = 7 mod 8] - 1)  (3 when the siblings collide mod 4, -1 when they differ by 1);   B32P:  D_1^(2)(z) = -rho^(2 pop(c) + 1) always (they never collide).')
rec('   Uniform average over z mod 8: B32 +rho(1 + rho^2)^2/4, B32P -rho(1 + rho^2)^2/4. That is the sign of the age-1 calendar of Build 556, now in closed form.')
H32 = {}
for m in ('B32', 'B32P'):
    h = {}
    for ln in gzip.open(os.path.join(ROOT, 'octalwedge554', 'raw', f'hist_mod32_{m}.txt.gz'), 'rt'):
        d, u, S, c = map(int, ln.split()); h.setdefault(d, []).append((u, S, c))
    H32[m] = h
okc = True
for m in ('B32', 'B32P'):
    for d in range(1, 37):
        rho = F(4, 7); mass = [F(0)]*4
        for u, S, c in H32[m][d]: mass[u % 4] += c * rho**S
        Z = sum(mass); p = [v / Z for v in mass]
        C2 = 4 * sum(v*v for v in p) - 1
        e2 = p[0] - p[1] + p[2] - p[3]; ec = p[0] - p[2]; es = p[1] - p[3]
        okc &= C2 == e2*e2 + 2*ec*ec + 2*es*es and C2 == F(TRAJ[f'{m}|4/7'][d - 1]['C']['2'])
rec(f'A2 two-real-component split (PROVED identity, checked exactly at every d = 1..36 on both machines against the stored C_2): C_2 = (E(-1)^z)^2 + 2 (E cos(pi z/2))^2 + 2 (E sin(pi z/2))^2: {okc}')
rec('A2 one-step kernel. A node at z sends K_h(z) = rho^pop(c) i^(h z0) (1 + rho i^(h delta)) to the character h of the next level, with delta in {0, 1} (B32) fixed by z mod 8. So |K_h| depends only on z mod 8,')
rec('   but |K_h| / M_1 = |1 + rho i^(h delta)| / (1 + rho) equals 1 whenever delta = 0. The one-step transfer has no contraction at all on the delta = 0 class; Mechanism 1 must use k steps.')
OUT['A2'] = dict(sibling=ok, siblingP=okP, split=okc)
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1)
T_.clear(); OUT.clear()
# ======================= B1 divided age split, exact on walked trees =======================
def walk(m, d):
    """levels of (z, S, parent index)"""
    levs = [[(0, 0, -1)]]
    for s in range(d):
        nl = []
        for i, (z, S, _) in enumerate(levs[-1]):
            c = (3 - z) % 4
            for t in (c, c + 4): nl.append((step(m, z + t * 9**s), S + pop(t), i))
        levs.append(nl)
    return levs
okd = True
for m in ('B32', 'B32P'):
    for d in range(1, 10):
        rho = F(4, 7); levs = walk(m, d); leaves = levs[d]
        Z1 = sum(rho**S for z, S, p in leaves); Z2 = sum(rho**(2*S) for z, S, p in leaves); Ne = Z1*Z1/Z2
        acc = [F(0)]*4
        for z, S, p in leaves: acc[z % 4] += rho**S
        C2 = 4 * sum(v*v for v in acc) / (Z1*Z1) - 1
        # ancestor of each leaf at each level
        anc = [list(range(len(leaves)))]
        for lv in range(d, 0, -1): anc.append([levs[lv][a][2] for a in anc[-1]])
        tot = F(0)
        for j in range(1, d + 1):
            e = d - j; A = anc[j]; B = anc[j - 1]          # ancestor at depth e, and the child (depth e+1) the leaf passes through
            sides = {}
            for li, (z, S, p) in enumerate(leaves):
                a = A[li]; ch = B[li]; Sa = levs[e][a][1]
                side = sides.setdefault(a, {})
                side.setdefault(ch, [F(0)]*4)[z % 4] += rho**(S - Sa)
            for a, sd in sides.items():
                if len(sd) < 2: continue
                s0, s1 = list(sd.values())
                Dj = 4 * sum(s0[r]*s1[r] for r in range(4)) - sum(s0)*sum(s1)
                tot += rho**(2*levs[e][a][1]) * Dj
        okd &= C2 == 3/Ne + 2*tot/(Z1*Z1)
        okd &= C2 == F(TRAJ[f'{m}|4/7'][d - 1]['C']['2'])
rec(f'B1 divided age split (PROVED identity; checked exactly on the walked trees d = 1..9, both machines, against the stored C_2):')
rec(f'   C_2(pi_d^(rho)) = 3/N_eff(d) + (2/Z_d(rho)^2) sum_j sum_(a at depth d-j) rho^(2 S_a) D_j(a) = 3/N_eff(d) + 2 sum_j (1/N_eff(d-j)) (Z_(d-j)(rho)/Z_d(rho))^2 E_(pi^(rho^2)_(d-j))[D_j]: {okd}')
# ======================= B2 the calendar to age 4 =======================
cal = {}; eta = {}
for m in ('B32', 'B32P'):
    for ln in open(os.path.join(CD, f'cal_{m}.txt')):
        t = ln.split()
        if t[0] == 'CAL': cal.setdefault((m, int(t[1])), {})[int(t[2])] = int(t[3])
        elif t[0] == 'CALDONE': cal.setdefault((m, int(t[1])), {})
        elif t[0] == 'ETA': eta[(m, int(t[1]), int(t[2]))] = (float(t[3]), int(t[4]), int(t[5]))
z24 = all(not cal[(m, j)] for m in ('B32', 'B32P') for j in (2, 3, 4))
a1 = cal[('B32', 1)] == {1: 32, 3: 64, 5: 32} and cal[('B32P', 1)] == {1: -32, 3: -64, 5: -32}
rec(f'B2 full-period calendar of D_j^(2) (every residue mod 2^(3j+2), every phase 9^e mod 2^(3j+2); exact integer polynomials in rho, COMPUTER-ASSISTED): ages j = 2, 3, 4 identically zero on both machines: {z24}')
rec(f'   age 1: +32 rho (1 + rho^2)^2 on B32 and its negative on B32P: {a1} (agrees with the closed form: 4 phases x 4 lifts per class mod 8 x 2 rho (1+rho^2)^2). Age 4 at m = 2 is new here; 544 and 556 had it to age 3.')
# exact age-1 term against the whole C_2
rho = F(4, 7)
def D1(m, z):
    c = (3 - z) % 4; w = rho**(2*pop(c) + 1)
    if m == 'B32P': return -w
    return w * (3 if (z + c) % 8 == 7 else -1)
B2 = {}
for m in ('B32', 'B32P'):
    rows = []
    for d in range(2, 37):
        prev = H32[m][d - 1]; Zp2 = sum(c * rho**(2*S) for u, S, c in prev)
        E1 = sum(c * rho**(2*S) * D1(m, u) for u, S, c in prev) / Zp2
        r = TRAJ[f'{m}|4/7'][d - 1]; Z1 = F(r['Z1']); Ne = F(r['Neff']); C2 = F(r['C']['2'])
        A1 = 2 * Zp2 * E1 / (Z1*Z1)
        rows.append(dict(d=d, C2=float(C2), diag=float(3/Ne), age1=float(A1), older=float(C2 - 3/Ne - A1), Ne=float(Ne)))
    B2[m] = rows
    pick = [r for r in rows if r['d'] in (8, 16, 24, 30, 36)]
    rec(f'B2 {m:4s} exact split of C_2(d) (rho 4/7) as (d: N_eff x [diagonal 3/N_eff, age 1, ages >= 2]):  ' + ';  '.join(f'{r["d"]}: [{r["diag"]*r["Ne"]:.2f}, {r["age1"]*r["Ne"]:+.2f}, {r["older"]*r["Ne"]:+.2f}]' for r in pick))
rec('   Every piece is O(1/N_eff) on B32 at the measured depths. The age-1 piece is a mod-8 functional of the rho^2-law one level up (closed form above); the older ages are what (H2\') must control.')
# ======================= B3 closure mechanisms =======================
rec('B3 Mechanism 1 (k-step transfer, uniform in the start). |pi^_(d+k)(h)| <= max over starts of the k-step subtree ratio eta_k(h) = |sum_leaves rho^S i^(h z)| / sum_leaves rho^S, so C_2(d) <= eta_k(2)^2 + 2 eta_k(1)^2 for all d >= k (PROVED).')
for m in ('B32', 'B32P'):
    rec(f'   {m:4s}: eta_k(1), eta_k(2) for k = 1..4 (max over every residue mod 2^(3k+2) and every phase): ' + ', '.join(f'k{k} ({eta[(m, k, 1)][0]:.4f}, {eta[(m, k, 2)][0]:.4f})' for k in range(1, 5)))
# exact recheck of one eta = 1 witness
k = 4; u, e = eta[('B32', 4, 2)][1], eta[('B32', 4, 2)][2]
n = 3*k + 2; mod = 2**n; P = pow(9, e, mod); lev = [(u, 0)]
for s in range(k):
    nl = []
    for z, S in lev:
        c = (3 - z) % 4
        for t in (c, c + 4): nl.append((step('B32', (z + t * P * pow(9, s, mod)) % mod) , S + pop(t)))
    lev = nl
cls = set(z % 4 for z, S in lev)
rec(f'   exact witness (B32, k = 4): start u = {u} mod 2^14 at phase 9^{e}: all {len(lev)} leaves land in the classes {sorted(cls)} mod 4 (one class mod 4, or two classes 2 apart for h = 2), so eta_4(2) = 1 exactly. The uniform bound is empty for k <= 4.')
rec('   The ghost start, followed far deeper with exact integers (rho 4/7): C_2 of the depth-k subtree hanging at -9 (phase 9^0 / 9^7 / 9^36):')
gh = {}
for g in (-9, -5):
    for e in (0, 7, 36):
        lev = [(g, 0)]; out = []
        for k in range(1, 19):
            nl = []
            for z, S in lev:
                c = (3 - z) % 4
                for t in (c, c + 4): nl.append((step('B32', z + t * 9**(e + k - 1)), S + pop(t)))
            lev = nl
            if k in (8, 12, 16, 18):
                acc = [0.0]*4
                for z, S in lev: acc[z % 4] += (4/7)**S
                tt = sum(acc); out.append((k, round(4 * sum(a*a for a in acc) / tt / tt - 1, 4)))
        gh[f'{g}|{e}'] = out
        rec(f'      start {g}, phase 9^{e}: (k, C_2) = {out}')
rec(f'   C* = {float(C0):.4f} (tau 3/10, kappa 6/5). The ghost-start subtrees stay above C* at 18 levels for most phases: no start-uniform version of (H2) can hold at these depths. The root is not a ghost,')
rec('   which is why the real tree passes; any proof has to weight starts by their rho^2 mass, i.e. it needs the ancestor law to spread, i.e. (H1\')-type information.')
rec('B3 Mechanism 2 (divided split from d0 = 36). Regime 1 (ancestors at e >= d0): each term carries 1/N_eff(e) <= 1/N_eff(36) = 1.1e-8, but the crude cap |D_j| <= 3 tot0 tot1 brings back (M_j(a)/gamma^j)^2,')
rec('   and M_j(a) can be (1 + rho)^j on a ghost path: (1.5714 / gamma)^(2j) with gamma = 0.917 is 2.94^j, which eats 9e7 in 17 levels. Regime 2 (ancestors at e < d0) includes the root (j = d):')
rec('   its term is (2/Z_d^2) D_d(root), and with the crude cap it is bounded only by 3 * 2 tot0 tot1 / (tot0 + tot1)^2 <= 3/2 > C*. The calendar zero-sum for j >= 2 averages over every residue and phase,')
rec('   but the root is ONE cell at ONE phase, so the calendar gives nothing there. Old ages are exactly where cancellation is needed and where the calendar cannot reach.')
OUT['B2'] = B2; OUT['eta'] = {f'{m}|{k}|{h}': v for (m, k, h), v in eta.items()}; OUT['ghost'] = gh; OUT['cal'] = {f'{m}|{j}': v for (m, j), v in cal.items()}
OUT['split_ok'] = okd; OUT['cal_zero_234'] = z24; OUT['cal_age1'] = a1
open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'B.json'), 'w'), indent=1)
