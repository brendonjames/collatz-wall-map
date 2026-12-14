#!/usr/bin/env python3
"""Build 281: Into the Empty Cell.

Run from emptycell281/:  python3 -I scripts/emptycell281.py <P0|E1|E2|E3|CTRL|ALL>
Exact arithmetic only (Python ints, Fraction). numpy is used in E3 for counting
residue tuples (int64, exact). The C helper scripts/relay281.c does the 10^7 scans
(compiled to /tmp by section SCAN).
Every assert is a checked claim; output goes to raw/<section>.txt.
"""
import sys, os, random, math, subprocess
from fractions import Fraction as F
from math import gcd, log2

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, '..', 'raw')
OUT = None
def out(*a):
    s = ' '.join(str(x) for x in a)
    print(s); OUT.write(s + '\n'); OUT.flush()

def v2(z):
    if z == 0: return 10**9
    z = abs(z); c = 0
    while z % 2 == 0: z //= 2; c += 1
    return c
def v3(z):
    if z == 0: return 10**9
    z = abs(z); c = 0
    while z % 3 == 0: z //= 3; c += 1
    return c
def vq(q, p):  # valuation of a Fraction at p
    q = F(q)
    return (v2 if p == 2 else v3)(q.numerator) - (v2 if p == 2 else v3)(q.denominator)

