#!/usr/bin/env python3
"""skew_adic.py -- Build 356 stand-alone verifier for the skew-adic arc (Builds 347-355).

Standard library only, exact integer / Fraction arithmetic, deterministic. Run:
    python3 -I skew_adic.py --verify

A skew ring M_{p/q} is the digit-string picture of Z_q under the chart
    eps_t = x_t mod q,   x_{t+1} = (p x_t + e(eps_t)) / q,
where the offsets e make every step exact. The checks below re-derive the arc's permanent results from
scratch and run the lethal controls (C1 = base 4 / the 4/2 ring, C2 = the critical 3/2 relay,
C3 = ghosts and their polynomial completions, 5x+1 cycles 13 and 17, B5).
"""
import sys, time, random
from fractions import Fraction as F

CHECKS = []
def check(tag, title):
    def deco(f): CHECKS.append((tag, title, f)); return f
    return deco

S2 = lambda x: bin(x).count('1')
def v(x, p):
    if x == 0: return 10**9
    k = 0
    while x % p == 0: x //= p; k += 1
    return k

class Ring:
    """constant-slope skew ring: x -> (p x + e[x mod q]) / q on integers (or residues standing for q-adics)"""
    def __init__(self, p, q, e, name):
        self.p, self.q, self.e, self.name = p, q, e, name
        for r in range(q): assert (p * r + e[r]) % q == 0
    def step(self, x): r = x % self.q; return (self.p * x + self.e[r]) // self.q
    def word(self, x, n):
        out = []
        for _ in range(n): out.append(x % self.q); x = self.step(x)
        return out
    def periodic_point(self, W):
        a, b = F(1), F(0)
        for d in W: a, b = a * F(self.p, self.q), (self.p * b + self.e[d]) / F(self.q)
        return b / (1 - a)

CEIL32 = Ring(3, 2, [0, 1], 'ceiling 3/2')
RELAY98 = Ring(9, 8, [0, 7, 6, 5, 4, 3, 2, 9], 'relay 9/8')
RING54 = Ring(5, 4, [0, 3, 2, 1], 'relay 5/4')
C1 = (4, 2)

def tc_step(x, m=3): return (m * x + 1) // 2 if x & 1 else x // 2
def tc_word(x, n, m=3):
    out = []
    for _ in range(n): out.append(x & 1); x = tc_step(x, m)
    return out
def tail(word):                                          # (1/3) sum eps_s (2/3)^s, zero tail
    return sum(F(2, 3)**s for s, e in enumerate(word) if e) / 3

# ---------------------------------------------------------------- 347: rings
@check('A1', 'flip lemma: adding D q^t leaves digits < t fixed and moves digit t by p^t D (mod q), on 3 rings')
def _():
    rng = random.Random(1)
    for R in (CEIL32, RELAY98, RING54):
        for _ in range(400):
            x = rng.randrange(-10**12, 10**12); t = rng.randrange(1, 9); D = rng.randrange(1, R.q)
            a, b = R.word(x, t + 1), R.word(x + D * R.q**t, t + 1)
            assert a[:t] == b[:t] and (b[t] - a[t] - R.p**t * D) % R.q == 0
    return '1200 random flips, 0 failures'

@check('A2', 'bijection Z/q^n <-> {0..q-1}^n on the ceiling 3/2 (n = 14), relay 9/8 (n = 5) and 5/4 (n = 7) rings')
def _():
    for R, n in ((CEIL32, 14), (RELAY98, 5), (RING54, 7)):
        M = R.q**n
        assert len({tuple(R.word(x, n)) for x in range(M)}) == M
    return '16384 / 32768 / 16384 distinct prefixes'

@check('A3', 'control C1: the 4/2 ring collapses (x -> 2x is always even): 2 prefixes at every length, not 2^n')
def _():
    for n in range(1, 12):
        pref = {tuple(((2**k) * x) % 2 for k in range(n)) for x in range(1 << n)}
        assert len(pref) == 2
    return 'prefix count 2 for n = 1..11: decoding refused'

@check('A4', 'agreement of n skew digits <=> congruence mod q^n (so transported + is an isometry and the shift stretches by exactly p/q)')
def _():
    rng = random.Random(2)
    for R in (CEIL32, RELAY98, RING54):
        for _ in range(500):
            x = rng.randrange(10**9); y = x + rng.randrange(1, 10**6) * R.q**rng.randrange(0, 6)
            n = 0
            wx, wy = R.word(x, 12), R.word(y, 12)
            while n < 12 and wx[n] == wy[n]: n += 1
            assert n == min(12, v(y - x, R.q))
    return '1500 pairs: agreement length = q-adic valuation of the difference'

