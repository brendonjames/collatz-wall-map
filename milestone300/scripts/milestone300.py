#!/usr/bin/env python3
"""Build 300: co-weight / bit-run / NAF pincers on B_{3,2} relays.  Modes: P0 | E1 | CTRL.
Relay = maximal run of long steps (y = 3 mod 4): L on 3 mod 8, y -> (9y+5)/8 (ghost -5); L' on 7 mod 8, y -> (9y+9)/8 (ghost -9).
Post-seam scan of 2^(3m+2)-9 to m = 10^10 is scripts/naftree300.c (raw/overrun_M*.txt)."""
import sys, math, collections, random
RAW = '/mnt/project-files/milestone300/raw/'
_out = None
def say(s=''):
    print(s); _out.write(s + '\n'); _out.flush()
S2 = lambda x: bin(x).count('1')
def runs2(y):          # number of i >= 0 with bit_i != bit_{i+1}, zero padding above (y > 0)
    assert y > 0
    return bin(y ^ (y >> 1)).count('1')
def naf_weight(z):     # nonzero digits of the canonical non-adjacent form (any integer)
    w = 0
    while z:
        if z & 1:
            d = 2 - (z & 3); z -= d; w += 1
        z >>= 1
    return w
def R(y):              # one B_{3,2} return-map step (any integer; Python >> is floor, exact where used)
    if y & 1 == 0: return y >> 1
    r = y & 7
    if r in (1, 5): return (3 * y + 1) >> 2
    if r == 3: return (9 * y + 5) >> 3
    return (9 * y + 9) >> 3
def relay(y, cap=10**7):
    """(length, handoffs, word-string-or-None, end value). Stops at the first non-long step, or at a ghost."""
    n = h = 0; last = None
    while y & 3 == 3 and n < cap:
        if y in (-5, -9): return (math.inf, h, None, y)
        c = 'P' if y & 7 == 7 else 'L'
        if last is not None and c != last: h += 1
        last = c; y = R(y); n += 1
    return (n, h, None, y)
def relay_len(y): return relay(y)[0]
def v2(x):
    x = abs(x); return (x & -x).bit_length() - 1
def word_residue(word):
    """r_W in [0, 8^m) running word (string over L,P) and z_m = R^m(r_W)."""
    z = 0; r = 0
    for m, c in enumerate(word):
        tgt = 7 if c == 'P' else 3
        b = (tgt - z) & 7
        t = z + 9**m * b
        r += b << (3 * m)
        z = (9 * t + (9 if c == 'P' else 5)) >> 3
    return r, z
def dlog9(t, K):
    """m mod 2^(K-3) with 9^m = t mod 2^K (t = 1 mod 8)."""
    assert t % 8 == 1
    m = 0
    for i in range(K - 3):
        if pow(9, m, 1 << (i + 4)) != t % (1 << (i + 4)): m += 1 << i
    assert pow(9, m, 1 << K) == t % (1 << K)
    return m
def sim_mod(x, K, nmax):
    """Simulate the relay of an integer known only mod 2^K. Returns (n, handoffs, exact?)."""
    n = h = 0; last = None; valid = K; x %= 1 << K
    while n < nmax:
        if valid < 3: return n, h, False
        r = x & 7
        if r not in (3, 7): return n, h, True
        c = r == 7
        if last is not None and c != last: h += 1
        last = c; x = ((9 * x + (9 if c else 5)) >> 3); valid -= 3; n += 1
    return n, h, True

