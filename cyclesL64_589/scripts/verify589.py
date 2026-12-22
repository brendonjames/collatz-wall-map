"""Build 589 verify: rebuilds raw/verify.txt.  usage: PYTHONDONTWRITEBYTECODE=1 python3 -I -B cyclesL64_589/scripts/verify589.py"""
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '589'
import gmpy2
env0 = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
rd = lambda f: open(os.path.join(RAW, f)).read() if os.path.exists(os.path.join(RAW, f)) else ''
def same(mine, orig, marker):
    a = open(os.path.join(HERE, mine)).read(); b = open(os.path.join(ROOT, orig)).read(); f, rest = a.split('\n', 1)
    return marker in f and (rest == '  ' + b[2:] if mine.endswith('.c') else rest == b[3:])
ok = (same('mitm589.c', 'stripswap535/scripts/mitm535.c', 'Build 589') and same('ladder589.c', 'nextladders533/scripts/ladder533.c', 'Build 589')
      and same('tree589.c', 'beam262k_537/scripts/tree537.c', 'Build 589') and same('cycles589.py', 'stripswap535/scripts/cycles535.py', 'Build 589')
      and same('pins589.py', 'stripswap535/scripts/pins535.py', 'Build 589'))
chk('the five engines are verbatim copies of 535 (mitm, cycles driver, pins), 533 (ladder) and 537 (tree) under a one-line marker', ok)
# S0: swap-gap sweep
okS = True
for m in (3, 5, 7):
    t = rd(f'E1_sweep_m{m}_L40000.txt'); okS &= bool(re.search(rf'^m = {m}: floor/ceil slices 9 <= L <= 40000: 79984; .*hits: none', t, re.M))
chk('S0: the pinned close-strip sweep finds no hit on any floor/ceil slice 9 <= L <= 40000 for 3x+1, 5x+1, 7x+1 (79,984 slices each), so d0 >= 3 to L = 40,000', okS)
os.makedirs('/tmp/b589_v', exist_ok=True)
lv = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'pins589.py'), 'sweep', '3', '3000', '/tmp/b589_v/sw.txt'], capture_output=True, text=True, timeout=600, env=env0)
t = open('/tmp/b589_v/sw.txt').read() if os.path.exists('/tmp/b589_v/sw.txt') else ''
chk('S0 live: a fresh sweep to L = 3000 runs and is empty, and its built-in solver self-test against brute force agrees', 'hits: none' in t and 'agree' in t)
# S1: cycles
want = set()
for L in (61, 62, 63):
    for m in (3, 5):
        u = int(math.floor(L * math.log(2) / math.log(m))); want |= {(m, L, u), (m, L, u + 1)}
got = {}
for mm in re.finditer(r'^m=(\d+) L=(\d+) U=(\d+) D=([+-]\d+) side .*?words with D \| N: (\d+); cycles (\[.*?\]); primitive \(period L\): (\d+);', rd('E2_cycles_L61_63.txt'), re.M):
    got[(int(mm.group(1)), int(mm.group(2)), int(mm.group(3)))] = (int(mm.group(4)), int(mm.group(5)), int(mm.group(7)))
miss = want - set(got)
cyc = {}
for mm in re.finditer(r'^m=(\d+) L=(\d+) U=(\d+) .*?cycles (\[.*?\]);', rd('E2_cycles_L61_63.txt'), re.M):
    cyc[(int(mm.group(1)), int(mm.group(2)), int(mm.group(3)))] = mm.group(4)
nz = {k: cyc[k] for k, v in got.items() if v[1]}
chk(f'S1: {len(got)} of the 12 floor/ceil slices L = 61..63 ran, D values exact; 0 primitive cycles anywhere; the only words with D | N are on {sorted(nz)}: the known 5x+1 cycles 13 and 17 of period 7, repeated (63 = 9 x 7, U = 27 = 9 x 3)',
    all(v[2] == 0 and v[0] == 2 ** k[1] - k[0] ** k[2] for k, v in got.items()) and len(got) == 11 and set(got) <= want
    and nz == {(5, 63, 27): '[(13, 7), (17, 7)]'} and got[(5, 63, 27)][1] == 14)
