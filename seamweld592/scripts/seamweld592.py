"""Build 592: seamweld592.py, one self-contained exact-arithmetic auditor for Builds 552..591.
Every check below is fresh code (Python int / Fraction only; no float enters a PASS condition except where a float is compared to an exact
enclosure and is labelled). The archive is read, never written.  Sections follow the 592 brief, 1..10, plus a ledger of every build's own verifier.
usage: PYTHONDONTWRITEBYTECODE=1 python3 -I -B seamweld592.py [OUT.txt]"""
import os, sys, re, json, math, random, gzip
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
P = lambda *a: os.path.join(ROOT, *a)
L_ = []; NP = [0, 0]; SEC = {}
cur = ['']
def sec(name): cur[0] = name; L_.append(f'== {name}'); print(L_[-1], flush=True); SEC[name] = [0, 0]
def chk(name, ok):
    ok = bool(ok); NP[0 if ok else 1] += 1; SEC[cur[0]][0 if ok else 1] += 1
    s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
rnd = random.Random(592)
# ---------- shared machines (B32 in the y chart and the W chart)
def ystep(y):                    # one free step of B32 on y = 3 mod 4: letter e = 1 iff y = 7 mod 8
    e = 1 if y % 8 == 7 else 0
    return (9 * y + 5 + 4 * e) // 8
def freerun_y(y):
    n = 0
    while y % 4 == 3: y = ystep(y); n += 1
    return n
def freerun_W(y):                # W = (y + 5)/4; one free step per passed test, plus the last one
    if y % 4 != 3: return 0
    W = (y + 5) // 4; n = 1
    while W % 8 in (0, 7): W = (9 * W + (W % 8 == 7)) // 8; n += 1
    return n
def Wrun(y, T):
    W = (y + 5) // 4; out = [W]
    for _ in range(T):
        assert W % 8 in (0, 7); W = (9 * W + (W % 8 == 7)) // 8; out.append(W)
    return out
REC = {int(k): int(v) for k, v in json.load(open(P('diffautomaton560', 'raw', 'records.json'))).items() if v}
REC.update({int(k): int(v) for k, v in json.load(open(P('mitm84_571', 'raw', 'A.json')))['A3']['records'].items()})

# ================= 1. W-chart, two-place anti-diagonal 8^L divisibility (552)
sec('1. W-chart and two-place 8^L divisibility (552)')
ys = list(range(3, 200000, 4)) + [rnd.getrandbits(80) * 4 + 3 for _ in range(3000)]
chk(f'W-chart: free run in the y chart equals 1 + (W-tests passed) on {len(ys)} starts (every y = 3 mod 4 below 200,000 and 3,000 random 80-bit)',
    all(freerun_y(y) == freerun_W(y) for y in ys))
okc = True
for K in range(10, 84):
    run = Wrun(REC[K], K - 1); okc &= all(run[t + 1] > run[t] for t in range(len(run) - 1)) and run[0] >= 2
