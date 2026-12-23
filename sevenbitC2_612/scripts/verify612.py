# Build 612 verifier (verify611.py adapted: the ledger is 611's slices joined with this build's): engine identity + fresh compile, both pins re-derived by brute force mod 24 for all 136 slices, the slice ledger re-read
# (complete cell count, 0 states past 241 or every state killed by the teeth), a live re-run of slice 0, live planted identities; then
# controls, harness, name scan, hygiene.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B sevenbitC1_611/scripts/verify611.py
import os, sys, json, re, subprocess, shutil, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
BN = '612'; L_.append('Build 612 verifier.')
chk('sieve612.c is a byte copy of sevenbitw3_581/scripts/sieve581.c, plants612.py of plants611.py, stageC612.py equals stageC611.py below its first line', open(os.path.join(HERE, 'plants612.py')).read() == open(os.path.join(ROOT, 'sevenbitC1_611', 'scripts', 'plants611.py')).read() and open(os.path.join(HERE, 'stageC612.py')).read().split('\n')[1:] == open(os.path.join(ROOT, 'sevenbitC1_611', 'scripts', 'stageC611.py')).read().split('\n')[1:] and open(os.path.join(HERE, 'sieve612.c'), 'rb').read() == open(os.path.join(ROOT, 'sevenbitw3_581', 'scripts', 'sieve581.c'), 'rb').read())
SL = [(f, g) for f in range(1, 18) for g in range(f + 1, 18)]
chk('136 slices = all pairs 1 <= f < g <= 17', len(SL) == 136 and len(set(SL)) == 136)
# pins by brute force: free bits >= 18 contribute 2^x mod 24 = 16 (x even) or 8 (x odd); trits a >= 1 contribute 3 (odd) or 9 (even)
def pins(f, g):
    E = 1 + 2 ** f + 2 ** g; ok = set()
    for n in range(5):
        for o3 in range(4):
            if (E + n * 8 + (4 - n) * 16 - (3 * o3 + 9 * (3 - o3))) % 24 == 0: ok.add((n, o3))
    return ok
spec = __import__('importlib.util').util.spec_from_file_location('_s', os.path.join(HERE, 'stageC612.py'))
src = open(os.path.join(HERE, 'stageC612.py')).read()
ns = {'NF': 4}; exec(src[src.index('def mask_for'):src.index('def line')], ns)
good = True
for f, g in SL:
    P = pins(f, g); E = 1 + 2 ** f + 2 ** g; m = ns['mask_for'](f, g); cp = ns['cp_for'](E)
    ns_ok = {n for n, o in P}; o_ok = {o for n, o in P}
    good &= ns_ok == {n for n in range(5) if m >> n & 1} and all((o >= 2) == (cp == 1) for o in o_ok) and len(o_ok) == 1
chk('pins, brute force mod 24 on every slice: the free odd counts allowed are exactly the MASK, the odd-trit count is forced and matches the cell parity CP', good)
rows611 = [json.loads(l) for l in open(os.path.join(ROOT, 'sevenbitC1_611', 'raw', 'stageC.jsonl')) if l.strip()]
rows612 = [json.loads(l) for l in open(os.path.join(RAW, 'stageC.jsonl')) if l.strip()]
chk('611 ledger slices 0..17 and this build slices start at 18, no overlap', sorted(r['slice'] for r in rows611) == list(range(18)) and min(r['slice'] for r in rows612) == 18)
rows = rows611 + rows612
A_ = json.load(open(os.path.join(RAW, 'A.json')))
def judge(rows):
    if sorted(r['slice'] for r in rows) != list(range(len(rows))): return False
    for r in rows:
        f, g = SL[r['slice']]; E = 1 + 2 ** f + 2 ** g
        if (r['f'], r['g'], r['E']) != (f, g, E) or r['mask'] != ns['mask_for'](f, g) or r['cp'] != ns['cp_for'](E): return False
        j = r['job']; m = re.search(r'cells (\d+) nolog (\d+) .* states241 (\d+)', j)
        if not m or int(m.group(1)) != 536887296 or int(m.group(3)) != r['nstates'] or r['alive'] != 0 or any(s['alive'] for s in r['states']): return False
    return True
chk(f'ledger: slices 0..{len(rows) - 1} each once, right (f, g, E, MASK, CP), full cell count 536887296, 0 alive after the cheap teeth', judge(rows) and len(rows) == A_['slices_done'])
chk(f'A.json: done {A_["slices_done"]}, open {136 - A_["slices_done"]}', A_['slices_open'] == list(range(A_['slices_done'], 136)))
TMP = '/tmp/b612_verify'; os.makedirs(TMP, exist_ok=True)
okc = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'{TMP}/sieve', os.path.join(HERE, 'sieve612.c'), '-lm'], capture_output=True).returncode == 0
chk('fresh compile of sieve611.c', okc)
envo = dict(os.environ, OMP_NUM_THREADS='4')
r = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'stageC612.py'), f'{TMP}/sieve', f'{TMP}/re.jsonl', str(rows612[0]['slice']), str(rows612[0]['slice']), '1e9'], capture_output=True, text=True, env=envo)
re0 = [json.loads(l) for l in open(f'{TMP}/re.jsonl')] if os.path.exists(f'{TMP}/re.jsonl') else []
chk(f'live re-run of slice {rows612[0]["slice"]} (first of this build) from the fresh compile: identical JOB line and state list', bool(re0) and re0[0]['job'] == rows612[0]['job'] and re0[0]['states'] == rows612[0]['states'])
pl = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'plants612.py'), f'{TMP}/sieve', f'{TMP}/pl.txt'], capture_output=True, text=True, env=envo).stdout
chk('lethal control, live: 7/7 planted exact identities with four free bits come out of 241 with their own state; 7/7 die when E moves by 2^200', 'PLANTS ALIVE WITH THEIR OWN STATE: 7/7; NUDGED PLANTS DEAD: 7/7' in pl)
shutil.rmtree(TMP, ignore_errors=True)
f1 = [dict(r) for r in rows]; f1[0] = dict(f1[0], alive=1)
f2 = [dict(r) for r in rows]; f2[1] = dict(f2[1], job=f2[1]['job'].replace('cells 536887296', 'cells 536887295'))
f3 = rows[1:]
f4 = [dict(r) for r in rows]; f4[2] = dict(f4[2], mask=f4[2]['mask'] ^ 1)
chk('PLANT F1 (a slice marked alive) is caught', not judge(f1))
chk('PLANT F2 (one cell short in a slice) is caught', not judge(f2))
chk('PLANT F3 (slice 0 missing) is caught', not judge(f3))
chk('PLANT F4 (wrong MASK on a slice) is caught', not judge(f4))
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
