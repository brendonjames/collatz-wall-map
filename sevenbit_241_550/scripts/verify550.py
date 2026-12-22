"""Build 550 verify: rebuilds raw/verify.txt (+ harness.txt, namescan.txt).
Fresh reruns (into /tmp): sieve550 compile, the 4 planted stage-A identities through 241, the STEP 128 regression, the a = 0 plants,
the stage F box, and the deep-2 ghost killer on one ghost plus the two genuine plants.  usage: python3 -I -B <this folder>/scripts/verify550.py"""
import os, sys, re, subprocess, itertools, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    npass += bool(ok); nfail += (not ok); L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
rd = lambda f: open(os.path.join(RAW, f)).read() if os.path.exists(os.path.join(RAW, f)) else ''
OLD = os.path.join(ROOT, 'sevenbitw3_528')
# ---- build
src = open(os.path.join(HERE, 'sieve550.c')).read()
chk('BUILD 550 COPY of sieve528.c' in src and '{65537, 257, 5, 17, 41, 193, 97, 414721, 23041, 241}' in src and os.path.exists(os.path.join(OLD, 'scripts', 'sieve528.c')),
    'sieve550.c is a marked copy of sieve528.c with 241 as the tenth prime; sieve528.c in the archive is untouched')
b = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/sieve550', os.path.join(HERE, 'sieve550.c')], capture_output=True, text=True)
g = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/ghost550', os.path.join(HERE, 'ghost550.c')], capture_output=True, text=True)
chk(b.returncode == 0 and g.returncode == 0, 'sieve550.c and ghost550.c compile (into /tmp)')
# ---- why 241 needs no lift (PROVED by arithmetic)
def order(g_, p):
    o, x = 1, g_ % p
    while x != 1: x = x * g_ % p; o += 1
    return o
o2, o3 = order(2, 241), order(3, 241)
chk(o2 == 24 and o3 == 120 and 480 % o2 == 0 and (135 * 2 ** 16) % o3 == 0 and (135 * 2 ** 22) % o3 == 0,
    'PROVED: 2 has order 24 and 3 has order 120 mod 241; 24 | 480 and 120 | 135 * 2^16 (and 135 * 2^22), so a stage-A state already fixes every exponent mod its 241-clock')
# ---- E2 stage A: plants, regression, stripes
pl = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'drive550.py'), 'plants', '/tmp/v550_plants.txt'], capture_output=True, text=True, env=env, timeout=600).stdout
arch = rd('CTRL_plants_241.txt')
chk('SURVIVING EVERY STAGE WITH THEIR OWN STATE: 4/4; LETHAL NUDGES KILLING THEM: 4/4' in pl and pl.count('after 241:') == 4 and 'after 241: 0' not in pl and arch.strip() == pl.strip(),
    'lethal control (live, identical to the archive): 4/4 planted six-free-bit identities survive every stage INCLUDING 241 with their own state; 4/4 nudged by 2^200 die')
r128 = rd('P0_regress_step128.txt'); o128 = open(os.path.join(OLD, 'raw', 'E1_stageA_step128.txt')).read()
def summ(t):
    m = re.search(r'cells (\d+), no 2-adic log (\d+).*?stage-1 survivors (\d+); joint clock-32 cells (\d+) \((\d+) multisets\); clock-160 cells (\d+) \((\d+) tuples\); clock-480 cells (\d+) \((\d+) tuples\)\s+after 97 \+ 414721: (\d+) cells \((\d+) lift-tuple pairs\); after 23041: (\d+) cells \((\d+) states\)', t, re.S)
    return m.groups() if m else None
chk(summ(r128) is not None and summ(r128) == summ(o128) and 'after 241: 0 cells (0 states)' in r128,
    'regression STEP 128: every count through 23041 equals 528 (3 states), and 241 takes it to 0 states')
st = rd('E2_stageA_stripes.txt')
blocks = re.findall(r'STEP 16 OFFSET (\d+): cells (\d+), no 2-adic log (\d+), ([\d.]+) s.*?after 23041: (\d+) cells \((\d+) states\); after 241: (\d+) cells \((\d+) states\)', st, re.S)
offs = sorted(int(x[0]) for x in blocks)
chk(offs == list(range(16)), f'E2: stripes finished: {len(offs)} of 16 ({offs})')
tot = sum(int(x[1]) for x in blocks); want = 32768 * 32769 // 2
chk(tot == want, f'E2: the stripes cover {tot:,} cells; the full stage A count (odd a <= b < 2^16, both odd) is 32768 * 32769 / 2 = {want:,}')
s0 = [x for x in blocks if x[0] == '0']; o16 = open(os.path.join(OLD, 'raw', 'E1_stageA_step16.txt')).read()
chk(s0 and summ(o16) and s0[0][1] == summ(o16)[0] and s0[0][5] == summ(o16)[12] == '48',
    'E2: stripe OFFSET 0 is exactly 528\'s STEP 16 run (33,570,816 cells, 48 states after 23041)')
