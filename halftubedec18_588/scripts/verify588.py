"""Build 588 verify: rebuilds raw/verify.txt.  usage: PYTHONDONTWRITEBYTECODE=1 python3 -I -B halftubedec18_588/scripts/verify588.py"""
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '588'
env0 = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='4')
A360 = os.path.join(ROOT, 'rationaltube360')
rd = lambda f: open(os.path.join(RAW, f)).read() if os.path.exists(os.path.join(RAW, f)) else ''
def runs(text):
    out = []
    for m in re.finditer(r'^(NEG )?range (\d+) (\d+) closed 0 fresh 0 Tmax (\d+) overflow (\d+) nodes (\d+)\nhist ([\d ]+)\nchampion (\d+)', text, re.M):
        out.append(dict(neg=bool(m.group(1)), K0=int(m.group(2)), K1=int(m.group(3)), T=int(m.group(4)), ovf=int(m.group(5)), nodes=int(m.group(6)),
                        hist=list(map(int, m.group(7).split())), champ=int(m.group(8))))
    return out
from fractions import Fraction as Fr
def inter(iv):
    lo, loc, hi, hic = iv; out = []
    for n in range(math.floor(lo) - 1, math.floor(hi) + 1):
        a, ac, b, bc = Fr(n), True, n + Fr(1, 2), False
        if lo > a or (lo == a and not loc): a, ac = lo, loc
        if hi < b or (hi == b and not hic): b, bc = hi, hic
        if a < b or (a == b and ac and bc): out.append((a, ac, b, bc))
    return out
def Tcell(K, neg):                       # fresh exact cell walk (verifier's own copy)
    alive = inter((Fr(-K - 1), True, Fr(-K), False) if neg else (Fr(K), True, Fr(K + 1), False)); t = 0
    while alive:
        t += 1; nxt = []
        for lo, loc, hi, hic in alive: nxt += inter((lo * Fr(3, 2), loc, hi * Fr(3, 2), hic))
        alive = nxt
    return t
# ---- 1. the engine is 360's plus exactly the documented switch
src = open(os.path.join(HERE, 'sievedz588.c')).read(); old = open(os.path.join(A360, 'scripts', 'sievedz360.c')).read()
body = src[src.index('/* Build 360:'):]
rebuilt = old.replace('static unsigned long long K0, K1; static int CLOSED', 'static int NEG = 0;\nstatic unsigned long long K0, K1; static int CLOSED', 1)
rebuilt = rebuilt.replace('u192 A3 = umul3add(A, 0), B3 = umul3add(B, 0), eD = eps ? D : Z;', 'int ew = NEG ? 1 - eps : eps;\n        u192 A3 = umul3add(A, 0), B3 = umul3add(B, 0), eD = ew ? D : Z;')
rebuilt = rebuilt.replace('if (eps == 1 && ucmp(B3, D) < 0) dead = 1;', 'if (ew == 1 && ucmp(B3, D) < 0) dead = 1;')
rebuilt = rebuilt.replace('FRESH = argc > 5 ? atoi(argv[5]) : 0;', 'FRESH = argc > 5 ? atoi(argv[5]) : 0; NEG = getenv("TUBE_NEG") ? atoi(getenv("TUBE_NEG")) : 0; if (NEG && CLOSED) { fprintf(stderr, "negative tube: half-open only\\n"); return 1; }')
rebuilt = rebuilt.replace('printf("range %llu %llu closed %d fresh %d Tmax %d overflow %llu nodes %llu\\nhist", K0,', 'printf("%srange %llu %llu closed %d fresh %d Tmax %d overflow %llu nodes %llu\\nhist", NEG ? "NEG " : "", K0,')
chk('sievedz588.c = rationaltube360/scripts/sievedz360.c + the header note + exactly five edits (NEG flag, window bit ew, dead test on ew, env read, NEG tag in the output)', body == rebuilt and rebuilt != old)
os.makedirs('/tmp/b588_v', exist_ok=True)
b = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/b588_v/sz', os.path.join(HERE, 'sievedz588.c')], capture_output=True, text=True)
chk('sievedz588.c compiles (inside /tmp/b588_v)', b.returncode == 0)
E = '/tmp/b588_v/sz'
# ---- 2. switch off = 360 (334's records for positive decades 1..12)
reg = open(os.path.join(A360, 'raw', 'P0_1_regression.txt')).read()
want = {int(m.group(1)): int(m.group(3)) for m in re.finditer(r'^MATCH c=0 (\d+) (\d+) (\d+) overflow', reg, re.M)}
okp = True; lo = 1
for d in range(1, 13):
    hi = 10 ** d - 1; r = runs(subprocess.run([E, str(lo), str(hi), '0'], capture_output=True, text=True, timeout=600, env=env0).stdout)
    okp &= bool(r) and not r[0]['neg'] and r[0]['T'] == want.get(lo) and r[0]['ovf'] == 0; lo = hi + 1
