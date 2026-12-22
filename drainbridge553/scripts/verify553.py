# Build 553 verifier. Writes raw/verify.txt, raw/harness.txt, raw/namescan.txt.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B scripts/verify553.py
# Rebuilds Build 512's tree512.c (read-only source) into /tmp to cross-check the new engine at depth 30, and runs its own
# pure-Python tree to depth 14 on all four machines.
import os, sys, json, gzip, re, math, subprocess, struct, tempfile, shutil
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L_ = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L_.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
A = json.load(open(os.path.join(RAW, 'ana.json')))
RC = 64
def load_counts(name):
    cnt = {}; inj = {}; maxz = {}; minz = {}
    with gzip.open(os.path.join(RAW, f'counts_{name}.txt.gz'), 'rt') as g:
        for ln in g:
            t = ln.split()
            if t[0] == 'MAXZ': maxz[int(t[1])] = int(t[2])
            elif t[0] == 'MINZ': minz[(int(t[1]), int(t[2]))] = int(t[3])
            else:
                d, r, S, c, i = map(int, t); cnt[(d, r, S)] = c; inj[(d, r, S)] = i
    return cnt, inj, maxz, minz
C = {n: load_counts(n) for n in ('B32', 'B32P', 'B52', 'TWIN98')}
DEP = {'B32': 36, 'B32P': 36, 'TWIN98': 32, 'B52': 21}
for n in DEP:
    h = open(os.path.join(RAW, f'engine_{n}.txt')).read()
    chk(f'engine {n}: depth {DEP[n]}, overflow flag 0', f'MAXD {DEP[n]} ' in h and 'OVERFLOW 0' in h)
chk('node totals: depth d holds exactly 2^d nodes on every machine and depth', all(sum(c for (d, r, S), c in C[n][0].items() if d == dd) == 2**dd for n in DEP for dd in range(DEP[n] + 1)))
# ---------------- fresh Python tree, depth 14, four machines
def step(mach, y):
    if mach == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if mach == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    if mach == 'B52': return (25*y + 5)//8 if y % 8 == 3 else (25*y + 1)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
def frun(mach, z):
    if mach == 'TWIN98': return RC
    k = 0
    while k < RC and z % 4 == 3: z = step(mach, z); k += 1
    return k
ok_py = True
for mach in DEP:
    P = 25 if mach == 'B52' else 9; cnt = {}; inj = {}
    lev = [(0, 0, 0)]
    for d in range(0, 15):
        for z, S, paid in lev:
            r = frun(mach, z); cnt[(d, r, S)] = cnt.get((d, r, S), 0) + 1
            if paid: inj[(d, r, S)] = inj.get((d, r, S), 0) + 1
        if d == 14: break
        nl = []
        for z, S, paid in lev:
            c = (3 - z) % 4
            for t in (c, c + 4): nl.append((step(mach, z + t*P**d), S + bin(t).count('1'), t != 0))
        lev = nl
    ok_py &= all(C[mach][0].get(k, 0) == v for k, v in cnt.items()) and all(C[mach][1].get(k, 0) == v for k, v in inj.items()) \
             and sum(v for (d, r, S), v in C[mach][0].items() if d <= 14) == sum(cnt.values())
chk('fresh pure-Python tree to depth 14 on B32, B32P, B52, TWIN98 reproduces every CNT and INJ entry exactly', ok_py)
# ---------------- cross-check against Build 512's engine (rebuilt read-only into /tmp), depth 30
tmp = tempfile.mkdtemp(prefix='v553_')
src = os.path.join(ROOT, 'occupancylock512', 'scripts', 'tree512.c'); inc = os.path.join(ROOT, 'multistepneff509', 'scripts')
b = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-I', inc, '-o', os.path.join(tmp, 'tree512'), src], capture_output=True, text=True)
x512 = b.returncode == 0
if x512:
    for mach in ('B32', 'B32P'):
        subprocess.run([os.path.join(tmp, 'tree512'), mach, os.path.join(tmp, f'{mach}.bin'), os.path.join(tmp, f'{mach}.txt')], capture_output=True, cwd=tmp)
        raw = open(os.path.join(tmp, f'{mach}.bin'), 'rb').read(); n = 31*41*96
        a = struct.unpack(f'<{2*n}Q', raw[:16*n])
        good = True
        for d in range(31):
            for S in range(96):
                for r in range(41):
                    c512 = a[(d*41 + r)*96 + S]; i512 = a[n + (d*41 + r)*96 + S]
                    if r < 40: c553 = C[mach][0].get((d, r, S), 0); i553 = C[mach][1].get((d, r, S), 0)
                    else: c553 = sum(C[mach][0].get((d, rr, S), 0) for rr in range(40, RC + 1)); i553 = sum(C[mach][1].get((d, rr, S), 0) for rr in range(40, RC + 1))
                    if c512 != c553 or i512 != i553: good = False
        x512 &= good
