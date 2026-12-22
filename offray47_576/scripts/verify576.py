# Build 576 verifier: exact orders o_L (regressed on 60, 90, 108), the single-class structure of the 47, every survivor bound, and a
# Python spot check of the L = 120 kill slice; then controls, harness, name scan, hygiene, archive diff.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B offray47_576/scripts/verify576.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '576'
import gzip, collections
L_.append('Build 576 verifier (exact integers).')
sys.path.insert(0, HERE); import order576 as OR
OR.random.seed(576)
chk('exact orders o_60, o_90, o_108 from the cyclotomic factorization equal the archived 549 values', OR.oL(60) == 441727494120 and OR.oL(90) == 1209119645349000 and OR.oL(108) == 30769400156463619560)
o120 = OR.oL(120); chk(f'o_120 = {o120} (all cyclotomic pieces of 3^120 - 1 are below 2^51, so the prime tests are exact)', o120 == 195851919820989518578800)
c, t = 531440, 62157; K = pow(2, c, 3**13)
def s3(x):
    s = 0
    while x: s += x % 3; x //= 3
    return s
def Bnd(n, L, e):
    M = 3**L - 1; v = (M & -M).bit_length() - 1; Mo = M >> v; Q = 0
    for i in range(e): Q = (Q + 3**((13 + i) % L)) % M
    Y = ((pow(2, n - v, Mo) << v) - K) % M; V = (Q - Y) % M; return 13 - s3(K) + (s3(V) if V else 0)
surv = [l.split() for l in gzip.open(os.path.join(RAW, 'surv90.txt.gz'), 'rt')]
o108 = 30769400156463619560
cls = {int(p[0]) % o108 for p in surv}
chk(f'all {len(surv)} survivors share one residue n mod o_108 ({sorted(cls)}) and B_108 = 47 there at offset e = 22', len(cls) == 1 and Bnd(int(surv[0][0]), 108, 22) == 47)
A = json.load(open(os.path.join(RAW, 'A.json'))); chk('every stored survivor bound recomputed in Python (A.json A1) and all equal 47', A['A1']['ok'] and set(A['A1']['hist']) == {'47'})
# kill spot-check: random values inside finished classes must have B_120 >= 48 at the class offset
Mod = int(surv[0][1]); G = math.gcd(Mod, o120); F = o120 // G
done = [l.split() for l in open(os.path.join(RAW, 'kill120.txt')) if l.startswith('CLASS')]
cl = {}
for l in open(os.path.join(RAW, 'classes120.txt')):
    p = l.split(); cl[int(p[0])] = [int(x) for x in p[3:]]
rng = random.Random(576); ok = True; nchk = 0
for d in done[:6]:
    c0 = int(d[1]); ok &= d[5] == '0'
    for _ in range(40):
        tt = rng.randrange(F); n = c0 + G*tt + 4*o120
        for e in cl[c0]: ok &= Bnd(n, 120, e) >= 48; nchk += 1
chk(f'{len(done)} classes finished at L = 120 with 0 survivors; Python spot check of {nchk} random class values in the first 6: every B_120 >= 48', ok and len(done) > 0)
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
