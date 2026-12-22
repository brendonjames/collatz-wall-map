# Build 562 verifier: the lock sentences really are in the referee files; the weight identity, cube condition and prefix lemma; a fresh
# prefix tree against brute force and the certified tau table; the carry transducer identities (fresh code); the envelope witnesses; the
# rung-1 F_1 mass three ways (transducer, Build 557 histograms, Build 554 tree histograms); controls; harness; name scan; hygiene.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B carrytransducer562/scripts/verify562.py
import os, sys, json, gzip, subprocess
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
A = json.load(open(os.path.join(RAW, 'A.json'))); Bj = json.load(open(os.path.join(RAW, 'B.json')))
L_.append('Build 562 verifier (exact integers / Fractions).')
# 1. referee sentences
ar = open(os.path.join(ROOT, 'milestone551', 'scripts', 'key71_arena.py')).read(); spec = open(os.path.join(ROOT, 'key7arena521', 'KEY7_SPEC.md')).read()
chk('the recorded Lock 5a / 5b sentences are verbatim in milestone551/scripts/key71_arena.py and key7arena521/KEY7_SPEC.md', A['A0']['row'] in ar and A['A0']['l5a'] in spec and A['A0']['l5b'] in spec)
# 2. weight identity, cube condition
chk('S_2(4W - 5) = 2 + S_2(W - 2) for every W = 2..100,000', all(pop(4*W - 5) == 2 + pop(W - 2) for W in range(2, 100001)))
ok = True
for K in range(1, 6):
    n = 3*K - 1
    for u in range(3, 2**n, 4): ok &= (fr(u) >= K) == (fr(u + 5 * 2**n) >= K)
chk('cube condition: freerun >= K is decided by T mod 2^(3K-1) (K = 1..5, every class, lifted by 5 * 2^(3K-1))', ok)
# 3. prefix lemma, fresh audit below 2^20
viol = 0
for T in range(3, 1 << 20, 4):
    FT = fr(T); P = 3
    for b in range(2, T.bit_length()):
        if T >> b & 1:
            Fp = fr(P)
            if Fp < FT and (b - 2) > 3*Fp - 1: viol += 1
            P += 1 << b
chk('prefix lemma: every T = 3 mod 4 below 2^20, every prefix with smaller free run obeys a_(j+1) <= 3 freerun(T^(j)) - 1', viol == 0)
# 4. fresh tree by depth-first search to weight 20, against brute force and the certified table
inc = {int(a): int(b) for a, b in (ln.split() for ln in open(os.path.join(ROOT, 'freecap8_478', 'raw', 'incumbents_frontslice370.txt')) if ln.strip())}
Rv = 18; Mr = [0]*(Rv + 1); cnt = [0]*(Rv + 1); stack = [(3, -1, 0)]
while stack:
    T, a, r = stack.pop(); Ft = fr(T); cnt[r] += 1; Mr[r] = max(Mr[r], Ft)
    if r < Rv:
        for b in range(a + 1, 3*Ft): stack.append((T + (1 << (b + 2)), b, r + 1))
tab = A['A2']['table']
chk(f'fresh depth-first prefix tree to level {Rv}: node counts and M(r) equal the stored table at every level', all(cnt[r] == tab[r]['nodes'] and Mr[r] == tab[r]['M'] for r in range(Rv + 1)))
Dm = [max(Mr[:r + 1]) for r in range(Rv + 1)]
tau_t = {d: 2 + min(r for r in range(Rv + 1) if Dm[r] >= d) for d in range(1, Dm[Rv] + 1)}
chk(f'tau_d* read off the fresh tree equals the 478/516 certified table for d = 1..{Dm[Rv]}', all(tau_t[d] == inc[d] for d in tau_t))
bf = {}
for d in range(1, 8):
    bf[d] = min(pop(T) for T in range(3, 8**d, 4) if fr(T) >= d)
chk(f'brute force over every T < 8^d, d = 1..7: tau = {[bf[d] for d in range(1, 8)]} equals the tree', all(bf[d] == tau_t[d] for d in range(1, 8)))
bw = {}
for T in range(3, 1 << 22, 4):
    w = pop(T)
    if w <= 8: bw[w] = max(bw.get(w, 0), fr(T))
chk(f'no T < 2^22 of weight 2 + r (r <= 6) free-runs past D_max(r): max seen {[bw[w] for w in range(2, 9)]} vs D_max {Dm[:7]}', all(bw[2 + r] <= Dm[r] for r in range(7)))
chk(f'stored all-d floor: tau_d* >= {A["A2"]["R"] + 3} for every d > {A["A2"]["Dmax"]} (D_max at the stored depth R = {A["A2"]["R"]})', A['A2']['agree'] is True and A['A2']['table'][-1]['Dmax'] == A['A2']['Dmax'])
# 5. carry transducer, fresh
def tx(mask, d, P=False):
    B = 0; Qs = []; Bs = [0]
    for s in range(1, d):
        e = mask >> (s - 1) & 1
        Q = ((3*e - B) if P else (-B - e)) % 8
        B = (9*B + (-3*e if P else e) + 9**s * Q) // 8; Qs.append(Q); Bs.append(B)
    return Qs, Bs
