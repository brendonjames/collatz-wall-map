# Build 601 verifier (fresh code; shares nothing with p601.py / kstep601.* / twocopy601.c except the raw files it reads).
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B twocopy601/scripts/verify601.py  -> raw/verify.txt
import os, sys, json, gzip, subprocess, random, math
from fractions import Fraction as F
sys.dont_write_bytecode = True; sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
BN = '601'; L_ = []; NP = [0, 0]
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
def chk(msg, ok):
    NP[0 if ok else 1] += 1; L_.append(('PASS ' if ok else 'FAIL ') + msg); print(L_[-1], flush=True)
popc = lambda n: bin(n).count('1'); x = F(16, 49)
def step(P, Bc, s9, e):           # one borrow-wave step on the true integer carry (s9 = 9^s)
    if P: Q = (3 * e - Bc) % 8; return Q, (9 * Bc - 3 * e + s9 * Q) // 8
    Q = (-Bc - e) % 8; return Q, (9 * Bc + e + s9 * Q) // 8
# ---- V1: k-step multipliers.  Fresh evaluation: a polynomial in x built by dynamic programming over the k steps.
KS = {}
for ln in open(os.path.join(RAW, 'kstep_c.txt')):
    p = ln.split(); m, k = int(p[1]), int(p[3])
    KS[(m, k)] = dict(M=F(int(p[7]), 49 ** (3 * k)), MB=int(p[9][2:]), Mc=int(p[10][2:]), m=F(int(p[12]), 49 ** (3 * k)), mB=int(p[14][2:]), mc=int(p[15][2:]))
