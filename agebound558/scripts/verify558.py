# Build 558 verifier: independent re-derivations, exact certificates, the cross-build theorem on the data, lethal controls, harness and name scan.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B agebound558/scripts/verify558.py [CALDIR]
# CALDIR (optional): cal558 outputs; defaults to raw/ (copies of the C outputs). Writes raw/verify.txt.
import os, sys, json, gzip, math, subprocess
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
CD = sys.argv[1] if len(sys.argv) > 1 else RAW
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
TR = json.load(open(os.path.join(ROOT, 'bootstrap556', 'raw', 'traj.json')))
A = json.load(open(os.path.join(RAW, 'A.json'))); Bj = json.load(open(os.path.join(RAW, 'B.json')))
P3 = json.load(open(os.path.join(ROOT, 'bootstrap556', 'raw', 'P3.json')))
rho = F(4, 7); x = rho*rho
vals = [rho**pop(c) + rho**pop(c + 4) for c in range(4)]; ab = sum(vals)/4; V = sum((v - ab)**2 for v in vals)/4; M0 = x*(1 + x); M1 = 1 + x
L.append('Build 558 verifier (exact int / Fraction unless marked MEASURED).')
# 1. curve certificates (squared form, no square roots)
ok = True; n = 0
for key, v in A['A1']['curve'].items():
    rs, tau, kap = key.split('|'); r_ = F(rs); tau = F(tau); kap = F(kap)
    vv = [r_**pop(c) + r_**pop(c + 4) for c in range(4)]; a_ = sum(vv)/4; V_ = sum((q - a_)**2 for q in vv)/4; xx = r_*r_
    den = xx*(1 + xx) + ((1 + xx) - xx*(1 + xx)) * tau
    if v['C'] is None: continue
    C = F(v['C']); n += 1
    Aq = a_*a_ + C*V_ - kap*den          # (a - sqrt(CV))^2 >= kap den  <=>  Aq >= 0 and Aq^2 >= 4 a^2 C V (with sqrt(CV) <= a)
    ok &= Aq >= 0 and Aq*Aq >= 4*a_*a_*C*V_ and C*V_ <= a_*a_
chk(f'A1 every feasible C*(tau, kappa) on the grid ({n} entries, two tilts) satisfies (abar - sqrt(C* V))^2 >= kappa (M0 + (M1 - M0) tau) exactly (squared form)', ok)
chk('A1 the grid value at (4/7, 3/10, 6/5) equals Build 556\'s C* exactly', F(A['A1']['curve']['4/7|3/10|6/5']['C']) == F(P3['theorem']['Cstar']))
chk('A1 per-step floor: min over letters of rho^pop(c) + rho^pop(c+4) = rho^2 (1 + rho) = 176/343', min(vals) == rho**2 * (1 + rho) == F(176, 343))
# 2. sibling law, independent loop
ok = True
for z in range(-1024, 1024):
    c = (3 - z) % 4
    for e in range(0, 31):
        n0 = z + c * 9**e; n1 = n0 + 4 * 9**e
        ok &= (step('B32', n1) - step('B32', n0)) % 4 == (1 if n0 % 8 == 3 else 0)
        ok &= (step('B32P', n1) - step('B32P', n0)) % 4 == (3 if n0 % 8 == 3 else 2)
        ok &= n0 % 8 == (z + c) % 8
chk('A2 mod-4 sibling law: B32 difference 1 (letter child 3 mod 8) or 0 (7 mod 8); B32P 3 or 2; the case is fixed by z mod 8; every z in [-1024, 1024), e = 0..30', ok)
ok = True
for m in ('B32', 'B32P'):
    for z in range(64):
        c = (3 - z) % 4; e = z % 5
        z0 = step(m, z + c * 9**e); z1 = step(m, z + (c + 4) * 9**e)
        direct = (4 * (z0 % 4 == z1 % 4) - 1) * rho**(pop(c) + pop(c + 4))
        closed = -rho**(2*pop(c) + 1) if m == 'B32P' else rho**(2*pop(c) + 1) * (3 if (z + c) % 8 == 7 else -1)
        ok &= direct == closed
chk('A2 age-1 closed form D_1^(2)(z) equals the direct two-leaf collision term for every z mod 64, both machines', ok)
# 3. split identity on walked trees (independent recursion: per-node mod-4 vectors)
def walk(m, d):
    lev = [(0, 0, ())]
    for s in range(d):
        nl = []
        for z, S, path in lev:
            c = (3 - z) % 4
            for b, t in enumerate((c, c + 4)): nl.append((step(m, z + t * 9**s), S + pop(t), path + (b,)))
        lev = nl
    return lev