ok = True; okw = True
for d in range(2, 13):
    M = 8**(d - 1)
    for mask in range(2**(d - 1)):
        Qs, Bs = tx(mask, d); w = sum(Q * 8**s for s, Q in enumerate(Qs))
        cube = 0
        for t in range(d - 1):
            if mask >> t & 1: cube = (cube - 8**t * pow(9, -(t + 1), M)) % M
        ok &= w == cube and all(0 <= Bs[s - 1] < 9**(s - 1) for s in range(1, d + 1))
        if mask:
            s0 = (mask & -mask).bit_length(); okw &= pop(w - 2) == (2 if s0 == 1 else 3*s0 - 2) + sum(pop(Q) for Q in Qs[s0:])
chk('carry transducer: corner = sum eps_t g_t mod 8^(d-1) and 0 <= B_s < 9^(s-1), every mask d = 2..12', ok)
chk('zero-borrow weight law S_2(w - 2) = c(s0) + sum_(s > s0) pop(Q_s), c(1) = 2, c(s0) = 3 s0 - 2 (s0 >= 2), every nonzero mask d = 2..12', okw)
okg = True
for d in range(2, 12):
    hits = [m for m in range(2**(d - 1)) if sum(Q * 8**s for s, Q in enumerate(tx(m, d, P=True)[0])) == 3]
    okg &= hits == [2**(d - 1) - 1] and (-tx(hits[0], d, P=True)[1][-1]) % 8 == 5
chk('B32P transducer: the ghost corner w = 3 is the all-ones word at every d = 2..11, with top digit 5 and weight S_2(1) = 1', okg)
# 6. envelope witnesses, recomputed with direct arithmetic on representatives
okE = True
for k, v in Bj['B2'].items():
    k = int(k); ph = v['witness']['phase']; b = v['witness']['carry']; mod = 8**(k + 1); qs = []
    for m in range(2**k):
        Bc = b; P = ph
        for j in range(k):
            e = m >> j & 1; Q = (-Bc - e) % 8; num = 9*Bc + e + P*Q
            Bc = num // 8; P = P * 9
        qs.append((-Bc) % 8)
    okE &= all(q == 1 for q in qs) and v['worst'] == 1.0
chk('worst-case envelope witnesses k = 1, 2, 3: from the stored (phase, carry) representatives every leaf of the k-step window lands on q = 1 (envelope exactly 1)', okE)
# 7. rung-1 F_1 mass three ways at x = 16/49
x = F(16, 49); psi = {0: 1/(1 + x), 1: F(1), 2: x/(1 + x)}
okp = True
for d in (10, 14):
    num = F(0); den = x**(3*d - 4)
    for mask in range(1, 2**(d - 1)):
        Qs, Bs = tx(mask, d); w = sum(Q * 8**s for s, Q in enumerate(Qs)); wt = x**pop(w - 2)
        num += wt * psi.get((-Bs[-1]) % 8, 0); den += wt
    t = num / den
    h = [tuple(map(int, ln.split())) for ln in gzip.open(os.path.join(ROOT, 'octalwedge554', 'raw', 'hist_mod32_B32.txt.gz'), 'rt')]
    rows = [(u, S, c) for dd, u, S, c in h if dd == d]
    tree = sum(c * x**S for u, S, c in rows if u % 4 == 3) / sum(c * x**S for u, S, c in rows)
    okp &= t == tree and abs(float(t) - Bj['B3']['pi'][str(d)]) < 1e-12
chk('pi^(16/49)_d(F_1) at d = 10, 14: carry transducer = Build 554 walked-tree histogram (exact) = stored value from the Build 557 histograms', okp)
# 8. controls
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes (its controls include the 4/2 relay and 5x+1)', hr.returncode == 0 and 'SELFTEST PASSED' in hr.stdout)
chk('C2 TWIN98 rejected: positive fixed point 3 (weight 2) makes the tree infinite at level 0 and tau^TWIN98 = 2 for ever', step('TWIN98', 3) == 3)
chk('C3 ghosts: -5 and -9 are B32 fixed points (negative, outside the prefix tree), 7 is the B32P fixed point', step('B32', -5) == -5 and step('B32', -9) == -9 and step('B32P', 7) == 7)
chk('C4 B32P full rejected: level-1 node 7 has infinite free run (cap 5000), so tau^B32P = 3 for ever; brute force tau^B32P(d = 2..4) = 3',
    fr(7, 'B32P') == 5000 and all(min(pop(T) for T in range(3, 8**d, 4) if fr(T, 'B32P') >= d) == 3 for d in (2, 3, 4)))
st = [T for T in range(3, 8**4, 4) if fr(T, 'B32P') >= 4 and T % 512 != 7]
chk(f'C4 B32P ghost-/halo-stripped (drop T = 7 mod 512): cheapest depth-4 survivors still have weight {min(pop(T) for T in st)} < tau^B32(4) = {inc[4]}; stripping the ghost and its 3-digit halo class does not restore the B32 floor, because other starts still ride close to the ghost',
    min(pop(T) for T in st) < inc[4])
chk(f'C4 B52: the equivalence is relay-universal (only "step reads y mod 8"); stored B52 max free run below 4096 = {A["A4"]["b52"]} is finite, nothing is claimed for it', A['A4']['b52'] < 50)
for f in ('build562.md', 'raw/A.txt', 'raw/B.txt'):
    p = os.path.join(B, f)
    if os.path.exists(p):
        s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {f}: 0 hits', 'CLEAN' in s.stdout.upper())
pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc or __pycache__ inside carrytransducer562/', not pyc)
L_.append(f'TOTAL: {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
