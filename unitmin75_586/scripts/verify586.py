"""Build 586 verify: rebuilds raw/verify.txt.  usage: PYTHONDONTWRITEBYTECODE=1 python3 -I -B unitmin75_586/scripts/verify586.py"""
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '586'
import bisect
env0 = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='4')
rd = lambda f: open(os.path.join(RAW, f)).read() if os.path.exists(os.path.join(RAW, f)) else ''
A547 = os.path.join(ROOT, 'dip70_72_547')
def resum(text):
    ok = True; cnt = 0
    for m in re.finditer(r'^n (\d+) k (\d+) WITNESS .*?terms (.*?) count (\d+)', text, re.M):
        n, k = int(m.group(1)), int(m.group(2)); t = re.findall(r'2\^(\d+)\*3\^(\d+)', m.group(3))
        ok &= (1 + sum(2 ** int(a) * 3 ** int(b) for a, b in t) == 2 ** n) and len(t) == k == int(m.group(4)); cnt += 1
    return ok and cnt > 0, cnt
def ledger(text, n, k):
    d = {}; dup = 0
    for m in re.finditer(r'^TASK (\d+) (\d+) (\d+) (\d+)$', text, re.M):
        if int(m.group(1)) == n and int(m.group(2)) == k:
            i = int(m.group(3)); dup += i in d; d[i] = int(m.group(4))
    return d, dup
def units(n):
    N = 2 ** n - 1; out = []; a = 1
    while a <= N:
        b = a
        while b <= N: out.append(b); b *= 3
        a *= 2
    return sorted(out)
src = open(os.path.join(HERE, 'wmin586.c')).read(); old = open(os.path.join(A547, 'scripts', 'wmin547.c')).read()
first, rest = src.split('\n', 1)
chk('wmin586.c = a one-line build-586 marker + dip70_72_547/scripts/wmin547.c (rest identical)', first.startswith('/* Build 586: copied verbatim') and rest[3:] == old[3:])
os.makedirs('/tmp/b586_v', exist_ok=True)
bld = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/b586_v/wmin', os.path.join(HERE, 'wmin586.c')], capture_output=True, text=True)
chk('wmin586.c compiles (inside /tmp/b586_v)', bld.returncode == 0)
out = rd('E1_n73_76.txt') + rd('E2_n73_k9_resume.txt')
VER = {}
for n in (73, 74, 75, 76):
    N = 2 ** n - 1; U = units(n); led = rd(f'E1_n{n}_tasks.txt') + rd(f'E2_n{n}_k9_tasks_extra.txt')
    su = re.search(rf'^setup n {n} units (\d+)', out, re.M)
    lo8 = bisect.bisect_left(U, -(-N // 8)); l8, d8 = ledger(led, n, 8)
    m8 = re.search(rf'^n {n} k 8 REFUTED nodes (\d+) \(this run; 0 more in 0 resumed', out, re.M)
    chk(f'n = {n}: 8 units REFUTED; ledger covers all {len(U) - lo8} first terms {lo8}..{len(U) - 1} exactly once and its node sum equals the run total; unit count {len(U)} (fresh Python) matches the engine',
        bool(m8) and su and int(su.group(1)) == len(U) and set(l8) == set(range(lo8, len(U))) and d8 == 0 and sum(l8.values()) == int(m8.group(1)))
    wt = '\n'.join(l for l in out.splitlines() if l.startswith(f'n {n} k 10 WITNESS')); okw, cw = resum(wt)
    chk(f'n = {n}: ten-unit witness re-sums exactly: 1 + (10 units) = 2^{n} (so w_min(2^{n}) <= 11)', okw and cw >= 1)
    lo9 = bisect.bisect_left(U, -(-N // 9)); l9, d9 = ledger(led, n, 9)
    ref9 = bool(re.search(rf'^n {n} k 9 REFUTED', out, re.M)); wit9 = bool(re.search(rf'^n {n} k 9 WITNESS', out, re.M))
    chk(f'n = {n}: 9-unit ledger is consistent: {len(l9)} of {len(U) - lo9} first terms dug to the bottom with no witness, all inside {lo9}..{len(U) - 1}, no duplicates; verdict {"REFUTED" if ref9 else ("WITNESS" if wit9 else "OPEN (capped)")}',
        d9 == 0 and all(lo9 <= i < len(U) for i in l9) and (not ref9 or set(l9) == set(range(lo9, len(U)))) and not wit9)
    VER[n] = (ref9, len(l9), len(U) - lo9)
# live: deterministic re-run of n = 73, 8 units
lv = subprocess.run(['/tmp/b586_v/wmin', '73', '8', '8', '16', '8', '1', '600'], capture_output=True, text=True, timeout=1200, env=env0).stdout
a = re.search(r'^n 73 k 8 REFUTED nodes (\d+)', lv, re.M); b0 = re.search(r'^n 73 k 8 REFUTED nodes (\d+)', out, re.M)
chk('live: a fresh n = 73, 8-unit run gives REFUTED with exactly the archived node count (the dig is deterministic)', bool(a) and bool(b0) and a.group(1) == b0.group(1))
ok53 = subprocess.run(['/tmp/b586_v/wmin', '53', '7', '8', '12', '6', '1', '120'], capture_output=True, text=True, timeout=600, env=env0).stdout
le53 = subprocess.run(['/tmp/b586_v/wmin', '53', '8', '8', '16', '8', '1', '300'], capture_output=True, text=True, timeout=600, env=dict(env0, WMIN_LETHAL='1')).stdout
chk('live regression and lethal control at n = 53: honest table (2^12 3^6) gives 7 refuted + an 8-unit witness that re-sums; the 2^16 3^8 table raised by one wrongly refutes 8 (control fires; on the small table the raised costs still let a witness through)',
    'n 53 k 7 REFUTED' in ok53 and resum(ok53)[0] and 'n 53 k 8 REFUTED' in le53 and 'LETHAL CONTROL' in le53)
subprocess.run(['rm', '-rf', '/tmp/b586_v'])
r73 = re.search(r'^n 73 k 9 REFUTED nodes (\d+) \(this run; (\d+) more in (\d+) resumed', out, re.M)
l73, _ = ledger(rd('E1_n73_tasks.txt'), 73, 9)
cap73 = re.search(r'^n 73 k 9 CAPPED nodes', out, re.M)
chk(f'n = 73 nine units: the resumed run says REFUTED with 45 first terms carried over; all {len(l73)} ledger entries sum exactly to its two node totals ({r73.group(1) if r73 else "?"} + {r73.group(2) if r73 else "?"})',
    bool(r73) and bool(cap73) and int(r73.group(3)) == 45 and sum(l73.values()) == int(r73.group(1)) + int(r73.group(2)) and len(l73) == 145)
chk('dip table: w_min(2^73) = 11 (nine refuted, ten-unit witness); for n = 74, 75, 76 nine units stay OPEN (capped), so each is 10 or 11',
    VER[73][0] and not VER[74][0] and not VER[75][0] and not VER[76][0])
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