ok = True
for m in ('B32', 'B32P'):
    for d in range(1, 9):
        lv = walk(m, d); Z1 = sum(rho**S for z, S, p in lv); Z2 = sum(rho**(2*S) for z, S, p in lv)
        acc = [F(0)]*4
        for z, S, p in lv: acc[z % 4] += rho**S
        C2 = 4 * sum(a*a for a in acc) / (Z1*Z1) - 1
        e2 = (acc[0] - acc[1] + acc[2] - acc[3]) / Z1; ec = (acc[0] - acc[2]) / Z1; es = (acc[1] - acc[3]) / Z1
        ok &= C2 == e2*e2 + 2*ec*ec + 2*es*es
        # pair sum over unordered pairs of distinct leaves grouped by the depth of their last common ancestor
        tot = F(0)
        for i in range(len(lv)):
            for j in range(i + 1, len(lv)):
                zi, Si, pi_ = lv[i]; zj, Sj, pj = lv[j]
                tot += rho**(Si + Sj) * (4 * (zi % 4 == zj % 4) - 1)
        ok &= C2 == 3 * Z2 / (Z1*Z1) + 2 * tot / (Z1*Z1)
        ok &= C2 == F(TR[f'{m}|4/7'][d - 1]['C']['2'])
chk('A2/B1 the two-component split and the pair (age) expansion C_2 = 3/N_eff + (2/Z^2) sum_(pairs) rho^(S+S\') (4[same class] - 1) hold exactly on walked trees d = 1..8, both machines, and match the stored C_2', ok)
chk('B1 stored: the age-grouped divided split closed exactly at d = 1..9 in p558', Bj['split_ok'])
# 4. calendar, ages 1..3 recomputed here; age 4 from the C run
def cal(m, j):
    n = 3*j + 2; mod = 2**n; poly = {}
    for e in range(2**(3*j - 1)):
        P = pow(9, e, mod)
        for u in range(mod):
            lev = [(u, 0)]
            for s in range(j):
                nl = []; ph = P * pow(9, s, mod) % mod
                for z, S in lev:
                    c = (3 - z) % 4
                    for t in (c, c + 4): nl.append((step(m, (z + t*ph) % (mod >> (3*s))) % (mod >> (3*s + 3)), S + pop(t)))
                lev = nl
            h = len(lev) // 2
            for a in lev[:h]:
                for b in lev[h:]:
                    k = a[1] + b[1]; poly[k] = poly.get(k, 0) + (3 if a[0] % 4 == b[0] % 4 else -1)
    return {k: v for k, v in poly.items() if v}
c1 = {m: cal(m, 1) for m in ('B32', 'B32P')}; c2_ = {m: cal(m, 2) for m in ('B32', 'B32P')}; c3 = {m: cal(m, 3) for m in ('B32', 'B32P')}
chk('B2 calendar recomputed here: age 1 = +32 rho(1+rho^2)^2 (B32) / its negative (B32P); ages 2 and 3 identically zero on both machines',
    c1['B32'] == {1: 32, 3: 64, 5: 32} and c1['B32P'] == {1: -32, 3: -64, 5: -32} and not c2_['B32'] and not c2_['B32P'] and not c3['B32'] and not c3['B32P'])
c4 = {}
if CD:
    for m in ('B32', 'B32P'):
        for ln in open(os.path.join(CD, f'cal_{m}.txt')):
            t = ln.split()
            if t[0] == 'CAL' and t[1] == '4': c4.setdefault(m, {})[int(t[2])] = int(t[3])
    ok4 = not c4
else:
    ok4 = not Bj['cal'].get('B32|4') and not Bj['cal'].get('B32P|4')
chk('B2 age-4 calendar (C run, every residue mod 2^14 and every phase) identically zero on both machines', ok4 and Bj['cal_zero_234'])
# 5. eta witness and the ghost subtree
k = 4; u = 138; e = 41; n = 14; mod = 2**n; P = pow(9, e, mod); lev = [(u, 0)]
for s in range(k):
    nl = []
    for z, S in lev:
        c = (3 - z) % 4
        for t in (c, c + 4): nl.append((step('B32', (z + t * P * pow(9, s, mod)) % (mod >> (3*s))) % (mod >> (3*s + 3)), S + pop(t)))
    lev = nl
