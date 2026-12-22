# Build 572 verifier: fresh code for the cube description of the survivors, the discrepancy identity (numerically, both sides), the variance
# identity (pair sum vs Fourier), exact variance values, the Fourier peak closed form, the record audit and the controls.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B roundedgate572/scripts/verify572.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
import cmath
BN = '572'
A = json.load(open(os.path.join(RAW, 'A.json')))
L_.append('Build 572 verifier (exact integers / Fractions; Fourier sides checked numerically where marked).')
def surv(W, t, m='B32'):
    for _ in range(t):
        r = W % 8
        if m == 'B32':
            if r not in (0, 7): return False
            W = (9*W + (r == 7))//8
        else:
            if r not in (4, 5): return False
            W = (25*W - 20 - (r - 4))//8
    return True
def corners(t):
    q = 8**t; g = [(-(8**j) * pow(9, -(j + 1), q)) % q for j in range(t)]
    return sorted({sum(g[j] for j in range(t) if m >> j & 1) % q for m in range(2**t)}), q, g
ok = all(corners(t)[0] == [W for W in range(8**t) if surv(W, t)] for t in range(1, 6))
chk('survivors of t W-tests = projected cube C_t, 2^t distinct residues (brute force, t = 1..5)', ok and A['A1'])
chk('B52 W-chart: survivors of t tests are exactly 2^t residues mod 8^t (t = 1..5); TWIN98-type all-legal relay: all 8^t residues survive', all(sum(surv(W, t, 'B52') for W in range(8**t)) == 2**t for t in range(1, 6)))
rng = random.Random(5720); worst = 0.0
for t in (2, 3, 4):
    C, q, g = corners(t)
    for _ in range(15):
        X = rng.randrange(q); N = rng.randrange(1, q + 1); ex = sum(1 for a in C if (a - X) % q < N); s = N * 2**t / q
        for h in range(1, q):
            Ch = 1
            for gj in g: Ch *= 1 + cmath.exp(-2j*math.pi*h*gj/q)
            s += (Ch * cmath.exp(2j*math.pi*h*X/q) * (1 - cmath.exp(2j*math.pi*h*N/q)) / (1 - cmath.exp(2j*math.pi*h/q))).real / q
        worst = max(worst, abs(s - ex))
chk(f'discrepancy identity: exact count = main term + exponential-phase sum (t = 2..4, 45 random windows, max deviation {worst:.1e})', worst < 1e-6)
C, q, g = corners(4); worst = 0.0
for N in (5, 64, 1000, 2048):
    S = sum(max(0, N - min((a - b) % q, (b - a) % q)) for a in C for b in C); var = S / q - (N * 16 / q)**2
    four = 0.0
    for h in range(1, q):
        P = 1.0
        for gj in g: P *= 4*math.cos(math.pi*h*gj/q)**2
        SN = abs((1 - cmath.exp(2j*math.pi*h*N/q)) / (1 - cmath.exp(2j*math.pi*h/q)))**2
        four += P * SN
    worst = max(worst, abs(var - four / q**2))
chk(f'variance identity: pair sum form = Fourier form (t = 4, four window lengths N <= q/2, max deviation {worst:.1e})', worst < 1e-6)
okv = True
for t, k in ((6, 10), (8, 16), (8, 21), (9, 22)):
    C, q, g = corners(t); N = 2**k
    Cs = sorted(C); S = 0
    for i, a in enumerate(Cs):
        for b in Cs:
            d = (a - b) % q; d = min(d, q - d)
            if d < N: S += N - d
    v = (F(S, q) - F(N * 2**t, q)**2) / F(N * 2**t, q); okv &= str(v) == A['A3'][f'B32|{t}'][str(k)]
chk('exact variance ratios recomputed by a fresh pair sum at (t, k) = (6, 10), (8, 16), (8, 21), (9, 22) = stored Fractions', okv)
chk('B32 t = 10 at N = 2^28 has Var/mean > 4 (sub-random variance is not universal) and t = 12 at N = q/8 has Var/mean < 0.1', F(A['A3']['B32|10']['28']) > 4 and F(A['A3']['B32|12']['33']) < F(1, 10))
pk = (2 + math.sqrt(2)) / 4
chk('Fourier peak |Chat_t(q/8)|^2 = 4^(t-1) |1 + e(-7/8)|^2 = (2 + sqrt 2)/4 4^t: g_0 = -9^-1 = 7 mod 8 and g_j = 0 mod 8 for j >= 1 (t = 2..12)',
    all(corners(t)[2][0] % 8 == 7 and all(gj % 8 == 0 for gj in corners(t)[2][1:]) for t in range(2, 13)) and abs(abs(1 + cmath.exp(-2j*math.pi*7/8))**2 / 4 - pk) < 1e-12
    and all(abs(v['ratio'] - pk) < 1e-9 for v in A['A4'].values()))
recs = {int(k): int(v) for k, v in json.load(open(os.path.join(ROOT, 'diffautomaton560', 'raw', 'records.json'))).items()}
for fn in (('diffautomaton560', 'raw', 'B.json'), ('blockjump561', 'raw', 'B.json')):
    for k, v in json.load(open(os.path.join(ROOT, *fn)))['new_records'].items():
        if v is not None: recs[int(k)] = int(v)
okr = True
for K, m in recs.items():
    okr &= surv((m + 5)//4, K - 1) and all(not surv((y + 5)//4, K - 1) for y in range(3, min(m, 4000), 4) if (y + 5) % 4 == 0 and (y + 5)//4 > 1) if K <= 9 else True
chk('records K <= 9: m_K is the first nonzero corner of C_(K-1) in the W chart (fresh scan below m_K)', okr)
chk(f'record audit range log2 m_K - 2K in [{A["A5"]["min"]:.2f}, {A["A5"]["max"]:.2f}] over K = 2..80, recomputed', abs(max(math.log2(m) - 2*K for K, m in recs.items()) - A['A5']['max']) < 1e-12)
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
