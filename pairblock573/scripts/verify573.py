# Build 573 verifier: fresh enumeration of the corner cube to n = 14 (ghost pair, second gap), the 3r valuation law on random pairs,
# deep-start minimum gaps recomputed from the 571 window; then controls, harness, name scan, hygiene, archive diff.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B pairblock573/scripts/verify573.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '573'
import gzip
A = json.load(open(os.path.join(RAW, 'A.json'))); L_.append('Build 573 verifier (exact integers).')
def cube(n):
    q = 8**n; g = [(-(8**j) * pow(9, -(j + 1), q)) % q for j in range(n)]; pts = [0]
    for j in range(n): pts = pts + [(p + g[j]) % q for p in pts]
    return q, sorted(pts)
ok = True
for n in range(2, 15):
    q, P = cube(n); gaps = sorted(((P[(i + 1) % len(P)] - P[i]) % q, P[i], P[(i + 1) % len(P)]) for i in range(len(P)))
    r = [x for x in A['A2']['rows'] if x['n'] == n][0]
    ok &= gaps[0][0] == 1 and gaps[0][1] == q - 1 and gaps[0][2] == 0 and gaps[1][0] > 1 and r['g2'] == gaps[1][0] and r['gmin'] == 1
chk('fresh Python enumeration of the cube C_n for n = 2..14: unique minimum gap 1 between the ghosts W = -1 and W = 0, second gap equals the C engine', ok)
chk('C engine rows present for n = 2..28 with the ghost pair as unique minimum (n = 29 OPEN: out of memory)', A['A2']['ghost_unique'] and [x['n'] for x in A['A2']['rows']] == list(range(2, 29)))
rng = random.Random(573); ok = True
for _ in range(3000):
    n = rng.randrange(4, 40); q = 8**n; g = [(-(8**j) * pow(9, -(j + 1), q)) % q for j in range(n)]
    a = rng.getrandbits(n); r = rng.randrange(n); b = (a & ((1 << r) - 1)) | ((~a) & (1 << r)) | (rng.getrandbits(n) >> (r + 1) << (r + 1))
    W = sum(g[j] for j in range(n) if a >> j & 1) % q; W2 = sum(g[j] for j in range(n) if b >> j & 1) % q; dd = (W - W2) % q
    ok &= (dd & -dd).bit_length() - 1 == 3*r
chk('valuation law v_2(W - W\') = 3r for words sharing exactly r leading switches (3000 random pairs, n < 40, fresh code)', ok)
deep = {}
for b in ('mitm84_571',):
    J = json.load(gzip.open(os.path.join(ROOT, b, 'raw', 'window_fr74.json.gz'), 'rt'))
    for d in J['deep']: deep[int(d['W'])] = d['fr']
ok = True
for K in range(74, 83):
    Ws = sorted(W for W, f in deep.items() if f >= K); gm = min(Ws[i + 1] - Ws[i] for i in range(len(Ws) - 1))
    ok &= str(gm) == A['A4'][str(K)]['gmin'] and len(Ws) == A['A4'][str(K)]['count']
chk('deep-start minimum gaps for K = 74..82 recomputed from the 571 window (exhaustive for free run >= 74 below 2^167)', ok)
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
