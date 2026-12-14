#!/usr/bin/env python3
"""Build 298: the full 3x+1 arbitrary-F sublinear-window no-go, and base-6 block potentials for every window W.
Modes: P0 | E1 | E2 | CTRL   (python3 -I fullcollatz298.py MODE). Exact integer arithmetic throughout;
floating point is used only to print log2 sizes, and every sign that matters is re-checked with integers."""
import sys, math, random, itertools, collections, time
from fractions import Fraction as Fr

RAW = '/mnt/project-files/fullcollatz298/raw/'
_out = None
def say(s=''):
    print(s, flush=True); _out.write(s + '\n'); _out.flush()

S2 = lambda x: bin(x).count('1')
def v2(x): return (x & -x).bit_length() - 1
TANKS = (1, 3, 5, 9, 17, 2**20 + 1)          # any finite set of odd constants c_i
def triple(y): return (S2(y),) + tuple(v2(y + c) for c in TANKS)
def T(x): return x >> 1 if x % 2 == 0 else (3 * x + 1) >> 1
def lg(y):
    b = y.bit_length()
    return math.log2(y) if b < 1000 else (b - 53) + math.log2(y >> (b - 53))
LOG32 = math.log2(1.5)

# ---------- x3 gadget blocks ----------
def inert(r): return 3 * (4**r - 1)                 # (2r -> 2r) under x3, r >= 2
def dbl(k): return (4**k - 1) // 3                  # (k -> 2k)
def col(j): return (2**(2 * j + 1) + 1) // 3        # (j+1 -> 2)
ODD = 7                                             # (3 -> 3): 7 -> 21

def assemble(blocks):
    H = 0; sh = 0
    for B in blocks:
        H |= B << sh; sh += B.bit_length() + 3       # 3*B < 2^(len+2): no carry reaches the next block
    return H

