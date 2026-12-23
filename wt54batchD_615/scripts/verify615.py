# Build 615 verifier (verify610.py adapted): checkpoint contiguity from 610 and verdicts, live re-runs of boundary and seeded
# batches from a fresh compile, planted faults on the checkpoint checker; then controls, harness, name scan, hygiene, archive diff.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B wt54batchD_615/scripts/verify615.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools, shutil, copy
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
BN = '615'
L_.append('Build 615 verifier.')
JL = os.path.join(RAW, 'wt54_batchD.jsonl'); rows = [json.loads(l) for l in open(JL) if l.strip()]
prev = [json.loads(l) for l in open(os.path.join(ROOT, 'wt54batchC_610', 'raw', 'wt54_batchC.jsonl')) if l.strip()]
def audit(rows):
    contig = rows[0]['first'] == prev[-1]['last'] + 1 and all(rows[i + 1]['first'] == rows[i]['last'] + 1 for i in range(len(rows) - 1))
    good = all(r['stages'][-1].startswith('L108: surv 0') and all(int(t.split(':')[0]) >= 54 for t in r['stages'][-1].split('min-hist ')[1].split(' |')[0].split()) for r in rows if r['cleared'])
    honest = all(r['cleared'] == r['stages'][-1].startswith('L108: surv 0') for r in rows)
    return contig and good and honest
bad = [r for r in rows if not r['cleared']]
chk(f'checkpoint: {len(rows)} batches, contiguous from 610\'s last parent + 1 = {rows[0]["first"]} to {rows[-1]["last"]}; each cleared batch has 0 survivors at L = 108 and a min-hist at 54 or above; batches not cleared: {[r["first"] for r in bad]} (OPEN)', audit(rows))
for b in bad:
    chk(f'open batch {b["first"]}: its L = 108 survivors are stored', os.path.exists(os.path.join(RAW, f'E1_survivors578_T54_b{b["first"]}.txt')))
# planted faults: the checker must refuse each tampered copy
f1 = copy.deepcopy(rows); f1[0]['first'] += 1
f2 = copy.deepcopy(rows); f2[-1]['stages'][-1] = 'L108: surv 3 | min-hist 52:3 54:60914 | classes scanned 6226'
f3 = copy.deepcopy(rows); f3[0]['stages'][-1] = f3[0]['stages'][-1].replace('min-hist 54:', 'min-hist 53:', 1)
f4 = copy.deepcopy(rows)
if len(f4) > 2: del f4[len(f4) // 2]
else: f4[0]['first'] -= 50
chk('planted faults: gap at the 610 seam, a faked clear with survivors left, a bound of 53 in a clear, a dropped middle batch: all 4 rejected', not any(audit(f) for f in (f1, f2, f3, f4)))
TMP = '/tmp/b615_verify'; os.makedirs(TMP, exist_ok=True)
okc = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-DEARLY=1', '-I' + HERE, '-o', f'{TMP}/fl', os.path.join(HERE, 'fastlift615.c')], capture_output=True).returncode == 0
rng = random.Random(615); pick = [rows[0], rows[-1]] if len(rows) > 1 else [rows[0]]
ok = okc
for i, r in enumerate(pick):
    env = dict(os.environ, W578=f'{TMP}/w{i}', JSONL=f'v{i}.jsonl', PYTHONDONTWRITEBYTECODE='1')
    subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'chain615.py'), f'{TMP}/fl', os.path.join(ROOT, 'floors54_522', 'raw', 'P0_cells_Bw52.txt'), TMP, '1', str(r['last'] - r['first'] + 1), str(r['first']), '54'], env=env, capture_output=True)
    shutil.rmtree(f'{TMP}/w{i}', ignore_errors=True)
    v = [json.loads(l) for l in open(f'{TMP}/v{i}.jsonl')]; ok &= bool(v) and v[0]['stages'] == r['stages'] and v[0]['cleared'] == r['cleared']
shutil.rmtree(TMP, ignore_errors=True)
chk(f'live re-run from a fresh compile of the boundary batches {[r["first"] for r in pick]}: identical stage lines and verdicts', ok)
nc = sum(r['last'] - r['first'] + 1 for r in rows if r['cleared'])
chk(f'running total: 10,300 (through 610) + {nc} here = {10300 + nc} of 30,465 parent cells certified wt3(2^n) >= 54', nc == 50 * (len(rows) - len(bad)))
import gzip
_G = 92762773765200
_s = sorted({(int(c), int(n) % _G) for b, c, n in (l.split() for l in gzip.open(os.path.join(ROOT, 'wt54batchC_610', 'raw', 'E2_surv90_b10050.txt.gz'), 'rt') if l.strip())})
_t = open(os.path.join(RAW, 'E2_push10050_L120_chunk0.txt')).read().split('\n== ')
_cl = [tuple(map(int, l.split()[1:])) for l in _t[1].split('\n')[1:] if l.strip()]; _mn = [int(x) for x in _t[2].split('\n')[1:] if x.strip()]
chk(f'side record, 610\'s open batch 10050: chunk 0 of the L = 120 push is exactly the first 49 of the {len(_s)} classes mod G folded from 610\'s stored L = 90 survivors, every class minimum is >= 54 and the log says 0 survivors; the other 343 classes stay OPEN',
    _cl == _s[:49] and len(_mn) == 49 and min(_mn) >= 54 and 'survivors below 54: 0' in _t[3] and len(_s) == 392)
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
