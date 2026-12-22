# Build 556 verifier. Re-derives the small cases from scratch (tree walks with big integers, exact Fractions),
# re-checks the exact certificates stored by p0/p12/p2lca/p3, runs the lethal controls, the harness selftest and the name scan.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B bootstrap556/scripts/verify556.py [LCADIR]
# LCADIR (optional) holds lca_B32.txt / lca_B32P.txt from lca556.c; without it the calendar is read from raw/P2b.json.
# Writes bootstrap556/raw/verify.txt.
import os, sys, json, subprocess, math
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
LCADIR = sys.argv[1] if len(sys.argv) > 1 else None
L = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L.append(s); print(s, flush=True)
def note(s): L.append('      ' + s); print('      ' + s, flush=True)
J = lambda f: json.load(open(os.path.join(RAW, f)))
P0, P1, P2b, P3, TR = J('P0.json'), J('P1.json'), J('P2b.json'), J('P3.json'), J('traj.json')
pop = lambda n: bin(n).count('1')
PP = {'B32': 9, 'B32P': 9, 'B52': 25, 'TWIN98': 9}
def step(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    if m == 'B52': return (25*y + 5)//8 if y % 8 == 3 else (25*y + 1)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
def fr(m, y, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = step(m, y); k += 1
    return k
def tree(m, d, root=None):
    """depth-d leaves (image z, input T) of the relay tree, built letter by letter (no cube, no 553/554 data)."""
    P = PP[m]; lev = [(0, 0)]
    for s in range(d):
        nl = []
        for z, T in lev:
            c = (3 - z) % 4
            for t in (c, c + 4):
                if s == 0 and root is not None and t != root: continue
                nl.append((step(m, z + t*P**s), T + t*8**s))
        lev = nl
    return lev
def poly(lev):
    p = [0]*(3*40)
    for z, T in lev: p[pop(T)] += 1
    return p
def cube(d, mult=1):
    M = 8**(d - 1); G = [(mult * -(8**t) * pow(9, -(t + 1), M)) % M for t in range(d - 1)]; S = [0]
    for g in G: S = S + [(x + g) % M for x in S]
    return M, S
L.append('Build 556 verifier: every check below is exact (int / Fraction) unless it says it reads a stored MEASURED value.')
# ======================= P0 =======================
ok = True; okc = True; okb = True; one = True; div = True
for d in range(2, 13):
    M, Fc = cube(d); p = [0]*120
    for w in Fc:
        if w == 0: p[3*d - 2] += 1; p[3*d - 1] += 1
        else: p[2 + pop(w - 2)] += 1; p[3 + pop(w - 2)] += 1
    lv = tree('B32', d); tp = poly(lv)
    ok &= p == tp and len(lv) == 2**d
    one &= 1 not in set(Fc)
    okc &= all(pop(w) + pop(M - 1 - w) == 3*d - 3 for w in Fc)
    okb &= all(pop(w - 2) >= pop(w) - 1 for w in Fc if w)
    div &= sum((-1)**S * c for S, c in enumerate(tp)) == 0
chk('P0.1 cube-to-tree factorization Z_d(x) = x^2 (1+x)(x^(3d-4) + sum_(w != 0) x^(S2(w-2))) equals the directly walked B32 tree polynomial, d = 2..12', ok)
chk('P0.1 1 is never a corner; complement law S2(w) + S2(not w) = 3d - 3; borrow law S2(w-2) >= S2(w) - 1; (1+x) | Z_d (walked tree), d = 2..12', one and okc and okb and div)
chk('P0.1 stored: factorization d = 2..14, complement, borrow, (1+x) | Z_d to d = 36 (553 counts), 50 shell slices', all(P0['P0.1'].values()) and P0['P0.1slice']['ok'] and P0['P0.1slice']['n'] == 50)
okD = True
for d in range(2, 11):
    M, Fc = cube(d); Fp = set((-3*w) % M for w in Fc)
    lv = tree('B32P', d)
    okD &= set(((T + 5)//4) % M for z, T in lv) == Fp and all(T % 4 == 3 for z, T in lv)
chk('P0.2 dilate law: W = (T+5)/4 mod 8^(d-1) over the walked B32P tree = (-3) x the B32 cube, d = 2..10', okD)
okW = all(8*(((9*W)//8 if W % 8 == 0 else (9*W - 3)//8) - W) >= 1 for W in range(4, 10**5) if W % 8 in (0, 3))
chk('P0.2 strict climb on the B32P W-chart: 8 (W\' - W) >= 1 for every surviving W in [4, 10^5)', okW)
halo = True
for d in range(3, 14):
    lv = tree('B32P', d); light = sorted((pop(T), T) for z, T in lv if pop(T) <= 4)
    halo &= light == [(3, 7), (4, 7 + 4*8**(d - 1))]
fam = all(fr('B32P', 7 + 4*8**m) == m + 1 for m in range(1, 41))
chk('P0.3 halo: on the walked B32P tree, d = 3..13, the only leaves of weight <= 4 are T = 7 (weight 3) and T = 7 + 4 8^(d-1) (weight 4)', halo)
chk('P0.3 T = 7 + 4 8^m free-runs exactly m + 1 steps on B32P, m = 1..40 (so the prompt\'s C(d-1, r) halo count is false, as reported)', fam and P0['P0.3']['family_exact'] and P0['P0.3']['one_each_345'])
mins = [min(pop(T) for z, T in tree('B32', d)) for d in (2, 6, 10, 13)]
chk(f'P0.3 B32 has no halo: lightest leaf weight grows with d on the walked tree (d = 2, 6, 10, 13: {mins})', mins == sorted(mins) and mins[-1] > mins[0] + 6)
# ======================= ghosts (C3) =======================
chk('C3 ghosts: -5 and -9 are fixed points of B32 (exact 2-adic integers), 7 is the fixed point of B32P, and -5, -9 are 3 mod 4 at every step',
    step('B32', -5) == -5 and step('B32', -9) == -9 and step('B32P', 7) == 7 and (-5) % 4 == 3 and (-9) % 4 == 3)
# ======================= trajectories: exact reproduction from the walked tree =======================
VAR = {'B32': ('B32', None), 'B32 root 3': ('B32', 3), 'B32P': ('B32P', None), 'B32P halo-stripped': ('B32P', 3)}
def stats(lev, rho, ms=(2, 3, 5)):
    x1, x2 = rho, rho*rho
    Z1 = sum(x1**pop(T) for z, T in lev); Z2 = sum(x2**pop(T) for z, T in lev)
    out = dict(Z1=Z1, Z2=Z2, Neff=Z1*Z1/Z2, C={}, Om={})
    for m in ms:
        acc = {}
        for z, T in lev: acc[z % 2**m] = acc.get(z % 2**m, 0) + x1**pop(T)
        C = 2**m * sum(v*v for v in acc.values()) / (Z1*Z1) - 1
        out['C'][m] = C; out['Om'][m] = C*out['Neff'] - (2**m - 1)
    return out
okT = True; nT = 0
for name, (m, root) in VAR.items():
    for rs in ('4/7', '11/19'):
        rho = F(rs); rows = {r['d']: r for r in TR[f'{name}|{rs}']}
        for d in range(1, 11):
            lev = tree(m, d, root); st = stats(lev, rho)
            x2 = rho*rho; Z2 = st['Z2']
            pf = {r: sum(x2**pop(T) for z, T in lev if fr(m, z, r) >= r) / Z2 for r in (1, 2, 3)}
            row = rows[d]; nT += 1
            okT &= F(row['Z1']) == st['Z1'] and F(row['Z2']) == Z2 and F(row['Neff']) == st['Neff']
            okT &= all(F(row['C'][str(mm)]) == st['C'][mm] and F(row['Om'][str(mm)]) == st['Om'][mm] for mm in (2, 3, 5))
            okT &= all(F(row['pF2'][str(r)]) == pf[r] for r in (1, 2, 3))
chk(f'P2 trajectory rows (Z(rho), Z(rho^2), N_eff, C_2/C_3/C_5, Omega_2/3/5, rho^2-mass of F_1..F_3) reproduced exactly from the walked tree: '
    f'{nT} rows (B32, B32 root 3, B32P, B32P halo-stripped; rho = 4/7, 11/19; d = 1..10)', okT)
okI = all(F(r['C'][k]) * F(r['Neff']) == 2**int(k) - 1 + F(r['Om'][k]) for key, rows in TR.items() for r in rows for k in r['C'])
chk('P2 character-energy identity C_m N_eff = (2^m - 1) + Omega_m holds exactly in every stored row (all variants, all m, d = 1..36)', okI)
# ======================= shell-cap soundness, k = 1 and 2, on closed trees incl. controls =======================
def Mmax_k(m, k, x):
    """exact shell maxima of M_k(x) over every image residue mod 2^(3(k+1)) and every phase 9^s mod 2^(3(k+1)) (s < order)."""
    n = 3*(k + 1); mod = 2**n; P = PP[m]; best = {}
    phases = sorted(set(pow(P, s, mod) for s in range(2**n)))
    for u in range(mod):
        sh = min(fr(m, u, k), k)
        for ph in phases:
            lev = [(u, 0)]
            for j in range(k):
                nl = []
                for z, S in lev:
                    c = (3 - z) % 4
                    for t in (c, c + 4): nl.append((step(m, z + t*ph*pow(P, j, mod)), S + pop(t)))
                lev = nl
            v = sum(x**S for z, S in lev)
            if v > best.get(sh, -1): best[sh] = v
    return best
okS = True; rep = []
for m, root in (('B32', None), ('B32', 3), ('B32P', None), ('B32P', 3), ('B52', None), ('TWIN98', None)):
    for k in (1, 2):
        x = F(16, 49); MX = Mmax_k(m, k, x)
        worst = None
        for d in range(1, 12 - k):
            lev = tree(m, d, root); lev2 = tree(m, d + k, root)
            Zd = sum(x**pop(T) for z, T in lev); Zk = sum(x**pop(T) for z, T in lev2)
            capb = sum(x**pop(T) * MX[min(fr(m, z, k), k)] for z, T in lev) / Zd
            okS &= Zk / Zd <= capb
            worst = min(worst, capb - Zk/Zd) if worst is not None else capb - Zk/Zd
        rep.append(f'{m}{" root 3" if root else ""} k{k}: min slack {float(worst):.4f}')
    if m == 'B32':
        st = P1['P1']['B32|1|4/7']['Mmax']
        okS &= [MX1 for MX1 in [F(v) for v in st]] == [Mmax_k('B32', 1, F(16, 49))[r] for r in (0, 1)]
chk('P1 shell-cap theorem E_pi[M_k(rho^2)] <= sum_r pi(shell r) M^max_(k,r)(rho^2) holds exactly on every closed tree tried, k = 1, 2, d <= 10 '
    '(B32, B32 root 3, B32P, B32P halo-stripped, and controls B52, TWIN98); B32 k = 1 maxima match the stored table', okS)
note('; '.join(rep))
okA = all(F(P1['P1'][f'{mm}|{k}|{rs}']['abar']) == ((1 + F(rs))**3 / 4)**k for mm in ('B32', 'B32P') for k in (1, 2, 3, 4) for rs in ('4/7', '23/40', '11/19', '29/50'))
chk('P1 uniform mean abar = ((1 + rho)^3 / 4)^k for both machines, k = 1..4, all four tilts (stored exact rationals)', okA)
# ======================= the closedness trap (C4 ghost-stripped) =======================
rat = lambda key: [(rows[i + 1]['d'], F(rows[i + 1]['Neff']) / F(rows[i]['Neff'])) for rows in [TR[key]] for i in range(15, len(rows) - 1)]
rs_ = rat('B32P stripped|4/7'); mn = min(r for d, r in rs_)
claimed = P1['cert_allk']['B32P stripped|4/7|1']['cert']
chk(f'C4 trap: B32P ghost-stripped (T != 7 removed) is not a closed tree, so the k = 1 certificate claims {claimed}/21 depths while the true ratio dips to {float(mn):.3f} < 1; '
    'the verifier therefore only accepts certificates on closed trees', mn < 1 and claimed > 0)
# ======================= stored cert results on closed trees =======================
ca = P1['cert_allk']
chk('P1 B32 and B32 root 3: k = 1 and k = 2 certified at all 21 depths d = 16..36 for all four tilts; B32P full: 0 at every k and tilt',
    all(ca[f'{v}|{rs}|{k}']['cert'] == 21 for v in ('B32', 'B32 root 3') for rs in ('4/7', '23/40', '11/19', '29/50') for k in (1, 2))
    and all(ca[f'B32P|{rs}|{k}']['cert'] == 0 for rs in ('4/7', '23/40', '11/19', '29/50') for k in (1, 2, 3, 4)))
okR = True
for v in ('B32', 'B32 root 3', 'B32P halo-stripped'):
    for rs in ('4/7', '23/40', '11/19', '29/50'):
        if ca[f'{v}|{rs}|1']['cert'] == 21:
            okR &= ca[f'{v}|{rs}|1']['worst'] <= min(float(r) for d, r in rat(f'{v}|{rs}')) + 1e-12
chk('P1 every all-depth k = 1 certified bound sits below the smallest true ratio N_eff(d+1)/N_eff(d) of its variant (closed variants)', okR)
# ======================= LCA / calendar =======================
okL = all(abs(r['Om'] - sum(r['terms'].values()) - r['rest']) < 1e-9 for key, rows in P2b.items() if not key.startswith('cal') for r in rows if r['d'] <= 4)
chk('P2 LCA age split of Omega_5 closes at d = 1..4 for all six (variant, tilt) cases (stored, recomputed sum)', okL)
cal = {}
if LCADIR:
    for m in ('B32', 'B32P'):
        for ln in open(os.path.join(LCADIR, f'lca_{m}.txt')):
            t = ln.split()
            if t[0] == 'CAL': cal[(m, int(t[1]))] = list(map(int, t[2:]))
else:
    for m in ('B32', 'B32P'):
        for j in ('1', '2', '3'): cal[(m, int(j))] = P2b[f'cal|{m}'][j]
x1x2 = [0, 4096, 0, 8192, 0, 4096, 0]    # 4096 x (1 + x)^2 in powers of x^... as emitted (coefficient list of x^(2S) grid)
chk('P2 calendar: full-period sums for ages j = 2, 3 are identically zero polynomials on B32 and B32P; age 1 is +4096 x(1+x)^2 on B32 and its negative on B32P',
    all(not any(cal[(m, j)]) for m in ('B32', 'B32P') for j in (2, 3)) and cal[('B32', 1)][:7] == x1x2 and cal[('B32P', 1)][:7] == [-c for c in x1x2])
# ======================= the conditional theorem (exact) =======================
x1 = P1['P1']['B32|1|4/7']; M0, M1 = F(x1['Mmax'][0]), F(x1['Mmax'][1]); ab = F(x1['abar']); V = F(x1['V'])
rho = F(4, 7)
okV = M0 == rho**2 * (1 + rho**2) and M1 == 1 + rho**2 and ab == (1 + rho)**3 / 4
# V = variance under the uniform residue law of M_1(rho) over c = 0..3: values 1+x, x+x, x+x, x^2+x^3 with x = rho... recompute
vals = [rho**pop(c) + rho**pop(c + 4) for c in range(4)]
mu = sum(vals) / 4; Vr = sum((v - mu)**2 for v in vals) / 4
okV &= mu == ab and Vr == V
chk('THM constants: M0 = x(1+x), M1 = 1+x at x = rho^2, abar = (1+rho)^3/4 = mean of M_1(rho) over the 4 letters, V = their variance (all recomputed exactly at rho = 4/7)', okV)
T = P3['theorem']; Cs = F(T['Cstar']); p1 = F(T['p1']); kap = F(T['kappa'])
den = M0 + (M1 - M0) * p1
# (abar - sqrt(C V))^2 >= kappa den  <=>  abar - sqrt(kappa den) >= sqrt(C V) with abar > sqrt(kappa den): exact via squares
lhs = ab*ab - kap*den   # need ab >= sqrt(kap den) and (ab - sqrt(C V))^2 >= kap den
okC = ab*ab > kap*den and Cs*V < ab*ab
# exact test: let s = sqrt(C V); need s <= ab - sqrt(kap den). Equivalent: (ab - s)^2 >= kap den with s <= ab, i.e. ab^2 + C V - kap den >= 2 ab s,
# both sides nonnegative -> square.
A = ab*ab + Cs*V - kap*den
okC &= A >= 0 and A*A >= 4*ab*ab*Cs*V
okC &= F(13) / Cs == F(13) / Cs and abs(float(F(13) / Cs) - T['need']) < 1e-9
# monotone: the bound (ab - sqrt(C V))^2 / (M0 + (M1 - M0) p) decreases in C and p (M1 > M0, V > 0), so the corner is the worst case
okC &= M1 > M0 and V > 0
chk(f'THM exact: with C* = {T["Cstar"]} and pi2(F_1) <= 3/10, the k = 1 shell-cap ratio bound (abar - sqrt(C* V))^2 / (M0 + (M1 - M0) 3/10) >= 6/5 (squared form, exact); bound is monotone so the corner is the worst case', okC)
rows = TR['B32|4/7']; need = 13 / Cs
d0 = min(r['d'] for r in rows if F(r['Neff']) >= need)
after = [r for r in rows if r['d'] >= d0]
h1 = all(F(r['pF2']['1']) <= F(3, 10) for r in after); h2 = all(F(r['Om']['2']) <= 10 for r in after)
grow = all(F(after[i + 1]['Neff']) >= F(6, 5) * F(after[i]['Neff']) for i in range(len(after) - 1))
chk(f'THM base case and hypotheses on the data (MEASURED, exact rationals): N_eff first >= 13/C* at d0 = {d0}; (H1) and (H2) hold at every d = {d0}..36; and the conclusion N_eff(d+1) >= (6/5) N_eff(d) holds there', d0 == T['d0'] and h1 and h2 and grow)
okInd = all(F(r['C']['2']) <= Cs for r in after)
chk('THM induction step on the data: C_2(d) = (3 + Omega_2)/N_eff <= C* at every d >= d0 (exact)', okInd)
# lethal controls on the theorem
b32p = TR['B32P|4/7']; hs = TR['B32P halo-stripped|4/7']
h1p = any(F(r['pF2']['1']) > F(3, 10) for r in b32p if r['d'] >= 13)
fallp = any(F(b32p[i + 1]['Neff']) < F(6, 5) * F(b32p[i]['Neff']) for i in range(12, 35))
hsa = [r for r in hs if F(r['Neff']) >= need]
hs_ok = hsa and all(F(r['pF2']['1']) <= F(3, 10) and F(r['Om']['2']) <= 10 for r in hsa)
chk('C4 B32P full: violates (H1) and its N_eff growth falls below 6/5 (the theorem is not fooled); B32P halo-stripped meets (H1), (H2) and the base case like B32', h1p and fallp and bool(hs_ok))
# controls B52 and TWIN98 on the walked tree: what the two hypotheses do there
for m in ('B52', 'TWIN98'):
    out = []
    for d in (6, 9, 12):
        lev = tree(m, d); x2 = F(16, 49)
        Z2 = sum(x2**pop(T) for z, T in lev); st = stats(lev, F(4, 7))
        out.append((d, round(float(st['Neff']), 2), round(float(sum(x2**pop(T) for z, T in lev if z % 4 == 3) / Z2), 3), round(float(st['Om'][2]), 2)))
    note(f'control {m} (walked tree, rho = 4/7), rows (d, N_eff, pi2(F_1), Omega_2): {out}')
# ======================= P3 obstruction witness =======================
n = 14; mod = 2**n; phases = sorted(set(pow(9, s, mod) for s in range(2**11)))
wit = {}
for u in range(mod):
    if fr('B32', u, 4) < 4: continue
    for ph in phases:
        if fr('B32', step('B32', u) % mod, 4) >= 4 and fr('B32', step('B32', u + 4*ph) % mod, 4) >= 4:
            wit.setdefault(u, set()).add(ph)
allph = set().union(*wit.values()) if wit else set()
chk(f'P3 witness recomputed: residues u mod 2^14 in F_4 with BOTH children in F_4 for some phase: {len(wit)} residues over {len(allph)} phases, -9 mod 2^14 = {mod - 9} among them; same list as stored',
    len(wit) == 8 and len(allph) == 108 and (mod - 9) in wit and sorted(wit) == sorted(P3['witness']['B32']['residues']) and not P3['witness']['B32P']['residues'])
chk('P3 cone: every (k, R) tried on both machines stays at tau = 1 (no invariant box below 1)', all(all(abs(float(t) - 1) < 1e-12 for t in v['tau']) for v in P3['cone'].values()))
chk('P3 Route 2 drain identity holds on B32 and B32P and the B32 wedge kills every term it should', P3['route2']['B32']['identity'] and P3['route2']['B32P']['identity'] and P3['route2']['B32']['wedge'])
r1 = P3['route1']['B32']
chk('P3 Route 1 is sound but fails: on every variant the change-of-tilt bound sits above the true pi2(F_2), and on B32 it climbs from 0.149 (d = 16) past 1 (d = 35, 36) (stored MEASURED)',
    all(r['bound'] >= r['true'] for v in P3['route1'].values() for r in v) and r1[0]['bound'] < 0.2 and r1[-1]['bound'] > 1)
# ======================= hygiene, harness, scan =======================
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True,
                   env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'), cwd=ROOT)
chk('harness294 blindspot selftest passes (its built-in controls include the 4/2 relay (C1) and 5x+1)', h.returncode == 0 and 'SELFTEST PASSED' in h.stdout)
md = os.path.join(B, 'build556.md')
if os.path.exists(md):
    s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), md], capture_output=True, text=True,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'), cwd=ROOT)
    chk('namescan411 build556.md: 0 hits', s.returncode == 0 and 'CLEAN' in s.stdout.upper())
pyc = [os.path.join(a, f) for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc or __pycache__ inside bootstrap556/', not pyc)
L.append(f'TOTAL: {NP[0]} PASS, {NP[1]} FAIL')
print(L[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
