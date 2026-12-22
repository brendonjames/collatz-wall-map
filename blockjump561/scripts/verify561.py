# Build 561 verifier: independent re-derivations of the Lambda law, the reduced block-jump equation, the gate, the corrected valuation lock,
# the exact 8^(-L) per-block measure and its independence, the B-block identity, the periodic-tail fixed points, the K0 = 69 window
# (four ways per corner, slice vs Build 560, new records, C(53), R_max(53)); lethal controls; harness; name scan; hygiene.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B blockjump561/scripts/verify561.py
# Reads raw/A.json, raw/B.json, raw/big69_deep72.json.gz and the Build 560 records. Writes raw/verify.txt.
import os, sys, json, gzip, math, random, subprocess, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
def v2(n):
    c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c
def Lam(L): return sum(9**j for j in range(L))
def step(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    if m == 'B52': return (25*y + 5)//8 if y % 8 == 3 else (25*y + 1)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
def fr(y, m='B32', cap=5000):
    k = 0
    while k < cap and y % 4 == 3: y = step(m, y); k += 1
    return k
L_.append('Build 561 verifier (exact integers / Fractions).')
A = json.load(open(os.path.join(RAW, 'A.json')))
# 1. Lambda law (sum form, independent of the closed form)
chk('Lambda(L) = 1 + 9 + ... + 9^(L-1) satisfies Lambda = L mod 8 and v2(Lambda) = v2(L) for L = 1..2048', all(Lam(L) % 8 == L % 8 and v2(Lam(L)) == v2(L) for L in range(1, 2049)))
# 2. records: blocks from the y chart (independent of the W chart)
recs = {int(k): int(v) for k, v in json.load(open(os.path.join(ROOT, 'diffautomaton560', 'raw', 'records.json'))).items()}
for k, v in json.load(open(os.path.join(ROOT, 'diffautomaton560', 'raw', 'B.json')))['new_records'].items():
    if v is not None: recs[int(k)] = int(v)
def yblocks(y):
    ys = [y]; let = []
    while y % 4 == 3: let.append(0 if y % 8 == 3 else 1); y = step('B32', y); ys.append(y)
    Ws = [(v + 5)//4 for v in ys[:len(let)]]          # W_t for every surviving y_t (y_t = 3 mod 4)
    ks = [Ws[t + 1] - Ws[t] for t in range(len(Ws) - 1)]
    out = []; i = 0; e = let[:len(ks)]
    while i < len(e):
        j = i
        while j < len(e) and e[j] == e[i]: j += 1
        if j < len(e): out.append((i, j - i, e[i], ks[i]))
        i = j
    return out
okE = okG = okLk = True; nj = 0; nb = 0
for K, y in recs.items():
    bl = yblocks(y); qs = []
    for t, L, b, k in bl:
        s = 1 if b == 0 else -1; q = k // 8**(L - 1); nb += 1
        okE &= k % 8**(L - 1) == 0 and (q + s) % 8 == 0; qs.append((t, L, s, (q + s)//8))
    for (t, L, s, u), (t2, L2, s2, u2) in zip(qs, qs[1:]):
        if t2 != t + L: continue
        nj += 1; N = 9**L * u - s * Lam(L)
        okE &= N == 8**(L2 - 1) * (8*u2 + s) and s2 == -s
        if L2 == 1: okG &= (u - s*(L + 1)) % 8 == 0
        else:
            okG &= (u - s*L) % 8 == 0
            if v2(L) < 3*(L2 - 1) and u: okLk &= v2(u) == v2(L)
chk(f'reduced block-jump equation 9^L u - s Lambda(L) = 8^(L\'-1)(8u\' + s) with the sign flip, rebuilt from the y chart on every record K = 2..78: {nb} blocks, {nj} jumps', okE and nb == A['A1']['blocks'] and nj == A['A1']['jumps'])
chk('mod-8 gate (next length 1 iff u = s(L+1), length >= 2 iff u = sL mod 8) on every record jump', okG)
chk('corrected valuation lock v2(u) = v2(L) whenever v2(L) < 3(L\'-1) and L\' >= 2, on every record jump', okLk)
# 3. exact per-block measure and independence
okm = True
for s in (1, -1):
    for L in range(1, 7):
        cnt = {}
        for u in range(8**3):
            N = 9**L * u - s * Lam(L); Lp = next((c for c in (1, 2, 3) if (N - s * 8**(c - 1)) % 8**c == 0), None)
            cnt[Lp] = cnt.get(Lp, 0) + 1
        okm &= cnt.get(1) == 64 and cnt.get(2) == 8 and cnt.get(3) == 1
chk('per-block measure: over all u mod 8^3, exactly 64 / 8 / 1 residues give next length 1 / 2 / 3, every L = 1..6 and s = +-1 (measure 8^(-L\'), total -> 1/7)', okm)
oki = True
for s in (1, -1):
    for L in (1, 2, 5):
        for Lp in (1, 2):
            c = next(u for u in range(8**Lp) if (9**L * u - s * Lam(L) - s * 8**(Lp - 1)) % 8**Lp == 0)
            img = set(((9**L * (c + 8**Lp * v) - s * Lam(L) - s * 8**(Lp - 1)) // 8**Lp) % 64 for v in range(64))
            oki &= len(img) == 64
chk('independence: on each closing class u = c mod 8^(L\'), the next u\' runs over every residue mod 64 exactly once as u runs over the class mod 8^(L\'+2)', oki)
chk('geometric sum: sum_(l >= 1) 8^(-l) = 1/7 and sum l 7 8^(-l) = 8/7 (exact, closed forms 1/(8-1) and 8/(8-1)^2 * 7)', F(1, 7) == F(1, 8) / (1 - F(1, 8)) and F(8, 7) == 7 * F(1, 8) / (1 - F(1, 8))**2)
# 4. B-block identity (written from scratch)
okB = True; nB = 0
for K, y in recs.items():
    bl = yblocks(y)
    ch = []
    for t, L, b, k in bl:
        ch.append((t, L, 1 if b == 0 else -1, k // 8**(L - 1)))
    for i0 in range(len(ch)):
        for Bn in range(1, 5):
            seg = ch[i0:i0 + Bn + 1]
            if len(seg) < Bn + 1 or any(seg[j + 1][0] != seg[j][0] + seg[j][1] for j in range(Bn)): break
            Ls = [c[1] for c in seg]; q1 = seg[0][3]; s1 = seg[0][2]
            rhs = seg[Bn][3] * 8**sum(Ls[1:Bn + 1])
            lhs = 9**sum(Ls[:Bn]) * q1 + s1 * sum((-1)**i * 9**sum(Ls[i + 1:Bn]) * 8**sum(Ls[1:i + 1]) for i in range(Bn))
            okB &= lhs == rhs; nB += 1
chk(f'corrected B-block identity on {nB} chains (B = 1..4) of the record orbits', okB)
# 5. periodic fixed points
ints = 0; n = 0
for p in (2, 4):
    for Ls in itertools.product(range(1, 4), repeat=p):
        for s0 in (1, -1):
            a, c = F(1), F(0); s = s0
            for i in range(p):
                L, Lp = Ls[i], Ls[(i + 1) % p]
                a = a * F(9**L, 8**Lp); c = c * F(9**L, 8**Lp) - F(s * (Lam(L) + 8**(Lp - 1)), 8**Lp); s = -s
            f = c / (1 - a); n += 1
            ints += f.denominator == 1
chk(f'periodic block patterns (period 2, 4; lengths <= 3; {n} patterns): no fixed point of the composed reduced map is an integer', ints == 0)
# 6. Stage B
bpath = os.path.join(RAW, 'B.json'); gpath = os.path.join(RAW, 'big69_deep72.json.gz')
if os.path.exists(bpath) and os.path.exists(gpath):
    Bj = json.load(open(bpath)); g = json.load(gzip.open(gpath, 'rt'))
    deep = [(int(x['y']), x['fr'], int(x['W']), int(x['mask'], 16)) for x in g['deep']]
    K0 = g['K0']; M = 1 << (3*K0 - 3); G = [(-(8**t) * pow(9, -(t + 1), M)) % M for t in range(K0 - 1)]
    okc = all(y == 4*W - 5 and fr(y) == f and sum(G[i] for i in range(K0 - 1) if m >> i & 1) % M == W for y, f, W, m in deep)
    chk(f'all {len(deep)} stored corners (free run >= 72, window y < 2^{g["BW"] + 2}) are cube corners of their masks and free-run exactly as stored; driver failures {g["bad"]}', okc and g['bad'] == 0)
    g560 = json.load(gzip.open(os.path.join(ROOT, 'diffautomaton560', 'raw', 'big68_deep72.json.gz'), 'rt'))
    s560 = sorted(int(x['y']) for x in g560['deep']); s561 = sorted(y for y, f, W, m in deep if y < 2**158)
    chk(f'[0, 2^158) slice: the {len(s561)} corners with free run >= 72 are EXACTLY Build 560\'s {len(s560)} (same starts, bit for bit)', s560 == s561)
    allr = dict(recs); allr[1] = 3
    for K, v in Bj['new_records'].items():
        K = int(K)
        if v is None: chk(f'm_{K} > 2^{g["BW"] + 2}: no corner free-runs {K} steps', not any(f >= K for y, f, W, m in deep))
        else:
            y = int(v); allr[K] = y
            chk(f'm_{K} = {y} (2^{math.log2(y):.3f}) free-runs >= {K} and is the smallest window start that does', fr(y) >= K and min(yy for yy, f, W, m in deep if f >= K) == y)
    ce = dict((e, v) for e, v in Bj['ceiling']); c560 = dict((e, v) for e, v in json.load(open(os.path.join(ROOT, 'diffautomaton560', 'raw', 'B.json')))['ceiling'])
    c53 = max(K for K, y in allr.items() if y < 8**53)
    chk(f'C(e) for e = 1..52 equals Build 560 and C(53) = {ce[53]} two ways (ladder {c53}, window max {max(f for y, f, W, m in deep if y < 8**53)})',
        all(ce[e] == c560[e] for e in range(1, 53)) and ce[53] == c53 == max(f for y, f, W, m in deep if y < 8**53))
    sm = max(f for y, f, W, m in deep if 8**52 <= y < 8**53)
    chk(f'R_max(53) = {sm} - 53 = {sm - 53} from the exhaustive shell [2^156, 2^159); stored {Bj["Rmax53"]}, R_oct(53) = {Bj["Roct53"]} >= R_max', Bj['Rmax53'] == sm - 53 and Bj['Roct53'] >= sm - 53)
else:
    chk('Stage B files present (raw/B.json, raw/big69_deep72.json.gz)', False)
# 7. controls
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes (its controls include the 4/2 relay and 5x+1)', hr.returncode == 0 and 'SELFTEST PASSED' in hr.stdout)
chk('C2 TWIN98 rejected: 3 is a positive fixed point (eternal free run at weight 2), so no block ever closes and the block map never runs', step('TWIN98', 3) == 3 and fr(3, 'TWIN98') == 5000)
chk('C3 ghosts -5, -9 fixed on B32 (k = 0 for ever) and 7 fixed on B32P', step('B32', -5) == -5 and step('B32', -9) == -9 and step('B32P', 7) == 7)
random.seed(56101); badP = 0; totP = 0
for _ in range(400):
    y = random.randrange(3, 2**60, 4)
    if y % 512 == 7: continue
    ys = [y]
    while y % 4 == 3 and len(ys) < 200: y = step('B32P', y); ys.append(y)
    if len(ys) < 4: continue
    Ws = [(v + 5)//4 for v in ys[:-1]]; ks = [b - a for a, b in zip(Ws, Ws[1:])]
    for k in ks:
        totP += 1
        if k % 8 not in (0, 1, 7): badP += 1
chk(f'C4 B32P (ghost- and halo-stripped starts, y != 7 mod 512): first differences leave {{0, 1, 7}} mod 8 on {badP} of {totP} steps, so the B32 transducer and block law do not apply', badP > 0)
chk('C4 B32P full: the ghost 7 free-runs for ever (cap 5000)', fr(7, 'B32P') == 5000)
okb52 = False
for _ in range(2000):
    y = random.randrange(3, 2**60, 4); y2 = step('B52', y)
    if y2 % 4 == 3:
        k1 = y2 - y; k2 = step('B52', y2) - y2
        if abs(8*k2 - 9*k1) > 1: okb52 = True; break
chk('C4 B52 rejected: its first differences break 8 k\' - 9 k in {-1, 0, 1}', okb52)
for f in ('build561.md', 'raw/A.txt', 'raw/B.txt'):
    p = os.path.join(B, f)
    if os.path.exists(p):
        s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {f}: 0 hits', 'CLEAN' in s.stdout.upper())
pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc or __pycache__ inside blockjump561/', not pyc)
L_.append(f'TOTAL: {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
