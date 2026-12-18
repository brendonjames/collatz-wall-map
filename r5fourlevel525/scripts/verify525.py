# Build 525 verifier -> raw/verify.txt (and raw/harness.txt, raw/namescan.txt)
import sys, os, re, json, subprocess, random
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1]); npass += bool(ok); nfail += (not ok)
# --- P0: kernel vs exact big integers / 400-bit logs
subprocess.run(['gcc', '-O3', '-march=native', '-pthread', '-o', '/tmp/clash525', os.path.join(HERE, 'clash525.c'), '-lm'], check=True)
rows = '/tmp/v525_rows.txt'
with open(rows, 'w') as f:
    for a, b in ((1, 400), (10**6, 10**6 + 200), (19999999800, 20000000000)):
        f.write(subprocess.run(['/tmp/clash525', str(a), str(b), '0'], capture_output=True, text=True).stdout)
st = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'selftest525.py'), rows, os.path.join(RAW, 'P0_selftest.txt')], capture_output=True, text=True).stdout
m = re.search(r'rows (\d+) mismatches (\d+) least \(full weight - \(top\+bottom\)\) over k<=400: (\d+)', st)
chk(m and int(m.group(1)) == 802 and m.group(2) == '0' and int(m.group(3)) >= 0,
    f'P0 cross-check of the kernel on 802 values of k (k <= 400 with exact big integers, k ~ 1e6 and ~ 2e10 with 400-bit logs): {m.group(2) if m else "?"} mismatches; full weight - (top + bottom) >= {m.group(3) if m else "?"} on k <= 400')
inc = [l.split() for l in open(rows) if l.strip()]
chk(all(abs(int(r[1]) - int(r[2])) <= 1 for r in inc) and max(float(r[7]) for r in inc) < 0.05,
    f'incremental X (no re-anchor over up to 400 steps) stays within 1 unit of direct powl; max drift {max(float(r[7]) for r in inc):.2e}')
# --- E1
txt = open(os.path.join(RAW, 'E1_clash_k1_2e10.txt')).read()
bl = sorted(tuple(int(x) for x in g[:8]) + (float(g[8]),) for g in re.findall(r'BLOCK k (\d+)\.\.(\d+) killed (\d+) survivors (\d+) topkills (\d+) bottom (\d+) least (\d+) \(k (\d+)\) drift (\S+)', txt))
pre = 0
for b in bl:
    if b[0] == pre + 1: pre = b[1]
chk(pre == 12_800_000_000 and all(b[2] == b[1] - b[0] + 1 and b[3] == 0 for b in bl) and 'SURVIVOR' not in txt,
    f'E1: {len(bl)} completed blocks, contiguous k = 1..{pre:,} (a = 1458k <= {1458 * pre:,}): every a killed, 0 survivors')
chk(all(b[6] >= 7 for b in bl) and all(b[4] + b[5] == b[2] for b in bl), f'E1 bookkeeping: least lower bound {min(b[6] for b in bl)} >= 7 in every block; top kills + bottom rescues = block size; bottom rescues {sum(b[5] for b in bl)}')
chk(max(b[8] for b in bl) < 0.05, f'E1: largest drift of the incremental top window at a re-anchor (2048 steps) {max(b[8] for b in bl):.3e} < 0.05 units (slop budget 1 unit)')
chk(pre >= 10 * 2_000_000_000 * 0.64, f'E1 reaches {pre / 2e9:.1f} x the 481 range (k <= 2e9)')
# --- E1 lethal: numbers that DO have signed ternary weight <= 6 must not be killed by the same two windows (Python model of the kernel)
src = open(os.path.join(HERE, 'selftest525.py')).read().split('rows = ')[0]
NS = {'__name__': 'st'}; sys.argv_save = sys.argv; exec(compile(src, 'selftest525.py', 'exec'), NS)
rnd = random.Random(525); bad = 0
for _ in range(200):
    n = rnd.randrange(200, 900); ex = sorted(rnd.sample(range(1, n), 5)) + [n]
    N = sum(rnd.choice((1, -1)) * 3 ** e for e in ex[:-1]) + 3 ** n
    dg = NS['digits3'](N); top_e = len(dg) - 1; Aex = 0
    for x in reversed(dg[top_e + 1 - 30:]): Aex = Aex * 3 + x
    top = min(NS['bal_weight'](Aex + d) for d in range(-5, 6)); bot = NS['cost_mod'](N % 3 ** 44, 44)
    if top + bot >= 7: bad += 1
