# Build 564 verifier: fresh code for the block-pinning inequality and gate on the records, the B52 arc picture, the B-block identity and the
# telescoping of the multi-block floor, the alternating closed form, the window counts, every new tau rung's witness word, the C desert tree
# against fresh Python levels, the archived tau table re-derivations, controls C1-C4, harness, name scan, hygiene and (given the exit-gate
# diff file) the archive snapshot.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B realblock564/scripts/verify564.py [SNAPSHOT_DIFF_JSON]
import os, sys, json, re, math, subprocess, random
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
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
Lam = lambda L: (9**L - 1)//8
A = json.load(open(os.path.join(RAW, 'A.json'))); Bj = json.load(open(os.path.join(RAW, 'B.json')))
L_.append('Build 564 verifier (exact integers / Fractions unless marked MEASURED).')
recs = {int(k): int(v) for k, v in json.load(open(os.path.join(ROOT, 'diffautomaton560', 'raw', 'records.json'))).items()}
for fn in (('diffautomaton560', 'raw', 'B.json'), ('blockjump561', 'raw', 'B.json')):
    for k, v in json.load(open(os.path.join(ROOT, *fn)))['new_records'].items():
        if v is not None: recs[int(k)] = int(v)
chk(f'records K = 2..80 loaded ({len(recs)}), each free-runs >= K', len(recs) == 79 and all(fr(y) >= K for K, y in recs.items()))
# 1. pinning, fresh: blocks read straight off the y-orbit
def worbit(y):
    W = (y + 5)//4; Ws = [W]; es = []
    while W % 8 in (0, 7):
        e = int(W % 8 == 7); es.append(e); W = (9*W + e)//8; Ws.append(W)
    return Ws, es
okP = True; nP = 0; okG = True
for K, y in recs.items():
    Ws, es = worbit(y); n = len(es); th = F(1, 3)
    for t in range(n - 1, -1, -1): th = (es[t] + 8*th) / 9
    beta = (Ws[0] + th) / 8
    i = 0; bl = []
    while i < n:
        j = i
        while j < n and es[j] == es[i]: j += 1
        if j < n: bl.append((i, j - i, 1 if es[i] == 0 else -1))
        i = j
    for idx, (t, L, s) in enumerate(bl):
        k = Ws[t + 1] - Ws[t]; q = k // 8**(L - 1); u = (q + s) // 8
        okP &= k == q * 8**(L - 1) and (q + s) % 8 == 0
        okP &= abs((u - F(s, 8)) - beta * F(9, 8)**t / 8**L) < F(1, 9 * 8**L); nP += 1
        okP &= u == math.floor(beta * F(9, 8)**t / 8**L + F(s, 8) + F(1, 2))
        if idx + 1 < len(bl) and bl[idx + 1][0] == t + L:
            L2 = bl[idx + 1][1]; okG &= (9**L * u - s * (Lam(L) + 8**(L2 - 1))) % 8**L2 == 0
chk(f'block pinning |(u_i - s_i/8) - beta (9/8)^t_i / 8^L_i| < 1/(9 8^L_i) and u_i = round(.), at a different tail (1/3): {nP} closed blocks on 79 records', okP)
chk('the rounded integer passes the gate 9^L u = s (Lambda(L) + 8^(L\'-1)) mod 8^L\' at every closed jump', okG)
chk('stored audit: 1548 blocks, 1469 gates, 0 failures, worst |dev| 9 8^L < 1', A['A1']['blocks'] == 1548 and A['A1']['gates'] == 1469 and not any(A['A1']['bad'].values()) and A['A1']['worst'] < 1)
# 2. B52 arcs, fresh
rng = random.Random(5640); okB = True
a0 = (F(1, 2) - F(5, 34) - F(1, 425), F(1, 2) - F(5, 34)); a1 = (F(5, 8) - F(5, 34) - F(1, 136), F(5, 8) - F(5, 34) - F(1, 200))
for _ in range(800):
    y = 8 * rng.randrange(1, 10**7) + 3
    W = (y + 5)//4; Ws = [W]; es = []
    while W % 8 in (4, 5):
        e = W % 8 - 4; es.append(e); W = (25*W - 20 - e)//8; Ws.append(W)
    okB &= fr(y, 'B52') == len(es) + 1
    th = F(1, 40)
    for t in range(len(es) - 1, -1, -1): th = (es[t] + 8*th) / 25
    beta = (Ws[0] - F(20, 17) - th) / 8
    for t in range(len(es) + 1):
        f = (beta * F(25, 8)**t) % 1; ina = a0[0] <= f <= a0[1] or a1[0] <= f <= a1[1]
        okB &= ina == (t < len(es))
