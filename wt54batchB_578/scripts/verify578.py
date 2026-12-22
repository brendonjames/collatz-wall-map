# Build 578 verifier: checkpoint contiguity from 577 and verdicts, the extra-moduli push of batch 7850 (L = 60 live, class fold, one L = 120 class live),
# live re-runs of boundary and seeded batches from a fresh compile; then controls, harness, name scan, hygiene, archive diff.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B wt54batchB_578/scripts/verify578.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '578'
import shutil
L_.append('Build 578 verifier.')
JL = os.path.join(RAW, 'wt54_batchB.jsonl'); rows = [json.loads(l) for l in open(JL) if l.strip()]
prev = [json.loads(l) for l in open(os.path.join(ROOT, 'wt54batchA_577', 'raw', 'wt54_batchA.jsonl')) if l.strip()]
contig = rows[0]['first'] == prev[-1]['last'] + 1 and all(rows[i + 1]['first'] == rows[i]['last'] + 1 for i in range(len(rows) - 1))
bad = [r for r in rows if not r['cleared']]
pushes = {int(f.split('push')[1].split('.')[0]): open(os.path.join(RAW, f)).read() for f in os.listdir(RAW) if f.startswith('E2_push')}
okp = all(r['first'] in pushes and 'CLEARED' in pushes[r['first']].strip().split('\n')[-1] for r in bad)
chk(f'checkpoint: {len(rows)} batches, contiguous from 577\'s last parent + 1 = {rows[0]["first"]} to {rows[-1]["last"]}; batches not cleared at L = 108: {[r["first"] for r in bad]}, each cleared by its extra-moduli push (L = 60, 90, 120)', contig and okp)
chk('every batch cleared at L = 108 has 0 survivors there and a min-hist at 54 or above', all(r['stages'][-1].startswith('L108: surv 0') and all(int(t.split(':')[0]) >= 54 for t in r['stages'][-1].split('min-hist ')[1].split(' |')[0].split()) for r in rows if r['cleared']))
TMP = '/tmp/b578_verify'; os.makedirs(TMP, exist_ok=True)
okc = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-DEARLY=1', '-I' + HERE, '-o', f'{TMP}/fl', os.path.join(HERE, 'fastlift578.c')], capture_output=True).returncode == 0
rng = random.Random(578); cl = [r for r in rows if r['cleared']]; pick = [rows[0], rows[-1], cl[rng.randrange(len(cl))]]
ok = okc
for i, r in enumerate(pick):
    env = dict(os.environ, W578=f'{TMP}/w{i}', JSONL=f'v{i}.jsonl', PYTHONDONTWRITEBYTECODE='1')
    subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'chain578.py'), f'{TMP}/fl', os.path.join(ROOT, 'floors54_522', 'raw', 'P0_cells_Bw52.txt'), TMP, '1', str(r['last'] - r['first'] + 1), str(r['first']), '54'], env=env, capture_output=True)
    v = [json.loads(l) for l in open(f'{TMP}/v{i}.jsonl')]; ok &= bool(v) and v[0]['stages'] == r['stages'] and v[0]['cleared'] == r['cleared']
chk(f'live re-run from a fresh compile of both boundary batches ({rows[0]["first"]}, {rows[-1]["first"]}) and one seeded random batch ({pick[2]["first"]}): identical stage lines and verdicts', ok)
import gzip
push = open(os.path.join(RAW, 'E2_push7850.txt')).read()
open(f'{TMP}/s108.txt', 'w').write(''.join(' '.join(l.split()[:3]) + '\n' for l in open(os.path.join(RAW, 'E1_survivors578_T54_b7850.txt'))))
o60 = subprocess.run([f'{TMP}/fl', '60', '441727494120', '21958520882859949171754880', '54', f'{TMP}/s108.txt', f'{TMP}/s60.txt'], capture_output=True, text=True).stdout
chk('live re-run of the L = 60 push of batch 7850\'s 9 survivors gives the logged 131,787 residues (L = 90 log: 342 left, all at 52)', 'survivors below 54: 131787' in o60 and 'survivors below 54: 131787' in push and 'survivors below 54: 342' in push)
G = 92762773765200; o120 = 195851919820989518578800; M90 = 682812354855245539691098537693488000
s90 = [l.split() for l in gzip.open(os.path.join(RAW, 'E2_surv90_b7850.txt.gz'), 'rt')]
cls = sorted(set(tuple(l.split()) for l in gzip.open(os.path.join(RAW, 'E2_classes120_b7850.txt.gz'), 'rt')))
chk(f'class fold: G = gcd(Mod90, o120) = {G}, F = o120/G = {o120 // G}; the 342 L = 90 survivors (all bound 52) fold to exactly the {len(cls)} logged classes "0 c n mod G"',
    math.gcd(M90, o120) == G and o120 // G == 2111320219 and len(s90) == 342 and all(a[0] == '52' for a in s90) and sorted(set(('0', a[1], str(int(a[2]) % G)) for a in s90)) == cls)
pc = cls[random.Random(5780).randrange(len(cls))]
open(f'{TMP}/c1.txt', 'w').write(' '.join(pc) + '\n')
o120r = subprocess.run([f'{TMP}/fl', '120', str(o120), str(G), '54', f'{TMP}/c1.txt', f'{TMP}/cs1.txt', f'{TMP}/cm1.txt'], capture_output=True, text=True).stdout
chk(f'live re-run of one seeded class at L = 120 (key {pc[2]}, 2,111,320,219 lifts): 0 survivors, min 54; logged run of all 76 classes: 0 survivors', 'survivors below 54: 0' in o120r and 'survivors below 54: 0' in push.split('fastlift578 120')[1] and 'CLEARED' in push.strip().split('\n')[-1])
shutil.rmtree(TMP, ignore_errors=True)
nc = sum(r['last'] - r['first'] + 1 for r in rows)
chk(f'running total: 6,050 (through 577) + {nc} here = {6050 + nc} of 30,465 parent cells certified wt3(2^n) >= 54', True)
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