chk('switch off: positive decades 1..12 reproduce the archived records 12 25 29 39 38 47 58 60 75 77 93 99 (360 / 334), 0 overflow', okp and len(want) == 12)
# ---- 3. brute force, both tubes, every cell 1..2000
okb = True; why = ''
for neg in (False, True):
    r = runs(subprocess.run([E, '1', '2000', '0'], capture_output=True, text=True, timeout=600, env=dict(env0, TUBE_NEG='1') if neg else env0).stdout)[0]
    h = [0] * (r['T'] + 1)
    for K in range(1, 2001): h[Tcell(K, neg)] += 1
    okb &= (h == r['hist'] and Tcell(r['champ'], neg) == r['T'])
chk('live: an independent exact Fraction walk of every cell K = 1..2000 (positive [K, K+1), negative [-K-1, -K)) gives the engine\'s death histogram exactly, in both tubes', okb)
# ---- 4. the negative decades
neg = runs(rd('E1_neg_d1_16.txt')) + runs(rd('E3_neg_d17.txt'))
cover = all(x['neg'] and x['ovf'] == 0 and sum(x['hist']) == x['K1'] - x['K0'] + 1 and x['hist'][-1] > 0 for x in neg)
cont = all(neg[i + 1]['K0'] == neg[i]['K1'] + 1 for i in range(len(neg) - 1)) and neg[0]['K0'] == 1
top = neg[-1]['K1'] + 1
chk(f'negative tube: {len(neg)} decade runs, contiguous from K = 1 to {top - 1}, 0 overflow, every histogram sums to its cell count: every xi in [-{top}, -1) leaves the tube (records ' + ' '.join(str(x['T']) for x in neg) + ')',
    cover and cont and len(neg) >= 16)
okc = all(Tcell(x['champ'], True) == x['T'] and x['K0'] <= x['champ'] <= x['K1'] for x in neg)
chk('negative decade champions re-walk exactly (fresh Fraction cell walk) to the reported record, each inside its decade', okc)
# ---- 5. positive decade-19 slice
p19 = runs(rd('E2_pos_d19_slice1.txt'))
chk('positive decade-19 slice ' + (f'[{p19[0]["K0"]}, {p19[0]["K1"]}]: 0 overflow, histogram sums to the cell count, record {p19[0]["T"]} at {p19[0]["champ"]} re-walks exactly' if p19 else 'missing'),
    bool(p19) and p19[0]['ovf'] == 0 and sum(p19[0]['hist']) == p19[0]['K1'] - p19[0]['K0'] + 1 and Tcell(p19[0]['champ'], False) == p19[0]['T'])
# ---- 6. staircase density: fresh re-check of the defect identity, nesting of the stored enclosures
TH = Fr(2, 3); r = Fr(3, 2); rs = []
for _ in range(60): rs.append(r); r = Fr(3, 2) * (r - (1 if r >= 1 else 0))
def hT(T, y): return sum(TH ** t for t in range(T + 1) if y < rs[t])
def Pf(T, y): return TH * (hT(T, TH * y) + (hT(T, 1 + TH * y) if y < Fr(3, 4) else 0))
rnd = random.Random(5881); bad = 0; cnt = 0
for T in (3, 7, 15, 31):
    for _ in range(40):
        y = Fr(rnd.randrange(0, 3 ** 12), 2 * 3 ** 11); cnt += 1
        bad += Pf(T, y) - hT(T, y) != TH ** (T + 1) * ((1 if y < rs[T + 1] else 0) - TH * rs[T + 1])
chk(f'P1 fresh: the transfer defect identity P h_T - h_T = (2/3)^(T+1)([y < r_(T+1)] - (2/3) r_(T+1)) holds at {cnt} new exact points (T = 3, 7, 15, 31); {bad} failures', bad == 0 and 'P1' in rd('P1_corner.txt') and '0 failures' in rd('P1_corner.txt'))
J = json.load(open(os.path.join(RAW, 'P1_corner.json')))
iv = [(Fr(*J[f'P2_T{T}']['lo']), Fr(*J[f'P2_T{T}']['hi'])) for T in (20, 40, 80)]
chk(f'P2: the corner-mass enclosures nest (T = 20 contains 40 contains 80) and the T = 80 one has width {float(iv[2][1] - iv[2][0]):.1e}: mu([1, 9/8)) = {float(iv[2][0]):.13f}...',
    all(iv[i][0] <= iv[i + 1][0] <= iv[i + 1][1] <= iv[i][1] for i in range(2)) and iv[2][1] - iv[2][0] < Fr(1, 10 ** 13))
subprocess.run(['rm', '-rf', '/tmp/b588_v'])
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
