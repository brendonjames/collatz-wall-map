# Build 624 verifier: the widened engine (one marked change), the five slice lines (exact D, the divisor, no primitive cycle),
# live controls through BOTH routes (plain and forced divisor) from a fresh compile, a live (5, 63, 27)-style check of the divisor route
# on a mid-size slice against the plain route, planted faults; then the standard tail.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B cyclesL66_624/scripts/verify624.py
import os, sys, re, json, subprocess, shutil
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
BN = '624'; L_.append('Build 624 verifier.')
rd = lambda *p: open(os.path.join(*p)).read() if os.path.exists(os.path.join(*p)) else ''
src = rd(HERE, 'mitm624.c'); old = rd(ROOT, 'cyclesL64_589', 'scripts', 'mitm589.c')
body_new = src[src.index('#include'):]; body_old = old[old.index('#include'):]
i0 = body_old.index('u128 D = two > mU'); j0 = body_old.index('MOD = (u64)D;')
i1 = body_new.index('u128 D = two > mU'); j1 = body_new.index('MOD = (u64)D;')
chk('mitm624.c = 589\'s mitm589.c outside its header and the one marked |D| block (the divisor route)',
    body_new[:i1] == body_old[:i0] and body_new[j1:] == body_old[j0:] and 'MITM_FORCEDIV' in body_new[i1:j1])
def parse(text):
    out = {}
    for m in re.finditer(r'^m=(\d+) L=(\d+) U=(\d+) D=([+-]\d+) side .*?words with D \| N: (\d+); cycles (\[.*?\]); primitive \(period L\): (\d+); (?:searched mod \|D\|/(\d+), filter hits dropped (\d+); )?passes', text, re.M):
        out[(int(m[1]), int(m[2]), int(m[3]))] = dict(D=int(m[4]), words=int(m[5]), cycles=m[6], prim=int(m[7]), p=int(m[8]) if m[8] else None, fh=int(m[9]) if m[9] else None)
    return out
S = parse(rd(RAW, 'E2_cycles_L63_64.txt'))
WANT = [(5, 63, 28), (3, 64, 40), (3, 64, 41), (5, 64, 27), (5, 64, 28)]
def audit(S):
    ok = True
    for k in S:
        m, L, U = k; D = 2 ** L - m ** U; s = S[k]
        ok &= s['D'] == D and s['prim'] == 0 and s['words'] == 0 and s['cycles'] == '[]'
        ok &= (abs(D) >= 2 ** 63) == (s['p'] is not None)
        if s['p'] is not None: ok &= abs(D) % s['p'] == 0 and abs(D) // s['p'] < 2 ** 63 and all(s['p'] % q for q in range(2, int(s['p'] ** 0.5) + 1))
    return ok
done = [k for k in WANT if k in S]
chk(f'{len(done)} of the 5 slices ran ({done}); every D exact, the divisor route used exactly when |D| >= 2^63 with a prime p | D bringing |D|/p under 2^63; 0 words with D | N, 0 cycles, 0 primitive', audit(S) and len(done) >= 1)
chk(f'with 589 (L = 61..63, 11 slices): primitive cycles of 3x+1 and 5x+1 ruled out for every L <= 63' + (' (the (5, 63, 28) slice is now in)' if (5, 63, 28) in S else ' -- (5, 63, 28) still OPEN') + f'; L = 64: {sum(1 for k in done if k[1] == 64)} of 4 slices', audit(S))
W = '/tmp/b624_verify'; shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
b = subprocess.run(['gcc', '-O2', '-o', f'{W}/mitm', os.path.join(HERE, 'mitm624.c')], capture_output=True, text=True)
env0 = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); envF = dict(env0, MITM_FORCEDIV='1')
run = lambda a, e: subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'cycles624.py'), f'{W}/mitm'] + a + ['500'], capture_output=True, text=True, timeout=600, env=e).stdout
c1, c2, c1f, c2f = run(['3', '11', '7'], env0), run(['5', '7', '3'], env0), run(['3', '11', '7'], envF), run(['5', '7', '3'], envF)
chk('live controls, plain route: the -17 cycle of 3x+1 on (11, 7) and the 13 and 17 cycles of 5x+1 on (7, 3)', b.returncode == 0 and 'cycles [(-17, 11)]' in c1 and 'cycles [(13, 7), (17, 7)]' in c2)
chk('live controls, forced divisor route (MITM_FORCEDIV): the same cycles come back after the filter hits are dropped', 'cycles [(-17, 11)]' in c1f and 'cycles [(13, 7), (17, 7)]' in c2f and 'filter hits dropped' in c1f)
p1, p2 = parse(run(['5', '35', '15'], env0)), parse(run(['5', '35', '15'], envF))
chk('live: on (5x+1, 35, 15) (the 13 and 17 cycles wound five times) the divisor route and the plain route agree on every word and cycle', p1 and p2 and p1[(5, 35, 15)]['words'] == p2[(5, 35, 15)]['words'] > 0 and p1[(5, 35, 15)]['cycles'] == p2[(5, 35, 15)]['cycles'])
shutil.rmtree(W, ignore_errors=True)
import copy
f1 = copy.deepcopy(S); k0 = next(iter(f1)); f1[k0]['prim'] = 1
f2 = copy.deepcopy(S); f2[k0]['D'] += 2
f3 = copy.deepcopy(S); k1 = next((k for k in f3 if f3[k]['p']), k0); f3[k1]['p'] = None
chk('planted faults: a slice with one primitive cycle, a wrong D, a big slice claiming the plain route: all 3 rejected', not any(audit(f) for f in (f1, f2, f3)))
# ---------------- standard exit-gate tail (shared text across builds 565..623): controls C1-C4, harness, name scan, hygiene, archive diff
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
