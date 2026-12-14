"""Build 296: one-variable p-adic interpolation lenses on #406 and B_{3,2}.

modes: P0 | E1 | E2 | CTRL      (python3 -I padicsml296.py MODE)
All arithmetic exact (Python integers, Fractions). p-adic numbers are handled as residues mod p^K with K stated.
"""
import sys, os, math, random
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def dump(n):
    open(os.path.join(RAW, n), 'w').write('\n'.join(OUT) + '\n'); OUT.clear()

def vp(x, p):
    if x == 0: return 10 ** 9
    if isinstance(x, F): return vp(x.numerator, p) - vp(x.denominator, p)
    v = 0
    while x % p == 0: x //= p; v += 1
    return v

def dlog(g, target, p, K, step):
    """exponent x mod p^K with g^x = target mod p^(K + step), where g = 1 mod p^step, v_p(log g) = step.
    Digit-by-digit lifting; target must be = 1 mod p^step. Returns x mod p^K."""
    M = p ** (K + step); x = 0
    for k in range(K):
        for d in range(p):
            c = x + d * p ** k
            if (pow(g, c, M) - target) % p ** (k + step + 1) == 0: x = c; break
        else: raise ValueError('no lift')
    return x

def B32(y):
    if y % 2 == 0: return y // 2
    r = y % 8
    if r in (1, 5): return (3 * y + 1) // 4
    return (9 * y + 5) // 8 if r == 3 else (9 * y + 9) // 8

def cantor(D):
    """all K = sum of distinct 3^j, j < D, with K = 1 mod 3 (trit 0 equal 1)"""
    out = []
    for mask in range(1 << (D - 1)):
        K = 1 + sum(3 ** (j + 1) for j in range(D - 1) if mask >> j & 1)
        out.append(K)
    return out

def root_count(vals):
    """dominant-coefficient root bound from the list of coefficient valuations: largest k attaining the minimum"""
    m = min(vals)
    return max(k for k, v in enumerate(vals) if v == m)

def coeff_vals(K0, p, vlog, nterms):
    """valuations of the coefficients of a^m - K0 = (1 - K0) + sum_k (log a)^k / k! m^k, given v_p(log a) = vlog:
    v(c_0) = v(1 - K0), v(c_k) = k vlog - v_p(k!)."""
    return [vp(1 - K0, p)] + [k * vlog - vp(math.factorial(k), p) for k in range(1, nterms)]

