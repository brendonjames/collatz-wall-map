"""Build 590 verify: rebuilds raw/verify.txt.  usage: PYTHONDONTWRITEBYTECODE=1 python3 -I -B rung3amoment590/scripts/verify590.py"""
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '590'
J = json.load(open(os.path.join(RAW, 'E1_moments.json')))
A = {int(p): {int(k): v for k, v in d.items()} for p, d in J.items()}
# fresh carry machine (verifier's own), generic in p
def mach(p, kmax):
    w = [math.comb(2 * p, p + e) for e in range(-p, p + 1)]
    st = [0, 1, 0]; out = {1: (1, 0)}
    for k in range(2, kmax + 1):
        nx = [0, 0, 0]
        for ci in range(3):
            for co in range(3):
                e = 3 * (co - 1) - (ci - 1)
                if -p <= e <= p: nx[co] += st[ci] * w[e + p]
        st = nx; out[k] = (st[1], st[2])
    return out
okA = all(mach(p, 11)[k] == (A[p][k]['a'], A[p][k]['b']) for p in (2, 3, 4) for k in range(1, 12))
chk('stored (a_k, b_k) for p = 2, 3, 4 and k = 1..11 equal a fresh carry machine (written again here)', okA)
chk('the stored sums are the stated combinations: S = 3^k a, C = 3^(k-1)(a - b), Z = 3^(k-1)(a + 2b), and S = 2C + Z, for every row',
    all(A[p][k]['S'] == 3 ** k * A[p][k]['a'] and A[p][k]['C'] == 3 ** (k - 1) * (A[p][k]['a'] - A[p][k]['b']) and A[p][k]['Z'] == 3 ** (k - 1) * (A[p][k]['a'] + 2 * A[p][k]['b'])
        and A[p][k]['S'] == 2 * A[p][k]['C'] + A[p][k]['Z'] for p in (2, 3, 4) for k in range(1, 12)))
chk('p = 2 regression: the class sum is 3^(k-1) 6^(k-1) for k = 1..11 (530\'s identity) and b = 0', all(A[2][k]['C'] == 3 ** (k - 1) * 6 ** (k - 1) and A[2][k]['b'] == 0 for k in range(1, 12)))
a = [None] + [A[3][k]['a'] for k in range(1, 12)]; b = [None] + [A[3][k]['b'] for k in range(1, 12)]
chk('p = 3: a_(k+1) = 26 a_k - 90 a_(k-1) and b_(k+1) = a_k + 6 b_k, a_(k+1) = 20 a_k + 30 b_k, for every k in range (exact integers)',
    all(a[k + 1] == 26 * a[k] - 90 * a[k - 1] for k in range(2, 11)) and all(b[k + 1] == a[k] + 6 * b[k] and a[k + 1] == 20 * a[k] + 30 * b[k] for k in range(1, 11)))
# closed form in Q(sqrt 79), exact: represent x + y sqrt79 as (x, y) Fractions
from fractions import Fraction as Fq
def mul(u, v): return (u[0] * v[0] + 79 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])
def pw(u, n):
    r = (Fq(1), Fq(0))
    for _ in range(n): r = mul(r, u)
    return r
okc = True
for k in range(1, 12):
    t1 = mul((Fq(7), Fq(1)), pw((Fq(13), Fq(1)), k - 1)); t2 = mul((Fq(-7), Fq(1)), pw((Fq(13), Fq(-1)), k - 1))
    num = (t1[0] + t2[0], t1[1] + t2[1])            # divide by 2 sqrt 79:  (x + y sqrt79) / (2 sqrt79) = y/2 + x/(158) sqrt79
    okc &= (num[0] == 0 and num[1] / 2 == a[k])
chk('p = 3 closed form, exact in Q(sqrt 79): a_k = ((7 + sqrt79)(13 + sqrt79)^(k-1) + (sqrt79 - 7)(13 - sqrt79)^(k-1)) / (2 sqrt79) for k = 1..11', okc)
chk('method B (exact folded polynomial, independent of the machine) agreed on every row it ran (p = 2, 3 to k = 11; p = 4 to k = 9)',
    all(A[p][k]['polyB'] == 'True' for p in (2, 3) for k in range(1, 12)) and all(A[4][k]['polyB'] == 'True' for k in range(1, 10)))
chk('method C (floating direct sums) within 1e-11 relative on every row k <= 9', all(float(A[p][k]['floatC']) < 1e-11 for p in (2, 3, 4) for k in range(1, 10)))
# live: a fresh exact polynomial check at k = 7 with Python integers, p = 3
k = 7; n = 3 ** k; P = [0] * n; P[0] = 1
for s in range(2, k + 1):
    d = 3 ** (k - s); Q = [0] * n
    for i, v in enumerate(P):
        if v:
            for e in range(-3, 4): Q[(i + e * d) % n] += v * math.comb(6, 3 + e)
    P = Q
h = 3 ** (k - 1)
chk(f'live: pure-Python exact polynomial at k = 7, p = 3 gives coefficient {P[0]} at 0 and {P[h]} / {P[-h]} at +-3^6, matching (a_7, b_7) = ({a[7]}, {b[7]})', P[0] == a[7] and P[h] == b[7] == P[n - h])
# ---------------- standard exit-gate tail (shared text across builds 565..594): controls C1-C4, harness, name scan, hygiene, archive diff
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
def _st(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
_hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes (its controls include the 4/2 relay and 5x+1)', _hr.returncode == 0 and 'SELFTEST PASSED' in _hr.stdout)
_c = 13; _orb = [_c]
for _ in range(10): _c = _c // 2 if _c % 2 == 0 else 5*_c + 1; _orb.append(_c)
chk('C4 5x+1: 13 lies on a genuine positive cycle (13 -> ... -> 13 in 10 steps)', 13 in _orb[1:])
chk('C2 TWIN98: 3 is a positive fixed point of the twin relay', _st('TWIN98', 3) == 3)
chk('C3 ghosts: -5 and -9 are fixed points of B32 (outside every positive object); C4 B32P: 7 is a positive fixed point', _st('B32', -5) == -5 and _st('B32', -9) == -9 and _st('B32P', 7) == 7)
for _f in ['build%s.md' % BN] + sorted(os.path.join('raw', f) for f in os.listdir(os.path.join(B, 'raw')) if f.endswith('.txt') and f[:1] in 'ABCDE'):
    _p = os.path.join(B, _f)
    if os.path.exists(_p):
        _s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), _p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {_f}: 0 hits', 'CLEAN' in _s.stdout.upper())
_pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc / __pycache__ inside this build folder', not _pyc)
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    _d = json.load(open(sys.argv[1]))
    chk(f'archive diff ({_d["files_before"]} files outside this build): 0 new, 0 missing, 0 changed (size + mtime)', not _d['new'] and not _d['missing'] and not _d['changed'])
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