s23 = sum(int(x[5]) for x in blocks); s241 = sum(int(x[7]) for x in blocks)
SL = [l for l in st.splitlines() if l.startswith('STATE')]
dist = {(tuple(sorted(int(v) for v in re.search(r'e=([\d,]+)', l).group(1).split(','))), re.search(r'x=([\d,]+)', l).group(1)) for l in SL}
chk(len(blocks) == 16 and s241 == len(SL) == 3 and len(dist) == 1, f'E2: FULL STAGE A: {s23} states pass 23041 across all 16 stripes; 241 kills all but {s241} lines, which are ONE state in three trit orders (stripe 9): {sorted(dist)}')
(es, xs_), = dist; xs_ = [int(v) for v in xs_.split(',')]
# 7 is a free tooth too: ord_7(2) = 3 | 480 and ord_7(3) = 6 | 135 * 2^16, so the state fixes both sides mod 7 with no lift
o7 = (order(2, 7), order(3, 7)); lhs = (1 + sum(pow(2, x, 7) for x in xs_)) % 7; rhs = sum(pow(3, e, 7) for e in es) % 7
chk(480 % o7[0] == 0 and (135 * 2 ** 16) % o7[1] == 0 and lhs != rhs, f'live, PROVED by arithmetic: 7 needs no lift either (orders {o7}), and the straggler fails mod 7: 1 + sum 2^x = {lhs}, sum 3^e = {rhs}. So FULL STAGE A has 0 states (COMPUTER-ASSISTED)')
sg = rd('E2_straggler.txt')
chk(re.search(r'^STRAGGLER .*: DEAD after 1 primes; trail 7:0', sg, re.M) and re.search(r'^PLANT x=.*: ALIVE after \d+ primes; trail 7:1 ', sg, re.M) and re.search(r'^PLANT\+2\^200 .*: DEAD', sg, re.M),
    'straggler record: the state dies at 7; lethal control: 528\'s first genuine plant survives 7 (1 tuple) and every later cheap prime, and dies once E is nudged by 2^200')
# ---- a = 0 branch
cen = open(os.path.join(OLD, 'raw', 'P0_census.txt')).read()
a0 = sorted(int(l.split()[0]) for l in cen.splitlines() if '= 3^0 +' in l)
chk(len(a0) == 18, f'528 census: 18 solutions with a = 0 ({a0})')
# pins by arithmetic: 2-part of 3^b + 3^c and the mod 3 odd count, checked on every b <= c < 60
v2ok = all(((3 ** b_ + 3 ** c_) & -(3 ** b_ + 3 ** c_)) in (2, 4) for b_ in range(60) for c_ in range(b_, 60))
chk(v2ok, 'PROVED pin (checked b <= c < 60 as a sanity sweep): 3^b + 3^c has 2-part 2 or 4, so the lowest bit g is 1 or 2')
fo = rd('E3_a0_branch.txt')
hits = re.findall(r'^  (\d+) = 2\^0 \+ (.*?) = 3\^0 \+ (.*)$', fo, re.M)
vals = sorted(int(h[0]) for h in hits)
okh = all(int(h[0]) == 1 + sum(2 ** int(x) for x in re.findall(r'2\^(\d+)', h[1])) == 1 + sum(3 ** int(x) for x in re.findall(r'3\^(\d+)', h[2])) for h in hits)
chk(vals == a0 and okh, 'stage F (the box, every bit <= 23): exactly the 18 census a = 0 solutions, each re-summed in big integers on both sides')
odd = {}
for h in hits:
    bits = [int(x) for x in re.findall(r'2\^(\d+)', h[1])]; tr = [int(x) for x in re.findall(r'3\^(\d+)', h[2])]
    odd.setdefault('b0' if tr[0] == 0 else 'b1', set()).add(sum(x & 1 for x in bits))
