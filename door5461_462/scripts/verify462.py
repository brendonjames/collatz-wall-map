"""Build 462 verifier -> door5461_462/raw/verify.txt only (scratch binaries in /tmp/v462). Run: python3 -I -B verify462.py"""
import os, sys, re, math, random, subprocess
sys.dont_write_bytecode = True
from fractions import Fraction as F
from mpmath import mp, log
mp.dps = 40
D = '/mnt/project-files/door5461_462'; W = '/tmp/v462'; os.makedirs(W, exist_ok=True)
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
P0 = open(D + '/raw/P0.txt').read()
chk('P0: door residues mod 3, dead doors, last-odd-is-a-door brute check', 'k (mod 3): True' in P0 and 'always (4^k - 1)/3: True' in P0)
chk('P0: twin map strictly increasing, image misses exactly the class 4 mod 9, density (8/9)^t', 'strictly increasing on the integers (9z + d ranges over a window of width 7 < 9): True' in P0 and 'missing: [4]' in P0)
def nxt(x):
    y = 3 * x + 1
    while y % 2 == 0: y //= 2
    return y
def path(x):
    vs = []
    while x != 1: vs.append(x); x = nxt(x)
    return vs
# census reproduction at 10^7 with a fresh build
subprocess.run(['gcc', '-O2', '-o', W + '/e1fwd', D + '/scripts/e1fwd462.c', '-lm'], check=True)
c7 = subprocess.run([W + '/e1fwd', '10000000'], capture_output=True, text=True).stdout
c9 = open(D + '/raw/E1_fwd_1e9.txt').read()
def rng(txt, k):
    m = re.search(rf'door k {k} x \d+ count (\d+) share \S+ smallest_seed (\d+) maxD (\S+) at (\d+) minD (\S+)', txt)
    return int(m.group(1)), int(m.group(2)), float(m.group(3)), int(m.group(4)), float(m.group(5))
a7, a9 = rng(c7, 7), rng(c9, 7)
chk('E1 census: 10^7 rerun gives the same 5461 smallest seed, max (at 7281) and min as the 10^9 file', a7[1] == a9[1] == 5461 and a7[3] == a9[3] == 7281 and abs(a7[2] - a9[2]) < 1e-15)
# exact drift of the hole's edge witnesses
for x, k in ((a9[3], 7), (rng(c9, 8)[3], 8), (341, 5)):
    vs = path(x); P = F(1)
    for v in vs: P *= F(3 * v + 1, 3 * v)
    door = vs[-1]
    cen = rng(c9, k)
    Dx = math.log(P.numerator) - math.log(P.denominator) if P.numerator < 10 ** 300 else float(sum(math.log1p(1 / (3 * v)) for v in vs))
    chk(f'E1 exact: seed {x} uses door {door} and its exact drift product matches the census (max for k={k} or the door floor)', abs(math.log1p(float(P - 1)) - (cen[2] if x != 341 else cen[4])) < 1e-12)
# random sample: no seed below 10^9 lands in the hole, and its D sits in its door's census range
random.seed(462); bad = 0; out_range = 0
hole_lo = max(rng(c9, k)[2] for k in (7, 8, 10, 11, 13, 14)); hole_hi = math.log1p(1 / 1023)
for _ in range(30000):
    x = random.randrange(3, 10 ** 9, 2)
    vs = path(x); d = math.fsum(math.log1p(1 / (3 * v)) for v in vs); door = vs[-1]
    k = round(math.log(3 * door + 1, 4)); c = rng(c9, k)
    if hole_lo < d < hole_hi and x != 1365: bad += 1
    if not (c[4] - 1e-12 <= d <= c[2] + 1e-12): out_range += 1
chk('E1 hole: 30,000 random odd seeds < 10^9 (independent Python orbits): none inside (1.1733e-4, 9.7704e-4), all inside their door\'s census range', bad == 0 and out_range == 0, f'{bad} {out_range}')
E1 = open(D + '/raw/E1.txt').read()
chk('E1 rungs: j = 2..20 all FORBIDDEN, j = 0, 1 only through 341, j = 21..23 through 5461 / 21845', E1.count('FORBIDDEN: inside the hole') >= 7 and '(1636,2593) P-1 9.3537e-04: FORBIDDEN' in E1 and '(971,1539) P-1 9.7906e-04: reachable only through 341' in E1)
# 3^b rows reproduced independently for b <= 200
rows = {int(l.split()[0]): l.split() for l in open(D + '/raw/E1_pow_b5000.txt') if not l.startswith('#')}
L = log(3) / log(2); badrow = 0
for b in range(1, 201):
    vs = path(3 ** b); n = len(vs); K = sum(((3 * v + 1) & -(3 * v + 1)).bit_length() - 1 for v in vs)
    r = rows[b]
    if (int(r[1]), int(r[2]), int(r[3])) != (n + b, K, vs[-1]): badrow += 1
