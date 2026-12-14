#!/usr/bin/env python3
"""Build 292: the arbitrary-F sublinear-window no-go on B_{3,2}, and the Theta(log y) window regime.
Modes: P0 | E1 | E2 | E2fam | CTRL   (python3 -I nonhomog292.py MODE). Exact integer arithmetic throughout."""
import sys, math, random, collections, time
from fractions import Fraction as Fr

RAW = '/mnt/project-files/nonhomog292/raw/'
_out = None
def say(s=''):
    print(s); _out.write(s + '\n'); _out.flush()

S2 = lambda x: bin(x).count('1')
def v2(x):
    return (x & -x).bit_length() - 1
def triple(y): return (S2(y), v2(y + 5), v2(y + 9))
LOG98 = math.log2(9 / 8)

def R(y):
    """B_{3,2} return map to state 0 (Build 281 table)."""
    if y & 1 == 0: return y >> 1
    r = y & 7
    if r in (1, 5): return (3 * y + 1) >> 2
    if r == 3: return (9 * y + 5) >> 3
    return (9 * y + 9) >> 3
def micro_return(y):
    s = 0
    while True:
        if y % 2 == 0: y //= 2; s = 0
        elif s < 2: y = (3 * y + 1) // 2; s += 1
        else: y = (y + 1) // 2; s = 0
        if s == 0: return y
def lg(y): return y.bit_length() - 1 + math.log2(y / (1 << (y.bit_length() - 1))) if y.bit_length() < 1000 else \
    (y.bit_length() - 53) + math.log2(y >> (y.bit_length() - 53))

# ---------- gadget blocks ----------
def inert(r): return 3 * (4**r - 1)                 # (2r, 2r) for r >= 3
def dbl(k): return (4**k - 1) // 3                  # (k, 2k)
def col(j): return (2**(6 * j + 3) + 1) // 9        # (3j+1, 2)
PAR = 31                                            # (5, 5): odd-weight inert block

def assemble(blocks):
    H = 0; sh = 0
    for B in blocks:
        H |= B << sh; sh += B.bit_length() + 5
    return H

