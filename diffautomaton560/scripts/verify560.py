# Build 560 verifier: independent re-derivations of the first-difference law, the transducer, the block laws, the new records and the
# e = 52 ceiling; lethal controls; harness selftest; name scan; hygiene.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B diffautomaton560/scripts/verify560.py
# Reads raw/records.json, raw/A.json, raw/B.json, raw/big68_deep72.json.gz (the K0 = 68 window, corners with free run >= 72). Writes raw/verify.txt.
import os, sys, json, math, random, subprocess, gzip
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L.append(s); print(s, flush=True)
def step(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    if m == 'B52': return (25*y + 5)//8 if y % 8 == 3 else (25*y + 1)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
def fr(m, y, cap=4000):
    k = 0
    while k < cap and y % 4 == 3: y = step(m, y); k += 1
    return k
def orbit(y):
    """W-chart orbit of the start y (y = 3 mod 4): W_0 = (y + 5)/4, letters eps_t = [W_t = 7 mod 8] while W_t = 0 or 7 mod 8, 8 W_(t+1) = 9 W_t + eps_t.
    Returns W_0..W_n (W_n = the first W failing its test) and eps_0..eps_(n-1). Cross-checked below against the y chart: freerun(y) = n + 1."""
    W = (y + 5)//4; Ws = [W]; es = []
    while W % 8 in (0, 7):
        e = 1 if W % 8 == 7 else 0; es.append(e); W = (9*W + e)//8; Ws.append(W)
    return Ws, es
def T(k, e):
    # transducer written from scratch: W_(t+1) = W_t + k_t = k_t - eps_t mod 8 must be 0 (next letter 0) or 7 (next letter 1); then 8 k' = 9 k + eps' - eps
    r = (k - e) % 8
    if r not in (0, 7): return None
    e2 = 0 if r == 0 else 1; return (9*k + e2 - e)//8, e2
recs = {int(k): int(v) for k, v in json.load(open(os.path.join(RAW, 'records.json'))).items()}
A = json.load(open(os.path.join(RAW, 'A.json'))); Bj = json.load(open(os.path.join(RAW, 'B.json')))
L.append('Build 560 verifier (exact integers / Fractions; nothing here uses floats for a decision).')
# 1. records: brute force minimality for small K, free-run check for all
mins = {}
for y in range(3, 1 << 22, 4):
    f = fr('B32', y)
    for K in range(2, f + 1):
        if K not in mins: mins[K] = y
okb = all(mins[K] == recs[K] for K in range(2, 12) if K in mins)
chk(f'records m_2..m_11 re-found by brute force over every y < 2^22 (independent of the cube and the join): {okb}', okb)
chk('every record m_K, K = 2..' + str(max(recs)) + ', free-runs at least K steps (direct big-integer y chart)', all(fr('B32', recs[K]) >= K for K in recs))
# 2. k_t = W_(t+1) - W_t equals the nearest integer to beta (9/8)^t, with beta = lim W_t (8/9)^t approximated from a long survivor
random.seed(56001)
okn = True; nn = 0; okyc = True
starts = [recs[K] for K in recs] + [random.randrange(3, 2**90, 4) for _ in range(3000)]
for y in starts:
    Ws, es = orbit(y); okyc &= fr('B32', y) == len(es) + 1
    for t in range(len(es)):
        k = Ws[t + 1] - Ws[t]
        okn &= 8*Ws[t + 1] == 9*Ws[t] + es[t] and k == (Ws[t] + es[t])//8 == (Ws[t] + 1)//8 and Ws[t] == 8*k - es[t]
        if t + 1 < len(es): okn &= 8*(Ws[t + 2] - Ws[t + 1]) - 9*k == es[t + 1] - es[t] and k % 8 in (0, 1, 7)   # the residue law holds while the next step survives
        nn += 1
chk(f'y chart and W chart agree: freerun(y) = 1 + (number of passed W-tests) on all {len(starts)} starts (the first y step is free because 4W - 5 = 3 mod 4)', okyc)
chk(f'first-difference identity k_t = W_(t+1) - W_t = floor((W_t + 1)/8), W_t = 8 k_t - eps_t, 8 k_(t+1) - 9 k_t = eps_(t+1) - eps_t, k_t mod 8 in {{0, 1, 7}} whenever step t+1 survives: {nn} steps on records + 3,000 random starts', okn)
# nearest integer, exact: unroll 8 W_(t+1) = 9 W_t + eps_t backwards from the horizon: 8 (8/9)^(n-t) W_n / 8 ... gives X_t = (W_t + theta_t)/8 with
# theta_t = (1/9) sum_(j = t..n-1) eps_j (8/9)^(j - t) in [0, 1); then X_t - k_t = (theta_t - eps_t)/8 has size < 1/8.
okq = True
for y in starts[:200]:
    Ws, es = orbit(y); n = len(es)
    for t in range(n):
        th = F(1, 9) * sum(F(es[j]) * F(8, 9)**(j - t) for j in range(t, n))
        X = F(8, 9)**(n - t) * Ws[n] / 8
        okq &= 0 <= th < 1 and X == (Ws[t] + th) / 8 and abs(X - (Ws[t + 1] - Ws[t])) < F(1, 8)
chk('nearest-integer check in exact Fractions: X_t = (8/9)^(n-t) W_n / 8 = (W_t + theta_t)/8 with theta_t in [0, 1), and |X_t - k_t| < 1/8, on 200 orbits, every step', okq)
# 3. transducer from scratch
mm = 0; ns = 0
for y in starts + [random.randrange(3, 2**70, 4) for _ in range(50000)]:
    Ws, es = orbit(y)
    for t in range(len(es)):
        k = Ws[t + 1] - Ws[t]; nx = T(k, es[t])
        if t + 1 < len(es):
            if nx is None or nx != (Ws[t + 2] - Ws[t + 1], es[t + 1]): mm += 1
            ns += 1
        elif nx is not None: mm += 1          # W_(t+1) fails its test, so the transducer must halt here
okd = True
chk(f'2-state (k, eps) transducer rebuilt from the rule "k - eps = 0 (hold) or 7 (switch) mod 8": {ns} transitions on records + 53,000 random starts, mismatches {mm}; and the death step is exactly the illegal residue', mm == 0 and okd)
chk(f'stored Stage A transducer audit: 0 mismatches over {A["A2"]["steps"]} steps', A['A2']['mismatches'] == 0)
# 4. block laws, re-derived with a fresh block splitter
okv = True; okj = True; nb = 0; nj = 0
for K, y in recs.items():
    Ws, es = orbit(y); ks = [b - a for a, b in zip(Ws, Ws[1:])]
    runs = []; i = 0
    while i < len(es):
        j = i
        while j < len(es) and es[j] == es[i]: j += 1
        if j < len(es): runs.append((i, j - i, es[i]))
        i = j
    qq = []
    for t, Lb, b in runs:
        k = ks[t]; v = 0
        while k % 2 == 0: k //= 2; v += 1
        q = ks[t] >> (3*(Lb - 1))
        okv &= v == 3*(Lb - 1) and q % 8 == (7 if b == 0 else 1); nb += 1; qq.append((Lb, b, q))
    for (L1, b1, q1), (L2, b2, q2) in zip(qq, qq[1:]):
        N = 9**L1 * q1 + (1 if b1 == 0 else -1); okj &= N == q2 * 8**L2; nj += 1
chk(f'block valuation law v2(k_t) = 3(L - 1), k_t / 8^(L-1) = 7 (0-block) or 1 (1-block) mod 8, on {nb} closed blocks', okv and nb == A['A3']['blocks'])
chk(f'block-jump law 9^(L_i) q_i + s_i = q_(i+1) 8^(L_(i+1)) on {nj} jumps', okj and nj == A['A3']['jumps'])
okt = True
for K, y in list(recs.items())[:40]:
    Ws, es = orbit(y)
    D, E = Ws[:], es[:]
    for r in range(6):
        for t in range(min(len(D) - 1, len(E))): okt &= 8*D[t + 1] - 9*D[t] == E[t]
        D = [b - a for a, b in zip(D, D[1:])]; E = [b - a for a, b in zip(E, E[1:])]
chk('difference tower 8 D^r_(t+1) - 9 D^r_t = Delta^r eps_t for r = 0..5 on 40 record orbits', okt)
# 5. Stage B: the new data
big = json.load(gzip.open(os.path.join(RAW, 'big68_deep72.json.gz'), 'rt'))
deep = [(int(x['y']), x['fr'], int(x['W']), int(x['mask'], 16)) for x in big['deep']]
K0 = big['K0']; n = 3*K0 - 3; M = 1 << n
G = [(-(8**t) * pow(9, -(t + 1), M)) % M for t in range(K0 - 1)]
okc = all(y == 4*W - 5 and fr('B32', y) == f and sum(G[i] for i in range(K0 - 1) if mask >> i & 1) % M == W for y, f, W, mask in deep)
chk(f'every one of the {len(deep)} stored corners with free run >= 72 (window y < 2^{big["BW"] + 2}) is a cube corner of its mask and free-runs exactly as stored; driver re-check failures {big["bad"]}', okc and big['bad'] == 0)
c = [sum(1 for y, f, W, m in deep if y < 2**154 and f >= K) for K in (73, 74, 75)]
chk(f'[0, 2^154) slice reproduces Build 555: {c} = [243, 59, 4]', c == [243, 59, 4])
okm = all(min(y for y, f, W, m in deep if f >= K) == recs[K] for K in range(72, 76))
chk('m_72 .. m_75 re-derived from the window equal the archive records', okm)
nr = Bj['new_records']
for K, v in nr.items():
    K = int(K)
    if v is None:
        chk(f'm_{K} > 2^{big["BW"] + 2}: no stored corner free-runs {K} steps', not any(f >= K for y, f, W, m in deep))
    else:
        y = int(v); Ws, es = orbit(y)
        k, e, cnt = Ws[1] - Ws[0], es[0], 1          # transducer-only count of passed W-tests
        while True:
            nx = T(k, e)
            if nx is None: break
            k, e = nx; cnt += 1
        chk(f'm_{K} = {y} (2^{math.log2(y):.3f}): free run {fr("B32", y)} in the y chart, 1 + {len(es)} in the W chart, 1 + {cnt} by the transducer alone (all >= {K}), and no smaller window start reaches {K}',
            fr('B32', y) >= K and fr('B32', y) == len(es) + 1 == cnt + 1 and min(yy for yy, f, W, m in deep if f >= K) == y and y < 2**(big['BW'] + 2))
ceil = dict((e, v) for e, v in Bj['ceiling'])
c555 = dict((e, v) for e, v in json.load(open(os.path.join(ROOT, 'circlearc555', 'raw', 'B.json')))['ceiling'])
allrec = dict(recs); allrec.setdefault(1, 3); allrec.update({int(K): int(v) for K, v in nr.items() if v is not None})
ok52 = ceil[52] == max(K for K, y in allrec.items() if y < 8**52) == max(f for y, f, W, m in deep if y < 8**52)
chk(f'universal ceiling: entries e = 1..51 equal Build 555 and the new e = 52 entry is {ceil[52]} three ways (stored, record ladder, window maximum)', all(ceil[e] == c555[e] for e in range(1, 52)) and ok52)
sm = max(f for y, f, W, m in deep if 8**51 <= y < 8**52)
chk(f'R_max(52) = {sm} - 52 = {sm - 52} from the exhaustive e = 52 shell (free run >= 68 is complete there); stored {Bj["Rmax52"]}, R_oct(52) = {Bj["Roct52"]}', Bj['Rmax52'] == sm - 52 and Bj['Roct52'] >= Bj['Rmax52'])
# 6. controls
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes (its controls include the 4/2 relay and 5x+1)', hr.returncode == 0 and 'SELFTEST PASSED' in hr.stdout)
res = set()
for s in range(400):
    y = random.randrange(10**6, 10**12); prev = None
    for t in range(40):
        y2 = step('TWIN98', y); k = y2 - y
        if k > 0: res.add(k % 8)
        y = y2
chk(f'C2 TWIN98 is rejected: its first differences hit residues {sorted(res)} mod 8, not just {{0, 1, 7}}; the transducer has no state for them (TWIN98 keeps the whole circle)', len(res) == 8)
chk('C3 ghosts: B32 -5 (W = 0) and -9 (W = -1) are fixed points with k = 0 for ever; B32P 7 (W = 3) is fixed with k = 0; the ladder never counts them (W < 2 is skipped, and 7 is not a B32 fixed point)',
    step('B32', -5) == -5 and step('B32', -9) == -9 and step('B32P', 7) == 7 and step('B32', 7) != 7 and T(0, 0) == (0, 0))
chk('C4 B32P full is rejected: its ghost y = 7 free-runs for ever (cap 4000 reached), so no finite ceiling or ladder exists', fr('B32P', 7) == 4000)
mis = 0; tried = 0
for s in range(20000):
    y = random.randrange(3, 2**60, 4)
    if y % 512 == 7: continue          # ghost-stripped and halo-stripped (the 3-digit octal halo of 7)
    tried += 1
    if fr('B32P', y) != fr('B32', y): mis += 1
chk(f'C4 B32P ghost-stripped / halo-stripped is rejected: off the ghost and its halo the B32 transducer misreads the B32P free run on {mis} of {tried} random starts', mis > 0)
okb52 = False
for s in range(2000):
    y = random.randrange(3, 2**60, 4); y2 = step('B52', y)
    if y2 % 4 == 3:
        y3 = step('B52', y2); k1 = y2 - y; k2 = y3 - y2
        if abs(8*k2 - 25*k1) > 1: okb52 = True; break
chk('C4 B52 is rejected: its first differences break 8 k_(t+1) - 9 k_t in {-1, 0, 1} (multiplier 25, the climb is not a 9/8 arc)', okb52)
# 7. scan, hygiene
for f in ('build560.md', 'raw/A.txt', 'raw/B.txt'):
    p = os.path.join(B, f)
    if os.path.exists(p):
        s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {f}: 0 hits', 'CLEAN' in s.stdout.upper())
pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc or __pycache__ inside diffautomaton560/', not pyc)
L.append(f'TOTAL: {NP[0]} PASS, {NP[1]} FAIL'); print(L[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
