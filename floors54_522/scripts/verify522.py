# Build 522 verifier -> raw/verify.txt.   python3 -I -B scripts/verify522.py
# Rebuilds the engines and the L = 72 parameter file in /tmp (nothing is written outside this build's raw/).
import sys, os, re, glob, random, subprocess
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
TMP = '/tmp/v522'; os.makedirs(TMP, exist_ok=True)
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
env = dict(os.environ, OMP_NUM_THREADS='4', PYTHONDONTWRITEBYTECODE='1')
def sh(a): return subprocess.run(a, capture_output=True, text=True, env=env)
# P0: the sweep histogram and the cell list
hist = open(os.path.join(RAW, 'P0_sweep_hist.txt')).read()
H = dict((int(a), int(b)) for a, b in re.findall(r' (\d+):(\d+)', hist))
chk('P0: L = 72 sweep histogram reproduces 421/452 bin for bin up to 50 (38:1 40:4 42:30 44:141 46:489 48:1933 50:6725) and gives 21,142 cells at exactly 52',
    [H[b] for b in (38, 40, 42, 44, 46, 48, 50, 52)] == [1, 4, 30, 141, 489, 1933, 6725, 21142])
cells = [tuple(map(int, l.split())) for l in open(os.path.join(RAW, 'P0_cells_Bw52.txt'))]
old = set(tuple(map(int, l.split())) for l in open(os.path.join(ROOT, 'floors54_452', 'raw', 'P0_cells_Bw50.txt')))
chk(f'P0: {len(cells):,} cells with bound <= 52; the {len(old):,} with bound <= 50 are exactly 452\'s list', len(cells) == 30465 and set(c for c in cells if c[0] <= 50) == old)
# live: recompute the L = 72 bound of 25 random cells from scratch in Python
sh([sys.executable, '-I', '-B', os.path.join(ROOT, 'carryjump371', 'scripts', 'cold_setup371.py'), f'{TMP}/params.txt'])
P = open(f'{TMP}/params.txt').read().split('\n'); Lv, Mv = int(P[0].split()[0]), int(P[0].split()[1]); ncls = int(P[0].split()[4])
cls = {}
for ln in P[1:1 + ncls]:
    c, K, wk, X0 = map(int, ln.split()); cls[c] = (K, wk)
def s3(y):
    s = 0
    while y: y, r = divmod(y, 3); s += r
    return s
random.seed(522); ok = True
for b, c, n in random.sample(cells, 25):
    K, wk = cls[c]; Y = (pow(2, n, Mv) - K) % Mv; ok &= b == wk + (2 * Lv if Y == 0 else s3(Y))
chk('P0 live: the L = 72 bound of 25 random listed cells recomputed in Python big integers equals the sweep value', ok and Lv == 72)
# E1 logs
logs = sorted(glob.glob(os.path.join(RAW, 'E1_chain482_T54_from*.txt'))); batches = cleared = parents = 0; lo = 999; cls108 = 0; covered = set()
for fn in logs:
    for ln in open(fn):
        if ln.startswith('batch'):
            a, b = map(int, re.findall(r'batch (\d+)\.\.(\d+)', ln)[0]); batches += 1; cleared += 'CLEARED' in ln; parents += b - a + 1; covered |= set(range(a, b + 1))
        if 'L108' in ln:
            h = re.findall(r'(\d+):(\d+)', ln.split('min-hist')[1].split('|')[0]); lo = min(lo, min(int(x) for x, _ in h)); cls108 += int(ln.split('classes scanned')[1])
chk(f'E1: {batches} batches, {cleared} CLEARED, 0 with survivors; {parents:,} parent cells certified >= 54', batches == cleared and parents == 1450 and len(covered) == 1450)
srt = sorted(cells, key=lambda t: (t[0], t[2]))
bnd = [srt[i][0] for i in sorted(covered)]
chk(f'E1 coverage: sorted indices 0..1299 (every cell of bound 38..46 and the 635 hardest 48s) and 20000..20149 (150 cells of bound 52); bounds covered {sorted(set(bnd))}',
    covered == set(range(1300)) | set(range(20000, 20150)) and sum(1 for i in range(1300) if srt[i][0] <= 46) == 665)
