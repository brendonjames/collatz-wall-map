#!/usr/bin/env python3
"""Build 486 verifier -> sixbit480_486/raw/verify.txt only (scratch binary in /tmp/v486).  Run: python3 -I -B verify486.py [DIR]"""
import os, sys, re, subprocess, itertools
sys.dont_write_bytecode = True
D = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/sixbit480_486'
PF = '/mnt/project-files'; W_ = '/tmp/v486'; os.makedirs(W_, exist_ok=True); BIN = W_ + '/sieve486'
subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', BIN, D + '/scripts/sieve486.c'], check=True)
MM = 5 * 17 * 257 * 65537
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
def sieve(W, NF, T, MASK, CP, E, STEP, plant=None):
    a = [BIN, str(W), str(NF), str(T), str(MASK), str(CP), str(E % (1 << T)), str(E % MM), str(E % 41), str(E % 193), str(E % 97), str(E % 414721), str(E % 23041), str(STEP)]
    if plant: a += ['plant'] + [str(x) for x in plant]
    return subprocess.run(a, capture_output=True, text=True, check=True).stdout
def nums(s, key): m = re.search(key + r' (\d+)', s); return int(m.group(1)) if m else None
# 1. regression against Build 457's scout
old = open(PF + '/sixbitw3_457/build457.md').read()
s4096 = sieve(3, 5, 18, 9, 1, 1, 4096); s512 = sieve(3, 5, 18, 9, 1, 1, 512)
chk('457 regression STEP 4096: 147456 cells, 84880 killed by 65537, 18 joint', 'cells 147456,' in s4096 and '65537:84880 ' in s4096 and 'joint clock-32 cells 18 ' in s4096)
chk('457 regression STEP 512: 1064960 cells, 611752 killed, 453208 stage-1, 107 joint', all(t in s512 for t in ('cells 1064960,', '65537:611752 ', 'stage-1 survivors 453208;', 'joint clock-32 cells 107 ')) and '107 cells' in old)
chk('E1: all 107 scout cells die after 480 + 97*414721 + 23041', 'after 23041: 0 cells (0 states)' in s512, re.search(r'after 97.*', s512).group(0))
a128 = open(D + '/raw/E1_stageA_step128.txt').read()
chk('E1: STEP 128 sample (4,210,688 cells, 421 joint) all die', 'cells 4210688,' in a128 and 'joint clock-32 cells 421 ' in a128 and 'after 23041: 0 cells' in a128)
# 2. full stage A
full = open(D + '/raw/E1_stageA_full.txt').read()
chk('E1 full stage A: 536,887,296 cells, 33,056 joint, 1,572 after 97 + 414721, 3 states after 23041',
    'cells 536887296,' in full and 'joint clock-32 cells 33056 ' in full and 'after 97 + 414721: 1572 cells' in full and 'after 23041: 3 cells (3 states)' in full)
st = [l for l in full.splitlines() if l.startswith('STATE')]
ok241 = True
for l in st:
    m = re.match(r'STATE e=([\d,]+) modA=(\d+) x=([\d,]+) modX=(\d+)', l); e = list(map(int, m.group(1).split(','))); x = list(map(int, m.group(3).split(',')))
    MA, MX = int(m.group(2)), int(m.group(4)); assert MA % 120 == 0 and MX % 24 == 0      # 241: 3-clock 120, 2-clock 24 -> no lift
    ok241 &= (sum(pow(3, t, 241) for t in e) - 1) % 241 != sum(pow(2, t, 241) for t in x) % 241