# ------------------------------------------------------------------ P0
def P0():
    P('=== P0 premise checks ===')
    P('P0.1  4^m = sum_k C(m,k) 3^k: term k has 3-adic size 3^(-k), so the sum converges for every m in Z_3.  Right.')
    ok = all(sum(math.comb(m, k) * 3 ** k for k in range(m + 1)) == 4 ** m for m in range(60))
    P(f'      binomial identity checked for m < 60: {ok}')
    P('P0.2  "trit j of 4^m is locally constant on 3-adic balls of radius 3^-j, not one power series".  Right:')
    bad = 0
    for j in range(1, 7):
        for m in range(3 ** j):
            t0 = (4 ** m // 3 ** j) % 3
            for z in range(1, 6):
                bad += ((4 ** (m + 3 ** j * z) // 3 ** j) % 3) != t0
    P(f'      trit j depends only on m mod 3^j (j = 1..6, 5 shifts each): {bad} violations. A nonconstant locally constant function is not analytic.')
    P('P0.3  (a) 4^m = 1 + 3^a: the dominant-coefficient bound is 1 and there is exactly one root in Z_3. Right.')
    for a in range(1, 7):
        N = root_count(coeff_vals(1 + 3 ** a, 3, 1, 40))
        r = dlog(4, 1 + 3 ** a, 3, 12, 1)
        P(f'      a = {a}: bound N = {N}; root m mod 3^12 = {r}' + ('  <- the integer m = 1 (n = 2)' if r == 1 else '  (a non-integer 3-adic ghost)'))
    P('P0.4  w = 2: 1 + 3^a = 0 has no root in Z_2: 3^a for a in Z_2 is = 1 or 3 mod 8, and -1 = 7 mod 8. Right.')
    P('      consequence: v_2(1 + 3^a) <= 2 for every integer a, so 1 + 3^a = 2^n forces n <= 2: (a, n) = (0, 1), (1, 2).',
      'check a < 2000:', all(vp(1 + 3 ** a, 2) <= 2 for a in range(2000)))
    c5 = dlog(9, F(-13, 3).numerator * pow(F(-13, 3).denominator, -1, 2 ** 80) % 2 ** 80, 2, 70, 3)   # z with 3 * 9^z = -13
    ch = 1 + 2 * c5
    P(f'P0.5  13 + 3^c = 0 in Z_2: c is odd, c = 1 + 2z with 9^z = -13/3; c-hat mod 2^7 = {ch % 128}, mod 2^6 = {ch % 64}.',
      ' Brief: c = 5 mod 64 and 69 mod 128.', 'Right.' if (ch % 64, ch % 128) == (5, 69) else 'MISMATCH')
    P('P0.6  "S = 1 + sum_(i <= w-2) 3^(a_i) = 5 or 7 mod 8 for every even w >= 4".  Half right: a root for the last exponent exists')
    P('      iff S = 5 or 7 mod 8, and that depends on the prefix, not just on w. Count over prefixes 0 < a1 < ... (w = 4, exps < 12):')
    from itertools import combinations
    tot = good = 0
    for a, b in combinations(range(1, 12), 2):
        S = 1 + 3 ** a + 3 ** b; tot += 1; good += (S % 8 in (5, 7))
    P(f'      {good} of {tot} prefixes have a 2-adic root (the rest have none, so they are closed outright for large n).')
    P('P0.7  v_2(9^m u + 1) = 3 + v_2(m - m_hat(u)) for u = 7 mod 8.  Right (E2 proves it in two lines).')
    P('      "(9^m u + 1)/8 = (u+1)/8 - m mod 4": actually holds mod 8, since (9^m - 1)/8 = m + 8 C(m,2) + ... = m mod 8.')
    bad = sum(((9 ** m * u + 1) // 8 - ((u + 1) // 8 - m)) % 8 != 0 for u in range(7, 400, 8) for m in range(60))
    P(f'      checked u = 7 mod 8 < 400, m < 60: {bad} failures mod 8')
    P('P0.8  "v_2(m - m_hat) cannot exceed log2 m unless m_hat agrees with m to > log2 m bits": that is a restatement, not a bound.')
    P('      The true ceiling is size: 3 + v_2(m - m_hat) = v_2(9^m u + 1) <= log2(9^m u + 1). Large values DO occur, at m = m_hat mod 2^k.')
    dump('P0.txt')

# ------------------------------------------------------------------ E1
def E1():
    P('=== E1 #406 through one-variable p-adic interpolation ===')
    P('E1.0 v_3(log 4) = 1: log(1 + 3) = 3 - 9/2 + 27/3 - ...; term k has valuation k - v_3(k) >= 2 for k >= 2. So only the first term sets it.')
    P('     same for v_2(log 9) = 3 (9 = 1 + 8; term k has valuation 3k - v_2(k) >= 5 for k >= 2).')
    P('E1.1 3-adic side. On m in Z_3, F_K(m) = 4^m - K = sum_k (log 4)^k / k! m^k - K, with v_3(log 4) = 1.')
    P('  coefficient sizes: v_3(c_k) = k - v_3(k!) for k >= 1, which is 1 at k = 1 and >= 2 for k >= 2.')
    for k in range(1, 13):
        assert (k - vp(math.factorial(k), 3) >= 2) or k == 1
    P('  so for K = 1 mod 3 (v_3(c_0) >= 1) the dominant-coefficient bound is exactly 1, and the root exists (the map m -> 4^m')
    P('  is a bijection Z_3 -> 1 + 3Z_3, because log 4 has valuation exactly 1). For K = 2 mod 3 the bound is 0: no root.')
    Ks = cantor(10)
    ints = []; agree = []
    for K in Ks:
        N = root_count(coeff_vals(K, 3, 1, 40))
        assert N == 1
        r = dlog(4, K, 3, 30, 1)
        if r < 64 and 4 ** r == K: ints.append((K, r))
        # how many leading 3-adic digits of m_hat agree with a 'small' integer: smallest k with r_k > 3*k  (r_k = m_hat mod 3^k)
        agree.append(max(k for k in range(1, 31) if (r % 3 ** k) <= 2 * k + 2) if any((r % 3 ** k) <= 2 * k + 2 for k in range(1, 31)) else 0)
    P(f'  all {len(Ks)} Cantor integers K < 3^10 with K = 1 mod 3: every one has exactly one root m_hat(K) in Z_3 (bound 1, root found mod 3^30).')
    P(f'  roots that are nonnegative integers (K a power of 4): {ints}  -> exactly n = 0, 2, 8.')
    from collections import Counter
    P(f'  how far the root looks like a small integer (largest k with m_hat mod 3^k <= 2k + 2): {sorted(Counter(agree).items())}')
    P('  READING: the 3-adic lens alone can never exclude a single K: it always has an exact 3-adic "time" m_hat(K).')
    P('  2^aleph0 Cantor 3-adic integers, 2^aleph0 roots. Only integrality of m_hat, an archimedean/size fact, can kill K.')
    P()
    P('E1.2 2-adic side. 1 + sum 3^(a_i) = 2^n with the last exponent c free: S + 3^c = 2^n, S = prefix sum.')
    P('  3^c for c in Z_2 is analytic on each parity class (c = c0 + 2z, 3^c = 3^c0 9^z, v_2(log 9) = 3), and 3^(Z_2) = {1, 3 mod 8}.')
    P('  So S + 3^c = 0 has a (unique) root c_hat in Z_2 iff -S = 1 or 3 mod 8, i.e. S = 7 or 5 mod 8; then for every integer c,')
    P('     v_2(S + 3^c) = 1 if c != c_hat mod 2,  and  2 + v_2(c - c_hat) otherwise      (PROVED: v_2(3^x - 1) = 2 + v_2(x) for even x).')
    from itertools import combinations
    bad = 0; rows = []
    for a, b in combinations(range(1, 13), 2):
        S = 1 + 3 ** a + 3 ** b
        if S % 8 not in (5, 7):
            bad += any(vp(S + 3 ** c, 2) > 2 for c in range(b + 1, 200)); continue
        tgt = (-S) % 2 ** 90
        c0 = 1 if tgt % 8 == 3 else 0
        z = dlog(9, tgt * pow(3 ** c0, -1, 2 ** 90) % 2 ** 90, 2, 80, 3); ch = c0 + 2 * z
        for c in range(b + 1, 300):
            v = vp(S + 3 ** c, 2)
            pred = 1 if (c - ch) % 2 else 2 + vp(c - ch % 2 ** 81, 2)
            bad += (v != pred)
            if S + 3 ** c == 2 ** v: rows.append((a, b, c, v))
    P(f'  checked every prefix 0 < a < b <= 12 against c in (b, 300): {bad} failures of the valuation law (and no-root prefixes never exceed v = 2).')
    P(f'  integer solutions found (a, b, c, n): {rows}')
    P('  The (1, 2) prefix: 13 + 3^c = 0 in Z_2.')
    tgt = (-13) % 2 ** 260; z = dlog(9, tgt * pow(3, -1, 2 ** 260) % 2 ** 260, 2, 250, 3); ch = 1 + 2 * z
    P(f'    c_hat mod 2^k for k = 4..12: {[ch % 2 ** k for k in range(4, 13)]}')
    P('    the integer c = 5 agrees with c_hat to exactly 6 bits, so 13 + 3^5 = 2^(2+6) = 2^8 = 256: that IS n = 8.')
    P('    Any other solution needs c = c_hat mod 2^(n-2) with n > 1.585 c, i.e. c equal to its own residue r_K = c_hat mod 2^K for')
    P('    K about 1.585 c. In each dyadic range [2^j, 2^(j+1)) there is one candidate, r_(j+1); it must have bits j+1 .. K-1 of c_hat all 0.')
    rows2 = []
    for j in range(3, 7):
        r = ch % 2 ** (j + 1)
        if r < 2 ** j: rows2.append(f'[{2 ** j}, {2 ** (j + 1)}): no candidate (r_{j + 1} = {r} < {2 ** j})'); continue
        K = math.ceil(1.585 * r) - 2
        ok = (ch % 2 ** K) == r
        rows2.append(f'[{2 ** j}, {2 ** (j + 1)}): candidate c = {r} needs c_hat = c mod 2^{K}: {"yes" if ok else "no"}')
    P('    by dyadic range of c:'); [P('      ' + x) for x in rows2]
    P('    So the prefix (1, 2) has no solution with 8 <= c < 128, read off the 2-adic digits of c_hat alone (the c < 8 range is')
    P('    the hand check: c = 5 is n = 8). Extending this per prefix is finite work per dyadic range, but there are infinitely many')
    P('    ranges and infinitely many prefixes: the lens closes one family at a time and never all of them.')
    P('  READING: each place alone has an exact root for most prefixes; n = 8 is where the 3-adic root (m_hat(256) = 4) is an integer')
    P('  AND the 2-adic root c_hat(13) agrees with the integer 5 long enough. Only the two places plus size together separate it.')
    dump('E1.txt')

# ------------------------------------------------------------------ E2
def E2():
    P('=== E2 the handoff-fuel law on B_{3,2} ===')
    P('Ghost -5 run: x + 5 = 2^(3m + r) u, u odd. m long steps give x_m + 5 = 2^r 9^m u. With r = 2: x_m + 9 = 4 (9^m u + 1),')
    P('so the fuel deposited on ghost -9 is f = 2 + v_2(9^m u + 1).')
    P('LAW (PROVED). 9 = 1 + 8, so the powers 9^x (x in Z_2) fill exactly 1 + 8 Z_2 and v_2(9^x - 1) = 3 + v_2(x).')
    P('  If u = 7 mod 8 then -1/u = 1 mod 8, so -1/u = 9^(m_hat) for a unique m_hat(u) in Z_2, and')
    P('     9^m u + 1 = u (9^m - 9^m_hat) = u 9^m_hat (9^(m - m_hat) - 1)  =>  v_2(9^m u + 1) = 3 + v_2(m - m_hat(u)).')
    P('  If u = 3 mod 8: 9^m u + 1 = u + 1 = 4 mod 8, so v = 2 (fuel 4). If u = 1 mod 4: v = 1 (fuel 3). No m-dependence at all.')
    P('  So:  fuel = 3 (u = 1 mod 4),  4 (u = 3 mod 8),  5 + v_2(m - m_hat(u)) (u = 7 mod 8).')
    P('  Mirror (ghost -9 -> -5, r = 2): fuel 2 + v_2(9^m u - 1) = 5 + v_2(m - m_check(u)) for u = 1 mod 8, 9^m_check = 1/u.')
    bad = 0; checks = 0; Kb = 700
    hats = {}
    for u in range(7, 500, 8):
        mh = dlog(9, (-pow(u, -1, 2 ** (Kb + 3))) % 2 ** (Kb + 3), 2, Kb, 3); hats[u] = mh
        for m in range(1, 201):
            v = vp(9 ** m * u + 1, 2); pred = 3 + vp(m - mh, 2)
            bad += v != pred; checks += 1
    P(f'  identity checked for all u = 7 mod 8, u < 500, 1 <= m <= 200 (m_hat known mod 2^{Kb}): {checks} cases, {bad} failures.')
    bad2 = 0; checks2 = 0
    for u in range(9, 500, 8):
        mc = dlog(9, pow(u, -1, 2 ** (Kb + 3)), 2, Kb, 3)
        for m in range(1, 201):
            bad2 += vp(9 ** m * u - 1, 2) != 3 + vp(m - mc, 2); checks2 += 1
    P(f'  mirror law, u = 1 mod 8 (u > 1), u < 500, m <= 200: {checks2} cases, {bad2} failures.')
    P('  Live check on actual B_{3,2} orbits: x0 = 2^(3m+2) u - 5, run m steps, read the fuel and the L\' run that follows.')
    bad3 = 0; n3 = 0
    for u in range(7, 200, 8):
        for m in range(1, 41):
            x = 2 ** (3 * m + 2) * u - 5
            word = []
            for _ in range(m):
                word.append('L' if x % 8 == 3 else ('Lp' if x % 8 == 7 else 'other')); x = B32(x)
            ok = word == ['L'] * m and x == 4 * 9 ** m * u - 5 and x % 8 == 7
            f = vp(x + 9, 2); ok &= f == 5 + vp(m - hats[u], 2)
            run = 0
            while x % 8 == 7: x = B32(x); run += 1
            ok &= run == f // 3
            bad3 += not ok; n3 += 1
    P(f'  {n3} orbits (u = 7 mod 8 < 200, m <= 40): word L^m, landing 4 9^m u - 5 = 7 mod 8, fuel 5 + v_2(m - m_hat), then exactly')
    P(f'  floor(fuel/3) L\' steps: {bad3} failures.')
    P()
    P('The ghost clock. m_hat(u) is a 2-adic "time" at which the handoff would carry infinite fuel. A real run of length m gets')
    P('5 + (number of low bits m shares with m_hat). Over m = 1..M the fuel exceeds 5 + k for about M / 2^(k+1) values of m, and the')
    P('record fuel up to M is 5 + (largest k with some 1 <= m <= M, m = m_hat mod 2^k) (MEASURED below):')
    for u in (7, 15, 23, 31, 127, 255, 511 - 8 * 0):
        if u not in hats:
            hats[u] = dlog(9, (-pow(u, -1, 2 ** (Kb + 3))) % 2 ** (Kb + 3), 2, Kb, 3)
        mh = hats[u]
        rec = []
        for M in (10, 100, 1000, 10000):
            best = max(3 + vp(m - mh, 2) for m in range(1, M + 1)) + 2
            kmax = max(k for k in range(0, 40) if (mh % 2 ** k or 2 ** k) <= M)
            rec.append((M, best, 5 + kmax))
        P(f'  u = {u:3d}: m_hat mod 2^16 = {mh % 2 ** 16:5d}; (M, record fuel, predicted 5 + k_max): {rec}')
    P('  The record fuel grows like log2 M (+5): a handoff can only carry a big tank if the run length m hits m_hat(u) 2-adically.')
    P('  That is a per-handoff statement. A binge strings many handoffs whose (m, u) are set by the previous tank, so a long binge')
    P('  needs the run lengths to keep landing near a moving 2-adic target. Each landing costs bits of the start (CONDITIONAL / OPEN to chain).')
    dump('E2.txt')

# ------------------------------------------------------------------ CTRL
def CTRL():
    P('=== CTRL lethal controls ===')
    P('[5x+1 / B_5] the same clock law holds with 5 = 1 + 4: v_2(5^x - 1) = 2 + v_2(x), so for u = 3 mod 4,')
    bad = 0
    for u in range(3, 400, 4):
        mh = dlog(5, (-pow(u, -1, 2 ** 300)) % 2 ** 300, 2, 290, 2)
        for m in range(1, 150): bad += vp(5 ** m * u + 1, 2) != 2 + vp(m - mh, 2)
    P(f'  v_2(5^m u + 1) = 2 + v_2(m - m_hat_5(u)): {bad} failures (u < 400, m < 150). The law lives on divergent 5x+1 too, so it')
    P('  can never prove convergence by itself: it is a bookkeeping law for tanks, machine-blind.')
    P('[negative cycles] u = -1: 9^m (-1) + 1 = 1 - 9^m, root m_hat = 0, an integer: fuel 3 + v_2(m) + 2. The ghost itself is the case where the')
    P('  2-adic clock time is a genuine integer. Checked:', all(vp(1 - 9 ** m, 2) == 3 + vp(m, 2) for m in range(1, 300)))
    P('  -17 (3x+1 negative cycle) and -1: their 3x+1 runs are single-ghost; no handoff, the law is vacuous there.')
    P('[rational ghosts 76/5, 251/13] u may be any 2-adic unit, rationals with odd denominators included:')
    for u in (F(76, 5), F(251, 13), F(-7, 5), F(23, 13)):
        uu = u.numerator * pow(u.denominator, -1, 2 ** 300) % 2 ** 300
        if uu % 8 != 7: P(f'  u = {u}: u = {uu % 8} mod 8, fuel constant {2 + vp(u + 1, 2)}'); continue
        mh = dlog(9, (-pow(uu, -1, 2 ** 300)) % 2 ** 300, 2, 290, 3)
        b = sum(vp(9 ** m * u + 1, 2) != 3 + vp(m - mh, 2) for m in range(1, 150))
        P(f'  u = {u} (= 7 mod 8 2-adically): law holds for m < 150 with {b} failures. Rational starts obey the same clock.')
    P('[B_3 / halving] B_3 has one odd branch per return and one ghost (-1 type); halving has none. No handoff: nothing to measure.')
    P('[base 5 {0,1} analogue of #406] 2^n = 1 mod 5 needs 4 | n; 16 = 1 + 15 and v_5(log 16) = 1, so every K = 1 mod 5 (digits {0,1} or not)')
    ok = True
    for K in [1 + 5 * x for x in range(1, 200)]:
        try: r = dlog(16, K, 5, 10, 1)
        except ValueError: ok = False
        ok &= (pow(16, r, 5 ** 11) - K) % 5 ** 11 == 0
    P(f'  has an exact 5-adic root (199 K checked mod 5^11: {ok}). Same no-go: one place alone never kills a K.')
    P('[base 4] 2^(2k) = 4^k is always a {0,1} string in base 4: every root is a genuine integer, infinitely many true solutions.')
    P('  The lens says "root exists" for all of them and is right: it raises no false alarm, and it cannot tell real from ghost.')
    dump('CTRL.txt')

if __name__ == '__main__':
    {'P0': P0, 'E1': E1, 'E2': E2, 'CTRL': CTRL}[sys.argv[1] if len(sys.argv) > 1 else 'P0']()
