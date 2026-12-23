# Build 631 verifier (fresh code; nothing imported from this build's other scripts).  Writes capstone5b_631/raw/verify.txt.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B capstone5b_631/scripts/verify631.py
import os, sys, json, gzip, math, random, time
from fractions import Fraction as F
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
L = []; NP = [0, 0]; T0 = time.time()
def check(name, ok, msg):
    NP[0 if ok else 1] += 1; L.append(f'[{"PASS" if ok else "FAIL"}] {name}: {msg}'); print(L[-1], flush=True)
POP = [bin(i).count('1') for i in range(8)]
def stepx(mach, b, c, e):
    if mach == 0: Q = (-b - e) % 8; return Q, (9 * b + e + c * Q) // 8
    Q = (3 * e - b) % 8; return Q, (9 * b - 3 * e + c * Q) // 8
def leaves(mach, B, c, k):
    """list of (end digit, sum pop Q) over all 2^k switch strings, exact integers"""
    out = []
    for m in range(2 ** k):
        b, cc, S = B, c, 0
        for j in range(k):
            Q, b = stepx(mach, b, cc, m >> j & 1); cc *= 9; S += POP[Q]
        out.append(((-b) % 8, S))
    return out
def mult(mach, B, c, k): return sum(16 ** S * 49 ** (3 * k - S) for q, S in leaves(mach, B, c, k))
def energy_of(mach, B, c, k):
    v = [0] * 8
    for q, S in leaves(mach, B, c, k): v[q] += 16 ** S * 49 ** (3 * k - S)
    W = sum(v); return F(8 * sum(a * a for a in v), W * W) - 1
def parse_k(path):
    d = {}
    for ln in open(path):
        p = ln.split(); d[(int(p[1]), int(p[3]))] = (int(p[7]), int(p[9][2:]), int(p[10][2:]), int(p[12]), int(p[14][2:]), int(p[15][2:]))
    return d
# ---------------- V1-V3 Stage A
K6 = parse_k(os.path.join(RAW, 'kstep_c6.txt')); K5 = parse_k(os.path.join(ROOT, 'twocopy601', 'raw', 'kstep_c.txt'))
check('V1', all(K6[(m, k)] == K5[(m, k)] for m in (0, 1) for k in range(1, 6)), 'k = 1..5 multipliers and argmax / argmin states identical to twocopy601/raw/kstep_c.txt (both machines)')
rng = random.Random(6310); ok2 = True; nin = 0
for m in (0, 1):
    M, MB, Mc, mn, mB, mc = K6[(m, 6)]
    ok2 &= mult(m, MB, Mc, 6) == M and mult(m, mB, mc, 6) == mn
    for _ in range(200):
        B = rng.randrange(8 ** 6); c = pow(9, rng.randrange(2 ** 15), 8 ** 6); v = mult(m, B, c, 6); nin += mn <= v <= M
check('V2', ok2 and nin == 400, f'k = 6 argmax / argmin re-walked over 64 leaves (both machines) match exactly; {nin}/400 random states inside [m_6, M_6]')
x = 16 / 49
def theta(M, mn, k):
    lM = (math.log(M) - 3 * k * math.log(49)) / k; lm = (math.log(mn) - 3 * k * math.log(49)) / k
    return (lM - lm) / (3 * math.log(1 / x) + lM)
th0 = theta(K6[(0, 6)][0], K6[(0, 6)][3], 6); th1 = theta(K6[(1, 6)][0], K6[(1, 6)][3], 6)
check('V3', round(th0, 5) == 0.49341 and th0 < 0.5 and round(th1, 5) == 0.39155, f'theta*_6 recomputed from the numerators: B32 {th0:.6f} (< 1/2), B32P {th1:.6f}')
# ---------------- V4 one-digit states: brute force k = 1, 2 over every state; fresh lifting to the empty level
def brute_onedigit(mach, k):
    mod = 8 ** (k + 1); cnt = 0; per = 1
    while pow(9, per, mod) != 1: per += 1
    for s in range(per):
        P = pow(9, s, mod)
        for B in range(mod):
            if len(set(q for q, S in leaves(mach, B, P, k))) == 1: cnt += 1
    return cnt
