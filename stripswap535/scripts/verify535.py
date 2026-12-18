"""Build 535 verify: rebuilds raw/verify.txt (+ harness.txt, namescan.txt).  usage: python3 -I -B stripswap535/scripts/verify535.py"""
import os, sys, subprocess, time, random, re, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import pins535 as P
from gmpy2 import mpz
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    npass += bool(ok); nfail += (not ok); L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
rd = lambda f: open(os.path.join(RAW, f)).read()
# P0
b = rd('P0_brute_L40.txt')
chk('every one has k odd and both pins exact' in b and 'with L >= 9: 0' in b and 'largest L among them: 8' in b,
    'P0: brute force over every slice L <= 40 (all U), m = 3, 5, 7: every strip-type hit has k odd and both valuation pins exact; |k| = 1 hits stop at L = 8')
P.brute(18, '/tmp/v535_b.txt'); chk('every one has k odd' in open('/tmp/v535_b.txt').read(), 'P0: fresh brute rerun to L = 18 (asserts the identity and both pins on every hit)')
lt = rd('P0_lte_n3000.txt')
chk('n <= 3000: mismatches 0' in lt, 'P0: the valuation formulas for v_2(m^n -+ 1), v_m(2^n -+ 1) hold for n <= 3000, m = 3, 5, 7')
# E1 unit
u = rd('E1_unit_k1.txt')
chk(u.count('|D| > mL + 8U everywhere') == 3 and u.count('25000 < L <= 1000000') == 3,
    'E1: |k| = 1 impossible on every floor/ceil slice 9 <= L <= 25,000 (exact) and to L = 10^6 (256-bit interval arithmetic), m = 3, 5, 7')
# E1 sweep
hit = 0; strips = {}
for m in (3, 5, 7):
    s = rd(f'E1_sweep_m{m}_L25000.txt'); hit += 'hits: none' not in s
    strips[m] = int(re.search(r'close strip: (\d+)', s).group(1))
chk(hit == 0, f'E1: close strip swept by odd k to L = 25,000: 0 hits for m = 3, 5, 7 (strip slices {strips[3]}, {strips[5]}, {strips[7]})')
chk(abs(strips[3] / 49984 - (1 - 0.452)) < 0.01, f'E1: strip share for m = 3 is {strips[3] / 49984:.3f}, the complement of 495\'s 45.2% size-killed share')
t0 = time.time(); fresh = [P.sweep(m, 5000, f'/tmp/v535_s{m}.txt') for m in (3, 5, 7)]
r495 = [open(os.path.join(ROOT, 'allLgap495', 'raw', f'E1_d2_m{m}_L5000.txt')).read() for m in (3, 5, 7)]
chk(fresh == [[], [], []] and all('candidates (d = 2 not excluded): none' in r for r in r495),
    f'E1 regression: fresh pin sweep to L = 5000 is empty, agreeing with 495\'s independent residue-hash scan ({time.time() - t0:.1f} s)')
low = P.sweep(3, 8, '/tmp/v535_low.txt', 3)
chk((8, 5, 2, 1, 2, 1) in low and len(low) == 12, 'lethal: on L <= 8 the sweep finds all 12 m = 3 hits, including (8, 5): 3^2 + 2^2 = 1 * 13')
# planted solutions at large L, every branch of the solver
rng = random.Random(535); planted = found = 0; branch = set()
for m in (3, 5, 7):
    S = P.Solver(m, 4000, 0)
    for _ in range(400):
        Lp = rng.randint(3000, 6000); U = int(Lp / math.log2(m))
        a = rng.randint(1, U - 1)
        bb = rng.choice([rng.randint(1, Lp - 2), min(Lp - 2, max(1, int(a * math.log2(m)) + rng.choice((-1, 0, 1))))])
        sg = rng.choice((1, -1)); T = S.pw[a] + sg * (mpz(1) << bb)
        planted += 1; found += (a, sg, bb) in S.solve(T, Lp, U)
        branch.add((sg, T > 0, abs(T).bit_length() < S.pw[a].bit_length() - 1))
chk(found == planted and len(branch) >= 4, f'lethal: {planted} planted m^a + s 2^b at L in [3000, 6000] all recovered, across {len(branch)} solver branches (incl. near-miss cancellations)')
# E2
e = [x for x in rd('E2_cycles_L51_60.txt').split('\n') if x.startswith('m=')]
prim = sum(int(re.search(r'primitive \(period L\): (\d+)', x).group(1)) for x in e)
rss = max(float(re.search(r'peak RSS (\d+) MB', x).group(1)) for x in e)
known = {3: {(1, 2), (-5, 3), (-17, 11)}, 5: {(1, 5), (13, 7), (17, 7), (-1, 2)}}
cyc_ok = all(set(eval(re.search(r'cycles (\[.*?\]);', x).group(1))) <= known[int(x[2])] for x in e)
chk(len(e) == 40, 'E2: all 40 floor/ceil slices of 3x+1 and 5x+1 with 51 <= L <= 60 scanned')
chk(prim == 0 and cyc_ok, 'E2: 0 primitive cycles; every word with D | N(w) is a repeat of a known small cycle')
chk(rss < 1536, f'E2: engine peak resident memory {rss:.0f} MB < 1.5 GB')
subprocess.run(['gcc', '-O2', '-o', '/tmp/v535_new', os.path.join(HERE, 'mitm535.c')], check=True)
subprocess.run(['gcc', '-O2', '-o', '/tmp/v535_old', os.path.join(ROOT, 'allLgap495', 'scripts', 'mitm495.c')], check=True)
agree = True
for a in ((3, 22, 14), (5, 28, 12), (3, 33, 21), (5, 35, 15), (3, 44, 28), (5, 42, 18)):
    o1 = sorted(x for x in subprocess.run(['/tmp/v535_new', *map(str, a), '2'], capture_output=True, text=True).stdout.split('\n') if x.startswith('HIT'))
    o2 = sorted(x for x in subprocess.run(['/tmp/v535_old', *map(str, a)], capture_output=True, text=True).stdout.split('\n') if x.startswith('HIT'))
    agree &= o1 == o2
chk(agree, 'E2: segmented engine (forced to 2 MB segments) gives exactly 495\'s hit masks on 6 slices L = 22..44')
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build535.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build535.md: 0 hits')
CUT = time.mktime(time.strptime('2026-12-18', '%Y-%m-%d'))
pyc = [os.path.normpath(os.path.join(dp, f_)) for b_ in ('stripswap535', 'allLgap495', 'swapgap466', 'swapwalk428') for dp, _, fs in os.walk(os.path.join(ROOT, b_)) for f_ in fs if f_.endswith('.pyc')]
bad = [x for x in pyc if '/stripswap535/' in x or os.path.getmtime(x) >= CUT]
chk(not bad, f'no .pyc in stripswap535 and none written into the read-only deps ({len(pyc)} pre-existing archive .pyc)')
L.append(f'\nverify535: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
