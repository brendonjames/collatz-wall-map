#!/usr/bin/env python3
"""Build 280 (folder blindspot280/): R0+ barrier, dual-place #406, weight ladder.
Run:  python3 -I scripts/blindspot280.py <P0|E1|E2|E3|CTRL|ALL>   (from blindspot280/)
Exact integer / Fraction arithmetic throughout; numpy only for the E3 meet-in-the-middle
(uint64, all values < 2^63, exact). Every assert is a checked claim."""
import sys, os, math, random, itertools
from fractions import Fraction as F

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
_log = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); _log.append(s)
def dump(name):
    global _log
    with open(os.path.join(OUT, name), 'w') as f: f.write('\n'.join(_log) + '\n')
    _log = []

# ---------------------------------------------------------------- number theory helpers
def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def order(g, p):
    """multiplicative order of g mod prime p (exact)"""
    o = p - 1
    for q in factor(p - 1):
        while o % q == 0 and pow(g, o // q, p) == 1: o //= q
    assert pow(g, o, p) == 1
    return o
def v(p, x):
    assert x != 0
    k = 0
    while x % p == 0: x //= p; k += 1
    return k
def primes_upto(N):
    s = bytearray([1]) * (N + 1); s[0] = s[1] = 0
    for i in range(2, int(N ** .5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(N + 1) if s[i]]
def lcm(a, b): return a // math.gcd(a, b) * b
def trits(x):
    t = []
    while x: t.append(x % 3); x //= 3
    return t
def in_C3(x):
    while x:
        if x % 3 == 2: return False
        x //= 3
    return True
THETA_NUM = None  # log_3 2 used only via exact integer comparisons below
def d_of(n):
    """d = floor(n log_3 2) computed exactly: largest d with 3^d <= 2^n"""
    x = 1 << n; d = 0; p = 3
    while p <= x: p *= 3; d += 1
    return d

# ---------------------------------------------------------------- the ring R0
class R0:
    """p(t) in Q[t] with p(0) in Z. coeffs: list of Fractions, c[0] integer."""
    def __init__(s, c):
        c = [F(x) for x in c]
        while len(c) > 1 and c[-1] == 0: c.pop()
        s.c = c
        assert s.c[0].denominator == 1, "constant term must be an integer"
    def __add__(s, o):
        o = o if isinstance(o, R0) else R0([o]); n = max(len(s.c), len(o.c))
        return R0([(s.c[i] if i < len(s.c) else 0) + (o.c[i] if i < len(o.c) else 0) for i in range(n)])
    __radd__ = __add__
    def __neg__(s): return R0([-x for x in s.c])
    def __sub__(s, o): return s + (-(o if isinstance(o, R0) else R0([o])))
    def __mul__(s, o):
        o = o if isinstance(o, R0) else R0([o]); r = [F(0)] * (len(s.c) + len(o.c) - 1)
        for i, a in enumerate(s.c):
            for j, b in enumerate(o.c): r[i + j] += a * b
        return R0(r)
    __rmul__ = __mul__
    def scale(s, q): return R0([x * q for x in s.c])
    def __eq__(s, o): o = o if isinstance(o, R0) else R0([o]); return s.c == o.c
    def deg(s): return len(s.c) - 1 if any(s.c) else -1
    def lead(s): return s.c[-1]
    def pos(s): return s.lead() > 0
    def lt(s, o): return (o - s).pos()
    def divmod_int(s, m):
        """unique q in R0, r in {0..m-1} with s = m q + r"""
        r = int(s.c[0]) % m
        q = R0([F(int(s.c[0]) - r, m)] + [x / m for x in s.c[1:]])
        return q, r
    def __repr__(s):
        return ' + '.join(f'({x})t^{i}' if i else f'{x}' for i, x in enumerate(s.c) if x != 0 or i == 0)

def T_R0(p):
    q, r = p.divmod_int(2)
    return (q, 0) if r == 0 else ((3 * p + 1).divmod_int(2)[0], 1)
def T5_R0(p):
    q, r = p.divmod_int(2)
    return (q, 0) if r == 0 else ((5 * p + 1).divmod_int(2)[0], 1)
def B3_R0(p, s):
    q, r = p.divmod_int(2)
    if r == 0: return q, 0
    if s == 0: return (3 * p + 1).divmod_int(2)[0], 1
    return (p + 1).divmod_int(2)[0], 0
def halve_R0(p): return p.divmod_int(2)[0]
def Tint(x): return x // 2 if x % 2 == 0 else (3 * x + 1) // 2
def T5int(x): return x // 2 if x % 2 == 0 else (5 * x + 1) // 2

# ================================================================ P0
def run_P0():
    P('=== P0: premise checks ===')
    rnd = random.Random(279)
    def rand_R0(deg=None):
        dg = rnd.randint(0, 3) if deg is None else deg
        c = [rnd.randint(-50, 50)] + [F(rnd.randint(-30, 30), rnd.choice([1, 2, 3, 5, 7, 12])) for _ in range(dg)]
        if dg and c[-1] == 0: c[-1] = F(1)
        return R0(c)
    # (a) ring + order + discreteness
    for _ in range(3000):
        a, b, c = rand_R0(), rand_R0(), rand_R0()
        assert (a * b) == (b * a) and (a + b) * c == a * c + b * c
        assert (a * b).c[0] == a.c[0] * b.c[0]          # closure: constant term stays integral
        if a.pos() and b.pos(): assert (a + b).pos() and (a * b).pos()
        # discreteness: 0 < a < 1 impossible
        assert not (a.pos() and (R0([1]) - a).pos())
    P('P0.1a ring closure, order compatibility, no element strictly between 0 and 1: 3000 random triples OK')
    # (b) Euclidean division, uniqueness
    for _ in range(3000):
        p = rand_R0(); m = rnd.choice([2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 27, 32, 81, 101, 65537])
        q, r = p.divmod_int(m)
        assert m * q + r == p and 0 <= r < m
        # uniqueness: any other r' gives non-integral constant term of q'
        for r2 in range(m) if m < 20 else []:
            if r2 != r: assert (int(p.c[0]) - r2) % m != 0
    P('P0.1b division by every tested modulus (2..65537) exists, remainder = p(0) mod m, unique: 3000 OK')
    P('      remainder depends only on the constant term p(0): the infinite part h(t) is divisible by EVERY m.')
    for g in (F(76, 5), F(251, 13)):
        try: R0([g]); ok = True
        except AssertionError: ok = False
        assert not ok
    P('P0.1b 76/5 and 251/13 are not elements of R0 (constant term not an integer): OK')
    # (c) structure theorem and no non-constant cycles
    for _ in range(400):
        p = rand_R0(rnd.randint(1, 3))
        if not p.pos(): p = -p
        c0 = int(p.c[0]); h = p - R0([c0]); x = p; ci = c0; u = 0
        for k in range(1, 61):
            x, up = T_R0(x); u += up; ci = Tint(ci)
            assert x == R0([ci]) + h.scale(F(3 ** u, 2 ** k))      # T^k(c+h) = T^k(c) + (3^u/2^k) h
            assert x != p                                     # 3^u != 2^k for k>=1
    P('P0.1c structure law T^k(c + h) = T^k_Z(c) + (3^u/2^k) h: 400 random p, 60 steps each, exact OK')
    P('      no non-constant cycle: equality would need 3^u = 2^k with k >= 1 (odd = even), impossible; same for 5^u.')
    # (d) runaways and B3
    t = R0([0, 1])
    for c0, per, u in ((-1, 1, 1), (-5, 3, 2), (-17, 11, 7)):
        x = t + c0
        for mm in range(1, 41):
            for _ in range(per): x, _u = T_R0(x)
            assert x == t.scale(F(3 ** u, 2 ** per) ** mm) + c0
        P(f'P0.1d T^({per}m)(t{c0:+d}) = ({3**u}/{2**per})^m t {c0:+d}, checked m = 1..40 exactly; ratio {3**u/2**per:.6f} > 1')
    worst = 0.0
    for trial in range(300):
        p = rand_R0(rnd.randint(1, 3))
        if not p.pos(): p = -p
        s = rnd.randint(0, 1); x = p; L0 = p.lead(); d0 = p.deg(); last0 = p if s == 0 else None
        ups = 0
        for k in range(1, 201):
            q, r = x.divmod_int(2)
            up = (r == 1 and s == 0)
            x, s = B3_R0(x, s); ups += up
            assert x.deg() == d0                                   # degree never drops
            assert x.lead() == L0 * F(3 ** ups, 2 ** k)
            assert ups <= (k + 1) // 2                             # u <= ceil(k/2)
            if s == 0:
                if last0 is not None: assert x.lt(last0)           # state-0 values strictly decrease
                last0 = x
            assert not (2 * p).lt(x)                               # bounded above by 2p
        worst = max(worst, float(x.lead() / L0))
    P(f'P0.1d B3 on 300 random (p,s) with deg p >= 1, 200 steps: degree constant, lead coeff = c_d 3^u/2^k with u <= ceil(k/2),')
    P(f'      state-0 values strictly decreasing, every value <= 2p. Largest lead ratio after 200 steps: {worst:.3e}')
    P('      => bounded above, never terminates (no degree-0 value is ever reached): descent without a bottom.')
    # P0.2 dual-place equivalence
    for n in range(0, 5001):
        d = d_of(n)
        if n >= 1: assert 3 ** d < 2 ** n < 3 ** (d + 1)
        assert (3 ** (d + 1) - 1) // 2 < 2 ** (n + 1)
    P('P0.2 for n = 0..5000: 3^d < 2^n < 3^(d+1) (n>=1) and max f(3) = (3^(d+1)-1)/2 < 2^(n+1): so 2^n | f(3) <=> f(3) = 2^n')
    # brute equivalence for small n: all f with f(0)=1
    for n in range(0, 23):
        d = d_of(n); sols = []
        for mask in range(1 << d):
            f3 = 1 + sum(3 ** (j + 1) for j in range(d) if mask >> j & 1)
            if f3 % (1 << n) == 0: sols.append(f3)
        assert sols == ([1 << n] if in_C3(1 << n) else []), n
    P('P0.2 brute force n = 0..22 over all f with f(0)=1: solutions exist exactly for n = 0, 2, 8 (f(3) = 2^n) OK')
    P('     note: f(0)=1 is automatic once f != 0 and f(3) = 2^n (3 | f(3) otherwise). The real hypothesis is f != 0.')
    # base 4
    for n in range(1, 25):
        d = n // 2; ok0 = []; okN = []
        for mask in range(1, 1 << (d + 1)):
            f4 = sum(4 ** j for j in range(d + 1) if mask >> j & 1)
            if f4 % (1 << n) == 0:
                okN.append(mask)
                if mask & 1: ok0.append(mask)
        assert ok0 == []
        assert okN == ([1 << d] if n % 2 == 0 else [])
    P('P0.2 base 4, n = 1..24: with f(0)=1 NO solutions (f(4) odd); with f != 0 exactly f = X^(n/2) at even n, none at odd n. OK')
    # base 5 size cap
    for n in range(1, 3001):
        x = 1 << n; d = 0; p = 5
        while p <= x: p *= 5; d += 1
        assert (5 ** (d + 1) - 1) // 4 < 2 ** (n + 1)
    P('P0.2 base 5: max f(5) < 2^(n+1) for n <= 3000, so the same equivalence holds (2^n | f(5) <=> f(5) = 2^n)')
    # P0.3 parity
    for n in range(1, 3001):
        assert sum(trits(1 << n)) % 2 == 0                # digit sum = f(1) for any base-3 expansion with digits 0,1,2
    P('P0.3 digit sum of 2^n is even for n = 1..3000 (f(1) = f(3) mod 2); odd weights dead for n >= 1. OK')
    for a in range(1, 3001):
        assert v(2, 1 + 3 ** a) in (1, 2)
    P('P0.3 w=2: v_2(1 + 3^a) in {1,2} for a <= 3000 (proof: 3^even = 1, 3^odd = 3 mod 8, so 1+3^a = 2 or 4 mod 8); n = 2 only. OK')
    # mod 8 law for w=4 and general parity law
    for w in range(2, 13, 2):
        for o in range(0, w):
            e = w - o
            # value mod 8 of sum: even exponents (incl. 0) give 1, odd give 3
            ok = (e + 3 * o) % 8 == 0
            assert ok == ((w + 2 * o) % 8 == 0)
    P('P0.3 general parity law (n >= 3): with o = number of odd exponents, w + 2o = 0 mod 8.')
    P('     w=2: impossible (o<=1). w=4: o = 2 (two of a,b,c odd, one even; f(-1) = 0). w=6: o in {1,5}. w=8: o in {0,4}.')
    sols = [(a, b, c) for a in range(1, 13) for b in range(a + 1, 13) for c in range(b + 1, 13)
            if (1 + 3 ** a + 3 ** b + 3 ** c) % 8 == 0]
    assert all(((-1) ** a + (-1) ** b + (-1) ** c) == -1 for a, b, c in sols)
    P(f'P0.3 w=4 check over a<b<c<=12: {len(sols)} triples with 8 | 1+3^a+3^b+3^c, all have f(-1) = 0. OK')
    dump('P0.txt')

# ================================================================ E1
def run_E1():
    P('=== E1: the R0+ barrier and the axiom ladder ===')
    # integer cycles of T among |x| <= 10^5
    def cycles(sign, N):
        seen = {}; cyc = set()
        for x0 in range(1, N + 1):
            x = sign * x0; path = []
            pos = {}
            while x not in pos and abs(x) < 10 ** 12 and x not in seen:
                pos[x] = len(path); path.append(x); x = Tint(x)
            if x in pos:
                c = tuple(path[pos[x]:]); cyc.add(min(c, key=abs) if sign > 0 else max(c))
                cyc_full[min(c, key=abs) if sign > 0 else max(c)] = c
            for y in path: seen[y] = 1
        return cyc
    cyc_full = {}
    neg = cycles(-1, 100000); pos_ = cycles(1, 100000)
    for c0 in sorted(neg, reverse=True) + sorted(pos_):
        c = cyc_full[c0]; k = len(c); u = sum(1 for x in c if x % 2)
        prod = F(1)
        for x in c:
            if x % 2: prod *= (3 + F(1, x))
        assert prod == 2 ** k                             # closure identity
        P(f'E1.1 cycle through {c0}: k={k}, u={u}, 3^u/2^k = {3**u/2**k:.6f}, prod(3+1/x_i) = 2^k exactly')
        assert (3 ** u > 2 ** k) == (c0 < 0)
    P('E1.1 every integer cycle with |x| <= 10^5: negative ones have 3^u > 2^k, positive {1,2} has 3^u < 2^k.')
    P('     proof: prod over odd steps of (3 + 1/x_i) = 2^k; x_i < 0 makes every factor < 3, so 2^k < 3^u.')
    # T5 in R0+
    def cyc5(sign, N):
        out = {}
        for x0 in range(1, N + 1):
            x = sign * x0; pos = {}; path = []
            for _ in range(400):
                if x in pos: break
                pos[x] = len(path); path.append(x); x = T5int(x)
            if x in pos:
                c = tuple(path[pos[x]:]); out[min(c, key=abs)] = c
        return out
    for c0, c in sorted(list(cyc5(1, 200).items()) + list(cyc5(-1, 200).items())):
        k = len(c); u = sum(1 for x in c if x % 2)
        P(f'E1.1 T5 cycle through {c0}: k={k}, u={u}, 5^u/2^k = {5**u/2**k:.6f} -> t{c0:+d} in R0+ {"RUNS AWAY" if 5**u > 2**k else "contracts"}')
    x = 7; u = 0
    for k in range(1, 2001):
        u += x % 2; x = T5int(x)
    P(f'E1.1 T5 on t+7 (MEASURED): after 2000 steps the multiplier on t is 5^{u}/2^2000 = 2^{u*math.log2(5)-2000:.1f}; the integer part is {x.bit_length()} bits')
    # cold-feed: periodic word lemma; the climb on 2^T - 1 lasts exactly T steps
    for Tn in range(1, 200):
        x = (1 << Tn) - 1; k = 0
        while x % 2 == 1: x = Tint(x); k += 1
        assert k == Tn and x == 3 ** Tn - 1
    P('E1.2 2^T - 1 climbs exactly T steps and lands on 3^T - 1 (T = 1..199). Climb length = v_2(x - (-1)) = T.')
    # general: an orbit following the word of a cycle with loop point x_w for m periods needs 2^(km) | (x - x_w)
    for c0, per in ((-1, 1), (-5, 3), (-17, 11)):
        for V in range(1, 40):
            for odd in (1, 3, 5, 7):
                x = c0 + odd * (1 << V); y = x; steps = 0
                cw = c0; ok = True
                while True:
                    if (y % 2) != (cw % 2): break
                    y = Tint(y); cw = Tint(cw); steps += 1
                assert steps == V, (c0, V, odd, steps)
    P('E1.2 for loop points -1, -5, -17: x = x_w + 2^V*odd follows the loop word for exactly V steps (V < 40, 4 odd parts).')
    P('     so an element can ride a periodic word forever only if x - x_w has infinite 2-adic valuation,')
    P('     i.e. is divisible by every 2^k without being 0. In R0+ that is the whole infinite part h(t).')
    # 3^T mod 8 is 1 or 3; 2-adic logarithm base 3 of -5
    assert all(pow(3, T_, 8) in (1, 3) for T_ in range(64))
    P('E1.2 3^T mod 8 in {1,3} always: 3^T = -1 (= 7 mod 8) is impossible at every depth; 3^T = 0 mod 2 impossible.')
    # tau = log_3(-5) in Z_2 truncated: find T with 3^T = -5 mod 2^j
    j = 40; Tm = None
    T_ = 0
    for bit in range(j - 2):
        # find T mod 2^(bit+1) such that 3^T = -5 mod 2^(bit+3)
        for cand in (T_, T_ + (1 << bit)):
            if (pow(3, cand, 1 << (bit + 3)) + 5) % (1 << (bit + 3)) == 0: T_ = cand; break
        else: raise AssertionError
    assert (pow(3, T_, 1 << j) + 5) % (1 << j) == 0
    P(f'E1.2 tau = log_3(-5) in Z_2 exists; truncation mod 2^{j-2}: T = {T_} has 3^T = -5 mod 2^{j}')
    Tn = T_
    # after the climb the orbit sits at 3^T - 1; its next 60 letters depend only on 3^T - 1 mod 2^64
    y = pow(3, Tn, 1 << 64) - 1; word = []
    ghost = -6; gw = []
    for k in range(60):
        word.append(y % 2); gw.append(ghost % 2); y = Tint(y); ghost = Tint(ghost)
    agree = next((i for i in range(60) if word[i] != gw[i]), 60)
    P(f'E1.2 after the climb, 3^T - 1 (T = {Tn}) has the same letters as the integer orbit of -6 (-6,-3,-4,-2,-1,-1,...) for the first {agree} of the next 60 steps')
    P(f'     (letters read from 3^T - 1 mod 2^64; v_2(3^T + 5) = {v(2, pow(3, Tn, 1 << 64) + 5)}):')
    assert agree == v(2, pow(3, Tn, 1 << 64) + 5)
    P(f'     agreement length = v_2(3^T + 5) exactly: 4 letters to reach -1, then a SECOND climb on the -1 word. Its length is set by')
    P(f'     how many 2-adic digits of T agree with tau: exactly the high-2-adic-valuation question v_2(3^c + K) of E2.')
    dump('E1.txt')

# ================================================================ E2
def ord_table(plist):
    return {p: (order(2, p), order(3, p)) for p in plist}

def cascade(n0, c0, plist, otab, verbose=False):
    """Anchor cascade for 2^n - 3^c = K, K = 2^n0 - 3^c0, n > n0.
    2^n0 (2^m - 1) = 3^c0 (3^j - 1).  Exact: v3(m) = c0-1 (m even), v2(j) = n0-2 (j even).
    Propagate divisors Dm | m, Dj | j through primes l with l | 3^j-1 <=> ord_l(3) | j, etc.
    Returns (closed?, trace)."""
    assert n0 >= 3 and c0 >= 1
    A = c0 - 1; B = n0 - 2
    Dm = 2 * 3 ** A; Dj = 2 ** B; trace = [f'start: m = 0 mod {Dm} with v3(m) = {A} exactly; j = 0 mod {Dj} with v2(j) = {B} exactly']
    changed = True
    while changed:
        changed = False
        for p in plist:
            o2, o3 = otab[p]
            if Dj % o3 == 0 and Dm % o2 != 0:
                Dm = lcm(Dm, o2); changed = True
                trace.append(f'{p} | 3^j - 1 (ord_{p}(3) = {o3} | {Dj}) => ord_{p}(2) = {o2} | m => m = 0 mod {Dm}')
            if Dm % o2 == 0 and Dj % o3 != 0:
                Dj = lcm(Dj, o3); changed = True
                trace.append(f'{p} | 2^m - 1 (ord_{p}(2) = {o2} | {Dm}) => ord_{p}(3) = {o3} | j => j = 0 mod {Dj}')
            if v(3, Dm) > A:
                trace.append(f'CONTRADICTION: 3^{v(3, Dm)} | m but v3(m) = {A}'); return True, trace
            if v(2, Dj) > B:
                trace.append(f'CONTRADICTION: 2^{v(2, Dj)} | j but v2(j) = {B}'); return True, trace
    trace.append(f'stalled: m = 0 mod {Dm}, j = 0 mod {Dj}'); return False, trace

def run_E2():
    P('=== E2: the weight ladder ===')
    # exhaustive search
    E = [n for n in range(0, 5001) if in_C3(1 << n)]
    assert E == [0, 2, 8]
    P('E2.0 exhaustive n = 0..5000 (exact big integers): 2^n has only digits 0,1 in base 3 exactly for n = 0, 2, 8.')
    P('     weights: n=0 w=1, n=2 w=2 (4 = 11_3), n=8 w=4 (256 = 100111_3). No w=4 or w=6 solution with 8 < n <= 5000.')
    assert trits(4) == [1, 1] and trits(256) == [1, 1, 1, 0, 0, 1]
    # covering c <= 3000 means n <= about 4755: covered
    assert d_of(5000) >= 3000
    P(f'     n <= 5000 covers every top exponent c <= {d_of(5000)} (>= 3000).')
    # 3-adic pin
    for n in range(2, 3001, 2):
        a = v(3, (1 << n) - 1); assert a == 1 + v(3, n)
        s = n // (2 * 3 ** (a - 1)); assert s % 3 != 0
        assert trits(1 << n)[a] == (1 if s % 3 == 1 else 2)
    for n in range(1, 3001, 2): assert ((1 << n) - 1) % 3 != 0
    P('E2.1 3-adic pin (n = 1..3000): v_3(2^n - 1) = 1 + v_3(n) for n even, 0 for n odd;')
    P('     the lowest nonzero trit above trit 0 sits at a1 = 1 + v_3(n) and equals s mod 3, where n = 2*3^(a1-1)*s.')
    P('     => any 2^n in C3 (n >= 1) has n even, a1 = 1 + v_3(n) <= 1 + log_3 n, and s = 1 mod 3.')

    primes = [p for p in primes_upto(200000) if p > 3] + [65537]
    primes = sorted(set(primes))
    otab = ord_table(primes)
    # --- the brief's cascade on 2^n - 13 = 3^c, step by step
    P('--- E2.2 the brief\'s cascade on 2^n - 13 = 3^c (anchor 256 - 13 = 243) ---')
    assert 256 - 13 == 243
    for m in range(1, 400):
        lhs = 256 * (2 ** m - 1)
        assert v(3, lhs) == (1 + v(3, m) if m % 2 == 0 else 0)
    for j in range(1, 400):
        assert v(2, 3 ** j - 1) == (1 if j % 2 else 2 + v(2, j))
    P('  lift laws checked (m, j < 400): v3(2^m - 1) = 1 + v3(m) (m even), 0 (m odd); v2(3^j - 1) = 1 (j odd), 2 + v2(j) (j even)')
    P('  step 1: v3(2^m - 1) = 5  =>  m even, v3(m) = 4, so 162 | m and 486 does not divide m.  [brief: OK]')
    P('  step 2: v2(3^j - 1) = 8  =>  j even, 2 + v2(j) = 8, so v2(j) = 6.  [brief says 3 + v2 = 8, v2 = 5: WRONG; correct value 6]')
    assert 3 ** 8 + 1 == 2 * 17 * 193 and 3 ** 4 + 1 == 2 * 41 and 3 ** 16 + 1 == 2 * 21523361
    assert 2 ** 9 + 1 == 27 * 19 and 3 ** 9 - 1 == 2 * 13 * 757
    for p, o2, o3 in ((19, 18, 18), (757, 756, 9), (41, 20, 8), (17, 8, 16), (193, 96, 16), (65537, 32, 65536)):
        assert otab[p] == (o2, o3), (p, otab[p])
    assert pow(3, 32768, 65537) == 65536 and pow(2, 16, 65537) == 65536
    assert pow(2, 96, 193) == 1 and pow(2, 48, 193) != 1 and pow(2, 32, 193) != 1
    P('  orders (exact): ord19(2)=18, ord19(3)=18; ord757(2)=756, ord757(3)=9; ord41(2)=20, ord41(3)=8;')
    P('                  ord17(2)=8, ord17(3)=16; ord193(2)=96, ord193(3)=16; ord65537(2)=32, ord65537(3)=65536')
    P('  3 generates mod 65537: 3^32768 = -1 (mod 65537) verified by 15 squarings; order is a power of 2 dividing 2^16, not 2^15.')
    P('  step 3: 64 | j => 3^16 - 1 | 3^j - 1 => 193 | 3^j - 1 => 193 | 2^m - 1 => 96 | m => 32 | m.  [brief: OK]')
    P('  step 4: 32 | m => 65537 | 2^32 - 1 | 2^m - 1 => 65537 | 3^j - 1 => 2^16 | j, contradicting v2(j) = 6.  [brief: OK]')
    P('  side claims: 19 | 2^m - 1 (18 | m) => 18 | j: true. 9 | j => 757 | 3^j - 1: true. Not needed.')
    ok, tr = cascade(8, 5, primes, otab)
    assert ok
    for line in tr: P('  engine: ' + line)
    for n in range(1, 4000):
        x = (1 << n) - 13
        if x > 0 and x == 3 ** (x.bit_length() and v(3, x)): P(f'  direct: 2^{n} - 13 = 3^{v(3,x)}')
    P('  THEOREM (slice K=13): 2^n - 13 = 3^c only for (n,c) = (4,1), (8,5). [brief missed (4,1); harmless for w=4 since c > b = 2]')

    # --- full w = 4 theorem
    P('--- E2.3 the complete w = 4 theorem ---')
    # case a = 1, b >= 3: 7 and 73 parity clash
    assert otab[7] == (3, 6) and otab[73] == (9, 12) and pow(3, 3, 7) == 6 and pow(3, 6, 73) == 72
    sols7 = {g for g in range(6) if (pow(3, g, 7) + 1) % 7 == 0}; sols73 = {g for g in range(12) if (pow(3, g, 73) + 1) % 73 == 0}
    assert sols7 == {3} and sols73 == {6}
    P('  Case a=1 (3 does not divide n): b = v3(2^n - 4) = 1 + v3(n-2).  If b >= 3 then 18 | n-2, so 2^n = 4 mod 7 and mod 73,')
    P('    so 3^(c-b) = -1 mod 7 (forces c-b = 3 mod 6: odd) and mod 73 (forces c-b = 6 mod 12: even). Clash. So b = 2,')
    P('    and 2^n - 13 = 3^c with c > 2: n = 8 only (slice K=13).')
    # case a >= 3 : 133 lemma
    cnt = sum(1 for x, y, z in itertools.product(range(18), repeat=3) if (pow(3, x, 133) + pow(3, y, 133) + pow(3, z, 133)) % 133 == 0)
    assert cnt == 0 and otab[19] == (18, 18) and otab[7] == (3, 6)
    P('  Case a>=3 (9 | n): 18 | n, so 2^n = 1 mod 7 and mod 19. LEMMA (exhaustive, 18^3 residue triples): no sum of three')
    P('    powers of 3 is divisible by 133 = 7*19. But 2^n - 1 = 3^a + 3^b + 3^c. Dead.')
    # case a = 2
    P('  Case a=2 (v3(n) = 1): n = 6 or 12 mod 18. Mod 7, 19, 73 (all have ord(2) | 18):')
    sv = {}
    for r in (6, 12):
        sv[r] = [(b, c) for b in range(36) for c in range(36)
                 if all((pow(2, r, p) - 10 - pow(3, b, p) - pow(3, c, p)) % p == 0 for p in (7, 19, 73))]
        P(f'    n = {r} mod 18: surviving (b mod 36, c mod 36) = {sv[r]}')
    assert sv[6] == [(3, 3)] and sv[12] == []
    assert otab[757] == (756, 9) and pow(3, 3, 757) * 2 + 10 == 64
    P('    so b = c = 3 mod 36 (the ghost of 64 = 1 + 9 + 27 + 27, a base-3 "2101"). Then 3^b = 3^c = 27 mod 757 (ord 9),')
    P('    2^n = 64 mod 757, ord757(2) = 756 = 4*27*7, so 27 | n - 6, v3(2^(n-6) - 1) >= 4, and 2^n - 10 = 64(2^(n-6)-1) + 54')
    P('    has v3 exactly 3. But 2^n - 10 = 3^b(1 + 3^(c-b)) has v3 = b. So b = 3 and 2^n - 37 = 3^c with c > 3.')
    ok37, tr37 = cascade(6, 3, primes, otab)
    assert ok37
    for line in tr37: P('    engine K=37: ' + line)
    P('    THEOREM (slice K=37): 2^n - 37 = 3^c only for (6,3), which has c = b. Dead.')
    P('  ==> THEOREM W4: 2^n = 1 + 3^a + 3^b + 3^c with 1 <= a < b < c has exactly one solution, n = 8 (a,b,c) = (1,2,5).')
    # independent brute verification of each case lemma on actual integers
    for n in range(2, 3001, 2):
        x = (1 << n) - 1; t = trits(x)
        if sum(t) == 3 and max(t) == 1 and t[0] == 0: P(f'    brute: n={n} is a w=4 solution'); assert n == 8
    # Real size usage audit
    P('  where real size enters: only through "n > 8 => c > 5" and "n > 6 => c > 3" (ordering), and b < c.')
    P('  everything else is valuations at 2 and 3 and congruences at 7, 19, 73, 757, 17, 41, 193, 65537.')
    # congruence obstruction lemma: refuted as stated
    P('--- E2.4 the brief\'s Congruence-Obstruction Lemma ---')
    P('  For primes l >= 5 alone it is TRUE and trivial: (8,1,2,5) solves every congruence mod l, and so does')
    P('  (8 + k*L2, 1, 2, 5 + j*L3) whenever L2, L3 are multiples of the orders. Congruences coprime to 6 can never')
    P('  separate a real solution from its lifts.  With the 2-place it is FALSE: n >= 9 means 2^9 | 2^n, so 512 | 13 + 3^c,')
    for c in range(0, 129):
        if (13 + 3 ** c) % 512 == 0: P(f'    c = {c} mod 128 is the only class with 512 | 13 + 3^c'); assert c == 69
    P('  and 69 != 5 mod 128: the anchor lift is cut by the 2-adic place. The finite system {2^9, 3^6, 7, 17, 19, 41, 73,')
    P('  193, 757, 65537} plus exact valuations is a complete certificate for w = 4, n >= 9.')
    # cascade frontier scan
    P('--- E2.5 where the anchor cascade engine closes: all anchors 2^n0 - 3^c0 = K > 0, 3 <= n0 <= 40 ---')
    P('  LEMMA (PROVED): a contradiction needs v2(Dj) > n0-2 or v3(Dm) > c0-1, i.e. some certificate prime l with')
    P('  2^(n0-1) | ord_l(3) | l-1 or 3^c0 | ord_l(2) | l-1. So every certificate holds a prime l > min(2^(n0-1), 3^c0).')
    bylevel = {}; second = []
    for n0 in range(3, 41):
        for c0 in range(1, n0):
            if 3 ** c0 >= 2 ** n0: break
            ok, tr = cascade(n0, c0, primes, otab)
            K = 2 ** n0 - 3 ** c0
            other = [(n, c) for n in range(n0 + 1, 120) for c in [v(3, (1 << n) - K)] if (1 << n) - K == 3 ** c]
            if other: second.append((n0, c0, K, other))
            b = bylevel.setdefault(n0, [0, 0]); b[0] += ok; b[1] += 1
    for n0 in sorted(bylevel):
        P(f'  n0 = {n0:2d}: closed {bylevel[n0][0]:2d} of {bylevel[n0][1]:2d}')
    P(f'  anchors with a second real solution (cannot close, correctly): {second}')
    P('  closures stop at n0 = 18: v2(j) = 16 there, and no prime l < 2*10^5 has 2^17 | l - 1 (the first is 786433 = 6*2^17 + 1).')
    # the short hand chain for K = 13 and K = 37
    assert otab[257] == (16, 256) and otab[97] == (48, 48)
    assert pow(3, 8, 193) == 192 and pow(2, 8, 257) == 256 and pow(3, 128, 257) == 256 and pow(3, 9, 757) == 1 and pow(2, 9, 73) == 1
    assert pow(2, 756 // 2, 757) != 1 and pow(2, 756 // 3, 757) != 1 and pow(2, 756 // 7, 757) != 1
    P('  shortest hand chain (both slices): 2^B | j with B = 6 (K=13) or 4 (K=37) => 16 | j => 193 | 3^j - 1 => 96 | m')
    P('  => 16 | m => 257 | 2^16 - 1 | 2^m - 1 => ord_257(3) = 256 | j => 2^8 | j. Contradiction. 65537 is not needed;')
    P('  the brief\'s 65537 route (32 | m => 65537 | 2^m - 1 => 2^16 | j) is also valid.')
    # w = 6 fracture
    P('--- E2.6 w = 6: where the w=4 kills stop ---')
    def count_tuples(k, target, mod, per):
        pw = [pow(3, e, mod) for e in range(per)]; dist = {0: 1}
        for _ in range(k):
            nd = {}
            for s, c in dist.items():
                for x in pw: t_ = (s + x) % mod; nd[t_] = nd.get(t_, 0) + c
            dist = nd
        return dist.get(target % mod, 0)
    for k in range(1, 6):
        P(f'  ordered {k}-tuples of exponents mod 18 with sum of 3-powers = 0 mod 133: {count_tuples(k, 0, 133, 18)} (random model {18**k/133:.1f})')
    P('  w=4 needed k=3: zero survivors. w=6 needs k=5: survivors exist, so the 9 | n case no longer dies by 7*19.')
    cnt4 = count_tuples(4, 0, 9709, 36); cnt5 = count_tuples(5, 0, 9709, 36)
    P(f'  even with 7*19*73 (mod 36): k=4 survivors {cnt4}, k=5 survivors {cnt5}.')
    # w=6 anchors: multisets of 5 exponents >= 1 with 1 + sum = 2^n
    anchors = []
    for n in range(3, 31):
        x = (1 << n) - 1; d = d_of(n) + 1
        for combo in itertools.combinations_with_replacement(range(1, d + 1), 5):
            if sum(3 ** e for e in combo) == x: anchors.append((n, combo))
    P(f'  w=6 integer anchors (repeated exponents allowed) with n <= 30: {len(anchors)}')
    for a_ in anchors[:30]: P(f'    2^{a_[0]} = 1 + ' + ' + '.join(f'3^{e}' for e in a_[1]))
    P('  each anchor solves every congruence mod l >= 5, so every slice through it must be cut by an exact valuation.')
    P('  the cascade needs ONE free power on each side (2^n0(2^m - 1) = 3^c0(3^j - 1)); with two free 3-powers')
    P('  the right side is 3^b0(3^j1 - 1) + 3^c0(3^j2 - 1), whose 2-adic valuation is not pinned. That is the stall.')
    # w=6, a1 = 1 case first step
    P('  w=6, case a1=1 with e2 >= 3: 2^n = 4 mod 7 and 73, so 3^e2 + 3^e3 + 3^e4 + 3^e5 = 0 mod 7*73.')
    c4 = sum(1 for t_ in itertools.product(range(36), repeat=4)
             if all(sum(pow(3, e, p) for e in t_) % p == 0 for p in (7, 73)))
    P(f'    ordered 4-tuples mod 36 that survive: {c4} (the w=4 analog was a 2-term clash with zero survivors)')
    w4a = [(n, cm) for n in range(3, 31) for cm in itertools.combinations_with_replacement(range(1, d_of(n) + 2), 3) if 1 + sum(3 ** e for e in cm) == 1 << n]
    P(f'  for comparison, w=4 anchors with n <= 30: {w4a}')
    dump('E2.txt')

# ================================================================ E3
def run_E3():
    import numpy as np
    P('=== E3: the 2-adic carry chain and the extinction curve ===')
    from math import comb
    rnd = random.Random(2791)
    for _ in range(300):
        d = rnd.randint(1, 40); eps = [1] + [rnd.randint(0, 1) for _ in range(d - 1)] + [1]
        H = [sum(comb(j, i) * eps[j] for j in range(i, d + 1)) for i in range(d + 1)]
        f3 = sum(e * 3 ** j for j, e in enumerate(eps))
        assert sum(H[i] << i for i in range(d + 1)) == f3
        c = 0
        for i in range(d + 1):
            s = H[i] + c; assert s % 2 == (f3 >> i) & 1; c = s // 2
        assert c == f3 >> (d + 1)
    P('E3.1 f(3) = sum 2^i H_i with H_i = sum_j C(j,i) eps_j; carry chain c_(i+1) = floor((H_i + c_i)/2) reproduces the bits; 300 random OK')
    P('E3.1 c_(d+1) = floor(f(3) / 2^(d+1)) exactly. 2^n | f(3) <=> bits 0..d zero AND c_(d+1) = 0 mod 2^(n-d-1);')
    P('     with the size cap, c_(d+1) must EQUAL 2^(n-d-1).')
    passes = 0; ratios = []
    for n in range(1, 3001):
        d = d_of(n); mx = (3 ** (d + 1) - 1) // 2
        ok = mx >= 2 ** n
        passes += ok
        ratios.append(F(3 ** (d + 1), 2 ** (n + 1)))
    P(f'E3.2 can c_(d+1) reach 2^(n-d-1) at all? Only if (3^(d+1)-1)/2 >= 2^n. That holds for {passes} of n = 1..3000 ({passes/3000:.4f}).')
    P(f'     max c_(d+1) / 2^(n-d-1) = 3^(d+1)/2^(n+1) ranges over [{float(min(ratios)):.4f}, {float(max(ratios)):.4f}]: brief\'s "within 1.5" is right,')
    P('     but on the other ~63% of n even the all-ones f falls short: those n die by real size alone (top-trit cut).')
    # extinction curve via meet in the middle
    def curve(base, n, need_e0=True):
        x = 1 << n; d = 0; p = base
        while p <= x: p *= base; d += 1
        if d < 1: return d, None, None
        # eps_0 = 1 (if need_e0), eps_d = 1, middle free
        lo_idx = list(range(1, (d + 1) // 2 + 1)); hi_idx = list(range((d + 1) // 2 + 1, d))
        def sums(idx, base0):
            arr = np.array([base0], dtype=np.uint64)
            for j in idx:
                arr = np.concatenate([arr, arr + np.uint64(pow(base, j, 1 << 64))])
            return arr
        A = sums(lo_idx, 1 if need_e0 else 0); Bv = sums(hi_idx, pow(base, d, 1 << 64))
        # for each K: number of pairs with A + B = 0 mod 2^K ; K* = max K with count > 0
        counts = []
        Kmax = 0
        for K in range(1, n + 1):
            mask = np.uint64((1 << K) - 1)
            a = np.sort(A & mask); bneg = ((np.uint64(0) - Bv) & mask)
            lo = np.searchsorted(a, bneg, 'left'); hi = np.searchsorted(a, bneg, 'right')
            c = int((hi - lo).sum()); counts.append(c)
            if c == 0: break
            Kmax = K
        return d, Kmax, counts
    rows = []
    P('E3.3 extinction: survivors S(K) = #{eps in {0,1}^(d+1), eps_0 = eps_d = 1 : f(3) = 0 mod 2^K}, K* = last K with S > 0')
    P('     n   d   K*   K*/n   K*-(d-1)   S(1..6)                     model 2^(d-1-K) at K=6')
    for n in range(9, 61):
        d, Ks, cs = curve(3, n)
        rows.append((n, d, Ks))
        P(f'  {n:3d} {d:3d} {Ks:4d} {Ks/n:6.3f} {Ks-(d-1):6d}     {cs[:6]}   {2**(d-1-6):.1f}')
        assert Ks < n           # no #406 solution for 9 <= n <= 60 (consistent with E2.0)
    xs = [r[0] for r in rows]; ys = [r[2] for r in rows]
    nbar = sum(xs) / len(xs); ybar = sum(ys) / len(ys)
    slope = sum((a - nbar) * (b - ybar) for a, b in zip(xs, ys)) / sum((a - nbar) ** 2 for a in xs)
    P(f'E3.3 least-squares slope of K*(n) over n = 9..60: {slope:.4f}   (log_3 2 = 0.6309)  MEASURED')
    P(f'     mean of K* - (d-1): {sum(r[2]-(r[1]-1) for r in rows)/len(rows):.2f}; range {min(r[2]-(r[1]-1) for r in rows)}..{max(r[2]-(r[1]-1) for r in rows)}')
    rec = 4745 * 2 ** 47
    assert in_C3(rec) and len(trits(rec)) == 38
    P('     record: d = 37 (n = 59, 60) reaches K* = 47 via f(3) = 4745 * 2^47 = 11110010110101101110101010110010110001_3')
    P('     (a 2^-11 event under the coin model; MEASURED, no structure claimed). Slope without n = 59, 60:')
    xs2 = xs[:-2]; ys2 = ys[:-2]; nb = sum(xs2)/len(xs2); yb = sum(ys2)/len(ys2)
    P(f'     {sum((a-nb)*(b-yb) for a,b in zip(xs2,ys2))/sum((a-nb)**2 for a in xs2):.4f}')
    # base 5
    P('E3.4 base 5 (eps_0 = eps_d = 1):')
    r5 = []
    for n in range(9, 64, 3):
        d, Ks, cs = curve(5, n)
        r5.append((n, d, Ks)); P(f'  n={n:3d} d={d:3d} K*={Ks:3d} K*/n={Ks/n:.3f}')
    P('E3.4 base 4: f(4) = sum eps_j 4^j has v_2 = 2*min{j : eps_j = 1}. With eps_0 = 1: K* = 0 for every n.')
    P('     Without it (f != 0): K* = 2d >= n - 1, every even n survives to K = n (f = X^(n/2)). No extinction: the control passes.')
    dump('E3.txt')

def run_CTRL():
    P('=== CTRL: lethal-control gauntlet, as run in this build ===')
    t = R0([0, 1])
    # halving in R0+: never terminates, bounded
    x = t + 5
    for k in range(200): x = halve_R0(x)
    assert x.deg() == 1 and x.c[0] == 0
    P('plain halving on t+5 in R0+: after 200 steps = (1/2^200) t + 0; never reaches 0 (R0+ cannot prove the wire stops), bounded: OK')
    # B3 on t-1, t-5, t-17
    for c0 in (-1, -5, -17):
        x = t + c0; s = 0
        for k in range(300): x, s = B3_R0(x, s)
        P(f'B3 on t{c0:+d}: after 300 steps lead coeff = {float(x.lead()):.3e}, constant term {x.c[0]}: bounded, non-terminating')
    # 76/5 cycle and 251/13 cycle with exact T on Q_(6)
    def Tq(x): return x / 2 if x.numerator % 2 == 0 else (3 * x + 1) / 2
    for g, per in ((F(76, 5), 5), (F(251, 13), 8)):
        y = g
        for _ in range(per): y = Tq(y)
        assert y == g
        P(f'ghost {g}: a T-cycle of period {per} in Q_(6)+; not in R0 (P0.1b); not an integer solution of anything in E2')
    P('Base 4 / Base 5 / 5x+1 / negative cycles: see E1, E3, P0 lines. Summary table in build280.md.')
    dump('CTRL.txt')

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'ALL'
    for k, fn in (('P0', run_P0), ('E1', run_E1), ('E2', run_E2), ('E3', run_E3), ('CTRL', run_CTRL)):
        if what in (k, 'ALL'): fn()
