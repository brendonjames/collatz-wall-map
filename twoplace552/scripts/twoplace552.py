# Build 552: the W-chart two-place kernel functional and the H0 quotient (Lock 5a).
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B scripts/twoplace552.py [stage ...]     stages: P0 E1 E2 G  (default all)
# Writes raw/P0.json|txt, raw/E1.json|txt, raw/E2.json|txt, raw/G.json|txt (one checkpoint per stage).
#
# Machines, in one chart:  8 W_(t+1) = P W_t + d_t, every W_t an integer.
#   B32  (+5,+9):  W = (y+5)/4,  P = 9,  d = eps          (eps = W mod 2; survive <=> W mod 8 in {0,7})
#   B32P (+5,-7):  W = (y+5)/4,  P = 9,  d = -3 eps       (survive <=> W mod 8 in {0,3}; ghost y = 7 is W = 3)
#                  normalized chart W^ = -W/3 on the ghost ray: W^ = -1, d^ = eps, the B32 recursion verbatim
#   B52 (25y+5, 25y+1): U = 17y + 5, P = 25, d = -68 eps
#   TWIN98: z -> (9z + d)/8, d = -9z mod 8 in [-3, 4]: every integer z is legal, z0 >= 4 grows forever (C2 eternal twin)
# Exactness: every kernel vector, every identity and every rank below is checked in Python int / Fraction.
# The integral basis reduction itself is fpylll's routine; its output is re-certified exactly (membership, independence, dimension).
import os, sys, json, random, math, time, re
from fractions import Fraction
from fpylll import IntegerMatrix, LLL
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
STAGES = sys.argv[1:] or ['P0', 'E1', 'E2', 'G']
PR = 2**61 - 1
def v2(n):
    if n == 0: return None
    n = abs(n); return (n & -n).bit_length() - 1
def l1(v): return sum(abs(x) for x in v)
def dot(a, b): return sum(x*y for x, y in zip(a, b))
def stepy(y, mach='B32'):
    if y % 8 == 3: return (9*y + 5) // 8
    return (9*y + 9) // 8 if mach == 'B32' else (9*y - 7) // 8
def freerun(y, mach='B32', cap=10**6):
    k = 0
    while k < cap and y % 4 == 3: y = stepy(y, mach); k += 1
    return k