chk('B52: chart survival W mod 8 in {4, 5}, 8W\' = 25W - 20 - eps matches the B52 free run (freerun = 1 + tests passed), and survival <=> beta (25/8)^t mod 1 in the two 1/425 slivers (800 random starts, every step)', okB)
chk('B52 slivers: widths 1/425 each, total 2/425 < 2/9; growth log2(25/8) = 1.644 vs log2(9/8) = 0.170 bits/step', a0[1] - a0[0] == F(1, 425) and a1[1] - a1[0] == F(1, 425))
# 3. multi-block: identity and telescoping, fresh
okT = True
for Ls in [(1, 1, 1), (2, 1, 3), (1, 4, 2, 1), (3, 3), (1, 1, 1, 1, 1, 5)]:
    ti = 7; t_last = ti + sum(Ls[:-1])
    lhs = F(8, 9)**ti * 8**(Ls[0] - 1) * F(8**sum(Ls[1:]), 9**sum(Ls[:-1]))
    okT &= lhs == 8**(Ls[-1] - 1) * F(8, 9)**t_last
chk('telescoping (exact): (8/9)^t_i 8^(L_i - 1) 8^(L_(i+1)+..+L_(i+B)) / 9^(L_i+..+L_(i+B-1)) = 8^(L_(i+B) - 1) (8/9)^t_(i+B)', okT)
chk('alternating closed form sum_(j=1..B) (-1)^(j-1) 9^(B-j) 8^(j-1) = (9^B - (-8)^B)/17, B = 1..40', all(17 * sum((-1)**(j - 1) * 9**(B - j) * 8**(j - 1) for j in range(1, B + 1)) == 9**B - (-8)**B for B in range(1, 41)))
chk(f'stored multi-block audit: identity exact on {A["A2"]["identity_instances"]} instances, every floor below the true log2 W_0, gain over single-block <= 3 bits', A['A2']['identity_ok'] and A['A2']['valid'] and A['A2_gain'] < 3)
# 4. window counts: fresh corner set at t = 8 and one window
C8 = []
for W in range(0, 8**6):
    w = W; ok = True
    for _ in range(6):
        if w % 8 not in (0, 7): ok = False; break
        w = (9*w + (w % 8 == 7))//8
    if ok: C8.append(W)
chk('corner set: exactly 2^t residues mod 8^t pass t tests (t = 6, brute force over all 8^6)', len(C8) == 2**6)
chk('stored window means match N 4^-t within 4% at every (t, window) with predicted count >= 32', all(abs(v[1] - v[0]) / v[0] < 0.04 for v in A['A3'].values() if v[0] >= 32))
# 5. tau push: every witness word, fresh
okR = True; nR = 0
for r in Bj['B1']['runs']:
    if r.get('found'):
        dg = r['digits']; z = 0
        for d, t in enumerate(dg):
            c = (3 - z) % 4; okR &= t in (c, c + 4); z = step('B32', z + t * 9**d)
        Tn = sum(t * 8**d for d, t in enumerate(dg)); okR &= len(dg) == r['m'] and sum(pop(t) for t in dg) == r['weight'] <= r['K'] and fr(Tn) >= r['m']; nR += 1
chk(f'tau push: all {nR} SAT witness words obey the coin rule, have the stated weight <= K and free-run >= m (fresh big-integer check)', okR)
cert = {int(k): v for k, v in Bj['B1']['certified'].items()}
chk(f'tau push: certified rungs ' + ', '.join(f'tau_{m} = {v}' for m, v in sorted(cert.items())) + ' are non-decreasing and start from tau_86 = 53', cert.get(86) == 53 and all(cert[m] <= cert[m2] for m in cert for m2 in cert if m < m2))
# 6. desert tree: fresh Python levels to r = 16 against the C output
inc = {int(a): int(b) for a, b in (ln.split() for ln in open(os.path.join(ROOT, 'freecap8_478', 'raw', 'incumbents_frontslice370.txt')) if ln.strip())}
Rv = 16; cnt = [0]*(Rv + 1); Mr = [0]*(Rv + 1); st = [(3, -1, 0)]
while st:
    T, a, r = st.pop(); Ft = fr(T); cnt[r] += 1; Mr[r] = max(Mr[r], Ft)
    if r < Rv:
        for b in range(a + 1, 3*Ft): st.append((T + (1 << (b + 2)), b, r + 1))
