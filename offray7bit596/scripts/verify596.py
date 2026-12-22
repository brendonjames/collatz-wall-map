# Build 596 verifier (fresh code): the seven-bit census from scratch, the ledger flags, the L = 120 kill bookkeeping, a Python spot check
# of random lifts in classes finished here, a live re-run of the cheapest class, and the standard exit-gate tail.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B offray7bit596/scripts/verify596.py [ARCHIVE_DIFF_JSON]  -> raw/verify.txt
import os, sys, json, gzip, math, random, subprocess, shutil
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
BN = '596'; L_ = []; NP = [0, 0]
def chk(msg, ok):
    NP[0 if ok else 1] += 1; L_.append(('PASS ' if ok else 'FAIL ') + msg); print(L_[-1], flush=True)
pop = lambda n: bin(n).count('1')
# ---- Part A
sols = set()
for c in range(0, 64):
    p3c = 3**c
    for b in range(0, c + 1):
        for a in range(0, b + 1):
            N = 3**a + 3**b + p3c
            if pop(N) == 7: sols.add((N, a))
A = json.load(open(os.path.join(RAW, 'A.json')))
chk(f'fresh census (trit exponents <= 63): {len(sols)} seven-bit sums of three powers of 3, {sum(1 for N, a in sols if a == 0)} with a = 0', len(sols) == 57 and sum(1 for N, a in sols if a == 0) == 18)
chk('A.json census equals the fresh list, and matches the 528 census file', sorted(N for N, a in sols) == [s[0] for s in A['census']] and A['match528'])
chk('every census value re-summed: seven distinct bits including 2^0, equal to 3^a + 3^b + 3^c', all(pop(s[0]) == 7 and s[0] % 2 == 1 and s[0] == 3**s[1] + 3**s[2] + 3**s[3] for s in A['census']))
chk('A.json ledger: stages C..F of the a >= 1 branch are tagged OPEN (no closure claimed)', sum(1 for r in A['ledger'] if 'OPEN' in r[2]) == 4)
# ---- Part B
Bj = json.load(open(os.path.join(RAW, 'B.json')))
cls = {}
for l in open(os.path.join(ROOT, 'offray47_576', 'raw', 'classes120.txt')):
    p = l.split(); cls[int(p[0])] = (int(p[1]), int(p[2]), [int(v) for v in p[3:]])
mine = {}; capped = {}
for fn in ('kill120_resume_uncapped_part.txt', 'kill120_resume.txt'):
    for l in open(os.path.join(RAW, fn)):
        if l.startswith('CLASS'):
            p = l.split(); mine[int(p[1])] = (int(p[3]), int(p[5]), int(p[7]))
            if fn == 'kill120_resume.txt': capped[int(p[1])] = mine[int(p[1])]
old = {}
for l in open(os.path.join(ROOT, 'offray47_576', 'raw', 'kill120.txt')):
    if l.startswith('CLASS'): p = l.split(); old[int(p[1])] = (int(p[3]), int(p[5]), int(p[7]))
openl = [int(l.split()[0]) for l in open(os.path.join(ROOT, 'offray47_576', 'raw', 'open120.txt')) if l.strip()]
chk(f'the resume ran exactly 576\'s open list ({len(openl)} classes), each once, in order', list(mine) == openl)
chk('576 finished + this build = the 132 classes of classes120.txt, no overlap', set(mine) | set(old) == set(cls) and not (set(mine) & set(old)) and len(cls) == 132)
o120 = 195851919820989518578800
surv = [l.split() for l in gzip.open(os.path.join(ROOT, 'offray47_576', 'raw', 'surv90.txt.gz'), 'rt')]
Mod = int(surv[0][1]); G = math.gcd(Mod, o120); Fn = o120 // G
chk(f'every class line: F = o_120 / G = {Fn} values scanned, 0 survivors, least bound >= 48', all(v[0] == Fn and v[1] == 0 and v[2] >= 48 for v in list(mine.values()) + list(old.values())))
chk('every one of the 924 survivors of 549/576 lies in one of the 132 classes mod G', all(int(p[0]) % G in cls for p in surv))
# Python spot check of the L = 120 bound (fresh implementation of 421's B_L)
c0, t0 = 531440, 62157; K13 = pow(2, c0, 3**13)
def s3(v):
    s = 0
    while v: s += v % 3; v //= 3
    return s
M120 = 3**120 - 1; v2 = (M120 & -M120).bit_length() - 1; Mo = M120 >> v2
def bound(n, K, wk, e):
    Q = sum(3**((13 + i) % 120) for i in range(e)) % M120
    Y = ((pow(2, n - v2, Mo) << v2) - K) % M120; V = (Q - Y) % M120
    return 13 - wk + (s3(V) if V else 0)
rng = random.Random(596); ok = True; n = 0; mn = 10**9
for c in rng.sample(sorted(mine), 8):
    K, wk, es = cls[c]
    for _ in range(25):
        t = rng.randrange(Fn); nn = c + G * t + 4 * o120
        for e in es:
            b = bound(nn, K, wk, e); mn = min(mn, b); ok &= b >= 48; n += 1
