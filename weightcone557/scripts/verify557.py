# Build 557 verifier: independent re-derivations (walked trees, cube built here, exact Fractions), stored-result checks, lethal controls, harness and name scan.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B weightcone557/scripts/verify557.py [QDIR]
# QDIR (optional): qhist557 outputs; defaults to raw/ (copies of the C outputs). Writes raw/verify.txt.
import os, sys, json, gzip, subprocess
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
QD = sys.argv[1] if len(sys.argv) > 1 else RAW
L = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L.append(s); print(s, flush=True)
def note(s): L.append('      ' + s); print('      ' + s, flush=True)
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
def lifts(m, d):
    Md = 8**d; mult = 1 if m == 'B32' else -3
    g = [(mult * -(8**t) * pow(9, -(t + 1), Md)) % Md for t in range(d - 1)]; S = [0]
    for x in g: S = S + [(v + x) % Md for v in S]
    return S
LO = {'B32': {0, 1}, 'B32P': {0, 5}}; HI = {'B32': {1, 2}, 'B32P': {1, 6}}
TR = json.load(open(os.path.join(ROOT, 'bootstrap556', 'raw', 'traj.json')))
A = json.load(open(os.path.join(RAW, 'A.json'))); Bj = json.load(open(os.path.join(RAW, 'B.json')))
L.append('Build 557 verifier (exact int / Fraction unless marked MEASURED).')
# 1. F_1 law leaf by leaf
ok = True
for m in ('B32', 'B32P'):
    for d in range(2, 11):
        M = 8**(d - 1); lq = {v % M: v // M for v in lifts(m, d)}
        for z, T in tree(m, d):
            w = ((T + 5)//4) % M; q = lq[w]; hi = T >= 2**(3*d - 1)
            ok &= ((w != 0) and (q in (HI[m] if hi else LO[m]))) == (z % 4 == 3)
chk('A1 carry-digit F_1 law: a leaf is in F_1 iff its corner is nonzero and its top lift digit q is in {0,1} (low leaf) / {1,2} (high leaf) on B32, {0,5} / {1,6} on B32P; every leaf, d = 2..10, walked tree', ok)
# 2. the formula against the stored masses from a cube built here
ok = True
for m in ('B32', 'B32P'):
    for d in range(2, 15):
        M = 8**(d - 1); cs = lifts(m, d)
        for rs in ('4/7', '11/19'):
            x = F(rs)**2; num = F(0); den = F(0)
            for v in cs:
                w, q = v % M, v // M
                if w == 0: den += x**(3*d - 4); continue
                wt = x**pop(w - 2); den += wt; num += wt * ((1 if q in LO[m] else 0) + (x if q in HI[m] else 0)) / (1 + x)
            ok &= num / den == F(TR[f'{m}|{rs}'][d - 1]['pF2']['1'])
chk('A2 pi_d^(rho^2)(F_1) = sum psi(q) x^S2(w-2) / (x^(3d-4) + sum x^S2(w-2)) equals the stored exact value, d = 2..14, rho = 4/7 and 11/19, both machines (cube built in this file)', ok)
if QD:
    ok = True; n = 0
    for m in ('B32', 'B32P'):
        H = {}; Z0 = {}
        for ln in open(os.path.join(QD, f'{m}_q.txt')):
            a = ln.split()
            if a[1] == 'Z0': Z0[int(a[0])] = int(a[2]); continue
            d, q, S, c = map(int, a); H.setdefault(d, []).append((q, S, c))
        for d in range(2, 29):
            ok &= sum(c for q, S, c in H[d]) + Z0[d] == 2**(d - 1)
            for rs in ('4/7', '23/40', '11/19', '29/50'):
                x = F(rs)**2
                num = sum(c * x**S * ((1 if q in LO[m] else 0) + (x if q in HI[m] else 0)) for q, S, c in H[d]) / (1 + x)
                den = x**(3*d - 4) * Z0[d] + sum(c * x**S for q, S, c in H[d]); n += 1
                ok &= num / den == F(TR[f'{m}|{rs}'][d - 1]['pF2']['1'])
    chk(f'A2 C-histogram audit: 2^(d-1) corners at every d = 2..28 and the formula equals the stored value in all {n} (machine, d, tilt) cases', ok)
else:
    note('A2 C-histogram audit skipped (no QDIR given); the stored A.json records it: ' + str(A['A2']))
ok = all(sum(((1 if q in LO[m] else 0) + (x if q in HI[m] else 0)) / (1 + x) for q in range(8)) / 8 == F(1, 4) for m in ('B32', 'B32P') for x in (F(16, 49), F(1, 3), F(7, 2), F(121, 361)))
chk('A2 uniform digit average of psi is exactly 1/4 for every x tried, both machines', ok)
# 3. complement and flips
ok = all(v == 0 for v in A['A3']['Qsum'].values())
for d in range(2, 12):
    M = 8**(d - 1); cs = lifts('B32', d); full = 2**(d - 1) - 1
    ok &= all((cs[e] // M + cs[full ^ e] // M) % 8 == 0 for e in range(2**(d - 1)))
chk('A3 complement pairing: q(e) + q(not e) = 0 mod 8 for every mask (d = 2..11 here; stored Q_sum = 0 for d = 2..40)', ok)
ok = all(A['A3']['a'][str(d)] == (d - 2) % 8 for d in range(2, 20))
chk('A3 top-switch flip shift a(d) = (d - 2) mod 8, d = 2..19 (it cycles through every digit)', ok)
# 4. B32P ghost corner
ok = True
for d in range(2, 15):
    M = 8**(d - 1); qs = [v // M for v in lifts('B32P', d) if v % M == 3]; ok &= qs == [5]
lv = tree('B32P', 9); ok &= any(T == 7 and z % 4 == 3 for z, T in lv)
chk('A4 B32P: the ghost T = 7 is the low lift of corner w = 3, whose top digit is 5 (so it is in F_1) at every d = 2..14, and the walked tree confirms T = 7 is an F_1 leaf', ok)
# 5. coset witness
w_ = Bj['B1']['witness']; d, r, low = w_['d'], w_['r'], w_['low']; Md = 8**d; M = 8**(d - 1)
g = [(-(8**t) * pow(9, -(t + 1), Md)) % Md for t in range(d - 1)]; s = d - 1 - r; x = F(16, 49)
Lsum = sum(g[t] for t in range(s) if low >> t & 1) % Md; num = F(0); den = F(0)
for j in range(2**r):
    v = (Lsum + sum(g[s + k] for k in range(r) if j >> k & 1)) % Md; ww, q = v % M, v // M
    wt = x**pop(ww - 2); num += wt * ((1 if q in LO['B32'] else 0) + (x if q in HI['B32'] else 0)) / (1 + x); den += wt
chk(f'B1 coset witness re-derived: B32, d = 24, r = 6, low mask {low}: ratio {float(num/den):.6f} > 0.5686, so no pointwise coset cap below tau_1*(0)', num / den > F(5686, 10000))
# 6. the pairing reduction, exact, on every stored row
def h32(m):
    h = {}
    for ln in gzip.open(os.path.join(ROOT, 'octalwedge554', 'raw', f'hist_mod32_{m}.txt.gz'), 'rt'):
        d, u, S, c = map(int, ln.split()); h.setdefault(d, []).append((u, S, c))
    return h
ok = True; c2 = {}
for m in ('B32', 'B32P'):
    h = h32(m)
    for d in range(1, 37):
        mass = [F(0)]*4
        for u, S, c in h[d]: mass[u % 4] += c * x**S
        Z = sum(mass); p = [v / Z for v in mass]; C2 = 4 * sum(v*v for v in p) - 1; c2[(m, d)] = C2
        ok &= (p[3] - F(1, 4))**2 <= F(3, 16) * C2 and p[3] == F(TR[f'{m}|4/7'][d - 1]['pF2']['1'])
chk('B2 pairing reduction |pi(F_1) - 1/4| <= sqrt(3 C_2 / 16) holds exactly at every d = 1..36 on both machines (rho^2-law at rho = 4/7), and the mod-4 masses match the stored F_1 values', ok)
okH = all(c2[('B32', d)] <= F(1, 75) for d in range(16, 37)) and c2[('B32', 15)] > F(1, 75)
okR = all(c2[('B32P', d)] > F(541, 1000) for d in range(13, 37))
chk('B2 (H1\') C_2(pi^(rho^2)) <= 1/75 holds on B32 at every d = 16..36 (MEASURED, exact) and fails at d = 15; on B32P it exceeds even 0.541 at every d = 13..36 (rejected)', okH and okR)
# 7. ladder
y = x; vals = [y**pop(c) + y**pop(c + 4) for c in range(4)]; aby = sum(vals) / 4; M0 = y*y*(1 + y*y); M1 = 1 + y*y
thr = (aby*aby - M0) / (M1 - M0)
chk(f'B2 tilt ladder: the k = 1 rung at tilt rho^2 needs pi^(rho^4)(F_1) < {float(thr):.4f}, which is below 1/4 (exact)', thr < F(1, 4) and F(Bj['B2']['ladder']['threshold']) == thr)
# 8. weight-charged cone witness
n, R = 14, 4; mod = 2**n; phases = sorted(set(pow(9, e, mod) for e in range(2**(n - 3))))
wit = set(u for u in range(3, mod, 4) if fr('B32', u, R) >= R and fr('B32', step('B32', u) % mod, R) >= R and any(fr('B32', step('B32', u + 4*P) % mod, R) >= R for P in phases))
chk(f'B2 ghost drain is free (step(-9) = -9 through the letter 0) and the stall set at 14 bits, cap 4, has {len(wit)} residues including -9 = {mod - 9}', step('B32', -9) == -9 and len(wit) == 8 and (mod - 9) in wit and Bj['B2']['witness_17_5']['ghost'])
# 9. controls on walked trees
for m, root in (('TWIN98', None), ('B52', None), ('B32P', 3)):
    rows = []
    for d in (8, 10, 12):
        lv = tree(m, d, root); mass = [F(0)]*4
        for z, T in lv: mass[z % 4] += x**pop(T)
        Z = sum(mass); p = [v / Z for v in mass]; C2 = 4 * sum(v*v for v in p) - 1
        rows.append((d, round(float(p[3]), 4), round(float(C2), 4)))
    note(f'control {m}{" root 3 (B32P halo-stripped)" if root else ""}: (d, pi^(rho^2)(F_1), C_2(pi^(rho^2))) = {rows}')
    if m == 'TWIN98': okT = all(r_[2] > 0.541 for r_ in rows)
    if m == 'B32P': okS = all(abs(F(TR['B32P halo-stripped|4/7'][d - 1]['pF2']['1']) - F(rows[i][1]).limit_denominator(10**6)) < F(1, 10**4) for i, d in enumerate((8, 10, 12)))
chk('C2 TWIN98 control: C_2 of the rho^2-law stays above 0.541 (pi(F_1) about 0.7), so the (H1\') route refuses it; the B32P halo-stripped walked tree reproduces the stored F_1 masses', okT and okS)
lv = tree('B32P', 8); stripped = [(z, T) for z, T in lv if T != 7]
chk('C4 trap: the B32P ghost-stripped leaf set has 2^d - 1 leaves (odd), so it is not a union of corner pairs and the carry-digit law (and the cube) does not apply to it', len(stripped) == 2**8 - 1)
chk('C3 ghosts: -5 and -9 fixed by B32 through the letter 0, 7 fixed by B32P', step('B32', -5) == -5 and step('B32', -9) == -9 and step('B32P', 7) == 7 and (3 - (-9)) % 4 == 0 and (3 - (-5)) % 4 == 0)
# 10. harness, scan, hygiene
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('harness294 blindspot selftest passes (its controls include the 4/2 relay (C1) and 5x+1)', h.returncode == 0 and 'SELFTEST PASSED' in h.stdout)
for f in ('build557.md', 'raw/A.txt', 'raw/B.txt'):
    p = os.path.join(B, f)
    if os.path.exists(p):
        s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {f}: 0 hits', 'CLEAN' in s.stdout.upper())
pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc or __pycache__ inside weightcone557/', not pyc)
L.append(f'TOTAL: {NP[0]} PASS, {NP[1]} FAIL'); print(L[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