Lv = {int(k): v for k, v in Bj['B2']['levels'].items()}
chk(f'C desert tree: fresh Python depth-first levels 0..{Rv} have the same node counts and M(r)', all(cnt[r] == Lv[r]['nodes'] and Mr[r] == Lv[r]['M'] for r in range(Rv + 1)))
chk(f'C desert tree: every level\'s smallest M(r) start (r = 0..{Bj["B2"]["R"]}) has weight 2 + r and free run M(r); no overflow', all(pop(Lv[r]['arg']) == r + 2 and fr(Lv[r]['arg']) == Lv[r]['M'] for r in Lv) and 'overflow 0' in Bj['B2']['engine'])
chk(f'tree tau_d* = archived table for d = 1..{Bj["B2"]["tree_range"] if "tree_range" in Bj["B2"] else Bj["B3"]["tree_range"]} and the all-d floor tau_d* >= {Bj["B2"]["R"] + 3} for d > {Bj["B2"]["dmax"]}', Bj['B2']['tau_ok'] and Bj['B2']['agree562'])
bf = {d: min(pop(T) for T in range(3, 8**d, 4) if fr(T) >= d) for d in range(1, 7)}
chk(f'brute force over every T < 8^d, d = 1..6: {[bf[d] for d in range(1, 7)]} = archived table', all(bf[d] == inc[d] for d in bf))
chk('re-verification: Python branch-and-bound m <= 18 and archived certifier lines all consistent; table non-decreasing', Bj['B3']['python'] and all(w[3] for w in Bj['B3']['archived']) and Bj['B3']['monotone'])
# 7. certifier source is 516's verbatim
src = open(os.path.join(HERE, 'freecap564.c')).read().split('\n', 1)[1]; orig = open(os.path.join(ROOT, 'tau86close_516', 'scripts', 'freecap516.c')).read()
chk('scripts/freecap564.c = tau86close_516/scripts/freecap516.c byte for byte below its one added header line', src == orig)
# 8. controls
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes (its controls include the 4/2 relay and 5x+1)', hr.returncode == 0 and 'SELFTEST PASSED' in hr.stdout)
chk('C2 TWIN98 rejected: 3 is a positive fixed point (weight 2), so its desert tree is infinite at level 0', step('TWIN98', 3) == 3)
chk('C3 ghosts -5, -9 (B32) and 7 (B32P) are fixed points; the negative ones sit outside every positive tree and record', step('B32', -5) == -5 and step('B32', -9) == -9 and step('B32P', 7) == 7)
chk('C4 B32P full: level-1 node 7 has infinite free run, desert tree explodes; tau^B32P = 3 at d = 2..4 (brute force)', fr(7, 'B32P') == 5000 and all(min(pop(T) for T in range(3, 8**d, 4) if fr(T, 'B32P') >= d) == 3 for d in (2, 3, 4)))
w_halo = min(pop(T) for T in range(3, 8**4, 4) if fr(T, 'B32P') >= 4 and T % 512 != 7)
w_cls = min(pop(T) for T in range(3, 8**4, 4) if fr(T, 'B32P') >= 4 and T % 8 != 7)
chk(f'C4 B32P halo-stripped (drop T = 7 mod 512): cheapest depth-4 survivor weighs {w_halo} < tau^B32(4) = 6, floor not restored; stripping the whole class T = 7 mod 8 gives {w_cls} (= 6 only by deleting half of all starts)',
    w_halo == 5 and w_cls == 6)
chk('C4 B52: the pinning window has width < 1 there too, so pinning alone does not separate B52 from B32 (stated, not used as a proof); arcs verified above', okB)
for f in ('build564.md', 'raw/A.txt', 'raw/B.txt'):
    p = os.path.join(B, f)
    if os.path.exists(p):
        s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {f}: 0 hits', 'CLEAN' in s.stdout.upper())
pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc or __pycache__ inside realblock564/', not pyc)
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    dj = json.load(open(sys.argv[1]))
    chk(f'archive snapshot 1..562: {dj["files"]} files, {dj["changed"]} changed, {dj["missing"]} missing, {dj["pyc_new"]} new .pyc', dj['changed'] == 0 and dj['missing'] == 0 and dj['pyc_new'] == 0)
L_.append(f'TOTAL: {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