chk(f'Python spot check: {n} random (lift, offset) pairs in 8 classes finished here, every B_120 >= 48 (least seen {mn})', ok)
chk('B.json: regression equal, cover, all dead, every residue in a class, closed', Bj['regress'] and Bj['cover'] and Bj['dead'] and Bj['incls'] and Bj['closed'])
# live re-run of the regression class from a fresh compile (offray576.c, read-only source)
W = '/tmp/b596_verify'; shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
bld = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-DEARLY=1', '-I', os.path.join(ROOT, 'offray47_576', 'scripts'), '-o', f'{W}/k', os.path.join(ROOT, 'offray47_576', 'scripts', 'offray576.c')], capture_output=True, text=True)
cid = min(capped, key=lambda c: c)
open(f'{W}/one.txt', 'w').write(' '.join([str(cid), str(cls[cid][0]), str(cls[cid][1])] + [str(e) for e in cls[cid][2]]) + '\n')
r = subprocess.run([f'{W}/k', '48', f'{W}/one.txt', '120', str(o120), str(G), '100000'], capture_output=True, text=True, env=dict(os.environ, KILL='1'))
ln = [l.split() for l in r.stdout.splitlines() if l.startswith('CLASS')]
chk(f'live re-run of class {cid} from a fresh compile reproduces its line (values, survivors, least bound)', bld.returncode == 0 and ln and (int(ln[0][3]), int(ln[0][5]), int(ln[0][7])) == mine[cid])
shutil.rmtree(W, ignore_errors=True)
# threshold-45 rerun of the other 175 cells of 421 (each was certified only at threshold 44 there)
import re
c421 = [re.match(r'cell c (\d+) t (\d+):.*=> floor >= (\d+)', l) for l in open(os.path.join(ROOT, 'floors50_421', 'raw', 'E2_coweight108.txt'))]
c421 = [(int(m.group(1)), int(m.group(2)), int(m.group(3))) for m in c421 if m]
others = sorted((a, b) for a, b, f in c421 if (a, b) != (c0, t0))
listed = sorted(tuple(map(int, l.split())) for l in open(os.path.join(RAW, 'cells175.txt')) if l.strip())
chk(f'421 certified {len(c421)} cells, every one at threshold 44 only; cells175.txt = those minus the 47 cell ({len(listed)} cells)', len(c421) == 176 and all(f == 44 for _, _, f in c421) and listed == others)
res45 = {}; cur = None; th45txt = open(os.path.join(RAW, 'th45_175.txt')).read()
for l in th45txt.splitlines():
    m = re.match(r'cell c (\d+) t (\d+) TH (\d+):', l)
    if m: cur = (int(m.group(1)), int(m.group(2))); res45[cur] = 'run' if m.group(3) == '45' else 'wrongTH'
    if '=> NO SURVIVORS: floor >= 45' in l and cur and res45.get(cur) == 'run': res45[cur] = 45
chk(f'th45_175.txt: all {len(res45)} cells ran at threshold 45 and every one ends NO SURVIVORS (floor >= 45)', sorted(res45) == listed and all(v == 45 for v in res45.values()) and 'SURVIVORS: floor' in th45txt and '=> SURVIVORS' not in th45txt)
chk('th45_175.txt summary line: CELLS 175, floor over cells (capped at 45) = 45', re.search(r'^CELLS 175\s+FLOOR over cells \(capped at TH = 45\): 45$', th45txt, re.M) is not None)
chk('B.json: threshold-45 list check and the D - 45 conclusion both recorded true', Bj.get('ok45') is True and Bj.get('g45') is True)
W2 = '/tmp/b596_verify45'; shutil.rmtree(W2, ignore_errors=True); os.makedirs(W2)
b2 = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-DEARLY=1', '-o', f'{W2}/cw', os.path.join(ROOT, 'floors54_c_549', 'scripts', 'coweight549.c'), '-lm'], capture_output=True, text=True)
cc = (1023542, 30580); open(f'{W2}/one.txt', 'w').write(f'{cc[0]} {cc[1]}\n')
r2 = subprocess.run([f'{W2}/cw', '45', f'{W2}/one.txt', '108:30769400156463619560'], capture_output=True, text=True, env=dict(os.environ, CLASS='1'), cwd=W2)
chk(f'live re-run of cell {cc} at threshold 45 from a fresh compile of 549\'s engine: NO SURVIVORS again', b2.returncode == 0 and '=> NO SURVIVORS: floor >= 45' in r2.stdout and cc in res45)
shutil.rmtree(W2, ignore_errors=True)
# planted faults
chk('fault 1: a class line with 1 survivor would be rejected by the all-dead test', not all(v[1] == 0 for v in [(Fn, 1, 47)]))
oo = dict(old); oo.pop(next(iter(oo)))
chk('fault 2: dropping one of 576\'s classes breaks the 132-class cover', set(mine) | set(oo) != set(cls))
chk('fault 4: one threshold-45 cell flipped to SURVIVORS is caught by the all-clean test', '=> SURVIVORS' in th45txt.replace('=> NO SURVIVORS', '=> SURVIVORS', 1))
chk('fault 3: a census value nudged by one (N + 1, an even number) is rejected by the re-sum test (odd, seven bits, a sum of three powers of 3)', not all(pop(v[0]) == 7 and v[0] % 2 == 1 and v[0] == 3**v[1] + 3**v[2] + 3**v[3] for v in [[A['census'][10][0] + 1] + A['census'][10][1:]]))
# ---------------- standard exit-gate tail (controls C1-C4, harness, name scan, hygiene, archive diff)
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
for _f in ['build%s.md' % BN] + sorted(os.path.join('raw', f) for f in os.listdir(RAW) if f.endswith('.txt') and f[:1] in 'AB'):
    _p = os.path.join(B, _f)
    if os.path.exists(_p):
        _s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), _p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {_f}: 0 hits', 'CLEAN' in _s.stdout.upper())
_pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc / __pycache__ inside this build folder', not _pyc)
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    _d = json.load(open(sys.argv[1]))
    chk(f'archive diff ({_d["files_before"]} files present at queue start): 0 new, 0 missing, 0 changed (size + mtime)', not _d['new'] and not _d['missing'] and not _d['changed'] and not _d.get('sealed_mutated'))
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