chk(bad == 0, f'E1 lethal: 200 planted numbers of signed ternary weight 6 (spread exponents) are never killed by the top + bottom windows ({bad} wrongly killed)')
# --- E2
subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/lift525', os.path.join(HERE, 'lift525.c')], check=True)
LA = '5,7,13,17,19,37,73,97,193,577,769'
pl = []
for s in (1, 2, 3):
    o = subprocess.run(['/tmp/lift525', '1152', LA, '1153', '257,18433,p2^11', '12289,147457,p2^13', 'plant', str(s)], capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS='2')).stdout
    pl.append('ALIVE' in o.split('PLANT:')[-1] and 'recheck OK' in o)
open(os.path.join(RAW, 'E2_plants.txt'), 'w').write(f'planted random tuples mod 18432, seeds 1..3: ALIVE at level D with plain-pow recheck: {pl}\n')
chk(all(pl), f'E2 lethal: 3/3 planted tuples mod 18432 found ALIVE through levels A..D with a plain-pow recheck ({sum(pl)}/3)')
# 420's a = 1152 witness: passes every 4608 lens; every one of its 4096 lifts to 18432 fails D in all 8 sub-classes
wx, wc = (4176, 3744, 869), (1152, 4032, 4032)
def lhs(m, D, a): return (m - 512 % m) % m if D else (pow(2, a + 9, m) - 512) % m
def ok(ms, a, X, C): return all(sum(pow(3, X[r], m) * (pow(3, C[r], m) - 1) for r in range(3)) % m == lhs(m, D, a) for m, D in ms)
M4608 = [(int(p), 0) for p in LA.split(',')] + [(1153, 0), (257, 0), (18433, 0), (2048, 11)]
MD = [(12289, 0), (147457, 0), (8192, 13)]
w_ok = ok(M4608, 1152, wx, wc); live = 0
import itertools
for i in range(8):
    a = 1152 + 2304 * i
    for lx in itertools.product(range(4), repeat=3):
        for lc in itertools.product(range(4), repeat=3):
            X = [wx[r] + 4608 * lx[r] for r in range(3)]; C = [wc[r] + 4608 * lc[r] for r in range(3)]
            if ok(MD, a, X, C): live += 1
chk(w_ok and live == 0, f"E2 regression: 420's a = 1152 witness passes all 15 lenses at 4608 ({w_ok}); 0 of 8 x 4096 lifts survive the D lenses ({live}), as 451 found")
pr = open(os.path.join(RAW, 'E2_price_a1152.txt')).read()
m = re.search(r'sorted A-triples (\d+), B-surviving lift triples \(weighted by orderings\) (\d+)', pr)
chk(m and int(m.group(1)) == 5321520 and int(m.group(2)) == 1237075776, f'E2 pricing on record: {m.group(1) if m else "?"} sorted A-triples, {m.group(2) if m else "?"} ordered B-level lift triples at the blind target (no class verdict claimed)')
chk('r5ghost420.c does not compile' in open(os.path.join(HERE, 'lift525.c')).read(), 'lift525.c documents why it is built on r5kill420.c (the queue-named r5ghost420.c has a brace mismatch)')
# --- housekeeping
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build525.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build525.md: 0 hits')
pyc = [os.path.join(dp, f) for b in ('r5fourlevel525', 'r5clash481', 'r5kill420', 'r5zero451') for dp, _, fs in os.walk(os.path.join(ROOT, b)) for f in fs if f.endswith('.pyc')]
chk(not pyc, 'no .pyc in r5fourlevel525 / r5clash481 / r5kill420 / r5zero451')
L.append(f'\nverify525: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
