# Build 515 (ported from the staged Build 513 draft): triple-place balance, the denominator-compression lemma, and the low-complexity word sweep.
# usage: python3 -I -B compress513.py   (writes ../raw/P0.txt, E1.txt, E2.txt, all.json)
import os, math, random, json
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
E = {'B32': (5, 9), 'B32P': (5, -7)}
def step(y, m='B32'):
    e3, e7 = E[m]; return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def word(y, m='B32', cap=4000):
    w = []
    while len(w) < cap and y % 4 == 3: w.append(1 if y % 8 == 7 else 0); y = step(y, m)
    return w
def v2(x):
    return (x & -x).bit_length() - 1 if x else 10**9
def v3(x):
    k = 0
    while x and x % 3 == 0: x //= 3; k += 1
    return k
def records():
    R = {}
    for fn in ('cubemitm508/raw/P0_ladder_B32.txt', 'cubemitm508/raw/E1_ladder_B32.txt', 'hullseries511/raw/E1_ladder_K61_62.txt'):
        for ln in open(os.path.join(ROOT, fn)):
            if ln.startswith('K '):
                p = ln.split(); R[int(p[1])] = int(p[3])
    return R
OUT = {}
def simplest(a, b):
    # fraction with the least denominator in the closed window [a, b], 0 < a < b
    fl = a.numerator // a.denominator
    if fl == a: return (fl, 1)
    if fl + 1 <= b: return (fl + 1, 1)
    p, q = simplest(1 / (b - fl), 1 / (a - fl))
    return (fl * p + q, p)
# ---------------- P0 ----------------
P = []
P.append('P0. Triple-place balance and the denominator-compression lemma on B32 records K = 20..62 (and B32P)\n')
P.append('phi_M = sum_{t<M} eps_t (8/9)^t = A_M / 9^(M-1),  N = 9(y0+5)/4.  Free run F means A_M + N 9^(M-1) == 0 mod 8^M for M <= F-1.\n')
REC = records(); rows = []
for K in sorted(REC):
    y0 = REC[K]; w = word(y0); F = len(w); N = Fr(9*(y0 + 5), 4); assert N.denominator == 1; N = int(N)
    M = F - 1
    A = sum(w[t] * 8**t * 9**(M-1-t) for t in range(M))
    val2 = v2(A + N * 9**(M-1)); assert val2 >= 3*M
    arch = Fr(9) * Fr(8, 9)**M                 # Archimedean radius of the tail
    two = Fr(1, 2**val2)                        # 2-adic size of phi_M + N
    three = Fr(9**(M-1), 3**v3(A))              # 3-adic size of phi_M
    prod = arch * two * three
    # smallest Q with an integer P: P + N Q == 0 mod 8^M and |P/Q - phi_M| <= 9 (8/9)^M   (P = -N Q + j 8^M, j >= 1)
    # <=> j/Q lies in [x - c, x + c], x = (N + phi)/8^M, c = 9 (8/9)^M / 8^M: the simplest fraction in that window
    phi = Fr(A, 9**(M-1)); x = (N + phi) / 8**M; c = arch / 8**M
    j, q = simplest(x - c, x + c)
    lowQ = Fr(8**M) / (N + phi + arch)
    assert q >= lowQ and j >= 1
    rows.append(dict(K=K, F=F, M=M, log2N=math.log2(N), v2=val2, prodlog2=math.log2(prod), Qmin=q, j=j, Qodd=q % 2 == 1, log2lowQ=math.log2(lowQ),
                     log9Q_over_M=math.log(q, 9)/M, QN_over_8M=float(Fr(q*N, 8**M))))
P.append(f"{'K':>3} {'F':>3} {'M':>3} {'log2 N':>8} {'v2(phi_M+N)':>11} {'log2 product':>13} {'min Q':>10} {'log_9 Q / M':>11} {'Q*N/8^M':>8}")
for r in rows:
    P.append(f"{r['K']:>3} {r['F']:>3} {r['M']:>3} {r['log2N']:>8.2f} {r['v2']:>11} {r['prodlog2']:>13.3f} {('2^%.1f' % math.log2(r['Qmin'])):>10} {r['log9Q_over_M']:>11.4f} {r['QN_over_8M']:>8.4f}")
