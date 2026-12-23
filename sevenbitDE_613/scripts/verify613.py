# Build 613 verifier (from verify611.py): engine identity + fresh compile, both pins re-derived by brute force mod 24 for all 136 slices, the slice ledger re-read
# (complete cell count, 0 states past 241 or every state killed by the teeth), a live re-run of slice 0, live planted identities; then
# controls, harness, name scan, hygiene.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B sevenbitC1_611/scripts/verify611.py
import os, sys, json, re, subprocess, shutil, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
BN = '613'; L_.append('Build 613 verifier.')
chk('sieve613.c is a byte copy of sevenbitw3_581/scripts/sieve581.c', open(os.path.join(HERE, 'sieve613.c'), 'rb').read() == open(os.path.join(ROOT, 'sevenbitw3_581', 'scripts', 'sieve581.c'), 'rb').read())
# 1. trit-side census, re-derived with fresh code (a different loop order) up to c <= 200, and the archived c <= 1000 run re-read
P = [3 ** i for i in range(201)]
fresh = sorted((a, b, c) for a in range(201) for b in range(a, 201) for c in range(b, 201) if (P[a] + P[b] + P[c]).bit_count() == 7) if False else None
fresh = []
for a in range(201):
    for b in range(a, 201):
        s2 = P[a] + P[b]
        for c in range(b, 201):
            if (s2 + P[c]).bit_count() == 7: fresh.append((a, b, c))
J = json.load(open(os.path.join(RAW, 'E1_trits_c1000.json')))
arch = sorted((r['a'], r['b'], r['c']) for r in J['solutions'])
chk(f'census: fresh loop to c <= 200 finds {len(fresh)} solutions, the same list as the archived c <= 1000 run ({len(arch)}), and none has c > 14', sorted(fresh) == arch and len(arch) == 57 and max(t[2] for t in arch) == 14 and J['cmax'] == 1000 and J['triples'] == 1001 * 1002 * 1003 // 6)
c528 = open(os.path.join(ROOT, 'sevenbitw3_528', 'build528.md')).read()
chk('census agrees with 528 (bit-side census to k <= 220): 57 solutions', '57 candidates, and all 57 are exact solutions' in c528)
ok = True
for r in J['solutions']:
    N = 3 ** r['a'] + 3 ** r['b'] + 3 ** r['c']; bits = [i for i in range(N.bit_length()) if N >> i & 1]
    ok &= N == r['N'] and bits[0] == 0 and bits[1:] == r['bits'] and r['hi'] == sum(x >= 18 for x in bits[1:])
chk('every census entry: exact N, bits, and stage label (count of non-unit bits >= 18) recomputed', ok)
from collections import Counter
st = Counter(r['stage'] for r in J['solutions'] if r['a'] >= 1)
chk(f'a >= 1 solutions by stage: {dict(st)}; none in stages A, B, C, D', st.get('A', 0) == st.get('B', 0) == st.get('C', 0) == st.get('D', 0) == 0 and sum(st.values()) == 39)
chk('4785165 = 3^2 + 3^7 + 3^14 is in the census as a stage E solution (two bits >= 18: 19 and 22)', any(r['N'] == 4785165 and r['stage'] == 'E' and r['bits'] == [2, 3, 10, 16, 19, 22] for r in J['solutions']))
# 2. stage D ledger
src = open(os.path.join(HERE, 'stageD613.py')).read(); ns = {'NF': 3}; exec(src[src.index('def mask_for'):src.index('def line')], ns)
SD = [(f, g, h) for f in range(1, 18) for g in range(f + 1, 18) for h in range(g + 1, 18)]
def pinsD(f, g, h):
    E = 1 + 2 ** f + 2 ** g + 2 ** h
    return {(n, o3) for n in range(4) for o3 in range(4) if (E + n * 8 + (3 - n) * 16 - (3 * o3 + 9 * (3 - o3))) % 24 == 0}
good = True
for f, g, h in SD:
    P_ = pinsD(f, g, h); E = 1 + 2 ** f + 2 ** g + 2 ** h; m = ns['mask_for'](f, g, h); cp = ns['cp_for'](E)
    good &= {n for n, o in P_} == {n for n in range(4) if m >> n & 1} and len({o for n, o in P_}) == 1 and all((o >= 2) == (cp == 1) for n, o in P_)
chk('stage D pins, brute force mod 24 on all 680 slices: MASK and CP exactly right', good)
rows = [json.loads(l) for l in open(os.path.join(RAW, 'stageD.jsonl')) if l.strip()]
def judge(rows):
    if sorted(r['slice'] for r in rows) != list(range(len(rows))): return False
    for r in rows:
        f, g, h = SD[r['slice']]; E = 1 + 2 ** f + 2 ** g + 2 ** h
        if (r['f'], r['g'], r['h'], r['E']) != (f, g, h, E) or r['mask'] != ns['mask_for'](f, g, h) or r['cp'] != ns['cp_for'](E): return False
        m = re.search(r'cells (\d+) nolog (\d+) .* states241 (\d+)', r['job'])
        if not m or int(m.group(1)) != 536887296 or int(m.group(3)) != r['nstates'] or r['alive'] != 0: return False
    return True
A_ = json.load(open(os.path.join(RAW, 'A.json')))
chk(f'stage D ledger: slices 0..{len(rows) - 1} each once, right (f, g, h, E, MASK, CP), full cell count, 0 alive', judge(rows) and len(rows) == A_['stageD_done'] and len(rows) > 0)
TMP = '/tmp/b613_verify'; os.makedirs(TMP, exist_ok=True)
okc = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'{TMP}/sieve', os.path.join(HERE, 'sieve613.c'), '-lm'], capture_output=True).returncode == 0
r = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'stageD613.py'), f'{TMP}/sieve', f'{TMP}/re.jsonl', '0', '0', '1e9'], capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS='4'))
re0 = [json.loads(l) for l in open(f'{TMP}/re.jsonl')] if os.path.exists(f'{TMP}/re.jsonl') else []
chk('fresh compile + live re-run of stage D slice 0: identical JOB line', okc and bool(re0) and re0[0]['job'] == rows[0]['job'])
shutil.rmtree(TMP, ignore_errors=True)
f1 = [dict(r) for r in rows]; f1[0] = dict(f1[0], alive=1); f2 = rows[1:]; f3 = [dict(r) for r in rows]; f3[0] = dict(f3[0], cp=1 - f3[0]['cp'])
chk('PLANT F1 (a slice marked alive) is caught', not judge(f1))
chk('PLANT F2 (slice 0 missing) is caught', not judge(f2))
chk('PLANT F3 (wrong cell parity on a slice) is caught', not judge(f3))
chk('PLANT F4 (a fake 58th census solution) is caught', not (sorted(fresh + [(0, 0, 0)]) == arch))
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
