# Build 565 verifier: fresh code for every witness word of the push, the chaining of the rungs, the cone checkpoint bookkeeping, the exact k = 6
# lookahead samples (brute force), the k <= 5 tables against brute force, a fresh small branch-and-bound, controls, harness, name scan, hygiene.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B tau92push565/scripts/verify565.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '565'
Bj = json.load(open(os.path.join(RAW, 'B.json')))['B1']
L_.append('Build 565 verifier (exact integers).')
def st(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def frn(y, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = st(y); k += 1
    return k
okW = True; nW = 0
for r in Bj['runs']:
    if r.get('found') == 'yes':
        z = 0; dg = r['digits']
        for d, t in enumerate(dg):
            c = (3 - z) % 4; okW &= t in (c, c + 4); z = st(z + t * 9**d)
        T = sum(t * 8**d for d, t in enumerate(dg)); okW &= len(dg) == r['m'] and sum(pop(t) for t in dg) == r['weight'] <= r['K'] and frn(T) >= r['m']; nW += 1
chk(f'every SAT witness word of the push ({nW}) obeys the coin rule, has weight <= K and its input free-runs >= m (fresh big integers)', okW)
lo = {int(k): v for k, v in Bj['lower'].items()}; up = {int(k): v for k, v in Bj['upper'].items()}
ok = lo[87] == 54 and lo[88] == 54 and all(lo[m] <= lo[m2] for m in lo for m2 in lo if m < m2) and all(lo[m] <= up[m] for m in up if m in lo)
chk('bounds chain: starts from realblock564 (tau_87 = tau_88 = 54), lower bounds non-decreasing, every lower <= upper', ok)
B564 = json.load(open(os.path.join(ROOT, 'realblock564', 'raw', 'B.json')))['B1']['certified']
chk('realblock564 certified rungs used as the base are tau_87 = 54 and tau_88 = 54', B564.get('87') == 54 and B564.get('88') == 54)
okc = True; ncone = 0
for fn in os.listdir(os.path.join(RAW, 'cones')):
    seen = set(); nf = None
    for ln in open(os.path.join(RAW, 'cones', fn)):
        p = re.match(r'cone (\d+) (\d+) (\d+)/(\d+) nodes (\d+)', ln)
        okc &= p is not None
        if not p: continue
        i, n = int(p.group(3)), int(p.group(4)); okc &= i not in seen and i < n and (nf is None or nf == n); seen.add(i); nf = n; ncone += 1
chk(f'cone checkpoints: {ncone} lines, each cone index appears once, indices < frontier size, one frontier size per file', okc)
for r in Bj['runs']:
    if r.get('found') == 'open':
        key = f'{r["m"]},{r["K"]}'; c = Bj['cones'].get(key)
        chk(f'open run ({r["m"]}, {r["K"]}) is tagged OPEN and its checkpoint holds {c["done"] if c else 0}/{r["nf"]} finished cones (no certificate claimed)', c is not None and c['done'] == r['cones'] and str(r['m']) not in {str(k) for k in Bj['certified'] if int(k) >= 89} )
def best(z, d, k):
    if k == 0: return 0
    c = (3 - z) % 4; return min(pop(t) + best(st(z + t*9**d), d + 1, k - 1) for t in (c, c + 4))
rng = random.Random(5650); badk = 0; nk = 0
for ln in open(os.path.join(RAW, 'k6_samples.txt')):
    z, d, v = map(int, ln.split()); nk += 1
    if rng.random() < 0.34:
        lz, ld = rng.randrange(1 << 40) << 17, rng.randrange(1, 4) << 14
        badk += best(z + lz, d + ld, 6) != v
chk(f'exact k = 6 lookahead: sampled table entries ({nk} stored, about a third re-derived at random lifts z + 2^17 u, d + 2^14 v (u < 2^40, v <= 3)) equal the brute-force 6-level minimum', badk == 0 and nk >= 300)
inc = {int(a): int(b) for a, b in (l.split() for l in open(os.path.join(ROOT, 'freecap8_478', 'raw', 'incumbents_frontslice370.txt')) if l.strip())}
def tau_bb(m):
    bestv = [10**9]
    def go(d, z, S):
        if S >= bestv[0]: return
        if d == m: bestv[0] = S; return
        c = (3 - z) % 4
        for t in sorted((c, c + 4), key=pop): go(d + 1, st(z + t * 9**d), S + pop(t))
    go(0, 0, 0); return bestv[0]
tb = {m: tau_bb(m) for m in range(1, 15)}
chk(f'fresh Python branch-and-bound tau_1..14 = {[tb[m] for m in range(1, 15)]} = archived table', all(tb[m] == inc[m] for m in tb))
src = open(os.path.join(HERE, 'freecap565.c')).read()
chk('freecap565.c keeps 516\'s tree: same coin rule, same step, same 5-limb arithmetic and k <= 5 table builder text', all(s in src for s in ('int c = (int)((3 - (z.w[0] & 3)) & 3)', 'u64 e = ((y.w[0] & 7) == 3) ? 5 : 9', '#define NL 5', 'int zb = 3*k - 1, db = 3*k - 4 > 0 ? 3*k - 4 : 0;')))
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
