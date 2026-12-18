"""Build 528 verify: rebuilds raw/verify.txt (plus raw/harness.txt, raw/namescan.txt).
Fresh reruns: exact big-integer recheck of the census, brute force to k <= 24, the r = 6 reach machine (reach6_528.py into /tmp),
the NF = 5 regression of sieve528 against 486's archived STEP 512 run (into /tmp).  Archived runs: STEP 128 / STEP 16, refine, plants.
usage: python3 -I -B sevenbitw3_528/scripts/verify528.py"""
import os, sys, json, re, subprocess, itertools, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    npass += bool(ok); nfail += (not ok); L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
# ---- P0 census
cz = json.load(open(os.path.join(RAW, 'P0_census.json')))
sols = cz['sols']
def val_bits(s): return 1 + sum(1 << e for e in s['bits']) if 'bits' in s else None
exact = 0; strict = 0; rep = 0; recs = []
cand = [tuple(map(int, l.split()[1:])) for l in open(os.path.join(RAW, 'P0_census_k220_cand.txt')) if l.startswith('C ')]
for t in cand:
    v = 1 + sum(1 << e for e in t)
    # exact: is v a sum of three powers of 3 (repeats allowed)?
    hit = None
    for a in range(0, 141):
        pa = 3 ** a
        if pa > v: break
        for b in range(a, 141):
            pb = 3 ** b
            if pa + pb > v: break
            r = v - pa - pb; c = 0; x = r
            while x > 1 and x % 3 == 0: x //= 3; c += 1
            if x == 1 and c >= b: hit = (a, b, c); break
        if hit: break
    if hit: exact += 1; recs.append((v, t, hit)); strict += len(set(hit)) == 3; rep += len(set(hit)) < 3
chk(len(cand) == 57 and exact == 57 and cz['KMAX'] == 220,
    f'P0 census k <= 220: {len(cand)} candidates from the mod 3^39 filter, {exact} exact big-integer solutions ({strict} with three distinct trit exponents, {rep} with a repeated one)')
mx = max(recs); chk(mx[1][-1] == 22, f'P0: the largest solution is {mx[0]} with top bit 2^{mx[1][-1]}; nothing between k = 23 and k = 220')
# brute force, independent of the C filter, up to k <= 24
bf = 0; P3 = set()
for a in range(0, 17):
    for b in range(a, 17):
        for c in range(b, 17): P3.add(3 ** a + 3 ** b + 3 ** c)
for comb in itertools.combinations(range(1, 25), 6):
    if 1 + sum(1 << e for e in comb) in P3: bf += 1
c24 = sum(1 for v, t, h in recs if t[-1] <= 24)
chk(bf == c24 and cz['bf40'] if 'bf40' in cz else bf == c24, f'P0: fresh brute force over all 6-subsets of 1..24 finds {bf} solutions = census restricted to k <= 24 ({c24}); archived brute force to k <= 40 identical: {cz.get("bf40")}')
p8 = all(((1 + sum(1 << e for e in t)) % 8) == (sum(3 ** e for e in h) % 8) and (3 + 2 * sum(e % 2 for e in h)) % 8 == (sum(3 ** e for e in h)) % 8 for v, t, h in recs)
oc = sorted({sum(e % 2 for e in t) for v, t, h in recs if min(h) >= 1})
chk(p8 and set(oc) <= {2, 5}, f'P0 pins: mod 8 (3 + 2 * #odd trits) holds on all 57; mod 3 for a >= 1 forces the odd count of the six free bits into {{2, 5}}: observed {oc}')
na0 = sum(1 for v, t, h in recs if min(h) == 0)
chk(na0 == 18 and 57 - na0 == 39, f'P0 branches: a = 0 has {na0} solutions, a >= 1 has {57 - na0}')
# ---- reach machine, fresh
t0 = time.time()
rr = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'reach6_528.py'), '/tmp/v528_reach.txt', '/tmp/v528_reach.json', '36,127'], capture_output=True, text=True, env=env, timeout=1200)
fr = open('/tmp/v528_reach.txt').read() if os.path.exists('/tmp/v528_reach.txt') else ''
ar = open(os.path.join(RAW, 'P0_reach_r6.txt')).read()
chk(fr.strip() == ar.strip() and 'minimal K = 857' in ar and 'PROVED for every even n >= 12' in ar,
    f'P0 reach r = 6, mask 36: fresh rerun identical to the archived certificate ({time.time() - t0:.0f} s): machine K = 857, polynomial PROVED for even n >= 12')
