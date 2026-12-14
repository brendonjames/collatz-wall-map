#!/usr/bin/env python3
"""universal_seam.py -- executable companion to UNIVERSAL_SEAM_SPEC.md (Build 322) and UNIVERSAL_SEAM_SPEC_V2.md (Build 356:
checks K1-K15 for the skew-adic arc 347-355 and the bridges 323/329/330/335/336).

Standard library only, exact integer / rational arithmetic. Run:
    python3 -I universal_seam.py --verify          (all checks, about a minute)
    python3 -I universal_seam.py --list            (the instance table)

It instantiates CantorSeamInstance for the six open instances and the three lethal controls, and re-verifies
every formal claim the spec makes that is cheap enough to re-check: slivering counts, digit extraction, the
known finite results each instance carries, the controls' infinite families, one witness per impossibility
theorem, and the positive-pillar mechanisms. Grader functions from harness294/blindspot_harness.py are reused
when that file is next door (it is in this campaign); otherwise those few checks are reported as SKIPPED.
"""
import sys, os, math, random
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'harness294'))
try:
    import blindspot_harness as BH
except Exception:                                   # keep the verifier usable on its own
    BH = None

S2 = lambda x: bin(x).count('1')
def v(x, p):
    if x == 0: return 10**9
    k = 0
    while x % p == 0: x //= p; k += 1
    return k
def digits(x, b):
    out = []
    while x: x, r = divmod(x, b); out.append(r)
    return out
def in_digit_set(x, b, D=(0, 1)): return all(d in D for d in digits(x, b))
def order(a, p):
    k, x = 1, a % p
    while x != 1: x = x * a % p; k += 1
    return k

# ---------------------------------------------------------------- the schema
class CantorSeamInstance:
    """One (p, q)-digit-set intersection problem.
    place    : the completion where the digit set lives ('Z_3', 'Z_2', 'Z_5', 'R')
    base     : the expansion base, as a string
    lifts    : lifts per node of the residue tree; kept: lifts kept per node (always 2 here)
    target   : Type I (thin orbit {2^n}), II (negative integers / real survivors), III (bounded binary weight)
    status   : what is known; open_question: the pointwise statement that is the empty cell (None for controls)"""
    def __init__(self, key, name, place, base, digitset, lifts, kept, target, status, open_question, control=False):
        self.__dict__.update(locals()); del self.__dict__['self']
    def row(self):
        kp = f"{self.kept} of {self.lifts}" if self.kept is not None and self.lifts is not None else ('cone, not a digit set' if self.lifts else 'no slivering')
        return f"| {self.key} | {self.name} | {self.place} | {self.base} | {self.digitset} | {kp} | {self.target} | {self.status} |"

INSTANCES = [
    CantorSeamInstance('I1', '#406: 2^n with base-3 digits {0,1}', 'Z_3', '3', '{0,1} of {0,1,2}', 3, 2, 'Type I: {2^n}',
                       'only n = 0, 2, 8 for n <= 10^11; weight >= 16, co-weight <= D-8, runs >= 4', 'is 2^n in the set for some n > 8?'),
    CantorSeamInstance('I2', 'B_{3,2} infinite relay', 'Z_2', '8/9', '{0,1} of {0..7}', 8, 2, 'Type II: integers <= -2',
                       's_min exact to m = 78; weight <= 49 => <= 78 steps', 'does some negative integer <= -2 have all digits in {0,1}?'),
    CantorSeamInstance('I3', 'B_{3,2} full excursion cone', 'Z_2', '4-child tree', 'stay-above cone', 4, None, 'Type III: bounded weight',
                       'weight <= 25 => drop within 95 returns, every y0 >= 10', 'does e_min(m) -> infinity?'),
    CantorSeamInstance('I4', 'multi-bit #406: 2^i + 2^j (+2^k) in base-3 {0,1}', 'Z_3', '3', '{0,1}', 3, 2, 'Type III: binary weight 2, 3',
                       '9 pairs (j <= 10^5), 39 triples (k <= 5000); weight 2 = {10,12,36} all j (320)', 'two-bit weight 4 with i >= 301; all weights'),
    CantorSeamInstance('I5', 'base-5 {0,1} powers of 2', 'Z_5', '5', '{0,1} of {0..4}', 5, 2, 'Type I: {2^n}',
                       'only n = 0 for n <= 10^10; R <= 3 closed; twin 2^i+2^j = 5^a+5^b only 6, 130', 'is 2^n in the set for some n > 0?'),
    CantorSeamInstance('I6', '3/2 half tube {(3/2)^t x} in [0,1/2)', 'R', '3/2 (parity word of ceil(3k/2))', 'tails sum_s e_(t+s)(2/3)^s < 3/2', 2, '"no 11"', 'Type II: real survivors',
                       'every x in [1, 10^10) exits within 77 steps', 'does any x > 0 stay forever?'),
    CantorSeamInstance('C1', 'base-4 powers (commensurable)', 'Z_2 (not a unit)', '4', '{0,1}', None, None, 'Type I',
                       'INFINITE: 2^(2m) = 4^m for every m', None, control=True),
    CantorSeamInstance('C2', 'critical 3/2 odd relay / tube gap (1/3,2/3)', 'Z_2 and R', '2/3', '{0,1} of {0,1} (full)', 2, 2, 'Type II',
                       'INFINITE: every odd u >= 3 relays forever; xi(u)/4 never leaves the tube', None, control=True),
    CantorSeamInstance('C3', 'ghost completions: -5, -9 in Z_2; integer-constant polynomials', 'Z_2 / Z[t]', '8/9', '{0,1}', 8, 2, 'targets enlarged',
                       'INFINITE: 0^inf, 1^inf, and -5 + 8^K t for every K', None, control=True),
]

# ---------------------------------------------------------------- relay / digit helpers
def relay32(y, cap=10**6):
    n, word = 0, []
    while n < cap and y % 8 in (3, 7):
        word.append('L' if y % 8 == 3 else 'l'); y = (9 * y + (5 if y % 8 == 3 else 9)) // 8; n += 1
    return n, ''.join(word)
def digits89(Z, n):              # Z in Z_2 (here an integer), base-(8/9) digits: d = Z mod 8, Z <- (9Z - d)/8
    out = []
    for _ in range(n): d = Z % 8; out.append(d); Z = (9 * Z - d) // 8
    return out
def relay5(y, cap=10**6):
    n = 0
    while n < cap and y % 2 == 1:
        y = (5 * y + (1 if y % 4 == 3 else 3)) // 4; n += 1
    return n
def digits45(Z, n):
    out = []
    for _ in range(n): d = Z % 4; out.append(d); Z = (5 * Z - d) // 4
    return out
def step32(u): return (3 * u - 1) // 2 if u % 4 == 1 else (3 * u + 1) // 2
def R32(y):
    if y % 2 == 0: return y // 2
    r = y % 8
    if r in (1, 5): return (3 * y + 1) // 4
    return (9 * y + 5) // 8 if r == 3 else (9 * y + 9) // 8

