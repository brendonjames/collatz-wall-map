"""Build 531 verify: rebuilds raw/verify.txt (+ harness.txt, namescan.txt).  usage: python3 -I -B dip70close_531/scripts/verify531.py"""
import os, sys, re, subprocess, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    npass += bool(ok); nfail += (not ok); L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
# ---- P0
g = open(os.path.join(RAW, 'P0_gapcheck.txt')).read()
chk('TOTAL 16446 cases' in g and ': 0 mismatches' in g and 'KILLED' in g and 'NOT KILLED' not in g, 'P0: every point of 16,446 (alpha, N) cases has exactly its predicted gap (delta_k / g / g - delta_k by band); the band-swap control is killed')
r = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'gap531.py'), '300', '/tmp/v531_gap.txt'], capture_output=True, text=True, env=env, timeout=600).stdout
chk(': 0 mismatches' in r and 'KILLED' in r and 'NOT KILLED' not in r, 'P0: fresh rerun to N = 300 agrees')
# ---- engine build, lethal control, quick regression
b = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/v531_wmin', os.path.join(HERE, 'wmin531.c')], capture_output=True, text=True)
chk(b.returncode == 0, 'wmin531.c compiles')
q = subprocess.run(['/tmp/v531_wmin', '53', '7', '8', '14', '7', '146965', '60'], capture_output=True, text=True, timeout=300, env=dict(env, OMP_NUM_THREADS='4')).stdout
chk('n 53 k 7 REFUTED' in q and 'n 53 k 8 WITNESS' in q and 'sumcheck 1' in q, 'fresh regression n = 53: 7 units refuted, 8-unit witness (w = 9, as in 442 / 490)')
lt = subprocess.run(['/tmp/v531_wmin', '53', '8', '8', '14', '7', '146965', '60'], capture_output=True, text=True, timeout=300, env=dict(env, OMP_NUM_THREADS='4', WMIN_LETHAL='1')).stdout
chk('n 53 k 8 REFUTED' in lt, 'lethal: an unsound table (every M1 cost + 1) falsely refutes 8 units at n = 53, where a witness exists; the real table does not')
# ---- archived regression and the n = 69 run
reg = open(os.path.join(RAW, 'E1_regression.txt')).read()
want = [('53', '7', 'REFUTED'), ('53', '8', 'WITNESS'), ('62', '7', 'REFUTED'), ('62', '8', 'WITNESS'), ('61', '8', 'REFUTED'), ('61', '9', 'WITNESS'),
        ('63', '8', 'REFUTED'), ('63', '9', 'WITNESS'), ('64', '8', 'REFUTED'), ('64', '9', 'WITNESS')]
ok = all(re.search(rf'^n {n} k {k} {v}', reg, re.M) for n, k, v in want)
chk(ok, 'E1 regression (2^14 3^7 + 146965): 53, 61, 62, 63, 64 give exactly the archived outcomes of 442 / 461 / 490 (0 false prunes)')
cut2 = [int(x) for x in re.findall(r'cutM2 (\d+)', reg)]
chk(cut2 and max(cut2) == 0, 'E1: the odd modulus 146965 never cuts a node (its cost table tops out at 3)')
def resum(text):
    ok = True; cnt = 0
    for m in re.finditer(r'^n (\d+) k \d+ WITNESS .*?terms (.*?) count', text, re.M):
        n = int(m.group(1)); s = 1
        for a, b_ in re.findall(r'2\^(\d+)\*3\^(\d+)', m.group(2)): s += 2 ** int(a) * 3 ** int(b_)
        ok &= s == 2 ** n; cnt += 1
    return ok, cnt
ok, cnt = resum(reg)
chk(ok and cnt == 5, f'every regression witness re-sums to 2^n in big integers ({cnt})')
t61 = re.search(r'n 61 k 8 REFUTED nodes (\d+) .*?\(([\d.]+) s\)', reg)
chk(t61 and float(t61.group(2)) < 30, f'speed: 8-unit refutation at n = 61 in {t61.group(2)} s with the 2^14 3^7 table (461 archived 117 s; 490 table on this machine 147.8 s)')
n69 = open(os.path.join(RAW, 'E2_n69.txt')).read()
chk('n 69 k 8 REFUTED' in n69, 'E2: 8 units refuted at n = 69, so w_min(2^69) >= 10 (490 had >= 9)')
k9 = re.search(r'^n 69 k 9 (\w+)', n69, re.M)
chk(k9 is not None, f'E2: 9 units at n = 69: {k9.group(1) if k9 else "no line"} (REFUTED would certify w_min(2^69) = 11 and the dip at 70)')
w70 = open(os.path.join(ROOT, 'dbnsdip490', 'raw', 'E1_scan_65_84.txt')).read()
ok70, c70 = resum('\n'.join(l for l in w70.splitlines() if l.startswith('n 70 ')))
chk(ok70 and c70 == 1, "w_min(2^70) <= 10: 490's 9-unit witness re-sums to 2^70")
# ---- harness, namescan, pyc
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build531.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build531.md: 0 hits')
CUT = time.mktime(time.strptime('2026-12-18', '%Y-%m-%d'))
pyc = [os.path.normpath(os.path.join(dp, f_)) for b_ in ('dip70close_531', 'dbnsdip490', 'dbns64close_461', 'dbns64_442') for dp, _, fs in os.walk(os.path.join(ROOT, b_)) for f_ in fs if f_.endswith('.pyc')]
bad = [p for p in pyc if '/dip70close_531/' in p or os.path.getmtime(p) >= CUT]
chk(not bad, f'no .pyc in dip70close_531 and none written into the read-only deps ({len(pyc)} pre-existing archive .pyc)')
L.append(f'\nverify531: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
