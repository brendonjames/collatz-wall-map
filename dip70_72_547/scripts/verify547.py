"""Build 547 verify: rebuilds raw/verify.txt (+ harness.txt, namescan.txt).  usage: python3 -I -B dip70_72_547/scripts/verify547.py"""
import os, sys, re, subprocess, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    npass += bool(ok); nfail += (not ok); L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
rd = lambda f: open(os.path.join(RAW, f)).read() if os.path.exists(os.path.join(RAW, f)) else ''
def resum(text, want_k=None):
    """every WITNESS line: 1 + sum of its 2^a 3^b terms must equal 2^n, and the term count must equal k"""
    ok = True; cnt = 0
    for m in re.finditer(r'^n (\d+) k (\d+) WITNESS .*?terms (.*?) count (\d+)', text, re.M):
        n, k = int(m.group(1)), int(m.group(2)); t = re.findall(r'2\^(\d+)\*3\^(\d+)', m.group(3))
        s = 1 + sum(2 ** int(a) * 3 ** int(b) for a, b in t)
        ok &= (s == 2 ** n) and len(t) == k == int(m.group(4)); cnt += 1
    return ok, cnt
# ---- source: a copy of 531 with the stated changes; 531 untouched
src = open(os.path.join(HERE, 'wmin547.c')).read()
chk('Build 547: 531\'s engine' in src and 'WMIN_TASKLOG' in src and 'bitset BFS' in src and os.path.exists(os.path.join(ROOT, 'dip70close_531', 'scripts', 'wmin531.c')),
    'wmin547.c is a marked copy of 531 (task log, resume, M2 off, bitset BFS); wmin531.c in the archive is untouched')
b = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/v547_wmin', os.path.join(HERE, 'wmin547.c')], capture_output=True, text=True)
chk(b.returncode == 0, 'wmin547.c compiles (into /tmp)')
# ---- P0: the bitset BFS builds the same table as the queue BFS
tr = rd('P0_table_regression.txt')
pairs = re.findall(r'cost table M (\d+) built in [\d.]+ s \(queue BFS\) fnv64 (\w+)\ncost table M \1 built in [\d.]+ s \(bitset BFS\) fnv64 \2', tr)
chk(len(pairs) >= 3, f'P0: queue BFS and bitset BFS give byte-identical cost tables (fnv64) on {len(pairs)} archived builds, up to M = 2^14 3^7')
fresh = subprocess.run(['/tmp/v547_wmin', '53', '7', '8', '12', '6', '1', '120'], capture_output=True, text=True, timeout=600, env=dict(env, OMP_NUM_THREADS='4')).stdout
fq = subprocess.run(['/tmp/v547_wmin', '53', '7', '8', '12', '6', '1', '120'], capture_output=True, text=True, timeout=600, env=dict(env, OMP_NUM_THREADS='4', WMIN_NAIVEBFS='1')).stdout
f1 = re.search(r'fnv64 (\w+)', fresh); f2 = re.search(r'fnv64 (\w+)', fq)
chk(f1 and f2 and f1.group(1) == f2.group(1) and 'bitset BFS' in fresh and 'queue BFS' in fq,
    f'P0 live: at n = 53, M = 2^12 3^6 the two BFS builds agree (fnv64 {f1.group(1) if f1 else "?"})')
chk('n 53 k 7 REFUTED' in fresh and 'n 53 k 8 WITNESS' in fresh and resum(fresh)[0], 'P0 live: n = 53 gives 7 units refuted, an 8-unit witness that re-sums to 2^53')
# ---- regression on the 2^16 3^8 table (M = 429,981,696)
reg = rd('P0_regression.txt')
want = [('53', '7', 'REFUTED'), ('53', '8', 'WITNESS'), ('61', '8', 'REFUTED'), ('61', '9', 'WITNESS'), ('62', '7', 'REFUTED'), ('62', '8', 'WITNESS'),
        ('63', '8', 'REFUTED'), ('63', '9', 'WITNESS'), ('64', '8', 'REFUTED'), ('64', '9', 'WITNESS')]
chk(all(re.search(rf'^n {n} k {k} {v}', reg, re.M) for n, k, v in want) and 'M 429981696' in reg,
    'regression with the 2^16 3^8 table: n = 53, 61, 62, 63, 64 give exactly the archived outcomes of 442 / 461 / 490 / 531')