DSTAR = 1 - math.log(8) / math.log(9)
P.append(f"\nproduct exponent: max log2(product) over records = {max(r['prodlog2'] for r in rows):.3f} (<= log2 9 = {math.log2(9):.3f} required)")
P.append(f"compression wall delta* = 1 - log 8 / log 9 = {DSTAR:.6f}")
P.append(f"min Q parity: {sum(r['Qodd'] for r in rows)}/{len(rows)} odd; log9 Q_min / M in [{min(r['log9Q_over_M'] for r in rows):.4f}, {max(r['log9Q_over_M'] for r in rows):.4f}]")
P.append(f"Q_min * N / 8^M in [{min(r['QN_over_8M'] for r in rows):.4f}, {max(r['QN_over_8M'] for r in rows):.4f}] on every record (the lemma's floor Q >= 8^M/(N + phi + eps) is j = 1; here j = Q x is much larger)")
# B32P control: N = -9 sits at -N = 9 = the real end of the series; Q = 1 works at every depth
ctrl = []
for M in range(1, 61):
    phi = Fr(9) * (1 - Fr(8, 9)**M)            # all-L' word of the ghost 7
    N = -9; arch = Fr(9) * Fr(8, 9)**M
    ok_two = (Fr(9) + N) == 0                   # P/Q = 9 = -N exactly, so 2-adic agreement is infinite
    ok_arch = abs(9 - phi) <= arch
    ctrl.append(ok_two and ok_arch)
