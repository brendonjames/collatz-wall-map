# Build 582 verifier: engine identity, pins, slice coverage, verdicts, live re-run of stage A / box / b = 0 passes, independent census,
# ghost anatomy, teeth record, live plants; then controls, harness, name scan, hygiene, archive diff.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B eightbitw3_582/scripts/verify582.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '582'
import shutil
L_.append('Build 582 verifier.')
TMP = '/tmp/b582_verify'; os.makedirs(TMP, exist_ok=True)
okc = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'{TMP}/sieve', os.path.join(HERE, 'sieve582.c')], capture_output=True).returncode == 0
chk('sieve582.c is 550\'s sieve verbatim and compiles fresh', okc and open(os.path.join(HERE, 'sieve582.c')).read() == open(os.path.join(ROOT, 'sevenbit_241_550', 'scripts', 'sieve550.c')).read())
# pins
okg = all(((3 ** b + 3 ** c) & -(3 ** b + 3 ** c)) in (2, 4) for b in range(40) for c in range(b, 40))
chk('pin g in {1, 2}: the 2-part of 3^b + 3^c is 2 or 4 (brute force b <= c < 40)', okg)
ok3 = all((((sum((-1) ** x for x in xs)) - (0 if b0 else 0)) % 3 == (1 if b0 else 0)) == ((sum(x & 1 for x in xs)) in ((0, 3, 6) if b0 else (2, 5))) for b0 in (False, True) for xs in itertools.product(range(1, 7), repeat=7))
chk('mod 3 pin: seven bits with #odd in {2, 5} sum to 0 mod 3 (b >= 1), with #odd in {0, 3, 6} to 1 mod 3 (b = 0); brute force over parity patterns', ok3)
lg = open(os.path.join(RAW, 'E1_a0_branch.txt')).read(); lg0 = open(os.path.join(RAW, 'E1_a0_branch_b0.txt')).read()
def tot(t, st): return re.search(rf'stage {st}[^\n]*?: (\d) free, (\d+) slices.*?states241 (\d+)', t)
sl = {s: tot(lg, s) for s in 'ABC'}; sl0 = {s: tot(lg0, s) for s in 'ABC'}
def nslices(nf, odd):
    n = 0
    for g in (1, 2):
        for rest in itertools.combinations(range(g + 1, 24), 6 - nf):
            of = (g & 1) + sum(x & 1 for x in rest)
            if any((k + of) in odd for k in range(nf + 1)): n += 1
    return n
okn = all(sl[s] and int(sl[s].group(2)) == nslices(int(sl[s].group(1)), (2, 5)) for s in 'ABC') and all(sl0[s] and int(sl0[s].group(2)) == nslices(int(sl0[s].group(1)), (0, 3, 6)) for s in 'ABC')
chk(f'slice coverage recomputed: stages A, B, C have {[int(sl[s].group(2)) for s in "ABC"]} slices (b >= 1) and {[int(sl0[s].group(2)) for s in "ABC"]} (b = 0); every legal (g, fixed bits) slice is present', okn)
chk(f'verdicts: b >= 1 stages A, B leave 0 states past 241; stage C leaves {sl["C"].group(3)} state lines, all in slice F2_10_16; the b = 0 pass leaves 0 at A, B, C',
    sl['A'].group(3) == '0' and sl['B'].group(3) == '0' and all(sl0[s].group(3) == '0' for s in 'ABC') and all(l.startswith('F2_10_16 ') for l in open(os.path.join(RAW, 'E1_a0_states_C.txt'))))
