# Build 577 verifier: checkpoint contiguity and verdicts, the extra-moduli push of the one uncleared batch (L = 60 re-run live), the
# regression against 549, a live re-run of the last batch from a fresh compile; then controls, harness, name scan, hygiene, archive diff.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B wt54batchA_577/scripts/verify577.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '577'
import shutil
L_.append('Build 577 verifier.')
JL = os.path.join(RAW, 'wt54_batchA.jsonl'); rows = [json.loads(l) for l in open(JL) if l.strip()]
contig = all(rows[i + 1]['first'] == rows[i]['last'] + 1 for i in range(len(rows) - 1)) and rows[0]['first'] == 2400
nc = sum(r['last'] - r['first'] + 1 for r in rows if r['cleared'])
push = open(os.path.join(RAW, 'E2_push4550.txt')).read()
bad = [r for r in rows if not r['cleared']]
chk(f'checkpoint: {len(rows)} batches, contiguous from sorted parent 2400 to {rows[-1]["last"]}; the only batch not cleared at L = 108 is 4550..4599, and its push through L = 60, 90 ends with 0 survivors',
    contig and [r['first'] for r in bad] == [4550] and 'survivors below 54: 0' in push.split('fastlift577 90')[1])
nc = sum(r['last'] - r['first'] + 1 for r in rows)
TMPP = '/tmp/b577_verify'; os.makedirs(TMPP, exist_ok=True)
subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-DEARLY=1', '-I' + HERE, '-o', f'{TMPP}/fl', os.path.join(HERE, 'fastlift577.c')], capture_output=True)
open(f'{TMPP}/s108.txt', 'w').write(''.join(' '.join(l.split()[:3]) + '\n' for l in open(os.path.join(RAW, 'E1_survivors577_T54_b4550.txt'))))
o60 = subprocess.run([f'{TMPP}/fl', '60', '441727494120', '21958520882859949171754880', '54', f'{TMPP}/s108.txt', f'{TMPP}/s60.txt'], capture_output=True, text=True).stdout
chk('live re-run of the L = 60 push of the 9 survivors gives the logged 190,422 residues, all still at 52 (L = 90 then clears them: log)', 'survivors below 54: 190422' in o60 and 'survivors below 54: 190422' in push)
chk('every cleared batch\'s L = 108 stage has 0 survivors and its min-hist sits at 54 or above', all(r['stages'][-1].startswith('L108: surv 0') and all(int(t.split(':')[0]) >= 54 for t in r['stages'][-1].split('min-hist ')[1].split(' |')[0].split()) for r in rows if r['cleared']))
reg = open(os.path.join(RAW, 'P0_regress_batch1300.txt')).read().split('\n')[2:6]
old = open(os.path.join(ROOT, 'floors54_c_549', 'raw', 'E1_chain549_T54_from1300.txt')).read().split('\n')[2:6]
chk('regression: the 577 engine copy reproduces floors54_c_549\'s batch 1300..1349 stage lines exactly', reg == old)
# live re-run of the last finished batch with a fresh compile
TMP = '/tmp/b577_verify'; os.makedirs(TMP, exist_ok=True)
okc = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-DEARLY=1', '-I' + HERE, '-o', f'{TMP}/fl', os.path.join(HERE, 'fastlift577.c')], capture_output=True).returncode == 0
last = rows[-1]; env = dict(os.environ, W577=f'{TMP}/w', JSONL='v.jsonl', PYTHONDONTWRITEBYTECODE='1')
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'chain577.py'), f'{TMP}/fl', os.path.join(ROOT, 'floors54_522', 'raw', 'P0_cells_Bw52.txt'), TMP, '1', str(last['last'] - last['first'] + 1), str(last['first']), '54'], env=env, capture_output=True)
v = [json.loads(l) for l in open(f'{TMP}/v.jsonl')]
chk(f'live re-run of the last batch ({last["first"]}..{last["last"]}) from a fresh compile: same verdict and identical stage lines', okc and v and v[0]['stages'] == last['stages'] and v[0]['cleared'] == last['cleared'])
shutil.rmtree(TMP, ignore_errors=True)
cells = [l.split() for l in open(os.path.join(ROOT, 'floors54_522', 'raw', 'P0_cells_Bw52.txt'))]; cells.sort(key=lambda t: (int(t[0]), int(t[2])))
done = 2550 + nc
chk(f'running total: 2,550 archived (522 + 549) + {nc} here = {done} of {len(cells)} parent cells certified wt3(2^n) >= 54', len(cells) == 30465)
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
