# Build 571 verifier: completeness of the K0 = 68 window W < 2^165, a four-way big-integer re-check of every archived corner (free run >= 74),
# the 570 cross-check recounted independently, record minimality, C(e) and R_max(e) recomputed; then controls, harness, name scan, hygiene, archive diff.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B mitm84_571/scripts/verify571.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '571'
import gzip
A = json.load(open(os.path.join(RAW, 'A.json'))); L_.append('Build 571 verifier (big integers only).')
def stepy(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freerun(y):
    k = 0
    while y % 4 == 3: y = stepy(y); k += 1
    return k
K0 = 68; n = 3*K0 - 3; M = 1 << n; G = [(-(8**t) * pow(9, -(t + 1), M)) % M for t in range(K0 - 1)]
Wn = json.load(gzip.open(os.path.join(RAW, 'window_fr74.json.gz'), 'rt')); BW = Wn['BW']
chk(f'window W < 2^{BW} complete over all low-chunk ranges, 0 driver re-check failures', A['A0']['complete'] and A['A0']['bad'] == 0 and A['A0']['BW'] == BW)
ok = True; cnt = 0
for d in Wn['deep']:
    W = int(d['W']); y = int(d['y']); m = int(d['mask'], 16); cnt += 1
    ok &= y == 4*W - 5 and 0 < W < (1 << BW) and freerun(y) == d['fr'] >= 74
    ok &= sum(G[j] for j in range(K0 - 1) if m >> j & 1) % M == W
    w = W; word = 0
    for j in range(K0 - 1):
        ok &= ((w + 1) & 7) <= 1
        if w & 1: word |= 1 << j
        w = w + ((w + 1) >> 3)
    ok &= word == m
chk(f'all {cnt} archived corners (free run >= 74): y = 4W - 5 inside the window, exact free run, cube membership of the mask, W-chart word = mask', ok and cnt == A['A1']['n'])
old = json.load(gzip.open(os.path.join(ROOT, 'mitm82_570', 'raw', 'window_fr74.json.gz'), 'rt'))
o74 = sorted(int(d['W']) for d in old['deep']); n74 = sorted(int(d['W']) for d in Wn['deep'] if int(d['W']) < (1 << 162))
chk(f'cross-check y < 2^164: the {len(o74)} corners with free run >= 74 of mitm82_570 are exactly this window\'s (independent recount); 561 slice match in A.json',
    o74 == n74 and A['A2']['match'])
R = {int(k): int(v) for k, v in A['A3']['records'].items()}; ys = sorted((int(d['y']), d['fr']) for d in Wn['deep'])
ok = all(freerun(R[K]) >= K and R[K] == min(y for y, f in ys if f >= K) for K in R if K >= 74)
chk(f'records m_74..m_{max(R)}: each has free run >= K and is the least archived start with free run >= K', ok)
chk('m_79, m_80, m_81 re-derive the archive values', R.get(79) == 570406097452873351190171963131646762931478509563 and R.get(80) == 2106999183731452544743782705174244712667483734007 and R.get(81) == 9222966878337159340410297996690885118510250129403)
ok = True
for e, r in A['A4'].items():
    e = int(e); lo, hi = 8**(e - 1), 8**e
    ok &= r['C'] == max(f for y, f in ys if y < hi) and r['shell'] == max(f for y, f in ys if lo <= y < hi) and r['Rmax'] == r['shell'] - e
chk(f'C(e) and R_max(e) for e = {", ".join(A["A4"])} recomputed from the archived corners', ok and len(A['A4']) >= 2)
chk('R_max(54) = 26 and C(54) = 80 re-derive the mitm82_570 values', A['A4']['54']['Rmax'] == 26 and A['A4']['54']['C'] == 80)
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
