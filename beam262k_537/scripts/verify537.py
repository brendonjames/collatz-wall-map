#!/usr/bin/env python3
"""Build 537 verify.  Writes raw/verify.txt, raw/harness.txt and raw/namescan.txt.  usage: python3 -I -B beam262k_537/scripts/verify537.py
Recompiles both engines into a temp dir (never into the archive), replays the W = 1024 replica live, walks every new floor exactly,
and checks the B = 67 cone census against an independent Python walk."""
import sys, os, subprocess, tempfile, time, ast
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
L = []; NP = NF = 0
def chk(ok, label):
    global NP, NF
    NP += bool(ok); NF += (not ok); L.append(('[PASS] ' if ok else '[FAIL] ') + label); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='4')
def klines(fn): return [l.split(' bits ')[1].strip() + ' ' + l.split()[3] for l in open(fn) if l.startswith('K ')]
def rows(fn): return {int(l.split()[1]): l for l in open(fn) if l.startswith('K ')}
def kv(line, field): p = line.split(); return p[p.index(field) + 1]
tmp = tempfile.mkdtemp()
beam = os.path.join(tmp, 'cbeam537'); tree = os.path.join(tmp, 'tree537')
c1 = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', beam, os.path.join(HERE, 'cbeam537.c'), '-lm'], capture_output=True, text=True)
c2 = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', tree, os.path.join(HERE, 'tree537.c'), '-lm'], capture_output=True, text=True)
chk(c1.returncode == 0 and c2.returncode == 0, 'both engines compile from scripts/ into a temp dir')
# P0: the pool-free selection replays 431's W = 1024 beam exactly, stored and live
ref = klines(os.path.join(ROOT, 'cbeam431', 'raw', 'rep1024.txt'))
chk(klines(os.path.join(RAW, 'E1_W1024_replica.txt')) == ref and len(ref) == 146, 'P0 stored: the pool-free engine at W = 1024 reproduces 431 on all 146 levels (L and seed bits)')
hdr = open(os.path.join(RAW, 'E1_W1024_replica.txt')).readline().split()
g = lambda k: hdr[hdr.index(k) + 1]
lf = os.path.join(tmp, 'rep1024.txt')
args = [beam, 'beam', '1024', '150', g('w1'), g('lamP'), g('lamM'), g('lamA'), g('POL'), g('CMAX'), lf] + hdr[hdr.index('seeds') + 1:]
subprocess.run(args, capture_output=True, text=True, env=env, cwd=tmp); live = open(lf).read()
lv = [l.split(' bits ')[1].strip() + ' ' + l.split()[3] for l in live.split('\n') if l.startswith('K ')]
chk(lv == ref, f'P0 live: rerunning the engine at W = 1024 now gives the same 146 levels ({len(lv)} lines)')
# E1: the W = 262,144 run
R = rows(os.path.join(RAW, 'E1_W262144.txt'))
chk(sorted(R) == list(range(5, 151)) and int(kv(R[150], 'L')) == 23379, f'E1: W = 262,144 ran to K = 150 (146 levels); L(150) = {kv(R[150], "L")}')
rss = int(kv(R[150], 'rss').rstrip('MB')); t = int(kv(R[150], 't').rstrip('s'))
chk(rss < 2 * 852, f'E1: peak RSS {rss} MB, below twice 497\'s W = 131,072 peak (852 MB), so the pool is gone; the 950 MB target is NOT met ({rss} MB)')
B497 = rows(os.path.join(ROOT, 'streambeam497', 'raw', 'E1_W131072_peak.txt'))
same = [k for k in R if k in B497 and kv(R[k], 'L') == kv(B497[k], 'L') and R[k].split(' bits ')[1] == B497[k].split(' bits ')[1]]
never_below = all(int(kv(R[k], 'L')) >= int(kv(B497[k], 'L')) for k in R if k in B497)
chk(never_below and all(k in same for k in range(136, 151)), f'E1: the wider beam is never below W = 131,072 at any K, and from K = 136 to 150 it holds the very same seeds ({len(same)} of 146 levels identical)')
T = open(os.path.join(RAW, 'E1_table.txt')).read()
Lw = {w: int(kv(rows(f)[150], 'L')) for w, f in ((32768, os.path.join(ROOT, 'cbeam431', 'raw', 'E1_W32768_h.txt')), (65536, os.path.join(ROOT, 'diversebeam468', 'raw', 'E1_W65536_peak_cap0.txt')),
                                                  (131072, os.path.join(ROOT, 'streambeam497', 'raw', 'E1_W131072_peak.txt')), (262144, os.path.join(RAW, 'E1_W262144.txt')))}
