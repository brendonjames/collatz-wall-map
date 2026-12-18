"""Build 451 verifier: writes ONLY r5zero451/raw/verify.txt."""
import os, subprocess, sys, json, math
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PF = os.path.dirname(HERE) + '/'
R = []; ok = lambda n, c, i='': R.append((n, bool(c), i))
def order(g, p):
    n = p - 1; o = n
    f = []; m = n; q = 2
    while q * q <= m:
        if m % q == 0: f.append(q); m //= q
        while m % q == 0: m //= q
        q += 1
    if m > 1: f.append(m)
    for q in f:
        while o % q == 0 and pow(g, o // q, p) == 1: o //= q
    return o
H = {}; cur = None
for l in open(f'{HERE}/raw/E1_hunt.txt'):
    t = l.split()
    if t[0] == 'E': cur = int(t[1]); H[cur] = []
    elif t[0] == 'p': H[cur].append((int(t[1]), int(t[3]), int(t[5])))
good = all(order(3, p) == o3 and order(2, p) == o2 and E % o3 == 0 and E % o2 == 0 for E, L in H.items() for p, o3, o2 in L)
ok('every hunted lens prime: exact 3-order and 2-order recomputed independently, both divide the clock', good, f'{sum(len(v) for v in H.values())} entries')
ok('clock 9216 offers no new lens prime with 3-clock 2-part >= 256 (only 257, 18433): the queue\'s 9216 move is empty', [p for p, _, _ in H[9216]] == [257, 18433])
ok('clock 18432 adds 12289 (ord3 512, ord2 6144) and 147457 (ord3 18432, ord2 18432)', (12289, 512, 6144) in H[18432] and (147457, 18432, 18432) in H[18432])
ok('queue clocks: 19968 -> 3329, 39937; 26112 -> 26113; 37376 -> 112129 (none is a multiple of 2304)',
   [p for p, _, _ in H[19968]] == [257, 3329, 39937] and 26113 in [p for p, _, _ in H[26112]] and 112129 in [p for p, _, _ in H[37376]] and all(E % 2304 for E in (19968, 26112, 37376)))
# structural lemma: a = 0 mod E makes the left side 0 at every odd lens of clock E
ODD = [5, 7, 13, 17, 19, 37, 73, 97, 193, 257, 577, 769, 1153, 18433, 12289, 147457]
ok('lemma: for a = 0 mod 18432 the left side 2^9(2^a - 1) is 0 at all 16 odd lenses (blind sub-class)', all((pow(2, 9, p) * (pow(2, 18432 * k, p) - 1)) % p == 0 for p in ODD for k in (1, 2, 3)))
nz = sum(1 for k in range(1, 8) if any((pow(2, 2304 * k, p) - 1) % p for p in (12289, 147457)))
nz2 = sum(1 for k in range(8) if any((pow(2, 1152 + 2304 * k, p) - 1) % p for p in (12289, 147457)))
ok('the other 7 sub-classes of a = 0 mod 2304, and all 8 of a = 1152, are NOT blind at 12289 / 147457', nz == 7 and nz2 == 8, f'{nz}/7, {nz2}/8')
L = json.load(open(f'{HERE}/raw/E2_lift18432.json'))
ok('Build 420\'s two zero-sector witnesses: 0 of their 2 x 8 x 4^6 lifts survive the 18432 lenses', L['0'] == [] and L['1152'] == [])
W = {0: ((0, 3464, 2040), (1464, 3456, 3144)), 1152: ((4176, 3744, 869), (1152, 4032, 4032))}
O4608 = [5, 7, 13, 17, 19, 37, 73, 97, 193, 257, 577, 769, 1153, 18433]
def holds(a, X, C, lenses):
    for m in lenses:
        lhs = (-512) % m if m == 2048 else (pow(2, a + 9, m) - 512) % m
        if sum(pow(3, x, m) * (pow(3, c, m) - 1) for x, c in zip(X, C)) % m != lhs: return False
    return True
ok('CONTROL: the same witnesses DO pass all 4608 lenses + mod 2048 (the 18432 kill is real, not a harness error)', all(holds(a, X, C, O4608 + [2048]) for a, (X, C) in W.items()))
ok('the exhaustive E = 18432 zero-sector run hit its cap without a verdict (recorded, not claimed)', 'CAP' in open(f'{HERE}/raw/E2_18432_a0.txt').read())
h = subprocess.run([sys.executable, '-I', '-B', PF + 'harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True).stdout
ok('harness294 selftest', 'SELFTEST PASSED' in h)
ns = subprocess.run([sys.executable, '-I', '-B', PF + 'reposync411/scripts/namescan411.py', HERE + '/build451.md'], capture_output=True, text=True).stdout
ok('name scan build451.md', 'NAME SCAN CLEAN' in ns)
npass = sum(1 for r in R if r[1]); txt = '\n'.join(f"[{'ok' if c else 'FAIL'}] {n}" + (f'  ({i})' if i else '') for n, c, i in R) + f'\nVERIFY 451: {npass}/{len(R)}\n'
open(HERE + '/raw/verify.txt', 'w').write(txt); print(txt); sys.exit(0 if npass == len(R) else 1)