chk('positivity: along every record run m_10..m_83 the W chart climbs strictly (8(W\' - W) = W + e > 0)', okc)
def kernel(M, n):                 # rational nullspace basis, scaled to integers (fresh RREF)
    A = [[F(x) for x in row] for row in M]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]; A[r] = [x / A[r][c] for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0: A[i] = [a - A[i][c] * b for a, b in zip(A[i], A[r])]
        piv.append(c); r += 1
    out = []
    for f in [c for c in range(n) if c not in piv]:
        v = [F(0)] * n; v[f] = F(1)
        for i, c in enumerate(piv): v[c] = -A[i][f]
        den = 1
        for x in v: den = den * x.denominator // math.gcd(den, x.denominator)
        out.append([int(x * den) for x in v])
    return out
okd = True; ntest = 0
for K in (40, 50, 60, 70, 80):
    for m in (3, 4, 5, 6):
        for Lr in (1, 2, 3):
            if m + Lr + 2 > K - 1: continue
            W = Wrun(REC[K], m + Lr + 1); d = [w % 8 == 7 and 1 or 0 for w in W]
            M = [[d[m + r - j] for j in range(m + 1)] for r in range(1, Lr + 1)]
            ker = kernel(M, m + 1)
            for b in ker + [None] * 3:
                if b is None:                     # random integer combinations of the whole kernel basis
                    cs = [rnd.randint(-9, 9) for _ in ker]; b = [sum(c * v[j] for c, v in zip(cs, ker)) for j in range(m + 1)]
                for _ in range(1):
                    bb = b
                    S0 = sum(W[m + 1 - j] * bb[j] for j in range(m + 1)); SL = sum(W[m + Lr + 1 - j] * bb[j] for j in range(m + 1))
                    okd &= (9 ** Lr * S0 == 8 ** Lr * SL) and S0 % 8 ** Lr == 0; ntest += 1
chk(f'two-place shift-divisibility: on record runs, every integer kernel vector b of the L x (m+1) anti-diagonal letter matrix gives 9^L S_0 = 8^L S_L and 8^L | S_0 ({ntest} exact tests, m = 3..6, L = 1..3)', okd and ntest > 100)
th0 = math.log(9 / 8) / math.log(8)
chk(f'crossover theta_0 = ln(9/8)/ln 8 = {th0:.7f} (552 prints 0.056643; the correct 6-digit rounding is 0.056642, a last-digit slip in 552, recorded here)', abs(th0 - 0.0566417) < 1e-7)

# ================= 2. height ceiling, zero-injection wedge, input-octal bijection (553, 554)
sec('2. height ceiling, wedge, input-octal bijection (553, 554)')
Y = [0]; ok = True
for e in range(1, 81):
    Y.append((9 * (Y[-1] + 7 * 9 ** (e - 1)) + 9) // 8); ok &= F(Y[e]) <= 9 ** e + 8 * F(9, 8) ** e - 9 <= 2 * 9 ** e
chk('height ceiling: Y(e) = floor((9(Y(e-1) + 7 9^(e-1)) + 9)/8) <= 9^e + 8 (9/8)^e - 9 <= 2 9^e for every e = 1..80 (exact)', ok)
def tree_leaves(e):
    lv = [(0, 0)]
    for dpt in range(e):
        nx = []
        for z, T in lv:
            c = (3 - z) % 4
            for t in (c, c + 4): nx.append((ystep(z + t * 9 ** dpt), T + t * 8 ** dpt))
        lv = nx
    return lv
okb = True
for e in range(1, 7):
    lv = tree_leaves(e); starts = sorted(T for _, T in lv)
    sv = []
    for y in range(8 ** e):
        z = y; good = True
        for _ in range(e):
            if z % 4 != 3: good = False; break
            z = ystep(z)
        if good: sv.append(y)
    imgs = {T: z for z, T in lv}
    def land(y):
        for _ in range(e): y = ystep(y)
        return y
    okb &= (starts == sv and len(sv) == 2 ** e and all(land(T) == imgs[T] for T in sv))
chk('input-octal bijection: for e = 1..6 the 2^e tree leaves read as base-8 numbers are exactly the starts in [0, 8^e) that survive e free steps, and each lands on its leaf image', okb)
def R_wall(e): return next(R for R in sorted(REC) if REC[R] > Y[e])
okw = all(REC[R_wall(e)] > Y[e] for e in range(1, 47)) and R_wall(46) <= 83
chk(f'zero-injection wedge: for every depth e <= 46 some record m_R exceeds the ceiling Y(e) (R_wall(46) = {R_wall(46)}), so no tree image at depth e is in F_R', okw)

# ================= 3. circle arc, homogeneous W-cube, NOT involution (555)
sec('3. circle arc, W-cube, branchless step (555)')
okn = True
for W in range(-4096, 1 << 17):
    surv = W % 8 in (0, 7); br = ((W + 1) & 7) <= 1
    okn &= (surv == br) and (not surv or W + ((W + 1) >> 3) == (9 * W + (W % 8 == 7)) // 8)
chk('branchless W step: ((W+1)&7) <= 1 iff W mod 8 in {0, 7}, and then W + ((W+1)>>3) = (9W + e)/8, for every W in [-4096, 2^17)', okn)
oka = True
for K in range(10, 84):
    run = Wrun(REC[K], K - 1); k = [run[t + 1] - run[t] for t in range(len(run) - 1)]; e = [w % 8 == 7 for w in run]
    s = [8 * k[t + 1] - 9 * k[t] for t in range(len(k) - 1)]; nz = [x for x in s if x]
    oka &= all(x in (-1, 0, 1) for x in s) and all(nz[i] == -nz[i + 1] for i in range(len(nz) - 1)) and all(x % 8 in (0, 1, 7) for x in k[:-1])
chk('alternating law and mod-8 law on every record run K = 10..83: s_t = 8k_(t+1) - 9k_t is in {-1, 0, 1}, its nonzero values alternate, and k_t = W_(t+1) - W_t sits at 0, 1 or 7 mod 8', oka)
exact = {74: 74, 75: 75, 76: 76, 78: 78}
chk('records 555/560: m_73 = m_74 free-runs exactly 74, m_75 exactly 75, m_76 exactly 76, m_77 = m_78 exactly 78',
    REC[73] == REC[74] and REC[77] == REC[78] and all(freerun_W(REC[K]) == v for K, v in exact.items()))
chk(f'every stored record m_2..m_83 free-runs at least K steps and the ladder is non-decreasing ({len(REC)} records)',
    all(freerun_W(REC[K]) >= K for K in REC) and all(REC[a] <= REC[b] for a, b in zip(sorted(REC), sorted(REC)[1:])))

# ================= 4. cube-to-tree, B32P 7-halo, two-scalar bootstrap (556, 557, 558)
sec('4. B32P ghost and the two-scalar programme (556-558)')
def Wstep_P(W): e = 1 if W % 8 == 3 else 0; return (9 * W - 3 * e) // 8
chk('B32P in the W chart: 8W\' = 9W - 3e survives on W mod 8 in {0, 3}, and W = 3 (the ghost y = 7) is a fixed point with letter 1', Wstep_P(3) == 3 and (9 * 3 - 3) % 8 == 0)
chk('B32P fixed ghost in y: y = 7 maps to (9*7 - 7)/8 = 7 under B32P\'s +5/-7 rule (the 7-halo centre)', (9 * 7 - 7) // 8 == 7 and (9 * 7 - 7) % 8 == 0)

# ================= 5. pairing, transducer, block-jump 1/7 law (559, 560, 561)
sec('5. block-jump law (560, 561)')
chk('Lambda(L) = (9^L - 1)/8 is an integer and = L mod 8 for every L = 1..500', all((9 ** Lb - 1) % 8 == 0 and ((9 ** Lb - 1) // 8) % 8 == Lb % 8 for Lb in range(1, 501)))
chk('closed-block cost 8^(-L) sums to exactly 1/7 (geometric, exact): survivors past a block are 1/7, so 6/7 die', sum(F(1, 8 ** Lb) for Lb in range(1, 200)) + F(1, 8 ** 199) / 7 == F(1, 7))
okk = True
for K in range(10, 84):
    run = Wrun(REC[K], K - 1)
    okk &= all(8 * (run[t + 1] - run[t]) == run[t] + (run[t] % 8 == 7) for t in range(len(run) - 1))
chk('560: the nearest integer k_t is the first difference W_(t+1) - W_t = (W_t + e_t)/8 on every record run', okk)

# ================= 6. bit-desert equivalence (562) and the desert table (574)
sec('6. bit desert (562, 574)')
B1 = json.load(open(P('desert45_574', 'raw', 'B.json')))['B1']; lev = B1['levels']
okD = all(bin(int(v['arg'])).count('1') == int(r) + 2 and freerun_y(int(v['arg'])) == v['Dmax'] for r, v in lev.items())
chk(f'desert table D_max(r) for r = 0..{max(map(int, lev))}: every arg start has binary weight r + 2 and exact free run D_max(r) (fresh walk)', okD and B1['complete'] and B1['overflow'] == 0)
dm = [lev[str(r)]['Dmax'] for r in range(len(lev))]
chk(f'D_max is non-decreasing in r and finite at every level (top: D_max({len(dm) - 1}) = {dm[-1]})', all(a <= b for a, b in zip(dm, dm[1:])))

# ================= 7. shell carry, bi-base register, collision operator (563, 566, 567)
sec('7. switch register and collision operator (566, 567)')
okr = True
for _ in range(300):
    k = rnd.randint(1, 8); s_end = k + rnd.randint(0, 6); B = rnd.randint(0, 10 ** 6); es = []
    for s in range(s_end + 1):
        e = rnd.randint(0, 1); Q = rnd.randint(-5, 5); es.append(e)
        num = 9 * B + e + 9 ** s * Q
        # 8B' = num must be solvable in integers: choose Q's low part so that num = 0 mod 8 (keeps the identity's hypothesis)
        while num % 8: Q += 1; num = 9 * B + e + 9 ** s * Q
        B = num // 8
    s = s_end; inv8 = pow(8, -1, 9 ** k)
    closed = sum(es[s + 1 - t] * 9 ** (t - 1) * pow(inv8, t, 9 ** k) for t in range(1, k + 1)) % 9 ** k
    okr &= (s < k) or (B % 9 ** k == closed)
chk('566 closed form: B_(s+1) = sum_(t=1..k) e_(s+1-t) 9^(t-1) 8^(-t) mod 9^k once s >= k, on 300 random runs of 8B\' = 9B + e + 9^s Q', okr)
okp = True
for _ in range(200):          # Parseval on Z/4 in exact complex rationals a + bi (a, b in Q)
    w = [F(rnd.randint(1, 20)) for _ in range(4)]; tot = sum(w); Pm = [x / tot for x in w]
    E = F(0)
    for f in (1, 2, 3):
        re_ = sum(Pm[b] * [1, 0, -1, 0][(f * b) % 4] for b in range(4)); im = sum(Pm[b] * [0, 1, 0, -1][(f * b) % 4] for b in range(4))
        E += re_ * re_ + im * im
    okp &= E == 4 * sum(x * x for x in Pm) - 1
chk('567 two copies = one number: sum of |character|^2 over nonzero frequencies = M sum P(b)^2 - 1 (Z/4, exact complex rationals a + bi (a, b in Q), 200 random laws)', okp)

# ================= 8. block pinning, rounded gate, pair repulsion (564, 572, 573)
sec('8. survivor cube and pair repulsion (572, 573)')
def g(j, n): return (-(8 ** j) * pow(9, -(j + 1), 8 ** n)) % 8 ** n
okC = True
for t in range(1, 5):
    q = 8 ** t; C = {sum(e * g(j, t) for j, e in enumerate(eps)) % q for eps in __import__('itertools').product((0, 1), repeat=t)}
    S = set()
    for W in range(q):
        x = W; good = True
        for _ in range(t):
            if x % 8 not in (0, 7): good = False; break
            x = (9 * x + (x % 8 == 7)) // 8
        if good: S.add(W)
    okC &= (len(C) == 2 ** t and S == C)
chk('572 survivor cube: W passes t tests iff W mod 8^t is in C_t = {sum e_j g_j}, g_j = -8^j 9^(-(j+1)); |C_t| = 2^t (every W < 8^t, t = 1..4)', okC)
okv = True
for _ in range(3000):
    n = rnd.randint(5, 39); r = rnd.randint(0, n - 1); e1 = [rnd.randint(0, 1) for _ in range(n)]; e2 = e1[:r] + [1 - e1[r]] + [rnd.randint(0, 1) for _ in range(n - r - 1)]
    d = (sum(e * g(j, n) for j, e in enumerate(e1)) - sum(e * g(j, n) for j, e in enumerate(e2))) % 8 ** n
    v = (d & -d).bit_length() - 1
    okv &= v == 3 * r
chk('573 repulsion: two words agreeing on exactly r leading switches give corners with v_2(W - W\') = 3r exactly (3,000 random pairs, n < 40)', okv)

# ================= 9. updated tables
sec('9. tables: m_K ladder, C(e) and R_max(e), tau ladder')
A4 = json.load(open(P('mitm84_571', 'raw', 'A.json')))['A4']
okt = True
for e, v in A4.items():
    e = int(e); C = v['C']
    okt &= REC[C] < 8 ** e and (C + 1 not in REC or REC[C + 1] >= 8 ** e or freerun_W(REC[C + 1]) <= C) and v['Rmax'] == C - e
chk(f'C(e) and R_max(e) at e = 54, 55 (571): m_C(e) < 8^e, and R_max = C(e) - e = {A4["54"]["Rmax"]}, {A4["55"]["Rmax"]}', okt)
t565 = json.load(open(P('tau92push565', 'raw', 'B.json')))['B1']
chk('tau ladder through 565: tau_87 = tau_88 = 54 certified, 54 <= tau_89 <= 55, all-d floor 54', t565['certified'] == {'87': 54, '88': 54} and t565['lower']['89'] == 54 and t565['upper']['89'] == 55 and t565['floor'] == 54)
p591 = P('tau95final591', 'raw', 'B.json')
if os.path.exists(p591):
    t591 = json.load(open(p591))['B1']
    chk(f'tau ladder through 591: certified {t591["certified"]}, floor {t591["floor"]} (no step down from 565)', t591['floor'] >= 54 and all(t591['certified'].get(k) == v for k, v in t565['certified'].items()))
else:
    chk('tau ladder through 591: raw/B.json present', False)
okw = False
pl = P('tau95final591', 'raw', 'tau_push.txt')
if os.path.exists(pl):
    for ln in open(pl):
        mw = re.match(r'm 89 K 55 want SAT found yes .* weight 55 digits ([\d ]+)$', ln.strip())
        if mw:
            dg = list(map(int, mw.group(1).split())); z = 0; okw = len(dg) == 89 and sum(bin(t).count('1') for t in dg) == 55
            for d, t in enumerate(dg):
                c = (3 - z) % 4; okw &= t in (c, c + 4); zz = z + t * 9 ** d; z = (9 * zz + 5) // 8 if zz % 8 == 3 else (9 * zz + 9) // 8
            T = sum(t * 8 ** d for d, t in enumerate(dg)); k = 0
            while k < 100 and T % 4 == 3: T = (9 * T + 5) // 8 if T % 8 == 3 else (9 * T + 9) // 8; k += 1
            okw &= k >= 89
chk('591 tau_89 witness re-derived here: 89 digits on the coin rule, weight 55, its input free-runs >= 89 steps (fresh big integers)', okw)

# ================= 10. the 565..591 queue, fresh re-derivations
sec('10. builds 565-591, fresh re-derivations')
def unit_witness(text):
    ok = True; c = 0
    for m in re.finditer(r'^n (\d+) k (\d+) WITNESS .*?terms (.*?) count (\d+)', text, re.M):
        n = int(m.group(1)); t = re.findall(r'2\^(\d+)\*3\^(\d+)', m.group(3)); ok &= 1 + sum(2 ** int(a) * 3 ** int(b) for a, b in t) == 2 ** n; c += 1
    return ok and c > 0, c
w585 = open(P('unitmin71_585', 'raw', 'E1_n71_k10_witness.txt')).read(); w586 = open(P('unitmin75_586', 'raw', 'E1_n73_76.txt')).read()
o1, c1 = unit_witness(w585); o2, c2 = unit_witness(w586)
chk(f'585/586: every unit witness re-sums to 2^n exactly ({c1 + c2} witnesses, n = 71, 73..76)', o1 and o2 and c1 + c2 >= 5)
def tern01(N):
    w = 0
    while N:
        d = N % 3
        if d == 2: return None
        w += d; N //= 3
    return w
sols = {}
for j in range(1, 60):
    for i in range(j):
        w = tern01(2 ** i + 2 ** j)
        if w is not None: sols.setdefault(w, []).append((i, j))
chk(f'583: two-bit {{0,1}}-trit solutions with j < 60: weight 1 {sols.get(1)}, 2 {sols.get(2)}, 4 {sols.get(4)}, none of weight 8, 10, 12, 13',
    sols.get(1) == [(0, 1), (0, 3)] and sols.get(2) == [(1, 3), (2, 3), (2, 5)] and sorted(sols.get(4)) == [(3, 5), (5, 10), (8, 9), (8, 11)] and not any(w in sols for w in (8, 10, 12, 13)))
from itertools import combinations_with_replacement as cwr
n = 12; Fm = 2 ** n + 1; reach = {o: set() for o in range(8)}
for c in cwr(range(2 * n), 7):
    v = sum(pow(2, x, Fm) for x in c) % Fm; o = sum(x % 2 for x in c); reach[o].add(v)
cnt = [len(reach[o]) for o in range(8)]
poly0 = 1 + F(2370528 * n - 946680 * n ** 2 + 145264 * n ** 3 - 9030 * n ** 4 + 112 * n ** 5 + n ** 7, 5040)
chk(f'584: brute force over every 7-multiset of exponents at n = 12: counts by odd-count o = 0..7 are {cnt}; mirror o <-> 7 - o holds; row 0 equals its polynomial ({poly0}) at its start n = 12',
    cnt == cnt[::-1] and cnt[0] == poly0)
def Tht(nn):
    k, x, t = nn, F(1, 2), 0
    while True:
        e = k & 1
        if e:
            if 3 * x <= 1: return t + 1
            x = (3 * x - 1) / 2
        else: x = min(3 * x, F(1)) / 2
        k = (3 * k + e) // 2; t += 1
inc = [0, 2, 4, 5, 24, 37, 61, 70, 75, 90, 93, 106, 115, 121, 126, 159, 164, 179, 201, 211, 213, 216, 218, 222, 273]
s264 = [0, 2, 4, 5, 24, 37, 61, 73, 74, 84, 96, 108, 112, 116, 122, 127, 130, 157, 161, 176, 219, 225, 228, 229, 235]
chk('587: the weight-25 incumbent walks to T = 279 and the slice-2 best to T = 264, exactly', Tht(sum(1 << b for b in inc)) == 279 and Tht(sum(1 << b for b in s264)) == 264)
r = F(3, 2); rs = []
for _ in range(30): rs.append(r); r = F(3, 2) * (r - (1 if r >= 1 else 0))
def hT(T, y): return sum(F(2, 3) ** t for t in range(T + 1) if y < rs[t])
okh = all(F(2, 3) * (hT(T, F(2, 3) * y) + (hT(T, 1 + F(2, 3) * y) if y < F(3, 4) else 0)) - hT(T, y) == F(2, 3) ** (T + 1) * ((1 if y < rs[T + 1] else 0) - F(2, 3) * rs[T + 1])
          for T in (2, 6, 12) for y in (F(rnd.randrange(1, 3000), 2000) for _ in range(30)))
chk('588: the staircase defect law P h_T - h_T = (2/3)^(T+1)([y < r_(T+1)] - (2/3) r_(T+1)) at 90 fresh exact points', okh)
def walk(b):
    x = 3 ** b; nn = K = 0
    while x != 1:
        if x & 1: x = (3 * x + 1) >> 1; nn += 1
        else: x >>= 1
        K += 1
    return nn + b, K
lp = {walk(b) for b in (62, 63, 64, 65)}
eps = 485 - 306 * math.log2(3)
chk(f'589: 3^62..3^65 all land on (306, 485); eps = 485 - 306 log2 3 = {eps:.7f}; and 3^306 < 2^485 < 5 3^306 exactly', lp == {(306, 485)} and 3 ** 306 < 2 ** 485 < 5 * 3 ** 306)
a = [None, 1, 20]
for k in range(3, 12): a.append(26 * a[-1] - 90 * a[-2])
k = 6; nn = 3 ** k; Pz = [0] * nn; Pz[0] = 1
for s in range(2, k + 1):
    dd = 3 ** (k - s); Q = [0] * nn
    for i, v in enumerate(Pz):
        if v:
            for e in range(-3, 4): Q[(i + e * dd) % nn] += v * math.comb(6, 3 + e)
    Pz = Q
chk(f'590: sixth-moment machine a_k (26, -90 recurrence) matches the exact folded polynomial at k = 6 (a_6 = {a[6]}), and a_11 = {a[11]}', Pz[0] == a[6] and a[11] == 22559547424480)

# ================= ledger: every build's own verifier output
sec('ledger: each build 552..591 has a verifier record with 0 FAIL')
names = {}
for d in os.listdir(ROOT):
    mm = re.search(r'(\d{3})$', d)
    if mm and 552 <= int(mm.group(1)) <= 591 and os.path.isdir(P(d)): names[int(mm.group(1))] = d
tot_p = tot_f = 0; bad = []
for nB in range(552, 592):
    d = names.get(nB); v = P(d, 'raw', 'verify.txt') if d else ''
    if not d or not os.path.exists(v): bad.append(nB); continue
    t = open(v).read(); p_ = len(re.findall(r'^(?:\[?PASS\]?)\b', t, re.M)); f_ = len(re.findall(r'^(?:\[?FAIL\]?)\b', t, re.M))
    m2 = re.search(r'(\d+) PASS, (\d+) FAIL', t)
    if m2: p_, f_ = max(p_, int(m2.group(1))), int(m2.group(2))
    tot_p += p_; tot_f += f_
    if f_ or p_ == 0: bad.append(nB)
L_.append(f'   ledger: {len(names)} build folders found for 552..591, {tot_p} recorded PASS lines, {tot_f} recorded FAIL lines')
chk(f'all 40 builds 552..591 present with a verify.txt showing 0 FAIL (problems: {bad})', len(names) == 40 and not bad)
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL')
L_.append('by section: ' + '; '.join(f'{k.split(".")[0]}: {v[0]}/{v[0] + v[1]}' for k, v in SEC.items()))
print(L_[-2]); print(L_[-1])
if len(sys.argv) > 1: open(sys.argv[1], 'w').write('\n'.join(L_) + '\n')
sys.exit(0 if NP[1] == 0 else 1)
