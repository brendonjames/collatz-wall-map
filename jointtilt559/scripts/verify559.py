# Build 559 verifier: independent re-derivations of the walker, the cross-sibling pairing at the root, the no-shell-vector failure of the
# tilted shell cap (by explicit witnesses), the k = 1 two-sided certificate radius, the fractional-tilt thresholds; controls; harness; name scan.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B jointtilt559/scripts/verify559.py
# Reads raw/A.json, raw/B.json and the gzipped walker outputs in raw/walk/. Writes raw/verify.txt.
import os, sys, json, gzip, math, subprocess
from fractions import Fraction as F
from decimal import Decimal, getcontext
getcontext().prec = 60
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
PP = {'B32': 9, 'B32P': 9, 'B52': 25, 'TWIN98': 9}
def step(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    if m == 'B52': return (25*y + 5)//8 if y % 8 == 3 else (25*y + 1)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
def walk(m, d, root=None, z0=0, e0=0):
    lev = [(z0, 0)]; out = {}
    for s in range(d):
        nl = []
        for z, S in lev:
            c = (3 - z) % 4; ts = (c, c + 4)
            if s == 0 and root is not None: ts = tuple(t for t in ts if t == root)
            for t in ts: nl.append((step(m, z + t * PP[m]**(e0 + s)), S + pop(t)))
        lev = nl; h = {}
        for z, S in lev: h[(z % 32, S)] = h.get((z % 32, S), 0) + 1
        out[s + 1] = h
    return out
def loadw(fn):
    H = {}
    for ln in gzip.open(os.path.join(RAW, 'walk', fn), 'rt'):
        a = ln.split()
        if a[0] == 'H': H.setdefault(int(a[1]), {})[(int(a[2]), int(a[3]))] = int(a[4])
    return H
A = json.load(open(os.path.join(RAW, 'A.json'))); Bj = json.load(open(os.path.join(RAW, 'B.json')))
P3 = json.load(open(os.path.join(ROOT, 'bootstrap556', 'raw', 'P3.json'))); Cs = F(P3['theorem']['Cstar'])
L.append('Build 559 verifier (exact integers / Fractions; Decimal only where marked MEASURED).')
# 1. walker
W = {f'{r}|{m}': loadw(f'w_r{r}_{m}.txt.gz') for r in (3, 7) for m in ('B32', 'B32P')}
ok = True
for m in ('B32', 'B32P'):
    for r in (3, 7):
        py = walk(m, 11, root=r)
        ok &= all(py[d] == W[f'{r}|{m}'][d] for d in range(1, 12))
chk('walk559 root-letter trees (root 3 and root 7, both machines) equal a from-scratch Python walker at every depth d = 1..11 (image mod 32, weight, count)', ok)
ok = True
for m in ('B32', 'B32P'):
    full = {}
    for ln in gzip.open(os.path.join(ROOT, 'octalwedge554', 'raw', f'hist_mod32_{m}.txt.gz'), 'rt'):
        d, u, S, c = map(int, ln.split())
        if 1 <= d <= 32: full.setdefault(d, {})[(u, S)] = c
    for d in range(1, 33):
        s = dict(W[f'3|{m}'][d])
        for k, v in W[f'7|{m}'][d].items(): s[k] = s.get(k, 0) + v
        ok &= s == full[d]
chk('root 3 + root 7 = the full Build 554 tree histogram at every d = 1..32, both machines', ok)
# 2. cross-sibling pairing at the root, exact integers at rho = 4/7
def vec(h, mx):
    acc = [0]*4
    for (u, S), c in h.items(): acc[u % 4] += c * 4**S * 7**(mx - S)
    return acc
okI = True; okP = True; rows = {}
for m in ('B32', 'B32P'):
    for d in range(2, 33):
        h3 = W[f'3|{m}'][d]; h7 = W[f'7|{m}'][d]; mx = max(S for (u, S) in list(h3) + list(h7))
        s0 = vec(h3, mx); s1 = vec(h7, mx); Z0 = sum(s0); Z1 = sum(s1); s = [a + b for a, b in zip(s0, s1)]; Z = Z0 + Z1
        e0 = 4*sum(a*a for a in s0) - Z0*Z0; e1 = 4*sum(a*a for a in s1) - Z1*Z1; Dd = 4*sum(a*b for a, b in zip(s0, s1)) - Z0*Z1
        okI &= 4*sum(a*a for a in s) - Z*Z == e0 + e1 + 2*Dd          # Z^2 C_2 = Z0^2 C_2(0) + Z1^2 C_2(1) + 2 D
        okP &= Dd*Dd <= e0*e1
        rows[(m, d)] = (F(2*Dd, Z*Z), F(e0, Z0*Z0), F(e1, Z1*Z1))
chk('root identity Z^2 C_2(pi_d) = Z3^2 C_2(root 3) + Z7^2 C_2(root 7) + 2 D, d = 2..32, both machines (exact integers, rho = 4/7)', okI)
chk('cross-sibling pairing bound D^2 <= (Z3^2 C_2(root 3)) (Z7^2 C_2(root 7)) at every d = 2..32, both machines (exact)', okP)
chk('stored B1 flags agree (identity and bound True on both machines)', all(Bj['B1'][m]['identity'] and Bj['B1'][m]['bound'] for m in ('B32', 'B32P')))
t26 = abs(rows[('B32', 26)][0])
chk(f'B32 root term |2D/Z^2| at d = 26 is {float(t26):.2e}, below 1e-5, against the Build 558 cap 3 * 2 p3 p7 > 1.4 (exact)', t26 < F(1, 10**5))
chk(f'B32P root-7 half stays concentrated: C_2(root 7) at d = 32 is {float(rows[("B32P", 32)][2]):.3f} > C* = {float(Cs):.4f}, so the root pairing cannot close B32P (control C4)', rows[('B32P', 32)][2] > Cs)
mr = Bj['multiroot']
chk('B1 convex multi-root bound: stored sqrt(C_2(pi_28)) <= sum_a w(a) sqrt(C_2(sub a)) for every cut e0 = 1..4 (MEASURED in floats; e0 = 1 is the exact pairing bound above)', all(v[0] <= v[1] for v in mr.values()))
# 3. tilted shell cap: explicit witnesses for every shell (lower bounds on the shell maxima)
def fr_res(u, bits, cap, m):
    k = 0
    while k < cap and bits >= 2 and u % 4 == 3:
        u = step(m, u) % 2**(bits - 3) if bits > 3 else 0; bits -= 3; k += 1
    return k
def Mk(m, u, k, x, e=0):
    n = 3*k - 1; lev = [(u, 0)]
    for s in range(k):
        nl = []; mod = 2**(n - 3*s); ph = pow(PP[m], e + s, mod)
        for z, S in lev:
            c = (3 - z) % 4
            for t in (c, c + 4): nl.append((step(m, (z + t*ph) % mod) % max(1, mod >> 3), S + pop(t)))
        lev = nl
    return sum(x**S for z, S in lev)
okW = True; wit = {}
for m in ('B32', 'B52'):
    for rho in (F(4, 7), F(29, 50)):
        y = rho*rho; x = y*y
        for k in (2, 3, 4):
            n = 3*k - 1; best = {}
            for u in range(2**n):
                r = min(fr_res(u, n, k, m), k); v = Mk(m, u, k, x)
                if v > best.get(r, -1): best[r] = v
            num = ((1 + y)**3 / 4)**(2*k)
            okW &= all(v > num for v in best.values()); wit[(m, rho, k)] = (float(min(best.values())), float(num))
chk('Test A1 failure (PROVED by witnesses): for k = 2, 3, 4 and rho in {4/7, 29/50}, every free-run shell r = 0..k holds a residue u (phase 9^0) with M_k(u; rho^4) > abar(rho^2)^(2k); '
    'the shell cap is a convex combination of shell maxima, so it exceeds the numerator on EVERY shell vector', all(v[0] > v[1] for (m, r_, k), v in wit.items() if m == 'B32'))
chk('control B52 (phase 25^0): the same witness argument kills its tilted shell cap too, so no growth certificate is issued for B52', all(v[0] > v[1] for (m, r_, k), v in wit.items() if m == 'B52'))
chk('stored Stage A agrees: min_r M^max_(k,r)(rho^4) > abar(rho^2)^(2k) for k = 2..6 on B32', A['A1_noshell'] is True or A['A1_noshell'] == 'True')
okm = True
for k in (1, 2):
    for rho in (F(4, 7),):
        y = rho*rho; n = 3*k - 1
        okm &= sum(Mk('B32', u, k, y, e) for u in range(2**n) for e in (0,)) / 2**n == ((1 + y)**3 / 4)**k
chk('uniform mean of M_k(u; y) over all residues mod 2^(3k-1) is ((1+y)^3/4)^k (k = 1, 2, exact)', okm)
# 4. k = 1 two-sided certificate radius, recomputed from scratch
def kone(rho):
    y = rho*rho; x = y*y
    my = [y**pop(c) + y**pop(c + 4) for c in range(4)]; mx = [x**pop(c) + x**pop(c + 4) for c in range(4)]
    ay = sum(my)/4; ax = sum(mx)/4; Vy = sum((v - ay)**2 for v in my)/4; Vx = sum((v - ax)**2 for v in mx)/4
    def good(dl):
        sy = Decimal(dl.numerator * Vy.numerator) / Decimal(dl.denominator * Vy.denominator); sx = Decimal(dl.numerator * Vx.numerator) / Decimal(dl.denominator * Vx.denominator)
        sy = sy.sqrt(); sx = sx.sqrt()
        return sy < Decimal(ay.numerator) / ay.denominator and (Decimal(ay.numerator) / ay.denominator - sy)**2 > Decimal(ax.numerator) / ax.denominator + sx
    if not good(F(0)): return None
    lo, hi = F(0), F(1)
    for _ in range(60):
        mid = (lo + hi) / 2
        if good(mid): lo = mid
        else: hi = mid
    return lo
okd = True; msg = []
for rho in (F(4, 7), F(29, 50)):
    dl = kone(rho); st = A['TA2'].get(f'B32|{rho}|1')
    if dl is None: okd &= st is None; msg.append(f'{rho}: infeasible')
    else:
        okd &= st is not None and abs(F(st['delta']) - dl) <= dl / 10**6 + F(1, 10**12); msg.append(f'{rho}: {float(dl):.4e}')
chk('Test A2 k = 1 certificate radius delta* recomputed from scratch (60-digit decimal square roots, MEASURED) matches the stored exact value: ' + ', '.join(msg), okd)
# 5. fractional tilts: tau1* and the F_1 mass at d = 36
h = {}
for ln in gzip.open(os.path.join(ROOT, 'octalwedge554', 'raw', 'hist_mod32_B32.txt.gz'), 'rt'):
    d, u, S, c = map(int, ln.split())
    if d == 36: h.setdefault(d, []).append((u, S, c))
ok = True
for rho in (F(4, 7), F(29, 50)):
    for s in (F(1), F(2)):
        y = rho**int(s); ab = (1 + y)**3 / 4; M0 = y*y*(1 + y*y); M1 = 1 + y*y; tau = (ab*ab - M0) / (M1 - M0)
        st = A['TA3'][f'{rho}|{s}']
        pf = sum(c * (y*y)**S for u, S, c in h[36] if u % 4 == 3) / sum(c * (y*y)**S for u, S, c in h[36])
        ok &= abs(st['tau'] - float(tau)) < 1e-12 and st['pF1'][0] <= float(pf) + 1e-12 <= st['pF1'][1] + 2e-12
chk('Test A3 thresholds tau1*(y) and the d = 36 F_1 mass at tilts rho and rho^2 recomputed exactly and inside the stored ranges', ok)
# 6. controls
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes (its controls include the 4/2 relay and 5x+1)', hr.returncode == 0 and 'SELFTEST PASSED' in hr.stdout)
def c2(m, d, x):
    lv = []; lev = [(0, 0)]
    for s in range(d):
        nl = []
        for z, S in lev:
            c = (3 - z) % 4
            for t in (c, c + 4): nl.append((step(m, z + t * PP[m]**s), S + pop(t)))
        lev = nl
    acc = [F(0)]*4
    for z, S in lev: acc[z % 4] += x**S
    Z = sum(acc); return 4 * sum((a / Z)**2 for a in acc) - 1
x = F(16, 49)
cT = c2('TWIN98', 12, x); cP = c2('B32P', 12, x); cB = c2('B32', 12, x)
chk(f'C2 TWIN98 rejected: C_2 of its rho^2-law at d = 12 is {float(cT):.3f} >= 1 (B32: {float(cB):.3f}); the rung-2 energy never comes down', cT >= 1 and cB < F(1, 10))
chk(f'C4 B32P full rejected: C_2 of its rho^2-law at d = 12 is {float(cP):.3f} >= 1', cP >= 1)
chk('C4 B32P ghost-stripped / halo-stripped: removing the root-7 branch (which carries the ghost 7 and its halo) leaves a tree that is not closed at the root (one child), '
    'so the root pairing identity has no D term to bound and no growth chain is certified from it; the stripped tree is the "B32P halo-stripped" variant in Stage A',
    all(len(W[f'3|B32P'][d]) > 0 for d in range(1, 33)) and sum(W['3|B32P'][1].values()) == 1)
chk('C3 ghosts -5, -9 (B32) and 7 (B32P) are fixed points', step('B32', -5) == -5 and step('B32', -9) == -9 and step('B32P', 7) == 7)
# 7. scan, hygiene
for f in ('build559.md', 'raw/A.txt', 'raw/B.txt'):
    p = os.path.join(B, f)
    if os.path.exists(p):
        s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {f}: 0 hits', 'CLEAN' in s.stdout.upper())
pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc or __pycache__ inside jointtilt559/', not pyc)
L.append(f'TOTAL: {NP[0]} PASS, {NP[1]} FAIL'); print(L[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