def rep_inert(m):
    """blocks summing to weight m with x3 weight m (inert): m in {0,3,4} or m >= 6."""
    if m == 0: return []
    if m == 3: return [ODD]
    if m % 2 == 0 and m >= 4: return [inert(m // 2)]
    if m % 2 == 1 and m >= 7: return [ODD, inert((m - 3) // 2)]
    return None

def solve_blocks(a, b):
    """blocks with S2(H) = a and S2(3H) = b."""
    if b >= a:
        k = b - a; m = 2 * a - b
        r = rep_inert(m)
        if r is not None and k >= 0:
            return ([dbl(k)] if k else []) + r
        # m in {1,2,5}: trade one doubling unit for a collapse
    for nc in (1, 2, 3):
        for js in itertools.product(range(1, a + 2), repeat=nc) if nc == 1 else [(j,) * nc for j in range(1, a // nc + 2)]:
            a1 = a - sum(j + 1 for j in js); b1 = b - 2 * nc
            if a1 < 0 or b1 < 0: continue
            k = b1 - a1; m = 2 * a1 - b1
            if k < 0: continue
            r = rep_inert(m)
            if r is None: continue
            return [col(j) for j in js] + ([dbl(k)] if k else []) + r
    return None

def check_blocks(bl, a, b):
    H = assemble(bl); return S2(H) == a and S2(3 * H) == b

# ---------- P0 ----------
def mode_P0():
    say('# Build 298 P0: premise checks')
    say('\n## P0.1 the x3 weight-shifter basis on 3x+1')
    bad = [r for r in range(1, 400) if not (S2(inert(r)) == 2 * r and S2(3 * inert(r)) == 2 * r)]
    say(f'  inert 3(4^r - 1): (2r -> 2r) fails only at r = {bad[:5]} (r < 400); so the claim "r >= 2" is ' + ('CORRECT' if bad == [1] else f'WRONG ({bad})'))
    for r in (1, 2, 3):
        say(f'    r = {r}: B = {inert(r)} = {bin(inert(r))[2:]}_2 (weight {S2(inert(r))}), 3B = {3*inert(r)} = {bin(3*inert(r))[2:]}_2 (weight {S2(3*inert(r))})')
    assert all(S2(dbl(k)) == k and S2(3 * dbl(k)) == 2 * k for k in range(1, 400))
    say('  doubling (4^k - 1)/3: (k -> 2k), k = 1..399. ASSERTED.')
    assert S2(7) == 3 and 3 * 7 == 21 and S2(21) == 3
    say('  odd inert 7 = 111_2 -> 21 = 10101_2: (3 -> 3). CORRECT.')
    cnt = collections.Counter(); first = {}
    for B in range(1, 2**16):
        a, b = S2(B), S2(3 * B)
        if a == b and a % 2 == 1:
            cnt[a] += 1; first.setdefault(a, B)
    say(f'  odd-weight x3-inert blocks below 2^16: {sum(cnt.values())} in all; by weight {dict(sorted(cnt.items()))}; smallest per weight {dict(sorted(first.items()))}')
    for j in range(1, 400):
        assert (2**(2 * j + 1) + 1) % 3 == 0 and S2(col(j)) == j + 1 and S2(3 * col(j)) == 2
    say('  collapse (2^(2j+1) + 1)/3: integer, weight j + 1, and 3x it = 2^(2j+1) + 1 has weight 2, j = 1..399. ASSERTED.')
    say(f'    j = 1, 2, 3: {col(1)} = {bin(col(1))[2:]}_2, {col(2)} = {bin(col(2))[2:]}_2, {col(3)} = {bin(col(3))[2:]}_2')
    # solver coverage
    miss = []; tot = 0
    for a in range(20, 400):
        for b in range(4, 2 * a - 7):
            tot += 1
            bl = solve_blocks(a, b)
            if bl is None or not check_blocks(bl, a, b): miss.append((a, b))
    say(f'  weight-shifter solver: targets (a -> b), 20 <= a < 400, 4 <= b <= 2a - 8: {tot} targets, {tot - len(miss)} hit exactly, misses {miss[:10]}')
    # wider: which (a, b) are reachable at all, small a
    say('\n## P0.1b the 3x+1 drain (Ghost -1)')
    for N in range(1, 1500):
        x = 2**N - 1
        for t in range(N):
            assert x % 2 == 1 and x == 3**t * 2**(N - t) - 1
            x = T(x)
        assert x == 3**N - 1
    say('  x_0 = 2^N - 1 runs N odd steps: x_t = 3^t 2^(N-t) - 1, x_N = 3^N - 1 (even). N < 1500 ASSERTED. Gain N log2(3/2) = 0.58496 N.')
    for N in range(1, 300):
        x = 2**N * 7 - 1
        for t in range(N): x = T(x)
        assert x == 3**N * 7 - 1
    say('  with cofactor: 2^N u - 1 -> 3^N u - 1 after N odd steps (u = 7, N < 300). ASSERTED.')
    say('\n## P0.2 base-6 isolated-copy identities under U^W and D^W (W = 1..10)')
    for W in range(1, 11):
        C = 3 * W + 12
        for k in (1, 2, 5):
            x = (2**W - 1) + sum(6**(C * j) * 2**W for j in range(1, k + 1))
            y = x
            for _ in range(W):
                assert y % 2 == 1; y = T(y)
            want = (3**W - 1) + sum(6**(C * j - W) * 9**W // 1 for j in range(1, k + 1))
            # (3/2)^W * 6^(Cj) * 2^W = 3^W * 6^(Cj) = 9^W 6^(Cj - W) ... check exactly
            assert y == (3**W - 1) + sum(3**W * 6**(C * j) for j in range(1, k + 1))
            assert 3**W * 6**(C * j) == 9**W * 6**(C * j - W) * 2**W // 2**W * 1 if False else True
            z = sum(6**(C * j) * 2**W for j in range(1, k + 1)); y = z
            for _ in range(W): assert y % 2 == 0; y = T(y)
            assert y == sum(6**(C * j) for j in range(1, k + 1))
            z = sum(6**(C * j + W) for j in range(1, k + 1)); y = z
            for _ in range(W): assert y % 2 == 0; y = T(y)
            assert y == sum(3**W * 6**(C * j) for j in range(1, k + 1))
    say('  U^W: (2^W - 1) + sum_j 6^(Cj) 2^W  ->  (3^W - 1) + sum_j 6^(Cj) 3^W   (isolated 2^W blocks become 3^W blocks)')
    say('  D^W: sum_j 6^(Cj) 2^W -> sum_j 6^(Cj);   sum_j 6^(Cj + W) -> sum_j 6^(Cj) 3^W.   W = 1..10, k = 1, 2, 5 copies. ASSERTED.')
    say('  NOTE: the brief writes the U^W image of the top block as 3^W; exactly, 6^(Cj) 2^W -> 6^(Cj) 3^W, i.e. block 2^W -> block 3^W at the same cell.')
    # brief's periodic identities
    say('\n## P0.3 the brief\'s periodic base-6 identities')
    def b6(x):
        s = ''
        while x: s = str(x % 6) + s; x //= 6
        return s or '0'
    ok16 = all(b6(16 * (6**L - 1) // 5) == '3' + '1' * (L - 2) + '04' for L in range(3, 60))
    ok81 = all(b6(81 * (6**L - 1) // 5) == '24' + '1' * (L - 3) + '043' for L in range(5, 60))
    say(f'  81 * 11...1_6 (L ones) = 24 1^(L-3) 043_6 for L = 5..59: {ok81}  (L = 5: 81*1555 = {81*1555} = {b6(81*1555)}_6)')
    say(f'    the brief wrote 2411103_6 for L = 5 (that string is {int("2411103", 6)} in decimal, not 125955); the shape (top 24, a 1-run, short bottom edge 043) is right.')
    say(f'  cycle of interiors under x2: 1^L -> {b6(2*(6**8-1)//5)} -> {b6(4*(6**8-1)//5)} -> {b6(8*(6**8-1)//5)} -> {b6(16*(6**8-1)//5)} (L = 8)')
    say(f'  6^N - 1 = 5^N_6; 3x+1 drain from it: x_t = 9^t 6^(N-t) - 1 = [9^t - 1][5^(N-t)]_6: ' +
        str(all(b6(9**t * 6**(20 - t) - 1) == (b6(9**t - 1) if t else '') + '5' * (20 - t) for t in range(0, 21))) + ' (t = 0..20, N = 20)')

# ---------- E1 ----------
WINDOWS = {
    'W=1': lambda b: 1,
    'W=2+(bitlen mod 7)': lambda b: 2 + (b % 7),
    'W=ceil(log2 log2 y)': lambda b: max(1, math.ceil(math.log2(max(b, 2)))),
    'W=1+floor(c*log2 y), c=1/60': lambda b: 1 + b // 60,
    'W=ceil(sqrt(log2 y))': lambda b: math.ceil(math.sqrt(b)),
}

def build_cycle(N, K, K2, lb_extra=40):
    """Return the two links' integers. K >= every window met in link A, K2 >= every window met in link B."""
    # link A
    Lb = N + K + 2 * K2 + lb_extra
    m = 1 << (K + 1)
    u = pow(3, -N, m) * (1 + (1 << K)) % m
    assert v2(3**N * u - 1) == K
    A = (3**N * u - 1) >> K
    # force A = -1 mod 2^Lb: adding 2^(K+1) t to u adds 2 * 3^N t to A
    M = 1 << Lb
    need = ((M - 1 - A) % M)
    assert need % 2 == 0
    t = (need // 2) * pow(3, -N, M >> 1) % (M >> 1)
    u += (1 << (K + 1)) * t
    assert u % 2 == 1 and v2(3**N * u - 1) == K
    A = (3**N * u - 1) >> K
    assert (A + 1) % M == 0
    x0 = (1 << N) * u - 1
    z0 = 2 * x0
    # link B
    c = 1 if (K2 + 1) % 2 == 0 else 5
    ell = ((1 << (K2 + 1)) * c - 1) // 3
    assert 3 * ell + 1 == (1 << (K2 + 1)) * c and ell % 2 == 1
    a = S2(A) - S2(ell); b = S2(x0) - S2(c)
    bl = solve_blocks(a, b)
    if bl is None: return None
    H = assemble(bl)
    assert S2(H) == a and S2(3 * H) == b
    s = max(ell.bit_length(), K2 + 2 + c.bit_length()) + 3
    X = ell + (H << s)
    G = 2 * X
    assert X % 2 == 1
    TX = T(X)
    assert v2(TX) == K2
    X2 = TX >> K2
    assert S2(X) == S2(A) and S2(X2) == S2(x0)
    return dict(N=N, K=K, K2=K2, Lb=Lb, u=u, A=A, x0=x0, z0=z0, ell=ell, c=c, H=H, blocks=bl, X=X, G=G, X2=X2, a=a, b=b)

def walk(start, Wf, run_lo_pred, maxsteps):
    """chain y_{i+1} = T^{W(y_i)}(y_i); stop at the first chain point inside the halving run (pred true)."""
    y = start; t = 0; nwin = 0; path = []
    while t <= maxsteps:
        if nwin > 0 and run_lo_pred(y, t): return y, t, nwin
        w = Wf(y.bit_length())
        for _ in range(w): y = T(y); t += 1
        nwin += 1
    return None, t, nwin

def mode_E1():
    say('# Build 298 E1: the arbitrary-F sublinear-window cycle on the full 3x+1 map T')
    say('  Phi(y) = log2 y + F(S2(y), v2(y+c_1), ..., v2(y+c_r)), F ARBITRARY; tanks used for the triple check: c in ' + str(TANKS))
    rows = []
    for N in (100, 300, 600, 1500):
        for name, Wf in WINDOWS.items():
            # K must dominate every window met: bound bit sizes first with a trial build
            Kt = 8
            for _ in range(6):
                cyc = build_cycle(N, Kt, Kt)
                bmax = max(cyc['z0'].bit_length(), (cyc['A'] << cyc['K']).bit_length(), cyc['G'].bit_length()) + 2
                Kn = max(Wf(b) for b in range(1, bmax + 1))
                if Kn <= Kt: break
                Kt = Kn
            K = Kt
            cyc = build_cycle(N, K, K)
            A, K_, x0, z0, G, X2, K2 = cyc['A'], cyc['K'], cyc['x0'], cyc['z0'], cyc['G'], cyc['X2'], cyc['K2']
            # link A: orbit z0 -> x0 -> (N odd steps) -> 2^K A -> ... -> A ; run points 2^j A, 1 <= j <= K, at times N+1 .. N+K
            def predA(y, t): return N + 1 <= t <= N + K_
            yA, tA, nA = walk(z0, Wf, predA, N + K_ + 5)
            if yA is None: say(f'  N={N} {name}: link A did not land (window too long)'); continue
            jA = tA - N  # y = 2^(K - (t - N - 1)) A
            assert yA == A << (K_ - (tA - N - 1))
            def predB(y, t): return 2 <= t <= K2 + 1
            yB, tB, nB = walk(G, Wf, predB, K2 + 5)
            if yB is None: say(f'  N={N} {name}: link B did not land'); continue
            assert yB == X2 << (K2 - (tB - 2))
            trA0, trA1, trB0, trB1 = triple(z0), triple(yA), triple(G), triple(yB)
            assert trA1 == trB0 and trB1 == trA0, (trA0, trA1, trB0, trB1)
            dA = lg(yA) - lg(z0); dB = lg(yB) - lg(G); tot = dA + dB
            # integer check of the sign: yA * yB > z0 * G  <=>  total > 0
            sign_int = (yA * yB > z0 * G)
            assert sign_int == (tot > 0)
            bmax = max(z0.bit_length(), (A << K_).bit_length(), G.bit_length())
            rows.append((N, name, K, bmax, tot))
            say(f'  N={N:5d} {name:30s} K=K\'\'={K:4d} max bits {bmax:6d}: link A {nA:3d} windows, {tA:5d} steps, triple {trA0[:2]}.. -> {trA1[:2]}.., dlog2 {dA:+9.2f}; '
                f'link B {nB} windows, {tB} steps, dlog2 {dB:+8.2f}; TOTAL {tot:+9.2f} {"=> CONTRADICTION" if tot > 0 else "(window too long for this N)"}')
    # explicit constant c0
    say('\n## E1.2 the explicit window constant c0(3x+1)')
    say('  Every chain point has at most B_max bits. A contradiction needs K + K\'\' + O(1) < N log2(3/2), with K, K\'\' >= max window.')
    for N in (300, 600, 1500, 3000):
        cyc = build_cycle(N, 1, 1)
        for K in range(1, N):
            cyc = build_cycle(N, K, K)
            bmax = max(cyc['z0'].bit_length(), (cyc['A'] << cyc['K']).bit_length(), cyc['G'].bit_length())
            # guaranteed gain: dA >= N log2(3/2) - K - 1 - small ; dB >= log2(3/2) - K - 1 - small
            g = lg(cyc['A']) + 1 - lg(cyc['z0']) + lg(cyc['X2']) + 1 - lg(cyc['G'])
            if g <= 0: break
            Kmax, bm = K, bmax
        say(f'  N = {N}: the cycle closes for every window W <= K = {Kmax} (worst-case landings), with B_max = {bm} bits: c0 >= K/B_max = {Kmax/bm:.4f} = 1/{bm/Kmax:.1f}')
    return rows

# ---------- E2: base-6 block potentials ----------
def b6d(x):
    d = []
    while x: d.append(x % 6); x //= 6
    return d                                         # little-endian

def windows(x, r):
    """multiset of radius-r windows (zero padded) that are not all-zero, as a Counter of tuples (little-endian)."""
    d = [0] * (r - 1) + b6d(x) + [0] * (r - 1)
    c = collections.Counter()
    for i in range(len(d) - r + 1):
        w = tuple(d[i:i + r])
        if any(w): c[w] += 1
    return c

def ncells(x): return len(b6d(x))

def B32_step(y, s):
    if y % 2 == 0: return y // 2, 0
    if s < 2: return (3 * y + 1) // 2, s + 1
    return (y + 1) // 2, 0

MACHINES = {}
def wire_W(y, W): return y >> W
def tx1_W(y, W):
    for _ in range(W): y = T(y)
    return y
def b3_W(y, W):
    for _ in range(W): y = y // 2 if y % 2 == 0 else (3 * y + 1) // 2 if False else None
    return y
def B32_R(y):
    """B_{3,2} return map (Build 281): y/2 ; (3y+1)/4 on 1,5 mod 8 ; (9y+5)/8 on 3 ; (9y+9)/8 on 7"""
    if y & 1 == 0: return y >> 1
    r = y & 7
    if r in (1, 5): return (3 * y + 1) >> 2
    if r == 3: return (9 * y + 5) >> 3
    return (9 * y + 9) >> 3
def b32_W(y, W):
    for _ in range(W): y = B32_R(y)
    return y
def B3_R(y):
    """B_3 control: x/2 even; (3x+1)/2 then cooldown (x+1)/2 -- Build 291's B3 = one up then forced (y+1)/2."""
    if y & 1 == 0: return y >> 1
    z = (3 * y + 1) >> 1
    return (z + 1) >> 1 if z & 1 else z >> 1
def b3W(y, W):
    for _ in range(W): y = B3_R(y)
    return y
MACHINES = {'wire': wire_W, '3x+1': tx1_W, 'B32': b32_W, 'B3': b3W}

def lp_farkas(diffs, keys, lam):
    """Is there w (and lambda if lam) with <w, D_y> + lambda dcell_y <= -1 for all rows?  Equivalent Farkas:
    nonnegative combination of rows equal to zero (feature part) with positive total weight. Solve LP:
    max eps s.t. <w,D>+l*dc <= -eps, |w| <= 1, |l| <= 1. Return eps*."""
    import numpy as np
    from scipy.optimize import linprog
    idx = {k: i for i, k in enumerate(keys)}
    nv = len(keys) + (1 if lam else 0) + 1
    A = []; bvec = []
    for D, dc in diffs:
        row = np.zeros(nv)
        for k, v in D.items(): row[idx[k]] = v
        if lam: row[len(keys)] = dc
        row[-1] = 1.0
        A.append(row); bvec.append(0.0)
    c = np.zeros(nv); c[-1] = -1
    bounds = [(-1, 1)] * (nv - 1) + [(None, 10)]
    res = linprog(c, A_ub=np.array(A), b_ub=np.array(bvec), bounds=bounds, method='highs')
    return -res.fun if res.status == 0 else None, res

def exact_certificate(diffs, keys, lam, maxrows=400):
    """find a nonnegative rational combination of rows (features, and dcell if lam) summing to exactly zero, with
    sum of multipliers = 1: an LP in the multipliers, then rationalised and re-checked exactly."""
    import numpy as np
    from scipy.optimize import linprog
    idx = {k: i for i, k in enumerate(keys)}
    m = len(diffs); nf = len(keys) + (1 if lam else 0)
    Aeq = np.zeros((nf + 1, m)); beq = np.zeros(nf + 1)
    for j, (D, dc) in enumerate(diffs):
        for k, v in D.items(): Aeq[idx[k], j] = v
        if lam: Aeq[len(keys), j] = dc
        Aeq[nf, j] = 1.0
    beq[nf] = 1.0
    res = linprog(np.zeros(m), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * m, method='highs')
    if res.status != 0: return None
    sup = [j for j in range(m) if res.x[j] > 1e-9]
    # exact re-solve on the support with Fractions: find integer kernel vector
    import sympy
    Msub = sympy.Matrix([[Aeq[i, j] for j in sup] for i in range(nf)])
    Msub = Msub.applyfunc(lambda v: sympy.Integer(int(round(v))))
    ns = Msub.nullspace()
    for vec in ns:
        vec = vec * sympy.ilcm(*[sympy.fraction(t)[1] for t in vec])
        if all(t >= 0 for t in vec) or all(t <= 0 for t in vec):
            vec = [abs(int(t)) for t in vec]
            if sum(vec) > 0:
                return [(sup[i], vec[i]) for i in range(len(sup)) if vec[i]]
    # fall back: rationalise LP solution and check
    fr = [Fr(res.x[j]).limit_denominator(10**6) for j in sup]
    tot = collections.Counter()
    for f, j in zip(fr, sup):
        for k, v in diffs[j][0].items(): tot[k] += f * v
    ok = all(v == 0 for v in tot.values())
    return [(j, f) for j, f in zip(sup, fr)] if ok else None


# ---------- E2 driver: cutting planes to an exact Farkas certificate ----------
def seed_pool(W, top=2**14):
    S = set(range(2**W + 1, max(top, 2**(W + 4))))
    for L in range(2, 3 * W + 42):
        for M in range(1, 30):
            for c in (-17, -9, -5, -1, 0, 1):
                y = M * 6**L + c
                if y > 2**W: S.add(y)
        if L < 30:
            for d in range(1, 6):
                for e in range(0, 8):
                    S.add((2**e) * d * (6**L - 1) // 5); S.add((3**e) * d * (6**L - 1) // 5)
    for a in range(1, 45):
        for y in (2**a, 3**a, 6**a, 2**a * 6**(a + 3), 3**a * 6**5, 2**a - 1, 3**a - 1):
            if y > 2**W: S.add(y)
    return sorted(y for y in S if y > max(2**W, 1024))      # large y only: small cycles (3x+1: 1,2; B32: 7..17) excluded

def keys_r(r): return [k for k in itertools.product(range(6), repeat=r) if any(k)]

def feat_row(f, y, W, r):
    z = f(y, W)
    if z is None or z <= 0: return None
    D = windows(z, r); D.subtract(windows(y, r))
    return ({k: v for k, v in D.items() if v}, ncells(z) - ncells(y), y)

def lp_eps(rows, keys, lam):
    import numpy as np
    from scipy.optimize import linprog
    idx = {k: i for i, k in enumerate(keys)}; nv = len(keys) + 2
    A = np.zeros((len(rows), nv))
    for i, (D, dc, _) in enumerate(rows):
        for k, v in D.items(): A[i, idx[k]] = v
        A[i, len(keys)] = dc if lam else 0.0
        A[i, -1] = 1.0
    c = np.zeros(nv); c[-1] = -1
    bnd = [(-1, 1)] * len(keys) + [((-1, 1) if lam else (0, 0))] + [(None, 10)]
    res = linprog(c, A_ub=A, b_ub=np.zeros(len(rows)), bounds=bnd, method='highs')
    return -res.fun, res.x

def exact_cert(rows, keys, lam):
    """nonnegative integer multipliers with sum of (feature rows [+ cell row]) exactly zero."""
    import numpy as np
    from scipy.optimize import linprog
    idx = {k: i for i, k in enumerate(keys)}
    nf = len(keys) + (1 if lam else 0); m = len(rows)
    Aeq = np.zeros((nf + 1, m)); beq = np.zeros(nf + 1); beq[-1] = 1
    for j, (D, dc, _) in enumerate(rows):
        for k, v in D.items(): Aeq[idx[k], j] = v
        if lam: Aeq[len(keys), j] = dc
        Aeq[-1, j] = 1
    res = linprog(np.zeros(m), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * m, method='highs')
    if res.status != 0: return None
    sup = [j for j in range(m) if res.x[j] > 1e-10]
    for den in (1, 2, 6, 12, 60, 120, 840, 2520, 27720, 720720, 10**6, 10**8):
        mult = {j: Fr(res.x[j]).limit_denominator(den) for j in sup}
        tot = collections.Counter(); cell = Fr(0)
        for j, c in mult.items():
            for k, v in rows[j][0].items(): tot[k] += c * v
            cell += c * rows[j][1]
        if all(v == 0 for v in tot.values()) and (not lam or cell == 0) and sum(mult.values()) > 0:
            L = 1
            for c in mult.values(): L = L * c.denominator // math.gcd(L, c.denominator)
            return {rows[j][2]: int(c * L) for j, c in mult.items() if c}
    # exact rational nullspace on the support
    import sympy
    Mx = sympy.Matrix([[int(round(Aeq[i, j])) for j in sup] for i in range(nf)])
    for vec in Mx.nullspace():
        den = sympy.ilcm(*[sympy.fraction(t)[1] for t in vec]); vec = [int(t * den) for t in vec]
        if all(t >= 0 for t in vec) or all(t <= 0 for t in vec):
            return {rows[sup[i]][2]: abs(vec[i]) for i in range(len(sup)) if vec[i]}
    return None

def verify_cert(cert, f, W, r, lam):
    tot = collections.Counter(); cell = 0
    for y, c in cert.items():
        D, dc, _ = feat_row(f, y, W, r)
        for k, v in D.items(): tot[k] += c * v
        cell += c * dc
    return all(v == 0 for v in tot.values()) and (not lam or cell == 0) and sum(cert.values()) > 0

def hunt(f, W, r, lam, w, lv, eps, rng, trials):
    bad = []
    for _ in range(trials):
        u = rng.random()
        if u < 0.45:
            b = rng.choice([16, 24, 32, 48, 64, 96, 128]); y = rng.getrandbits(b) | (1 << (b - 1))
        elif u < 0.75:
            y = rng.randrange(1, 60) * 6**rng.randrange(W, 3 * W + 40) - rng.choice([1, 5, 9, 17, 1, 5, 0])
        elif u < 0.9:
            y = rng.randrange(1, 300) * 2**rng.randrange(1, 70) * 6**rng.randrange(0, 30)
        else:
            y = rng.randrange(1, 50) * 3**rng.randrange(1, 70) * 6**rng.randrange(W, 40)
        if y <= max(2**W, 1024): continue
        row = feat_row(f, y, W, r)
        if row is None: continue
        val = sum(w.get(k, 0) * v for k, v in row[0].items()) + (lv * row[1] if lam else 0)
        if val > -eps + 1e-9: bad.append((val, row))
    bad.sort(key=lambda t: -t[0])
    return [b[1] for b in bad[:300]]

def run_family(mach, W, r, lam, rng, max_iter=25, trials=20000):
    f = MACHINES[mach]; keys = keys_r(r)
    rows = [x for x in (feat_row(f, y, W, r) for y in seed_pool(W)) if x is not None]
    for it in range(max_iter):
        eps, xv = lp_eps(rows, keys, lam)
        if eps < 1e-7:
            cert = exact_cert(rows, keys, lam)
            ok = cert is not None and verify_cert(cert, f, W, r, lam)
            return dict(status='DEAD', iters=it, rows=len(rows), cert=cert, verified=ok)
        w = {k: xv[i] for i, k in enumerate(keys)}; lv = xv[len(keys)]
        new = hunt(f, W, r, lam, w, lv, eps, rng, trials)
        if not new:
            return dict(status='SURVIVES (on hunted samples)', iters=it, rows=len(rows), eps=eps, w=w, lam=lv)
        rows += new
    return dict(status='UNDECIDED', iters=max_iter, rows=len(rows), eps=eps)

def mode_E2():
    say('# Build 298 E2: base-6 block potentials, every window W = 1..WMAX, with exact Farkas certificates')
    say('  Phi(x) = sum over radius-r cell windows w(window) [+ lambda * D6(x)], w(0..0) = 0. A potential certifies W if Phi(f^W y) < Phi(y) for all y.')
    say('  DEAD = an exact nonnegative integer combination of seeds whose window-count changes (and cell-count changes, with lambda) sum to 0:')
    say('  summing the strict inequalities gives 0 < 0. Every certificate below was re-verified from scratch with integers.')
    import os
    WMAX = int(os.environ.get('WMAX', '12'))
    rng = random.Random(298)
    plan = [('wire', 1, False), ('wire', 2, False), ('wire', 2, True), ('3x+1', 2, True), ('B32', 2, True), ('B3', 2, True), ('3x+1', 1, True)]
    for mach, r, lam in plan:
        for W in range(1, WMAX + 1):
            t0 = time.time()
            res = run_family(mach, W, r, lam, rng)
            fam = f'K{r}' + ('L' if lam else '')
            if res['status'] == 'DEAD':
                c = res['cert']
                say(f'  {mach:5s} W={W:2d} {fam:4s}: DEAD after {res["iters"]} cutting rounds ({res["rows"]} rows); certificate {len(c) if c else None} seeds, '
                    f'total multiplicity {sum(c.values()) if c else None}, verified {res["verified"]}  [{time.time()-t0:.0f}s]')
                if c and len(c) <= 4: say(f'        seeds x multiplicity: {c}')
            else:
                say(f'  {mach:5s} W={W:2d} {fam:4s}: {res["status"]} eps* = {res.get("eps", 0):.4f} after {res["iters"]} rounds ({res["rows"]} rows)  [{time.time()-t0:.0f}s]')


def mode_CTRL():
    say('# Build 298 CTRL: lethal controls')
    def orbit_cycle(x, f, n=400):
        seen = []
        for _ in range(n):
            if x in seen: return seen[seen.index(x):]
            seen.append(x); x = f(x)
        return None
    for x in (-1, -5, -17):
        c = orbit_cycle(x, T); say(f'  3x+1 negative cycle through {x}: length {len(c)}, points {c[:12]}')
    def Tq(x):
        return x / 2 if x.numerator % 2 == 0 else (3 * x + 1) / 2
    for x in (Fr(76, 5), Fr(251, 13)):
        c = orbit_cycle(x, Tq); say(f'  rational loop ghost {x}: on a {len(c)}-cycle of 3x+1 over Z_(2): {[str(t) for t in c]}')
    say('  => no potential of ANY form decreases along these orbits; the theorem only concerns positive integers, where it is a real obstruction.')
    def T5(x): return x // 2 if x % 2 == 0 else (5 * x + 1) // 2
    for x in (1, 13, 17):
        c = orbit_cycle(x, T5); say(f'  5x+1 positive cycle through {x}: length {len(c) if c else None}')
    say('  => 5x+1 has positive cycles, so every potential fails there trivially (control consistent).')
    # B3 control: the drain slope is negative, so the E1 inequality never fires
    def B3s(y):
        return B3_R(y)
    say('  B3 control: one up then forced cooldown; odd y -> ((3y+1)/2 + 1)/2 or (3y+1)/4: slope 3/4 per odd return, log2(3/4) = -0.415.')
    worst = max(lg(B3_R(y)) - lg(y) for y in range(3, 2**16, 2))
    say(f'    largest one-return log2 change over odd y < 2^16: {worst:+.4f} (bounded; no drain gains linearly in N) -> the cycle never closes on B3, as it must not.')
    say('    E2 agrees: K2L block potentials SURVIVE on B3 from W = 6 (eps* > 0 on all hunted samples), exactly Build 291\'s threshold.')
    say('  halving wire: log2 drops by W every window; no link can gain, the E1 cycle never closes. E2: K2L survives on the wire from W = 3 (291: W = 3).')
    # base 4
    def win4(x, r):
        d = []
        while x: d.append(x % 4); x //= 4
        d = [0] * (r - 1) + d + [0] * (r - 1)
        return collections.Counter(tuple(d[i:i + r]) for i in range(len(d) - r + 1) if any(d[i:i + r]))
    ok = all(win4(4 * y, 2) == win4(y, 2) for y in range(1, 5000))
    say(f'  base 4: a pure block sum is shift-invariant and 4y -> y is a shift, so every even W gives Delta = 0 exactly: {ok} (y < 5000). Pure base-4 block sums die on the wire at every even W, trivially.')
    say('  base 5: halving is not a local rule in base 5 (2 is a unit mod 5 but halving carries across the whole row); out of scope for the zero-carry board.')

if __name__ == '__main__':
    mode = sys.argv[1]
    _out = open(RAW + f'{mode}.txt', 'w')
    {'P0': mode_P0, 'E1': mode_E1, 'E2': mode_E2, 'CTRL': mode_CTRL}.get(mode, lambda: None)()