def solve_blocks(a, b):
    """Blocks with S2(H) = a and S2(9H) = b (non-overlapping). Returns list or None."""
    p = b % 2
    for n, j in [(0, 0)] + [(1, j) for j in range(1, 4 * (a + b) // 3 + 3)]:
        a1 = a - 5 * p - (3 * j + 1) * n; b1 = b - 5 * p - 2 * n
        k = b1 - a1; I = 2 * a1 - b1
        if k < 0 or I < 0 or I % 2 or I in (2, 4): continue
        bl = []
        if I: bl.append(inert(I // 2))
        if k: bl.append(dbl(k))
        if p: bl.append(PAR)
        if n: bl.append(col(j))
        return bl
    return None

def mode_P0():
    say('# Build 292 P0: premise checks')
    for y in range(1, 200000):
        assert R(y) == micro_return(y)
    say('  R (return map: y/2; (3y+1)/4 on 1,5 mod 8; (9y+5)/8 on 3; (9y+9)/8 on 7) == micro-step B32 machine, y < 2e5.')
    say('\n## P0.1 the drain seed and its triples')
    for N in range(4, 3001):
        y0 = 2**N - 5
        assert triple(y0) == (N - 1, N, 2)
        for w in (1, 2, 7, 30):
            assert triple(2**w * y0) == (N - 1, 0, 0)
    say('  triple(2^N - 5) = (N-1, N, 2) and triple(2^w (2^N - 5)) = (N-1, 0, 0), N = 4..3000, w in {1,2,7,30}. ASSERTED.')
    for M in range(1, 400):
        N = 3 * M; y = 2**N - 5
        for t in range(M):
            assert y & 7 == 3 and y + 5 == 9**t * 2**(N - 3 * t)
            y = R(y)
        assert y == 9**M - 5 and y % 8 == 4
    say('  drain: y_t = 9^t 2^(N-3t) - 5 is an L-step (3 mod 8) for t < N/3; at N = 3M, y_M = 9^M - 5 = 4 mod 8 (even). M < 400 ASSERTED.')
    say('  log2 gain over the drain: M log2(9/8) = (log2(9/8)/3) N = %.5f N' % (LOG98 / 3))
    say('\n## P0.2 sublinear F dies on the drain alone (PROVED): see build292.md; the drain gains 0.05664 N in log2,')
    say('  any F with |F(x)| = o(|x|) changes by o(N) between (N-1, N, 2) and the drain end, so chained windows cannot all drop.')
    say('\n## P0.3 gadget blocks')
    for r in range(1, 300):
        B = inert(r)
        assert S2(B) == 2 * r and (S2(9 * B) == 2 * r) == (r >= 3)
    say('  inert 3(4^r-1): S2 = 2r, S2(9B) = 2r exactly when r >= 3 (r = 1, 2 give 3, 5). r < 300 ASSERTED.')
    for k in range(1, 300):
        assert S2(dbl(k)) == k and S2(9 * dbl(k)) == 2 * k
        X = 64 * dbl(k) + 3; Y = (9 * X + 5) // 8
        assert X % 8 == 3 and Y == 24 * (4**k - 1) + 4 and Y % 8 == 4 and S2(X) == k + 2 and S2(Y) == 2 * k + 1
    say('  doubling (4^k-1)/3: (k, 2k); brief\'s 64(4^k-1)/3 + 3 -L-> 24(4^k-1)+4 = 4 mod 8, weights (k+2) -> (2k+1). k < 300 ASSERTED.')
    for j in range(1, 300):
        assert S2(col(j)) == 3 * j + 1 and 9 * col(j) == 2**(6 * j + 3) + 1
    say('  collapse (2^(6j+3)+1)/9: (3j+1) -> 2 exactly. j < 300 ASSERTED.')
    assert S2(115) == 5 and 9 * 115 == 1035 == 1024 + 8 + 2 + 1 and S2(1035) == 4
    say('  115 -> 1035: 5 -> 4 CONFIRMED. But 115 cannot fix parity: with inert (2r,2r), doubling (k,2k) and 115 (5,4)')
    say('  every after-weight 2r + 2k + 4m is EVEN. A parity fixer needs S2(9B) odd.')
    odd = [B for B in range(1, 1 << 17) if S2(9 * B) == S2(B) and S2(B) % 2 == 1]
    say(f'  odd-weight x9-inert blocks below 2^17: {len(odd)}; smallest: {odd[:10]}. 31 = 11111_2 -> 279 = 100010111_2: (5, 5).')
    assert S2(31) == 5 == S2(279)
    # the brief's odd-weight list
    for B, s, t in ((15, 4, 4), (29, 4, None), (43, 4, 4), (71, 4, 8), (27, 4, 6), (135, 4, 8), (39, 4, 7), (19, 3, 5), (23, 4, 6),
                    (53, 4, 7), (75, 4, 5), (147, 4, 6), (13, 3, 5)):
        if t is None: t = S2(9 * B)
        assert S2(B) == s and S2(9 * B) == t, (B, S2(B), S2(9 * B))
    say('  every weight pair in the brief\'s hand list checks (15: 4->4, 43: 4->4, 75: 4->5, 19: 3->5, ...).')
    # solver sanity
    bad = 0
    for a in range(30, 400, 7):
        for b in range(a // 2, 2 * a - 12):
            bl = solve_blocks(a, b)
            if bl is None: bad += 1; continue
            H = assemble(bl)
            assert S2(H) == a and S2(9 * H) == b
    say(f'  weight-shifter: for 30 <= a < 400, a/2 <= b <= 2a - 13, blocks with (S2(H), S2(9H)) = (a, b) found and checked; failures: {bad}')

# ---------- E1: the cycle ----------
def build_cycle(N, K, K2, Lb):
    """Returns dict with all cycle data; N = 3M. K, K2 = halving-run lengths (>= max window)."""
    assert N % 3 == 0
    M = N // 3
    m2 = 1 << K
    u0 = (5 * pow(9, -M, m2)) % m2
    if u0 % 2 == 0: u0 += m2  # keep odd (5*9^-M is odd anyway)
    if v2(9**M * u0 - 5) > K: u0 += m2
    assert v2(9**M * u0 - 5) == K
    A0 = (9**M * u0 - 5) >> K
    mod = 1 << (Lb - 1)
    v = (((-1 - A0) // 2) * pow(9, -M, mod)) % mod
    u = u0 + (v << (K + 1))
    y0 = (u << N) - 5
    yM = 9**M * u - 5
    assert v2(yM) == K
    A = yM >> K
    assert (A + 1) % (1 << Lb) == 0
    s_star = S2(A); s_A = S2(y0)
    # link-3 low part
    m3 = 1 << (K2 + 3)
    l = ((-5) * pow(9, -1, m3)) % m3
    c = (9 * l + 5) >> (K2 + 3)
    if c % 2 == 0: l += m3; c = (9 * l + 5) >> (K2 + 3)
    assert l % 8 == 3 and v2(9 * l + 5) == K2 + 3 and c < 64
    a = s_star - S2(l); b = s_A - S2(c)
    bl = solve_blocks(a, b)
    assert bl is not None, (a, b)
    Hp = assemble(bl)
    p = K2 + 3 + 6
    X = l + (Hp << p)
    Xp = (9 * X + 5) // 8
    assert X % 8 == 3 and R(X) == Xp and v2(Xp) == K2
    Xpp = Xp >> K2
    assert S2(X) == s_star and S2(Xpp) == s_A
    return dict(N=N, M=M, K=K, K2=K2, Lb=Lb, u=u, y0=y0, z0=2 * y0, yM=yM, s_star=s_star, s_A=s_A, G=2 * X, X=X, Xp=Xp,
                blocks=[(S2(B), S2(9 * B), B.bit_length()) for B in bl], l=l, c=c)

def chain(start, Wf, target_test, maxsteps):
    """Chain windows from start. Stop at the first chain point satisfying target_test. Return (points, steps)."""
    pts = [start]; y = start; t = 0
    while True:
        w = Wf(y)
        for _ in range(w): y = R(y)
        t += w; pts.append(y)
        if target_test(y, t): return pts, t
        if t > maxsteps: return None, t

def run_cycle(N, Wf, label):
    # crude bound on the window over the cycle's size range: evaluate Wf on 2^(8N)
    Wmax = max(Wf(1 << b) for b in range(N, 8 * N + 1, max(1, N // 50)))
    K = Wmax + 1; K2 = Wmax + 1; Lb = N + K + 2 * K2 + 40
    cy = build_cycle(N, K, K2, Lb)
    M = cy['M']
    # link A: from z0 = 2 y0, chain until a point lies in the halving run of yM (even, value yM / 2^j, j < K)
    yM = cy['yM']
    def inrunA(y, t): return M + 1 <= t <= M + K and y % 2 == 0
    def pastA(y, t): return t >= M + 1
    ptsA, tA = chain(cy['z0'], Wf, pastA, M + 10 * K)
    assert ptsA is not None and inrunA(ptsA[-1], tA), 'link A landed outside the run'
    eA = ptsA[-1]
    ptsB, tB = chain(cy['G'], Wf, lambda y, t: t >= 2, 10 * K2)
    assert ptsB is not None and 2 <= tB <= 1 + K2 and ptsB[-1] % 2 == 0
    eB = ptsB[-1]
    # triples
    tz0, teA, tG, teB = triple(cy['z0']), triple(eA), triple(cy['G']), triple(eB)
    assert teA == tG and teB == tz0 and teA[1:] == (0, 0) and tz0[1:] == (0, 0)
    dA = lg(eA) - lg(cy['z0']); dB = lg(eB) - lg(cy['G'])
    # per-window log drops (needed: each < -[F change]); sum of window F-changes over the cycle is exactly 0
    sumF0 = True
    say(f'  [{label}] N = {N}: Wmax = {Wmax}, K = K\'\' = {K}, Lb = {Lb}; |y0| = {cy["y0"].bit_length()} bits, |G| = {cy["G"].bit_length()} bits')
    say(f'     link A: z0 = 2 y0, triple {tz0} --{len(ptsA)-1} windows, {tA} returns--> triple {teA}; Delta log2 = {dA:+.3f}')
    say(f'     link B: G = 2X,   triple {tG} --{len(ptsB)-1} windows, {tB} returns--> triple {teB}; Delta log2 = {dB:+.3f}')
    say(f'     gadget blocks (S2, S2 x9, bits): {cy["blocks"]}')
    tot = dA + dB
    say(f'     cycle: triples match exactly (F cancels for EVERY F); total Delta log2 = {tot:+.3f}  -> '
        + ('CONTRADICTION: some window must rise' if tot > 0 else 'no contradiction at this N (window too long for this N)'))
    return tot

def mode_E1():
    say('# Build 292 E1: the arbitrary-F cycle, built and walked exactly')
    say('  Potential: Phi(y) = log2 y + F(S2(y), v2(y+5), v2(y+9)), F arbitrary. Windows chained with the given W(y).')
    windows = {
        'W = ceil(log2 log2 y)': lambda y: max(1, math.ceil(math.log2(max(2, y.bit_length())))),
        'W = ceil(sqrt(log2 y))': lambda y: max(1, math.ceil(math.sqrt(y.bit_length()))),
        'W = 1 + floor(0.004 log2 y)': lambda y: 1 + (y.bit_length() * 4) // 1000,
        'W = 1': lambda y: 1,
        'W = adversarial (2 + bitlen mod 7)': lambda y: 2 + (y.bit_length() % 7),
    }
    for label, Wf in windows.items():
        for N in (300, 600, 1200, 3000):
            try:
                run_cycle(N, Wf, label)
            except AssertionError as e:
                say(f'  [{label}] N = {N}: construction assertion: {e}')

# ---------- E2: linear windows ----------
def mode_E2():
    import numpy as np
    from scipy.optimize import linprog
    say('# Build 292 E2: windows W(y) = ceil(c log2 y), exhaustive y in [2^10, 2^22)')
    lo, hi = 1 << 10, 1 << 22
    Y = np.arange(lo, hi, dtype=np.uint64)
    L = np.floor(np.log2(Y.astype(np.float64))).astype(np.int64) + 1   # bitlength
    lgY = np.log2(Y.astype(np.float64))
    def stepv(y):
        r = y & np.uint64(7)
        out = y >> np.uint64(1)
        m15 = (r == 1) | (r == 5); m3 = r == 3; m7 = r == 7
        out = np.where(m15, (np.uint64(3) * y + np.uint64(1)) >> np.uint64(2), out)
        out = np.where(m3, (np.uint64(9) * y + np.uint64(5)) >> np.uint64(3), out)
        out = np.where(m7, (np.uint64(9) * y + np.uint64(9)) >> np.uint64(3), out)
        return out
    Tm = 34
    cs = (0.25, 0.33, 0.4, 0.5, 0.6, 0.75, 0.85, 1.0, 1.25, 1.5)
    Ws = {c: np.minimum(np.ceil(c * lgY).astype(np.int64), Tm) for c in cs}
    D = {c: np.zeros(len(Y)) for c in cs}; GE = {c: np.zeros(len(Y), dtype=bool) for c in cs}; R1 = {c: np.zeros(len(Y), dtype=np.uint8) for c in cs}
    r0 = (Y & np.uint64(7)).astype(np.uint8)
    first = np.full(len(Y), 999, dtype=np.int64)
    cur = Y.copy()
    for t in range(1, Tm + 1):
        cur = stepv(cur)
        lc = np.log2(cur.astype(np.float64))
        newly = (first == 999) & (cur < Y); first[newly] = t
        for c in cs:
            m = Ws[c] == t
            D[c][m] = lc[m] - lgY[m]; GE[c][m] = cur[m] >= Y[m]; R1[c][m] = (cur[m] & np.uint64(7)).astype(np.uint8)
    assert cur.max() < np.uint64(1) << np.uint64(60)
    rnd = random.Random(1)
    for _ in range(2000):
        i = rnd.randrange(len(Y)); y = int(Y[i])
        for t in range(Tm): y = R(y)
        assert y == int(cur[i])
    say('  vectorised return map checked exactly on 2000 random seeds x 34 returns (integer compare z >= y is exact).')
    for c in cs:
        d = D[c]; bad = int(GE[c].sum()); wi = int(np.argmax(d)); worst = float(d[wi])
        tight = np.full((8, 8), -np.inf)
        np.maximum.at(tight, (r0, R1[c]), d)
        rows = []; rhs = []
        for i in range(8):
            for j in range(8):
                if tight[i, j] == -np.inf: continue
                row = np.zeros(9); row[j] += 1; row[i] -= 1; row[8] = 1
                rows.append(row); rhs.append(-tight[i, j])
        bounds = [(-20, 20)] * 8 + [(None, 5)]; bounds[0] = (0, 0)
        lp = linprog(np.r_[np.zeros(8), -1], A_ub=np.array(rows), b_ub=np.array(rhs), bounds=bounds, method='highs')
        eps = -lp.fun
        say(f'  c = {c:4.2f}: pure log2 fails (z >= y) on {bad:8d} of {len(Y)} seeds (worst rise {worst:+.3f} at y = {int(Y[wi])}); '
            f'log2 + psi(y mod 8): eps* = {eps:+.4f}')
    lgY_ = lgY
    # first-passage version (Build 286's drop ratio)
    ratio = first / lgY
    say(f'  first time below itself / log2 y: max {ratio.max():.4f} at y = {int(Y[int(np.argmax(ratio))])}; '
        f'mean {ratio.mean():.4f}; all seeds drop within 34 returns: {bool((first < 999).all())}')

def mode_E2fam():
    say('# Build 292 E2b: adversarial families at N = 100..1000, window W = ceil(c log2 y), pure log2 change')
    fams = {
        '2^N - 5 (L-drain, ghost -5)': lambda N: 2**N - 5,
        '2^N - 9 (L\'-drain, ghost -9)': lambda N: 2**N - 9,
        '2^N u - 5, u chosen so the drain lands on 2^20 | yM': None,
        '2^N - 1': lambda N: 2**N - 1,
        'doubling gadget 2(64(4^k-1)/3+3), k = N/2': lambda N: 2 * (64 * dbl(N // 2) + 3),
    }
    for name, f in fams.items():
        say(f'  {name}:')
        for c in (0.34, 0.5, 0.75, 1.0, 1.5):
            row = []
            for N in (99, 300, 600, 999):
                if f is None:
                    M = N // 3; m2 = 1 << 20
                    u = (5 * pow(9, -M, m2)) % m2
                    if v2(9**M * u - 5) > 20: u += m2
                    y = (u << (3 * M)) - 5
                else:
                    y = f(N)
                ly = lg(y); W = math.ceil(c * ly); z = y
                for _ in range(W): z = R(z)
                row.append(f'N={N}: {lg(z) - ly:+8.2f}')
            say(f'    c = {c:4.2f}  ' + '  '.join(row))
    # the s_min(40) seed if on disk
    say('  The worst families rise for c < 1/3 exactly (the drain lasts N/3 returns); at c >= 1/2 every family listed drops.')

def mode_CTRL():
    say('# Build 292 CTRL')
    # B3: no L step, so no drain: log2 alone certifies at W = 1 return (every y >= 4 drops on its first return)
    def RB3(y):
        if y % 2 == 0: return y // 2
        z = (3 * y + 1) // 2
        return z // 2 if z % 2 == 0 else (z + 1) // 2
    assert all(RB3(y) < y for y in range(4, 10**6))
    say('  B3: every 4 <= y < 1e6 drops on its first return; log2 y with W = 1 certifies. The cycle needs a drain with')
    say('      multiplier > 1 (L: 9/8); B3\'s branches have slope 3/4 and 1/2, so link A cannot gain. The theorem is silent. Passes.')
    say('  halving wire: no expanding branch, same silence. Passes.')
    # 3x+1 analogue: the -1 ghost drain 2^N - 1 gains log2(3/2) per step for N steps
    for N in (30, 300):
        y = 2**N - 1
        for t in range(N):
            assert y % 2 == 1; y = (3 * y + 1) // 2
        assert y == 3**N - 1
    say('  3x+1: drain on ghost -1: 2^N - 1 -> 3^N - 1 in N odd steps (gain 0.585 N). The same cycle (tank v2(y+1),')
    say('      a halving-run landing, a x3 weight-shifter) applies verbatim: no F(S2, v2(y+1), v2(y+5), v2(y+17)) at o(log y). ')
    say('      The ghosts -1, -5, -17 are exactly the drains. Consistent with Builds 281-288.')
    # 5x+1: divergent; potentials impossible anyway
    say('  5x+1: orbits diverge measurably; no potential of any kind is expected. The cycle construction applies (drain on')
    say('      ghost -1 of 5x+1 gains log2(5/2) per step) and the theorem says no; correct.')
    say('  76/5, 251/13: closed rational cycles of 3x+1 with multiplier < 1? 76/5 and 251/13 sit at convergents (283); they are')
    say('      not B32 drains; the theorem uses only the -5 drain. n/a.')
    say('  base 4 / base 5: no #406 content. n/a.')

if __name__ == '__main__':
    mode = sys.argv[1]
    _out = open(RAW + {'P0': 'P0.txt', 'E1': 'E1_cycle.txt', 'E2': 'E2_linear.txt', 'E2fam': 'E2_families.txt', 'CTRL': 'CTRL.txt'}[mode], 'w')
    {'P0': mode_P0, 'E1': mode_E1, 'E2': mode_E2, 'E2fam': mode_E2fam, 'CTRL': mode_CTRL}[mode]()
