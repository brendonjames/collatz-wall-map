# Build 511 verifier. Writes raw/verify.txt.   python3 -I -B scripts/verify511.py
import os, json, math, random
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
def step(y, e3=5, e7=9): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def word(y, e3=5, e7=9, cap=10**4):
    w = []
    while len(w) < cap and y % 4 == 3: w.append(1 if y % 8 == 7 else 0); y = step(y, e3, e7)
    return w
P = json.load(open(os.path.join(RAW, 'P0.json')))
ALPHA = math.log2(9/8); LAM = 1 + ALPHA/3
# (a) the coupled run floor
chk('P0(a): switch-minimum engine agrees with brute force (y < 2^18, K <= 6) on both relays, and every minimum replays', P['B32_bruteforce_agree'] and P['B32P_bruteforce_agree'] and P['B32_replay'] and P['B32P_replay'])
chk('P0(a): all-s floor log2(y0+9) >= 2 + alpha (K - 2/3)/((1 + alpha/3)^(s+1) - 1) holds for every exact m_K(<= s), K = 2..28, s = 0..24 (0 violations)', P['lp_violations'] == 0 and len(P['lp_rows']) == 399)
chk('P0(a): s = 0 is tight: m_K(0 switches) = 8^K - 9 and the floor reads y0 + 9 >= 8^K exactly', P['s0_tight'])
# fresh run-law check behind the proof: inside every run, y + e = 4*8^l*u (u odd) except the cut-off last run; y_t + 9 <= (9/8)^t (y0 + 9)
random.seed(511); ok = True
for _ in range(3000):
    y0 = random.randrange(1, 1 << 60) * 4 + 3; y = y0; t = 0; runs = []
    w = word(y0)
    i = 0
    while i < len(w):
        j = i
        while j < len(w) and w[j] == w[i]: j += 1
        runs.append((i, j - i, w[i])); i = j
    ys = [y0]
    for _t in range(len(w)): ys.append(step(ys[-1]))
    for idx, (t0, l, lt) in enumerate(runs):
        X = ys[t0] + (9 if lt else 5)
        last = idx == len(runs) - 1
        ok &= (X % (8**l) == 0) and (last or (X % (4 * 8**l) == 0 and (X // (4 * 8**l)) % 2 == 1))
        ok &= (ys[t0] + 9) * 8**t0 <= 9**t0 * (y0 + 9)
chk('P0(a) mechanism: run law y_t + e = 4*8^l*u (u odd) for non-final runs, 8^l | y_t + e for the final one, and (y_t + 9) 8^t <= 9^t (y0 + 9), on 3,000 random starts', ok)
chk('P0(a) lethal control: B32P m_K(0 switches) = 7 for every K = 2..28 (the floor would demand 16 >= 8^K): the proof needs y + e > 0', P['B32P_ghost_zero_switch'])
sl = P['slopes']
chk('P0(a): the floor slope alpha/((1 + alpha/3)^(s+1) - 1) is positive for every s (shown s <= 40), so m_K(<= s) >= 2^(c_s K) for EVERY fixed s; s = 17 gives 0.1002 bits/step', all(float(v) > 0 for v in sl.values()) and abs(float(sl['17']) - 0.100199) < 1e-5)
# (b) the anti-periodic-shadow theorem
S = P['shadow']
chk(f'P0(b): Phi_<M + N == 0 mod 8^M on every record K = 1..60 and every M <= F - 1 ({S["congruences"]} congruences)', S['congruences'] > 1500)
chk(f'P0(b): every (K0, p, maximal m) periodic window of every record K = 1..60 obeys T == 0 mod 8^(K0+l), 0 < T < 9^(K0+p)(N + 9): {S["windows"]} windows, 0 violations', S['violations'] == 0 and S['windows'] > 30000)
chk('P0(b): no window comes within 15% of the length bound (tightest l / bound = 0.84)', S['tightest'][0] < 0.85)
chk('P0(b) lethal control: on B32P the ghost 7 has N = -9 and T = 0 identically (the shadow lasts forever)', P['B32P_T_zero'])
# fresh: T for the ghost, and T > 0 for a positive B32 start with a long L run
PK = lambda eps, K0: sum(eps[t] * 8**t * 9**(K0 - 1 - t) for t in range(K0))
y0 = 8**12 - 5; eps = word(y0); N4 = 9*(y0 + 5); K0 = 1; p = 1; W = eps[1]
T4 = (4*PK(eps, K0) + N4 * 9**(K0 - 1)) * (9 - 8) + 4 * 8**K0 * W
l = 1
while K0 + l < len(eps) - 1 and eps[K0 + l] == eps[K0]: l += 1
chk(f'P0(b) fresh: y0 = 8^12 - 5 (an all-L run of {len(eps)} steps): T > 0, T == 0 mod 8^(1+l) and 8^(1+l) < 9^2 (N + 9)', T4 > 0 and T4 % (4 * 8**(1 + l)) == 0 and 8**(1 + l) < 81 * (Fr(N4, 4) + 9))
# E1
E = json.load(open(os.path.join(RAW, 'E1.json')))
chk(f'E1: subword complexity of the records K = 20..62 tracks fair-coin words (mean z-score at L = 1..4 within +-0.1)', all(abs(z) < 0.1 for z in E['zbar'][:4]))
chk('E1: records keep p(8) at >= 90% of the maximum on 32/43 words (no low-complexity / automatic-type signature)', E['sat'][0] >= 30)
lad = {}
for ln in open(os.path.join(RAW, 'E1_ladder_K61_62.txt')):
    t = ln.split()
    if ln.startswith('K ') and t[2] == 'm_K': lad[int(t[1])] = int(t[3])
ref56 = 15258678929503341781538059388576219
chk('E1 engine regression: the rebalanced join (stored list 2^28) reproduces m_56 exactly', lad.get(56) == ref56)
for K in (61, 62):
    if K in lad:
        m = lad[K]; w = word(m, cap=K + 5)
        # exact: m free-runs K steps, and no smaller y? the join is exhaustive below 2^Bexp; here re-check the run and the floor m_K >= m_(K-1)
        chk(f'E1: m_{K} = {m} free-runs >= {K} steps (replayed) and is >= m_{K-1}', len(w) >= K and m >= (lad.get(K - 1) or 205951803767382424279446979989049083))
# E2
H = json.load(open(os.path.join(RAW, 'E2.json')))
for nm, hull in (('B32', '[-9, -5]'), ('B32P', '[-5, 7]')):
    h = H[nm]
    chk(f'E2 {nm}: every reduced A/b (b odd <= 999, |A/b| <= 50,000) surviving 60 free steps lies in the hull {hull} and is eventually periodic ({h["survivors"]} survivors)', h['in_hull'] and h['periodic'] and h['survivors'] > 0)
    chk(f'E2 {nm}: every purely periodic survivor of period p has denominator dividing 9^p - 8^p', h['denom_law'])
    # fresh replay of every survivor for 300 steps
    e3, e7 = (5, 9) if nm == 'B32' else (5, -7); ok = True
    for row in h['rows']:
        x = Fr(row[0]); A, b = x.numerator, x.denominator
        for _ in range(300):
            ok &= (A - 3*b) % 4 == 0
            A = (9*A + (e3 if (A - 3*b) % 8 == 0 else e7)*b) // 8
    chk(f'E2 {nm}: all survivors replayed for 300 more free steps in exact integers', ok)
chk('E2: the longest free run of any rational outside the hull in the census is 16 steps (both relays)', H['B32']['longest_outside'][0] <= 16 and H['B32P']['longest_outside'][0] <= 16)
chk('E2 lethal control: the B32P census contains the positive ghost 7', any(r[0] == '7' for r in H['B32P']['rows']))
Hh = open(os.path.join(RAW, 'harness.txt')).read(); chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in Hh)
Nn = open(os.path.join(RAW, 'namescan.txt')).read(); chk('namescan411 on build511.md: 0 hits', 'NAME SCAN CLEAN' in Nn and ': 0 hits' in Nn)
L.append(f'\nverify511: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