chk('E1 full stage A: the 3 last states (one triple, three cells) all fail mod 241 (independent Python)', len(st) == 3 and ok241)
chk('E1 refine file: ALL DEAD', 'ALL DEAD: True' in open(D + '/raw/E1_stageA_refine.txt').read())
# 3. independent Python pipeline on the 7 STEP-512 cells that reach the 97 + 414721 stage
def p2(x, p): return pow(2, x, p)
def pipeline(a, b, c, E=1):
    v = lambda p: (pow(3, a, p) + pow(3, b, p) + pow(3, c, p) - E) % p
    rM = v(MM); half = {}
    for t in itertools.combinations_with_replacement(range(32), 3): half.setdefault(sum(p2(y, MM) for y in t) % MM, []).append(t)
    tup = set()
    for t in itertools.combinations_with_replacement(range(32), 2):
        for r in half.get((rM - sum(p2(y, MM) for y in t)) % MM, []):
            z = tuple(sorted(t + r))
            if sum(y & 1 for y in z) in (0, 3): tup.add(z)
    for L, f, p in ((32, 5, 41), (160, 3, 193)):
        nt = set()
        for z in tup:
            for u in itertools.product(range(f), repeat=5):
                y = tuple(sorted(z[i] + L * u[i] for i in range(5)))
                if sum(p2(q, p) for q in y) % p == v(p): nt.add(y)
        tup = nt
    tv = {}
    for z in tup: tv.setdefault((sum(p2(q, 97) for q in z) % 97, sum(p2(q, 414721) for q in z) % 414721), []).append(z)
    pairs = 0
    for la, lb, lc in itertools.product(range(27), repeat=3):
        A, B, C = a + 65536 * la, b + 65536 * lb, c + 65536 * lc
        k = ((pow(3, A, 97) + pow(3, B, 97) + pow(3, C, 97) - E) % 97, (pow(3, A, 414721) + pow(3, B, 414721) + pow(3, C, 414721) - E) % 414721)
        pairs += len(tv.get(k, []))
    return len(tup), pairs
cells = [tuple(map(int, re.search(r'e=([\d,]+)', l).group(1).split(','))) + (int(l.split()[3]), int(l.split()[5])) for l in s512.splitlines() if l.startswith('CELL')]
agree = all(pipeline(a, b, c) == (n480, npair) for a, b, c, n480, npair in cells)
chk('independent Python pipeline (MITM, 160/480 lift, 27^3 refine) agrees on every STEP-512 cell that reaches refine', len(cells) == 7 and agree, f'{len(cells)} cells')
# 4. plants
P = open(D + '/raw/CTRL_plants_stageA.txt').read()
chk('controls: 4/4 planted five-free-exponent stage A solutions survive every stage with their own state', 'EVERY STAGE WITH THEIR OWN STATE: 4/4' in P)
xs = (19, 33, 64, 90, 112); abc = (1, 9, 11)   # lethal: one exponent nudged, so E is not a real plant for this tuple
Ebad = sum(3 ** t for t in abc) - sum(2 ** x for x in (19, 33, 64, 90, 111)) + 2 ** 200
lo = sieve(3, 5, 18, 9, 1, Ebad, 1, (1, 9))
chk('lethal control: plant 4 with E shifted by 2^200 (same cell) dies in the sieve', 'after 23041: 0' in lo or 'killed at stage 1' in lo or 'PLANT joint multisets mod 32: 0' in lo, [l for l in lo.splitlines() if l.startswith('PLANT')][-1])
okw2 = 0
for (b, c), fr in (((7, 30), (24, 50, 77, 101)), ((3, 1000), (31, 40, 333, 2000))):
    E = 3 ** b + 3 ** c - sum(2 ** x for x in fr); on = sum(x & 1 for x in fr)
    r = sieve(2, 4, 24, 1 << on, -1, E, 1, (b % (1 << 22),))
    stt = [l for l in r.splitlines() if l.startswith('STATE')]
    okw2 += any(sorted(map(int, l.split()[1][2:].split(','))) == sorted([b % (135 << 22), c % (135 << 22)]) and l.split()[3][2:] == ','.join(map(str, sorted(x % 480 for x in fr))) for l in stt)