def mult(P, B0, c0, k):
    mod = 8 ** k; layer = {(B0, c0): F(1)}
    for _ in range(k):
        nxt = {}
        for (b, c), wt in layer.items():
            for e in (0, 1):
                Q = (3 * e - b) % 8 if P else (-b - e) % 8
                nb = (9 * b - 3 * e + c * Q) if P else (9 * b + e + c * Q)
                assert nb % 8 == 0
                key = ((nb // 8) % mod, c * 9 % mod); nxt[key] = nxt.get(key, 0) + wt * x ** popc(Q)
        layer = nxt
    return sum(layer.values())
for P in (0, 1):
    for k in (1, 2, 3):
        mod = 8 ** k; pw = []; v = 1
        while True:
            pw.append(v); v = v * 9 % mod
            if v == 1: break
        vals = [mult(P, b, c, k) for b in range(mod) for c in pw]
        chk(f'machine {"B32P" if P else "B32"} k = {k}: fresh DP over all {len(vals)} states gives exactly the C max and min', max(vals) == KS[(P, k)]['M'] and min(vals) == KS[(P, k)]['m'])
    for k in (4, 5):
        d = KS[(P, k)]; ok = mult(P, d['MB'], d['Mc'], k) == d['M'] and mult(P, d['mB'], d['mc'], k) == d['m']
        rnd = random.Random(601 + k + 10 * P); mod = 8 ** k; ok2 = True
        for _ in range(300):
            b = rnd.randrange(mod); c = pow(9, rnd.randrange(2 ** (3 * k - 3)), mod); vv = mult(P, b, c, k); ok2 &= d['m'] <= vv <= d['M']
        chk(f'machine {"B32P" if P else "B32"} k = {k}: the C argmax / argmin states evaluate exactly to M_k / m_k, and 300 random states lie between them', ok and ok2)
# the k-step bound composes: check on true integer carries that block products dominate real multi-step weights (random walks)
rnd = random.Random(6011); okc = True
for P in (0, 1):
    for _ in range(200):
        s = rnd.randrange(3, 30); Bc = rnd.randrange(9 ** (s - 1)); n = 10
        tot = F(0); stack = [(Bc, s, 0, 0)]
        while stack:
            b, ss, dep, S = stack.pop()
            if dep == n: tot += x ** S; continue
            for e in (0, 1):
                Q, nb = step(P, b, 9 ** ss, e); stack.append((nb, ss + 1, dep + 1, S + popc(Q)))
        up = KS[(P, 5)]['M'] ** 2; lo = KS[(P, 5)]['m'] ** 2
        okc &= lo <= tot <= up
chk('10-step weights of 400 true integer carries lie between m_5^2 and M_5^2 (block composition)', okc)
# ---- V2: tables, tail theorem, two-copy identity
def load(M):
    T = {}
    for ln in gzip.open(os.path.join(ROOT, 'borrowweld595', 'raw', f'corner_{M}_D37.txt.gz'), 'rt'):
        p = ln.split()
        if p[0] != 'C': continue
        d, s0, q, S, c = map(int, p[1:])
        T.setdefault(d, {}).setdefault(s0, [F(0)] * 8)[q] += c * x ** S
    return T
TT = {M: load(M) for M in ('B32', 'B32P')}
def cf(s0, P): return (1 if s0 == 1 else 3 * s0 - 3) if P else (2 if s0 == 1 else 3 * s0 - 2)
for P, M, th, k in ((0, 'B32', F(31, 50), 1), (0, 'B32', F(14, 25), 5), (1, 'B32P', F(31, 50), 1), (1, 'B32P', F(21, 50), 5)):
    T = TT[M]; ok = True; Mk, mk = KS[(P, k)]['M'], KS[(P, k)]['m']; M1, m1 = KS[(P, 1)]['M'], KS[(P, 1)]['m']
    for d in range(10, 38):
        Z = sum(sum(v) for v in T[d].values()); cut = math.floor(th * d)
        share = sum(sum(v) for s0, v in T[d].items() if s0 > cut) / Z
        lo = x ** cf(1, P) * mk ** ((d - 2) // k) * m1 ** ((d - 2) % k)
        bnd = sum(x ** cf(s0, P) * Mk ** ((d - 1 - s0) // k) * M1 ** ((d - 1 - s0) % k) for s0 in range(cut + 1, d)) / lo
        ok &= share <= bnd
        # also each stratum's own bound
        ok &= all(sum(v) <= x ** cf(s0, P) * Mk ** ((d - 1 - s0) // k) * M1 ** ((d - 1 - s0) % k) for s0, v in T[d].items())
        ok &= Z >= lo
    chk(f'{M} theta = {th}, k = {k}: every stratum weight <= x^c(s0) * block bound, Z_d >= lower bound, tail share <= bound, d = 10..37', ok)
# asymptotic crossover numbers recomputed from the exact M_k, m_k
for P, M, k, want in ((0, 'B32', 1, 0.61492), (0, 'B32', 5, 0.54384), (1, 'B32P', 1, 0.47604), (1, 'B32P', 5, 0.40410)):
    lM = math.log(KS[(P, k)]['M']) / k; lm = math.log(KS[(P, k)]['m']) / k
    th = (lM - lm) / (3 * math.log(49 / 16) + lM)
    chk(f'{M} k = {k}: crossover (ln M - ln m)/(3 ln(1/x) + ln M) = {th:.5f} matches the report ({want})', abs(th - want) < 1e-5)
# k = 1 closed form equals 2 ln(1/x) / (3 ln(1/x) + ln(1 + x)) on B32
chk('B32 k = 1: M_1 = 1 + x and m_1 = x^2 (1 + x) exactly', KS[(0, 1)]['M'] == 1 + x and KS[(0, 1)]['m'] == x ** 2 * (1 + x))
Bj = json.load(open(os.path.join(RAW, 'B.json'))); okid = True; okst = True
for M in ('B32', 'B32P'):
    T = TT[M]
    for d in range(4, 38):
        Z = sum(sum(v) for v in T[d].values()); full = [sum(T[d][s][q] for s in T[d]) / Z for q in range(8)]
        Ed = 8 * sum(p * p for p in full) - 1
        # fresh: E_d = 8 * sum_(s,t) sh_s sh_t <P_s, P_t> - 1 over the full double sum
        tot = F(0); sp = {s: [a / Z for a in v] for s, v in T[d].items()}
        for s in sp:
            for t in sp:
                tot += 8 * sum((sp[s][q] - sum(sp[s]) / 8) * (sp[t][q] - sum(sp[t]) / 8) for q in range(8))
        okid &= tot == Ed and F(Bj[M][str(d)]['E']) == Ed
        okst &= F(Bj[M][str(d)]['self']) + F(Bj[M][str(d)]['cross']) == Ed
chk('two-copy identity: the full double sum over stratum pairs equals E_d exactly at every d = 4..37, both machines', okid)
chk('B.json self + cross equals the recomputed E_d at every d, both machines', okst)
# ---- V3: the C two-copy audit
def readtc(M):
    R = {}
    for ln in open(os.path.join(RAW, f'twocopy_{M}_D34.txt')):
        p = ln.split()
        if p[0] == 'END': R['end'] = ln.strip(); continue
        d = int(p[1]); R[d] = dict(X=float(p[3]), agree=float(p[5]), cross=[float(v) for v in p[6:]])
    return R
TC = {M: readtc(M) for M in ('B32', 'B32P')}
for M in ('B32', 'B32P'):
    R = TC[M]; ok = 'end' in R; mx = 0; mg = 0
    for d in range(4, 35):
        ex = float(F(Bj[M][str(d)]['X12'])); s = R[d]['agree'] + sum(R[d]['cross']); gross = abs(R[d]['agree']) + sum(abs(c) for c in R[d]['cross'])
        mx = max(mx, abs(R[d]['X'] - ex) / max(1e-300, abs(ex))); mg = max(mg, abs(s - R[d]['X']) / gross)
    chk(f'{M}: the C total matches the exact table X(1,2 | d) at every d = 4..34 (max rel. error {mx:.1e} < 1e-12), and the printed 7-digit split sums back to it within {mg:.1e} of the gross (< 1e-6)', ok and mx < 1e-12 and mg < 1e-6)
# brute-force pair enumeration (exact) for d <= 11: split by first disagreement step
def leaves(P, d, prefix):
    out = []
    def rec(s, Bc, S, bits):
        if s == d: out.append((tuple(bits), (-Bc) % 8, S)); return
        for e in (0, 1):
            if s <= len(prefix) and e != prefix[s - 1]: continue
            Q, nb = step(P, Bc, 9 ** s, e); rec(s + 1, nb, S + popc(Q), bits + [e])
    rec(1, 0, 0, []); return out
okb = True
for P, M in ((0, 'B32'), (1, 'B32P')):
    for d in (6, 8, 10, 11):
        A = leaves(P, d, [1]); Bv = leaves(P, d, [0, 1])
        ZA = sum(x ** S for _, _, S in A); ZB = sum(x ** S for _, _, S in Bv)
        split = {}
        for ba, qa, Sa in A:
            for bb, qb, Sb in Bv:
                st = next((i + 1 for i in range(2, d - 1) if ba[i] != bb[i]), 0)
                split[st] = split.get(st, 0) + x ** (Sa + Sb) * (8 * (qa == qb) - 1)
        R = TC[M][d]
        rel = lambda a, b: abs(a - b) <= 1e-6 * max(abs(a), 1e-300)
        okb &= rel(float(split.get(0, 0) / (ZA * ZB)), R['agree'])
        okb &= all(rel(float(split.get(s, 0) / (ZA * ZB)), R['cross'][s - 3]) for s in range(3, d))
chk('exact brute-force pair enumeration (d = 6, 8, 10, 11, both machines) reproduces every printed piece of the C split to its 7 printed digits', okb)
# ---- V4: planted faults
f1 = dict(KS[(0, 3)]); f1['M'] = f1['M'] * F(99, 100)
vals = [mult(0, b, c, 3) for b in range(512) for c in [pow(9, j, 512) for j in range(64)]]
chk('fault 1: a 1% lowered M_3 is caught by the fresh all-state DP', max(vals) != f1['M'])
TT2 = {d: {s: list(v) for s, v in TT['B32'][d].items()} for d in TT['B32']}; TT2[20][1][3] += x ** 5
Z = sum(sum(v) for v in TT2[20].values()); full = [sum(TT2[20][s][q] for s in TT2[20]) / Z for q in range(8)]
chk('fault 2: one extra corner in the d = 20 table breaks the stored E_d', 8 * sum(p * p for p in full) - 1 != F(Bj['B32']['20']['E']))
bad = list(TC['B32'][10]['cross']); bad[0], bad[1] = bad[1], bad[0]
A = leaves(0, 10, [1]); Bv = leaves(0, 10, [0, 1]); ZA = sum(x ** S for _, _, S in A); ZB = sum(x ** S for _, _, S in Bv)
c3 = sum(x ** (Sa + Sb) * (8 * (qa == qb) - 1) for ba, qa, Sa in A for bb, qb, Sb in Bv if ba[2] != bb[2]) / (ZA * ZB)
chk('fault 3: swapping two entries of the C first-disagreement split is caught by brute force', abs(float(c3) - bad[0]) > 1e-9)
# ---- controls and hygiene
def _st(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
_hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes (its controls include the 4/2 relay and 5x+1)', _hr.returncode == 0 and 'SELFTEST PASSED' in _hr.stdout)
_c = 13; _orb = [_c]
for _ in range(10): _c = _c // 2 if _c % 2 == 0 else 5*_c + 1; _orb.append(_c)
chk('C4 5x+1: 13 lies on a genuine positive cycle', 13 in _orb[1:])
chk('C2 TWIN98: 3 is a positive fixed point of the twin relay', _st('TWIN98', 3) == 3)
chk('C3 ghosts: -5, -9 fixed by B32; C4 B32P: 7 is a positive fixed point', _st('B32', -5) == -5 and _st('B32', -9) == -9 and _st('B32P', 7) == 7)
chk('C4 B32P: the cross term cannot rescue B32P: E_d > 3 at every d = 16..37 (s0 = 1 holds the mass)', all(F(Bj['B32P'][str(d)]['E']) > 3 for d in range(16, 38)))
for _f in ['build601.md', 'raw/A.txt', 'raw/B.txt']:
    _p = os.path.join(B, _f)
    _s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), _p], capture_output=True, text=True, env=env, cwd=ROOT)
    chk(f'namescan411 {_f}: 0 hits', 'NAME SCAN CLEAN' in _s.stdout)
_pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc / __pycache__ inside this build folder', not _pyc)
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