@check('A5', 'the 3x+1 chart is a bijection too (variable slope; the shift is 3^U D, still odd): Z/2^n <-> {0,1}^n, n = 16')
def _():
    n = 16
    assert len({tuple(tc_word(x, n)) for x in range(1 << n)}) == 1 << n
    return '65536 distinct parity words'

# ---------------------------------------------------------------- 348: degrees and carry waves
def anf_degree(tt, nvar):
    a = list(tt)
    for i in range(nvar):
        for m in range(1 << nvar):
            if m >> i & 1: a[m] ^= a[m ^ (1 << i)]
    return max((bin(m).count('1') for m in range(1 << nvar) if a[m]), default=-1)

@check('B1', 'own bit plus the past: eps_t = b_t xor g_t(b_0..b_{t-1}); deg g_t = t on 3x+1 and 5x+1, t - 1 on the ceiling 3/2 ring (t = 2..11)')
def _():
    out = {}
    for name, wf in (('3x+1', lambda x, n: tc_word(x, n, 3)), ('5x+1', lambda x, n: tc_word(x, n, 5)), ('ceil', CEIL32.word)):
        d = []
        for t in range(2, 12):
            M = 1 << t
            tt = [wf(x, t + 1)[t] for x in range(M)]
            assert tt == [wf(x + M, t + 1)[t] ^ 1 for x in range(M)]
            d.append(anf_degree(tt, t))
        out[name] = d
    assert out['3x+1'] == list(range(2, 12)) and out['5x+1'] == list(range(2, 12)) and out['ceil'] == list(range(1, 11))
    return str(out)