# ---------------------------------------------------------------------------------------------------
def mode_P0():
    say('# Build 300 P0: premise checks'); say()
    say('## P0.0 the map and the two ghosts')
    assert R(-5) == -5 and R(-9) == -9 and (-5) & 7 == 3 and (-9) & 7 == 7
    say('  L: y = 3 mod 8 -> (9y+5)/8, fixed point -5 (y+5 -> 9/8 (y+5)).  L\': y = 7 mod 8 -> (9y+9)/8, fixed point -9.')
    say(f'  NAF weights: S_NAF(-5) = {naf_weight(-5)}, S_NAF(-9) = {naf_weight(-9)} (brief: 2, 2).  S_NAF(8^m-5) = 3 and S_NAF(8^m-9) = 3 for m = 2..60: '
        f'{all(naf_weight(8**m - 5) == 3 and naf_weight(8**m - 9) == 3 for m in range(2, 61))}')
    say()
    say('## P0.1 co-weight c2 <= 1 classification, asserted for every B in [4, 400] and every zero position 0 <= z < B-1')
    cnt = 0; z3 = {}
    for B in range(4, 401):
        y = (1 << B) - 1
        n, h, _, e = relay(y); assert n == 1 and e == 9 << (B - 3); cnt += 1
        m, rB = divmod(B, 3)
        for z in range(0, B - 1):
            y = (1 << B) - 1 - (1 << z); n, h, _, e = relay(y); cnt += 1
            if z in (0, 1): assert n == 0
            elif z >= 4: assert n == 1 and e == 9 * (1 << (z - 3)) * ((1 << (B - z)) - 1), (B, z)
            elif z == 2:
                assert n == (m + 1 if rB == 2 else m), (B, n)
                if rB == 2: assert relay(4 * 9**m - 5)[0] == 1
            else:
                if rB != 2: assert n == m, (B, n)
                else: assert n == m + relay(4 * 9**m - 9)[0]; z3[B] = n - m
    say(f'  {cnt} integers checked: ALL classifications hold.')
    say('    c2 = 0 (2^B - 1): exactly 1 long step (L\'), lands on even 9*2^(B-3).                         PROVED (y+9 = 2^B)')
    say('    c2 = 1, z = 0, 1: 0 long steps.                                                                  PROVED (even / 5 mod 8)')
    say('    c2 = 1, z >= 4: exactly 1 step (L\'), lands on even 9*2^(z-3)*(2^(B-z) - 1).                      PROVED (y+9 = 2^z (2^(B-z)-1))')
    say('    c2 = 1, z = 2 (2^B - 5): floor(B/3) steps, +1 when B = 2 mod 3 (one L\' at 4*9^m - 5, fuel v2(4(9^m+1)) = 3). PROVED')
    say('    c2 = 1, z = 3 (2^B - 9): floor(B/3) steps when B = 0, 1 mod 3; when B = 3m+2: m steps of L\', then the relay of x = 4*9^m - 9.')
    say()
    say('## P0.2 the seam integer x = 4*9^m - 9 (B = 3m+2)')
    ok = all((4 * 9**m - 9) % 32 == 27 for m in range(1, 3000))
    ok64 = all((4 * 9**m - 9) % 64 == (27 if m % 2 else 59) for m in range(1, 3000))
    say(f'  x = 27 mod 32 for every m (checked m < 3000, and PROVED: 9^m = 1 mod 8 => 4*9^m = 4 mod 32): {ok}')
    say(f'  x mod 64 = 27 (m odd) / 59 (m even): {ok64}.   x mod 8 = 3 => the first post-seam step is L (handoff to ghost -5).')
    say('  x = 27 mod 32 => (9x+5)/8 = 31 + 36k (x = 27 + 32k) = 3 mod 4 => the SECOND post-seam step is also long, always.  So overrun >= 2.')
    okf = all(v2(4 * 9**m - 4) == 5 + v2(m) for m in range(1, 5000))
    say(f'  fuel v2(x + 5) = v2(4(9^m - 1)) = 5 + v2(m) for m < 5000 (brief; PROVED by the halving-of-exponent rule for 9^m - 1): {okf}')
    okodd = True
    for k in range(0, 800):
        m = 2 * k + 1; y = (9**(m + 1) - 19) // 2
        x = 4 * 9**m - 9; x = R(x)
        okodd &= (x == y) and (y % 8 == 7) and v2(y + 9) == 3 + v2(k + 1)
    say(f'  brief\'s m-odd trace: one L to (9^(m+1) - 19)/2 = 7 mod 8, then v2(. + 9) = 3 + v2(k+1) (m = 2k+1, k < 800): {okodd}')
    say()
    say('## P0.3 the brief\'s termination mechanism ("each handoff consumes bits of v2(m), so O(log m) handoffs")')
    say('  Each handoff does NOT shrink m.  The post-seam relay of x = 4*9^m - 9 for n steps depends only on x mod 2^(3n+2),')
    say('  i.e. on m mod 2^(3n-3); each further step reads ~3 fresh 2-adic digits of m.  The map m -> 4*9^m - 9 sends the 2-adic')
    say('  integers ONTO the class 27 + 32Z_2 (9 generates 1 + 8Z_2), so for every word W that a point of 27 + 32Z_2 can run,')
    say('  some 2-adic m* makes x run W forever.  Steering by m: termination for integer m cannot come from 2-adic bookkeeping alone.')
    ms = sorted(z3)
    say(f'  exact overrun ell(4*9^m - 9) for B = 3m+2 <= 400: ' + ' '.join(f'{z3[B]}' for B in ms))
    say()
    say('## P0.4 c_min(m) = 3m - max S2(r_W) and the NAF floor')
    for m in range(2, 10):
        best = min(3 * m - S2(word_residue(''.join('P' if (w >> i) & 1 else 'L' for i in range(m)))[0]) for w in range(1 << m))
        assert best == 1
    say('  c_min(m) = 1 for m = 2..9 exhaustively (c_min(1) = 0: r = 7 runs 1 step), and for every m: 8^m - 5 (L^m) and 8^m - 9 (P^m) have exactly one 0-bit in 3m bits;')
    say('  c_min = 0 would need r_W = 8^m - 1, which runs only 1 step.  PROVED: c_min(m) = 1 for all m >= 2.  The co-weight meter is flat.')