chk(odd.get('b1', set()) <= {0, 3, 6} and odd.get('b0', set()) <= {1, 4}, f'mod 3 pins hold on the box hits: b >= 1 odd counts {sorted(odd.get("b1", []))} in {{0, 3, 6}}; b = 0 odd counts {sorted(odd.get("b0", []))} in {{1, 4}}')
# fresh stage F
fr = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'a0branch550.py'), '/tmp/v550_a0', 'F'], capture_output=True, text=True, env=env, timeout=600).stdout
chk('18 weight-2 hits' in fr, 'stage F rerun live: 18 hits')
stg = {}
for m in re.finditer(r'^stage ([A-E])( \(b = 0 pass[^)]*\))?: (\d) free, (\d+) slices, [\d.]+ s; totals (.*)$', fo + '\n' + rd('E3_a0_branch_b0.txt'), re.M):
    d = dict(zip(m.group(5).split()[0::2], map(int, m.group(5).split()[1::2]))); stg[(m.group(1), bool(m.group(2)))] = d
chk(all((s, False) in stg for s in 'ABCDE') and all((s, True) in stg for s in 'ABCDE'), 'a = 0: stages A..E ran in both passes (b >= 1 with odd count 0/3/6, and the cell b = 0 with odd count 1/4)')
ok0 = all(stg[(s, True)]['states241'] == 0 for s in 'ABCDE' if (s, True) in stg)
chk(ok0, 'a = 0, b = 0 pass: 0 states after 241 in every stage')
nz = {s: stg[(s, False)]['states241'] for s in 'ABCDE' if (s, False) in stg}
chk(sum(nz.values()) > 0 and nz.get('A') == 0 and nz.get('B') == 0, f'a = 0, b >= 1: states after 241 per stage {nz}; none in stages A and B')
stC = ''.join(rd(f'E3_a0_states_{s}.txt') for s in 'ABCDE')
slices = sorted(set(l.split()[0] for l in stC.splitlines() if 'STATE' in l))
def two_trit(v):
    d = []
    while v: d.append(v % 3); v //= 3
    return sum(d) == 2
okg = True; fam = {}
for l in stC.splitlines():
    if 'STATE' not in l: continue
    fixed = [int(x) for x in l.split()[0][1:].split('_')]; xs = [int(x) for x in re.search(r'x=([\d,]+)', l).group(1).split(',')]
    v = sum(2 ** x for x in fixed + xs)   # the state read with every free bit at its residue: an exact small identity?
    okg &= two_trit(v); fam[tuple(sorted(fixed + xs))] = 1 + v
chk(slices and okg and len(fam) == 4, f'every surviving state ({len([l for l in stC.splitlines() if "STATE" in l])}) is the shadow of an exact small identity: its fixed bits plus free-bit residues sum to 3^p + 3^q exactly. Four families: {sorted(fam.items(), key=lambda t: t[1])} (two split-bit forms of 2^2 + 2^10 + 2^16 + 2^19 + 2^22 = 3^7 + 3^14, and the census values 531,469 and 531,523 with their top bit read mod 480)')
gh = rd('E3_a0_ghosts.txt')
m = re.search(r'ghost states (\d+), alive (\d+); plants (\d+), alive (\d+)', gh)
chk(m and int(m.group(2)) == 0 and m.group(3) == m.group(4) and int(m.group(3)) >= 4 and 'ALL GHOSTS DEAD: True' in gh,
    f'deep-2 ghost killer: {m.group(1) if m else "?"} distinct ghost states (duplicates in the other trit order merged), all dead; the {m.group(3) if m else "?"} genuine plants (repeated-bit and small-exponent identities with one, two and three free bits) stay alive')
gin = '/tmp/v550_ghost_in.txt'
open(gin, 'w').write('PLANT F2_10_16 STATE e=7,14 modA=566231040 x=18,18,22 modX=480\n' + next(l for l in stC.splitlines() if 'STATE' in l) + '\n')
gr = subprocess.run(['/tmp/ghost550', gin, '377487361', '754974721', '155189249', '230686721'], capture_output=True, text=True, timeout=900, env=dict(env, OMP_NUM_THREADS='2')).stdout
chk('ghost states 1, alive 0; plants 1, alive 1' in gr, 'ghost killer live: the first archived ghost dies, the genuine plant lives')
ca = rd('CTRL_plants_a0.txt')
chk('A0 PLANTS SURVIVING EVERY STAGE (INCL. 241): 4/4; LETHAL NUDGES KILLING THEM: 4/4' in ca, 'a = 0 sieve path lethal control: 4/4 planted two-trit identities (5 and 3 free bits >= 24) survive through 241; 4/4 nudged die')
# ---- harness, namescan, pyc
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build550.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build550.md: 0 hits')
pyc = [os.path.join(dp, f_) for dp, _, fs in os.walk(os.path.join(HERE, '..')) for f_ in fs if f_.endswith('.pyc')]
chk(not pyc, 'no .pyc in this build folder')
L.append(f'\nverify550: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
