# Build 610 verifier (verify578.py adapted): checkpoint contiguity from 578 and verdicts,
# live re-runs of boundary and seeded batches from a fresh compile; then controls, harness, name scan, hygiene, archive diff.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B wt54batchC_610/scripts/verify610.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '610'
import shutil
L_.append('Build 610 verifier.')
JL = os.path.join(RAW, 'wt54_batchC.jsonl'); rows = [json.loads(l) for l in open(JL) if l.strip()]
prev = [json.loads(l) for l in open(os.path.join(ROOT, 'wt54batchB_578', 'raw', 'wt54_batchB.jsonl')) if l.strip()]
contig = rows[0]['first'] == prev[-1]['last'] + 1 and all(rows[i + 1]['first'] == rows[i]['last'] + 1 for i in range(len(rows) - 1))
bad = [r for r in rows if not r['cleared']]
pushes = {int(f.split('push')[1].split('.')[0]): open(os.path.join(RAW, f)).read() for f in os.listdir(RAW) if f.startswith('E2_push')}
cleared_push = [r['first'] for r in bad if r['first'] in pushes and 'CLEARED' in pushes[r['first']].strip().split('\n')[-1]]
open_push = [r['first'] for r in bad if r['first'] in pushes and 'OPEN here' in pushes[r['first']]]
okp = sorted(cleared_push + open_push) == sorted(r['first'] for r in bad)
chk(f'checkpoint: {len(rows)} batches, contiguous from 578\'s last parent + 1 = {rows[0]["first"]} to {rows[-1]["last"]}; batches not cleared at L = 108: {[r["first"] for r in bad]}, each cleared by its extra-moduli push or handed on OPEN with its push log', contig and okp)
chk('every batch cleared at L = 108 has 0 survivors there and a min-hist at 54 or above', all(r['stages'][-1].startswith('L108: surv 0') and all(int(t.split(':')[0]) >= 54 for t in r['stages'][-1].split('min-hist ')[1].split(' |')[0].split()) for r in rows if r['cleared']))
TMP = '/tmp/b610_verify'; os.makedirs(TMP, exist_ok=True)
okc = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-DEARLY=1', '-I' + HERE, '-o', f'{TMP}/fl', os.path.join(HERE, 'fastlift610.c')], capture_output=True).returncode == 0
rng = random.Random(610); cl = [r for r in rows if r['cleared']]; pick = [rows[0], rows[-1], cl[rng.randrange(len(cl))]]
ok = okc
for i, r in enumerate(pick):
    env = dict(os.environ, W578=f'{TMP}/w{i}', JSONL=f'v{i}.jsonl', PYTHONDONTWRITEBYTECODE='1')
    subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'chain610.py'), f'{TMP}/fl', os.path.join(ROOT, 'floors54_522', 'raw', 'P0_cells_Bw52.txt'), TMP, '1', str(r['last'] - r['first'] + 1), str(r['first']), '54'], env=env, capture_output=True)
    shutil.rmtree(f'{TMP}/w{i}', ignore_errors=True)
    v = [json.loads(l) for l in open(f'{TMP}/v{i}.jsonl')]; ok &= bool(v) and v[0]['stages'] == r['stages'] and v[0]['cleared'] == r['cleared']
shutil.rmtree(TMP, ignore_errors=True)
chk(f'live re-run from a fresh compile of both boundary batches ({rows[0]["first"]}, {rows[-1]["first"]}) and one seeded random batch ({pick[2]["first"]}): identical stage lines and verdicts', ok)
nc = sum(r['last'] - r['first'] + 1 for r in rows if r['cleared'] or r['first'] in cleared_push)
for f0 in open_push:
    sv = [tuple(map(int, l.split())) for l in open(os.path.join(RAW, f'E1_survivors578_T54_b{f0}.txt')) if l.strip()]
    tx = pushes[f0]; import gzip
    s90 = [tuple(map(int, l.split())) for l in gzip.open(os.path.join(RAW, f'E2_surv90_b{f0}.txt.gz'), 'rt') if l.strip()]
    G = math.gcd(682812354855245539691098537693488000, 195851919820989518578800)
    chk(f'open batch {f0}: {len(sv)} L = 108 survivors in one cell at bound 52; push log L60 -> L90 leaves {len(s90)} (= stored file), which fold to {len({(c, n % G) for b, c, n in s90})} classes mod G = {G}, as logged; handed on OPEN',
        len({c for b, c, n in sv}) == 1 and all(b == 52 for b, c, n in sv) and f'survivors below 54: {len(s90)}' in tx and f'fold to {len({(c, n % G) for b, c, n in s90})} classes mod G = gcd(Mod90, o120) = {G}' in tx
        and all(n < 682812354855245539691098537693488000 for b, c, n in s90) and 'DISCARDED' in tx)
chk(f'running total: 9,500 (through 578) + {nc} here = {9500 + nc} of 30,465 parent cells certified wt3(2^n) >= 54 (open batches {open_push} not counted)', nc == sum(r['last'] - r['first'] + 1 for r in rows) - 50 * len(open_push))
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