# live re-run of stage A (b >= 1) and the b = 0 passes
o = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'a0branch582.py'), f'{TMP}/sieve', f'{TMP}/o', 'AX'], capture_output=True, text=True).stdout
o0 = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'a0branch582.py'), f'{TMP}/sieve', f'{TMP}/o', 'ABC'], capture_output=True, text=True, env=dict(os.environ, SIEVE_BONLY='0')).stdout
strip = lambda t: [re.sub(r', [\d.]+ s;', ';', l) for l in t.splitlines() if l.startswith('stage') or l.startswith('box') or l.startswith('  ')]
chk('live re-run from a fresh compile: stage A (b >= 1), the exact box, and the b = 0 passes A, B, C reproduce the stored lines exactly', strip(o) == [x for x in strip(lg) if not x.startswith('stage B') and not x.startswith('stage C') and 'stage B:' not in x and 'stage C:' not in x and 'F2_10_16' not in x] and strip(o0) == strip(lg0))
box = re.findall(r'  (\d+) = 2\^0', lg)
hits = sorted(1 + 3 ** b + 3 ** c for c in range(61) for b in range(c + 1) if bin(1 + 3 ** b + 3 ** c).count('1') == 8)
chk(f'independent census with no pins: 1 + 3^b + 3^c with 8 one-bits, every b <= c <= 60: {hits}; equals the box', hits == sorted(int(x) for x in box))
# ghost anatomy
gs = [l.split() for l in open(os.path.join(RAW, 'E1_a0_states_C.txt'))]
okgh = all(2 ** 2 + 2 ** 10 + 2 ** 16 + sum(2 ** int(v) for v in g[4].split('=')[1].split(',')) == 3 ** 7 + 3 ** 14 for g in gs)
es = {tuple(sorted(int(v) for v in g[2].split('=')[1].split(','))) for g in gs}
okt = all(sorted(x % 2 ** 16 for x in e) == [7, 14] and e != (7, 14) for e in es)
chk(f'ghost anatomy: all {len(gs)} stage C state lines, read with their free residues as plain exponents, add up exactly to 2^2 + 2^10 + 2^16 + (free) = 3^7 + 3^14; the {len(es)} trit pairs are (7, 14) mod 2^16 but never exactly (7, 14): each trit is shifted by a multiple of 2^16, which no lock with a 3-clock 2-part <= 2^16 can see', okgh and okt and len(gs) == 384)
te = open(os.path.join(RAW, 'E2_teeth_C.txt')).read()
chk('cheap teeth on the ghosts (record): 0 of 192 distinct states die; the 3 genuine plants keep a tuple at every prime used and the 3 nudged plants die, so the teeth are sound but blind to these ghosts', 'STATES DEAD 0/192; PLANTS ALIVE 3/3; NUDGED PLANTS DEAD 3/3' in te)
# sieve-path plants with 6 and 4 free bits (W = 2, T = 24)
MM = 5 * 17 * 257 * 65537; T = 24; good = nud = 0
for (b, c), xs in (((7, 1001), (25, 40, 77, 300, 1234, 2001)), ((12, 31), (24, 29, 33, 88)), ((5, 777), (26, 131, 4000, 4001, 5003, 6000))):
    nf = len(xs); mask = 1 << sum(x & 1 for x in xs)
    def run(E): return subprocess.run([f'{TMP}/sieve', '2', str(nf), str(T), str(mask), '-1', str(E % (1 << T)), str(E % MM), str(E % 41), str(E % 193), str(E % 97), str(E % 414721), str(E % 23041), str(E % 241), '1', 'plant', str(b % (1 << 22))], capture_output=True, text=True).stdout
    we = sorted(t % (135 * 2 ** 22) for t in (b, c)); wx = ','.join(str(t) for t in sorted(x % 480 for x in xs))
    hit = lambda out: any(sorted(int(v) for v in l.split()[1][2:].split(',')) == we and l.split()[3][2:] == wx for l in out.splitlines() if l.startswith('STATE'))
    E = 3 ** b + 3 ** c - sum(2 ** x for x in xs); good += hit(run(E)); nud += not hit(run(E + 2 ** 300))
chk(f'lethal control, live: planted exact identities with 6, 4 and 6 free bits >= 24 come out of 241 with their own state ({good}/3); nudged by 2^300 they die ({nud}/3)', good == 3 and nud == 3)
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
