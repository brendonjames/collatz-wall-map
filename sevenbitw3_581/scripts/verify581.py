# Build 581 verifier: engine identity + fresh compile, both pins by brute force, all 17 slices, the verdict, a live stripe re-run, live plants,
# the census cross-check, the cheap-teeth lethal control and the ghost anatomy; then controls, harness, name scan, hygiene, archive diff.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B sevenbitw3_581/scripts/verify581.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '581'
import shutil
L_.append('Build 581 verifier.')
TMP = '/tmp/b581_verify'; os.makedirs(TMP, exist_ok=True)
okc = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'{TMP}/sieve', os.path.join(HERE, 'sieve581.c')], capture_output=True).returncode == 0
src = open(os.path.join(HERE, 'sieve581.c')).read(); old = open(os.path.join(ROOT, 'sevenbit_241_550', 'scripts', 'sieve550.c')).read()
chk('sieve581.c is 550\'s sieve verbatim, and it compiles fresh', okc and src == old)
# pins by brute force
ok8 = True
for f in range(1, 18):
    for par in itertools.product((0, 1), repeat=3):
        lhs = (1 + 2 ** f) % 8; rhs = sum(3 if p else 1 for p in par) % 8
        o3 = sum(par)
        if lhs == rhs and o3 != {1: 0, 2: 1}.get(f, 3): ok8 = False
chk('mod 8 pin, brute force over f = 1..17 and all trit parities: f = 1 forces 0 odd trits, f = 2 forces 1, f >= 3 forces 3 (so odd pairs for f >= 3, even pairs for f = 1, 2)', ok8)
ok3 = all((((1 + (-1) ** f + sum((-1) ** x for x in xs)) % 3 == 0) == (((f & 1) + sum(x & 1 for x in xs)) in (2, 5))) for f in range(1, 18) for xs in itertools.product(range(18, 24), repeat=5))
chk('mod 3 pin (a >= 1), brute force over f = 1..17 and every parity pattern of five free bits: legal iff (f mod 2) + #odd free in {2, 5}', ok3)
J = json.load(open(os.path.join(RAW, 'E1_stageB_slices.json')))
jobs = {int(k): v for k, v in J['jobs'].items()}
def fld(l, k): return int(l.split(f' {k} ')[1].split()[0])
okj = sorted(jobs) == list(range(1, 18)) and all(fld(v['job'], 'cells') == 536887296 for v in jobs.values())
chk(f'all 17 slices f = 1..17 ran on the full cell set (536,887,296 pairs each, one parity class): {sorted(jobs) == list(range(1, 18))}', okj)
st241 = sum(fld(v['job'], 'states241') for v in jobs.values()); st23 = sum(fld(v['job'], 'states') for v in jobs.values())
alive = [s for s in J['states'] if s['alive']]
chk(f'stage B verdict: {sum(fld(v["job"], "c23041") for v in jobs.values())} cells and {st23} states past 23041, {st241} state lines past 241, {len(J["states"])} distinct states sent to the cheap teeth, {len(alive)} alive', len(alive) == 0 and len(J['states']) == len({(s['f'], tuple(s['e']), tuple(s['x'])) for s in J['states']}))
# live stripe re-run
st = open(os.path.join(RAW, 'P0_stripe_f3_16_0.txt')).read()
E = 1 + 2 ** 3; MM = 5 * 17 * 257 * 65537
o = subprocess.run([f'{TMP}/sieve', '3', '5', '18', '18', '1', str(E % (1 << 18)), str(E % MM), str(E % 41), str(E % 193), str(E % 97), str(E % 414721), str(E % 23041), str(E % 241), '16:0'], capture_output=True, text=True).stdout
pick = lambda t: [l for l in t.splitlines() if l.startswith('W ') or l.startswith('  stage-1') or l.startswith('  after')]
chk('live re-run of stripe 16:0 of slice f = 3 from the fresh compile reproduces the stored stripe counts exactly', pick(o)[1:] == pick(st)[1:] and len(pick(st)) == 3)
pl = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'plants581.py'), f'{TMP}/sieve', f'{TMP}/pl.txt'], capture_output=True, text=True).stdout
chk('lethal control, live: 6/6 planted exact identities (both cell parities, free odd counts 1, 2, 4) come out of 241 with their own state; 6/6 die when E moves by 2^200', 'PLANTS ALIVE WITH THEIR OWN STATE: 6/6; NUDGED PLANTS DEAD: 6/6' in pl)
cen = json.load(open(os.path.join(ROOT, 'sevenbitw3_528', 'raw', 'P0_census.json')))
a1 = [x for x in cen['sols'] if min(x['abc']) >= 1]; mx = max(sum(1 for b in x['bits'] if b >= 18) for x in a1)
chk(f'census consistency: of 528\'s {len(a1)} a >= 1 solutions (top bit <= 220), the most bits >= 18 any of them has is {mx} < 5, so stage B has no genuine member to find', cen['KMAX'] == 220 and len(a1) == 39 and mx < 5)
# teeth lethal control: a genuine plant state keeps >= 1 lift tuple at every prime the ghosts met; nudged, it dies
from sympy import primerange, n_order
X = 480; Mt = 135 * 2 ** 16
def surv(bits, trits, E, p):
    o2 = n_order(2, p); o3 = n_order(3, p); L2 = X * o2 // math.gcd(X, o2); L3 = Mt * o3 // math.gcd(Mt, o3)
    bl = [[pow(2, x + X * t, p) for t in range(L2 // X)] for x in bits]; tl = [[pow(3, e + Mt * t, p) for t in range(L3 // Mt)] for e in trits]
    right = {}
    for c in itertools.product(*tl): v = sum(c) % p; right[v] = right.get(v, 0) + 1
    return sum(right.get((E + sum(c)) % p, 0) for c in itertools.product(*bl))
gh = [s for s in J['states']]; trail = [int(t.split(':')[0]) for t in gh[0]['trail']] if gh else []
abc, xs = (5, 41, 97), (18, 25, 70, 72, 100); Ep = sum(3 ** t for t in abc) - sum(2 ** x for x in xs)
pb = tuple(x % X for x in xs); pe = tuple(t % Mt for t in abc)
keep = all(surv(pb, pe, Ep, p) >= 1 for p in trail); dies = any(surv(pb, pe, Ep + 2 ** 200, p) == 0 for p in trail)
chk(f'cheap-teeth lethal control: a genuine plant state keeps >= 1 lift tuple at all {len(trail)} primes the ghost states met (last {trail[-1] if trail else "?"}); nudged by 2^200 it dies', bool(trail) and keep and dies)
g = [s for s in J['states'] if s['f'] == 10]
chk('anatomy: all 4 post-241 states sit in slice f = 10 and are split-bit shadows of the exact six-bit identity 1 + 2^10 + 2^12 + 2^13 + 2^15 + 2^17 = 177153 = 3 + 3 + 3^11', len(g) == 4 == len(J['states']) and all(1 + 2 ** 10 + sum(2 ** x for x in s['x']) == 177153 for s in g) and 1 + 2 ** 10 + 2 ** 12 + 2 ** 13 + 2 ** 15 + 2 ** 17 == 3 + 3 + 3 ** 11)
shutil.rmtree(TMP, ignore_errors=True)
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
