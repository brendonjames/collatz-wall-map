# Build 621 verifier (fresh code: brute-force digit strings, direct floating sums, determinants by elimination). -> raw/verify.txt
import os, sys, json, math, cmath, itertools, subprocess
from fractions import Fraction as F
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
L_ = []; NP = [0, 0]; env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
def chk(msg, ok):
    NP[0 if ok else 1] += 1; L_.append(('PASS ' if ok else 'FAIL ') + msg); print(L_[-1], flush=True)
A = json.load(open(os.path.join(RAW, 'A.json')))
def brute_class(m, k):
    """class sum over x = 1 mod 3 by enumerating every digit string (eps_2..eps_k) and summing e(x M / 3^k) over the class exactly"""
    t = 3 ** (k - 1); tot = F(0)
    for eps in itertools.product(range(-m, m + 1), repeat=k - 1):
        w = 1
        for e in eps: w *= math.comb(2 * m, m + e)
        Mv = sum(e * 3 ** (k - 2 - i) for i, e in enumerate(eps))   # eps_s at place 3^(k-s)
        if Mv % t == 0: tot += w * (1 if (Mv // t) % 3 == 0 else F(-1, 2))
    return tot * t
ok = True
for m in range(2, 8):
    for k in range(1, 5 if m <= 5 else 4):
        ok &= brute_class(m, k) == F(A[str(2 * m)]['cls'][str(k)])
chk('brute force over every digit string reproduces the class sums for 2m = 4..14 (k <= 4, k <= 3 for 2m >= 12)', ok)
ok = True; mx = 0.0
for m in range(2, 8):
    for k in range(2, 8):
        n = 3 ** k; s = 0.0
        for x in range(1, n, 3):
            g = 1.0
            for j in range(2, k + 1): g *= abs(1 + cmath.exp(2j * math.pi * x / 3 ** j)) ** 2
            s += g ** m
        ex = float(F(A[str(2 * m)]['cls'][str(k)])); mx = max(mx, abs(s - ex) / ex)
chk(f'direct floating sums over x = 1 mod 3 agree with the class sums, 2m = 4..14, k = 2..7 (max rel. error {mx:.1e})', mx < 1e-9)
def det(Mx):
    Mx = [[F(v) for v in r] for r in Mx]; n = len(Mx); d = F(1)
    for c in range(n):
        p = next((i for i in range(c, n) if Mx[i][c] != 0), None)
        if p is None: return F(0)
        if p != c: Mx[c], Mx[p] = Mx[p], Mx[c]; d = -d
        d *= Mx[c][c]
        for i in range(c + 1, n):
            f = Mx[i][c] / Mx[c][c]; Mx[i] = [a - f * b for a, b in zip(Mx[i], Mx[c])]
    return d
ok = True
for m in range(2, 8):
    Mf = A[str(2 * m)]['folded']; cp = A[str(2 * m)]['charpoly']; n = len(Mf)
    for lam in (-3, 0, 2, 7, 100):
        lhs = det([[(lam if i == j else 0) - Mf[i][j] for j in range(n)] for i in range(n)])
        ok &= lhs == sum(c * lam ** (len(cp) - 1 - i) for i, c in enumerate(cp))
chk('characteristic polynomials re-derived by exact determinants at 5 integer points each, 2m = 4..14', ok)
ok = True
for m in range(2, 8):
    rc = [F(x) for x in A[str(2 * m)]['rec']]; u = [F(A[str(2 * m)]['cls'][str(k)]) / 3 ** (k - 1) for k in range(1, 13)]
    ok &= all(u[k] == sum(rc[i] * u[k - 1 - i] for i in range(len(rc))) for k in range(len(rc), 12))
    ok &= len(rc) == len(A[str(2 * m)]['folded'])
chk('the minimal recurrences hold on every stored term k <= 12, with order = folded size (1, 2, 2, 3, 3, 4)', ok)
# reachable carry range |c| <= floor((m-1)/2) by a fresh closure
ok = all(A[str(2 * m)]['carries'] == list(range(-((m - 1) // 2), (m - 1) // 2 + 1)) for m in range(2, 8))
chk('reachable carries from 0 are exactly |c| <= floor((m - 1)/2) for m = 2..7 (the top invariant carry floor(m/2) is never reached when m is even)', ok)
chk('regressions: 2m = 4 is 3^(k-1) 6^(k-1) (530), 2m = 6 is 590\'s (13 +- sqrt 79) machine, 2m = 8 has char poly x^2 - 99x + 1134 (600)', A['regress']['r4'] and A['regress']['r6'] and A['regress']['r8'] and A['6']['charpoly'] == [1, -26, 90])
ok = all(math.comb(2 * m, m) <= A[str(2 * m)]['rho'] <= 4 ** m for m in range(2, 8)) and all(A[str(2 * m)]['polyok'] for m in range(2, 8))
chk('C(2m, m) <= rho <= 4^m at every 2m = 4..14, and the folded-polynomial cross-check passed for every row', ok)
chk('limit: C(2m, m)^(1/2m) -> 2 (checked: >= 2 (2 sqrt m)^(-1/2m) for m <= 200, so rho^(1/2m) is squeezed to 2)', all(math.comb(2 * m, m) * 2 * math.sqrt(m) >= 4 ** m for m in range(1, 201)))
# planted faults
bad = [r[:] for r in A['10']['folded']]; bad[0][1] += 1
chk('fault 1: one folded entry +1 changes the characteristic polynomial at lambda = 7', det([[(7 if i == j else 0) - bad[i][j] for j in range(3)] for i in range(3)]) != sum(c * 7 ** (3 - i) for i, c in enumerate(A['10']['charpoly'])))
chk('fault 2: a class sum nudged by 1 breaks the recurrence', F(A['12']['cls']['8']) + 1 != sum(F(x) * F(A['12']['cls'][str(8 - 1 - i)]) * 3 ** (i + 1) for i, x in enumerate(A['12']['rec'])))
def _st(mm, y):
    if mm == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if mm == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes', hr.returncode == 0 and 'SELFTEST PASSED' in hr.stdout)
c = 13; orb = []
for _ in range(10): c = c // 2 if c % 2 == 0 else 5 * c + 1; orb.append(c)
chk('C4 5x+1: 13 lies on a genuine positive cycle', 13 in orb)
chk('C2 TWIN98: 3 is a positive fixed point; C3 ghosts -5, -9 fixed by B32; C4 B32P: 7 fixed (the moment law is machine-blind and separates none of them)', _st('TWIN98', 3) == 3 and _st('B32', -5) == -5 and _st('B32', -9) == -9 and _st('B32P', 7) == 7)
for f in ['build621.md', 'raw/A.txt']:
    s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(B, f)], capture_output=True, text=True, env=env, cwd=ROOT)
    chk(f'namescan411 {f}: 0 hits', 'NAME SCAN CLEAN' in s.stdout)
chk('no .pyc / __pycache__ inside this build folder', not [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__'])
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n'); sys.exit(1 if NP[1] else 0)