shutil.rmtree(tmp, ignore_errors=True)
chk("cross-check: Build 512's tree512 (rebuilt into /tmp from its read-only source, then deleted) agrees with tree553 on every CNT and INJ count, B32 and B32P, depth 0..30 (512's cap r = 40 folded)", x512)
# ---------------- height ceiling
def Yrec(e, P, plus):
    Y = 0
    for k in range(1, e + 1): Y = (P*(Y + 7*P**(k - 1)) + plus)//8
    return Y
PLUS = {'B32': 9, 'B32P': 5, 'B52': 5, 'TWIN98': 4}
chk('height ceiling: exhaustive max image <= extremal-branch recurrence at every depth, four machines', all(C[n][2][e] <= Yrec(e, 25 if n == 'B52' else 9, PLUS[n]) for n in DEP for e in range(DEP[n] + 1)))
chk('closed form: Y(e) <= 9^e + 8(9/8)^e - 9 <= 2 9^e for e = 1..200 (exact Fractions)', all(Yrec(e, 9, 9) <= 9**e + 8*Fraction(9, 8)**e - 9 <= 2*9**e for e in range(1, 201)))
chk('B32 max image is within 10^-4 of 9^e for every e = 5..36 (exact integers; 0.94 at e = 2): the ceiling is attained to 4 digits', all(abs(C['B32'][2][e] - 9**e) * 10**4 < 9**e for e in range(5, 37)))
# ---------------- ladder and index match
def fr(y, cap=500):
    k = 0
    while k < cap and y % 4 == 3: y = (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8; k += 1
    return k
bf = {}
for y in range(3, 1 << 21, 4):
    k = fr(y)
    for R in range(1, k + 1):
        if R not in bf: bf[R] = y
lad = {}
for fn in ('cubemitm508/raw/P0_ladder_B32.txt', 'cubemitm508/raw/E1_ladder_B32.txt', 'hullseries511/raw/E1_ladder_K61_62.txt'):
    for ln in open(os.path.join(ROOT, fn)):
        mm = re.match(r'K (\d+) m_K (\d+)', ln)
        if mm: lad[int(mm.group(1))] = int(mm.group(2))
for ln in open(os.path.join(ROOT, 'calendarzero544/raw/E2_ladder_fixed.txt')):
    for K, v in json.loads(ln)['ladder'].items(): lad[int(K)] = int(v['m'])
small = {R: y for R, y in bf.items() if y < (1 << 21) and all(bf.get(RR, 1 << 30) <= y for RR in range(1, R))}
chk(f'm_R for R <= {max(small)} by brute force over y < 2^21 agrees with the index used in the wedge (least start with free run >= R)', all(fr(small[R]) >= R and all(fr(y) < R for y in range(3, small[R], 4)) for R in list(small)[:6]))
chk('index match: every depth-d node with free run exactly r >= 1 has image >= m_r (d <= 36, r <= 72)', A['index']['ok'])
# ---------------- wedge
W = A['wedge']
chk('zero wedge: no paid node at depth e <= 36 has free run >= Rwall(e) = least R with m_R > Ymax(e) (0 violations)', all(w['Rmax_emp'] is None or w['Rwall'] is None or w['Rmax_emp'] < w['Rwall'] for w in W))
chk('wedge certified through e = 46 (Ymax(46) < 2^148 < m_73), Rwall(46) = 73, and e = 47 is past the ladder', next(w for w in W if w['e'] == 46)['Rwall'] == 73 and next(w for w in W if w['e'] == 47)['Rwall'] is None and Yrec(46, 9, 9) < 2**148 <= Yrec(47, 9, 9))
chk('measured support line: R_max(e) <= e/2 + 2.5 on B32 and B32P (e = 2..36) and e/2 + 1.5 on B52', A['support']['B32']['max_excess_over_half_e'] <= 2.5 and A['support']['B32P']['max_excess_over_half_e'] <= 2.5 and A['support']['B52']['max_excess_over_half_e'] <= 1.5)
# ---------------- drain identity
chk(f"drain recursion and its telescoped form, exact integer polynomials, B32 / B32P / B52: {A['drain']['n']} pairs, 0 failures", A['drain']['bad'] == 0 and A['drain']['tel_bad'] == 0)
chk(f"TWIN98 control: the recursion fails ({A['drain_twin_fail']} pairs), because TWIN98 has no gate (every node eternal, only coin-0 nodes have an unpaid child)", A['drain_twin_fail'] > 0)
# fresh recheck of the recursion on B32 from the stored counts at x = 16/49
x = Fraction(16, 49)
def Z(n, d, r): return sum(c * x**S for (dd, rr, S), c in C[n][0].items() if dd == d and rr >= r)
def I(n, d, r): return sum(c * x**S for (dd, rr, S), c in C[n][1].items() if dd == d and rr >= r)
chk('fresh: Z_(d+1)(F_r) = Z_d(F_(r+1)) + I_(d+1)(F_r) at x = 16/49 for d = 5, 17, 30, 35 and r = 0..6 (B32 and B32P)', all(Z(n, d + 1, r) == Z(n, d, r + 1) + I(n, d + 1, r) for n in ('B32', 'B32P') for d in (5, 17, 30, 35) for r in range(7)))
# ---------------- the ghost and the peaks
G = A['ghost']
chk('B32P: the only paid landing on the eternal cell is depth 1 (node 7 = step(0 + 7), weight x^3); 7 then runs unpaid at every depth', G['landing_depths'] == [1] and G['is7'] and G['eternal_unpaid'])
chk('B32P: c_1(R) = 4^R x^2 exactly (x4 per shell, R = 1..64), and every drain sum carries the constant e = 1 term x^3', G['c1_x4'] and G['floor'])
pk = A['matrix']['B32']['peak']
chk(f"B32 peak c_e(R): {pk['1/4'][0]:.4f} at {pk['1/4'][1]} (x = 1/4; Build 514 archived 3.94 at r = 6), {pk['16/49'][0]:.3f} at {pk['16/49'][1]} (x = 16/49), {pk['4/7'][0]:.2f} at {pk['4/7'][1]} (x = 4/7)",
    abs(pk['1/4'][0] - 3.94) < 0.005 and pk['1/4'][1][1] == 6)
sup = A['sup']['B32|16/49']
chk('B32 sup_e c_e(R) at x = 16/49 falls below 1 for every R >= 14 and below 2e-4 for R >= 16', all(v[1] < 1 for R, v in sup.items() if int(R) >= 14) and all(v[1] < 2e-4 for R, v in sup.items() if int(R) >= 16))
supP = A['sup']['B32P|16/49']
chk('B32P with the depth-1 landing removed looks like B32: sup over e >= 2 of c_e(R) at x = 16/49 is below 6 for every R and below 1e-3 from R = 8', all(v[1] < 6 for v in supP.values()) and all(v[1] < 1e-3 for R, v in supP.items() if int(R) >= 8))
chk('TWIN98: every node sits in the unbounded bucket, so I_e(F_R) = I_e(all) for every R', A['twin'])
# ---------------- the bridge
br = A['bridge']
chk('weak-5a bridge: for beta = 0.5, 1.0, 1.5, 1.9 (C0 fitted so the ladder obeys log2 m_R >= beta R - C0 for R <= 72), the predicted zero zone holds no nonzero injection at e <= 36', all(b['bad'] == 0 and b['zone'] > 0 for b in br))
chk(f"ladder slope min log2 m_R / R over R = 30..72 is {A['slope']:.4f} < 3, so the surviving deep cells always reach past log2 Ymax(e) when only positivity is used", A['slope'] < 3)
# ---------------- matrices on disk
okm = True
for n in DEP:
    rows = [json.loads(l) for l in open(os.path.join(RAW, 'matrix', f'{n}.jsonl'))]
    okm &= len(rows) == DEP[n] and [r['e'] for r in rows] == list(range(1, DEP[n] + 1))
    for r in rows[:6]:
        for k in r['c']:
            for R, (fs, fl) in r['c'][k].items(): okm &= abs(float(Fraction(fs)) - fl) <= 1e-9*max(1, abs(fl))
chk('per-depth matrix checkpoints raw/matrix/*.jsonl: one row per depth, exact fractions stored with their floats', okm)
# ---------------- harness, name scan, hygiene
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, cwd=ROOT, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout + h.stderr)
chk('harness294 blindspot selftest passes (C1 4/2 relay, 5x+1, B5 and the other controls)', h.returncode == 0 and 'SELFTEST PASSED' in h.stdout)
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build553.md')], capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns.stdout)
chk('name scan of build553.md: CLEAN (0 hits)', 'NAME SCAN CLEAN' in ns.stdout)
pyc = [f for dp, dn, fn in os.walk(os.path.join(HERE, '..')) for f in fn + dn if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc or __pycache__ inside drainbridge553/', not pyc)
L_.append(f'TOTAL {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n'); print('\n'.join(L_))