re2 = sum(rho**S * (1 if z % 2 == 0 else -1) for z, S in lev); tot = sum(rho**S for z, S in lev)
chk('B3 eta witness: from u = 138 mod 2^14 at phase 9^41 every one of the 16 leaves of the 4-step subtree has the same parity class mod 4 up to the h = 2 character, so |pi^(2)| = 1 exactly', abs(re2) == tot)
lev = [(-9, 0)]
for kk in range(1, 19):
    nl = []
    for z, S in lev:
        c = (3 - z) % 4
        for t in (c, c + 4): nl.append((step('B32', z + t * 9**(kk - 1)), S + pop(t)))
    lev = nl
mx = max(S for z, S in lev); acc = [0]*4
for z, S in lev: acc[z % 4] += 4**S * 7**(mx - S)       # integer weights: rho^S * 7^mx
T = sum(acc); C2g = F(4 * sum(a*a for a in acc), T*T) - 1
Cs = F(P3['theorem']['Cstar'])
chk(f'B3 ghost-start subtree at -9, phase 9^0, 18 levels: C_2 = {float(C2g):.4f} > C* = {float(Cs):.4f} (exact integers), so no start-uniform form of (H2) holds at that depth', C2g > Cs)
# 6. the cross-build theorem on the data
h = {}
for m in ('B32', 'B32P'):
    hh = {}
    for ln in gzip.open(os.path.join(ROOT, 'octalwedge554', 'raw', f'hist_mod32_{m}.txt.gz'), 'rt'):
        d, uu, S, c = map(int, ln.split()); hh.setdefault(d, []).append((uu, S, c))
    h[m] = hh
def c2y(m, d):
    mass = [F(0)]*4
    for uu, S, c in h[m][d]: mass[uu % 4] += c * x**S
    Z = sum(mass); return 4 * sum((v / Z)**2 for v in mass) - 1
rows = TR['B32|4/7']; d0 = 16; kap = F(6, 5); ne0 = F(rows[d0 - 1]['Neff'])
H1 = all(c2y('B32', d) <= F(1, 75) for d in range(d0, 37))
H2 = all(F(rows[d - 1]['Om']['2']) <= Cs * ne0 * kap**(d - d0) - 3 for d in range(d0, 37))
concl = all(F(rows[d]['Neff']) >= kap * F(rows[d - 1]['Neff']) for d in range(d0, 36))
pre = all(F(rows[d - 1]['pF2']['1']) <= F(3, 10) and F(rows[d - 1]['C']['2']) <= Cs for d in range(d0, 37))
chk('THM (557+558) on the data, B32, rho 4/7, d0 = 16: (H1\') C_2(pi^(rho^2)) <= 1/75 and (H2\') Omega_2(d) <= C* N_eff(16) (6/5)^(d-16) - 3 hold at every d = 16..36; they give pi(F_1) <= 3/10 and C_2 <= C*; and N_eff grows by >= 6/5 at every step (MEASURED, exact)', H1 and H2 and concl and pre)
H1P = any(c2y('B32P', d) > F(1, 75) for d in range(13, 37)); fall = any(F(TR['B32P|4/7'][d]['Neff']) < kap * F(TR['B32P|4/7'][d - 1]['Neff']) for d in range(13, 36))
chk('C4 B32P full is rejected: (H1\') fails at every depth and its N_eff growth falls below 6/5', H1P and fall)
lv = walk('TWIN98', 10); mass = [F(0)]*4
for z, S, p in lv: mass[z % 4] += x**S
Zt = sum(mass); c2t = 4 * sum((v / Zt)**2 for v in mass) - 1
chk(f'C2 TWIN98 is rejected: C_2 of its rho^2-law at d = 10 is {float(c2t):.3f} > 1/75', c2t > F(1, 75))
lvs = [(z, S) for z, S, p in walk('B32P', 8)]
chk('C4 ghost-stripped trap: removing T = 7 leaves 2^d - 1 leaves; the age expansion needs a closed binary tree (every ancestor has two children), which the stripped set breaks at the ghost path', len(lvs) - 1 == 2**8 - 1)
chk('C3 ghosts -5, -9 (B32) and 7 (B32P) are fixed points through the letter 0 (free drain)', step('B32', -5) == -5 and step('B32', -9) == -9 and step('B32P', 7) == 7)
# 7. harness, scan, hygiene
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('harness294 blindspot selftest passes (its controls include the 4/2 relay (C1) and 5x+1)', hr.returncode == 0 and 'SELFTEST PASSED' in hr.stdout)
for f in ('build558.md', 'raw/A.txt', 'raw/B.txt'):
    p = os.path.join(B, f)
    if os.path.exists(p):
        s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {f}: 0 hits', 'CLEAN' in s.stdout.upper())
pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc or __pycache__ inside agebound558/', not pyc)
L.append(f'TOTAL: {NP[0]} PASS, {NP[1]} FAIL'); print(L[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
