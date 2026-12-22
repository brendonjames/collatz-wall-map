# Build 580 verifier: engine regression and plant (fresh compile), convention check, mod 8 pin, live K = 10 stage B, brute force vs the K = 14 list,
# exact re-add of every solution, job coverage, 527's stage A; then controls, harness, name scan, hygiene, archive diff.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B threebitw4_580/scripts/verify580.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '580'
import shutil
L_.append('Build 580 verifier.')
TMP = '/tmp/b580_verify'; os.makedirs(TMP, exist_ok=True)
J = os.path.join(ROOT, 'nafpoly487', 'raw', 'E2_J3_residues.txt')
okc = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'{TMP}/sj', os.path.join(HERE, 'streamjoin580.c')], capture_output=True).returncode == 0
env = dict(os.environ, OMP_NUM_THREADS='4')
o = subprocess.run([f'{TMP}/sj', '12', J, '4', '0', '4', '/dev/null'], capture_output=True, text=True, env=env).stdout
chk('engine copy, fresh compile, no ET580 set: live K = 12 stage A reproduces 487 / 527 / 548 exactly (230,815,080 -> 3,362,414 -> 0)', okc and 'after 65537: 230815080; after 65537*641: 3362414; after 65537*641*6700417: 0;' in o)
pl = subprocess.run([f'{TMP}/sj', '10', J, '2', '0', '2', '/dev/null', '5', '8', '41', '100', '12', '14', '17'], capture_output=True, text=True, env=dict(env, ET580='8')).stdout
chk('plant mode is untouched by the change (ET580 is ignored in plant mode): 456\'s plant (5, 8, 41, 100 | 12, 14, 17) at K = 10 passes every lens, counts as 548', 'planted pair passes all three lenses: yes' in pl and 'after 65537: 3603783; after 65537*641: 52068; after 65537*641*6700417: 4;' in pl)
N3 = 65537 * 641 * 6700417
s = sorted({(pow(2, i, N3) + pow(2, j, N3) + pow(2, k, N3)) % N3 for i in range(64) for j in range(i, 64) for k in range(j, 64) if (i % 2 + j % 2 + k % 2) == 1})
chk('convention check: the lens-set generator of this build (i <= j <= k mod 64, exactly one odd) reproduces 487\'s 16,400 J3 residues exactly', s == sorted(int(x) for x in open(J)))
# pins: mod 8 (P = 4 mod 8 on each side) by brute force
chk('mod 8 pin: 3^odd + 3^even = 4 (mod 8) for every parity-legal pair, so P + Q = 0 (mod 8) and the small part must be 0 mod 8',
    all((pow(3, a, 8) + pow(3, c, 8)) % 8 == 4 for a in range(1, 64, 2) for c in range(0, 64, 2)))
# live run of the whole stage B at K = 10, and the brute force
r10 = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'run580.py'), '10', f'{TMP}/sj', f'{TMP}/o10', '4'], capture_output=True, text=True, env=env)
j10 = json.load(open(f'{TMP}/o10/E1_stageB_K10.json')); s10 = json.load(open(os.path.join(RAW, 'E1_stageB_K10.json')))
chk('live stage B at K = 10 from the fresh compile reproduces the stored K = 10 run (every job\'s lens counts and the solution list)', [(x['c65537'], x['c641'], x['c3']) for x in j10['jobs']] == [(x['c65537'], x['c641'], x['c3']) for x in s10['jobs']] and j10['solutions'] == s10['solutions'])
pw2 = {2 ** e: e for e in range(120)}; gen = set()
for a in range(1, 30, 2):
    for c in range(0, 30, 2):
        for b in range(1, 30, 2):
            for d in range(0, 30, 2):
                V = 3 ** a + 3 ** c + 3 ** b + 3 ** d
                for i in range(V.bit_length()):
                    for j in range(i, V.bit_length()):
                        r = V - 2 ** i - 2 ** j
                        if r > 0 and r in pw2 and pw2[r] >= j and (i % 2 + j % 2 + pw2[r] % 2) == 1:
                            pp = sorted([(a, c), (b, d)]); gen.add(pp[0] + pp[1] + (i, j, pw2[r]))
k14 = json.load(open(os.path.join(RAW, 'E1_stageB_K14.json'))); sol = set(tuple(x) for x in k14['solutions'])
chk(f'brute force over every trit exponent < 30 (all i, j, k): {len(gen)} solutions; the K = 14 stage B list ({len(sol)}) equals it exactly', gen == sol)
ok = all(3 ** x[0] + 3 ** x[1] + 3 ** x[2] + 3 ** x[3] == 2 ** x[4] + 2 ** x[5] + 2 ** x[6] and x[0] % 2 == 1 and x[2] % 2 == 1 and x[1] % 2 == 0 and x[3] % 2 == 0 and x[4] <= x[5] <= x[6] and (x[4] % 2 + x[5] % 2 + x[6] % 2) == 1 for x in sol)
chk(f'every listed solution re-added in big integers, shape and parity rules hold ({len(sol)})', ok)
jobs = k14['jobs']; s1 = [x for x in jobs if x['kind'] == 's1']; s2 = [x for x in jobs if x['kind'] == 's2']
chk(f'K = 14 coverage: {len(s1)} one-small-exponent jobs (m = 3..15) + {len(s2)} two-small jobs (i = j = 2 or 3 <= i <= j <= 15) + the brute-force box; every 0-mod-8 small part with an exponent below T = 16 is present',
    sorted(x['small'][0] for x in s1) == list(range(3, 16)) and sorted(tuple(x['small']) for x in s2) == sorted([(2, 2)] + [(i, j) for i in range(3, 16) for j in range(i, 16)]))
chk(f'K = 14: every three-lens survivor was decided exactly; exact hits in the joins: {sum(len(x["exact"]) for x in jobs)}; three-lens survivors {sum(x["c3"] for x in jobs)}; all solutions come from the box (s = 3): {len(k14["s3"])}',
    sum(len(x['exact']) for x in jobs) == 0 and set(tuple(x[0] + x[1]) for x in k14['s3']) == sol)
r527 = open(os.path.join(ROOT, 'threebitw4_k16_527', 'raw', 'E2_refine_K14.txt')).read()
chk('stage A at K = 14 is dead in the archive (527: 48 join survivors, 0 alive after the 480 wheel), so stage A + stage B cover the whole K = 14 window', 'join survivors 48 (48 distinct (a, c, b, d)); alive after the 480-wheel lenses: 0' in r527)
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