chk(f'S1: the one missing slice {sorted(miss)} has |D| = |2^63 - 5^28| >= 2^63, outside the engine\'s 64-bit residue range (the engine refuses it; left OPEN)',
    miss == {(5, 63, 28)} and abs(2 ** 63 - 5 ** 28) >= 2 ** 63)
b = subprocess.run(['gcc', '-O2', '-o', '/tmp/b589_v/mitm', os.path.join(HERE, 'mitm589.c')], capture_output=True, text=True)
c1 = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'cycles589.py'), '/tmp/b589_v/mitm', '3', '11', '7', '500'], capture_output=True, text=True, timeout=300, env=env0).stdout
c2 = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'cycles589.py'), '/tmp/b589_v/mitm', '5', '7', '3', '500'], capture_output=True, text=True, timeout=300, env=env0).stdout
chk('S1 lethal controls (live): the engine finds the -17 cycle of 3x+1 on slice (11, 7) and the 13 and 17 cycles of 5x+1 on slice (7, 3)',
    b.returncode == 0 and 'cycles [(-17, 11)]' in c1 and 'cycles [(13, 7), (17, 7)]' in c2)
# S2: walk + soft landing
rows = {}
dup = 0
for l in open(os.path.join(RAW, 'E3_walk_b80001_130000.txt')):
    x = list(map(int, l.split())); dup += x[0] in rows; rows[x[0]] = (x[1], x[2])
chk(f'S2: the new walk has every b = 80001..130000 exactly once ({len(rows)} rows, {dup} repeats)', set(rows) == set(range(80001, 130001)) and dup == 0)
def walk(b):
    x = gmpy2.mpz(3) ** b; n = K = 0
    while x != 1:
        if x & 1: x = (3 * x + 1) >> 1; n += 1
        else: x >>= 1
        K += 1
    return n, K
rnd = random.Random(589); pick = [80001, 130000] + rnd.sample(range(80002, 130000), 4)
chk(f'S2 live: fresh gmpy2 walks of 3^b to 1 for b = {pick} reproduce (odd steps, halvings) exactly', all(walk(bb) == rows[bb] for bb in pick))
st = rd('E3_soft_N130000.txt')
chk('S2: with b = 0..130000 all walked, the gate makes the landing list complete for N <= 130,000; (306, 485) is the only non-trivial landing softer than 0.0046',
    'b = 0..130000 all present: True' in st and 'unique (306, 485): True' in st)
newN = [b for b, (n, K) in rows.items() if n + b <= 130000]
chk(f'S2: none of the new seeds b > 80,000 lands at N <= 130,000 (smallest N among them is {min(n + b for b, (n, K) in rows.items())}): the extension certifies by exclusion', not newN)
# S3: cone
hd = rd('E4_tree68_head.txt'); tl = rd('E4_tree68_tail.txt')
H = re.search(r'B 68 Tmax (\d+) champion (\d+) .*?tasks (\d+) first 0 skipped (\d+) status (\w+)', hd)
T = re.search(r'B 68 Tmax (\d+) champion (\d+) .*?tasks (\d+) first (\d+) skipped (\d+) status (\w+)', tl)
if H and H.group(5) == 'EXACT':
    cov = True; tm = int(H.group(1)); ch = int(H.group(2))
else:
    cov = bool(H and T and int(T.group(4)) == int(H.group(3)) - int(H.group(4)) and T.group(5) == '0' and T.group(6) == 'EXACT')
    tm = max(int(H.group(1)), int(T.group(1))) if cov else -1; ch = (int(H.group(2)) if int(H.group(1)) >= int(T.group(1)) else int(T.group(2))) if cov else 0
chk(f'S3: the B = 68 cone census is exact (head run plus a tail starting exactly at the first skipped task): Tmax(68) = {tm}, champion {ch}', cov and tm >= 61)
subprocess.run(['rm', '-rf', '/tmp/b589_v'])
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