# ---------------------------------------------------------------------------------------------------
def mode_E1():
    say('# Build 300 E1: dense integers are truncated negative integers'); say()
    say('## E1.1a the relay of a negative integer, and the ghost basin')
    say('  On a long step y_{t+1} - y_t = (y_t + c)/8 with c in {5, 9}.  For y < -9 this is < 0: a negative relay strictly DEcreases;')
    say('  for y > 0 it strictly increases.  So the only relay cycles are the fixed points -5, -9 (PROVED, no other periodic relay).')
    say('  Relay preimages: y\' = -5 needs 9y + 5 = -40 (y = -5) or 9y + 9 = -40 (no); y\' = -9 needs 9y+5 = -72 (no) or 9y+9 = -72 (y = -9).')
    say('  => G := {C > 0 : -C relays forever INTO a ghost} = {5, 9} exactly.  PROVED.')
    t0 = 0; mx = (0, 0); hist = collections.Counter(); NC = 2 * 10**6
    for C in range(1, NC + 1, 2):
        if C in (5, 9): continue
        n = relay(-C, cap=10**4)[0]
        assert n < 10**4; hist[n] += 1
        if n > mx[0]: mx = (n, C)
    say(f'  every odd C <= {NC} other than 5, 9: the negative integer -C has a FINITE relay (COMPUTER-ASSISTED). longest: {mx[0]} steps at C = {mx[1]}.')
    say('  relay length distribution of -C: ' + ', '.join(f'{k}:{hist[k]}' for k in sorted(hist)))
    say()
    say('## E1.1b the shadow lemma: 2^B - C runs exactly the relay of -C once B >= 3 ell(-C) + 2')
    say('  y0 = 2^B - C = -C mod 2^B, and n long steps plus the stopping test read only y0 mod 2^(3n+2).  PROVED.')
    bad = 0; tot = 0
    for C in range(1, 1 << 13, 2):
        if C in (5, 9): continue
        l = relay(-C)[0]
        for B in range(max(3 * l + 2, C.bit_length() + 1), 3 * l + 40):
            tot += 1; bad += relay((1 << B) - C)[0] != l
    say(f'  asserted for every odd C < 2^13 (C != 5, 9) and B from 3 ell + 2 (and > bitlength C) to 3 ell + 39: {tot} cases, {bad} mismatches.')
    say('  => for any FIXED C other than 5 and 9 the relay of 2^B - C is CONSTANT in B (eventually).  Only the two ghosts make dense integers binge.')
    say()
    say('## E1.1c the one open slice: 2^(3m+2) - 9 and its post-seam overrun ell(x), x = 4*9^m - 9')
    # exact bigints for B <= 50,000 and cross-check with the C scan histogram
    hist = collections.Counter(); first = {}
    for m in range(1, 16667):
        n = relay(4 * 9**m - 9)[0]; hist[n] += 1
        first.setdefault(n, m)
    say(f'  exact big-integer overrun for every m <= 16666 (B <= 50,000): histogram ' + ', '.join(f'{k}:{hist[k]}' for k in sorted(hist)))
    say('  first m reaching each overrun: ' + ', '.join(f'{k}@{first[k]}' for k in sorted(first)))
    ch = collections.Counter()
    for m in range(1, 16667):
        x = (4 * pow(9, m, 1 << 140) - 9) % (1 << 140); n, h, ex = sim_mod(x, 140, 40); assert ex; ch[n] += 1
    say(f'  mod-2^140 simulation on the same range agrees with exact big integers: {ch == hist}')
    for B in range(4, 2001):
        if B % 3 == 2:
            m = B // 3
            assert relay((1 << B) - 9)[0] == m + relay(4 * 9**m - 9)[0]
    say('  full B_{3,2} simulation of 2^B - 9 from the top, B = 4..2000, matches m + ell(x): True')
    say()
    say('  EXACT LAW (PROVED): m -> x = 4*9^m - 9 carries Haar measure on Z_2 onto Haar measure on 27 + 32Z_2 (9^m runs over 1+8Z_2')
    say('  bijectively, measure-preserving).  On 27 + 32Z_2 the first two steps are forced long (P0.2); each later step consumes 3 fresh')
    say('  bits, of which exactly 2 of 8 classes (3, 7 mod 8) are long.  So the density of m with overrun ell = n is exactly 3 * 4^-(n-1), n >= 2.')
    for n in range(2, 9):
        K = 3 * n + 3; Mm = 1 << (3 * n - 6) if n >= 2 else 1   # ell >= n reads x mod 2^(3n-1) <-> m mod 2^(3n-6)
        c = 0; p = 1
        for m in range(Mm):
            x = (4 * p - 9) % (1 << K); nn, h, ex = sim_mod(x, K, n)
            c += nn >= n
            p = p * 9 % (1 << K)
        say(f'    n = {n}: #(m mod 2^{3*n-6} with ell >= n) = {c} of {Mm}  -> density {c}/{Mm} = 4^-{n-2}: {c * 4**(n - 2) == Mm}')
    say('  (COMPUTER-ASSISTED exact count of residue classes; matches the C scan to m = 10^10: counts 3/4, 3/16, 3/64, ... to the digit.)')
    say()
    say('  Consequences:')
    say('   (i)  PROVED: sup over B of [relay(2^B - 9) - floor(B/3)] = infinity.  For each n some residue class of m forces ell >= n;')
    say('        so NO bound "relay <= B/3 + f(k)" exists, already at co-weight k = 1 (the brief hoped for one).')
    say('   (ii) COMPUTER-ASSISTED: for m <= 10^10 (every co-weight-1 integer of at most 3*10^10 + 2 bits) the overrun is at most 18.')
    say('   (iii) HEURISTIC: max overrun over m <= M ~ 2 + log_4 M  (= 18.6 at M = 10^10; measured 18).')
    say('   (iv) OPEN: whether some integer m makes 4*9^m - 9 relay forever.  That integer would be a counterexample itself.')
    say()
    say('## E1.1d co-weight 2 and 3, exhaustively')
    for k, Bmax in ((2, 110), (3, 56)):
        rec = {}; worst = (-99, None)
        import itertools
        for B in range(5, Bmax + 1):
            best = (-1, None)
            for zs in itertools.combinations(range(B - 1), k):
                y = (1 << B) - 1 - sum(1 << z for z in zs)
                n = relay(y)[0]
                if n > best[0]: best = (n, zs)
            rec[B] = best
            ov = best[0] - B // 3
            if ov > worst[0]: worst = (ov, B, best[1])
        say(f'  co-weight {k}, B = 5..{Bmax}: max over all zero patterns of [relay - floor(B/3)] = {worst[0]} (at B = {worst[1]}, zeros {worst[2]})')
        say('    per B (max relay, zeros): ' + '; '.join(f'{B}:{rec[B][0]}{list(rec[B][1])}' for B in range(Bmax - 8, Bmax + 1)))
    say('  Every long binge above starts by riding ghost -5 or -9 in the bottom block (lowest zeros at 2 or 3); the rest is one seam overrun.')
    say()
    say('## E1.2 the bit-run handoff floor rho_min(h) and the NAF floor')
    say('  rho_min(h) := min runs2(y0) over positive y0 whose relay has >= h handoffs (L <-> L\' switches).')
    say('  Lower bound (PROVED): y0 odd => runs2(y0) odd; runs2 = 1 => y0 = 2^B - 1 => one step, 0 handoffs.  So rho_min(h) >= 3 for h >= 1.')
    say('  Upper bound (PROVED by explicit witnesses): y0 = 2^(3m+2) - 9 has runs2 = 3 and S_NAF = 3 for every m, its word is')
    say('  P^m (seam: 1 handoff) followed by the relay of x = 4*9^m - 9, which we STEER: pick a word W starting with L whose class meets')
    say('  27 + 32Z_2, solve 9^m = (r_W + 9)/4 mod 2^(3n-2) for m (2-adic discrete log), take the least positive m.')
    rows = []
    for h in range(1, 26):
        cands = []
        for n in range(max(h - 1, 2), max(h - 1, 2) + 4):
            for p2 in ('LL', 'LP'):
                word = p2
                while len(word) < n: word += 'P' if word[-1] == 'L' else 'L'
                hw = sum(word[i] != word[i + 1] for i in range(n - 1))
                r, _ = word_residue(word)
                if hw >= h - 1 and r % 32 == 27: cands.append((word, r))
            if cands: break
        best = None
        for word, r in cands:
            K = 3 * n
            m = dlog9(((r + 9) // 4) % (1 << (K - 2)), K - 2) if (r + 9) % 4 == 0 else None
            m = m or (1 << (K - 5))
            if best is None or m < best[0]: best = (m, word)
        m, word = best
        x = (4 * pow(9, m, 1 << (3 * n + 6)) - 9) % (1 << (3 * n + 6))
        nn, hh, ex = sim_mod(x, 3 * n + 6, n)
        assert nn >= n and 1 + hh >= h, (h, nn, hh)
        rows.append((h, n, m, word))
        if m < 10**5:
            y0 = (1 << (3 * m + 2)) - 9; L, H, _, _ = relay(y0)
            assert runs2(y0) == 3 and naf_weight(y0) == 3 and H >= h and L >= m + n
    say('   h | overrun word length n | witness m (y0 = 2^(3m+2) - 9, runs2 = 3, S_NAF = 3) | bits of y0')
    for h, n, m, word in rows:
        say(f'  {h:2d} | {n:2d} | {m} | {3 * m + 2}' + ('   (full big-integer relay re-run: OK)' if m < 10**5 else ''))
    say('  => rho_min(h) = 3 and NAF_min(h) = 3 for EVERY h >= 1.  PROVED.  The run meter is flat.')
    say()
    say('  The finite-depth trap: the same minimum restricted to words of length <= M (exhaustive), as the brief proposed to compute:')
    best = {}; bestn = {}
    stack = [(0, 0, 0, None, 0)]  # m, z, r, last letter, handoffs
    MMAX = 18
    while stack:
        m, z, r, last, h = stack.pop()
        if m:
            rr = runs2(r); nn = naf_weight(r)
            if rr < best.get(h, (99,))[0]: best[h] = (rr, m)
            if nn < bestn.get(h, 99): bestn[h] = nn
        if m == MMAX: continue
        for c in 'LP':
            tgt = 7 if c == 'P' else 3
            b = (tgt - z) & 7; t = z + 9**m * b
            stack.append((m + 1, (9 * t + (9 if c == 'P' else 5)) >> 3, r + (b << (3 * m)), c, h + (last is not None and c != last)))
    say(f'   words of length <= {MMAX}:  h: min runs2(r_W) (shortest length attaining) / min S_NAF(r_W)')
    say('   ' + '  '.join(f'{h}:{best[h][0]}({best[h][1]})/{bestn[h]}' for h in sorted(best)))
    say('   This table RISES with h, and looks like the "lim rho = infinity" the brief hoped for.  It is an artefact of capping the length:')
    say('   the cheap witnesses have length about 2^(3h).  The true floor is 3 at every h.')
    say()
    say('## E1.3 the proposed equivalence "lim rho_min(h) = infinity <=> no positive infinite relay"')
    say('  (=>) PROVED: a positive integer with R runs that relays forever has infinitely many handoffs (a word that is eventually')
    say('       pure L or pure L\' forces y + 5 or y + 9 to be divisible by every power of 8, i.e. y = -5 or -9), and every prefix of')
    say('       its word is run by y itself, so rho_min(h) <= R for all h.')
    say('  (<=) FAILS as a route: the left side is FALSE (rho_min = 3 constantly), unconditionally.  The compactness step breaks because')
    say('       the run positions of the witnesses 2^(3m+2) - 9 escape to infinity; the 2-adic limit is the NEGATIVE integer -9, which')
    say('       relays forever with zero handoffs.  (Build 293\'s weight meter is immune: a 2-adic limit with <= K ones is a nonnegative')
    say('       integer, never a ghost.  Dense/run meters see the two ghosts, and that is all they see.)')

# ---------------------------------------------------------------------------------------------------
def mode_CTRL():
    say('# Build 300 CTRL'); say()
    say('## 3x+1 (odd step (3y+1)/2): its relay ghost is -1 (the only integer fixed point of the odd step).')
    T = lambda y: (3 * y + 1) // 2 if y & 1 else y // 2
    def oddrun(y):
        n = 0
        while y & 1 and n < 10**6:
            if y == -1: return math.inf
            y = T(y); n += 1
        return n
    say('  2^B - 1 (runs2 = 1) runs exactly B odd steps: ' + str(all(oddrun((1 << B) - 1) == B for B in range(1, 300))))
    say('  => on 3x+1 the run meter is flat already at runs2 = 1 and the binge is B, not B/3: the ghost basin is {1}, but the ghost')
    say('     is cheaper (one 1-bit pattern).  Negative cycles -5, -17 involve even steps, so they are NOT relay ghosts; as full-orbit ghosts')
    cycles = {}
    for start, name in ((-1, '-1'), (-5, '-5'), (-17, '-17')):
        y = start
        while True:
            cycles[y] = name; y = T(y)
            if y == start: break
    tally = collections.Counter()
    for C in range(1, 4000, 2):
        y = -C
        for _ in range(2000):
            if y in cycles: break
            y = T(y)
        tally[cycles.get(y, 'none')] += 1
    say(f'     full orbits of -C, odd C < 4000, end in cycle: {dict(tally)}')
    say('     2^B - C shadows the full orbit of -C for ~B steps: on 3x+1 the dense side is ruled by THREE negative cycles, not two fixed points.')
    say()
    say('## B_5 (y = 3 mod 4 -> (5y+1)/4, y = 1 mod 4 -> (5y+3)/4): ghosts -1 and -3 (both fixed), plus positive cycles.')
    def B5(y): return (5 * y + 1) // 4 if y % 4 == 3 else (5 * y + 3) // 4
    def run5(y, cap=10**5):
        n = 0
        while y & 1 and n < cap:
            if y in (-1, -3): return math.inf
            y = B5(y); n += 1
        return n
    say(f'  B5(-1) = {B5(-1)}, B5(-3) = {B5(-3)}.  2^B - 1 runs {[run5((1 << B) - 1) for B in range(4, 16)]} odd steps (B = 4..15):')
    say('  the same truncated-ghost binge (length ~ B/2), so the dense side of B_5 is also ruled by integer ghosts.  B_5 still has the')
    say('  positive 4-cycle {31, 39, 49, 62} (Build 295): no run meter could ever close B_5.')
    say()
    say('## 5x+1: positive drift, relays are not the issue (orbits escape on average). halving wire: no long steps, every relay is empty.')
    say('## B_3: at most one up-step before a forced cooldown, so every relay has length <= 1 and there is nothing to pinch.')
    say('## rational ghosts 76/5, 251/13 (3x+1 over Z_2): their 2-adic expansions are purely periodic with period 5 / 8 letters, so')
    for (a, b) in ((76, 5), (251, 13)):
        rs = []
        for K in (40, 80, 160):
            t = (a * pow(b, -1, 1 << K)) % (1 << K); rs.append(runs2(t))
        say(f'   runs2 of the K-bit truncation of {a}/{b} for K = 40, 80, 160: {rs}  (grows linearly: rational ghosts are EXPENSIVE for the run meter)')
    say('   Only INTEGER ghosts are cheap.  On B_{3,2} the integer ghosts are exactly -5 and -9 (E1.1a).')
    say()
    say('## base 4 / base 5 meters on the witnesses 2^(3m+2) - 9')
    def runsb(y, b):
        d = []
        while y: d.append(y % b); y //= b
        return sum(d[i] != d[i + 1] for i in range(len(d) - 1)) + 1
    for m in (10, 100, 1000):
        y = (1 << (3 * m + 2)) - 9
        say(f'   m = {m}: base-2 runs {runs2(y)}, base-4 digit runs {runsb(y, 4)}, base-5 digit runs {runsb(y, 5)}')
    say('   base 4 is base 2 in pairs and stays flat; base 5 grows, but base-5 digits are blind to the 2-adic relay, so a base-5 meter')
    say('   cannot see words at all.  The phenomenon is a base-2 (relay-native) one.')
    say()
    say('## negative cycles of 3x+1 -1, -5, -17: lengths 1, 3, 11 (full map); B_{3,2} positive cycle 7 -> 9 -> 7 (relay length 1).')
    assert R(7) == 9 and R(9) == 7

if __name__ == '__main__':
    mode = sys.argv[1]
    _out = open(RAW + mode + '.txt', 'w')
    {'P0': mode_P0, 'E1': mode_E1, 'CTRL': mode_CTRL}[mode]()