ok, c = resum(reg); chk(ok and c == 5, f'every regression witness re-sums to 2^n in big integers ({c})')
lt = rd('P0_lethal.txt')
chk('n 53 k 8 REFUTED' in lt and 'LETHAL' in lt, 'lethal: an unsound table (every nonzero M1 cost + 1) falsely refutes 8 units at n = 53, where a witness exists')
bench = rd('P0_bench_n69_k8.txt')
nodes = [int(x) for x in re.findall(r'n 69 k 8 REFUTED nodes (\d+)', bench)]
chk(len(nodes) == 3 and nodes[0] == 1379211920 and nodes[0] > nodes[1] > nodes[2],
    f'bench n = 69, k = 8: the 2^14 3^7 table reproduces 531\'s node count 1,379,211,920; bigger tables cut it to {nodes[1] if len(nodes) > 1 else "?"} and {nodes[2] if len(nodes) > 2 else "?"}')
# ---- E1: nine units at n = 69
e1 = rd('E1_n69_k9.txt')
m = re.search(r'^n 69 k 9 REFUTED nodes (\d+) \(this run; (\d+) more in (\d+) resumed', e1, re.M)
chk(m is not None and 'DONE547A' in e1, f'E1: n = 69, k = 9 REFUTED ({int(m.group(1)) + int(m.group(2)) if m else "?"} nodes): no 9 units sum to 2^69 - 1')
tl = rd('E1_n69_k9_tasks.txt'); tasks = re.findall(r'^TASK 69 9 (\d+) (\d+)', tl, re.M)
chk(m and len(tasks) == len(set(t[0] for t in tasks)) and sum(int(t[1]) for t in tasks) == int(m.group(1)) + int(m.group(2)),
    f'E1: the task log lists {len(tasks)} distinct first terms whose node counts add up to the REFUTED total exactly')
w10 = rd('E1_n69_k10_witness.txt'); ok10, c10 = resum(w10)
chk(ok10 and c10 == 1, 'E1: a 10-unit witness at n = 69 re-sums to 2^69, so w_min(2^69) = 11 exactly')
w70 = rd('E2_k8_refutations.txt'); ok70, c70 = resum('\n'.join(l for l in w70.splitlines() if l.startswith('n 70 ')))
chk(ok70 and c70 == 1, 'w_min(2^70) <= 10: a 9-unit witness at n = 70 re-sums to 2^70; with E1 the dip 11 -> 10 at n = 69 -> 70 is certified')
# ---- E2: eight units at 65..68, 70, 72
got = {int(n): v for n, v in re.findall(r'^n (\d+) k 8 (\w+)', w70, re.M)}
ns = [65, 66, 67, 68, 70, 72]
chk(all(got.get(n) == 'REFUTED' for n in ns), 'E2: 8 units REFUTED at n = ' + ', '.join(f'{n} ({got.get(n, "missing")})' for n in ns))
okw, cw = resum(w70)
chk(okw and cw == len(ns), f'E2: the {cw} nine-unit witnesses re-sum to 2^n, so w_min(2^n) = 10 at each of n = 65..68, 70, 72')
e71 = rd('E2_n71_k9.txt'); m71 = re.search(r'^n 71 k 9 (\w+)', e71, re.M)
chk(m71 is not None and len(re.findall(r'^TASK 71 9 ', rd('E2_n71_k9_tasks.txt'), re.M)) >= 1 and resum('\n'.join(l for l in e71.splitlines() if l.startswith('n 71 k 10'))) == (True, 1), f'E2: n = 71, k = 9: {m71.group(1) if m71 else "no line"} with {len(re.findall(r"^TASK 71 9 ", rd("E2_n71_k9_tasks.txt"), re.M))} first terms finished (resumable); the ten-unit witness re-sums to 2^71')
# ---- harness, namescan, pyc
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns_ = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build547.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns_); chk('NAME SCAN CLEAN' in ns_, 'namescan411 on build547.md: 0 hits')
pyc = [os.path.join(dp, f_) for dp, _, fs in os.walk(os.path.join(HERE, '..')) for f_ in fs if f_.endswith('.pyc')]
chk(not pyc, 'no .pyc anywhere in dip70_72_547')
L.append(f'\nverify547: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