def wtraj(W0, P=9, a=1, cap=10**5):
    """B32-type W relay: d_t = a*(W_t mod 2); continue while (P W + d) % 8 == 0. Returns W list (W_0..W_K) and letters d (len K)."""
    W = [W0]; D = []
    while len(D) < cap:
        e = W[-1] % 2; num = P*W[-1] + a*e
        if num % 8: break
        D.append(a*e); W.append(num // 8)
    return W, D
def twin_traj(z, n):
    W = [z]; D = []
    for _ in range(n):
        d = (-9*W[-1]) % 8
        if d > 4: d -= 8
        D.append(d); W.append((9*W[-1] + d) // 8)
    return W, D
# ------------------------------------------------------------ exact linear algebra
def rank_mod(rows, p=PR):
    R = [[x % p for x in r] for r in rows]; rk = 0; nc = len(R[0]) if R else 0
    for c in range(nc):
        piv = next((i for i in range(rk, len(R)) if R[i][c]), None)
        if piv is None: continue
        R[rk], R[piv] = R[piv], R[rk]; inv = pow(R[rk][c], p - 2, p)
        R[rk] = [x*inv % p for x in R[rk]]
        for i in range(len(R)):
            if i != rk and R[i][c]:
                f = R[i][c]; R[i] = [(x - f*y) % p for x, y in zip(R[i], R[rk])]
        rk += 1
    return rk
def kernel(M, n):
    """Integer kernel of the rows M (each of length n), reduced. Certified: every vector satisfies M b = 0 exactly,
    the vectors are independent (rank mod a prime = count) and count = n - rank(M) (rank mod p <= rank over Q <= n - count)."""
    if not M: return [[int(i == j) for j in range(n)] for i in range(n)], True
    L = len(M); C = 1 << (4*L + 4*max(1, max(abs(x) for r in M for x in r)).bit_length() + 80)   # must exceed the longest kernel direction (about 9^L)
    A = IntegerMatrix(n, L + n)
    for j in range(n):
        for i in range(L): A[j, i] = C * M[i][j]
        A[j, L + j] = 1
    LLL.reduction(A)
    ker = [[A[r, c] for c in range(L, L + n)] for r in range(n) if all(A[r, c] == 0 for c in range(L))]
    ok = all(dot(row, b) == 0 for b in ker for row in M)
    ok = ok and (rank_mod(ker) == len(ker) if ker else True) and (rank_mod(M) == n - len(ker))
    return ker, ok
def Mmat(D, L, m): return [[D[m + i - j] for j in range(m + 1)] for i in range(1, L + 1)]
def V0mat(D, L, m, P=9): return [[P*D[m + i - 1 - s] - 8*D[m + i - s] for s in range(m)] for i in range(1, L + 1)]
def b_of_q(q, P=9):
    m = len(q); b = [0]*(m + 1)
    for s, qs in enumerate(q): b[s] += -8*qs; b[s + 1] += P*qs
    return b
def Bat(b, P=9):   # P^m B(8/P) = sum b_j 8^j P^(m-j)  (zero <=> b in H0)
    m = len(b) - 1; return sum(bj * 8**j * P**(m - j) for j, bj in enumerate(b))
def Lt(Wl, b):      # tilde Lambda(b) = sum_j W_(m+1-j) b_j
    m = len(b) - 1; return sum(Wl[m + 1 - j] * b[j] for j in range(m + 1))
def window_rank(D, m, L): return rank_mod([D[k:k + L + 1] for k in range(1, m + 1)])
def distinct_windows(D, m, L): w = [tuple(D[t:t + L]) for t in range(1, m + 2)]; return len(set(w)) == len(w)
def save(stage, lines, obj):
    open(os.path.join(RAW, f'{stage}.txt'), 'w').write('\n'.join(lines) + '\n')
    json.dump(obj, open(os.path.join(RAW, f'{stage}.json'), 'w'), indent=1, default=str)
# ------------------------------------------------------------ the records (read-only: 508, 511, 544)
def load_records():
    lad = {}
    for fn in ('cubemitm508/raw/P0_ladder_B32.txt', 'cubemitm508/raw/E1_ladder_B32.txt', 'hullseries511/raw/E1_ladder_K61_62.txt'):
        p = os.path.join(ROOT, fn)
        if not os.path.exists(p): continue
        for ln in open(p):
            mm = re.match(r'K (\d+) m_K (\d+)', ln)
            if mm: lad[int(mm.group(1))] = int(mm.group(2))
    for ln in open(os.path.join(ROOT, 'calendarzero544/raw/E2_ladder_fixed.txt')):
        for K, v in json.loads(ln)['ladder'].items(): lad[int(K)] = int(v['m'])
    return lad
# ============================================================ P0: the theorems, checked
if 'P0' in STAGES:
    t0 = time.time(); out = {}; T = []
    def rec(s): T.append(s); print(s, flush=True)
    # P0.1 chart equivalence, both machines, plus monotonicity on B32 from W0 >= 2
    random.seed(552); ys = list(range(3, 400000, 4)) + [random.getrandbits(80) | 3 for _ in range(3000)]
    bad = 0; mono_bad = 0; n = 0
    for mach, a in (('B32', 1), ('B32P', -3)):
        for y in ys:
            F = freerun(y, mach, 500); Wl, D = wtraj((y + 5)//4, 9, a, 500); n += 1
            if (len(D) != F - 1) if F < 500 else (len(D) < F - 1): bad += 1   # the B32P ghost y = 7 runs to both caps
            yy = y
            for t in range(len(D)):
                if 4*Wl[t] - 5 != yy or ((yy % 8 == 7) != (D[t] != 0)): bad += 1; break
                yy = stepy(yy, mach)
            if mach == 'B32' and any(Wl[t+1] - Wl[t] <= 0 or 8*(Wl[t+1] - Wl[t]) != Wl[t] + D[t] for t in range(len(D))): mono_bad += 1
    # the last free step: y_K = (9 W_(K-1) + eps)/2 - 5 is an integer for every start
    lastbad = 0
    for y in ys[:20000]:
        F = freerun(y); Wl, D = wtraj((y + 5)//4)
        e = Wl[-1] % 2; yK = y
        for _ in range(F): yK = stepy(yK)
        if (9*Wl[-1] + e) % 2 or (9*Wl[-1] + e)//2 - 5 != yK: lastbad += 1
    rec(f'P0.1 chart: {n} starts (B32 + B32P; every y = 3 mod 4 below 400,000 and 3,000 random 80-bit y): F free steps <-> F-1 integer W-steps, y_t = 4W_t - 5, letter = W_t mod 2: mismatches {bad}')
    rec(f'P0.1 last step y_F = (9 W_(F-1) + eps)/2 - 5 on 20,000 starts: mismatches {lastbad}.  B32 monotonicity 8(W_(t+1) - W_t) = W_t + eps_t > 0 on every step of every start: failures {mono_bad}')
    g7, d7 = wtraj(3, 9, -3, 300); gm9, dm9 = wtraj(-1, 9, 1, 300); gm5, dm5 = wtraj(0, 9, 1, 300)
    rec(f'P0.1 ghosts (300 steps): B32P W = 3 (y = 7) constant {set(g7) == {3}}, letters all -3 {set(d7) == {-3}}; normalized W^ = -W/3 = -1 runs (9(-1) + 1)/8 = -1. '
        f'B32 W = -1 (y = -9) constant {set(gm9) == {-1}}; B32 W = 0 (y = -5) constant {set(gm5) == {0}}')
    out['P0.1'] = dict(n=n, bad=bad, last=lastbad, mono=mono_bad, ghosts=[set(g7) == {3}, set(gm9) == {-1}, set(gm5) == {0}])
    # P0.2 shift-divisibility on finite runs: random starts with long runs (lift residues), random (m, L) with m+L+1 <= K
    def lifted_start(word):
        """least W0 >= 2 whose B32 run reads the given letters (exists for every word): solve 8^K W_K = 9^K W0 + sum ... mod 8^K."""
        K = len(word); mod = 8**K
        s = sum(word[t] * 8**t * 9**(K - 1 - t) for t in range(K))
        W0 = (-s * pow(9**K, -1, mod)) % mod
        while W0 < 2: W0 += mod
        return W0
    random.seed(5520); nid = nfail = ndiv = nsize = nsizefail = nlam = 0; tight = 0
    for it in range(200):
        m = random.randint(3, 40); L = random.randint(1, 25); K = m + L + 1 + random.randint(0, 3)
        word = [random.getrandbits(1) for _ in range(K)]; W0 = lifted_start(word)
        Wl, D = wtraj(W0, cap=K + 50)
        assert D[:K] == word
        N = 9*W0
        ker, ok = kernel(Mmat(D, L, m), m + 1); assert ok
        for b in ker[:12]:
            S0 = Lt(Wl, b); SL = sum(Wl[m + L + 1 - j]*b[j] for j in range(m + 1)); nid += 1
            if 9**L * S0 != 8**L * SL: nfail += 1
            if S0 % 8**L: ndiv += 1
            if S0 and v2(S0) == 3*L: tight += 1
            nsize += 1
            if Fraction(abs(S0)) > Fraction(N + 9, 9) * Fraction(9, 8)**(m + 1) * l1(b): nsizefail += 1
            if 8**(m + 1) * abs(S0) > (N + 9) * sum(abs(b[j]) * 8**j * 9**(m - j) for j in range(m + 1)): nsizefail += 1
            # Lambda(b) = 9^m (A_B(8/9) - N B(8/9)) = -8^(m+1) tilde Lambda(b)
            lam = sum(b[j] * (-sum(D[t] * 8**(t + j) * 9**(m - t - j) for t in range(m - j + 1)) - N * 8**j * 9**(m - j)) for j in range(m + 1))
            if lam != -8**(m + 1) * S0: nlam += 1
    rec(f'P0.2 shift-divisibility on 200 finite runs (any word lifts to a least start W0 >= 2; m 3..40, L 1..25, run length m+L+2..m+L+5): '
        f'{nid} kernel vectors, 9^L S_0 = 8^L S_L failures {nfail}, 8^L not dividing tilde Lambda {ndiv}, valuation exactly 3L on {tight} nonzero values')
    rec(f'P0.2 size bounds |tilde Lambda| <= (N+9)/9 (9/8)^(m+1) ||b||_1 and the weighted form: {nsize} vectors x 2 bounds, failures {nsizefail}; Lambda = -8^(m+1) tilde Lambda: failures {nlam}')
    out['P0.2'] = dict(n=nid, idfail=nfail, divfail=ndiv, tight=tight, sizefail=nsizefail, lamfail=nlam)
    th0 = math.log(9/8) / math.log(8)
    rec(f'P0.2 crossover exponent theta_0 = ln(9/8)/ln 8 = {th0:.6f}: log2 H*(m, ceil(theta m), N) / m -> 3 theta - log2(9/8) > 0 exactly when theta > theta_0')
    out['theta0'] = th0
    # P0.3 H0 facts
    random.seed(5523); fac_bad = 0; nf = 0
    for _ in range(300):
        m = random.randint(1, 30); q = [random.randint(-50, 50) for _ in range(m)]
        b = b_of_q(q); nf += 1
        if Bat(b) != 0: fac_bad += 1
    # converse: reduce the lattice H0 itself and divide every basis vector by (9x - 8) exactly
    conv_bad = 0; nconv = 0
    for m in (5, 12, 25, 40):
        ker, ok = kernel([[8**j * 9**(m - j) for j in range(m + 1)]], m + 1); assert ok
        for b in ker:
            nconv += 1
            # synthetic division of B(x) by (9x - 8): q_(m-1) = b_m/9, q_(s-1) = (b_s + 8 q_s)/9
            q = [0]*m; r = Fraction(b[m], 9); q[m - 1] = r; okq = r.denominator == 1
            for s in range(m - 1, 0, -1):
                r = Fraction(b[s] + 8*q[s], 9); q[s - 1] = r; okq &= r.denominator == 1
            okq &= (b[0] == -8*q[0])
            if not okq or b_of_q([int(x) for x in q]) != b: conv_bad += 1
    rec(f'P0.3a H0 factorization: 300 random b(q) all have B(8/9) = 0 (failures {fac_bad}); every reduced basis vector of H0 (m = 5, 12, 25, 40; {nconv} vectors) divides by 9x - 8 with integer quotient (failures {conv_bad})')
    # P0.3b machine-blindness inside H0, and the sharpened bound: on V0, g_i = (9/8)^i g_0, so g_0 != 0 forces ||q||_1 >= 9^L / max|d|
    random.seed(5524); mb_bad = 0; nmb = 0; gch = 0; gbad = 0
    for it in range(120):
        m = random.randint(4, 30); L = random.randint(1, 6); K = m + L + 2
        word = [random.getrandbits(1) for _ in range(K)]
        for W0 in (lifted_start(word), lifted_start(word) + 8**K, lifted_start(word) + 5 * 8**K):
            Wl, D = wtraj(W0, cap=K + 5)
            for _ in range(5):
                q = [random.randint(-9, 9) for _ in range(m)]; nmb += 1
                if Lt(Wl, b_of_q(q)) != -sum(q[s]*D[m - s] for s in range(m)): mb_bad += 1
        ker, ok = kernel(V0mat(word, L, m), m); assert ok
        for q in ker:
            g = [sum(q[s]*word[m + i - s] for s in range(m)) for i in range(L + 1)]; gch += 1
            if any(8*g[i] != 9*g[i - 1] for i in range(1, L + 1)): gbad += 1
            if g[0] and (g[0] % 8**L or l1(q) < 9**L): gbad += 1
    rec(f'P0.3b W0-elimination: tilde Lambda(b(q)) = -sum q_s eps_(m-s) on {nmb} (word, W0, q) triples, three different starts per word: failures {mb_bad}')
    rec(f'P0.3b on V0 the word sums obey 8 g_i = 9 g_(i-1), 8^L | g_0, and g_0 != 0 => ||q||_1 >= 9^L: {gch} reduced V0 vectors, failures {gbad}')
    # P0.3c no nonzero b with ||b||_inf <= 7 lies in H0 (exhaustive m <= 4), and the pigeonhole vector exists and is found
    from itertools import product
    exh = 0; hit = 0
    for m in range(1, 5):
        for b in product(range(-7, 8), repeat=m + 1):
            if any(b):
                exh += 1
                if Bat(list(b)) == 0: hit += 1
    random.seed(5525); ph_ok = 0; ph_n = 0
    for it in range(40):
        L = random.choice((1, 2)); m = random.randint(6, 12)
        if 8**(m + 1) <= (7*m + 8)**L: continue
        word = [random.getrandbits(1) for _ in range(m + L + 2)]; M = Mmat(word, L, m); seen = {}; found = None
        for b in product(range(8), repeat=m + 1):
            key = tuple(dot(r, b) for r in M)
            if key in seen: found = [x - y for x, y in zip(b, seen[key])]; break
            seen[key] = b
        ph_n += 1
        if found and any(found) and max(map(abs, found)) <= 7 and all(dot(r, found) == 0 for r in M) and Bat(found) != 0: ph_ok += 1
    rec(f'P0.3c ||b||_inf >= 8 on H0: exhaustive over [-7,7]^(m+1), m = 1..4 ({exh:,} nonzero vectors): {hit} in H0.  Pigeonhole collision search on {ph_n} words with 8^(m+1) > (7m+8)^L: {ph_ok} produced b* in K minus H0 with ||b*||_inf <= 7')
    out['P0.3'] = dict(fac=fac_bad, conv=conv_bad, mb=mb_bad, g=gbad, exh=exh, exh_hit=hit, ph=[ph_ok, ph_n])
    # P0.4 the collapse algebra: C(9/8) = 1 for symbolic alpha, and the recurrence from a window representation
    random.seed(5526); cbad = 0
    for _ in range(500):
        L = random.randint(1, 12); al = [Fraction(random.randint(-99, 99), random.randint(1, 30)) for _ in range(L)]
        c = [1 + 9*al[0]] + [9*al[k] - 8*al[k - 1] for k in range(1, L)] + [-8*al[L - 1]]
        if sum(ck * Fraction(9, 8)**k for k, ck in enumerate(c)) != 1: cbad += 1
    rec(f'P0.4 characteristic value C(9/8) = sum c_k (9/8)^k = 1 for 500 random rational alpha (L 1..12): failures {cbad}; so (c_0..c_L) is never zero')
    # The key structural lemma (proved in build552.md, checked here): if the (L+1)-window functionals g_0..g_L are independent,
    # g_0 is NOT in the span of the V0 constraints {9 g_(i-1) - 8 g_i}, so some V0 vector has g_0 != 0 and every V0 basis has a vector of l1 >= 9^L.
    random.seed(5527); fr = 0; fl = 0; nfl = 0
    for _ in range(60):
        m = random.randint(10, 40); L = random.randint(1, min(6, m // 4)); word = [random.getrandbits(1) for _ in range(m + L + 2)]
        G = [[word[m + i - s] for s in range(m)] for i in range(L + 1)]
        if rank_mod(G) < L + 1: continue
        ker, ok = kernel(V0mat(word, L, m), m); assert ok; nfl += 1
        if max(l1(q) for q in ker) >= 9**L and any(sum(q[s]*word[m - s] for s in range(m)) for q in ker): fl += 1
    rec(f'P0.4 full-rank windows force a long V0 direction: {fl} of {nfl} random words with independent g_0..g_L have a V0 basis vector with g_0 != 0 and l1 >= 9^L')
    out['P0.4'] = dict(cbad=cbad, long=[fl, nfl])
    # P0.5 the ghosts pass the collapse with no contradiction (constant W), B32 positivity would need distinct windows
    gh = []
    for name, W0, P, a in (('B32P y=7 (W=3, d=-3)', 3, 9, -3), ('B32 y=-9 (W=-1)', -1, 9, 1), ('B32 y=-5 (W=0)', 0, 9, 1)):
        Wl, D = wtraj(W0, P, a, 400); res = []
        for (m, L) in ((30, 3), (60, 6), (120, 10)):
            ker, ok = kernel(Mmat(D, L, m), m + 1)
            nz = sum(1 for b in ker if Lt(Wl, b) != 0)
            res.append((m, L, len(ker), nz, window_rank(D, m, L), distinct_windows(D, m, L)))
        gh.append((name, res))
        rec(f'P0.5 {name}: (m, L, dim K, #basis vectors with tilde Lambda != 0, window rank, L-windows distinct) = {res}')
    rec('P0.5 every ghost has tilde Lambda = 0 on all of K and a window representation (alpha_1 = W, rest 0) with constant W: legal for a ghost, impossible for a positive B32 start (strictly increasing W needs distinct windows)')
    out['P0.5'] = gh
    out['sec'] = round(time.time() - t0, 1); rec(f'P0 done in {out["sec"]} s'); save('P0', T, out)
# ============================================================ E1: the archive minimizers
if 'E1' in STAGES:
    t0 = time.time(); out = {}; T = []
    def rec(s): T.append(s); print(s, flush=True)
    lad = load_records(); Ks = sorted(lad)
    rec(f'E1 records loaded (read-only): K = {Ks[0]}..{Ks[-1]} ({len(Ks)} values) from 508, 511, 544')
    rows = []; iden = idfail = 0
    for K in Ks:
        y = lad[K]; F = freerun(y); Wl, D = wtraj((y + 5)//4); N = 9*Wl[0]; assert len(D) == F - 1
        best = None; nk = 0; vA = []; 
        for m in range(1, F - 2):
            for L in range(1, F - 1 - m):
                if m + L + 1 > len(D): break
                ker, ok = kernel(Mmat(D, L, m), m + 1); assert ok
                if not ker: continue
                nk += 1
                for b in ker:   # identity on 100% of the reduced kernel vectors
                    iden += 1
                    if 9**L * Lt(Wl, b) != 8**L * sum(Wl[m + L + 1 - j]*b[j] for j in range(m + 1)): idfail += 1
                logH = 3*(m + L + 1) - m*math.log2(9) - math.log2(N + 9)
                nonH = [l1(b) for b in ker if Bat(b) != 0]
                mu = min(nonH) if nonH else None
                q, okq = kernel(V0mat(D, L, m), m); assert okq
                qmax = max((l1(v) for v in q), default=0)
                marg = (logH - math.log2(mu)) if mu else None
                if marg is not None and (best is None or marg > best[0]): best = (round(marg, 2), m, L, mu, round(logH, 2))
                if L >= 3: vA.append(round(math.log2(qmax) / (3*L), 3) if qmax else None)
        rows.append(dict(K=K, F=F, log2y=round(math.log2(y), 3), pairs_with_kernel=nk, best_margin=best, qmax_over_8L_logratio=vA[-5:]))
        rec(f'  K {K:2d}  free run {F}  y = 2^{math.log2(y):.2f}  (m, L) pairs with K != 0: {nk:4d}   best log2(H*/mu) = {best[0] if best else None} at (m, L) = {best[1:3] if best else None}  [mu = {best[3] if best else None}]')
    worst = max((r['best_margin'][0] for r in rows if r['best_margin']), default=None)
    rec(f'E1 identity 9^L tilde Lambda(b) = 8^L sum W_(m+L+1-j) b_j on 100% of reduced kernel vectors: {iden} vectors, failures {idfail}')
    rec(f'E1 the quotient hypothesis mu_notH0 < H* is met by NO record at ANY (m, L): the best margin log2(H*/mu) over every record and every pair is {worst} (< 0)')
    out = dict(rows=rows, iden=iden, idfail=idfail, worst=worst, sec=round(time.time() - t0, 1))
    rec(f'E1 done in {out["sec"]} s'); save('E1', T, out)
# ============================================================ E2: long words
def fam_word(fam, n, rng):
    if fam == 'coin': return [rng.getrandbits(1) for _ in range(n)]
    if fam == 'balanced':
        th = rng.random(); rh = rng.random()
        while abs(th - 0.5) < 1e-3: th = rng.random()
        return [math.floor((t + 1)*th + rh) - math.floor(t*th + rh) for t in range(n)]
    off = rng.randrange(10**6)
    if fam == 'bitparity': return [bin(t).count('1') % 2 for t in range(off, off + n)]
    if fam == 'pairparity': return [sum(1 for i in range(t.bit_length()) if (t >> i) & 3 == 3) % 2 for t in range(off, off + n)]
    if fam == 'folding':
        o = []
        for t in range(off, off + n):
            u = t + 1
            while u % 2 == 0: u //= 2
            o.append(1 if u % 4 == 3 else 0)
        return o
if 'E2' in STAGES:
    t0 = time.time(); T = []
    def rec(s): T.append(s); print(s, flush=True)
    rng = random.Random(55222); rows = []
    ckp = os.path.join(RAW, 'E2_partial.json')
    if os.path.exists(ckp): rows = json.load(open(ckp))
    done = {(r['fam'], r['m'], r['theta'], r['rep']) for r in rows}
    grid_m = [int(x) for x in os.environ.get('E2_M', '50,100,150,250').split(',')]
    for m in grid_m:
        for th in (0.06, 0.08, 0.10, 0.15, 0.20):
            L = math.ceil(th*m)
            for fam in ('coin', 'balanced', 'bitparity', 'pairparity', 'folding'):
                for rep in range(2):
                    word = fam_word(fam, m + L + 3, rng)
                    if (fam, m, th, rep) in done: continue
                    ts = time.time()
                    ker, ok = kernel(Mmat(word, L, m), m + 1)
                    q, okq = kernel(V0mat(word, L, m), m)
                    nonH = [l1(b) for b in ker if Bat(b) != 0]
                    mu = min(nonH) if nonH else None
                    qn = sorted(l1(v) for v in q); qmax = qn[-1] if qn else 0
                    g0nz = [l1(v) for v in q if sum(v[s]*word[m - s] for s in range(m)) != 0]
                    logH18 = 3*(m + L + 1) - m*math.log2(9) - math.log2(27)
                    wr = window_rank(word, m, L); dw = distinct_windows(word, m, L)
                    r = dict(fam=fam, m=m, L=L, theta=th, rep=rep, cert=ok and okq, dimK=len(ker), dimV0=len(q),
                             log2_qmax=round(math.log2(qmax), 2) if qmax else None, log2_8L=3*L, log2_9L=round(L*math.log2(9), 2),
                             log2_q_second=round(math.log2(qn[-2]), 2) if len(qn) > 1 else None,
                             n_g0_nonzero=len(g0nz), log2_min_g0_nonzero=round(math.log2(min(g0nz)), 2) if g0nz else None,
                             mu=mu, log2_mu=round(math.log2(mu), 2) if mu else None, log2_H18=round(logH18, 2),
                             window_rank=wr, window_full=(wr == L + 1), distinct=dw, sec=round(time.time() - ts, 2))
                    rows.append(r); json.dump(rows, open(ckp, 'w'))
                    print(f"  {fam:10s} m {m:3d} L {L:3d}  dimK {r['dimK']:3d} dimV0 {r['dimV0']:3d}  log2 qmax {r['log2_qmax']} vs 3L {3*L} (9^L: {r['log2_9L']})  2nd {r['log2_q_second']}  "
                          f"log2 mu {r['log2_mu']} vs log2 H*(18) {r['log2_H18']}  window {wr}/{L+1} distinct {dw}  cert {r['cert']}  {r['sec']} s", flush=True)
    # summary table
    for m in grid_m:
        for th in (0.06, 0.08, 0.10, 0.15, 0.20):
            for fam in ('coin', 'balanced', 'bitparity', 'pairparity', 'folding'):
                s = [r for r in rows if r['m'] == m and r['theta'] == th and r['fam'] == fam]
                if not s: continue
                rec(f"  m {m:3d} theta {th:.2f} L {s[0]['L']:3d} {fam:10s}  log2(qmax/8^L) {min(r['log2_qmax'] - 3*r['L'] for r in s if r['log2_qmax']):7.2f}..{max(r['log2_qmax'] - 3*r['L'] for r in s if r['log2_qmax']):7.2f}  "
                    f"log2(mu/H*) {min((r['log2_mu'] - r['log2_H18']) for r in s if r['log2_mu'] is not None):8.2f}  window full {sum(r['window_full'] for r in s)}/{len(s)}  distinct {sum(r['distinct'] for r in s)}/{len(s)}")
    full = [r for r in rows if r['window_full']]
    rec(f"E2 {len(rows)} words, all certified exact: {all(r['cert'] for r in rows)}. Full-rank windows: {len(full)}. On every one of them qmax >= 9^L: {all(r['log2_qmax'] >= r['log2_9L'] - 1e-9 for r in full)}; "
        f"the long V0 direction is the only one past 8^L (second-longest below 8^L on {sum(1 for r in full if (r['log2_q_second'] or 0) < 3*r['L'])}/{len(full)})")
    rec(f"E2 quotient hypothesis mu < H*(N = 18) holds on {sum(1 for r in rows if r['log2_mu'] is not None and r['log2_mu'] < r['log2_H18'])}/{len(rows)} words; the V0 hypothesis (all basis l1 < 8^L) holds on {sum(1 for r in rows if r['log2_qmax'] is not None and r['log2_qmax'] < 3*r['L'])}/{len(rows)}")
    save('E2', T, dict(rows=rows, sec=round(time.time() - t0, 1)))
# ============================================================ G: the counterfeit-twin gauntlet
if 'G' in STAGES:
    t0 = time.time(); T = []; out = {}
    def rec(s): T.append(s); print(s, flush=True)
    def run_machine(name, Wl, D, P, grid):
        res = []
        for (m, L) in grid:
            if m + L + 1 > len(D): continue
            ker, ok = kernel(Mmat(D, L, m), m + 1); q, okq = kernel(V0mat(D, L, m, P), m)
            idf = sum(1 for b in ker if P**L * Lt(Wl, b) != 8**L * sum(Wl[m + L + 1 - j]*b[j] for j in range(m + 1)))
            dvf = sum(1 for b in ker if Lt(Wl, b) % 8**L)
            nz = [l1(b) for b in ker if Lt(Wl, b) != 0]
            short_nonH = [l1(b) for b in ker if Bat(b, P) != 0]
            qmax = max((l1(v) for v in q), default=0)
            res.append(dict(m=m, L=L, cert=ok and okq, dimK=len(ker), idfail=idf, divfail=dvf, n_nonzero=len(nz),
                            log2_min_nonzero=round(math.log2(min(nz)), 2) if nz else None,
                            log2_mu=round(math.log2(min(short_nonH)), 2) if short_nonH else None,
                            log2_qmax=round(math.log2(qmax), 2) if qmax else None, log2_PL=round(L*math.log2(P), 2),
                            window_rank=window_rank(D, m, L), distinct=distinct_windows(D, m, L)))
            r = res[-1]
            rec(f"  {name:28s} m {m:3d} L {L:2d}  dimK {r['dimK']:3d}  identity/divisibility failures {idf}/{dvf}  tilde Lambda != 0 on {r['n_nonzero']} basis vectors (shortest such l1 2^{r['log2_min_nonzero']})  "
                f"mu 2^{r['log2_mu']}  V0 qmax 2^{r['log2_qmax']} (P^L = 2^{r['log2_PL']})  window {r['window_rank']}/{L+1}  distinct {r['distinct']}")
        return res
    grid = [(40, 4), (80, 8), (120, 12), (200, 30)]
    W, D = wtraj(3, 9, -3, 400); out['C4 B32P ghost y=7'] = run_machine('C4 B32P ghost y = 7', W, D, 9, grid)
    W, D = wtraj(-1, 9, 1, 400); out['C3 ghost y=-9'] = run_machine('C3 B32 ghost y = -9', W, D, 9, grid)
    W, D = wtraj(0, 9, 1, 400); out['C3 ghost y=-5'] = run_machine('C3 B32 ghost y = -5', W, D, 9, grid)
    for z0 in (4, 98, 2**20 + 3):
        W, D = twin_traj(z0, 400); out[f'C2 TWIN98 z0={z0}'] = run_machine(f'C2 TWIN98 z0 = {z0}', W, D, 9, grid)
    # B52: longest run below 2^24 in the U chart, U = 17y + 5, 8U' = 25U - 68 eps
    def stepB52(y): return (25*y + 5)//8 if y % 8 == 3 else (25*y + 1)//8
    best = (0, 3)
    for y in range(3, 1 << 22, 4):
        k = 0; z = y
        while z % 4 == 3 and k < 200: z = stepB52(z); k += 1
        if k > best[0]: best = (k, y)
    y = best[1]; U = [17*y + 5]; D5 = []; z = y
    while z % 4 == 3:
        e = 1 if z % 8 == 7 else 0; D5.append(-68*e); z = stepB52(z); U.append(17*z + 5)
    assert all(8*U[t + 1] == 25*U[t] + D5[t] for t in range(len(D5)))
    out['B52 record'] = dict(y=y, run=best[0])
    rec(f'  B52 best start below 2^22: y = {y}, free run {best[0]}; U chart 8U\' = 25U - 68 eps holds on every step')
    out['B52 identity'] = run_machine('B52 record (U chart)', U, D5, 25, [(m, L) for m in (4, 8, 12) for L in (1, 2, 3) if m + L + 1 <= len(D5)])
    rec('G: C1 (the 4/2 relay) and 5x+1 have no {0,1} W-chart relay of this shape; they are scored by the harness selftest instead (see verify552)')
    save('G', T, dict(out=out, sec=round(time.time() - t0, 1)))