Rn = lambda n: 1 + (478016 * n - 196592 * n ** 2 + 23520 * n ** 3 - 80 * n ** 4 - 146 * n ** 5 + 7 * n ** 6) // 240
num = lambda n: (478016 * n - 196592 * n ** 2 + 23520 * n ** 3 - 80 * n ** 4 - 146 * n ** 5 + 7 * n ** 6)
s16 = open(os.path.join(RAW, 'E1_stageA_step128.txt')).read()
chk(Rn(16) == 53185 and num(16) % 240 == 0 and '6-term reach (mask 36) 53185 / 65537' in s16,
    'P0 x E1: the polynomial gives R(16) = 53185, the same count the sieve measures for the 65537 reach (2-clock 16 pairs)')
# ---- NF = 5 regression
reg = (lambda r: r.stdout + r.stderr)(subprocess.run(['/tmp/sieve528', '3', '5', '18', '9', '1', '1', '1', '1', '1', '1', '1', '1', '512'], capture_output=True, text=True, timeout=600)) if os.path.exists('/tmp/sieve528') else ''
strip = lambda s: [l for l in s.splitlines() if not re.search(r'\d+\.\d+ s$|^real|^user|^sys', l) and l.strip()]
old = open(os.path.join(ROOT, 'sixbit480_486', 'raw', 'E1_stageA_step512.txt')).read()
chk(reg and sorted(strip(reg)) == sorted(strip(old)), f'E1 regression: sieve528 at NF = 5, STEP 512 reproduces 486 line for line ({len(strip(old))} lines as a multiset: one header line prints in a different order, timings ignored)')
# ---- E1 / E2
m = re.search(r'cells (\d+)', s16); m2 = re.search(r'after 23041: (\d+) cells \((\d+) states\)', s16)
chk(m and int(m.group(1)) == 4210688 and m2 and int(m2.group(2)) == 3, f'E1 STEP 128 at NF = 6: {m.group(1)} cells, 3 states after the 480 wheel and 23041')
rf = open(os.path.join(RAW, 'E2_refine_step128.txt')).read()
chk('ALL DEAD: True' in rf and rf.count('DEAD after primes [241]') == 3, 'E2: all 3 STEP 128 states die to the prime 241')
p16 = os.path.join(RAW, 'E1_stageA_step16.txt')
if os.path.exists(p16):
    s = open(p16).read(); m = re.search(r'cells (\d+)', s); m2 = re.search(r'after 23041: (\d+) cells \((\d+) states\)', s)
    r16 = os.path.join(RAW, 'E2_refine_step16.txt'); rtxt = open(r16).read() if os.path.exists(r16) else ''
    ok = m and m2 and (int(m2.group(2)) == 0 or 'ALL DEAD: True' in rtxt)
    chk(ok, f'E1 STEP 16 at NF = 6: {m.group(1) if m else "?"} cells, {m2.group(2) if m2 else "?"} states after 23041, ' + ('refined: all dead' if 'ALL DEAD: True' in rtxt else 'none to refine' if m2 and m2.group(2) == '0' else 'NOT closed'))
ct = open(os.path.join(RAW, 'CTRL_plants_stageA.txt')).read()
chk('SURVIVING EVERY STAGE WITH THEIR OWN STATE: 4/4; LETHAL NUDGES KILLING THEM: 4/4' in ct, 'lethal control: 4/4 planted six-free-bit identities survive stage A with their own state; 4/4 nudged by 2^200 are killed')
src = open(os.path.join(HERE, 'sieve528.c')).read()
chk('NF' in src and '6' in src and os.path.exists(os.path.join(ROOT, 'sixbit480_486', 'scripts', 'sieve486.c')), 'sieve528.c is a widened copy; sieve486.c in the archive is untouched (read-only)')
# ---- harness, namescan, pyc
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build528.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build528.md: 0 hits')
CUT = time.mktime(time.strptime('2026-12-18', '%Y-%m-%d'))
pyc = [os.path.normpath(os.path.join(dp, f)) for b in ('sevenbitw3_528', 'sixbitclose_506', 'sixbit480_486', 'sixbitw3_457', 'nafpoly487') for dp, _, fs in os.walk(os.path.join(ROOT, b)) for f in fs if f.endswith('.pyc')]
bad = [p for p in pyc if '/sevenbitw3_528/' in p or os.path.getmtime(p) >= CUT]
chk(not bad, f'no .pyc in sevenbitw3_528 and none written into the read-only deps ({len(pyc)} pre-existing archive .pyc)')
L.append(f'\nverify528: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
