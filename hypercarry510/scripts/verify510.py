# Build 510 verifier. Writes raw/verify.txt.   python3 -I -B scripts/verify510.py
import os, json, random
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
def step(y, e3=5, e7=9): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def freerun(y, e3=5, e7=9, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = step(y, e3, e7); k += 1
    return k
P = json.load(open(os.path.join(RAW, 'P0.json')))
for nm in ('B32', 'B32P'):
    chk(f'{nm}: prefixes -> r = S_m mod 8^m is a bijection onto the 2^m integers below 8^m with m free steps (m <= 12)', P[nm]['bij'])
    chk(f'{nm}: forced-switch transducer passes exactly freerun(r) gates on {P[nm]["tested"]} targets, and its forced switch is r\'s own letter', P[nm]['gate'] and P[nm]['letter'] and P[nm]['tested'] > 65000)
    chk(f'{nm}: at the first failing gate, gate value mod 4 = 3 - y_t mod 4 (from c_t = -9^-t (y_t + 5))', P[nm]['gate_mod4'] == [[1, 2], [2, 1], [3, 0]])
    chk(f'{nm}: #corners of F_K below 8^m equals #integers below 8^m with K free steps and is <= 2^m (K <= 14)', P[nm]['count'])
# fresh independent check of the carry identity c_t = -(y_t + 5) 9^-t as 2-adic numbers, modulo 2^120
random.seed(5100); N = 1 << 200; ok = True
D = [(-4 * 8**t * pow(9, -(t + 1), N)) % N for t in range(40)]
for _ in range(2000):
    r = random.randrange(0, 1 << 40) * 4 + 3; S = (-5) % N; y = r
    for t in range(min(freerun(r), 30)):
        c = ((S - r) % N) >> (3*t)                     # exact quotient (S - r)/8^t mod 2^(200-3t)
        ok &= (c - (-(y + 5) * pow(9, -t, 1 << 120))) % (1 << 120) == 0
        eps = (c >> 2) & 1; S = (S + eps * D[t]) % N; y = step(y)
chk('carry identity (S_t - r)/8^t = -9^(-t) (y_t + 5) exact mod 2^120 along 2,000 random free runs', ok)
E = json.load(open(os.path.join(RAW, 'E1_ana.json')))
chk('E1: certifier ladder (K = 36..55) equals Build 508\'s join ladder on every common K (20/20): two independent engines', E['agree'][0] == E['agree'][1] == 20)
full = {r['m']: r for r in E['full']}
chk('E1: K_max(m) computed for every m = 1..36; K_max(36) = 56, so m_K >= 8^36 = 2^108 for every K >= 56', len(full) == 36 and full[36]['Kmax'] == 56)
chk('E1: K_max(m) is non-decreasing and max freerun / log2(8^m) stays in [0.33, 0.58] for all m and in [0.47, 0.52] for m >= 14 (half a step per bit)', all(full[m]['Kmax'] <= full[m + 1]['Kmax'] for m in range(1, 36)) and all(0.47 <= full[m]['ratio'] <= 0.52 for m in full if m >= 14) and all(0.33 <= full[m]['ratio'] <= 0.58 for m in full))
# survival closed form and 2^m leaves
H = {}
for ln in open(os.path.join(RAW, 'E1_m36.txt')):
    t = ln.split()
    if t[0] == 'H': H[(int(t[1]), int(t[2]))] = int(t[3])
chk('E1: the m = 36 run walked exactly 2^36 leaves (every integer below 8^36 with 36 free steps)', sum(H.values()) == 2**36)
chk('E1: gate pass rate N_surv(K+1)/N_surv(K) = 0.2500 +- 0.002 for the first 9 stages past m = 36', all(abs(x - 0.25) < 0.002 for x in E['rates'][:9]))
# direct brute force of max freerun below 8^m for m <= 7, and the certified ceiling numbers at m = 8
chk('E1: brute force max freerun below 8^m (m = 1..7) = 1, 3, 5, 5, 7, 9, 10', [max(freerun(r) for r in range(3, 8**m, 4)) for m in range(1, 8)] == [1, 3, 5, 5, 7, 9, 10])
ok = True
for fn in os.listdir(RAW):
    if fn.startswith('CTRL_B32P_m'):
        txt = open(os.path.join(RAW, fn)).read(); ok &= 'MIN 159 7' in txt and 'FMAX 159' in txt
chk('lethal control B32P: for every tested m (1..24) the integer 7 survives every gate to the cap, so K_max(m) = infinity', ok)
S = json.load(open(os.path.join(RAW, 'E2_series.json')))
chk('E2: eventually periodic switch words: 2-adic series sum equals the cube corner (400/400) and lies in the hull (both relays)', all(S[n]['periodic'][0] == S[n]['periodic'][1] == 400 and S[n]['hull'] for n in S))
chk('E2: every rational A/b (b odd <= 17, |A/b| <= 4096) that survives 150 free steps lies in the hull (B32: [-9,-5], B32P: [-5,7])', S['B32']['eternal_in_hull'] and S['B32P']['eternal_in_hull'])
chk('E2: reflection y -> -14 - y swaps the letters of B32 (free runs equal on |y| < 10^5)', all(freerun(y) == freerun(-14 - y) for y in range(-100000, 100000)))
chk('E2: reflection y -> 2 - y swaps the letters of B32P and maps the ghost 7 to -5', all(freerun(y, 5, -7, 300) == freerun(2 - y, 5, -7, 300) for y in range(-20000, 20000)) and 2 - 7 == -5)
neg = {}
for ln in open(os.path.join(RAW, 'E2_negative_ladder.txt')):
    t = ln.split(); neg[int(t[1])] = int(t[t.index('least_s') + 1])
lad = {}
for fn in (os.path.join(RAW, 'E1_small_ladder.txt'), os.path.join(ROOT, 'cubemitm508', 'raw', 'P0_ladder_B32.txt'), os.path.join(ROOT, 'cubemitm508', 'raw', 'E1_ladder_B32.txt')):
    for ln in open(fn):
        if ln.startswith('K '): t = ln.split(); lad[int(t[1])] = int(t[3])
chk(f'E2: least negative outsider -s with K free steps has s = m_K + 14 at every K = 4..48 ({len(neg)} K)', all(neg[K] == lad[K] + 14 for K in neg if K in lad) and len(neg) == 45)
Hh = open(os.path.join(RAW, 'harness.txt')).read(); chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in Hh)
Nn = open(os.path.join(RAW, 'namescan.txt')).read(); chk('namescan411 on build510.md: 0 hits', 'NAME SCAN CLEAN' in Nn and ': 0 hits' in Nn)
L.append(f'\nverify510: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