g = [Lw[65536] - Lw[32768], Lw[131072] - Lw[65536], Lw[262144] - Lw[131072]]
chk(g == [61, 115, 0] and 'gain in L(150) per width doubling: 61, 115, 0' in T, f'E1 plateau test: L(150) gains per doubling 32k -> 65k -> 131k -> 262k are {g}')
r = {int(l.split()[1]): int(l.split()[3]) for l in open(os.path.join(RAW, 'E1_W262144.txt')) if l.startswith('K ')}
s = [(r[150] - r[50]) / 100, (r[150] - r[100]) / 50, (r[150] - r[125]) / 25]
chk(all(abs(x - 161) <= 1 for x in s), 'E1 late slope at W = 262,144: ' + ', '.join(f'{x:.1f}' for x in s) + ' (K = 50, 100, 125 to 150), all within 161 +- 1')
# floors
V = open(os.path.join(RAW, 'VERIFY_BEST_floors537.txt')).read(); F = open(os.path.join(RAW, 'BEST_floors537.txt')).read().splitlines()
chk(V.strip().endswith('ALL OK') and V.count('exact prefixes ok True  step L+1 leaves cone True') == len(F) == 15, f'E1 floors: all {len(F)} new floors certified ALL OK by collatzjump345/verify345.py')
def T3(y): return (3 * y + 1) >> 1 if y & 1 else y >> 1
def life(x, L):
    y, p3, p2 = x, 1, 1
    for tt in range(1, L + 1):
        if y & 1: p3 *= 3
        y = T3(y); p2 <<= 1
        if not (p3 >= p2 and y >= x): return False
    return 3 ** 0 >= 0
ok = True
for ln in F[:3]:
    bits = ast.literal_eval(ln[ln.index('bits') + 5:].strip()); x = sum(1 << b for b in bits); ok &= life(x, int(ln.split()[3])) and bin(x).count('1') == int(ln.split()[1])
chk(ok, 'E1 floors, independent re-walk of the first three new floors here (weight and every prefix inside the cone)')
ln = F[0]; bits = ast.literal_eval(ln[ln.index('bits') + 5:].strip()); x = sum(1 << b for b in bits) + 2
chk(not life(x, int(ln.split()[3])), 'lethal control: the K = 28 floor seed plus 2 does not survive the same walk')
# E2: B = 67
E = open(os.path.join(RAW, 'E2_table.txt')).read()
def rec(fn):
    p = open(fn).read().split(); return {k: p[p.index(k) + 1] for k in ('B', 'Tmax', 'champion', 'tasks', 'first', 'skipped', 'status')}
h = rec(os.path.join(RAW, 'E2_tree67_head.txt'))
parts = [h] + ([rec(os.path.join(RAW, 'E2_tree67_tail.txt'))] if h['status'] == 'PARTIAL' else [])
cover = len(parts) == 1 and h['status'] == 'EXACT' or (len(parts) == 2 and int(h['tasks']) - int(h['skipped']) == int(parts[1]['first']) and parts[1]['status'] == 'EXACT')
chk(cover and all(p['B'] == '67' for p in parts), 'E2 coverage: the B = 67 census is exact (head run, plus a tail run starting exactly at the first skipped task)')
FL = [(3 ** u).bit_length() - 1 for u in range(400)]
def walk(X, strict=False):
    y, Kb, U, Tn = X, 0, 0, 0
    while True:
        q = y & 7
        dK, dU = (1, 0) if q % 2 == 0 else ((2, 1) if q % 4 == 1 else (3, 2))
        if Kb + dK > FL[U + dU] + (1 if strict else 0): return Tn
        y = y >> 1 if dK == 1 else ((3 * y + 1) >> 2 if dK == 2 else ((9 * y + 5) >> 3 if q == 3 else (9 * y + 9) >> 3))
        Kb += dK; U += dU; Tn += 1
best = max(parts, key=lambda p: (int(p['Tmax']), -int(p['champion'])))
chk(all(walk(int(p['champion'])) == int(p['Tmax']) and int(p['champion']) < 2 ** 67 for p in parts), f'E2: every reported champion walks to exactly its Tmax in an independent Python walk; Tmax(67) = {best["Tmax"]}')
chk('67 |' in E and 'T* ' in E and 'mean Tmax - T*' in E, 'E2 table: B = 67 row against T*(67) = 60.26 written (raw/E2_table.txt)')
bf = max((walk(X), -X) for X in range(1, 1 << 18)); o = subprocess.run([tree, '18', '1', '8', '0'], capture_output=True, text=True).stdout.split()
chk(int(o[3]) == bf[0] and int(o[5]) == -bf[1], f'E2 brute force over every X < 2^18: Tmax {bf[0]} champion {-bf[1]} = the tree engine')
bs = max(walk(X, True) for X in range(1, 1 << 18))
chk(bs != bf[0], f'lethal control: the cone rule loosened by one bit changes the B = 18 record ({bs} vs {bf[0]})')
hs = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(hs.stdout[-3000:]); chk('SELFTEST PASSED' in hs.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build537.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build537.md: 0 hits')
CUT = time.mktime(time.strptime('2026-12-18', '%Y-%m-%d'))
pyc = [os.path.join(dp, f_) for b_ in ('beam262k_537', 'streambeam497', 'diversebeam468', 'cbeam431', 'collatzjump345') for dp, _, fs in os.walk(os.path.join(ROOT, b_)) for f_ in fs if f_.endswith('.pyc')]
chk(not [x for x in pyc if '/beam262k_537/' in x or os.path.getmtime(x) >= CUT], 'no .pyc in beam262k_537 and none written into the read-only deps')
L.append(f'\nverify537: {NP} PASS, {NF} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