P.append(f"B32P control: in the B32P series chart the ghost 7 has N = -9; P/Q = 9/1 agrees 2-adically exactly and Archimedeanly within 9(8/9)^M at all M = 1..60: {all(ctrl)}")
open(os.path.join(RAW, 'P0.txt'), 'w').write('\n'.join(P) + '\n')
OUT['P0'] = dict(rows=rows, dstar=DSTAR, ctrl_all=all(ctrl))
# ---------------- E1 ----------------
def maxpower(w):
    # largest k/|u| such that some factor is u^k with fractional k (exponent = length / period)
    n = len(w); best = (1.0, 0, 0)
    for p in range(1, n // 2 + 1):
        run = 0
        for i in range(p, n):
            run = run + 1 if w[i] == w[i - p] else 0
            if run >= p:
                e = (run + p) / p
                if e > best[0]: best = (e, p, run + p)
    return best
def phrases(w):
    seen = set(); cur = ''; c = 0
    for b in w:
        cur += str(b)
        if cur not in seen: seen.add(cur); c += 1; cur = ''
    return c + (1 if cur else 0)
def comp(w, L): return len({tuple(w[i:i+L]) for i in range(len(w) - L + 1)})
random.seed(513)
E1 = ['E1b. Block-repeat census of the record words K = 20..62 (K-1 switch letters each) vs 400 fair-coin words of the same length\n']
E1.append(f"{'K':>3} {'p(8)':>5} {'max power':>10} {'(period,len)':>13} {'phrases':>8} {'coin mean phrases':>18} {'coin mean max power':>20}")
e1rows = []
for K in sorted(REC):
    w = word(REC[K])[:K-1]
    mp = maxpower(w); ph = phrases(w)
    coins = [[random.getrandbits(1) for _ in range(K-1)] for _ in range(400)]
    cph = sum(phrases(c) for c in coins) / 400; cmp_ = sum(maxpower(c)[0] for c in coins) / 400
    e1rows.append(dict(K=K, p8=comp(w, 8), maxpow=mp[0], per=mp[1], ln=mp[2], phrases=ph, coin_phrases=cph, coin_maxpow=cmp_))
    E1.append(f"{K:>3} {comp(w,8):>5} {mp[0]:>10.2f} {str((mp[1],mp[2])):>13} {ph:>8} {cph:>18.2f} {cmp_:>20.2f}")
zp = sum(r['phrases'] - r['coin_phrases'] for r in e1rows) / len(e1rows)
zm = sum(r['maxpow'] - r['coin_maxpow'] for r in e1rows) / len(e1rows)
E1.append(f"\nmean (record - coin) phrase count = {zp:+.2f};  mean (record - coin) max power = {zm:+.3f}")
E1.append(f"records with a cube (power >= 3): {[r['K'] for r in e1rows if r['maxpow'] >= 3]}")
open(os.path.join(RAW, 'E1b_blocks.txt'), 'w').write('\n'.join(E1) + '\n')
OUT['E1b'] = e1rows
# ---------------- E1: the entropy-gate count ----------------
# #{y < B : freerun(y) >= M}, exactly, by lifting letter by letter until the residue modulus 2^(3t+2) passes B; then every residue
# below B is ONE candidate integer, which is run out directly.  Forecast: 2^(M-1) corners spread over 2^(3M-1)  ->  2^(M-1) B / 2^(3M-1).
def lift_count(M, B, mach='B32'):
    e3, e7 = E[mach]; out = 0; cand = 0
    # residues mod 2^(3t+2) whose first t letters are free and whose (t+1)-th step is free: start t = 0, class 3 mod 4
    stack = [(3, 0)]                  # (residue mod 2^(3t+2), t)
    while stack:
        a, t = stack.pop(); mod = 1 << (3*t + 2)
        if mod >= B or t >= M - 1:
            for y in range(a, B, mod):
                cand += 1
                if y > 0 and len(word(y, mach, cap=M)) >= M: out += 1
            continue
        for j in range(8):                    # lift to mod 2^(3t+5): keep the classes whose (t+2)-th step is free
            y = a + j * mod
            if len(word(y, mach, cap=t + 2)) >= t + 2: stack.append((y % (mod << 3), t + 1))
    return out, cand
E1 = ['E1. Entropy-gate count: N(M, c) = #{y < 2^(cM) : y free-runs >= M steps} on B32, exact, vs forecast 2^((c-2)M)\n']
E1.append('A start below 2^(cM) is pinned by its first ~cM/3 letters (one integer per residue), and it still has to clear the remaining')
E1.append('~(1 - c/3) M two-bit gates: entropy cM/3 against 2(1 - c/3) M bits of gate, deficit (2 - c) M bits.\n')
CS = [1.0, 1.5, 1.8, 1.9, 2.0, 2.1, 2.2]
E1.append(f"{'M':>3} " + ' '.join(f"{'c=%.1f' % c:>16}" for c in CS))
e1rows = []
for M in range(12, 27, 2):
    line = f"{M:>3} "
    for c in CS:
        B = 1 << round(c * M)
        n, cand = lift_count(M, B)
        fc = 2.0 ** (M - 1) * B / 2.0 ** (3*M - 1)
        e1rows.append(dict(M=M, c=c, count=n, cand=cand, forecast=fc))
        line += f"{n:>7d} /{fc:>8.3g}"
    E1.append(line)
E1.append('\n(each cell: exact count / forecast 2^(M-1) B / 2^(3M-1))')
# the gate pass rate: among y < 8^m that free-run m steps, the fraction that free-run m + j, against 4^(-j)
E1.append('\nGate pass rate: G(m, j) = #{y < 8^m : freerun >= m + j} / #{y < 8^m : freerun >= m}, against 4^(-j) (B32), and B32P')
gate = {}
def corners(m, mach):
    # residues mod 2^(3m-1) whose first m steps are free (the 2^(m-1) cube corners), by lifting
    cur = [3]
    for t in range(1, m):
        mod = 1 << (3*t - 1) if t > 1 else 4
        nxt = []
        for a in cur:
            step_mod = 1 << (3*t + 2)
            for j in range(step_mod // mod):
                y = a + j * mod
                if len(word(y, mach, cap=t + 1)) >= t + 1: nxt.append(y)
        cur = nxt
    return cur
for mach in ('B32', 'B32P'):
    for m in (8, 10, 12, 14):
        C = corners(m, mach); M_ = 1 << (3*m - 1)
        base = [a + i * M_ for a in C for i in range(4) if a + i * M_ < 8**m and a + i * M_ > 0]
        fr = [len(word(y, mach, cap=m + 40)) for y in base]
        assert min(fr) >= m
        row = [sum(1 for f in fr if f >= m + j) / len(base) for j in range(0, 13)]
        gate[f'{mach}|{m}'] = dict(n=len(base), corners=len(C), rate=row)
        E1.append(f"  {mach:5s} m = {m:2d}: {len(C)} corners, {len(base)} starts below 8^m;  4^j G(m, j), j = 1..12: " + ' '.join(f'{row[j] * 4**j:.2f}' for j in range(1, 13)))
open(os.path.join(RAW, 'E1.txt'), 'w').write('\n'.join(E1) + '\n')
OUT['E1'] = dict(rows=e1rows, gate=gate)
# ---------------- E2 ----------------
KMAX = 60; n = 3*KMAX - 1; MM = 1 << n; e3, e7 = E['B32']
D = [(-(e7 - e3) * 8**t * pow(9, -(t + 1), MM)) % MM for t in range(KMAX - 1)]; r0 = (-e3) % MM
KS = list(range(10, KMAX + 1, 5))
def corners(w):
    out = {}; S = r0
    for t in range(KMAX - 1):
        if t + 1 in KS: pass
        if w[t]: S += D[t]
        if t + 2 in KS:  # word length K-1 = t+1 -> K = t+2
            K = t + 2; r = S % (1 << (3*K - 1)); out[K] = r if r else (1 << (3*K - 1))
    return out
def fam_balanced(rng):
    th = rng.random(); rho = rng.random()
    return [math.floor((t + 1)*th + rho) - math.floor(t*th + rho) for t in range(KMAX)]
def fixpoint(rule, start, L):
    w = [start]
    while len(w) < L + 400: w = [c for a in w for c in rule[a]]
    return w
SUBS = {'swap 0->01,1->10': ({0: [0, 1], 1: [1, 0]}, 0), 'double 0->01,1->00': ({0: [0, 1], 1: [0, 0]}, 0),
        'golden 0->01,1->0': ({0: [0, 1], 1: [0]}, 0), 'tri 0->001,1->10': ({0: [0, 0, 1], 1: [1, 0]}, 0)}
def folding(L):
    # paper-folding word: letter t = 1 iff the odd part of (t+1) is 3 mod 4
    out = []
    for t in range(1, L + 1):
        while t % 2 == 0: t //= 2
        out.append(1 if t % 4 == 3 else 0)
    return out
def pairparity(L):
    # pair-parity word: letter t = parity of the number of '11' blocks (overlapping) in the binary digits of t
    return [bin(t & (t >> 1)).count('1') % 2 for t in range(L)]
FIX = {k: fixpoint(r, s, KMAX) for k, (r, s) in SUBS.items()}
FIX['paper-folding'] = folding(KMAX + 400); FIX['pair-parity'] = pairparity(KMAX + 400)
def fam_subst(rng):
    k = rng.choice(list(FIX)); off = rng.randrange(400); w = FIX[k][off:off + KMAX]
    if rng.random() < 0.5: w = [1 - b for b in w]
    return w
rng = random.Random(5130)
FAM = {'balanced': [fam_balanced(rng) for _ in range(5000)], 'substitution / folding / pair-parity': [fam_subst(rng) for _ in range(5000)],
       'fair coin (control)': [[rng.getrandbits(1) for _ in range(KMAX)] for _ in range(10000)]}
FAM['all structured'] = FAM['balanced'] + FAM['substitution / folding / pair-parity']
res = {}
for name, ws in FAM.items():
    uniq = {tuple(w[:KMAX-1]) for w in ws}
    mins = {K: min(corners(list(w))[K] for w in uniq) for K in KS} if False else None
    best = {K: None for K in KS}
    for w in uniq:
        c = corners(list(w))
        for K in KS:
            if best[K] is None or c[K] < best[K]: best[K] = c[K]
    res[name] = dict(distinct=len(uniq), minbits={K: math.log2(best[K]) / K for K in KS})
E2 = ['E2. Least cube corner r(eps) (least y0 whose first K-1 letters are eps and whose K-th step is free) over word families on B32\n']
E2.append('order-statistic forecast for n distinct uniform corners: log2 r ~ 3K - 1 - log2 n\n')
E2.append(f"{'family':<38} {'distinct':>8} " + ' '.join(f'{"K=%d" % K:>7}' for K in KS))
for name in ['balanced', 'substitution / folding / pair-parity', 'all structured', 'fair coin (control)']:
    d = res[name]
    E2.append(f"{name:<38} {d['distinct']:>8} " + ' '.join(f"{d['minbits'][K]:>7.3f}" for K in KS))
    E2.append(f"{'  forecast':<38} {'':>8} " + ' '.join(f"{(3*K - 1 - math.log2(min(d['distinct'], 2**(K-1))))/K:>7.3f}" for K in KS))
E2.append(f"{'records m_K':<38} {'':>8} " + ' '.join(f"{math.log2(REC[K])/K if K in REC else float('nan'):>7.3f}" for K in KS))
open(os.path.join(RAW, 'E2.txt'), 'w').write('\n'.join(E2) + '\n')
OUT['E2'] = {k: dict(distinct=v['distinct'], minbits={str(a): b for a, b in v['minbits'].items()}) for k, v in res.items()}
json.dump(OUT, open(os.path.join(RAW, 'all.json'), 'w'), indent=1, default=str)
print('\n'.join(P[-6:])); print('\n'.join(E1[-3:])); print('\n'.join(E2))
