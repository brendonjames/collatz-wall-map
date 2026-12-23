# Build 603 verifier (big integers only): honest accounting of the PARTIAL K0 = 68 window W < 2^168, a four-way re-check of every archived corner
# (free run >= 76), the chunk-restricted 571 cross-check recounted independently, the archived records m_79..m_83 re-found exactly where their chunk
# was searched, the new free-run-85 witness and the shell-56 bound R_max(56) >= 29, planted faults; then controls, harness, name scan, hygiene.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B mitm86_603/scripts/verify603.py
import os, sys, json, gzip, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
BN = '603'
A = json.load(open(os.path.join(RAW, 'A.json'))); L_.append('Build 603 verifier (big integers only).')
def stepy(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freerun(y):
    k = 0
    while y % 4 == 3: y = stepy(y); k += 1
    return k
K0 = 68; n = 3*K0 - 3; M = 1 << n; G = [(-(8**t) * pow(9, -(t + 1), M)) % M for t in range(K0 - 1)]
Lh = K0 - 1 - min(30, (K0 - 1)//2)
def chunk(m): return (m & ((1 << Lh) - 1)) >> (Lh - 12)
def wword(W):
    w = W; word = 0; ok = True
    for j in range(K0 - 1):
        ok &= ((w + 1) & 7) <= 1
        if w & 1: word |= 1 << j
        w = w + ((w + 1) >> 3)
    return word, ok
Wn = json.load(gzip.open(os.path.join(RAW, 'window_fr76.json.gz'), 'rt')); BW = Wn['BW']
rng = A['A0']['ranges']; DONE = set(c for c0, c1 in rng for c in range(c0, c1))
chk(f'window W < 2^{BW}: {len(DONE)} of 4096 low chunks finished, ranges disjoint, "complete" flag = (all 4096 done) = {A["A0"]["complete"]}, 0 driver re-check failures',
    BW == 168 and sum(c1 - c0 for c0, c1 in rng) == len(DONE) and A['A0']['complete'] == (len(DONE) == 4096) and A['A0']['bad'] == 0)
ok = True; cnt = 0
for d in Wn['deep']:
    W = int(d['W']); y = int(d['y']); m = int(d['mask'], 16); cnt += 1
    ok &= y == 4*W - 5 and 0 < W < (1 << BW) and freerun(y) == d['fr'] >= 76
    ok &= sum(G[j] for j in range(K0 - 1) if m >> j & 1) % M == W
    wd, good = wword(W); ok &= good and wd == m and chunk(m) in DONE
chk(f'all {cnt} archived corners (free run >= 76): y = 4W - 5 inside the window, exact free run, cube membership of the mask, W-chart word = mask, chunk finished', ok and cnt == A['A1']['n'])
o571 = json.load(gzip.open(os.path.join(ROOT, 'mitm84_571', 'raw', 'window_fr74.json.gz'), 'rt'))
def cross(done, mine):
    a = sorted(int(d['W']) for d in o571['deep'] if d['fr'] >= 76 and chunk(int(d['mask'], 16)) in done)
    b = sorted(int(d['W']) for d in mine if int(d['W']) < (1 << 165))
    return a == b, len(a)
m2, n2 = cross(DONE, Wn['deep'])
chk(f'cross-check y < 2^167 on the finished chunks: the {n2} corners of mitm84_571 with free run >= 76 there are exactly this window\'s (independent recount; A.json agrees)', m2 and A['A2']['match'] and n2 == A['A2']['n571'])
ys = sorted((int(d['y']), d['fr']) for d in Wn['deep']); yset = {y for y, f in ys}
A561 = {79: 570406097452873351190171963131646762931478509563, 80: 2106999183731452544743782705174244712667483734007, 81: 9222966878337159340410297996690885118510250129403,
        82: 51406196110070767076770306265609019045852808910587, 83: 117598356414881206494106421505722877262546725046263}
ok = True; nin = 0
for K, a in A561.items():
    ch = chunk(wword((a + 5)//4)[0]) in DONE; nin += ch
    ok &= (a in yset) == ch and all(y >= a for y, f in ys if f >= K) and freerun(a) >= K
chk(f'archived m_79..m_83: each is re-found exactly when its chunk was searched ({nin} of 5 were), and no found start with free run >= K lies below it', ok)
y85 = min(y for y, f in ys if f >= 84); f85 = freerun(y85)
chk(f'new witness y = {y85}: exact free run {f85} >= 85, and 2^167 < y < 2^170 (mitm84_571 certified no free run >= 84 below 2^167)', f85 == 85 and 2**167 < y85 < 2**170)
chk('so 2^167 < m_84 <= m_85 <= y (A.json lists this y for K = 84 and K = 85)', A['A3']['best']['84'] == A['A3']['best']['85'] == str(y85) and A['A3']['Kmax'] == 85)
chk('y sits in the shell e = 56 ([2^165, 2^168)), so R_max(56) >= 85 - 56 = 29 > 26, the old four-shell plateau value; C(56) >= 85',
    8**55 <= y85 < 8**56 and A['A4']['56']['Rmax_lb'] == 29 and A['A4']['56']['C_lb'] == 85)
w = y85; res = ''
for i in range(86): res += str(w % 8); w = stepy(w) if w % 4 == 3 else w
chk('the 86 residues mod 8 along the walk are 3/7 for 85 steps, then not 3 mod 4 (re-walked here; equals A5)', all(c in '37' for c in res[:85]) and int(res[85]) % 4 != 3 and res == A['A5']['res'])
# planted faults: each must be caught by the same test that passes above
chk('PLANT 1: the witness moved by 8 (y + 8) no longer has free run 85', freerun(y85 + 8) != 85)
bad = dict(Wn['deep'][0]); bad['mask'] = hex(int(bad['mask'], 16) ^ (1 << 40)); W = int(bad['W']); m = int(bad['mask'], 16)
chk('PLANT 2: one flipped mask bit breaks cube membership and the W-chart word', sum(G[j] for j in range(K0 - 1) if m >> j & 1) % M != W and wword(W)[0] != m)
extra = next(chunk(int(d['mask'], 16)) for d in o571['deep'] if d['fr'] >= 76 and chunk(int(d['mask'], 16)) not in DONE)
chk(f'PLANT 3: claiming one more chunk ({extra}) as finished breaks the 571 cross-check', not cross(DONE | {extra}, Wn['deep'])[0])
wmin = min(int(e['W']) for e in Wn['deep'])
chk('PLANT 4: dropping one archived corner below 2^165 breaks the 571 cross-check', not cross(DONE, [d for d in Wn['deep'] if int(d['W']) != wmin])[0])
# ---------------- standard exit-gate tail (shared text across builds 565..603): controls C1-C4, harness, name scan, hygiene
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