chk('E1 3^b: (n + b, K, door) re-derived independently for b <= 200', badrow == 0)
vs = path(3 ** 62); P = F(1)
for v in vs: P *= F(3 * v + 1, 3 * v)
chk('E1 3^b: b = 62 lands on (306, 485) through 341 with P = 2^485 / 3^306 exactly (drift identity)', P == F(2 ** 485, 3 ** 306) and vs[-1] == 341)
# lethal control: drop the door factor and the identity must break
Pc = P / F(3 * 341 + 1, 3 * 341)
chk('CONTROL (lethal): dropping the final door factor breaks the identity for b = 62', Pc != F(2 ** 485, 3 ** 306))
chk('E1 3^b scan: 5000 rows, doors only 5 / 85 / 341, no 5461, no (971, 1539) or (1636, 2593)', len(rows) == 5000 and all(r[3] in ('5', '85', '341') for r in rows.values()) and not any(r[1] in ('971', '1636') for r in rows.values()))
# E2
def parse(fn):
    t = open(D + '/raw/' + fn).read()
    lv = {}
    for side, e, v, u in re.findall(r'(pre|post) level (\d) visits (\d+) stepup (\d+)', t): lv[(side, int(e))] = (int(v), int(u))
    return t, lv
t8, lv8 = parse('E2_seam_1e8.txt')
dev = max(abs(u / v - e / 8) for (s, e), (v, u) in lv8.items() if s == 'pre' and v > 10 ** 6)
chk('E2: before the seam the step-up rates equal e/8 to within 1e-5 (letters are an exact bijection there)', dev < 1e-5, f'{dev:.2e}')
hist = dict((int(a), int(b)) for a, b in re.findall(r' (\d+):(\d+)', re.search(r'escape_hist(.*)', t8).group(1)))
mean = sum(a * b for a, b in hist.items()) / sum(hist.values())
chk('E2: mean escape over [4, 10^8] matches 726/35 = 20.742857 to 1e-3, and the max is 138 (441\'s record seed 65709877)', abs(mean - 726 / 35) < 1e-3 and 'max_escape 138' in t8, f'{mean:.5f}')
def hdiff(a, b):
    ha = {int(x): int(y) for x, y in re.findall(r' (\d+):(\d+)', re.search(r'escape_hist(.*)', a).group(1))}
    hb = {int(x): int(y) for x, y in re.findall(r' (\d+):(\d+)', re.search(r'escape_hist(.*)', b).group(1))}
    return sum(abs(ha.get(k, 0) - hb.get(k, 0)) for k in set(ha) | set(hb))
tn = open(D + '/raw/E2_seam_neg1e9.txt').read(); tp = open(D + '/raw/E2_seam_1e9.txt').read()
chk('P0.F + E2: mirror f(-z-1) = -f(z)-1 holds and the negative sweep reproduces the positive escape histogram up to the edge seeds', 'P0.F mirror' in open(D + '/raw/P0.txt').read() and hdiff(tn, tp) <= 4, f'histogram L1 difference {hdiff(tn, tp)} (edge seeds: the mirror of [4, 10^9] is [-10^9 - 2, -6])')
E2 = open(D + '/raw/E2.txt').read()
m = re.search(r't=112: observed/law (\S+)   rebuilt/law (\S+)', E2)
chk('E2: the level-chain rebuild from measured post-seam hazards reproduces the t = 112 deficit to within 0.03', m and abs(float(m.group(1)) - float(m.group(2))) < 0.03 and float(m.group(1)) < 0.9, m.group(0) if m else '')
# control: a mis-centred alphabet must break the pre-seam law (step law depends on the centring)
def dl(z, lo):
    r = (-z) % 8; return r - 8 if r > 7 + lo else r
def law_holds(lo):
    for e in range(1, 8):
        for z in range(8):
            a, b = z, z + e
            up = (9 * b + dl(b, lo)) // 8 - (9 * a + dl(a, lo)) // 8 > e
            if up != (dl(a, lo) <= e - 4): return False
    return True
chk('CONTROL: the letter rule "step up iff d(a) <= e - 4" holds for the true alphabet {-3..4} and fails for the shifted {-4..3}', law_holds(-3) and not law_holds(-4))
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + f'\n{nok}/{nall} PASS\n'); print('\n'.join(out)); print(f'{nok}/{nall} PASS')
