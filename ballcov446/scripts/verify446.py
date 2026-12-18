"""Build 446 verifier. Writes ONLY ballcov446/raw/verify.txt. Read-only elsewhere (imports ancientspec416/scripts/lib416.py
with bytecode writing disabled)."""
import json, math, os, subprocess, sys
sys.dont_write_bytecode = True
from fractions import Fraction as F
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PF = os.path.dirname(HERE) + '/'
R = []; ok = lambda n, c, i='': R.append((n, bool(c), i))
cal = {}
for M in ['B32', 'B52', 'B32P']:
    for l in open(f'{HERE}/raw/cal_{M}.txt'):
        t = l.split(); cal.setdefault((M, int(t[1])), []).append((F(float(t[5])), F(float(t[6])), int(t[4])))
# 1. j = 1 calendar
for M in ['B32', 'B52']:
    r = cal[(M, 1)]; good = all((x[1] / x[0] == 15) == (d % 8 == 7) and (x[1] / x[0] in (15, -1)) for d, x in enumerate(r))
    ok(f'{M} j=1: Dbar/Tbar = 15 exactly when d = 7 mod 8, else -1 (all 32 phases)', good)
ok('B32P j=1: Dbar/Tbar = -1 at every phase (siblings never collide)', all(x[1] / x[0] == -1 for x in cal[('B32P', 1)]))
# 2. period 8^j and 3. zero phase sum
for M in ['B32', 'B52', 'B32P']:
    for j in range(1, 5):
        r = cal[(M, j)]; seq = [x[1] / x[0] for x in r]; n = len(seq)
        per = next(p for p in range(1, n + 1) if n % p == 0 and all(seq[d] == seq[d % p] for d in range(n)))
        if not (M == 'B32P' and j == 1): ok(f'{M} j={j}: exact period of Dbar/Tbar in d is 8^j = {8**j}', per == 8 ** j, f'{per}')
        if j >= 2: ok(f'{M} j={j}: sum of Dbar over the full phase orbit is exactly 0', sum(x[1] for x in r) == 0)
ok('B32 j=2 resonant phases contain 416\'s {1, 23, 24}', all(cal[('B32', 2)][d][1] / cal[('B32', 2)][d][0] > F(1, 2) for d in (1, 23, 24)))
# 4. independent kernel (416's numpy code) at two phases
sys.path.insert(0, PF + 'ancientspec416/scripts'); import lib416 as L
for M, j, d in [('B32', 2, 24), ('B52', 3, 13), ('B32P', 3, 5)]:
    h = pow(L.MACH[M], d, 1 << (5 + 3 * j)); T, C = L.kernel(M, j, h); D = 32 * C - T
    Db = F(int(D.sum()), len(D) * 2 ** (6 * j)); Tb = F(int(T.sum()), len(T) * 2 ** (6 * j))
    ok(f'{M} j={j} d={d}: C kernel Dbar, Tbar equal 416 numpy kernel exactly', Db == cal[(M, j)][d][1] and Tb == cal[(M, j)][d][0], f'{float(Db / Tb):+.6f}')
# 5. reproduces 416 nets
Z = {}; C = {}
for l in open(f'{HERE}/raw/cov_B32_1-2.txt'):
    t = l.split()
    if t[0] == 'Z2': Z[int(t[1])] = float(t[2])
    else: C[(int(t[1]), int(t[3]))] = [float(x) for x in t[4:]]
mx = 0; n = 0
for j in range(1, 7):
    for r in json.load(open(f'{PF}ancientspec416/raw/spec_B32_1-2_j{j}.json'))['recs']:
        if (j, r['m']) in C: mx = max(mx, abs(2 * C[(j, r['m'])][2] / Z[r['m']] - r['net']) / max(1e-12, abs(r['net']))); n += 1
ok('B32 rho=1/2: ball-to-ball engine reproduces 416 nets', n >= 120 and mx < 1e-9, f'{n} points, max rel err {mx:.1e}')
# 6. exact decomposition and findings
E1 = json.load(open(f'{HERE}/raw/E1.json')); bad = 0; npts = 0
for key, recs in E1.items():
    for r in recs:
        npts += 1; lhs = r['fl'] ** 2; rhs = r['shot'] ** 2 + sum(r['cross'])
        if abs(lhs - rhs) > 1e-6 * max(1, lhs, r['shot'] ** 2, sum(abs(x) for x in r['cross'])): bad += 1
ok('fl^2 = shot^2 + sum_a cross_a at every (machine, tilt, m, j) point', bad == 0, f'{npts} points')
for key in ['B32_1-2', 'B32_4-7', 'B52_1-2', 'B52_4-7']:
    s = [r for r in E1[key] if r['m'] >= 16]; mf = max(abs(r['fl']) for r in s)
    ok(f'{key}: resonance-subtracted fluctuation <= 4.2 ball units at all m >= 16, j <= 6 (416 pairing bound: 27..240 at j >= 4)', mf <= 4.2, f'{mf:.3f}')
    med = sorted(abs(r['res']) / max(abs(r['net']), 1e-12) for r in s)[len(s) // 2]
    ok(f'{key}: the mean-resonance term carries the net (median |res|/|net| in [0.9, 1.25])', 0.9 <= med <= 1.25, f'{med:.3f}')
for key in ['B32P_1-2', 'B32P_4-7']:
    s = [r for r in E1[key] if r['m'] >= 16]; tc = sum(sum(r['cross']) for r in s) / sum(r['shot'] ** 2 for r in s)
    ok(f'LETHAL CONTROL {key}: ghost machine is one ball, ancestor-pair cross terms vanish (|sum cross|/shot^2 < 0.1)', abs(tc) < 0.1, f'{tc:+.4f}')
    med = sorted(abs(r['res']) / max(abs(r['net']), 1e-12) for r in s)[len(s) // 2]
    ok(f'LETHAL CONTROL {key}: net is NOT resonance-carried (median |res|/|net| < 0.5)', med < 0.5, f'{med:.3f}')
h = subprocess.run([sys.executable, '-I', '-B', PF + 'harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True).stdout
ok('harness294 selftest', 'SELFTEST PASSED' in h)
ns = subprocess.run([sys.executable, '-I', '-B', PF + 'reposync411/scripts/namescan411.py', HERE + '/build446.md'], capture_output=True, text=True).stdout
ok('name scan build446.md', 'NAME SCAN CLEAN' in ns)
npass = sum(1 for r in R if r[1]); txt = '\n'.join(f"[{'ok' if c else 'FAIL'}] {n}" + (f'  ({i})' if i else '') for n, c, i in R) + f'\nVERIFY 446: {npass}/{len(R)}\n'
open(HERE + '/raw/verify.txt', 'w').write(txt); print(txt); sys.exit(0 if npass == len(R) else 1)