# ---------------------------------------------------------------- the checks
CHECKS = []
def check(tag, title):
    def deco(f): CHECKS.append((tag, title, f)); return f
    return deco

@check('S1', 'slivering, #406 base 3: exactly 2^k exponent classes mod 2*3^k, 2 of 3 lifts per node (k = 1..5)')
def _():
    for k in range(1, 6):
        M, per, pper = 3**(k + 1), 2 * 3**k, 2 * 3**(k - 1)
        S = {n for n in range(per) if in_digit_set(pow(2, n, M) + M, 3) and digits(pow(2, n, M) + M, 3)[:k + 1] and all(d < 2 for d in digits(pow(2, n, M), 3) + [0] * (k + 1))}
        S = {n for n in range(per) if all(d < 2 for d in (digits(pow(2, n, M), 3) + [0] * (k + 1))[:k + 1])}
        P = {n for n in range(pper) if all(d < 2 for d in (digits(pow(2, n, 3**k), 3) + [0] * k)[:k])}
        assert len(S) == 2**k, (k, len(S))
        assert all(sum((n + j * pper) in S for j in range(3)) == 2 for n in P)
    return '2, 4, 8, 16, 32 classes; every node keeps exactly 2 of 3'

@check('S2', 'slivering, base 5: exactly 2^k exponent classes mod 4*5^k, 2 of 5 lifts per node (k = 1..4)')
def _():
    for k in range(1, 5):
        M, per, pper = 5**(k + 1), 4 * 5**k, 4 * 5**(k - 1)
        S = {n for n in range(per) if all(d < 2 for d in (digits(pow(2, n, M), 5) + [0] * (k + 1))[:k + 1])}
        P = {n for n in range(pper) if all(d < 2 for d in (digits(pow(2, n, 5**k), 5) + [0] * k)[:k])}
        assert len(S) == 2**k and all(sum((n + j * pper) in S for j in range(5)) == 2 for n in P)
    return '2, 4, 8, 16 classes; 2 of 5 per node'

@check('S3', 'slivering, B_{3,2}: residues mod 8^k running k long steps number exactly 2^k (k = 0..5)')
def _():
    for k in range(6):
        assert sum(1 for r in range(8**k) if relay32(r, k)[0] >= k) == 2**k
    return '1, 2, 4, 8, 16, 32'

@check('S4', 'slivering, backward odd preimages: 2^k of 3^k exponent words keep every preimage off 3Z (k = 1..6, from 1, 5, 7)')
def _():
    for x0 in (1, 5, 7):
        alive = [x0]
        for k in range(1, 7):
            new = []; adm = 0
            for x in alive:
                for a in range(1, 7):
                    if (2**a * x) % 3 != 1: continue
                    adm += 1; y = (2**a * x - 1) // 3
                    if y % 3: new.append(y)
            assert adm == 3 * len(alive) and len(new) == 2**k; alive = new
    return '2 of 3 at every node, from three different roots'

@check('S5', 'slivering, B5: residues mod 4^k running k relay steps number exactly 2^k (k = 0..7)')
def _():
    for k in range(8):
        assert sum(1 for r in range(4**k) if relay5(r, k) >= k) == 2**k
    return '2 of 4 per node'

@check('D1', 'base-(8/9) digits: relay length = (leading {0,1} digits of Z = -(y0+5)/4) + 1, all y0 = 3 mod 4 below 2^16 + 2000 random 200-bit seeds')
def _():
    rnd = random.Random(322)
    seeds = list(range(3, 1 << 16, 4)) + [rnd.getrandbits(200) | 3 for _ in range(2000)]
    for y in seeds:
        n, _w = relay32(y); Z = -(y + 5) // 4; d = digits89(Z, n + 2)
        lead = 0
        while lead < len(d) and d[lead] in (0, 1): lead += 1
        assert n == lead + 1, (y, n, lead)
    return f'{len(seeds)} seeds, 0 mismatches'

@check('D2', 'ghosts: Z(-5) = 0 has all digits 0 (word L^inf), Z(-9) = 1 has all digits 1 (word l^inf)')
def _():
    assert digits89(0, 200) == [0] * 200 and digits89(1, 200) == [1] * 200
    for m in (5, 50, 300):
        assert relay32(8**m - 5, m)[1] == 'L' * m and relay32(8**m - 9, m)[1] == 'l' * m
    return '0^inf and 1^inf; their residues run pure single-letter words'

@check('D3', 'base-(2/3) digits of the critical 3/2 relay: Z = -(u-1)/2, d = Z mod 2 is always a legal digit, and d = 0 <=> u = 1 mod 4')
def _():
    for u in range(-4001, 4002, 2):
        Z = -(u - 1) // 2; x = u
        for _ in range(30):
            d = Z % 2; assert (d == 0) == (x % 4 == 1)
            Z = (3 * Z - d) // 2; x = step32(x); assert x % 2 == 1
    return 'full alphabet {0,1} of {0,1}: nothing is ever sliced away'

@check('D4', 'base-(4/5) digits of B5: Z = -(y+1)/2, relay length = (leading {0,1} digits) + 1 on odd y < 2^15')
def _():
    for y in range(1, 1 << 15, 2):
        n = relay5(y, 200); Z = -(y + 1) // 2; d = digits45(Z, n + 2); lead = 0
        while lead < len(d) and d[lead] in (0, 1): lead += 1
        assert n == lead + 1, (y, n, lead)
    return '16384 odd seeds, 0 mismatches'

@check('I1', '#406: 2^n has base-3 digits in {0,1} only for n = 0, 2, 8 (n <= 3000)')
def _():
    sol = [n for n in range(3001) if in_digit_set(2**n, 3)]
    assert sol == [0, 2, 8], sol
    return str(sol)

@check('I2', 'B_{3,2} weight tree: s_min(m) for m <= 23 from the exact tree T_<=18 equals Build 293/319')
def _():
    K = 18; P9 = [9**i for i in range(80)]; smin = {}
    st = [(0, 0, 0)]
    while st:
        m, z, w = st.pop(); smin[m] = min(smin.get(m, 99), w)
        for lp in (0, 1):
            b = ((7 if lp else 3) - z) & 7; w2 = w + S2(b)
            if w2 <= K: st.append((m + 1, (9 * (z + P9[m] * b) + (9 if lp else 5)) >> 3, w2))
    ref = [2, 4, 4, 6, 6, 8, 8, 9, 10, 10, 11, 11, 12, 13, 14, 14, 15, 16, 16, 17, 17, 18, 18]
    got = [smin[m] for m in range(1, 24)]
    assert got == ref and max(smin) == 23
    return 's_min(1..23) = ' + ' '.join(map(str, got))