bf = {(m, k): brute_onedigit(m, k) for m in (0, 1) for k in (1, 2)}
def lift_counts(mach, kmax):
    # level k state (B mod 8^(k+1), P mod 8^(k+1)) -> digit; build level k from level k-1 by trying every parent of every child
    def ch(B, P, e, md):
        Q, nb = stepx(mach, B, P, e); return nb % (md // 8)
    S = {}
    for P in range(1, 64, 8):
        for B in range(64):
            d0 = (-ch(B, P, 0, 64)) % 8; d1 = (-ch(B, P, 1, 64)) % 8
            if d0 == d1: S[(B, P)] = d0
    counts = [len(S)]
    for k in range(2, kmax + 1):
        md = 8 ** (k + 1); i9 = pow(9, -1, md); T = {}
        for (b1, p1), q in S.items():
            for t in range(8):
                P = (i9 * p1 + t * 8 ** k) % md
                for e in (0, 1):
                    for r in range(8):
                        Q = ((-r - e) % 8) if mach == 0 else ((3 * e - r) % 8)
                        num = (8 * b1 - e - P * Q) if mach == 0 else (8 * b1 + 3 * e - P * Q)
                        B = (i9 * num) % md
                        if B % 8 != r or ch(B, P, e, md) != b1: continue
                        if S.get((ch(B, P, 1 - e, md), (9 * P) % (8 ** k))) == q: T[(B, P)] = q
        S = T; counts.append(len(S))
        if not S: break
    return counts
c0 = lift_counts(0, 8); c1 = lift_counts(1, 4)
od0 = json.load(open(os.path.join(RAW, 'onedigit_B32.json')))['counts']; od1 = json.load(open(os.path.join(RAW, 'onedigit_B32P.json')))['counts']
check('V4a', bf[(0, 1)] == 64 and bf[(0, 2)] == 440 and bf[(1, 1)] == 64 and bf[(1, 2)] == 168, f'brute force over every state: one-digit counts k = 1, 2: B32 {bf[(0, 1)]}, {bf[(0, 2)]}; B32P {bf[(1, 1)]}, {bf[(1, 2)]}')
check('V4b', c0 == [64, 440, 2736, 15408, 64944, 51896, 0] and c1 == [64, 168, 0] and [od0[str(k)] for k in range(1, 8)] == c0 and [od1[str(k)] for k in range(1, 4)] == c1,
      f'fresh exact lifting: B32 {c0} (empty at k = 7, so for every k >= 7), B32P {c1}; equals the stored runs')
# ---------------- V5 witnesses
okw = True; info = []
for k in range(1, 7):
    for st in (1, 2):
        w = json.load(open(os.path.join(RAW, f'witness_k{k}_s{st}.json'))); word = [int(a) for a in w['word']]
        B = 0; p9 = 9
        for s, e in enumerate(word, 1):
            Q = (-B - e) % 8; n = 9 * B + e + p9 * Q; assert n % 8 == 0; B = n // 8; p9 *= 9
        s = len(word) + 1; first = word.index(1) + 1
        okw &= first == st and len(set(q for q, S in leaves(0, B, pow(9, s), k))) == 1 and pow(9, s, 8 ** (k + 1)) == w['phase']
        info.append(len(word))
check('V5', okw, f'all 12 in-stratum witness words re-walked with exact integers (lengths {info}): first switch at step 1 / 2 as claimed, every window lands on one digit')
# ---------------- V6 reach tables: brute force stratum 1 and 2, d <= 14
def reach_brute(mach, st, D, M):
    res = {}
    for d in range(st + 1, D + 1):
        n = d - 1; free = n - st; sets = [set() for _ in range(M + 1)]
        for msk in range(2 ** free):
            word = [0] * (st - 1) + [1] + [msk >> j & 1 for j in range(free)]
            B = 0
            for s, e in enumerate(word, 1): Q, B = stepx(mach, B, 9 ** s, e)
            for m in range(1, M + 1): sets[m].add(B % 8 ** m)
        res[d] = [len(sets[m]) for m in range(1, M + 1)]
    return res
okr = True
for mach, nm in ((0, 'B32'), (1, 'B32P')):
    for st in (1, 2):
        tab = {}
        for ln in open(os.path.join(RAW, f'reach_{nm}_s{st}.txt')):
            p = ln.split(); tab[int(p[5])] = [int(p[i + 1].split('/')[0]) for i in range(6, 14, 2)]
        br = reach_brute(mach, st, 14, 4)
        okr &= all(br[d] == tab[d] for d in br)
check('V6', okr, 'stratum reach counts mod 8^m, m = 1..4, every depth up to 14, both strata, both machines: brute force equals the stored C tables')
# ---------------- V7 beam states and energy extremes, exact
bm = {n: json.load(open(os.path.join(RAW, f'beam_{n}.json'))) for n in ('B32', 'B32P')}
okb = True
for mach, n in ((0, 'B32'), (1, 'B32P')):
    for k, v in bm[n]['beam'].items():
        k = int(k)
        if k > 9: continue
        E = energy_of(mach, v['B'], v['P'], k); okb &= E == F(v['E'])
check('V7a', okb and float(F(bm['B32']['beam']['10']['E'])) > 6.9997, 'every recorded beam state up to k = 9 re-walked exactly reproduces its energy; B32 k = 10 state > 6.9997')
mono_ok = True; rng2 = random.Random(77)
for _ in range(300):
    mach = rng2.randrange(2); k = rng2.randrange(2, 7); md = 8 ** (k + 1); B = rng2.randrange(md); P = pow(9, rng2.randrange(2 ** (3 * k)), md)
    E = energy_of(mach, B, P, k); kids = []
    for e in (0, 1):
        Q, nb = stepx(mach, B, P, e); kids.append(energy_of(mach, nb % (md // 8), (9 * P) % (md // 8), k - 1))
    mono_ok &= E <= max(kids)
check('V7b', mono_ok, 'monotone theorem E_k(parent) <= max over children of E_(k-1): 300 fresh random states, both machines, k = 2..6')
# ---------------- V8 character split from the corner tables, numerically via complex characters
import cmath
def table(M):
    T = {}
    for ln in gzip.open(os.path.join(ROOT, 'borrowweld595', 'raw', f'corner_{M}_D37.txt.gz'), 'rt'):
        p = ln.split()
        if p[0] != 'C': continue
        d, s0, q, S, c = map(int, p[1:])
        if d in (20, 37) and s0 <= 2: T.setdefault((d, s0), [0] * 8); T[(d, s0)][q] += c * 16 ** S * 49 ** (116 - S)
    return T
Bj = json.load(open(os.path.join(RAW, 'B.json'))); okc = True
for M in ('B32', 'B32P'):
    T = table(M)
    for (d, s0), v in T.items():
        Z = sum(v); P = [a / Z for a in v]
        hat = [abs(sum(P[q] * cmath.exp(2j * math.pi * h * q / 8) for q in range(8))) ** 2 for h in range(8)]
        g = [hat[1] + hat[3] + hat[5] + hat[7], hat[4], hat[2] + hat[6]]
        st = Bj['char'][M][str(d)]['E1' if s0 == 1 else 'E2']
        okc &= all(abs(float(F(a)) - b) < 1e-12 for a, b in zip(st[1], g)) and abs(float(F(st[0])) - sum(g)) < 1e-12
check('V8', okc, 'character groups (odd, h = 4, {2, 6}) of E(1 | d), E(2 | d) at d = 20, 37 recomputed with complex characters: agree with the stored exact values to 1e-12')
# ---------------- planted faults
F1 = mult(0, K6[(0, 6)][1], K6[(0, 6)][2], 6) != K6[(0, 6)][0] - 1
w = json.load(open(os.path.join(RAW, 'witness_k3_s1.json'))); word0 = [int(a) for a in w['word']]; F2 = False; flip = None
for j in range(len(word0) - 1, len(word0) - 11, -1):          # flip switches from the end until one moves the carry off the one-digit set
    word = list(word0); word[j] ^= 1; B = 0
    for s, e in enumerate(word, 1): Q, B = stepx(0, B, 9 ** s, e)
    if len(set(q for q, S in leaves(0, B, 9 ** (len(word) + 1), 3))) != 1: F2 = True; flip = j + 1; break
F3 = c0[6] != 1                       # a planted claim "one one-digit state survives at k = 7"
F4 = round(theta(K6[(0, 6)][0], K6[(0, 6)][0], 6), 5) != 0.49341       # theta recomputed with m_6 swapped for M_6
check('F1', F1, 'planted fault: M_6 numerator lowered by 1 -> the argmax re-walk rejects it')
check('F2', F2, f'planted fault: switch {flip} of the k = 3 stratum-1 witness flipped (the last switch alone keeps the window one-digit; the next one back does not) -> the one-digit check rejects it')
check('F3', F3, 'planted fault: a claimed one-digit state at k = 7 -> the fresh lifting finds none')
check('F4', F4, 'planted fault: theta*_6 computed with m_6 replaced by M_6 -> no longer 0.49341')
L.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL  ({time.time() - T0:.0f} s)'); print(L[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
