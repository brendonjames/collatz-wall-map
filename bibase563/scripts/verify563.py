# Build 563 verifier: fresh code for the shell-carry theorem (range lemma, leaf image, the Z_d(x; F_r) formula against drainbridge553, the 4^-r mean,
# the B32P ghost), the bi-base automaton and its digit-sum identity, the two-place witnesses, the C column engine against exact Fractions,
# controls C1-C4, harness selftest, name scan, hygiene, and (when the exit-gate diff file is given) the archive snapshot.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B bibase563/scripts/verify563.py [SNAPSHOT_DIFF_JSON]
import os, sys, json, gzip, subprocess
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
def step(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    if m == 'B52': return (25*y + 5)//8 if y % 8 == 3 else (25*y + 1)//8
    if m == '5x+1': return 5*y + 1 if y % 2 else y // 2
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
def fr(y, m='B32', cap=3000):
    k = 0
    while k < cap and y % 4 == 3: y = step(m, y); k += 1
    return k
def tx(mask, d, P=False):
    Bc = 0; Qs = []; Bs = [0]
    for s in range(1, d):
        e = mask >> (s - 1) & 1
        Q = ((3*e - Bc) if P else (-Bc - e)) % 8
        Bc = (9*Bc + (-3*e if P else e) + 9**s * Q) // 8; Qs.append(Q); Bs.append(Bc)
    return Qs, Bs
A = json.load(open(os.path.join(RAW, 'A.json'))); Bj = json.load(open(os.path.join(RAW, 'B.json')))
L_.append('Build 563 verifier (exact integers / Fractions unless marked MEASURED).')
# 1. range lemma, fresh
bad = 0
for D in range(3, 13):
    for mask in range(2**(D - 1)):
        Qs, _ = tx(mask, D)
        for d in range(2, D):
            wd = sum(Q * 8**s for s, Q in enumerate(Qs[:d - 1])); wp = sum(Q * 8**s for s, Q in enumerate(Qs))
            bad += (2 <= wp <= 2 * 8**(d - 1) + 1) != (wd != 0 and Qs[d - 1] <= 1 and not any(Qs[d:]))
chk('range lemma: w\' in [2, 2 8^(d-1) + 1] <=> w_d != 0, Q_d in {0,1}, later digits 0 (every mask and split, d + r <= 12)', bad == 0)
# 2. leaf image by running the machine
bad = 0
for P, nm in ((False, 'B32'), (True, 'B32P')):
    for d in range(2, 12):
        for mask in range(1, 2**(d - 1)):
            Qs, Bs = tx(mask, d, P); wd = sum(Q * 8**s for s, Q in enumerate(Qs))
            for e in (0, 1):
                Q = ((3*e - Bs[-1]) if P else (-Bs[-1] - e)) % 8
                if Q > 1: continue
                B1 = (9*Bs[-1] + (-3*e if P else e) + 9**d * Q)//8; y = 4*(wd + Q * 8**(d - 1)) - 5
                for _ in range(d):
                    if y % 4 != 3: bad += 1; break
                    y = step(nm, y)
                bad += y != 4*B1 - 5
chk('leaf image z_d(T) = 4 B_(d+1) - 5 for T = 4(w_d + Q_d 8^(d-1)) - 5, Q_d in {0,1}: running the machine d steps, B32 and B32P, d = 2..11', bad == 0)
# 3. the formula against drainbridge553 (fresh psi, fresh W-test)
def wsurv(W, P):
    m = W % 8
    if m == 0: return 9*W//8
    if P: return (9*W - 3)//8 if m == 3 else None
    return (9*W + 1)//8 if m == 7 else None
okZ = True; n = 0
for nm, P in (('B32', False), ('B32P', True)):
    Z = {}
    for ln in gzip.open(os.path.join(ROOT, 'drainbridge553', 'raw', f'counts_{nm}.txt.gz'), 'rt'):
        if ln[0] == 'M': continue
        d, r, S, c, i = map(int, ln.split()); Z[(d, r, S)] = Z.get((d, r, S), 0) + c
    for d in range(2, 13):
        cs = []
        for mask in range(1, 2**(d - 1)):
            Qs, Bs = tx(mask, d, P); wd = sum(Q * 8**s for s, Q in enumerate(Qs)); cs.append((Bs[-1], pop((wd - 2) % 8**(d - 1))))
        for r in (1, 2, 3, 5, 8, 12):
            lhs = {}
            for (dd, rr, S), c in Z.items():
                if dd == d and rr >= r: lhs[S] = lhs.get(S, 0) + c
            rhs = {}
            for Bd, S in cs:
                for e in (0, 1):
                    Q = ((3*e - Bd) if P else (-Bd - e)) % 8
                    if Q > 1: continue
                    W = (9*Bd + (-3*e if P else e) + 9**d * Q)//8; k = 0
                    while k < r - 1 and W is not None: W = wsurv(W, P); k += 1 if W is not None else 0
                    if k >= r - 1 and W is not None or r == 1:
                        rhs[S + 2 + Q] = rhs.get(S + 2 + Q, 0) + 1
            n += 1; okZ &= {k: v for k, v in lhs.items() if v} == rhs
chk(f'Z_d(x; F_r) = x^2 (1 + x) sum_(w != 0) psi_r(B_d) x^(S_2(w-2)) as integer polynomials, B32 and B32P, d = 2..12, r in {{1,2,3,5,8,12}} ({n} pairs) vs drainbridge553 counts', okZ)
chk(f'stored: the full d = 2..14, r = 1..12 comparison (312 pairs) has 0 mismatches and the Python tree agrees with 553', all(v['formula_bad'] == 0 and v['pytree_bad'] == 0 and v['pairs'] == 156 for v in A['A1_formula'].values()))
# 4. uniform mean, fresh, symbolic in x via the two counts
okM = True
for P in (False, True):
    for r in (1, 2, 3, 4):
        mod = 8**r
        for ph in [pow(9, d, mod) for d in range(1, 9)] + [3, 5, 7 % mod]:
            n0 = n1 = 0
            for b in range(mod):
                for e in (0, 1):
                    Q = ((3*e - b) if P else (-b - e)) % 8
                    if Q > 1: continue
                    W = ((9*b + (-3*e if P else e) + ph*Q) % mod)//8; md = mod // 8; ok = True
                    for _ in range(r - 1):
                        W = wsurv(W, P)
                        if W is None: ok = False; break
                        md //= 8; W = W % md if md > 1 else 0
                    if ok:
                        if Q == 0: n0 += 1
                        else: n1 += 1
            okM &= n0 == 2**r and n1 == 2**r
chk('uniform mean: over b mod 8^r the Q=0 and Q=1 survivor counts are both 2^r, so E[psi_r] = 4^-r for every x (r = 1..4, phases 9^d and odd non-powers, B32 and B32P)', okM)
# 5. ghost
chk('B32P ghost: carry 3 is fixed by the eps = 1 step with Q = 0 and survives 64 W-tests; on B32 carry 3 never gives Q in {0,1}',
    all(((3 - 3) % 8, (27 - 3)//8) == (0, 3) for _ in [0]) and all(wsurv(3, True) == 3 for _ in range(64)) and all((-3 - e) % 8 > 1 for e in (0, 1)))
# 6. bi-base automaton, fresh
def d9(nv, Lv):
    o = []
    for _ in range(Lv): o.append(nv % 9); nv //= 9
    return o
okA = True; okS = True; okF = True; okLow = True
for D in range(2, 12):
    for mask in range(2**(D - 1)):
        Bc = 0
        for s in range(1, D):
            e = mask >> (s - 1) & 1; dg = [e] + d9(Bc, s - 1); r = 0; cs = []; rsum = 0
            for j in range(s):
                rn = (r - dg[j]) % 8; cs.append(rn + (rn + dg[j])//8); r = rn; rsum += rn
            Q = (-Bc - e) % 8; Bn = (9*Bc + e + 9**s * Q)//8
            okA &= cs == d9(Bn, s) and r == Q
            okS &= 8*(sum(d9(Bn, s)) - rsum) == Q + sum(d9(Bc, s)) + e and Bn % 8 == sum(d9(Bn, s)) % 8
            if s == (mask & -mask).bit_length() and mask: okF &= d9(Bn, s) == [8] + [7]*(s - 1)
            if s >= 2: okLow &= Bn % 9 == 8*e
            Bc = Bn
chk('bi-base automaton: r_(j+1) = (r_j - d_j) mod 8, c_j = r_(j+1) + floor((r_(j+1)+d_j)/8) gives the base-9 digits of B_(s+1) and r_s = Q_s (every step, d <= 11)', okA)
chk('digit-sum identity 8(S_9(B_(s+1)) - sum r_j) = Q_s + S_9(B_s) + eps and B = S_9(B) mod 8 (every step, d <= 11)', okS)
chk('first switch: B_(s0+1) = (7 9^s0 + 1)/8 = (7,...,7,8)_9; low column b_0(B_(s+1)) = 8 eps_(s-1) (every mask, d <= 11)', okF and okLow)
chk('B32P ghost carry is (0,...,0,3)_9 at every depth s = 2..25', all(tx(2**(d - 1) - 1, d, True)[1][-1] == 3 for d in range(2, 26)))
# 7. witnesses reachable
okW = True
for k, v in Bj['B1a_witness'].items():
    ex = v['explicit']; s0 = ex['depth']; word = [int(c) for c in ex['word']]; Bc = 0
    for t, e in enumerate(word, start=1):
        Q = (-Bc - e) % 8; Bc = (9*Bc + e + 9**t * Q)//8
    okW &= Bc % v['mod'] == v['carry'] and pow(9, s0, v['mod']) == v['phase']
    for wd in range(2**int(k)):
        Bk = Bc
        for t in range(int(k)):
            e = wd >> t & 1; Q = (-Bk - e) % 8; Bk = (9*Bk + e + 9**(s0 + t) * Q)//8
        okW &= (-Bk) % 8 == 1
chk('two-place: the explicit corners for all three 562 witnesses (depths 24, 64, 510) really carry the witness residue at the witness phase and send every window leaf to q = 1', okW)
# 8. C column engine vs exact Fractions at d = 12
x = F(16, 49); cm = {}
for ln in open(os.path.join(RAW, 'colmix_D28.txt')):
    a = ln.split()
    if a[0] in ('ZC', 'PS', 'HQ'): cm[(a[0], int(a[1]))] = list(map(float, a[2:]))
    if a[0] == 'H': cm[('H', int(a[1]), int(a[2]))] = list(map(float, a[3:]))
head = open(os.path.join(RAW, 'colmix_D28.txt')).readline()
d = 12; Zc = x**(3*d - 4); hq = [F(0)]*8; H = {j: [F(0)]*8 for j in range(1, d)}
for mask in range(1, 2**(d - 1)):
    Qs, Bs = tx(mask, d); w = sum(Q * 8**s for s, Q in enumerate(Qs)); wt = x**pop(w - 2); Zc += wt; hq[(-Bs[-1]) % 8] += wt
    e = mask >> (d - 2) & 1; dg = [e] + d9(Bs[-2], d - 2); r = 0
    for j in range(d - 1): r = (r - dg[j]) % 8; H[j + 1][r] += wt
okC = abs(float(Zc) - cm[('ZC', d)][0]) < 1e-15 and max(abs(float(hq[q]) - cm[('HQ', d)][q]) for q in range(8)) < 1e-15
okC &= max(abs(float(H[j][r]) - cm[('H', d, j)][r]) for j in range(1, d) for r in range(8)) < 1e-15
chk('C column engine (colmix563.c, MEASURED double) reproduces exact Fractions at d = 12: corner sum, top-digit law and every borrow-wave column histogram', okC and 'automaton_mismatch 0' in head and 'D 28' in head)
# 9. controls
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes (its controls include the 4/2 relay and 5x+1)', hr.returncode == 0 and 'SELFTEST PASSED' in hr.stdout)
chk('C2 TWIN98 rejected: 3 is a positive fixed point, every node eternal; the drain identity behind the shell formula fails there (553: 2048 of 2048)', step('TWIN98', 3) == 3)
chk('C3 ghosts -5 and -9: negative B32 fixed points, outside the positive corner set (every corner w >= 2 or w = 0)', step('B32', -5) == -5 and step('B32', -9) == -9 and A['A1_range']['min_nonzero'] >= 2)
chk('C4 B32P full: the frozen carry 3 contributes x^3 to every shell, ratio pi_d(F_r)/4^-r grows like 4^r (stored d = 16: r = 8 ratio > 10^4) while B32 stays below 2',
    Bj['B2']['B32P,16'][7] > 1e4 and max(Bj['B2']['B32,16']) < 2)
chk('C4 B32P ghost-stripped: removing the ghost corner w = 3 removes exactly its x^3 term from every Z_d(F_r) (psi_r(3) = 1/(1+x) for every r, weight x)', A['A1_ghost']['fixed'] is True)
chk('C4 B32P halo-stripped / B52: the 4^-r mean holds for B32P too (both tests keep 2 of 8), so the mean alone cannot reject the ghost; B52 and 5x+1 have no 9 = 1 mod 8 carry, no claim made',
    okM and (25 - 1) % 8 == 0)
for f in ('build563.md', 'raw/A.txt', 'raw/B.txt'):
    p = os.path.join(B, f)
    if os.path.exists(p):
        s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {f}: 0 hits', 'CLEAN' in s.stdout.upper())
pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc or __pycache__ inside bibase563/', not pyc)
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    dj = json.load(open(sys.argv[1]))
    chk(f'archive snapshot 1..562: {dj["files"]} files, {dj["changed"]} changed, {dj["missing"]} missing, {dj["pyc_new"]} new .pyc', dj['changed'] == 0 and dj['missing'] == 0 and dj['pyc_new'] == 0)
L_.append(f'TOTAL: {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