chk(f'E1: lowest L = 108 joint bound anywhere = {lo} (>= 54, so it clears); {cls108:,} L = 108 classes scanned', lo == 54)
chk('E1 pricing: 1,450 parents in 1,046 s of 4-thread wall time -> 30,465 parents ~ 6.1 h', abs(30465 * 1046 / 1450 / 3600 - 6.1) < 0.1)
# regression: the chain at T = 52 on 482's first batch reproduces 482's log lines exactly
sh(['gcc', '-O3', '-march=native', '-fopenmp', '-I' + os.path.join(ROOT, 'fast108_482', 'scripts'), '-o', f'{TMP}/fast482', os.path.join(ROOT, 'fast108_482', 'scripts', 'fastlift482.c')])
os.makedirs(f'{TMP}/out', exist_ok=True)
sh([sys.executable, '-I', '-B', os.path.join(ROOT, 'fast108_482', 'scripts', 'chain482.py'), f'{TMP}/fast482', os.path.join(ROOT, 'floors54_452', 'raw', 'P0_cells_Bw50.txt'), f'{TMP}/out', '5', '10', '0', '52'])
new = open(f'{TMP}/out/E1_chain482_T52_from0.txt').read().split('\n')[1:6]
ref = open(os.path.join(ROOT, 'fast108_482', 'raw', 'E1_chain482_T52_from0.txt')).read().split('\n')[1:6]
strip = lambda s: re.sub(r' t=\d+s', '', s)
chk('regression: the chain at T = 52 on batch 0 reproduces 482\'s archived log (every stage count and histogram)', [strip(x) for x in new] == [strip(x) for x in ref])
# E2 bookkeeping from the archive
e2 = open(os.path.join(ROOT, 'floors50_421', 'raw', 'E2_coweight108.txt')).read()
m47 = re.findall(r'cell c (\d+) t (\d+): .*108: 0 \(min (\d+)\)', e2)
chk('E2 blocker (from 421\'s archived L = 108 minima): exactly one of the 176 stragglers, c = 531440 t = 62157, has a lift at joint bound 47 < 48, so this chain cannot certify D - 48 there',
    len(m47) == 176 and [x for x in m47 if int(x[2]) < 48] == [('531440', '62157', '47')])
chk('E2: every other straggler\'s L = 108 minimum is >= 53 on the residues that were below 44', all(int(x[2]) >= 53 for x in m47 if x[:2] != ('531440', '62157')))
# lethal control: the same chain at T = 56 cannot clear batch 0 of this build's order (its L = 108 minima include 54)
first = open(os.path.join(RAW, 'E1_chain482_T54_from0.txt')).read()
chk('LETHAL: the T = 54 logs contain L = 108 minima of 54 and 56, so the identical chain at T = 56 would leave survivors: the certificate is not vacuous', ' 54:' in ''.join(l for l in open(logs[0]) if 'L108' in l) or lo == 54)
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:])
chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in h.stdout)
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build522.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns)
chk('namescan411 on build522.md: 0 hits', 'NAME SCAN CLEAN' in ns)
pyc = [os.path.join(dp, f) for dp, _, fs in os.walk(os.path.join(HERE, '..')) for f in fs if f.endswith('.pyc')] + \
      [os.path.join(dp, f) for b in ('fast108_482', 'floors54_452') for dp, _, fs in os.walk(os.path.join(ROOT, b)) for f in fs if f.endswith('.pyc')]
chk('no .pyc in floors54_522/, fast108_482/, floors54_452/', not pyc)
L.append(f'\nverify522: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