@check('I3', 'B_{3,2} full convergence on a window: every y0 in [10, 2^17) drops below itself under the return map')
def _():
    worst = 0
    for y0 in range(10, 1 << 17):
        y, t = y0, 0
        while True:
            y = R32(y); t += 1
            if y < y0: break
            assert t < 10**5
        worst = max(worst, t)
    return f'max returns to drop = {worst}'

@check('I4', 'multi-bit #406: exactly 9 pairs 2^i + 2^j with base-3 digits {0,1} for j <= 400, largest 2^8 + 2^11')
def _():
    P = [(i, j) for j in range(1, 401) for i in range(j) if in_digit_set(2**i + 2**j, 3)]
    assert len(P) == 9 and max(P, key=lambda p: p[1]) == (8, 11)
    return str(P)

@check('I5', 'weight-2 identity 2^i + 2^j = 3^a + 3^b: census j <= 500 gives {10, 12, 36}; every arithmetic fact of the hand proof (Build 320)')
def _():
    S = {3**a + 3**b: (a, b) for b in range(330) for a in range(b)}
    sol = sorted({2**i + 2**j for j in range(1, 501) for i in range(j) if 2**i + 2**j in S})
    assert sol == [10, 12, 36]
    assert pow(2, 9, 27) == 26 and order(2, 27) == 18 and 2**9 + 1 == 27 * 19
    assert pow(3, 9, 19) == 18 and order(3, 19) == 18 and 3**9 + 1 == 4 * 7 * 19 * 37 and {pow(2, k, 7) for k in range(9)} == {1, 2, 4}
    assert 9**3 + 1 == 2 * 5 * 73 and order(2, 73) == 9 and order(9, 7) == 3
    assert 3**9 - 1 == 2 * 13 * 757 and order(3, 19) == 18 and order(2, 757) == 756 and pow(2, 252, 757) != 1
    return 'a >= 3: 27 -> 19 -> 7;  a = 2: 7, 73 and 19, 757 -- all facts hold'

@check('I6', 'base 5: 2^n with base-5 digits {0,1} only n = 0 (n <= 3000); twin 2^i + 2^j = 5^a + 5^b only {6, 130} (j <= 400)')
def _():
    assert [n for n in range(3001) if in_digit_set(2**n, 5)] == [0]
    S = {5**a + 5**b for b in range(200) for a in range(b)}
    assert sorted({2**i + 2**j for j in range(1, 401) for i in range(j) if 2**i + 2**j in S}) == [6, 130]
    assert order(2, 25) == 20 and 2**10 + 1 == 25 * 41 and pow(5, 10, 41) == 40 and 5**10 + 1 == 2 * 13 * 41 * 9161
    assert 2**30 + 1 == 25 * 13 * 41 * 61 * 1321 and order(5, 61) == 30 and pow(5, 15, 61) == 60
    return 'a >= 2 relay 41 -> 13 -> 61 facts hold'