chk('controls: 2/2 planted two-trit, four-free-exponent (T = 24) solutions survive with their own state', okw2 == 2)
# 5. a = 0 branch
A0 = open(D + '/raw/E2_a0_branch.txt').read()
p0 = open(PF + '/sixbitw3_457/raw/P0.txt').read()
old_a0 = sorted(int(m.group(1)) for m in re.finditer(r'^\s+(\d+) = .* = 3\^0 \+', p0, re.M))
hits = []
for g in (1, 2):
    for rest in itertools.combinations(range(g + 1, 24), 4):
        N = (1 << g) + sum(1 << x for x in rest); d = []; v = N
        while v: d.append(v % 3); v //= 3
        if max(d) == 1 and sum(d) == 2 and d[0] == 0: hits.append(N + 1)
chk('a = 0 stage E (all bits <= 23): exactly the 6 census a = 0 hits of 457', sorted(hits) == old_a0 and len(hits) == 6, str(sorted(hits)))
chk('a = 0 stages A and B: 0 joint cells', 'stage A: 4 free, 2 slices' in A0 and re.search(r'stage A:.*j32 0 ', A0) and re.search(r'stage B:.*j32 0 ', A0))
tags = set(re.findall(r'(F[\d_]+) STATE', A0))
chk('a = 0 stages C, D: every surviving state lies in a slice that contains 4,785,157 (2^2, 2^10, 2^16 fixed)', tags == {'F2_10_16', 'F2_10_16_19', 'F2_10_16_22'}, str(sorted(tags)))
G = open(D + '/raw/E2_a0_ghosts.txt').read()
deep = all(int(m.group(1)) >= 21 for m in re.finditer(r'3-clock \d+ = 2\^(\d+)', G))
chk('ghost kill: 384/384 ghost states dead at primes whose 3-clock has 2-part >= 2^21', 'ALL DEAD: True' in G and deep and G.count('128 dead, 0 alive') == 3)
# mod 3 / mod 8 pins on the census
p0hits = [(list(map(int, re.findall(r'2\^(\d+)', m.group(1)))), list(map(int, re.findall(r'3\^(\d+)', m.group(2))))) for m in re.finditer(r'^\s+\d+ = (.*?) = (.*)$', p0, re.M)]
pin = all((sum(x & 1 for x in e[1:]) in ((1, 4) if z[0] == 0 else (0, 3))) and (z[0] == 0 or e[1] < 3 or all(t & 1 for t in z)) for e, z in p0hits)
chk('pins on all 22 census hits: odd count {0,3} (a >= 1) / {1,4} (a = 0); a, b, c odd when a >= 1 and g >= 3', pin and len(p0hits) == 22)
# 6. stage B
if os.path.exists(D + '/raw/E3_stageB.txt'):
    B = open(D + '/raw/E3_stageB.txt').read(); jobs = re.findall(r'JOB (g\d+) .*states (\d+)', B)
    nz = {g: int(s) for g, s in jobs if int(s)}
    R10 = open(D + '/raw/E3_stageB_refine_g10.txt').read()
    chk('stage B (a >= 1, g <= 17, four free >= 18): 17 slices; only g = 10 leaves 3 states (one triple), and the refiner kills it', len(jobs) == 17 and nz == {'g10': 3} and 'ALL DEAD: True' in R10 and R10.count('DEAD after') == 3, f'{len(jobs)} slices')
    st = [l.split(' ', 1)[1] for l in B.splitlines() if 'STATE' in l]; ok = True
    for l in st:   # independent kill check at the last prime used (25601: 3-clock 25600 | 8847360? no -> lift-free only if divides)
        m = re.match(r'STATE e=([\d,]+) modA=(\d+) x=([\d,]+) modX=(\d+)', l); e = list(map(int, m.group(1).split(','))); x = list(map(int, m.group(3).split(',')))
        ok &= (sum(pow(3, t, 241) for t in e) - 1025) % 241 == sum(pow(2, t, 241) for t in x) % 241   # it really survives 241
    chk('stage B g = 10 triple genuinely survives prime 241 (so the extra primes were needed)', ok and len(st) == 3)
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + f'\n{nok}/{nall} PASS\n')
print('\n'.join(out)); print(f'{nok}/{nall} PASS')
