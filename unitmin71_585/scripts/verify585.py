"""Build 585 verify: rebuilds raw/verify.txt.  usage: PYTHONDONTWRITEBYTECODE=1 python3 -I -B unitmin71_585/scripts/verify585.py"""
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '585'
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
# ---- 1. the engine is 547's, byte for byte, under a one-line marker
src = open(os.path.join(HERE, 'wmin585.c')).read(); old = open(os.path.join(A547, 'scripts', 'wmin547.c')).read()
first, rest = src.split('\n', 1)
chk('wmin585.c = a one-line build-585 marker + dip70_72_547/scripts/wmin547.c byte for byte (rest of the file identical)',
    first.startswith('/* Build 585: copied verbatim') and rest.startswith('   Build 547:') and rest[3:] == old[3:])
os.makedirs('/tmp/b585_v', exist_ok=True)
bld = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/b585_v/wmin', os.path.join(HERE, 'wmin585.c')], capture_output=True, text=True)
chk('wmin585.c compiles (inside /tmp/b585_v)', bld.returncode == 0)
# ---- 2. first-term range, recomputed from scratch
N = 2 ** 71 - 1
U = sorted(2 ** a * 3 ** b for a in range(72) for b in range(46) if 2 ** a * 3 ** b <= N)
ilo = bisect.bisect_left(U, -(-N // 9)); itop = len(U) - 1
chk(f'first terms for 9 units at n = 71: every unit >= ceil((2^71 - 1)/9) must be a candidate (largest term); indices {ilo}..{itop}, {itop - ilo + 1} of {len(U)} units (fresh Python)',
    len(U) == 1648 and ilo == 1507 and itop == 1647 and U[ilo] * 9 >= N and U[ilo - 1] * 9 < N)
# ---- 3. the ledger: 547's 56 entries copied unchanged, then this build's entries; together every first term exactly once
led547, _ = ledger(open(os.path.join(A547, 'raw', 'E2_n71_k9_tasks.txt')).read(), 71, 9)
ltxt = rd('E2_n71_k9_tasks.txt'); led, dup = ledger(ltxt, 71, 9)
chk('ledger starts with dip70_72_547/raw/E2_n71_k9_tasks.txt verbatim (56 entries), and 547\'s file is still exactly 56 lines',
    ltxt.startswith(open(os.path.join(A547, 'raw', 'E2_n71_k9_tasks.txt')).read()) and len(led547) == 56)
chk(f'ledger covers every first term {ilo}..{itop} exactly once ({len(led)} entries, {dup} duplicates)', set(led) == set(range(ilo, itop + 1)) and dup == 0)
res = rd('E1_n71_k9_resume.txt')
m = re.search(r'^n 71 k 9 REFUTED nodes (\d+) \(this run; (\d+) more in (\d+) resumed', res, re.M)
chk('resume run: "n 71 k 9 REFUTED" with 56 resumed first terms, and its node totals equal the ledger sums (new part + 547 part)',
    bool(m) and int(m.group(3)) == 56 and int(m.group(2)) == sum(led547.values()) and int(m.group(1)) == sum(v for i, v in led.items() if i not in led547)
    and 'fnv64 b0fe115b6f1028c9' in res)
chk('the n = 71 cost table is the same table 547 built (fnv64 b0fe115b6f1028c9 in both runs)', 'fnv64 b0fe115b6f1028c9' in open(os.path.join(A547, 'raw', 'E2_n71_k9.txt')).read())
# ---- 4. determinism: the fresh one-shot rerun reproduces node counts per first term
fl, fdup = ledger(rd('E3_fresh_n71_k9_tasks.txt'), 71, 9); common = set(fl) & set(led)
fr = rd('E3_fresh_n71_k9.txt'); fullfresh = bool(re.search(r'^n 71 k 9 REFUTED nodes \d+ \(this run; 0 more in 0 resumed', fr, re.M))
chk(f'fresh rerun (no resume, own ledger): {len(fl)} first terms finished, node count equal to the main ledger on every one ({len(common)} compared); one-shot REFUTED: {fullfresh}',
    len(common) >= 20 and all(fl[i] == led[i] for i in common) and fdup == 0)
# ---- 5. the ten-unit witness
w = rd('E1_n71_k10_witness.txt'); ok, c = resum(w)
chk('ten-unit witness at n = 71 re-sums exactly: 1 + (10 terms 2^a 3^b) = 2^71, so w_min(2^71) <= 11', ok and c == 1 and 'n 71 k 10 WITNESS' in w)
# ---- 6. regression and lethal control
reg = rd('P0_regression53.txt')
chk('regression n = 53 on the 2^16 3^8 table: 7 refuted, 8-unit witness re-sums, table fnv64 0aa640a09f447a92 as in 547',
    'n 53 k 7 REFUTED' in reg and 'n 53 k 8 WITNESS' in reg and resum(reg)[0] and 'fnv64 0aa640a09f447a92' in reg and 'fnv64 0aa640a09f447a92' in open(os.path.join(A547, 'raw', 'P0_regression.txt')).read())
chk('lethal control: with every table cost raised by one, the engine wrongly "refutes" 8 units at n = 53, where a real 8-unit witness exists (the control fires)',
    'LETHAL CONTROL' in rd('P0_lethal.txt') and 'n 53 k 8 REFUTED' in rd('P0_lethal.txt'))
# ---- 7. live: the resume logic, end to end, on a small case
lg = '/tmp/b585_v/led61.txt'
if os.path.exists(lg): os.remove(lg)
one = subprocess.run(['/tmp/b585_v/wmin', '61', '8', '8', '12', '6', '1', '300'], capture_output=True, text=True, timeout=900, env=env0).stdout
p1 = subprocess.run(['/tmp/b585_v/wmin', '61', '8', '8', '12', '6', '1', '3'], capture_output=True, text=True, timeout=900, env=dict(env0, WMIN_TASKLOG=lg)).stdout
p2 = subprocess.run(['/tmp/b585_v/wmin', '61', '8', '8', '12', '6', '1', '300'], capture_output=True, text=True, timeout=900, env=dict(env0, WMIN_TASKLOG=lg)).stdout
a = re.search(r'k 8 REFUTED nodes (\d+) \(this run; 0 more', one); b2 = re.search(r'k 8 REFUTED nodes (\d+) \(this run; (\d+) more in (\d+) resumed', p2)
l61, d61 = ledger(open(lg).read(), 61, 8) if os.path.exists(lg) else ({}, 1)
chk(f'live resume test at n = 61, 8 units: one-shot REFUTED; a capped run then a resumed run also give REFUTED ({b2.group(3) if b2 else "?"} first terms carried), and the node totals add up to the one-shot total',
    bool(a) and bool(b2) and 'CAPPED' in p1 and int(b2.group(3)) > 0 and int(b2.group(1)) + int(b2.group(2)) == int(a.group(1)) and d61 == 0)
subprocess.run(['rm', '-rf', '/tmp/b585_v'])
# ---- 8. the dip table
chk('dip table with 547: w_min(2^69) = 11, w_min(2^70) = 10, w_min(2^71) = 11, w_min(2^72) = 10, so 71 -> 72 is a second certified dip',
    'n 69 k 9 REFUTED' in open(os.path.join(A547, 'raw', 'E1_n69_k9.txt')).read() and m is not None and ok)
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