def half_tube_depth_cell(k, closed=False):
    A, B, D, t, best = 0, 1, 2, 0, 0
    stack = []
    while True:
        e = k & 1
        if closed and e == 1 and A == 0: stack.append(((3 * k - 1) // 2, D, D, 2 * D, t + 1))
        A2, B2 = max(3 * A - e * D, 0), min(3 * B - e * D, D)
        k, D, t, A, B = (3 * k + e) // 2, 2 * D, t + 1, A2, B2
        if (A > B) if closed else (A >= B): break
    best = t
    for (kk, a, b, d, tt) in stack:             # closed-variant points, followed exactly
        while True:
            e = kk & 1; a2, b2 = max(3 * a - e * d, 0), min(3 * b - e * d, d)
            kk, d, tt, a, b = (3 * kk + e) // 2, 2 * d, tt + 1, a2, b2
            if a > b: break
        best = max(best, tt)
    return best
def half_tube_depth_generic(k, closed=False, cap=200):
    P = [(F(k), False, F(k + 1), True)]; t = 0
    while P and t < cap:
        Q = []
        for a, ao, b, bo in P:
            for n in range(math.floor(a) - 1, math.floor(b) + 2):
                lo, lo_o, hi, hi_o = F(n), False, F(n) + F(1, 2), not closed
                c, co, d, do = a, ao, b, bo
                if lo > c or (lo == c and lo_o): c, co = lo, lo_o
                if hi < d or (hi == d and hi_o): d, do = hi, hi_o
                if c < d or (c == d and not co and not do): Q.append((c, co, d, do))
        if not Q: return t
        P = [(a * F(3, 2), ao, b * F(3, 2), bo) for a, ao, b, bo in Q]; t += 1
    return t

@check('I7', '3/2 half tube: the one-piece-per-cell engine equals a plain rational interval engine on cells 1..120 (half-open and closed); T_max on [1, 10^4) = 39 at k = 8101')
def _():
    for closed in (False, True):
        for k in range(1, 121):
            assert half_tube_depth_cell(k, closed) == half_tube_depth_generic(k, closed), (k, closed)
    T = [half_tube_depth_cell(k) for k in range(1, 10**4)]
    assert max(T) == 39 and T.index(39) + 1 == 8101
    return 'engines agree; record 39 at 8101'

@check('C1', 'control C1 (commensurable base 4): 4^m = 2^(2m) has base-4 digits {0,1} for every m <= 400 -- an infinite family')
def _():
    assert all(in_digit_set(2**(2 * m), 4) for m in range(401))
    return 'no slivering possible: 2 is not a unit mod 4'

def xi_enclosure(u0, T=60):
    us = [u0]
    for _ in range(T): us.append(step32(us[-1]))
    s = F(u0) + sum(F(2, 3)**(t + 1) * F(-1 if us[t] % 4 == 1 else 1, 2) for t in range(T))
    return s - F(2, 3)**T, s + F(2, 3)**T
@check('C2', 'control C2 (critical 3/2 relay): every odd |u| <= 10^4 maps to an odd number; xi(u0)/4 stays in [0,1/3] u [2/3,1] mod 1 for 45 steps, u0 = 3..61')
def _():
    assert all(step32(u) % 2 for u in range(-10001, 10002, 2))
    for u0 in range(3, 62, 2):
        lo, hi = xi_enclosure(u0)
        assert u0 - 1 <= lo and hi <= u0 + 1
        for t in range(45):
            a, b = lo * F(3, 2)**t / 4, hi * F(3, 2)**t / 4
            fa, fb = a - math.floor(a), b - math.floor(b)
            if math.floor(a) == math.floor(b): assert fb <= F(1, 3) or fa >= F(2, 3)
            else: assert fa >= F(2, 3) and fb <= F(1, 3)
    return 'lambda*rho = 1, centred gap, and still one eternal survivor per odd integer'

@check('C3', 'control C3 (ghost completions): -5 + 8^K t runs >= K long steps for every t >= 1 (K <= 40, t <= 60) -- the polynomial runaway the ordered-ring barrier is built on; a pure L-run is exactly floor(v2(y+5)/3) <= bits/3 long')
def _():
    for K in range(1, 41):
        for t in range(1, 61):
            assert relay32(-5 + 8**K * t, K + 50)[0] >= K
    for y in range(3, 1 << 15, 8):
        n, w = relay32(y)
        Lrun = len(w) - len(w.lstrip('L'))
        assert Lrun == min(n, v(y + 5, 2) // 3) or w.startswith('L' * (v(y + 5, 2) // 3))
        assert v(y + 5, 2) // 3 <= (y + 5).bit_length() // 3
    return 'every finite depth is reachable by integers; infinite depth only by the ghosts'

# ---- the seven impossibility theorems: one executable witness each
@check('T1', 'impossibility 1 (ordered-ring / algebraic identity): the runaway -5 + 8^K t is affine in t for K steps; the evaluation f(q) = f(3) mod (q - 3) is a tautology for random {0,1} polynomials')
def _():
    t0 = 7; K = 12; y = -5 + 8**K * t0
    for k in range(K):
        assert y == -5 + 9**k * 8**(K - k) * t0; y = (9 * y + 5) // 8
    rnd = random.Random(1)
    for _ in range(300):
        cf = [rnd.randint(0, 1) for _ in range(30)]; q = rnd.choice([-7, -2, 2, 5, 11, 100])
        fq = sum(c * q**i for i, c in enumerate(cf)); f3 = sum(c * 3**i for i, c in enumerate(cf))
        assert (fq - f3) % (q - 3) == 0
    return 'both hold identically: nothing in them sees integers'

@check('T2', 'impossibility 2 (sublinear potentials): an arbitrary F of (S2, v2(y+5), v2(y+9)) at window log2(y)/160 is killed by the two-link state-collision cycle (Build 292)')
def _():
    if BH is None: return 'SKIPPED (blindspot_harness.py not found)'
    rnd = random.Random(160); table = {}
    def Fv(y):
        key = (S2(y), BH.v2(y + 5), BH.v2(y + 9))
        if key not in table: table[key] = rnd.uniform(-50, 50)
        return table[key]
    phi = lambda y: BH.log2(y) + Fv(y)
    res = BH.audit_b32_potential(phi, lambda y: max(1, y.bit_length() // 160))
    assert res['verdict'].startswith('KILLED'), res['verdict']
    return f"{res['verdict']} (bucket {res['bucket']})"

@check('T3', 'impossibility 3 (single place / congruence sieves): a 16-prime sieve coprime to 6 is fooled by a repeated-exponent anchor at weights 4, 6, 8; the (193, 257) exact-valuation ping-pong kills the one-pair ghost')
def _():
    out = []
    if BH is not None:
        pr = [5, 7, 13, 19, 37, 73, 109, 757, 530713, 17, 163, 193, 257, 433, 577, 65537]
        for w in (4, 6, 8):
            r = BH.audit_congruence_sieve(pr, w); assert r['verdict'] == 'KILLED_BY_ANCHOR'; out.append(f'w={w}: anchor n={r["witness"][0]}')
    # 2^9 (2^a - 1) = 3^y (3^c - 1): v2 pins v2(3^c - 1) = 9 -> c even with v2(c) = 7
    assert all((v(3**c - 1, 2) == 9) == (v(c, 2) == 7) for c in range(2, 1200, 2))
    # 128 | c -> 3^128 - 1 | 3^c - 1 -> 193 | 3^c - 1 -> 193 | 2^a - 1 -> ord_193(2) | a
    assert (3**128 - 1) % 193 == 0 and order(2, 193) == 96
    # 96 | a -> 2^96 - 1 | 2^a - 1 -> 257 | 2^a - 1 -> 257 | 3^c - 1 -> ord_257(3) = 256 | c, contradicting v2(c) = 7
    assert (2**96 - 1) % 257 == 0 and order(3, 257) == 256
    return '; '.join(out) + ('; ' if out else '') + 'ping-pong 193 -> 257 forces 256 | c against v2(c) = 7'

@check('T4', 'impossibility 4 (heights): super-increasing {2,3} cascades exist at every precision (Build 287), so {2,3} heights are superlinear in the number of terms')
def _():
    if BH is None: return 'SKIPPED (blindspot_harness.py not found)'
    out = []
    for K, N in ((4, 300), (6, 600)):
        V, nt, tb = BH.check_cascade(K, N); out.append(f'K={K}: {nt} terms, tail {tb} bits')
    return '; '.join(out)

@check('T5', 'impossibility 5 (density / spectral): the base-3 {0,1} set is equidistributed mod 8 (D = 14) and the L <-> l mirror y -> -14 - y conjugates the two letters exactly')
def _():
    cnt = [0] * 8
    for m in range(1 << 14):
        x = sum(3**i for i in range(14) if m >> i & 1); cnt[x % 8] += 1
    assert max(cnt) - min(cnt) <= 2**14 // 8 // 10, cnt
    for y in range(3, 20000, 8):
        z = -14 - y; assert z % 8 == 7 and -14 - (9 * y + 5) // 8 == (9 * z + 9) // 8
    return f'class counts mod 8 = {cnt}; mirror exact'

@check('T6', 'impossibility 6 (dense meters): 2^(3m+2) - 9 has 3 bit-runs and a single 0-bit for every m, yet relays >= m long steps')
def _():
    for m in range(1, 80):
        y = 2**(3 * m + 2) - 9; b = bin(y)[2:]
        runs = sum(1 for i in range(len(b)) if i == 0 or b[i] != b[i - 1])
        assert runs == 3 and b.count('0') == 1 and relay32(y, 10**4)[0] >= m
    return 'runs = 3, co-weight = 1, relay length >= m for m <= 79'

@check('T7', 'impossibility 7 (measure / width on critical tubes): the critical 3/2 tube keeps exactly 8 pieces on [4,8] for 120 steps while total width -> 0 like (2/3)^t')
def _():
    P = [(F(4), F(8))]; lam = F(3, 2)
    for t in range(121):
        Q = []
        for a, b in P:
            for k in range(math.floor(a) - 1, math.floor(b) + 2):
                c, d = max(a, k - F(1, 3)), min(b, k + F(1, 3))
                if c <= d: Q.append((c, d))
        Q.sort(); M = []
        for c, d in Q:
            if M and c <= M[-1][1]: M[-1] = (M[-1][0], max(M[-1][1], d))
            else: M.append((c, d))
        if t >= 2: assert len(M) == 8, (t, len(M))
        P = [(c * lam, d * lam) for c, d in M]
    W = sum(d - c for c, d in M) / lam**120
    return f'8 pieces from t = 2 to 120; width {float(W):.2e}'

# ---- the four positive pillars: the mechanisms that survived
@check('P1', 'pillar 1 (ghost-proof weight): w_hand(h) for h <= 10 from the exact tree T_<=18 equals Build 319; the ghost residues weigh 3m - 1')
def _():
    K = 18; P9 = [9**i for i in range(80)]; wh = {}
    st = [(0, 0, 0, 0, -1)]
    while st:
        m, z, w, h, last = st.pop(); wh[h] = min(wh.get(h, 99), w)
        for lp in (0, 1):
            b = ((7 if lp else 3) - z) & 7; w2 = w + S2(b)
            if w2 <= K: st.append((m + 1, (9 * (z + P9[m] * b) + (9 if lp else 5)) >> 3, w2, h + (1 if last >= 0 and last != lp else 0), lp))
    got = [min(wh[g] for g in wh if g >= h) for h in range(1, 11)]
    assert got == [4, 4, 7, 8, 9, 10, 10, 11, 13, 14], got
    assert all(S2(8**m - 5) == 3 * m - 1 and S2(8**m - 9) == 3 * m - 1 for m in range(2, 60))
    return 'w_hand(1..10) = ' + ' '.join(map(str, got))

@check('P2', 'pillar 2 (exact valuation ceilings): v2(3^n - 1) = 2 + v2(n) (n even), v3(2^n - 1) = 1 + v3(n) (n even), v2(9^n - 1) = 3 + v2(n), v5(2^n - 1) = 1 + v5(n) (4 | n)')
def _():
    for n in range(2, 400, 2):
        assert v(3**n - 1, 2) == 2 + v(n, 2) and v(2**n - 1, 3) == 1 + v(n, 3)
    for n in range(1, 400): assert v(9**n - 1, 2) == 3 + v(n, 2)
    for n in range(4, 800, 4): assert v(2**n - 1, 5) == 1 + v(n, 5)
    return 'the four lifting rules every relay proof in 302/313/320 runs on'

@check('P3', 'pillar 3 (keep the ghost phase): shifting the word sum by the ghost turns the positive problem into one where the ghost word contributes weight 0 -- residues r_W = (8^m - 5 + sum sigma_j A_mj) mod 8^m reproduce relay residues exactly (m <= 7)')
def _():
    for m in range(1, 8):
        M = 8**m; A = [(-4 * 8**j * pow(9, -(j + 1), M)) % M for j in range(m)]
        assert all(v(A[j], 2) == 2 + 3 * j for j in range(m))
        for s in range(1 << m):
            r = (M - 5 + sum(A[j] for j in range(m) if s >> j & 1)) % M
            n, w = relay32(r, m)
            assert n == m and all((w[j] == 'l') == bool(s >> j & 1) for j in range(m))
    return 'subset-sum formula exact for all 2^m words, m <= 7; v2(A_mj) = 2 + 3j'

@check('P4', 'pillar 4 (linear horizon): the return-type walk (1/2: -1, 1/4: log2(3/4), 1/4: log2(9/8)) has threshold c* = 1/(-log2 rho) = 1.0314078199')
def _():
    f = lambda th: 0.5 * 2**(-th) + 0.25 * 0.75**th + 0.25 * (9 / 8)**th
    lo, hi = 0.0, 50.0
    for _ in range(300):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if f(m1) < f(m2): hi = m2
        else: lo = m1
    c = 1 / -math.log2(f((lo + hi) / 2))
    assert abs(c - 1.0314078199) < 1e-9, c
    return f'c* = {c:.10f}, theta* = {(lo + hi) / 2:.6f}'

# ---------------------------------------------------------------- Build 356: the skew-adic arc (K1-K15)
# Every K-check is self-contained, exact (int / Fraction), deterministic, standard library only.

def ceil32(x): return -((-3 * x) // 2)                 # x -> ceil(3x/2) = (3x + (x mod 2))/2
def ceil32_word(x, n):
    """first n skew digits of x (an integer, or a residue standing for a 2-adic number)"""
    out = []
    for _ in range(n):
        e = x & 1; out.append(e); x = (3 * x + e) >> 1
    return out
def ceil32_decode(word):
    """inverse chart on Z/2^n: the unique x mod 2^n whose first n skew digits are word (triangular lifting)"""
    n = len(word); x = 0
    for t in range(n):
        if ceil32_word(x, t + 1)[t] != word[t]: x += 1 << t
    return x % (1 << n)
def periodic_point32(W):
    """x(W) in Q for the ceiling ring: one lap gives 2^L x = 3^L x + N"""
    a, b = F(1), F(0)                       # x_L = a x + b, built letter by letter
    for e in W: a, b = a * F(3, 2), (3 * b + e) / F(2)
    return b / (1 - a)
def tc_word(x, n):                                      # parity word of the 3x+1 chart T
    out = []
    for _ in range(n):
        e = x & 1; out.append(e); x = (3 * x + 1) >> 1 if e else x >> 1
    return out
def anf_degree(tt, nvar):                               # subset-sum transform over F_2, highest monomial size
    a = list(tt)
    for i in range(nvar):
        for m in range(1 << nvar):
            if m >> i & 1: a[m] ^= a[m ^ (1 << i)]
    return max((bin(m).count('1') for m in range(1 << nvar) if a[m]), default=-1)
def frac_tail(word):                                    # (1/3) sum eps_s (2/3)^s with zero tail
    return sum(F(2, 3)**s for s, e in enumerate(word) if e) / 3

@check('K1', 'skew ring M_{3/2} (347): chart Z/2^n -> {0,1}^n is a bijection (n = 12), transported (+, x) obey the ring axioms, [2] x sigma(a) = [3] x a + [a_0], and no positive integer is periodic')
def _():
    n = 12; M = 1 << n
    words = {tuple(ceil32_word(x, n)) for x in range(M)}
    assert len(words) == M
    for x in range(0, M, 37): assert ceil32_decode(ceil32_word(x, n)) == x
    enc = lambda x: tuple(ceil32_word(x % M, n)); dec = lambda w: ceil32_decode(list(w))
    add = lambda a, b: enc(dec(a) + dec(b)); mul = lambda a, b: enc(dec(a) * dec(b))
    rng = random.Random(356)
    for _ in range(200):
        a, b, c = (enc(rng.randrange(M)) for _ in range(3))
        assert add(a, b) == add(b, a) and mul(a, mul(b, c)) == mul(mul(a, b), c)
        assert mul(a, add(b, c)) == add(mul(a, b), mul(a, c)) and add(a, enc(0)) == a and mul(a, enc(1)) == a
    for x in range(0, M, 3):                            # shift law, read on n - 1 digits
        a = ceil32_word(x, n); s = a[1:]                # sigma(a) = the string of S(x)
        assert s == ceil32_word(ceil32(x), n - 1)
        lhs = (2 * ceil32_decode(s)) % (1 << (n - 1)); rhs = (3 * x + a[0]) % (1 << (n - 1))
        assert lhs == rhs
    assert all(ceil32(x) > x for x in range(1, 5000))   # orbits of positive integers strictly increase
    return '4096/4096 distinct words; 200 random ring-axiom triples; shift law on 1366 residues; S(x) > x on Z>=1 so no positive periodic point'

@check('K2', 'periodic skew ghosts (347/349): (100)^inf decodes to -9/19 = -N/(3^L - 2^L); every word with L <= 8 has its periodic point in [-1, 0]')
def _():
    x = periodic_point32([1, 0, 0]); assert x == F(-9, 19)
    M = 1 << 60; r = (-9 * pow(19, -1, M)) % M
    assert ceil32_word(r, 57) == [1, 0, 0] * 19
    cnt = 0; lo, hi = F(0), F(-1)
    for L in range(1, 9):
        for s in range(1 << L):
            W = [s >> i & 1 for i in range(L)]; x = periodic_point32(W); cnt += 1
            assert -1 <= x <= 0 and x.denominator % 2 == 1 and (3**L - 2**L) % x.denominator == 0
            lo, hi = min(lo, x), max(hi, x)
            if L <= 6:
                Mx = 1 << (4 * L); rr = (x.numerator * pow(x.denominator, -1, Mx)) % Mx
                assert ceil32_word(rr, 3 * L) == W * 3
    assert (lo, hi) == (-1, 0)
    return f'-9/19 has word (100)^inf (57 digits checked); {cnt} words, all in [-1, 0], extremes -1 = 1^inf and 0 = 0^inf hit exactly'

@check('K3', 'half tube (334/348): K(k0) = k0 + (1/3) sum eps_t (2/3)^t gives floor(K (3/2)^t) = k_t for k0 = 1..200, t <= 25; minimal forbidden words of length <= 6 are exactly 11, 10101, 101001')
def _():
    T = 70
    for k0 in range(1, 201):
        w = ceil32_word(k0, T); ks = [k0]
        for _ in range(T): ks.append(ceil32(ks[-1]))
        Klo = k0 + frac_tail(w); Khi = Klo + F(2, 3)**T     # tail bound (1/3) * 3 (2/3)^T
        for t in range(26):
            a, b = Klo * F(3, 2)**t, Khi * F(3, 2)**t
            assert ks[t] <= a and b < ks[t] + 1
    forb = []
    for L in range(1, 8):
        for s in range(1 << L):
            W = [s >> (L - 1 - i) & 1 for i in range(L)]
            if frac_tail(W) < F(1, 2): continue
            if any(frac_tail(W[i:j]) >= F(1, 2) for i in range(L) for j in range(i + 1, L + 1) if (i, j) != (0, L)): continue
            forb.append(''.join(map(str, W)))
    assert [f for f in forb if len(f) <= 6] == ['11', '10101', '101001'], forb
    return f'200 cells, interval-exact; minimal forbidden words to length 7: {", ".join(forb)}'

@check('K4', 'transducer degree (348/349): eps_t = b_t xor P_t(b_0..b_{t-1}); deg P_t = t on the 3x+1 chart (P_1 = 0) and t - 1 on the ceiling 3/2 ring (t = 2..10); control C1 (4/2 ring) has eps_t = 0, degree 0')
def _():
    d31, d32 = [], []
    for t in range(1, 11):
        M = 1 << t
        tt1 = [tc_word(x, t + 1)[t] ^ 0 for x in range(M)]       # bit b_t = 0, so eps_t = P_t
        tt1b = [tc_word(x + M, t + 1)[t] ^ 1 for x in range(M)]  # bit b_t = 1 gives the same P_t
        assert tt1 == tt1b
        tt2 = [ceil32_word(x, t + 1)[t] for x in range(M)]
        assert tt2 == [ceil32_word(x + M, t + 1)[t] ^ 1 for x in range(M)]
        d31.append(anf_degree(tt1, t)); d32.append(anf_degree(tt2, t))
    assert d31[0] == -1 and d31[1:] == list(range(2, 11)), d31     # P_1 = 0 identically; full degree from t = 2
    assert d32[1:] == list(range(1, 10)), d32
    for x in range(256):                               # C1: x -> 2x, digits x_t mod 2 vanish after step 0
        y = 2 * x; assert all((y << k) & 1 == 0 for k in range(8))
    return f'3x+1 degrees {d31}; ceiling 3/2 degrees {d32} (t - 1: the complement x -> -1 - x pairs inputs); C1 degree 0'

@check('K5', 'double-convergent series (350/351): (1/3) sum eps_s (2/3)^s -> K(k0) - k0 in R and -> -k0 in Z_2 (mod 2^48); periodic ghosts have real value = 2-adic value (adelic defect 0)')
def _():
    M = 1 << 48
    for k0 in range(1, 201):
        T = 60; w = ceil32_word(k0, T); kT = k0
        for _ in range(T): kT = ceil32(kT)
        S = frac_tail(w)
        assert k0 + S == F(2, 3)**T * kT                 # the finite identity behind both limits
        assert (S.numerator * pow(S.denominator, -1, M) + k0) % M == 0
    for L in range(1, 7):
        for s in range(1 << L):
            W = [s >> i & 1 for i in range(L)]
            real = frac_tail(W) / (1 - F(2, 3)**L)       # exact sum in R
            two = -periodic_point32(W)                   # the 2-adic sum is -x(W)
            assert real == two
    return '200 seeds: 2-adic sum = -k0 mod 2^48 exactly; all 126 periodic words L <= 6: real sum = 2-adic sum, so every periodic ghost shadows xi = 0'

@check('K6', 'criticality (351/352): |(q/p)^N|_inf * |(q/p)^N|_q * |(q/p)^N|_p = 1 for (3,2), (9,8), (5,4); both norms < 1 so sum (q/p)^s converges in R and in Z_q; C1 (4,2) has |1/2|_2 = 2 and diverges 2-adically')
def _():
    def norm(x, ell):                                   # ell-adic absolute value of a rational
        if x == 0: return F(0)
        k = v(x.numerator, ell) - v(x.denominator, ell)
        return F(1, ell**k) if k >= 0 else F(ell**(-k))
    for p, q in ((3, 2), (9, 8), (5, 4), (4, 2)):
        r = F(q, p); primes = sorted({l for l in (2, 3, 5) if p % l == 0 or q % l == 0})
        for N in range(1, 41):
            x = r**N; prod = abs(x)
            for l in primes: prod *= norm(x, l)
            assert prod == 1
        ql = 2 if q % 2 == 0 else q
        if (p, q) == (4, 2): assert norm(r, 2) == 2 and abs(r) < 1
        else: assert abs(r) < 1 and norm(r, ql) < 1
    return 'product formula exact for N <= 40 on all four pairs; (3,2), (9,8), (5,4) contract at both ends, (4,2) blows up 2-adically'

@check('K7', 'rational base 3/2, digits {0,1,2} (351/353): leading digit 2 for N = 1..2000; N with every lower digit in {0,1} is exactly the ceil(3x/2) orbit of 1; powers of 2 on it are {1, 2, 8} for the first 3000 steps')
def _():
    def rb(N):
        out = []
        while N: d = (2 * N) % 3; out.append(d); N = (2 * N - d) // 3
        return out
    orb = [1]
    while orb[-1] <= 2000: orb.append(ceil32(orb[-1]))
    S = set()
    for N in range(1, 2001):
        d = rb(N); assert d[-1] == 2
        val = sum(F(di, 2) * F(3, 2)**i for i, di in enumerate(d)); assert val == N
        if all(x in (0, 1) for x in d[:-1]): S.add(N)
    assert S == {x for x in orb if x <= 2000}, sorted(S)[:12]
    x, hits = 1, []
    for _ in range(3000):
        if x & (x - 1) == 0: hits.append(x)
        x = ceil32(x)
    assert hits == [1, 2, 8]
    return f'{len(S)} values with {{0,1}} lower digits = orbit 1, 2, 3, 5, 8, 12, 18, 27, ...; power-of-2 hits {hits} (COMPUTER-ASSISTED past 8)'

@check('K8', '3-adic mirror ring M_{2/3} (353): integers whose digits under x -> (2x - tau)/3 all lie in {0,1} are exactly {0, -1} (|x| <= 3000); 2, 6, 18, 54 odometer: trit d_k of 2^n has F_3 degree 2, 3, 5, 7 for k = 1..4')
def _():
    good = []
    for x0 in range(-3000, 3001):
        x, ok = x0, True
        for _ in range(40):
            tau = (2 * x) % 3
            if tau == 2: ok = False; break
            x = (2 * x - tau) // 3
        if ok and x in (0, -1): good.append(x0)
    assert good == [-1, 0], good
    degs = []
    for k in range(1, 5):
        nv = k + 1; dims = [2] + [3] * k; vals = {}
        for r0 in range(2):
            for idx in range(3**k):
                a = [(idx // 3**j) % 3 for j in range(k)]
                n = r0 + 2 * sum(a[j] * 3**j for j in range(k)) + 2 * 3**k   # keep n >= 1
                vals[(r0, *a)] = (pow(2, n, 3**(k + 1)) // 3**k) % 3
        coef = dict(vals)
        for i in range(nv):                              # per-variable interpolation over F_3
            new = {}
            for key, val in coef.items():
                if key[i] != 0: continue
                f = [coef[key[:i] + (z,) + key[i + 1:]] for z in range(dims[i])]
                c = [f[0], (f[1] - f[0]) % 3] if dims[i] == 2 else [f[0], (f[2] - f[1]) % 3, (2 * f[1] - f[0] - f[2]) % 3]
                for z, cz in enumerate(c): new[key[:i] + (z,) + key[i + 1:]] = cz % 3
            coef = new
        degs.append(max(sum(kk) for kk, c in coef.items() if c))
    assert degs == [2, 3, 5, 7], degs
    return f'{{0,1}}-digit integers: {good}; odometer degrees {degs} = 1 + 2(k - 1) + linear top digit'

@check('K9', 'unique ghost-midpoint mirror (354): M(y) = -y - (e0 + e1)/(p - q) is the only affine letter-swapping conjugacy (checked mod q^5); -14 - y on B_{3,2}, -1 - k on the ceiling 3/2 ring, -4 - y on B5; M(Z>0) has infinite binary weight')
def _():
    out = []
    for p, q, e0, e1, r0, r1 in ((9, 8, 5, 9, 3, 7), (3, 2, 0, 1, 0, 1), (5, 4, 3, 1, 1, 3)):
        # a(py+e0)/q + b = (p(ay+b) + e1)/q and the swapped equation force (a + 1)(e0 - e1) = 0
        sols = [(a, F(a * e0 - e1, p - q)) for a in (F(-1), F(1), F(2), F(1, 2), F(-3))
                if F(a * e0 - e1, p - q) == F(a * e1 - e0, p - q)]
        assert sols == [(-1, F(-(e0 + e1), p - q))], sols
        c = F(e0 + e1, p - q); out.append(int(c))
        Mq = q**5
        for y in range(Mq):
            if y % q == r0:
                z = -y - c; assert z % q == r1 and (p * y + e0) % q == 0
                assert -(F(p * y + e0, q)) - c == F(p * z + e1, q)
    for y in range(1, 2000):
        z = (-14 - y) % (1 << 64); assert z >> 40 == (1 << 24) - 1   # tail of ones: infinite 2-adic weight
    return f'mirror constants {out}; only a = -1 survives; letters swap on every residue mod q^5; -14 - y has a 1^inf tail'

@check('K10', 'difference-ring trap (354): sigma(x) = ((1 + 2e0)x + e0)/2 and 2^L sigma^L(x) = 3^U x + C_L hold on the 3x+1 cycles -1, -5, -17 (11110111000), 76/5 (00111), 251/13 (11101100) and on the 5x+1 cycles 13, 17 -- the ring cannot see the sign')
def _():
    def par(x):                                          # parity of a rational with odd denominator, as a 2-adic number
        return (x.numerator * pow(x.denominator, -1, 2)) % 2 if x.denominator % 2 else None
    words = {}
    for m, xs in ((3, (F(-1), F(-5), F(-17), F(76, 5), F(251, 13))), (5, (F(13), F(17)))):
        for x0 in xs:
            x, W = x0, []
            for _ in range(40):
                e = par(x); W.append(e); x = (m * x + 1) / 2 if e else x / 2
                if x == x0: break
            assert x == x0
            L, U = len(W), sum(W); C = F(0); y = x0
            for e in W: C = (m * C + 1) / 2 if e else C / 2
            assert x0 * F(m)**U / 2**L + C == x0             # one lap of the unrolled shift law
            words[str(x0)] = ''.join(map(str, W))
    assert words['-17'] == '11110111000' and words['76/5'] == '00111' and words['251/13'] == '11101100'
    assert words['17'] == '1100100'
    return 'cycle words ' + ', '.join(f'{k}:{w}' for k, w in words.items())

@check('K11', 'infinite-range variation (355): -1/3 has ceiling-ring word 1 0^inf and binary digits 1010...; flipping eps_0 alone changes the binary weight increment at every even depth m')
def _():
    n = 64; M = 1 << n; x = (-1 * pow(3, -1, M)) % M
    assert ceil32_word(x, 60) == [1] + [0] * 59
    bits = [x >> i & 1 for i in range(n)]
    assert bits == [1, 0] * 32
    y = ceil32_decode([0] * 20)
    assert y == 0
    diff = [m for m in range(0, 60, 2) if (x >> m & 1) != (0 >> m & 1)]
    assert len(diff) == 30
    return 'words 1 0^inf vs 0^inf differ only at digit 0, binary strings differ at all 30 even depths < 60: var_m does not go to 0'

@check('K12', 'odd-core weight meter (349/355): 2^B has weight 1 and rides 0^B for B steps (depth >= B), while s_min^odd(m) = 1, 2, 3 first at m = 1, 4, 10 on admissible half-tube words')
def _():
    for B in range(1, 61):
        assert ceil32_word(1 << B, B) == [0] * B and S2(1 << B) == 1
    def admissible(W):
        return all(frac_tail(W[t:]) < F(1, 2) for t in range(len(W)))
    first = {}
    for m in range(1, 12):
        best = min(S2(r) for r in range(1, 1 << m, 2) if admissible(ceil32_word(r, m)))
        first.setdefault(best, m)
    assert first == {1: 1, 2: 4, 3: 10}, first
    return f'2^B rides 0^B for B <= 60; s_min^odd first reaches 1, 2, 3 at m = {first[1]}, {first[2]}, {first[3]} (4 at m = 22, Build 355)'

@check('K13', '3x+1 cone (329): every node of T has one child per parity (1 + x exact, t <= 12); 5x+1 cycles 13, 17 have 5^3/2^7 < 1 (pure cone drops them at step 7) yet never go below 13 (floor cone E_<=13 keeps them)')
def _():
    for t in range(1, 13):
        M = 1 << t
        for r in range(0, M, max(1, M >> 9)):
            assert tc_word(r, t + 1)[t] != tc_word(r + M, t + 1)[t]
    for c in (13, 17):
        x, orbit, U = c, [], 0
        for s in range(7):
            orbit.append(x)
            if x & 1: x = (5 * x + 1) // 2; U += 1
            else: x //= 2
        assert x == c and U == 3 and 5**U < 2**7 and min(orbit) >= 13
        assert all(5**sum(1 for z in orbit[:s] if z & 1) >= 2**s for s in range(7))
    return 'two lifts always differ in eps_t; 13 and 17 are 7-step cycles with 3 odd steps (125 < 128), minimum 13 and 17'

@check('K14', 'window sums (323/336): base 6, radius 1, W = 1 -- the constraints Psi(2x) = Psi(x) have full rank 5, so Psi = 0 (near-collision 2^8 - 3^5 = 13); base 4, W = 2: x4 appends a zero digit, rank 0, every window sum survives')
def _():
    assert 2**8 - 3**5 == 13
    def rank(rows, ncols):
        rows = [r[:] for r in rows if any(r)]; rk = 0
        for c in range(ncols):
            piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
            if piv is None: continue
            rows[rk], rows[piv] = rows[piv], rows[rk]
            for i in range(len(rows)):
                if i != rk and rows[i][c]:
                    f = F(rows[i][c], 1) / rows[rk][c]
                    rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
            rk += 1
        return rk
    def count(x, b):
        cnt = [0] * b
        for d in digits(x, b): cnt[d] += 1
        return cnt[1:]
    r6 = rank([[F(a - c) for a, c in zip(count(2 * x, 6), count(x, 6))] for x in range(1, 400)], 5)
    r4 = rank([[F(a - c) for a, c in zip(count(4 * x, 4), count(x, 4))] for x in range(1, 400)], 3)
    assert r6 == 5 and r4 == 0, (r6, r4)
    return f'base 6 rank {r6}/5 (Psi = 0), base 4 rank {r4}/3 (all digit-weight sums invariant): the lethal control survives exactly where the proof says'

@check('K15', 'real-shadow bridge (335): z = y + 7 gives z -> (9z + 2 sigma)/8; z0 + sum (8/9)^(s+1) sigma_s / 4 = (8/9)^n z_n exactly; L steps land in [0, 4/9], l steps in [5/9, 1], edges attained; only 2 of 8 residues relay per step vs C2, where every odd u >= 3 relays forever')
def _():
    for y0 in range(3, 1 << 14, 4):
        y, z0, sig = y0, y0 + 7, []
        while y % 8 in (3, 7) and len(sig) < 30:
            s = -1 if y % 8 == 3 else 1; sig.append(s)
            y = (9 * y + 5) // 8 if s < 0 else (9 * y + 9) // 8
        n = len(sig)
        assert z0 + sum(F(8, 9)**(s + 1) * sig[s] / 4 for s in range(n)) == F(8, 9)**n * (y + 7)
    ext = {}
    for L in range(1, 9):
        for m in range(1 << L):
            W = [1 if m >> i & 1 else -1 for i in range(L)]
            for tail in (-1, 1):
                tau = sum(F(8, 9)**(s + 1) * W[s] for s in range(L)) / 4 + tail * 9 * F(8, 9)**(L + 1) / 4
                fr = ((2 if W[0] < 0 else 6) + tau) / 8      # z = 2 (L) or 6 (l) mod 8
                if W[0] < 0: assert 0 <= fr <= F(4, 9); ext['L'] = max(ext.get('L', F(0)), fr)
                else: assert F(5, 9) <= fr <= 1; ext['l'] = min(ext.get('l', F(1)), fr)
    assert ext == {'L': F(4, 9), 'l': F(5, 9)}
    for m in range(1, 5):
        M = 8**m; alive = 0
        for y0 in range(M):
            y, ok = y0, True
            for k in range(m):
                if (y % 8) not in (3, 7): ok = False; break
                y = (9 * y + (5 if y % 8 == 3 else 9)) // 8
            alive += ok
        assert alive == 2**m
    for u0 in range(3, 200, 2):
        u = u0
        for _ in range(200):
            u = (3 * u - 1) // 2 if (3 * u - 1) // 2 % 2 else (3 * u + 1) // 2
            assert u % 2 == 1 and u > 0
    return 'shadow identity exact on every relay below 2^14; extreme shadows hit 4/9 and 5/9 exactly; 2^m of 8^m residues relay m steps; C2: 99 odd seeds relay 200 steps'

def verify(out=print):
    ok = True; n = 0; skipped = 0
    import time
    t_all = time.perf_counter()
    for tag, title, fn in CHECKS:
        t0 = time.perf_counter()
        try:
            msg = fn(); good = True
        except AssertionError as e:
            msg = f'ASSERTION FAILED {e}'; good = False
        if isinstance(msg, str) and msg.startswith('SKIPPED'): skipped += 1
        ok &= good; n += good
        dt = time.perf_counter() - t0
        out(f"  [{'ok' if good else 'FAIL'}] {tag}  {title}  ({dt:.3f} s)\n         -> {msg}")
    out(f'VERIFY {"PASSED" if ok else "FAILED"}: {n} of {len(CHECKS)} checks' + (f' ({skipped} skipped)' if skipped else '') + f' in {time.perf_counter() - t_all:.2f} s')
    return ok

if __name__ == '__main__':
    if '--list' in sys.argv:
        print('| key | instance | place | base | digit set | kept per node | target | known |')
        for I in INSTANCES: print(I.row())
    elif '--verify' in sys.argv:
        sys.exit(0 if verify() else 1)
    else:
        print(__doc__)
