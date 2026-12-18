"""Build 491 verifier.  usage: python3 -I -B scripts/verify491.py"""
import os, re, sys, math, subprocess
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
res = []
def chk(name, ok, info=''):
    res.append((name, bool(ok), info)); print(('PASS ' if ok else 'FAIL ') + name + (' : ' + info if info else ''))
def orbit(x):
    n = K = 0; odds = []
    while x != 1:
        if x & 1: odds.append(x); x = 3 * x + 1; n += 1
        else: s = (x & -x).bit_length() - 1; x >>= s; K += s
    return n, K, odds
# 1. the x' = 1 gate, exactly: (971, 1539) has 2^1539 < 5 * 3^971, and P > 1 forces 3^971 x' < 2^1539
chk('gate: 3^971 < 2^1539 < 5 * 3^971, so only x\' = 1 (seeds 2^a 3^b) can land on (971, 1539)', 3 ** 971 < 2 ** 1539 < 5 * 3 ** 971)
chk('gate for the whole ladder: every rung j = 0..23 has 3^N < 2^K < 5 * 3^N; j = 24 has 2^K < 3^N',
    all(3 ** (306 + 665 * j) < 2 ** (485 + 1054 * j) < 5 * 3 ** (306 + 665 * j) for j in range(24)) and 2 ** (485 + 1054 * 24) < 3 ** (306 + 665 * 24))
# 2. independent plain-int rerun of b = 0..970
pairs = {}
for b in range(971):
    n, K, _ = orbit(3 ** b); pairs.setdefault((n + b, K), []).append(b)
chk('independent rerun b = 0..970: no seed lands on (971, 1539)', (971, 1539) not in pairs and pairs.get((306, 485)) == [62, 63, 64, 65], f'{len(pairs)} pairs')
# 3. the ladder file
L = open(os.path.join(RAW, 'E1_ladder_b15600.txt')).read()
none_ok = all(re.search(rf'rung j=\s*{j} .*landing seeds: none', L) for j in range(1, 30))
chk('ladder b = 0..15600: rungs j = 1..29 have no landing seed; j = 0 is b = 62..65 via 341', none_ok and 'landing seeds: [62, 63, 64, 65] doors [341]' in L)
chk('ladder: the only landing pairs with eps < 0.0015 are (0, 0) and (306, 485)', 'all landing pairs with eps < 0.0015: [(0, 0), (306, 485)]' in L)
# spot check a deep b against the gmpy2 run by plain ints
n, K, _ = orbit(3 ** 2000); chk('spot check b = 2000 pair by plain integers', (n + 2000, K) not in {(306 + 665 * j, 485 + 1054 * j) for j in range(30)})
# 4. the 341 subtree: 232789 is eligible, exactly; nothing smaller is
T = Fraction(2 ** 1539, 3 ** 971)                      # target drift product for (971, 1539)
def P_of(x):
    _, _, odds = orbit(x); P = Fraction(1)
    for y in odds: P *= Fraction(3 * y + 1, 3 * y)
    return P, odds
P, odds = P_of(232789)
chk('232789 -> 341 -> 1 has drift product below the (971, 1539) target, exactly', odds == [232789, 341] and P < T, f'P = {float(P - 1):.9e} + 1, target {float(T - 1):.9e} + 1')
bad = []
for x in range(215001, 232789, 2):
    n, K, odds = orbit(x)
    if odds and odds[-1] == 341:
        Px = Fraction(1)
        for y in odds: Px *= Fraction(3 * y + 1, 3 * y)
        if Px < T: bad.append(x)
u = Fraction(1, 3 * 215001); chk('no odd x < 232789 is eligible (x < 215001 fails on its own first factor; 215001..232787 checked exactly)',
    not bad and (1 + u) * Fraction(1024, 1023) > T, f'{bad[:5]}')
B = open(os.path.join(RAW, 'E1_back341_1e15.txt')).read()
m = re.search(r'band 38 count \d+ density ([0-9.e+-]+)', B)
chk('backward walk to 1e15: eligible density plateau about 6.6e-6 of odd integers (band 38)', m and 6.4e-6 < float(m[1]) < 6.8e-6, m[0] if m else '')
chk('backward walk: smallest eligible node is 232789', re.search(r'the 20 smallest: 232789\(', B))
chk('lethal: with the rest budget cut to 1.4e-6, 232789 is no longer eligible', math.log1p(1 / (3 * 232789)) > 1.4e-6)
# 5. tie tube: the bijection lemma, exactly, at T = 3 (8^4 residues -> 8^4 distinct letter words)
def dl(z): r = (-z) % 8; return r - 8 if r > 4 else r
def f(z): return (9 * z + dl(z)) // 8
words = set()
for z in range(8 ** 4):
    w = []; a = z
    for t in range(4): w.append(dl(a)); a = f(a)
    words.add(tuple(w))
chk('lemma: z0 mod 8^4 -> first 4 letters is a bijection (4096 distinct words)', len(words) == 4096)
# the letter word of z0 depends only on z0 mod 8^(T+1): shift by 8^4 leaves the first 4 letters unchanged
def word(z, T=4):
    w = []
    for _ in range(T): w.append(dl(z)); z = f(z)
    return w
same = all(word(z) == word(z + 8 ** 4) == word(z + 5 * 8 ** 4) for z in range(0, 8 ** 4, 7))
chk('lemma: letters 0..3 depend only on z0 mod 8^4', same)
# step law and its lethal control
def stepok(cent):
    for a in range(-200, 200):
        for e in range(1, 8):
            d = cent(a); db = cent(a + e)
            ne = (9 * (a + e) + db) // 8 - (9 * a + d) // 8
            if (ne > e) != (d <= e - 4): return False
    return True
chk('step law: at level e the gap steps up iff d <= e - 4', stepok(dl))
chk('lethal: the step law fails for the shifted alphabet {-4..3}', not stepok(lambda z: ((-z) % 8) - 8 if (-z) % 8 > 3 else (-z) % 8))
def bins(path):
    s = open(path).read(); m = re.search(r'level 1 hazard[^\n]*', s)[0]
    return {int(k): (int(v), float(r), float(zz)) for k, v, u, r, zz in re.findall(r' (\d+):(\d+)/(\d+)/([0-9.]+)/([+-][0-9.]+)', m)}, s
R, rs = bins(os.path.join(RAW, 'E2_real_1e9.txt')); I, is_ = bins(os.path.join(RAW, 'E2_int_1e9.txt'))
chk('real stream: level-1 hazard within 3 sigma of 1/8 at every age bin 0..14 (ages 0..119)', all(abs(z) < 3 for _, _, z in R.values()), str({k: v[2] for k, v in R.items()}))
chk('integer stream: level-1 hazard rises after the seam, z > 4 at ages 56..71', I[7][2] > 4 and I[8][2] > 4, f'{I[7]}, {I[8]}')
mr = float(re.search(r'mean_escape ([0-9.]+)', rs)[1]); mi = float(re.search(r'mean_escape ([0-9.]+)', is_)[1])
chk('both streams: mean escape matches the law 726/35 = 20.742857 to 3 decimals', abs(mr - 726 / 35) < 2e-3 and abs(mi - 726 / 35) < 2e-3, f'{mr}, {mi}')
p = sum(ok for _, ok, _ in res)
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(('PASS ' if ok else 'FAIL ') + nm + (' : ' + i if i else '') for nm, ok, i in res) + f'\nverify491: {p}/{len(res)} PASS\n')
print(f'verify491: {p}/{len(res)} PASS'); sys.exit(0 if p == len(res) else 1)
