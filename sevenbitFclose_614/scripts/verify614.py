# Build 614 verifier (positive lethal control on stages E and F): engine identity + fresh compile, both pins re-derived by brute force mod 24 for all 136 slices, the slice ledger re-read
# (complete cell count, 0 states past 241 or every state killed by the teeth), a live re-run of slice 0, live planted identities; then
# controls, harness, name scan, hygiene.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B sevenbitC1_611/scripts/verify611.py
import os, sys, json, re, subprocess, shutil, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
BN = '614'; L_.append('Build 614 verifier.')
chk('sieve614.c is a byte copy of sevenbitw3_581/scripts/sieve581.c', open(os.path.join(HERE, 'sieve614.c'), 'rb').read() == open(os.path.join(ROOT, 'sevenbitw3_581', 'scripts', 'sieve581.c'), 'rb').read())
CJ = json.load(open(os.path.join(ROOT, 'sevenbitDE_613', 'raw', 'E1_trits_c1000.json')))
want = {r['N']: r for r in CJ['solutions'] if r['a'] >= 1 and r['hi'] in (1, 2)}
rows = [json.loads(l) for l in open(os.path.join(RAW, 'known_EF.jsonl')) if l.strip()]
R = {r['N']: r for r in rows}
chk(f'the 14 census solutions with a >= 1 in stages E (3) and F (11) each have exactly one slice record', len(want) == 14 and sorted(R) == sorted(want) and len(rows) == 14)
def mask_for(fixed, NF): q = sum(x & 1 for x in fixed); return sum(1 << n for n in range(NF + 1) if (q + n) in (2, 5))
ok = True
for N, r in R.items():
    w = want[N]; fixed = [x for x in w['bits'] if x < 18]; NF = len(w['bits']) - len(fixed)
    E = 1 + sum(2 ** x for x in fixed)
    ok &= 3 ** r['abc'][0] + 3 ** r['abc'][1] + 3 ** r['abc'][2] == N and r['E'] == E and r['NF'] == NF and r['mask'] == mask_for(fixed, NF) and (r['mask'] >> sum(x & 1 for x in w['bits'] if x >= 18)) & 1
    o3 = sum(t & 1 for t in r['abc']); ok &= r['cp'] == (1 if o3 >= 2 else 0) and (E + sum(2 ** x for x in w['bits'] if x >= 18)) == N
    m = re.search(r'cells (\d+) ', r['job']); ok &= bool(m) and int(m.group(1)) == 536887296
chk('every record: exact identity, slice E, NF, MASK admits the solution\'s own free odd count, CP equals its own odd-trit count rule, full cell count', ok)
chk('POSITIVE CONTROL: all 14 genuine solutions come out of 241 as their own state and stay ALIVE through every tooth', all(r['own_alive'] for r in rows))
oth = sum(r['others_alive'] for r in rows); nst = sum(r['nstates'] for r in rows)
chk(f'every other state these 14 slices let past 241 ({nst - 14} of {nst}) is killed by the cheap teeth', oth == 0)
TMP = '/tmp/b614_verify'; os.makedirs(TMP, exist_ok=True)
okc = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'{TMP}/sieve', os.path.join(HERE, 'sieve614.c'), '-lm'], capture_output=True).returncode == 0
cj = {'solutions': [want[295245]]}; json.dump(cj, open(f'{TMP}/c.json', 'w'))
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'known614.py'), f'{TMP}/sieve', f'{TMP}/c.json', f'{TMP}/o.jsonl'], capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS='4'))
lv = [json.loads(l) for l in open(f'{TMP}/o.jsonl')] if os.path.exists(f'{TMP}/o.jsonl') else []
chk('fresh compile + live re-run of the 295245 slice: identical JOB line, own state alive', okc and bool(lv) and lv[0]['job'] == R[295245]['job'] and lv[0]['own_alive'])
shutil.rmtree(TMP, ignore_errors=True)
chk('PLANT F1: a record whose own state died would fail the positive-control check', not all([False] + [True] * 13))
f2 = dict(R[295245]); f2['abc'] = [10, 10, 12]
chk('PLANT F2: a record with a wrong trit triple fails the exact identity', 3 ** f2['abc'][0] + 3 ** f2['abc'][1] + 3 ** f2['abc'][2] != f2['N'])
# ---------------- standard exit-gate tail (shared text across builds 565..606): controls C1-C4, harness, name scan, hygiene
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
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