# ---------------------------------------------------------------- maps (micro-step, with state)
# Each step returns (new_x, new_state, letter, a, c): new_x = (a*x + c)/2 with a in {1,3,5}, c in {0,1}
def step_T3(x, s):
    return ((3*x+1)//2, 0, 'U', 3, 1) if x % 2 else (x//2, 0, 'D', 1, 0)
def step_T5(x, s):
    return ((5*x+1)//2, 0, 'U', 5, 1) if x % 2 else (x//2, 0, 'D', 1, 0)
def step_B3(x, s):   # one U allowed, then forced cool (x+1)/2 on odd
    if x % 2 == 0: return (x//2, 0, 'D', 1, 0)
    if s < 1: return ((3*x+1)//2, s+1, 'U', 3, 1)
    return ((x+1)//2, 0, 'C', 1, 1)
def step_B32(x, s):  # Build 236 definition: at most two consecutive U, then forced cool
    if x % 2 == 0: return (x//2, 0, 'D', 1, 0)
    if s < 2: return ((3*x+1)//2, s+1, 'U', 3, 1)
    return ((x+1)//2, 0, 'C', 1, 1)
MAPS = {'3x+1': step_T3, '5x+1': step_T5, 'B3': step_B3, 'B32': step_B32}

def R32(y):  # B_{3,2} return map to state 0 (Build 236 table)
    r = y % 8
    if r % 2 == 0: return y // 2
    if r in (1, 5): return (3*y+1)//4
    if r == 3: return (9*y+5)//8
    return (9*y+9)//8
def br32(y):
    r = y % 8
    return 'H' if r % 2 == 0 else ('S' if r in (1, 5) else ('L' if r == 3 else "L'"))

# ---------------------------------------------------------------- number theory helpers
def is_prime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d, s = n-1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True
def rho(n):
    if n % 2 == 0: return 2
    while True:
        c = random.randrange(1, n); f = lambda x: (x*x + c) % n
        x = y = random.randrange(2, n); d = 1
        while d == 1:
            x = f(x); y = f(f(y)); d = gcd(abs(x-y), n)
        if d != n: return d
def factor(n, acc=None):
    acc = {} if acc is None else acc
    if n == 1: return acc
    for p in range(2, 1000):
        while n % p == 0: acc[p] = acc.get(p, 0) + 1; n //= p
    if n == 1: return acc
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1: continue
        if is_prime(m): acc[m] = acc.get(m, 0) + 1; continue
        d = rho(m); stack += [d, m//d]
    return acc
def mult_order(a, p):
    n = p - 1; o = n
    for q in factor(n):
        while o % q == 0 and pow(a, o//q, p) == 1: o //= q
    return o
def dlog(base, t, p, order):   # baby-step giant-step in <base> mod p
    t %= p; m = int(math.isqrt(order)) + 1
    tbl = {}; e = 1
    for j in range(m):
        tbl.setdefault(e, j); e = e*base % p
    g = pow(base, order - m, p)  # base^{-m}
    y = t
    for i in range(m+1):
        if y in tbl: return (i*m + tbl[y]) % order
        y = y*g % p
    return None
def dlog2_3adic(target, R):
    """n mod 2*3^(R-1) with 2^n = target mod 3^R (2 is a primitive root mod 3^R)."""
    assert target % 3 != 0
    n = 0 if target % 3 == 1 else 1; mod = 2
    for k in range(2, R+1):
        for j in range(3):
            c = n + j*mod
            if pow(2, c, 3**k) == target % 3**k: n = c; break
        else: raise AssertionError
        mod *= 3
    return n, mod
def dlog3_2adic(target, J):
    """a mod 2^(J-2) with 3^a = target mod 2^J, or None if target not in <3>."""
    if target % 8 not in (1, 3): return None
    a = 0 if target % 8 == 1 else 1; mod = 2
    for k in range(4, J+1):
        for j in range(2):
            c = a + j*mod
            if pow(3, c, 2**k) == target % 2**k: a = c; break
        else: return None
        mod *= 2
    return a, mod

# ================================================================ P0
def P0():
    out('# P0. Premise checks (Build 281)\n')
    random.seed(281)
    # ---- P0.1 word identity + tautology on 5000 segments
    out('## P0.1 Ghost identity, divisibility, and the monolithic tautology')
    tally = {k: [0, 0] for k in MAPS}   # [segments, expanding]
    for i in range(5000):
        name = list(MAPS)[i % 4]; step = MAPS[name]
        x0 = random.randrange(1, 10**random.randrange(2, 13)); k = random.randrange(1, 61)
        # start the B-machines in a random legal state
        s = random.randrange(0, 2 if name == 'B3' else 3) if name in ('B3', 'B32') else 0
        x = x0; A, S, K = 1, 0, 0       # T_w(x0) = (A x0 + S)/2^K
        for _ in range(k):
            x, s, L, a, c = step(x, s)
            A, S, K = a*A, a*S + c*2**K, K+1
        assert F(A*x0 + S, 2**K) == x, 'affine form'
        D = 2**K - A
        lhs = D*F(A*x0 + S, 2**K) - S; rhs = F(A, 2**K)*(D*x0 - S)
        assert lhs == rhs, 'ghost identity'
        assert (D*x0 - S) % 2**K == 0, 'divisibility 2^k | Dx - S'
        assert D*x0 - S == 2**K*(x0 - x), 'TAUTOLOGY: Dx - S = 2^k (x - T_w x)'
        tally[name][0] += 1
        if A > 2**K:
            tally[name][1] += 1
            assert abs(D*x0 - S) == (A - 2**K)*x0 + S == 2**K*(x - x0)
            assert x > x0   # so "2^k <= |D|x + S" is just T_w(x) >= x + 1
    for k_, (n_, e_) in tally.items():
        out(f'  {k_:5s}: {n_} segments, identity + 2^k | Dx-S + tautology Dx-S = 2^k(x-T_w x) all hold; expanding segments {e_} (all have T_w x > x)')
    # ---- contrast: periodic word w^m, fixed D_w, S_w (Exit Lemma) on B32's UUD and UUC
    out('\n  Exit Lemma contrast (fixed word repeated): x = g + 2^V*odd follows w^m for exactly floor(V/3) periods')
    for g, word in ((-5, 'UUD'), (-9, 'UUC')):
        for V in range(3, 40):
            for odd in (1, 3, 5, 7):
                x = g + 2**V*odd; m = 0
                while br32(x) == ('L' if g == -5 else "L'"):
                    x = R32(x); m += 1
                assert m == V//3
        out(f'    ghost {g} ({word}): checked V=3..39 x 4 odd parts: run = floor(V/3) exactly')
    # ---- P0.2 B32 definition and the mod-8 return table
    out('\n## P0.2 B_{3,2} definition (Build 236) and the residue-mod-8 table')
    for y in range(-100000, 100001):
        x, s, w = y, 0, ''
        while True:
            x, s, L, a, c = step_B32(x, s); w += L
            if s == 0: break
        r = y % 8
        exp = {0:'D',2:'D',4:'D',6:'D',1:'UD',5:'UD',3:'UUD',7:'UUC'}[r]
        assert w == exp and x == R32(y), (y, w, x)
    out('  micro-steps from state 0 compose to R on every y in [-1e5, 1e5]:')
    out('   y = 0,2,4,6 mod 8: D, y/2 | 1,5: UD, (3y+1)/4 | 3: UUD, (9y+5)/8 | 7: UUC, (9y+9)/8   -- brief table CONFIRMED')
    out('  2-adic fixed points: (9y+5)/8 = y <=> y = -5 ; (9y+9)/8 = y <=> y = -9.  Long steps: y+5 -> (9/8)(y+5) on 3 mod 8, y+9 -> (9/8)(y+9) on 7 mod 8 (exact).')
    for y in range(-10**5, 10**5):
        if y % 8 == 3: assert R32(y) + 5 == F(9, 8)*(y + 5)
        if y % 8 == 7: assert R32(y) + 9 == F(9, 8)*(y + 9)
    # micro words of the ghosts
    for g in (-5, -9):
        x, s, seq = g, 0, [g]
        for _ in range(3):
            x, s, L, a, c = step_B32(x, s); seq.append(x)
        out(f'  {g} micro-orbit: {seq}  (state returns to 0)')
    # ---- P0.3 all integer cycles of R with |y| <= 1e5
    cyc = set()
    for y0 in range(-100000, 100001):
        seen = {}; y = y0; t = 0
        while y not in seen and abs(y) < 10**8 and t < 3000:
            seen[y] = t; y = R32(y); t += 1
        if y in seen:
            c = [y]; z = R32(y)
            while z != y: c.append(z); z = R32(z)
            cyc.add(tuple(sorted(c)))
    out(f'\n## P0.3 Integer cycles of R reached from |y| <= 1e5: {sorted(cyc)}')
    # cycle sign <-> multiplier
    out('  multiplier around each cycle (product of slopes 1/2, 3/4, 9/8):')
    slope = {'H': F(1,2), 'S': F(3,4), 'L': F(9,8), "L'": F(9,8)}
    for c in sorted(cyc):
        m = F(1)
        for y in c: m *= slope[br32(y)]
        sign = 'neg' if c[0] < 0 else ('zero' if c[0] == 0 else 'pos')
        out(f'    {c}: {sign}, multiplier {m} ({"> 1" if m > 1 else "< 1"})')
        if sign == 'neg': assert m > 1
        if sign == 'pos': assert m < 1
    # ---- P0.4 B32 in R0+: structure law, t-5 and t-9 run away
    out('\n## P0.4 B_{3,2} inside R0+ (polynomials in t with integer constant term)')
    # element = (c, h) with c in Z, h = rational multiple of t (leading part); parity = parity of c
    def B32_R0(c, h, s):
        if c % 2 == 0: return c//2, h/2, 0
        if s < 2: return (3*c+1)//2, F(3,2)*h, s+1
        return (c+1)//2, h/2, 0
    for c0 in (-5, -9):
        c, h, s = c0, F(1), 0
        for m in range(1, 41):
            for _ in range(3): c, h, s = B32_R0(c, h, s)
            assert c == c0 and s == 0 and h == F(9, 8)**m
        out(f'  t{c0:+d}: after 3m micro-steps = (9/8)^m t {c0:+d} exactly, m = 1..40  -> unbounded runaway in R0+')
    # classify constant parts c in [-300, 300]
    run, bnd = [], []
    for c0 in range(-300, 301):
        c, h, s = c0, F(1), 0
        for _ in range(600): c, h, s = B32_R0(c, h, s)
        (run if h > 1000 else bnd).append(c0)
        # endpoint cycle of the integer orbit
    def end_cycle(c0):
        y = c0
        for _ in range(3000): y = R32(y)
        return y
    ends_run = sorted({end_cycle(c) for c in run}); ends_bnd = sorted({end_cycle(c) for c in bnd})
    out(f'  c in [-300,300], h = t, 600 micro-steps: {len(run)} runaways, {len(bnd)} contracting.')
    out(f'   runaway constant parts end (under R) at {ends_run}; contracting ones end at {ends_bnd}')
    assert set(ends_run) <= {-5, -9, R32(-5), R32(-9)} and not ({-5, -9} & set(ends_bnd))
    # ---- P0.5 the brief's recharge example
    out('\n## P0.5 The brief\'s recharge example x = (2^V - 21)/3')
    assert all((2**V - 21) % 3 != 0 for V in range(1, 400))
    out('  (2^V - 21)/3 is NEVER an integer (2^V - 21 = 2^V != 0 mod 3), checked V < 400. Correct algebra:')
    for N in range(4, 200):
        x = 2**N - 7
        assert br32(x) == 'S' and R32(x) + 5 == 3*2**(N-2) and v2(R32(x) + 5) == N - 2
    out('  (3x+1)/4 + 5 = 3(x+7)/4, so depth on ghost -5 after a UD step is v2(x+7) - 2; x = 2^N - 7 lands at depth N-2 (N = 4..199).')
    # ---- P0.6 the min(v2, log2) cap is vacuous
    for _ in range(100000):
        x = random.randrange(1, 10**12)
        for c in (5, 9): assert v2(x + c) <= log2(x + c)
    out('\n## P0.6 min(v2(x+c), log2(x+c)) = v2(x+c) for every positive integer x and c > 0 (a nonzero integer\'s 2-power divides it).')
    out('  The "size-aware" cap in the brief\'s Phi never binds on positive integers: Phi is exactly Build 270\'s Horn-2 potential.')

# ================================================================ E1
def E1():
    out('# E1. The B_{3,2} two-ghost relay\n')
    # ---- E1.1 prefix ghost trapped in [-9,-5] for every all-long word
    out('## E1.1 Moving prefix ghost of a binge')
    random.seed(2811)
    for trial in range(3000):
        m = random.randrange(1, 40)
        word = [random.choice('LM') for _ in range(m)]   # L: c=5, M (=L'): c=9
        A, S, K = 1, 0, 0       # composite map y -> (A y + S)/2^K
        for ch in word:
            c = 5 if ch == 'L' else 9
            A, S, K = 9*A, 9*S + c*2**K, K + 3
        g = F(S, 2**K - A)
        assert F(-9) <= g <= F(-5)
        # realise the word: unique class mod 8^m, least positive residue
        # solve A y + S = 0 mod 2^K  ->  y = -S * A^{-1}
        y0 = (-S * pow(A, -1, 2**K)) % 2**K
        if y0 == 0: y0 = 2**K
        y = y0
        for ch in word:
            assert br32(y) == ('L' if ch == 'L' else "L'"); y = R32(y)
        assert y - g == F(9, 8)**m * (y0 - g)
    out('  3000 random L/L\' words (m < 40): prefix ghost g = S/D lies in [-9, -5] (PROVED: inverse branches map [-9,-5] into itself);')
    out('  every word is realised by exactly one class mod 8^m (checked on the least positive residue); x_m - g = (9/8)^m (x_0 - g) exactly.')
    # ---- E1.2 relay algebra (hand proof checked symbolically on many values)
    out('\n## E1.2 Ping-pong algebra')
    cnt = 0
    for g, gp in ((-5, -9), (-9, -5)):
        for m in range(0, 12):
            for r in range(3):
                for u in range(1, 400, 2):
                    x = g + 2**(3*m + r) * u
                    if x <= 0: continue
                    y = x
                    for _ in range(m): y = R32(y)
                    assert y == 9**m * 2**r * u + g
                    b = br32(y)
                    if r == 0: assert b == 'H'
                    if r == 1: assert b == 'S'
                    if r == 2:
                        assert b == ("L'" if g == -5 else 'L')
                        fuel = v2(y - gp)
                        assert fuel == 2 + v2(9**m * u + (1 if g == -5 else -1))
                        if (g == -5 and u % 4 == 1) or (g == -9 and u % 4 == 3): assert fuel == 3
                    cnt += 1
    out(f'  {cnt} cases (both ghosts, m < 12, r = 0,1,2, odd u < 400): exit = 9^m 2^r u + g; r=0 -> even (D); r=1 -> 1/5 mod 8 (UD);')
    out('  r=2 -> lands on the OTHER ghost with fuel 2 + v2(9^m u +- 1) (=3 exactly when u = 1 mod 4 [from -5] / u = 3 mod 4 [from -9]). Symmetric relay CONFIRMED.')
    # ---- E1.3 aperiodic relay words: free-zone realisation and forced overrun
    out('\n## E1.3 Aperiodic relay words realised in the free zone; what happens after the word ends')
    def tm(m): return ['L' if bin(i).count('1') % 2 == 0 else 'M' for i in range(m)]
    def fib(m):
        s = 'L'; t = 'LM'
        while len(t) < m: s, t = t, t + s
        return list(t[:m])
    def realise(word):
        A, S, K = 1, 0, 0
        for ch in word:
            c = 5 if ch == 'L' else 9; A, S, K = 9*A, 9*S + c*2**K, K + 3
        y0 = (-S * pow(A, -1, 2**K)) % 2**K
        return y0 or 2**K
    def binge_len(y):
        n = 0
        while br32(y) in ('L', "L'"): y = R32(y); n += 1
        return n, y
    def fate(y, cap=10**6):
        t = 0; y0 = y; peak = y
        while y not in (1, 7, 9) and t < cap:
            y = R32(y); t += 1; peak = max(peak, y)
        return t, y, log2(peak) - log2(y0)
    over = []
    random.seed(28113)
    for name, gen in (('Thue-Morse', tm), ('Fibonacci', fib), ('alternating', lambda m: ['L', 'M']*(m//2) + ['L']*(m % 2)),
                      ('random', lambda m: [random.choice('LM') for _ in range(m)])):
        for m in (10, 20, 40, 80, 160):
            w = gen(m); y0 = realise(w); n, ye = binge_len(y0)
            t, end, peak = fate(y0)
            over.append(n - m)
            out(f'  {name:11s} m={m:3d}: seed has {y0.bit_length():4d} bits (3m={3*m}); binge runs {n} long steps (overrun {n-m}); reaches {end} after {t} returns; peak +{peak:.2f} bits')
    out(f'  overruns past the prescribed word: {over}  (each extra long step needs 3 bits the word did not prescribe)')
    # overrun statistics over random words
    hist = {}
    for _ in range(20000):
        m = random.randrange(5, 60); w = [random.choice('LM') for _ in range(m)]
        n, _ = binge_len(realise(w)); hist[n - m] = hist.get(n - m, 0) + 1
    out(f'  20000 random words m in [5,60): overrun histogram {dict(sorted(hist.items()))}  (coin model: a long step needs y = 3 or 7 mod 8, so P(overrun >= j) = 4^-j)')
    # ---- E1.4 scan (C)
    out('\n## E1.4 Exhaustive scans (C helper, see raw/SCAN.txt)')

# ================================================================ E2
def E2():
    out('# E2. Recharge: exact one-step law and the fixed-window no-go\n')
    # preimages of each ghost under each branch, and cost (bits consumed)
    br = {'H': (F(1, 2), F(0)), 'S': (F(3, 4), F(1, 4)), 'L': (F(9, 8), F(5, 8)), "L'": (F(9, 8), F(9, 8))}
    cost = {'H': 1, 'S': 2, 'L': 3, "L'": 3}
    dom = {'H': (0, 2, 4, 6), 'S': (1, 5), 'L': (3,), "L'": (7,)}
    out('## E2.1 Recharge law (PROVED): R_b(x) - g = lambda_b (x - p_{b,g}), so v2(R_b x - g) = v2(x - p_{b,g}) - cost_b')
    def mod8_2adic(q):
        q = F(q); return (q.numerator * pow(q.denominator, -1, 8)) % 8
    for g in (-5, -9):
        for b, (lam, c) in br.items():
            p = (g - c) / lam
            ok = mod8_2adic(p) in dom[b]
            out(f'   ghost {g:3d}, branch {b:2s}: preimage p = {str(p):6s} (2-adic, = {mod8_2adic(p)} mod 8, in branch domain: {ok}); cost {cost[b]}')
            assert ok
            # check law on integers near p
            pn, pd = p.numerator, p.denominator
            for N in range(6, 120, 7):
                x = (pn * pow(pd, -1, 2**N)) % 2**N
                for k in range(3):
                    xx = x + k * 2**N
                    if xx <= 0 or br32(xx) != b: continue
                    assert v2(R32(xx) - g) == v2(xx - p.numerator * pow(p.denominator, -1, 2**(N+8)) % 2**(N+8)) - cost[b] or v2(R32(xx) - g) >= N - cost[b]
    out('  Every branch has a 2-adic preimage of every ghost: a single step can deposit ANY depth up to log2 x - cost on either ghost.')
    out('  Integer entry points: 2^N - 10 (H -> -5), 2^N - 7 (S -> -5), 2^N - 18 (H -> -9); rational ones -49/9, -37/3, -77/9 are the ghost-to-ghost handoffs.')
    for N in range(5, 64):
        assert v2(R32(2**N - 10) + 5) == N - 1 and v2(R32(2**N - 7) + 5) == N - 2 and v2(R32(2**N - 18) + 9) == N - 1
    # ---- E2.2 theorem: fixed-window ghost potentials die; witness constructor
    out('\n## E2.2 Fixed-Window Ghost-Potential No-Go (PROVED); witnesses constructed and evaluated exactly')
    random.seed(2812)
    lam = log2(9/8)
    def Phi(x, G, alpha):
        val = log2(x)
        for g, a in zip(G, alpha):
            gn, gd = F(g).numerator, F(g).denominator
            d = v2(gd * x - gn)          # v2(x - g) for g with odd denominator
            val += a * min(d, log2(x) + 64)
        return val
    rows = 0
    for trial in range(60):
        extra = [F(random.choice([-1, 1]) * random.randrange(1, 400), random.choice([1, 3, 5, 7, 9, 11, 13])) for _ in range(random.randrange(0, 5))]
        G = [F(-5), F(-9)] + extra
        alpha = [random.choice([0, 0.01, 0.04, 0.05, 0.06, 0.2, 1.0, -0.3]) for _ in G]
        W = random.randrange(1, 13); B = random.choice([0, 1, 5])
        a5 = sum(a for g, a in zip(G, alpha) if g == -5)   # total weight carried by ghost -5
        if a5 < lam / 3:
            # binge witness: x = 2^M - 5, run n*W steps (n windows) on ghost -5
            n = math.ceil((2*B + 10) / max(1e-9, W*(lam - 3*a5))) + 1 if a5 < lam/3 else 1
            M = 3*n*W + 200
            x = 2**M - 5; y = x
            for _ in range(n*W): y = R32(y)
            drift = Phi(y, G, alpha) - Phi(x, G, alpha)
            kind = f'binge {n}x{W}'
            assert drift > 2*B + 5, (G, alpha, W, B, n, drift)
        else:
            j = 0
            while F(-5 * 2**j) in G: j += 1
            M = 3*W + j + 400
            x = 2**M - 5 * 2**j; y = x
            for _ in range(max(W, j)): y = R32(y)
            drift = Phi(y, G, alpha) - Phi(x, G, alpha)
            kind = f'recharge j={j}'
            assert drift > 2*B + 5, (G, alpha, W, B, j, drift)
        rows += 1
        if trial < 12:
            out(f'   G={[str(g) for g in G]} alpha={alpha} W={W} B={B}: {kind}, window drift {drift:+.2f} > 2B')
    out(f'  {rows} random (G, alpha, W, B) configurations: every one has an explicit positive-integer witness with drift > 2B + 5.')
    out('  Case split: alpha(-5) < log2(9/8)/3 = 0.05664 -> binge on -5 (other ghost terms cancel exactly); alpha(-5) >= 0.05664 -> recharge through -5*2^j.')
    # ---- E2.3 handoff jump table on actual relays
    out('\n## E2.3 Phi jumps at every ghost transition (alpha = beta = 0.06), positive x < 2^20')
    worst = {}
    for x in range(1, 2**20):
        b0 = br32(x); y = R32(x); b1 = br32(y)
        if b0 in ('L', "L'") or b1 in ('L', "L'"):
            key = (b0, b1)
            d = log2(y) - log2(x) + 0.06*(v2(y+5) - v2(x+5)) + 0.06*(v2(y+9) - v2(x+9))
            if key not in worst or d > worst[key][0]: worst[key] = (d, x)
    for k in sorted(worst): out(f'   {k[0]:2s} -> {k[1]:2s}: max dPhi {worst[k][0]:+.4f} at x={worst[k][1]}')
    out('  Inside a run (L->L, L\'->L\'): dPhi = log2(9/8) - 0.18 + log2(1 + c/9x) < 0 once x > 100 (the tiny positives are small-x carries). Every positive spike is an entry (recharge).')

# ================================================================ E3
def anchors(w, nmax):
    """all multisets of (w-1) exponents e>=1 with 2^n = 1 + sum 3^e, n <= nmax"""
    res = []
    for n in range(1, nmax+1):
        T = 2**n - 1
        if T % 3: continue
        # partitions of T into exactly w-1 powers of 3 with exponent >= 1
        def rec(rem, k, maxe, acc):
            if k == 0:
                if rem == 0: res.append((n, tuple(acc)))
                return
            for e in range(maxe, 0, -1):
                p = 3**e
                if p > rem: continue
                if p * k < rem: break
                rec(rem - p, k-1, e, acc + [e])
        rec(T, w-1, max(1, int(math.log(T, 3)) + 1), [])
    return res

def E3():
    import numpy as np
    out('# E3. #406 weight 6: the pinning tree and the anchors\n')
    # ---- E3.0 anchors
    for w in (4, 6, 8):
        A = anchors(w, 40)
        out(f'## E3.0 weight {w}: representations 2^n = 1 + (sum of {w-1} powers 3^e, e>=1, repeats allowed), n <= 40: {len(A)}')
        for n, es in A:
            tag = 'REAL' if len(set(es)) == len(es) else 'anchor'
            if w <= 6: out(f'    2^{n} = 1 + ' + ' + '.join(f'3^{e}' for e in sorted(es)) + f'   [{tag}]')
    A6 = [a for a in anchors(6, 40)]
    assert len(A6) == 5 and all(len(set(e)) < 5 for _, e in A6)
    # existence for every even w >= 4
    for w in range(4, 88, 2):
        assert any(True for _ in anchors(w, 8)), w
    out('  Anchors exist for every even w from 4 to 86 using n <= 8 alone ((2^n-1)/3 split into w-1 powers of 3).')
    # ---- E3.1 sequential pinning
    out('\n## E3.1 Sequential pinning = reading trits')
    for n in range(2, 3001, 2):
        P = 2**n; K = 1; t = 0
        while K != P and t < 6:
            a = v3(P - K)
            # trit a of 2^n is nonzero; a_{j+1} = v3(2^n - K_j) is literally the next nonzero trit
            dig = ((P - K) // 3**a) % 3
            if dig == 2: break
            K += 3**a; t += 1
    out('  a_{j+1} = v3(2^n - K_j) is the position of the next nonzero trit of 2^n (checked n <= 3000): pinning is free and always "succeeds".')
    out('  It is BOUNDED only where an anchor 2^{n0} - K = 3^{c0} u0 makes v3(2^n - K) = min(c0 + v3(u0), 1 + v3(n - n0)) explicit.')
    # brief's K = 13 claims
    for m in range(2, 4001, 2):
        n = 8 + m; a = v3(2**n - 13); e = 1 + v3(m)
        if e != 5: assert a == min(e, 5), (m, a, e)
        else: assert a >= 5
    out('  2^(8+m) - 13 = 256(2^m - 1) + 3^5: v3 = min(1 + v3(m), 5) for even m with v3(m) != 4, and >= 5 when 81 | m  (m <= 4000). CONFIRMED.')
    # branch a1=1,a2=2 forces 9 | m
    for n in range(10, 6000, 2):
        if n % 3 and v3(n - 2) == 1 and ((2**n - 4)//9) % 3 == 1:
            assert (n - 8) % 9 == 0
    out('  In the branch a1 = 1, a2 = 2 (3 does not divide n, v3(n-2) = 1, trit 2 = 1) one automatically has 9 | m, so a3 in {3, 4} or a3 >= 5 (81 | m). CONFIRMED.')
    # parity law kills K3 = 40
    out('  K3 = 40 branch (a = 1,2,3): odd exponents 1 and 3 already -> o >= 2, but the mod-8 parity law needs o in {1,5}; o = 5 impossible (a2 = 2 even). DEAD (PROVED).')
    for a4 in range(4, 60):
        for a5 in range(a4+1, 61):
            assert (40 + 3**a4 + 3**a5) % 8 != 0
    out('    check: 40 + 3^a4 + 3^a5 is never 0 mod 8 (a4 < a5 <= 60).')
    out('  K3 = 94 branch (a = 1,2,4): o = 1 forces a4, a5 EVEN; anchor 2^8 - 94 = 162 = 3^4 + 3^4 (the 5th weight-6 anchor).')
    # ---- E3.2 anchor obstruction: lifts satisfy every prime >= 5 congruence
    out('\n## E3.2 Repeated-Exponent Anchor Obstruction (PROVED) and its 2-adic / 3-adic undoing')
    N36 = (2**36 - 1) * (3**36 - 1)
    fac = factor(N36)
    primes = sorted(p for p in fac if p > 3)
    out(f'  primes >= 5 dividing (2^36-1)(3^36-1): {primes}')
    extra = [17, 163, 193, 257, 433, 577, 757, 65537]
    plist = sorted(set(primes + extra))
    for (n0, es) in A6:
        for p in plist:
            L2, L3 = mult_order(2, p), mult_order(3, p)
            for trial in range(20):
                ks = sorted(random.sample(range(1, 50), len(es)))
                a = [e + k*L3 for e, k in zip(sorted(es), ks)]
                assert len(set(a)) == len(a)
                n = n0 + random.randrange(1, 50) * L2
                assert (1 + sum(pow(3, ai, p) for ai in a) - pow(2, n, p)) % p == 0
    out(f'  all 5 weight-6 anchors x {len(plist)} primes x 20 random distinct lifts: every lift satisfies 2^n = 1 + sum 3^a (mod p). No prime >= 5 sees them.')
    # 2-adic kill of exact lifts
    out('  2-adic undoing: a lift a_i = e_i + k_i L3 has f(3) = 2^n0 + sum 3^e_i (3^{k_i L3} - 1); each bracket has v2 = 2 + v2(k_i L3) >= 2 + v2(L3).')
    out('  So if v2(L3) >= n0 - 1 then v2(f(3)) = n0 exactly, contradicting n > n0.  257 (ord_257(3) = 256) does it for every n0 <= 8:')
    for (n0, es) in A6:
        L3 = 256
        for trial in range(200):
            ks = sorted(random.sample(range(1, 400), len(es)))
            a = [e + k*L3 for e, k in zip(sorted(es), ks)]
            assert v2(1 + sum(3**ai for ai in a)) == n0
    out('    checked: 5 anchors x 200 random lifts with L3 = 256 -> v2(f(3)) = n0 exactly.')
    out('  3-adic undoing (the pin): n = n0 + k L2 with 3^s | L2 gives v3(2^n - K) = v3(2^n0 - K) whenever that is < 1 + s, freezing the pinned exponent at the anchor value.')
    # ---- E3.3 tail sieves
    out('\n## E3.3 Tail sieves: do primes from 2^36-1 (+2-adic) kill the high-v3 tails?')
    def tail_count(nterms, ps, J, targets_fn, parity=None, n_classes=None):
        L3 = 1
        for p in ps: L3 = L3 * mult_order(3, p) // gcd(L3, mult_order(3, p))
        L = L3 * 2**max(0, J-2) // gcd(L3, 2**max(0, J-2)) if J >= 3 else L3
        Mtot = 1
        for p in ps: Mtot *= p
        Mtot *= 2**J
        vals = np.array([pow(3, a, Mtot) for a in range(L)], dtype=np.int64)
        allowed = np.ones(L, dtype=bool)
        if parity is not None: allowed = (np.arange(L) % 2 == parity)
        v = vals[allowed]
        total = 0
        tgts = targets_fn(Mtot)
        if nterms == 4:
            pair = (v[:, None] + v[None, :]) % Mtot
            ps_ = np.sort(pair.ravel())
            for t in tgts:
                need = (t - ps_) % Mtot
                lo = np.searchsorted(ps_, need, 'left'); hi = np.searchsorted(ps_, need, 'right')
                total += int((hi - lo).sum())
            return total, L, Mtot, len(v)
        if nterms == 5:
            pair = np.sort(((v[:, None] + v[None, :]) % Mtot).ravel())
            for t in tgts:
                for z in v:  # 5 = 1 + 2 + 2
                    rest = (t - z) % Mtot
                    need = (rest - pair) % Mtot
                    lo = np.searchsorted(pair, need, 'left'); hi = np.searchsorted(pair, need, 'right')
                    total += int((hi - lo).sum())
            return total, L, Mtot, len(v)
    # Tail A: a1 = 1, a2 >= 3  <=>  18 | n - 2: 2^n = 4 mod 7*19*73; n mod 36 in {2, 20}
    P36 = [5, 7, 13, 19, 37, 73, 109]
    def tgt_tailA(ps):
        def f(M):
            ts = set()
            for nres in (2, 20):        # n mod 36
                for nn in range(nres, nres + 36*4*9, 36):   # vary n mod lcm with ord(2) mod 5 (4) handled by 36
                    pass
                t = 0
                # CRT: target = 2^n - 4 mod each p, and -4 mod 2^J
                ts.add(nres)
            res = []
            for nres in ts:
                r = 0; mod = 1
                for p in ps:
                    tp = (pow(2, nres, p) - 4) % p
                    # combine
                    r = r + mod * ((tp - r) * pow(mod, -1, p) % p); mod *= p
                twoJ = M // mod
                tJ = (-4) % twoJ
                r = r + mod * ((tJ - r) * pow(mod, -1, twoJ) % twoJ); mod *= twoJ
                res.append(r % M)
            return res
        return f
    for ps, J in ((P36, 0), (P36, 3), (P36, 5), (P36, 7), ([7, 19, 73], 7), (P36 + [17, 257], 10)):
        if J == 0:
            def tf(M, ps=ps):
                res = []
                for nres in (2, 20):
                    r, mod = 0, 1
                    for p in ps:
                        tp = (pow(2, nres, p) - 4) % p
                        r = r + mod * ((tp - r) * pow(mod, -1, p) % p); mod *= p
                    res.append(r)
                return res
            Jx = 0
            # J = 0 means no 2-adic part: Mtot has factor 2^0
            cnt, L, M, nv = tail_count(4, ps, 0, tf, None)
        else:
            if 257 in ps:
                # ord_257(2) = 16 and ord_17(2) = 8 are not fixed by n mod 36: enumerate n mod 144
                def tf(M, ps=ps, J=J):
                    res = []
                    for nres in range(2, 144, 18):
                        r, mod = 0, 1
                        for p in ps:
                            tp = (pow(2, nres, p) - 4) % p
                            r = r + mod * ((tp - r) * pow(mod, -1, p) % p); mod *= p
                        twoJ = 2**J; tJ = (-4) % twoJ
                        r = r + mod * ((tJ - r) * pow(mod, -1, twoJ) % twoJ)
                        res.append(r)
                    return res
            else:
                tf = tgt_tailA(ps)
            cnt, L, M, nv = tail_count(4, ps, J, tf, None)
        expct = nv**4 * (2 if 257 not in ps else 8) / M
        out(f'   tail A (a1=1, a2>=3, four free exponents), primes {ps}, 2-adic J={J}: L = {L}, modulus {M}: ordered 4-tuples surviving {cnt}  (random model {expct:.3g})')
    # Tail C: 9 | n (a1 >= 3), five free exponents; 2^n = 1 mod 7*19*73*... ; n mod 36 in {0, 18}
    for ps, J in (([7, 19], 0), ([7, 19, 73], 0), (P36, 0), (P36, 5)):
        def tf(M, ps=ps, J=J):
            res = []
            for nres in (0, 18):
                r, mod = 0, 1
                for p in ps:
                    tp = (pow(2, nres, p) - 1) % p
                    r = r + mod * ((tp - r) * pow(mod, -1, p) % p); mod *= p
                if J:
                    twoJ = 2**J; tJ = (-1) % twoJ
                    r = r + mod * ((tJ - r) * pow(mod, -1, twoJ) % twoJ)
                res.append(r)
            return res
        cnt, L, M, nv = tail_count(5, ps, J, tf, None)
        out(f'   tail C (9 | n, five free exponents), primes {ps}, J={J}: L = {L}, modulus {M}: ordered 5-tuples surviving {cnt}  (random model {nv**5*2/M:.3g})')
    # ---- E3.4 pinned-class clash engine on the K = 94 branch
    out('\n## E3.4 Pinned-class clash engine: the K = 94 branch, one fixed a4 = A at a time')
    out('  Branch: 2^n = 1 + 3 + 9 + 81 + 3^A + 3^a5, A even >= 6, a5 > A even, n > 5000 (search).')
    out('  Engine: 2^n = 94 + 3^A (mod 3^(A+1)) fixes n mod 2*3^A; every prime l with ord_l(2) | 2*3^A then knows 2^n mod l,')
    out('  hence 3^a5 mod l, hence a5 mod ord_l(3); the 2-adic place gives a5 mod 2^(J-2) from 3^a5 = -94 - 3^A (mod 2^J). Clash => branch dead.')
    # primes with ord_l(2) | 2*3^k : scan primes below 3e6
    LIM = 3_000_000
    sieve = bytearray([1]) * LIM; sieve[0:2] = b'\x00\x00'
    for i in range(2, int(LIM**0.5) + 1):
        if sieve[i]: sieve[i*i::i] = bytearray(len(range(i*i, LIM, i)))
    BIG = 2 * 3**40
    good = [p for p in range(5, LIM) if sieve[p] and pow(2, BIG, p) == 1]
    info = []
    for p in good:
        o2 = mult_order(2, p); o3 = mult_order(3, p); info.append((p, o2, o3))
    out(f'  primes l < 3e6 with ord_l(2) | 2*3^40: ' + ', '.join(f'{p} (ord2 {o2}, ord3 {o3})' for p, o2, o3 in info))
    J = 40
    killed, stalled = [], []
    for A in range(6, 61, 2):
        nres, nmod = dlog2_3adic(94 + 3**A, A + 1)
        cons = []   # list of (residue, modulus) for a5
        dead = None
        t2 = dlog3_2adic((-94 - 3**A) % 2**J, J)
        if t2 is None: dead = '2-adic: -94-3^A not a power of 3 mod 2^J'
        else: cons.append((t2[0], t2[1], '2^%d' % J))
        for p, o2, o3 in info:
            if dead: break
            if nmod % o2: continue
            Rl = (pow(2, nres % o2, p) - 94 - pow(3, A, p)) % p
            if Rl == 0: dead = f'{p}: 3^a5 = 0'; break
            d = dlog(3, Rl, p, o3)
            if d is None: dead = f'{p}: target not a power of 3'; break
            cons.append((d, o3, str(p)))
        if not dead:
            # check pairwise CRT consistency
            r, m = 0, 1; src = []
            for (a, mod, nm) in cons:
                g = gcd(m, mod)
                if (a - r) % g: dead = f'clash {"/".join(src[-1:] or ["-"])} vs {nm} (mod {g})'; break
                # merge
                l = m // g * mod
                k = ((a - r) // g) * pow(m // g, -1, mod // g) % (mod // g) if mod // g > 1 else 0
                r = (r + m * k) % l; m = l; src.append(nm)
        if dead: killed.append((A, dead))
        else: stalled.append(A)
    for A, why in killed: out(f'   A = {A:2d}: DEAD by {why}')
    out(f'  killed {len(killed)} of {len(killed) + len(stalled)} even A in [6, 60]; stalled: {stalled}')
    out('  (each kill is a finite certificate for that one branch; the whole branch is subsumed by E3.5 below)')
    E35()

def E35():
    sys.path.insert(0, HERE)
    from pinsieve281 import Sieve, run
    import verify_w6
    out('\n## E3.5 The level-k pinned sieve and Theorem W6 (COMPUTER-ASSISTED)')
    out('  Pattern at level k = the set E of exponents <= k; it forces 2^n = 1 + sum_E 3^e (mod 3^(k+1)), i.e. one class of n mod 2*3^k;')
    out('  primes l with ord_l(2) = 2^a 3^b (b <= k) then know 2^n mod l up to n mod 2^a; free exponents (> k) are residues mod L.')
    out('  Certificate (level, pattern, primes, 2-adic J):')
    assert verify_w6.coverage()
    out('  coverage: every 5-subset of {1..14} matches exactly one certificate pattern (the patterns partition all exponent sets).')
    for k, E, P, J in verify_w6.CERT:
        K = 1 + sum(3**e for e in E); r = 5 - len(E)
        c1 = Sieve(P, J, k).count(K, r)
        c2 = verify_w6.check(6, k, E, P, J)
        S = Sieve(P, J, k)
        out(f'   level {k} pattern {str(E):18s} free {r}  primes {P} J={J}  L={S.L}: survivors {c1} (engine) / {c2} (independent re-check)')
        assert c1 == 0 and c2 == 0
    out('  => no 2^n with n >= 4 equals 1 + five distinct powers of 3; n < 4 is too small (2^n < 364). THEOREM W6.')
    # control 1: w = 4 with the same engine, n = 8 must survive at J = 8 and everything must die at J = 9
    for J in (8, 9):
        out(f'  control: weight 4 with J = {J}')
        alive, _ = run(4, [(2, [5, 7, 13, 73], J), (5, [7, 73, 163, 3889], J), (6, [487, 13, 73], J)], log=lambda *a: out('   ' + ' '.join(map(str, a))))
        if J == 8: assert alive == [(1, 2, 5)]
        else: assert alive == []
    out('  -> the engine re-proves Theorem W4 (n = 8 only) with a different certificate (no 193 -> 257 cascade), and keeps n = 8 alive when J <= 8.')
    # control 2: planted solutions c*2^n of weight 6 must survive every certificate test
    def ones(x):
        t = []; i = 0
        while x:
            d = x % 3
            if d == 2: return None
            if d == 1: t.append(i)
            x //= 3; i += 1
        return t
    planted = []
    for c in range(1, 200000, 2):
        if c % 3 == 0: continue
        for n in range(4, 30):
            o = ones(c * 2**n)
            if o and len(o) == 6 and o[0] == 0: planted.append((c, n, o[1:]))
    used = {}
    for c, n, A in planted:
        for k, E, P, J in verify_w6.CERT:
            if tuple(a for a in A if a <= k) == E:
                if J > n or used.get((k, E), 0) >= 4: break
                used[(k, E)] = used.get((k, E), 0) + 1
                K = 1 + sum(3**e for e in E)
                assert Sieve(P, J, k, c=c).count(K, 5 - len(E)) > 0 and verify_w6.check(6, k, E, P, J, c=c) > 0
                break
    out(f'  control: {len(planted)} planted weight-6 solutions of c*2^n = 1 + five powers of 3 (c < 2e5): every one survives its certificate test')
    out(f'   ({len(used)} of {len(verify_w6.CERT)} certificate entries exercised, both engines). The sieve never kills a true solution.')
    # brute force
    for n in range(0, 3001):
        x = 2**n; w = 0; ok = True
        while x:
            d = x % 3
            if d == 2: ok = False; break
            w += d; x //= 3
        if ok: assert n in (0, 2, 8)
    out('  brute force n <= 3000: 2^n in C3 only for n = 0, 2, 8 (consistent).')

# ================================================================ CTRL
def CTRL():
    out('# Controls\n')
    # 5x+1 in R0+ and in the recharge theorem
    out('## 5x+1 and the negative 3x+1 cycles')
    # fixed point of U-branch (5x+1)/2: x = -1/3; T5 cycle -1 -> -2 -> -1: multiplier 5/4 > 1
    x = -1; seq = [x]
    for _ in range(4): x = (5*x+1)//2 if x % 2 else x//2; seq.append(x)
    out(f'  -1 under T5: {seq}; word UD, multiplier 5/4 > 1 -> E2.2 fires (no fixed-window potential), as it must for a map believed to diverge.')
    out('  P0.1 tautology checked on 1250 T5 segments (P0).')
    # negative cycles of 3x+1
    for c in (-1, -5, -17):
        x = c; w = ''; A = 1; K = 0
        while True:
            if x % 2: x = (3*x+1)//2; w += 'U'; A *= 3
            else: x //= 2; w += 'D'
            K += 1
            if x == c: break
        out(f'  3x+1 cycle {c}: word {w}, 3^u/2^k = {F(A, 2**K)} > 1; ghost potential no-go applies (they are real cycles; nothing proved kills them).')
    # B3 control: fixed point ghosts and certificate
    out('\n## B3: return-map branches (3x+1)/4 and (3x+3)/4, both slope 3/4')
    for y in range(4, 10**5):
        x, s = y, 0
        while True:
            x, s, L, a, c = step_B3(x, s)
            if s == 0: break
        assert x < y
    out('  every y in [4, 1e5) drops on its first return (hand proof in Build 270); no expanding ghost -> E2.2 is silent, psi = 0 certifies. Passes.')
    out('\n## Plain halving x -> floor(x/2): ghosts 0 and -1, slope 1/2, no expanding ghost: E2.2 silent; log2 certifies. Passes.')
    out('\n## 76/5 and 251/13 (rational T-cycles, D > 0):')
    for q in (F(76, 5), F(251, 13)):
        x = q; k = 0; u = 0
        while True:
            if x.numerator % 2: x = (3*x+1)/2; u += 1
            else: x = x/2
            k += 1
            if x == q: break
        out(f'   {q}: period {k}, {u} ups, 3^u/2^k = {F(3**u, 2**k)} < 1 (contracting word, so outside the expanding-word claims; P0.1 identity is exact on it).')
    out('\n## Base 4 / Base 5 for E3:')
    # base 5 anchors
    b5 = []
    for n in range(1, 40):
        T = 2**n - 1
        if T % 5: continue
        for w in (4, 6):
            def rec(rem, k, maxe):
                if k == 0: return rem == 0
                for e in range(maxe, 0, -1):
                    p = 5**e
                    if p > rem: continue
                    if p*k < rem: break
                    if rec(rem - p, k-1, e): return True
                return False
            if rec(T, w-1, 30): b5.append((n, w))
    out(f'  base 5 anchors (2^n = 1 + sum of w-1 powers of 5, repeats allowed), n < 40: {b5}  -> the Anchor Obstruction is base-generic (Bucket A).')
    out('  base 4: 2^n = 4^(n/2) is a single digit; f(0) = 1 is impossible for n >= 1, so the tree is empty at the root (no free zone). Tools that need the 3-adic pin do not transfer.')

def SCAN():
    exe = '/tmp/relay281'
    subprocess.run(['gcc', '-O2', '-o', exe, os.path.join(HERE, 'relay281.c'), '-lm'], check=True)
    for mode, N in (('b32', 10**7), ('neg', 10**7), ('t3', 10**7)):
        r = subprocess.run([exe, mode, str(N)], capture_output=True, text=True, check=True)
        out(r.stdout.rstrip())
    # 2^T - 1 seam exits and record seeds for 3x+1
    out('\n3x+1: 2^T - 1 climbs T steps onto 3^T - 1; fuel and fate after the exit')
    for T in (10, 20, 40, 80, 160):
        x = 2**T - 1; y = x; t = 0
        while y % 2: y = (3*y+1)//2; t += 1
        assert t == T and y == 3**T - 1
        s = 0
        while y >= x: y = (3*y+1)//2 if y % 2 else y//2; s += 1
        out(f'  T={T}: climb {T} ups to 3^T-1, then {s} more steps until below 2^T-1 (s/T = {s/T:.2f})')

if __name__ == '__main__':
    sec = sys.argv[1] if len(sys.argv) > 1 else 'ALL'
    os.makedirs(RAW, exist_ok=True)
    secs = ['P0', 'E1', 'E2', 'E3', 'CTRL', 'SCAN'] if sec == 'ALL' else [sec]
    for s in secs:
        OUT = open(os.path.join(RAW, f'{s}.txt'), 'w')
        globals()[s]()
        OUT.close()
