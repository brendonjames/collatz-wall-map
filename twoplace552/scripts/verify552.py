# Build 552 verifier. Writes raw/verify.txt, raw/harness.txt, raw/namescan.txt.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B scripts/verify552.py
# The fresh checks here use their own exact Fraction nullspace (no fpylll), so they are independent of the sweep engine.
import os, sys, json, random, math, subprocess, re
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L_ = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L_.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
J = lambda f: json.load(open(os.path.join(RAW, f)))
P0 = J('P0.json'); E1 = J('E1.json'); E2 = J('E2.json'); G = J('G.json')
# ---------------- stored P0
chk(f"P0.1 chart equivalence on {P0['P0.1']['n']:,} starts, last-step formula and B32 monotonicity: 0 / 0 / 0 failures; ghosts constant", P0['P0.1']['bad'] == 0 and P0['P0.1']['last'] == 0 and P0['P0.1']['mono'] == 0 and all(P0['P0.1']['ghosts']))
a = P0['P0.2']; chk(f"P0.2 shift-divisibility: {a['n']} kernel vectors on finite runs, identity/divisibility/size/Lambda failures all 0, valuation exactly 3L on {a['tight']} (sharp)", a['idfail'] == a['divfail'] == a['sizefail'] == a['lamfail'] == 0 and a['tight'] > 0)
a = P0['P0.3']; chk(f"P0.3 H0: factorization both ways, W0-elimination, V0 word law, inf-norm >= 8 ({a['exh']:,} exhaustive vectors, 0 hits), pigeonhole b* found {a['ph'][0]}/{a['ph'][1]}", a['fac'] == a['conv'] == a['mb'] == a['g'] == a['exh_hit'] == 0 and a['ph'][0] == a['ph'][1] > 0)
a = P0['P0.4']; chk(f"P0.4 C(9/8) = 1 on 500 random alpha; full-rank windows force a long V0 direction {a['long'][0]}/{a['long'][1]}", a['cbad'] == 0 and a['long'][0] == a['long'][1] > 0)
chk('P0.5 ghosts (B32P 7, B32 -9 and -5): tilde Lambda = 0 on every kernel vector, window rank <= 1, windows not distinct', all(r[3] == 0 and r[4] <= 1 and not r[5] for g in P0['P0.5'] for r in g[1]))
# ---------------- fresh exact algebra (independent code)
def nullspace(M, n):
    R = [[Fraction(x) for x in r] for r in M]; piv = []; rk = 0
    for c in range(n):
        p = next((i for i in range(rk, len(R)) if R[i][c] != 0), None)
        if p is None: continue
        R[rk], R[p] = R[p], R[rk]; R[rk] = [x / R[rk][c] for x in R[rk]]
        for i in range(len(R)):
            if i != rk and R[i][c] != 0: f = R[i][c]; R[i] = [x - f*y for x, y in zip(R[i], R[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(n) if c not in piv]; out = []
    for fc in free:
        v = [Fraction(0)]*n; v[fc] = Fraction(1)
        for i, pc in enumerate(piv): v[pc] = -R[i][fc]
        den = 1
        for x in v: den = den * x.denominator // math.gcd(den, x.denominator)
        out.append([int(x*den) for x in v])
    return out
def run(W0, cap):
    W = [W0]; D = []
    while len(D) < cap:
        e = W[-1] % 2
        if (9*W[-1] + e) % 8: break
        D.append(e); W.append((9*W[-1] + e)//8)
    return W, D
def lift(word):
    K = len(word); mod = 8**K; s = sum(word[t]*8**t*9**(K - 1 - t) for t in range(K))
    W0 = (-s*pow(9**K, -1, mod)) % mod
    return W0 if W0 >= 2 else W0 + mod
random.seed(55290); bad = 0; n = 0
for _ in range(60):
    m = random.randint(3, 14); L = random.randint(1, 8); word = [random.getrandbits(1) for _ in range(m + L + 2)]
    W, D = run(lift(word), m + L + 10)
    M = [[D[m + i - j] for j in range(m + 1)] for i in range(1, L + 1)]
    for b in nullspace(M, m + 1):
        for c in (1, -2, 3):
            bb = [c*x for x in b]; n += 1
            S0 = sum(W[m + 1 - j]*bb[j] for j in range(m + 1)); SL = sum(W[m + L + 1 - j]*bb[j] for j in range(m + 1))
            if 9**L*S0 != 8**L*SL or S0 % 8**L: bad += 1
chk(f'fresh: shift-divisibility on {n} exact nullspace vectors of 60 lifted finite runs (independent nullspace code): failures {bad}', bad == 0 and n > 100)
# the structural lemma: independent g_0..g_L => g_0 not in span of the V0 constraints (exact rank over Q)
def rankQ(M):
    R = [[Fraction(x) for x in r] for r in M]; rk = 0
    for c in range(len(R[0])):
        p = next((i for i in range(rk, len(R)) if R[i][c] != 0), None)
        if p is None: continue
        R[rk], R[p] = R[p], R[rk]
        for i in range(len(R)):
            if i != rk and R[i][c] != 0: f = R[i][c]/R[rk][c]; R[i] = [x - f*y for x, y in zip(R[i], R[rk])]
        rk += 1
    return rk
random.seed(55291); okc = 0; tot = 0
for _ in range(40):
    m = random.randint(8, 20); L = random.randint(1, 4); w = [random.getrandbits(1) for _ in range(m + L + 2)]
    G_ = [[w[m + i - s] for s in range(m)] for i in range(L + 1)]
    if rankQ(G_) < L + 1: continue
    C = [[9*w[m + i - 1 - s] - 8*w[m + i - s] for s in range(m)] for i in range(1, L + 1)]
    tot += 1; okc += rankQ(C + [G_[0]]) == rankQ(C) + 1
chk(f'fresh: on {tot} words with independent window sums, g_0 is outside the span of the V0 constraints (exact rank goes up by one): {okc}/{tot}', okc == tot and tot > 10)
from itertools import product
hit = sum(1 for b in product(range(-7, 8), repeat=6) if any(b) and sum(x*8**j*9**(5 - j) for j, x in enumerate(b)) == 0)
chk('fresh: no nonzero b in [-7,7]^6 (m = 5, 11,390,624 vectors) has B(8/9) = 0', hit == 0)
alpha_ok = all(sum(ck*Fraction(9, 8)**k for k, ck in enumerate([1 + 9*a[0]] + [9*a[k] - 8*a[k - 1] for k in range(1, len(a))] + [-8*a[-1]])) == 1
               for a in ([Fraction(random.randint(-50, 50), random.randint(1, 9)) for _ in range(random.randint(1, 9))] for _ in range(200)))
chk('fresh: C(9/8) = 1 for 200 random rational alpha', alpha_ok)
th0 = math.log(9/8)/math.log(8)
chk(f'crossover: theta_0 = ln(9/8)/ln 8 = {th0:.6f}, and 3 theta - log2(9/8) changes sign exactly there', abs(th0 - 0.0566426) < 1e-6 and 3*(th0 + 1e-9) - math.log2(9/8) > 0 > 3*(th0 - 1e-9) - math.log2(9/8))
# ---------------- E1 records
chk(f"E1: identity on 100% of reduced kernel vectors of every record K = 20..72 and every (m, L): {E1['iden']:,} vectors, failures {E1['idfail']}", E1['idfail'] == 0 and E1['iden'] > 500000 and len(E1['rows']) == 53)
chk(f"E1: best log2(H*/mu) over all records and pairs is {E1['worst']} < 0", E1['worst'] is not None and E1['worst'] < 0)
# independent vacancy: H* < 1 on every pair with a nonzero kernel (so no nonzero integer vector can beat it), records 20..72
def stepy(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def fr(y):
    k = 0
    while y % 4 == 3: y = stepy(y); k += 1
    return k
lad = {}
for fn in ('cubemitm508/raw/P0_ladder_B32.txt', 'cubemitm508/raw/E1_ladder_B32.txt', 'hullseries511/raw/E1_ladder_K61_62.txt'):
    for ln in open(os.path.join(ROOT, fn)):
        mm = re.match(r'K (\d+) m_K (\d+)', ln)
        if mm: lad[int(mm.group(1))] = int(mm.group(2))
for ln in open(os.path.join(ROOT, 'calendarzero544/raw/E2_ladder_fixed.txt')):
    for K, v in json.loads(ln)['ladder'].items(): lad[int(K)] = int(v['m'])
def rank_mod(rows, p=2**61 - 1):
    R = [[x % p for x in r] for r in rows]; rk = 0
    for c in range(len(R[0])):
        piv = next((i for i in range(rk, len(R)) if R[i][c]), None)
        if piv is None: continue
        R[rk], R[piv] = R[piv], R[rk]; inv = pow(R[rk][c], p - 2, p); R[rk] = [x*inv % p for x in R[rk]]
        for i in range(len(R)):
            if i != rk and R[i][c]: f = R[i][c]; R[i] = [(x - f*y) % p for x, y in zip(R[i], R[rk])]
        rk += 1
    return rk
worstH = -1e9; where = None
for K in sorted(lad):
    y = lad[K]; F = fr(y); W, D = run((y + 5)//4, 10**4); N = 9*W[0]
    for mm_ in range(1, F - 2):
        for L in range(1, F - 1 - mm_):
            if mm_ + L + 1 > len(D): break
            # H* < 1 exactly:  8^(m+L+1) < (N+9) 9^m
            if 8**(mm_ + L + 1) < (N + 9)*9**mm_: continue
            if rank_mod([[D[mm_ + i - j] for j in range(mm_ + 1)] for i in range(1, L + 1)]) < mm_ + 1: worstH = 1; where = (K, mm_, L)
chk(f'fresh vacancy (exact integers, no reduction): on every record K = 20..72, every (m, L) with run length >= m+L+2 has either 8^(m+L+1) < (N+9) 9^m (so H* < 1) or a zero kernel: {where is None}', where is None)
# ---------------- E2 long words
rows = E2['rows']; full = [r for r in rows if r['window_full']]
chk(f"E2: {len(rows)} long words (m = 50..250, five families, theta 0.06..0.20), every kernel certified exact", len(rows) >= 200 and all(r['cert'] for r in rows))
chk(f"E2: on all {len(full)} full-rank-window words the V0 basis has a vector of l1 >= 9^L (the theorem's forced long direction)", len(full) > 0 and all(r['log2_qmax'] >= r['log2_9L'] - 1e-9 for r in full))
chk('E2: the V0 hypothesis (every basis vector below 8^L) holds on no full-rank-window word', not any(r['log2_qmax'] < 3*r['L'] for r in full))
# ---------------- gauntlet
O = G['out']
chk('C4 B32P ghost y = 7: identity and divisibility exact, tilde Lambda = 0 on every kernel vector, window rank 1, windows repeat', all(r['idfail'] == 0 and r['divfail'] == 0 and r['n_nonzero'] == 0 and r['window_rank'] == 1 and not r['distinct'] for r in O['C4 B32P ghost y=7']))
chk('C3 ghosts y = -9 and y = -5: same (window rank 1 / 0)', all(r['idfail'] == 0 and r['n_nonzero'] == 0 and r['window_rank'] <= 1 for k in ('C3 ghost y=-9', 'C3 ghost y=-5') for r in O[k]))
tw = [r for k in O if k.startswith('C2') for r in O[k]]
chk(f'C2 TWIN98 (positive, eternal, strictly increasing; three seeds): identity and divisibility hold on all {sum(r["dimK"] for r in tw)} kernel vectors', all(r['idfail'] == 0 and r['divfail'] == 0 for r in tw))
chk('C2 TWIN98: its windows are full rank, tilde Lambda is nonzero somewhere on K, and the theorem stays consistent because V0 is forced long (a vector of l1 >= 9^L/4)', all(r['window_rank'] == r['L'] + 1 and r['n_nonzero'] >= 1 and r['log2_qmax'] >= r['log2_PL'] - 2 for r in tw))
chk('B52 (U chart, 8U\' = 25U - 68 eps): identity and divisibility exact on its record run', all(r['idfail'] == 0 and r['divfail'] == 0 for r in O['B52 identity']) and len(O['B52 identity']) > 0)
# ---------------- archive, harness, name scan
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, cwd=ROOT, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout + h.stderr)
chk('harness294 blindspot selftest (C1 4/2 relay, 5x+1, B5 and the other controls) passes', h.returncode == 0 and 'SELFTEST PASSED' in h.stdout)
mds = [os.path.join(HERE, '..', 'build552.md')]
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py')] + mds, capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns.stdout)
chk('name scan of build552.md: CLEAN (0 hits)', 'NAME SCAN CLEAN' in ns.stdout)
pyc = [os.path.join(dp, f) for dp, dn, fn in os.walk(os.path.join(HERE, '..')) for f in fn if f.endswith('.pyc')] + [dp for dp, dn, fn in os.walk(os.path.join(HERE, '..')) if dp.endswith('__pycache__')]
chk('no .pyc or __pycache__ inside twoplace552/', not pyc)
L_.append(f'TOTAL {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n'); print('\n'.join(L_))
