# Build 555 verifier. Writes raw/verify.txt, raw/harness.txt, raw/namescan.txt.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B scripts/verify555.py
# Re-reads the checkpoints and re-derives the key facts with its own code (fresh step functions, fresh Fractions).
import os, sys, json, math, random, re, subprocess
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L_ = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L_.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
A = json.load(open(os.path.join(RAW, 'A.json'))); B = json.load(open(os.path.join(RAW, 'B.json')))
def stepy(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freerun(y, cap=10**6):
    k = 0
    while k < cap and y % 4 == 3: y = stepy(y); k += 1
    return k
def dist(a):
    f = a - (a.numerator // a.denominator); return min(f, 1 - f)
# ---- Part A checkpoints
chk('A records K = 2..72: arc probes 0 failures, alternating and mod-8 laws 0 failures', A['B']['records_fail'] == 0 and A['B']['laws_fail'] == 0)
chk('A 200000 random starts: 0 failures (arc, death step, laws)', A['B']['random_fail'] == 0 and A['B']['random_laws_fail'] == 0 and sum(A['B']['lens'].values()) == 200000)
chk('A controls: ghosts and B32P y = 7 at beta = 0; TWIN98 fills all 72 bins; B52 chart and 1/25 arc', A['controls']['ghost'] and A['controls']['b32p'] and A['controls']['twin_bins'] == 72 and A['controls']['b52_chart'] and A['controls']['b52_max'] <= 0.04 + 1e-12)
chk('A W-cube, NOT involution, branchless step', A['cube']['small'] and A['cube']['random'] and A['cube']['branchless'])
# fresh: circle-arc equivalence on 3000 random starts, written independently (y chart, real lift by a long truncated tail)
random.seed(91); ok = True
for _ in range(3000):
    y = 4*random.randrange(1, 2**60) + 3; K = freerun(y)
    # letters in the y chart: eps = 1 iff y = 7 mod 8, for the K - 1 surviving W-tests
    ys = [y]
    for _ in range(K): ys.append(stepy(ys[-1]))
    eps = [1 if v % 8 == 7 else 0 for v in ys[:K - 1]]
    W0 = (y + 5)//4
    A_ = sum(F(e, 9) * F(8, 9)**s for s, e in enumerate(eps))
    beta = (W0 + A_ + F(8, 9)**(K - 1) / 3) / 8      # a point one third into the arc
    x = beta
    for t in range(K - 1):
        if not (0 < dist(x) < F(1, 9)) or (8*x).__floor__() != (ys[t] + 5)//4: ok = False
        x *= F(9, 8)
    # at t = K - 1 the next W-test fails: distance >= 1/8
    if dist(x) < F(1, 8) or (8*x).__floor__() != (ys[K - 1] + 5)//4: ok = False
chk('fresh: 3000 random starts, a point inside the arc satisfies 0 < ||beta (9/8)^t|| < 1/9 and W_t = floor(8 beta (9/8)^t) for t < K-1, and ||.|| >= 1/8 at the death step', ok)
# fresh: alternating law on the archive's largest record
m72 = int(json.loads(open(os.path.join(ROOT, 'calendarzero544', 'raw', 'E2_ladder_fixed.txt')).readlines()[-1])['ladder']['72']['m'])
ys = [m72]
for _ in range(72): ys.append(stepy(ys[-1]))
eps = [1 if v % 8 == 7 else 0 for v in ys[:71]]; W0 = (m72 + 5)//4
beta = (W0 + sum(F(e, 9) * F(8, 9)**s for s, e in enumerate(eps)) + F(8, 9)**71 / 2) / 8
ks = []; x = beta
for t in range(71):
    k = x.numerator // x.denominator
    if x - k > F(1, 2): k += 1
    ks.append(k); x *= F(9, 8)
chk('fresh: m_72 obeys 8 k_(t+1) - 9 k_t = eps_(t+1) - eps_t and k_t mod 8 in {0, 1, 7} at every t', all(8*ks[t + 1] - 9*ks[t] == eps[t + 1] - eps[t] and ks[t] % 8 in (0, 1, 7) for t in range(70)))
# fresh: B52 arc half-width. Letters of B52 in the chart V = (17y + 5)/4; max ||beta (25/8)^t|| over a long synthetic orbit approaches 1/25
def stepb(y): return (25*y + 5)//8 if y % 8 == 3 else (25*y + 1)//8
ok = True; mx = F(0)
for y in range(3, 4*20000, 4):
    n = 0; z = y; es = []
    while z % 4 == 3 and n < 12: es.append(1 if z % 8 == 7 else 0); z = stepb(z); n += 1
    if n < 4: continue
    V0 = (17*y + 5)//4; es = es[:n - 1]
    for u in (F(0), F(1, 2), F(1)):
        th = -F(17, 25) * sum(e * F(8, 25)**s for s, e in enumerate(es)) - F(17, 25) * F(8, 25)**len(es) * u * F(25, 17)
        x = (V0 + th) / 8
        for t in range(len(es)):
            d = dist(x); mx = max(mx, d); ok &= d <= F(1, 25); x *= F(25, 8)
chk(f'fresh: B52 survivors (y < 80000, 4+ free steps) keep ||beta (25/8)^t|| <= 1/25 at every surviving step; max seen {float(mx):.5f} (1/17 = 0.0588 is never needed)', ok)
# fresh: NOT involution at K = 75
K = 75; M = 8**(K - 1); G = [(-(8**t) * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
ok = sum(G) % M == M - 1
for _ in range(200):
    mask = random.getrandbits(K - 1); a = sum(g for t, g in enumerate(G) if mask >> t & 1) % M; b = sum(g for t, g in enumerate(G) if not mask >> t & 1) % M
    ok &= a + b == M - 1 and b == a ^ (M - 1)
chk('fresh: NOT involution W0(eps) + W0(not eps) = 8^74 - 1 on 200 random masks at K = 75', ok)
# ---- Part B
chk('B cross-check against the archive, K = 20..72: 0 discrepancies', B['cross']['discrepancies'] == [] and B['cross']['K'][0] == 20 and B['cross']['K'][-1] == 72 and len(B['cross']['K']) == 53)
rec_ = {int(k): int(v) for k, v in B['records'].items()}
chk('B new records K = 73, 74, 75 present', sorted(rec_) == [73, 74, 75])
chk('fresh: m_73 = m_74 free-runs exactly 74 steps, m_75 free-runs 75 (big-integer re-run)', freerun(rec_[73]) == 74 and rec_[74] == rec_[73] and freerun(rec_[75]) == 75)
def corner_ok(m, K):
    M = 8**(K - 1); y = m; tot = 0
    for t in range(K - 1):
        if y % 8 == 7: tot += (-(8**t) * pow(9, -(t + 1), M)) % M
        y = stepy(y)
    return ((m + 5)//4) % M == tot % M
chk('fresh: the records are W-cube corners: (m + 5)/4 mod 8^(K-1) = sum of g_t over the letters read from its orbit (K = 73, 75)', corner_ok(rec_[73], 73) and corner_ok(rec_[75], 75))
# exhaustiveness: the big run's window and corner listing
big = [json.loads(l) for l in open(os.path.join(RAW, 'big67.jsonl'))][-1]
chk('B big run: K0 = 67, window y < 2^154, corners listed include the ghost W = 0, ladder 67..75 and nothing past 75', big['K'] == 67 and big['y_window_log2'] == 154 and big['ghost_W0_listed'] and sorted(map(int, big['ladder'])) == list(range(67, 76)))
lst = big['ladder']['75']['all_below']
chk('fresh: the 4 starts below 2^154 with free run >= 75 all re-run >= 75 and none reaches 76', lst is not None and len(lst) == 4 and all(75 <= freerun(int(y)) < 76 for y in lst))
chk('B lower bound m_76 > 2^154', B['lower'] == {'76': 154})
ceil = dict((e, c) for e, c in B['ceiling'])
allm = {**{K: int(v) for K, v in B['records'].items()}}
chk('B ceiling: e = 49 -> 72, e = 50 -> 74, e = 51 -> 75, monotone in e', ceil[49] == 72 and ceil[50] == 74 and ceil[51] == 75 and all(ceil[e] <= ceil[e + 1] for e in range(1, 51)))
chk('fresh: ceiling e = 50 and 51 from the records: m_74 < 8^50 <= m_75 < 8^51', rec_[74] < 8**50 <= rec_[75] < 8**51)
chk('fresh: ceiling for e = 1..6 by brute force over [1, 8^e)', all(max(freerun(y) for y in range(1, 8**e)) == ceil[e] for e in range(1, 7)))
# harness + name scan
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout + h.stderr)
chk('harness294 --selftest', 'SELFTEST PASSED' in h.stdout)
md = os.path.join(HERE, '..', 'build555.md')
if os.path.exists(md):
    ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), md], capture_output=True, text=True)
    open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns.stdout + ns.stderr)
    mm = re.search(r'(\d+) hit', ns.stdout)
    chk('namescan411 build555.md: 0 hits', ns.returncode == 0 and (mm is None or mm.group(1) == '0'))
else:
    chk('build555.md exists', False)
L_.append(f'{npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n'); print('\n'.join(L_))
sys.exit(1 if nfail else 0)
