"""Build 533 verify: rebuilds raw/verify.txt (+ harness.txt, namescan.txt).  usage: python3 -I -B nextladders533/scripts/verify533.py"""
import os, sys, json, subprocess, time, random
sys.dont_write_bytecode = True
import gmpy2
from gmpy2 import mpz
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    npass += bool(ok); nfail += (not ok); L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
def orbit(b):
    x = mpz(3) ** b; n = K = 0
    while x != 1:
        x = 3 * x + 1; n += 1; s = gmpy2.bit_scan1(x); x >>= s; K += s
    return n, K
rows = {}
for l in open(os.path.join(RAW, 'E1_walk_b80000.txt')):
    b, n, K = map(int, l.split()); rows[b] = (n, K)
chk(sorted(rows) == list(range(80001)), 'E1 walk: one row for every b = 0..80000')
random.seed(533); sample = list(range(0, 70)) + [62, 63, 64, 65] + random.sample(range(70, 80001), 25)
bad = [b for b in sample if orbit(b) != rows[b]]
chk(not bad, f'E1 walk: {len(sample)} rows (b < 70 and 25 random b up to 80000) re-walked in gmpy2 big integers: all agree')
chk(all(rows[b][0] + b == 306 and rows[b][1] == 485 for b in (62, 63, 64, 65)), "E1: 3^62..3^65 land on (306, 485), as in 491")
# lethal: a single corrupted row must be caught by the same comparison
b0 = sample[-1]; corrupt = (rows[b0][0] + 1, rows[b0][1])
chk(orbit(b0) != corrupt, 'lethal: a walk row with one extra odd step is caught by the big-integer re-walk')
# fresh compile + rerun of a block, compared with the archive
c = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/v533_ladder', os.path.join(HERE, 'ladder533.c')], capture_output=True)
fr = subprocess.run(['/tmp/v533_ladder', '20000', '20400'], capture_output=True, text=True, timeout=600).stdout
frows = {int(l.split()[0]): tuple(map(int, l.split()[1:])) for l in fr.splitlines()}
chk(c.returncode == 0 and frows and all(frows[b] == rows[b] for b in frows), f'E1: ladder533.c recompiled; b = 20000..20400 rerun identical ({len(frows)} rows)')
p = json.load(open(os.path.join(RAW, 'E1_pairs.json')))
chk(p['gate'] == 185757, f'P0: {p["gate"]} gate pairs (N, K) with N <= 80000 and 3^N < 2^K < 5 * 3^N')
chk(p['npairs'] == 154 and p['ingate'] == 153, f'E1: the 80,001 seeds 3^b land on only {p["npairs"]} distinct pairs with N <= 80000; {p["ingate"]} of them are gate pairs')
chk(p['unique306'] and abs(p['nxt'][2] - 0.0046290448) < 1e-9, f'E1: (306, 485) is the only non-trivial landing with eps < 0.0015 below N = 80000 (by the gate this covers every positive integer); next softest ({p["nxt"][0]}, {p["nxt"][1]}) at eps {p["nxt"][2]:.6f}')
chk(all(not landed for N, K, x, landed in p['records'] if N > 306), 'E1: no record-soft gate pair beyond (306, 485) is landed (up to (79335, 125743), eps 5.3e-6)')
# E2
fr = subprocess.run([os.path.join('/tmp', 'v533_tie')] if False else ['bash', '-c', f'gcc -O3 -march=native -fopenmp -o /tmp/v533_tie {os.path.join(HERE, "tie533.c")} && /tmp/v533_tie 7 220'], capture_output=True, text=True, timeout=600).stdout
chk(fr.strip() == open(os.path.join(RAW, 'E2_tie_m7.txt')).read().strip(), 'E2: tie533.c recompiled; the exhaustive m* = 7 run (1,835,008 integers) is identical')
hz = json.load(open(os.path.join(RAW, 'E2_hazard.json')))
r10 = {a: (v, u, r, z) for a, v, u, r, z in hz['10']['rows']}
chk(r10[56][3] > 3 and r10[64][3] > 3 and abs(r10[48][2] - 0.125) < 0.001, f'E2 m* = 10 (all 939,524,096 integers): level-1 hazard 0.1250 to post-seam age 47, then {r10[56][2]:.4f} (56-63) and {r10[64][2]:.4f} (64-71): the rise 491 sampled')
pre = all(abs(r - 0.125) < 0.0005 for M in hz for a, v, u, r, z in hz[M]['rows'] if a < 0 and v > 10 ** 4)
chk(pre, 'E2: before the seam, every m* with enough visits has level-1 hazard within 0.0005 of 1/8 (the digits are uniform there)')
chk(hz['8']['onset'] is None and hz['9']['onset'] is None, 'E2: at m* = 8, 9 the 3-sigma onset rule fires nowhere: the onset is NOT fixed in post-seam age (MEASURED, exhaustive)')
# harness, namescan, pyc
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build533.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build533.md: 0 hits')
CUT = time.mktime(time.strptime('2026-12-18', '%Y-%m-%d'))
pyc = [os.path.normpath(os.path.join(dp, f_)) for b_ in ('nextladders533', 'door971_491', 'door5461_462', 'softtree441') for dp, _, fs in os.walk(os.path.join(ROOT, b_)) for f_ in fs if f_.endswith('.pyc')]
badp = [q for q in pyc if '/nextladders533/' in q or os.path.getmtime(q) >= CUT]
chk(not badp, f'no .pyc in nextladders533 and none written into the read-only deps ({len(pyc)} pre-existing archive .pyc)')
L.append(f'\nverify533: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
