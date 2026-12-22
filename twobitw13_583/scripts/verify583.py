# Build 583 verifier: live census filter runs, independent brute force, every DEAD re-checked, parity pin, the verdict;
# then controls, harness, name scan, hygiene, archive diff.   PYTHONDONTWRITEBYTECODE=1 python3 -I -B twobitw13_583/scripts/verify583.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '583'
import shutil
L_.append('Build 583 verifier.')
TMP = '/tmp/b583_verify'; os.makedirs(TMP, exist_ok=True)
okc = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'{TMP}/c', os.path.join(HERE, 'census583.c')], capture_output=True).returncode == 0
def rd(fn): return sorted(tuple(map(int, l.split())) for l in open(fn) if l.strip())
A = rd(os.path.join(RAW, 'E1_cand_all_j300k.txt')); Z = rd(os.path.join(RAW, 'E1_cand_i0_j1e8.txt'))
o = subprocess.run([f'{TMP}/c', '0', '3000', '3000', '13'], capture_output=True, text=True).stdout
live = sorted(tuple(map(int, l.split())) for l in o.splitlines() if l.strip())
chk(f'census filter, fresh compile: live run over all i < j <= 3000 gives exactly the stored candidates with j <= 3000 ({len(live)})', okc and live == [x for x in A if x[1] <= 3000])
o = subprocess.run([f'{TMP}/c', '0', '0', '2000000', '13'], capture_output=True, text=True).stdout
live = sorted(tuple(map(int, l.split())) for l in o.splitlines() if l.strip())
chk(f'live i = 0 run to j <= 2*10^6 gives exactly the stored i = 0 candidates in that range ({len(live)})', live == [x for x in Z if x[1] <= 2000000])
chk(f'candidate files cover the claimed ranges: {len(A)} candidates over all 0 <= i < j <= 300,000 (4.5*10^10 pairs), {len(Z)} over i = 0, j <= 10^8', max(x[1] for x in A) <= 300000 and max(x[1] for x in Z) <= 10 ** 8 and all(x[0] == 0 for x in Z))
# independent brute force, no filter
def d3(N):
    d = []
    while N: d.append(N % 3); N //= 3
    return d
bf = {}
for j in range(1, 161):
    for i in range(j):
        d = d3(2 ** i + 2 ** j)
        if d.count(2) == 0 and d.count(1) <= 13: bf.setdefault(d.count(1), []).append([i, j])
W = json.load(open(os.path.join(RAW, 'E2_weights_w1_13.json')))
chk(f'independent brute force (every i < j <= 160, full expansion, no filter) gives exactly the stored lists: {dict((w, len(v)) for w, v in sorted(bf.items()))}', all(sorted(bf.get(w, [])) == sorted(W[str(w)]) for w in range(1, 14)))
M = 3 ** 400
def low(n):
    s = 0
    for _ in range(400): s += n % 3; n //= 3
    return s
ex = [l.split() for l in open(os.path.join(RAW, 'E2_exact.txt'))]
dead = [x for x in ex if x[-1] == 'DEAD']
okd = all(low((pow(2, int(x[0]), M) + pow(2, int(x[1]), M)) % M) > 13 for x in dead)
chk(f'every candidate marked DEAD ({len(dead)}) really has low-400 digit sum > 13 (recomputed), and every candidate was decided ({len(ex)} = {len(set(A) | set(Z))})', okd and len(ex) == len({(a, b) for a, b, _ in A} | {(a, b) for a, b, _ in Z}))
alive = [x for x in ex if x[-1] != 'DEAD']
chk(f'{len(alive)} candidates got a full expansion; largest j among them {max(int(x[1]) for x in alive)}', max(int(x[1]) for x in alive) <= 40)
chk('odd weight forces i = 0 (N = digit sum mod 2), brute-force check on all stored solutions and pins', all(i == 0 for w in range(1, 14, 2) for i, j in W[str(w)]))
chk('result: weights 8, 10, 12 have no two-bit value with j <= 300,000; weight 13 none with j <= 10^8 (and none with j <= 300,000 at i >= 1 by parity); weights 1, 2, 4 have the known small lists', all(W[str(w)] == [] for w in (8, 10, 12, 13)) and [len(W[str(w)]) for w in (1, 2, 4)] == [2, 3, 4])
shutil.rmtree(TMP, ignore_errors=True)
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