@check('B2', 'full degree is cheap: the ceiling halving x -> ceil(x/2) has digits = bits of -x, g_t = OR(b_0..b_{t-1}), degree t')
def _():
    for t in range(1, 11):
        M = 1 << t; tt = []
        for x in range(M):
            y = x
            for _ in range(t): y = -((-y) // 2)
            tt.append((y & 1) ^ 0)
        assert tt == [0 if x == 0 else 1 for x in range(M)]
        assert anf_degree(tt, t) == t
    return 'OR has the full 2^t - 1 monomials and degree t: degree is not what makes 3x+1 hard'

@check('B3', 'carry waves: on the injective rings (3/2, 5/4) two different integers never meet, so a wave never dies; on 3x+1 orbits merge (y = 2 mod 3 has two preimages)')
def _():
    for R in (CEIL32, RING54):
        for x in range(1, 3000):
            for k in (0, 3, 6):
                a, b = x, x + (1 << k)
                for _ in range(40): a, b = R.step(a), R.step(b); assert a != b
    assert tc_step(3) == tc_step(10) == 5
    return 'no meeting on 3/2 and 5/4 in 9000 wave pairs; 3x+1: T(3) = T(10) = 5'

# ---------------------------------------------------------------- 349: periodic ghosts
@check('C1', 'periodic => rational, sign law: x(W) = N/(q^K - P) and every constant-slope periodic point lies in the hull [-e_max/(p - q), 0]: [-1,0], [-9,0], [-3,0]')
def _():
    for R, L, hull in ((CEIL32, 10, -1), (RELAY98, 3, -9), (RING54, 4, -3)):
        lo = F(0)
        import itertools
        for l in range(1, L + 1):
            for W in itertools.product(range(R.q), repeat=l):
                x = R.periodic_point(list(W)); assert hull <= x <= 0; lo = min(lo, x)
                M = R.q**(2 * l); r = (x.numerator * pow(x.denominator, -1, M)) % M
                assert R.word(r, l) == list(W)
        assert lo == hull
    return 'every necklace returns to itself; extremes hit -1, -9, -3 exactly'

@check('C2', 'the converse fails in a skew ring: 1, 2, 7, 1/3, 5/7 have aperiodic strings in the ceiling 3/2 ring (orbits run off to infinity)')
def _():
    for x0 in (F(1), F(2), F(7), F(1, 3), F(5, 7)):
        x = x0
        for _ in range(200):
            e = (x.numerator * pow(x.denominator, -1, 2)) % 2
            x = (3 * x + e) / 2
        assert x > 10**30
    return 'all five orbits exceed 10^30 after 200 steps: bounded orbit <=> eventually periodic string'

@check('C3', '3x+1 cones: every net-expanding necklace with L <= 14 gives a negative periodic point; the integer ones all lie on the cycles of -1, -5, -17')
def _():
    import itertools
    ints = set()
    for L in range(1, 15):
        for W in itertools.product((0, 1), repeat=L):
            U = sum(W)
            if 3**U <= 2**L: continue
            a, b = F(1), F(0)
            for e in W: a, b = (a * 3 / 2, (3 * b + 1) / 2) if e else (a / 2, b / 2)
            x = b / (1 - a); assert x < 0
            if x.denominator == 1: ints.add(int(x))
    reps = set()
    for x0 in ints:                                   # name each integer point by its cycle's largest member
        x, orb = x0, [x0]
        while True:
            x = tc_step(x)
            if x == x0: break
            orb.append(x)
        reps.add(max(orb))
    assert reps == {-1, -5, -17}, reps
    return f'{len(ints)} integer points, all on the three cycles through -1, -5, -17'

@check('C4', 'full B_{3,2}: the positive cycles {1} and {7, 9} are net-contracting (2^2 > 3, 2^5 > 27); B5 has positive cycles (lethal control)')
def _():
    def b32(y):
        if y % 2 == 0: return y // 2
        if y % 4 == 1: return (3 * y + 1) // 4
        if y % 8 == 3: return (9 * y + 5) // 8
        return (9 * y + 9) // 8
    assert b32(1) == 1 and b32(7) == 9 and b32(9) == 7
    def b5(y):
        if y % 2 == 0: return y // 2
        return (5 * y + 1) // 4 if y % 4 == 3 else (5 * y + 3) // 4
    cyc = set()
    for y0 in range(1, 200):
        y, seen = y0, []
        for _ in range(300):
            if y in seen: cyc.add(min(seen[seen.index(y):])); break
            seen.append(y); y = b5(y)
            if y > 10**12: break
    assert len([c for c in cyc if c > 0]) >= 2, cyc
    return f'B_{{3,2}} cycles 1 and (7, 9); B5 positive cycle minima {sorted(cyc)}'

# ---------------------------------------------------------------- 350/351: ringdown and the double series
@check('D1', 'the half tube survives iff its skew word is admissible: frac(K (3/2)^t) = (1/3) sum_{s >= t} eps_s (2/3)^(s - t); minimal forbidden words to length 8 are 11, 10101 and the finite family 1010^k1 (k = 2, 3, 4)')
def _():
    forb = []
    for L in range(1, 9):
        for s in range(1 << L):
            W = [s >> (L - 1 - i) & 1 for i in range(L)]
            if tail(W) < F(1, 2): continue
            if any(tail(W[i:j]) >= F(1, 2) for i in range(L) for j in range(i + 1, L + 1) if (i, j) != (0, L)): continue
            forb.append(''.join(map(str, W)))
    assert forb == ['11', '10101', '101001', '1010001', '10100001'], forb
    return 'minimal forbidden: ' + ', '.join(forb)

@check('D2', 'live classes mod 2^n = admissible words; S(n)/(3/2)^n settles near 1.551 (MEASURED, n <= 24)')
def _():
    level = [F(0)]                      # tail values of admissible words, built by prepending
    ratios = []
    for n in range(1, 25):
        new = []
        for val in level:
            for e in (0, 1):
                w = F(e, 3) + F(2, 3) * val
                if w < F(1, 2): new.append(w)
        level = new; ratios.append(len(level) / 1.5**n)
    r = ratios[-1]; assert 1.50 < r < 1.60, r
    cnt12 = sum(1 for x in range(1 << 12) if all(tail(CEIL32.word(x, 12)[t:]) < F(1, 2) for t in range(12)))
    level = [F(0)]
    for n in range(12):
        level = [F(e, 3) + F(2, 3) * w for w in level for e in (0, 1) if F(e, 3) + F(2, 3) * w < F(1, 2)]
    assert cnt12 == len(level)
    return f'S(24)/(3/2)^24 = {r:.5f}; residue count mod 2^12 = {cnt12} = admissible words'

@check('D3', 'the double-convergent series: k0 + (1/3) sum_{s<T} eps_s (2/3)^s = (2/3)^T k_T exactly, so it tends to K(k0) in R and to 0 in Z_2 (k0 = 1..300, T = 64)')
def _():
    M = 1 << 60
    for k0 in range(1, 301):
        w = CEIL32.word(k0, 64); kT = k0
        for _ in range(64): kT = CEIL32.step(kT)
        S = tail(w); assert k0 + S == F(2, 3)**64 * kT
        assert (S.numerator * pow(S.denominator, -1, M) + k0) % M == 0
    return '300 seeds exact in R and mod 2^60'

@check('D4', 'ghost identity: for a constant-digit ghost g (x -> (3x + e)/2 fixes g = -e), 2^n (x_n - g) = 3^n (x_0 - g) along a constant word')
def _():
    for e in (0, 1):
        g = -e
        for x0 in range(-50, 50):
            x0 = g + (x0 << 20)                      # x0 = g mod 2^20, so the word is e^20
            x = x0
            for n in range(1, 20):
                assert x % 2 == e % 2; x = (3 * x + e) // 2
                assert 2**n * (x - g) == 3**n * (x0 - g)
    return 'exact on 200 seeds x 19 steps: the cell survivor is the ghost plus a (3/2)^n blow-up of the offset'

@check('D5', 'record law: depth of 2^B on the half tube is B + depth(3^B), so even cores reduce to odd cores; 2^B always rides 0^B')
def _():
    def depth(k, cap=400):
        w = CEIL32.word(k, cap)
        for m in range(1, cap + 1):
            if any(tail(w[t:m]) >= F(1, 2) for t in range(m)): return m - 1
        return cap
    for B in range(1, 12):
        assert CEIL32.word(1 << B, B) == [0] * B
        assert depth(1 << B, 80) == B + depth(3**B, 80)
    return 'depth(2^B) = B + depth(3^B) for B <= 11'

# ---------------------------------------------------------------- 352/353: duality and the 3-adic mirror
@check('E1', '3-adic mirror M_{2/3}: x -> (2x - tau)/3 is a prefix bijection on Z/3^n (n = 7)')
def _():
    def word3(x, n):
        out = []
        for _ in range(n): t = (2 * x) % 3; out.append(t); x = (2 * x - t) // 3
        return out
    n = 7
    assert len({tuple(word3(x, n)) for x in range(3**n)}) == 3**n
    return '2187 distinct prefixes'

@check('E2', 'integers with every mirror digit in {0,1} are exactly {0, -1} (all |x| <= 20000; PROVED by contraction to {-2,-1,0,1})')
def _():
    good = []
    for x0 in range(-20000, 20001):
        x, ok = x0, True
        while x not in (-2, -1, 0, 1):
            t = (2 * x) % 3
            if t == 2: ok = False; break
            x = (2 * x - t) // 3
        if ok and x in (0, -1): good.append(x0)
    assert good == [-1, 0]
    return 'exactly [-1, 0]'

@check('E3', 'the mirror runs the ceiling map backward: x(W) has word W^inf in Z_2 and (reversed W)^inf under the mirror in Z_3 (all words L <= 7)')
def _():
    import itertools
    def word3(x, n):
        out = []
        for _ in range(n):
            M = 3**60; r = (x.numerator * pow(x.denominator, -1, M)) % M
            t = (2 * r) % 3; out.append(t); x = (2 * x - t) / 3
        return out
    bad = 0; tot = 0
    for L in range(1, 8):
        for W in itertools.product((0, 1), repeat=L):
            x = CEIL32.periodic_point(list(W)); tot += 1
            w3 = word3(x, 2 * L)
            if w3 != list(W[::-1]) * 2: bad += 1
    assert bad == 0, bad
    return f'{tot} words: Z_3 word is the reversed W, repeated'

@check('E4', 'odometer 2, 6, 18, 54: trit d_k of 2^n depends only on n mod 2*3^k and the three children a_{k-1} = 0, 1, 2 carry three different d_k (k = 1..6)')
def _():
    for k in range(1, 7):
        P = 2 * 3**k; M = 3**(k + 1)
        d = [(pow(2, n + P, M) // 3**k) % 3 for n in range(P)]
        d2 = [(pow(2, n + 2 * P, M) // 3**k) % 3 for n in range(P)]
        assert d == d2
        for n in range(P // 3):
            assert len({d[(n + s * P // 3) % P] for s in range(3)}) == 3
    return 'exact triangular odometer through 2*3^6 = 1458'

@check('E5', 'leading-digit law of rational base 3/2 (digits {0,1,2}): every N >= 1 ends in digit 2, and N is recovered as sum d_i/2 (3/2)^i (N <= 5000)')
def _():
    for N in range(1, 5001):
        x, d = N, []
        while x: t = (2 * x) % 3; d.append(t); x = (2 * x - t) // 3
        assert d[-1] == 2 and sum(F(di, 2) * F(3, 2)**i for i, di in enumerate(d)) == N
    return '5000 expansions'

# ---------------------------------------------------------------- 354: mirrors
@check('F1', 'rigidity: among integer affine maps y -> a y + b (|a| <= 4, |b| <= 40) on the relay, only identity and the flip -14 - y conjugate both relay letters')
def _():
    sols = []
    for a in range(-4, 5):
        if a == 0: continue
        for b in range(-40, 41):
            okL = all(a * ((9 * y + 5) // 8) + b == ((9 * (a * y + b) + (5 if (a * y + b) % 8 == 3 else 9)) // 8)
                      and (a * y + b) % 8 in (3, 7) for y in range(3, 3000, 8))
            okl = all(a * ((9 * y + 9) // 8) + b == ((9 * (a * y + b) + (5 if (a * y + b) % 8 == 3 else 9)) // 8)
                      and (a * y + b) % 8 in (3, 7) for y in range(7, 3000, 8))
            if okL and okl: sols.append((a, b))
    assert sols == [(-1, -14), (1, 0)], sols
    return f'solutions {sols}'

@check('F2', 'the mirror constant -(e0 + e1)/(p - q): B5 gets -4 - y (ghosts -1 <-> -3); B_{5,2} gets -6/17 - y, which does not keep integers')
def _():
    assert F(-(1 + 3), 5 - 4) == -4 and -4 - (-1) == -3
    c = F(-(1 + 5), 25 - 8)
    assert c == F(-6, 17) and c.denominator != 1
    return 'B5: -4 - y; B_{5,2}: -6/17 - y'

@check('F3', 'the parity-chart shift sigma(x) = ((1 + 2e0) x + e0)/2 reproduces T on 3x+1 (x and its parity) for 5000 integers and on rationals -1, -5, -17, 76/5, 251/13')
def _():
    def par(x): return (x.numerator * pow(x.denominator, -1, 2)) % 2
    for x in list(map(F, range(-2500, 2500))) + [F(76, 5), F(251, 13), F(7, 3)]:
        e = par(x); s = ((1 + 2 * e) * x + e) / 2
        assert s == ((3 * x + 1) / 2 if e else x / 2)
    return 'step law exact on every test point'

@check('F4', '3x+1 has no affine mirror: no y -> a y + b (a = +-1, |b| <= 60) swaps x/2 and (3x+1)/2 on parities')
def _():
    for a in (-1, 1):
        for b in range(-60, 61):
            if a == 1 and b == 0: continue
            if all(a * (x // 2) + b == ((3 * (a * x + b) + 1) // 2 if (a * x + b) & 1 else (a * x + b) // 2)
                   and (a * x + b) % 2 == 1 for x in range(0, 400, 2)): raise AssertionError((a, b))
    return 'no swapping map: the slopes 1/2 and 3/2 differ, so no reflection can trade them'

@check('F5', 'cycle words: -17 = 11110111000, 76/5 = 00111, 251/13 = 11101100 on 3x+1; 13 = 1110000, 17 = 1100100 on 5x+1 (control)')
def _():
    def par(x): return (x.numerator * pow(x.denominator, -1, 2)) % 2
    def cyc(x0, m):
        x, W = x0, []
        while True:
            e = par(x); W.append(e); x = (m * x + 1) / 2 if e else x / 2
            if x == x0: return ''.join(map(str, W))
    got = {s: cyc(x, m) for s, x, m in (('-17', F(-17), 3), ('76/5', F(76, 5), 3), ('251/13', F(251, 13), 3), ('13', F(13), 5), ('17', F(17), 5))}
    assert got == {'-17': '11110111000', '76/5': '00111', '251/13': '11101100', '13': '1110000', '17': '1100100'}, got
    return str(got)

# ---------------------------------------------------------------- 355: weights
@check('G1', 'infinite-range variation: -1/3 has ceiling word 1 0^inf and bits 1010...; 0 has 0^inf and bits 0000...')
def _():
    M = 1 << 80; x = (-pow(3, -1, M)) % M
    assert CEIL32.word(x, 70) == [1] + [0] * 69 and all((x >> i & 1) == (i % 2 == 0) for i in range(80))
    return 'words differ at digit 0 only, bits at every even place'

@check('G2', 's_min^odd(m) = least popcount of an odd residue mod 2^m with an admissible word: 1, 2, 3 first at m = 1, 4, 10; minimizers 1, 5 (or 9), 13 kin')
def _():
    first, mins = {}, {}
    for m in range(1, 13):
        best = None
        for r in range(1, 1 << m, 2):
            w = CEIL32.word(r, m)
            if all(tail(w[t:]) < F(1, 2) for t in range(m)):
                s = S2(r)
                if best is None or s < best[0]: best = (s, r)
        first.setdefault(best[0], m); mins[m] = best
    assert first == {1: 1, 2: 4, 3: 10}, first
    return f'first reached: {first}; minimizers {[mins[m][1] for m in (1, 4, 10)]}'

@check('G3', 'the weight potential has infinite range but sup L^k 1 = max M_k: the cheapest admissible extension of any word costs at most one extra 1-bit per step (zero child always free)')
def _():
    for m in range(1, 12):
        for r in range(1 << m):
            w = CEIL32.word(r, m)
            if all(tail(w[t:]) < F(1, 2) for t in range(m)):
                lifts = [r, r + (1 << m)]
                ws = [CEIL32.word(z, m + 1) for z in lifts]
                assert ws[0][m] != ws[1][m]               # one child per digit
                assert any(ww[m] == 0 for ww in ws)       # a 0-digit child exists, and 0 never breaks admissibility
    return 'every admissible node has exactly one child per digit; the 0 child is always legal'

# ---------------------------------------------------------------- lethal controls
@check('L1', 'C2 (critical 3/2 relay u -> (3u -+ 1)/2, full alphabet): every odd u >= 3 relays forever (300 steps, u < 2000)')
def _():
    for u0 in range(3, 2000, 2):
        u = u0
        for _ in range(300):
            a = (3 * u - 1) // 2; u = a if a % 2 else a + 1
            assert u % 2 and u > 0
    return '999 eternal odd orbits: full alphabet means no slivering'

@check('L2', 'C3 ghosts and completions: -5 + 8^K t relays >= K long steps (K <= 30, t <= 40); -5 = L^inf, -9 = l^inf')
def _():
    def relay(y, cap):
        n = 0
        while n < cap and y % 8 in (3, 7): y = (9 * y + (5 if y % 8 == 3 else 9)) // 8; n += 1
        return n
    assert (9 * -5 + 5) // 8 == -5 and (9 * -9 + 9) // 8 == -9
    for K in range(1, 31):
        for t in range(1, 41): assert relay(-5 + 8**K * t, K + 5) >= K
    return 'every finite depth is reachable; infinite depth only on the ghosts'

@check('L3', 'C1 base 4: 4^m has base-4 digits {0,1} for every m <= 500 (the commensurable family that every #406 tool must fail on)')
def _():
    for m in range(501):
        x = 4**m
        while x: x, r = divmod(x, 4); assert r in (0, 1)
    return '501 members'

@check('L4', '5x+1 cycles 13 and 17: 5^3 < 2^7, so the pure cone drops them at step 7, yet their minima are 13 and 17 (the floor is load-bearing)')
def _():
    for c in (13, 17):
        x, mn, U = c, c, 0
        for s in range(7):
            if x & 1: U += 1
            x = tc_step(x, 5); mn = min(mn, x)
        assert x == c and U == 3 and 5**3 < 2**7 and mn == c
    return 'both are 7-step cycles with 3 odd steps'

@check('L5', 'B5 relay ring 5/4: 2^m of 4^m residues run m relay steps (m <= 8), the same 2-children slivering as B_{3,2}')
def _():
    for m in range(1, 9):
        M = 4**m; alive = 0
        for y0 in range(M):
            y, ok = y0, True
            for _ in range(m):
                if y % 2 == 0: ok = False; break
                y = (5 * y + 1) // 4 if y % 4 == 3 else (5 * y + 3) // 4
            alive += ok
        assert alive == 2**m
    return 'exactly 2^m live classes'

def verify(out=print):
    ok = True; n = 0; t_all = time.perf_counter()
    for tag, title, fn in CHECKS:
        t0 = time.perf_counter()
        try: msg = fn(); good = True
        except AssertionError as e: msg = f'ASSERTION FAILED {e}'; good = False
        ok &= good; n += good
        out(f"  [{'ok' if good else 'FAIL'}] {tag}  {title}  ({time.perf_counter() - t0:.3f} s)\n         -> {msg}")
    out(f'VERIFY {"PASSED" if ok else "FAILED"}: {n} of {len(CHECKS)} checks in {time.perf_counter() - t_all:.2f} s')
    return ok

if __name__ == '__main__':
    if '--verify' in sys.argv: sys.exit(0 if verify() else 1)
    print(__doc__)
