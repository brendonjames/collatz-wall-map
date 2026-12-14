# Build 396 P0: lap identities of every known cycle, the coprime {2, p} triple, its quality, and the two-sided squeeze.
# Exact integers and fractions; logs only for the printed quality (mpmath, 40 digits, plus an interval check).
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as F
from math import gcd
import mpmath as mp
from sympy import factorint
mp.mp.dps = 40
out = []
def say(s): out.append(s); print(s, flush=True)
def rad(n):
    r = 1
    for p in factorint(n): r *= p
    return r
# each machine: step(y) -> (new y, multiplier exponent a (power of p), halvings k, additive part h)  with y' = (p^a y + h) / 2^k
def m3x1(y):           # 3x+1, halving to odd counted inside: x odd -> 3x+1, then halve once per even step
    if y % 2 == 0: return y // 2, 0, 1, 0
    return 3 * y + 1, 1, 0, 1
def m3xm1(y):
    if y % 2 == 0: return y // 2, 0, 1, 0
    return 3 * y - 1, 1, 0, -1
def m5x1(y):
    if y % 2 == 0: return y // 2, 0, 1, 0
    return 5 * y + 1, 1, 0, 1
def mB32(y):
    if y % 2 == 0: return y // 2, 0, 1, 0
    if y % 4 == 1: return (3 * y + 1) // 4, 1, 2, 1
    if y % 8 == 3: return (9 * y + 5) // 8, 2, 3, 5
    return (9 * y + 9) // 8, 2, 3, 9
def mB5(y):
    if y % 2 == 0: return y // 2, 0, 1, 0
    if y % 4 == 3: return (5 * y + 1) // 4, 1, 2, 1
    return (5 * y + 3) // 4, 1, 2, 3
def lap(step, x0, p):
    """run one lap from x0; returns (cycle list, A exponent of p, K halvings, C_W) with p^A x0 + C_W = 2^K x0"""
    y = x0; A = K = 0; C = 0; cyc = [x0]
    for _ in range(10000):
        y2, a, k, h = step(y)
        C = p ** a * C + h * 2 ** K      # running identity p^A x0 + C = 2^K y
        A += a; K += k; y = y2
        assert p ** A * x0 + C == 2 ** K * y
        if y == x0: return cyc, A, K, C
        cyc.append(y)
    raise RuntimeError
def qual(a, b, c):
    r = rad(a * b * c)
    q = mp.log(c) / mp.log(r)
    qi = mp.iv.log(mp.iv.mpf(c)) / mp.iv.log(mp.iv.mpf(r))
    return r, q, qi
say('== P0.1 + P0.2: one lap of every known cycle, reduced triple, quality')
say('machine | cycle (min first) | A (power of p) | K (halvings) | C_W | C_W / x0 | gcd of identity | reduced A + B = C | rad | q')
rows = [('3x+1', m3x1, 3, [1]), ('3x+1 negative', m3x1, 3, [-1, -5, -17]), ('3x-1', m3xm1, 3, [1, 5, 17]),
        ('5x+1', m5x1, 5, [1, 13, 17]), ('B3,2', mB32, 3, [1, 7]), ('B5', mB5, 5, [1, 31, 37, 61])]
for name, st, p, starts in rows:
    for x0 in starts:
        cyc, A, K, C = lap(st, x0, p)
        if x0 > 0: assert x0 == min(cyc)
        else: assert x0 == max(cyc)     # for negative cycles the 'smallest in size' element
        assert C % x0 == 0
        B0 = C // x0                      # = 2^K - p^A
        assert B0 == 2 ** K - p ** A
        g = gcd(gcd(p ** A * x0, C), 2 ** K * x0)
        assert g == abs(x0)
        a, b, c = (p ** A, B0, 2 ** K) if B0 > 0 else (2 ** K, -B0, p ** A)
        r, q, qi = qual(a, b, c)
        assert qi.a <= q <= qi.b
        say(f'{name} | {cyc[:6]}{"…" if len(cyc) > 6 else ""} (len {len(cyc)}) | {A} | {K} | {C} | {B0} | {g} | {a} + {b} = {c} | {r} | {mp.nstr(q, 10)}')
say('')
say('== P0.1 two-sided squeeze on the 3x+1-type machines with one odd step per p-power (3x+1, 5x+1, 3x-1 positive):')
say('   exact: 2^K / p^U = prod over odd x_t of (1 + h/(p x_t)); checked as a Fraction identity; then the bounds')
for name, st, p, h, starts in [('3x+1', m3x1, 3, 1, [1]), ('5x+1', m5x1, 5, 1, [1, 13, 17]), ('3x-1', m3xm1, 3, -1, [1, 5, 17])]:
    for x0 in starts:
        cyc, A, K, C = lap(st, x0, p)
        odd = [x for x in cyc if x % 2]
        prod = F(1)
        for x in odd: prod *= F(p * x + h, p * x)
        assert prod == F(2 ** K, p ** A)
        lam = mp.log(mp.mpf(2) ** K / mp.mpf(p) ** A)
        U = A; xmn, xmx = min(odd), max(odd)
        up = U / mp.mpf(p * xmn); lo_brief = U / mp.mpf(p * xmx); lo_true = U * mp.log(1 + mp.mpf(h) / (p * xmx)) if h > 0 else None
        if h < 0:
            lo = -U * mp.log(1 - mp.mpf(1) / (p * xmx)); hi = -U * mp.log(1 - mp.mpf(1) / (p * xmn))
            say(f'   {name} cycle {x0}: U={U}, K={K}, here p^U > 2^K and |log(2^K/p^U)| = {mp.nstr(-lam, 8)} sits in [U|log(1-1/(p x_max))|, U|log(1-1/(p x_min))|] = [{mp.nstr(lo, 8)}, {mp.nstr(hi, 8)}] [{"holds" if lo - mp.mpf(10)**-30 <= -lam <= hi + mp.mpf(10)**-30 else "FAILS"}] (the brief\'s positive-cycle bounds do not apply)')
            continue
        say(f'   {name} cycle {x0}: U={U}, K={K}, log(2^K/p^U) = {mp.nstr(lam, 8)}; brief upper U/(p x_min) = {mp.nstr(up, 8)} '
            f'[{"holds" if (lam < up if h > 0 else True) else "FAILS"}]; brief lower U/(p x_max) = {mp.nstr(lo_brief, 8)} [{"holds" if lo_brief < lam else "FAILS"}]'
            + (f'; true lower U log(1 + 1/(p x_max)) = {mp.nstr(lo_true, 8)} [{"holds" if lo_true <= lam else "FAILS"}]' if lo_true is not None else ''))
        if h > 0:
            B = 2 ** K - p ** A
            say(f'      size squeeze B < 2^K U/(p x_min): {B} < {mp.nstr(mp.mpf(2) ** K * U / (p * xmn), 8)} [{"holds" if B * p * xmn < 2 ** K * U else "FAILS"}]'
                f'   i.e. x_min < U 2^K/(p B) = {mp.nstr(mp.mpf(U) * 2 ** K / (p * B), 8)}')
say('')
say('== Rational cycles: every word with K halvings and U odd steps closes on the rational x0 = C_W / (2^K - 3^U); same triple for all of them')
for K, U in [(5, 3), (8, 5)]:
    B = 2 ** K - 3 ** U
    xs = set()
    from itertools import combinations
    # word: positions of the U odd steps among the K + U steps, first step odd; x0 = C_W / B with the 3x+1 lap recurrence
    n = K + U
    cnt = 0
    for pos in combinations(range(n), U):
        if pos[0] != 0: continue
        Cw = 0; k = 0; a = 0
        for i in range(n):
            if i in pos: Cw = 3 * Cw + 2 ** k; a += 1
            else: k += 1
        x0 = F(Cw, B)
        # verify the word really is a cycle of 3x+1 on rationals with odd denominator: run it
        y = x0; ok = True
        for i in range(n):
            if i in pos:
                if y.denominator % 2 == 0 or (y.numerator % 2 == 0): ok = False; break
                y = 3 * y + 1
            else:
                if y.numerator % 2: ok = False; break
                y = y / 2
        if ok and y == x0: xs.add(x0); cnt += 1
    r, q, _ = qual(3 ** U, B, 2 ** K)
    say(f'   (K, U) = ({K}, {U}): B = {B}; {cnt} genuine rational cycle starts, e.g. {sorted(xs)[:6]}; triple {3**U} + {B} = {2**K}, rad {r}, q = {mp.nstr(q, 8)}; '
        f'19/5 present: {F(19,5) in xs}; 251/13 present: {F(251,13) in xs}')
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
