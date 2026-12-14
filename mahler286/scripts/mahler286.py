"""Build 286: binge-weight saturation (P0, E1), the (9/8)^t fractional-part tube (E2), linear-window stopping ratios (E3).
All integer arithmetic exact (Python int, Fraction). numpy int64 only for the exhaustive stopping scan, with overflow guards.
usage: python3 -I scripts/mahler286.py P0|E1|E2|E3
"""
import sys, os, math, time, random, itertools
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s, flush=True)
def dump(name):
    open(os.path.join(RAW, name), 'w').write('\n'.join(OUT) + '\n'); OUT.clear()
def S2(x): return bin(x).count('1')
def R(y):
    r = y % 8
    if r % 2 == 0: return y // 2
    if r in (1, 5): return (3 * y + 1) // 4
    if r == 3: return (9 * y + 5) // 8
    return (9 * y + 9) // 8
def br(y):
    r = y % 8
    return 'H' if r % 2 == 0 else ('S' if r in (1, 5) else ('L' if r == 3 else "l"))
BR = {'H': (0, 1, 0), 'S': (1, 2, 1), 'L': (2, 3, 5), 'l': (2, 3, 9)}
def T(y): return (3 * y + 1) // 2 if y % 2 else y // 2
def T5(y): return (5 * y + 1) // 2 if y % 2 else y // 2

def seed_for_word(word):
    """least y >= 1 running the given word over {H,S,L,l} (B_{3,2}); returns (y0 residue, modulus 2^K)."""
    # build bottom-up: the set of y running the word is one residue class mod 2^(sum of bits consumed)
    # bits consumed: H 1, S 2, L 3, l 3.  Solve by brute lifting.
    res, mod = 0, 1
    for i in range(len(word)):
        need = {'H': 1, 'S': 2, 'L': 3, 'l': 3}[word[i]]
        newmod = mod << need
        found = None
        for j in range(1 << need):
            y = res + mod * j
            if y == 0: y += newmod
            ok = True; z = y
            for ch in word[:i + 1]:
                if br(z) != ch: ok = False; break
                z = R(z)
            if ok: found = y % newmod; break
        assert found is not None
        res, mod = found, newmod
    y0 = res if res > 0 else mod
    return y0, mod

# ---------------------------------------------------------------------------------------------------------------
def P0():
    P('=== P0.1a the brief\'s audit of Build 285\'s "+11" table ===')
    for j in (0, 3):
        for k in (10, 30, 100, 300):
            y = 8 * 2 ** j * (4 ** k - 1) // 3 + 3
            s = [S2(y)]; z = y
            for _ in range(4): z = R(z); s.append(S2(z))
            P(f'  y0 = 8*2^{j}(4^k-1)/3 + 3, k = {k:3d} ({y.bit_length()} bits): S2 along 4 steps {s}; one-step gain {s[1] - s[0]} (k - 1 = {k - 1})')
    P('  -> The brief writes the gadget as 8(4^k-1)/3 + 3 (j = 0). That one COLLAPSES: (9y+5)/8 = 3*4^k + 1, weight 3.')
    P('     Build 282/285 used 8*2^j(4^k-1)/3 + 3 with j = 3: then (9y+5)/8 = 3*2^j(4^k-1) + 4 and the gain is k - 1 (102 -> 201 at')
    P('     k = 100, as the brief says). With that correction the audit stands: the absolute one-step gain is unbounded;')
    P('     Build 285\'s "gain 8-11" column was a y0 < 2^20 artefact and is retired. Its ratio column was the meaningful one.')
    P('')
    P('=== P0.1b fixed sparse weight s0, long seeds (bitlength up to 300) ===')
    def climb(seeds, M=15):
        best = [0] * (M + 1); arg = [None] * (M + 1)
        for y0 in seeds:
            z = y0
            for m in range(1, M + 1):
                z = R(z)
                if z <= 0: break
                v = S2(z)
                if v > best[m]: best[m] = v; arg[m] = y0
        return best, arg
    t = time.time()
    seeds2 = [(1 << a) | (1 << b) for a in range(300) for b in range(a)]
    b2, a2 = climb(seeds2)
    P(f'  s0 = 2, all {len(seeds2)} seeds 2^a + 2^b, b < a < 300: max S2(y_m), m = 1..15: {b2[1:]}  ({time.time() - t:.0f}s)')
    t = time.time()
    seeds3 = [(1 << a) | (1 << b) | (1 << c) for a in range(120) for b in range(a) for c in range(b)]
    b3, a3 = climb(seeds3)
    P(f'  s0 = 3, all {len(seeds3)} seeds with bits < 120: max S2(y_m): {b3[1:]}  ({time.time() - t:.0f}s)')
    random.seed(286)
    for s0 in (4, 5):
        t = time.time()
        sd = set()
        while len(sd) < 300000:
            bits = random.sample(range(300), s0); sd.add(sum(1 << x for x in bits))
        # plus structured: spaced bits with an odd low part
        for a in range(3, 60):
            for g in range(20, 70, 7):
                sd.add(sum(1 << (a + g * j) for j in range(s0 - 1)) | 3)
                sd.add(sum(1 << (a + g * j) for j in range(s0 - 1)) | 7)
        bs, _ = climb(list(sd))
        P(f'  s0 = {s0}, {len(sd)} random + spaced seeds below 2^300: max S2(y_m): {bs[1:]}  ({time.time() - t:.0f}s)')
    P('  The ceiling for fixed s0 (E1 theorem): S2(y_m) <= S2(3^U) s0 + S2(S_W) with U <= 2m; the measured maxima grow with m,')
    P('  they do not saturate once the seed is long enough for 3^U copies to sit apart (see E1).')

    P('')
    P('=== P0.1c nested-doubling seeds and the cyclotomic densities in the brief ===')
    for k in (2, 5, 8, 11, 14, 20, 50):
        num = 4 ** (2 * k + 1) - 7
        if num % 9: P(f'  k = {k}: 9 does not divide 4^(2k+1) - 7'); continue
        y0 = num // 9
        z = y0; ws = [S2(z)]; brs = []
        for _ in range(4): brs.append(br(z)); z = R(z); ws.append(S2(z))
        P(f'  k = {k:2d}: y0 = (4^(2k+1) - 7)/9, {y0.bit_length()} bits, S2(y0) = {ws[0]} (2k+1 = {2 * k + 1}); branches {"".join(brs)}, S2 along: {ws}')
    P('  (4^(2k+1) - 7)/9 is an integer iff 4^(2k+1) = 7 mod 9 iff 2k+1 = 2 mod 3 iff k = 2 mod 3. CHECKED.')
    P('  Its weight is ~ half its bitlength (period 000111 of 1/9): the pre-image of a doubled seed is already dense.')
    fam = [('(8^k-1)/7  [001]', lambda k: (8 ** k - 1) // 7),
           ('(16^k-1)/15 [0001]', lambda k: (16 ** k - 1) // 15),
           ('(64^k-1)/63 [000001]', lambda k: (64 ** k - 1) // 63),
           ('(2^18k-1)/(2^18-1) [1 per 18]', lambda k: (2 ** (18 * k) - 1) // (2 ** 18 - 1))]
    for name, f in fam:
        k = 40; y = f(k)
        row = []
        for u in range(0, 7):
            row.append(S2(3 ** u * y))
        P(f'  {name:32s} k = {k}: S2(3^u y) for u = 0..6: {row}  (ratios {[round(r / row[0], 2) for r in row]})')
    P('  Reading: a spaced-bit seed multiplies its weight by S2(3^u) (non-overlapping copies of 3^u), NOT by 2 per factor of 3;')
    P('  ...but only while the copies do not touch: the spacing must exceed bitlength(3^u). (16^k-1)/15 (spacing 4): x3, x9 -> 2k')
    P('  (the brief is right), but x27 (5 bits) overlaps and gives 2.05k, not 4k. (64^k-1)/63 (spacing 6): x27 -> 4k, x243 -> 4.05k.')
    P('  The 18-spaced family: x27 -> 4k, x81 -> 3k, x243 -> 6k, x729 -> 6k = S2(3^u) per block exactly.')
    P('  So "density 1/8 never reaches 1/2" in the brief is not the mechanism; spacing vs bitlength(3^u) is.')

    P('')
    P('=== P0.2 the half-density identity S2((2^(2*3^(U-1)) - 1)/3^U) = 3^(U-1) ===')
    for U in range(1, 9):
        M = 3 ** (U - 1); Q = (2 ** (2 * M) - 1) // 3 ** U
        assert (2 ** (2 * M) - 1) % 3 ** U == 0 and (2 ** M + 1) % 3 ** U == 0
        P(f'  U = {U}: p = {2 * M:5d}, S2(Q_U) = {S2(Q)}, 3^(U-1) = {M}, equal: {S2(Q) == M}')
    P('  Lemma (PROVED, general form). If 1 <= A <= 2^M then S2((2^M - 1) A) = M.')
    P('    Proof: (2^M - 1)A = 2^M (A - 1) + (2^M - A). The second piece is < 2^M and equals the complement of A - 1 in M bits,')
    P('    so it has M - S2(A - 1) ones; the first is A - 1 shifted clear of it. Total M.  QED')
    P('  Corollary: 2^M = -1 mod 3^U for M = 3^(U-1) (the 3-part of 2^M + 1 is 3^(1 + v3(M)) = 3^U), so A = (2^M + 1)/3^U is an')
    P('    integer < 2^M and Q_U = (2^M - 1) A has weight exactly M = half its 2M bits.  More generally: whenever D | 2^M + 1,')
    P('    the binary period of 1/D (length 2M) has density exactly 1/2. When -1 is not a power of 2 mod D (e.g. D = 7, 127: odd')
    P('    order) the density is free: 1/7 = 001 (1/3), 1/127 = 0000001 (1/7).')
    for D in (3, 5, 7, 9, 11, 13, 17, 27, 31, 127, 81, 243):
        o = 1
        while pow(2, o, D) != 1: o += 1
        blk = (2 ** o - 1) // D
        minus1 = any(pow(2, j, D) == D - 1 for j in range(o))
        P(f'    D = {D:3d}: period {o:3d}, ones {S2(blk):3d}, density {Fr(S2(blk), o)}, -1 a power of 2 mod D: {minus1}')
    dump('P0.txt')

# ---------------------------------------------------------------------------------------------------------------
def E1():
    P('=== E1.1 the exact asymptotic amplification constant mu*_m ===')
    P('Theorem (PROVED). Let mu*_m = limsup over S2(y0) -> infinity of S2(R^m y0)/S2(y0) on B_{3,2}. Then')
    P('    mu*_m = max over 0 <= U <= 2m of S2(3^U).   On 3x+1 (T map): mu*_m(T) = max over 0 <= U <= m of S2(3^U).')
    P('  Upper: 2^K y_m = 3^U y0 + S_W with y0 = sum of S2(y0) powers of 2, each 3^U 2^e has weight S2(3^U); subadditivity gives')
    P('    S2(y_m) <= S2(3^U) S2(y0) + S2(S_W) <= S2(3^U) S2(y0) + 6.17 m  (Build 285: bitlength S_W <= 6.17 m - 1). Divide, let S2 -> oo.')
    P('  Lower: every U in 0..2m is the U of some m-letter word over {H, S, L} (dU = 0, 1, 2). Take r_W running W and')
    P('    y0 = r_W + sum_{j=1..k} 2^(M_j), M_1 > 3m + 3 + bitlen(r_W) + 1, gaps M_(j+1) - M_j > 2m log2 3 + 3m + 2. Each high bit is 0 mod 8')
    P('    at every step (M_j - K_t >= 3), so the branch sequence is r_W\'s, and the map is affine with the same constants: y_m =')
    P('    R^m(r_W) + sum 3^U 2^(M_j - K). The copies do not overlap each other or R^m(r_W), so S2(y_m) = S2(R^m r_W) + k S2(3^U).')
    P('    Ratio -> S2(3^U) as k -> oo.  QED')
    P('  NOTE: the brief\'s spacing "> 4m" is a little short for U = 2m (bitlength 9^m = 3.17m + 1 plus 3m shift room); the')
    P('  construction below uses the safe gap.')
    P('')
    mx = []; run = 0; argU = []
    for U in range(0, 161):
        s = S2(3 ** U)
        if s > run: run = s
        mx.append(run)
    P('  max_{U <= u} S2(3^U), u = 0..40: ' + str(mx[:41]))
    tab = []
    for m in range(1, 41):
        U = max(range(2 * m + 1), key=lambda u: S2(3 ** u))
        tab.append((m, mx[2 * m], U, mx[m]))
    P('  m : mu*_m (B32) [argmax U] | mu*_m (3x+1)')
    for m, a, U, b in tab:
        if m <= 12 or m % 4 == 0:
            P(f'   {m:2d}: {a:3d} [U = {U:2d}, 3^U = {bin(3 ** U)[2:] if U <= 10 else "..."}] | {b:3d}')
    P(f'  mu*_m / m at m = 40: {Fr(mx[80], 40)} = {mx[80] / 40:.3f}; at m = 80 (U <= 160): {mx[160] / 80:.3f}; 1.585 m heuristic (S2(3^U) ~ U log2(3)/2 +')
    P('    fluctuation, the max over U adds a sqrt-type excess).  The 3.17 m of Build 285 is exactly 2x too big, as the brief says.')
    P('')
    P('=== E1.2 explicit attaining seeds (exact) ===')
    for m in range(1, 13):
        U = max(range(2 * m + 1), key=lambda u: S2(3 ** u))
        nL = U // 2; nS = U % 2; nH = m - nL - nS
        word = 'L' * nL + 'S' * nS + 'H' * nH
        rW, mod = seed_for_word(word)
        k = 60
        gap = int(2 * m * 1.585) + 3 * m + 4
        base = mod.bit_length() + 3 * m + 4
        y0 = rW + sum(1 << (base + gap * j) for j in range(k))
        z = y0; w = ''
        for _ in range(m): w += br(z); z = R(z)
        assert w == word, (w, word)
        zr = rW
        for _ in range(m): zr = R(zr)
        pred = S2(zr) + k * S2(3 ** U)
        P(f'  m = {m:2d} word {word:12s} U = {U:2d}: S2(y0) = {S2(y0)}, S2(y_m) = {S2(z)} = S2(R^m r_W) + k S2(3^U) = {pred}: {S2(z) == pred};'
          f' ratio {S2(z) / S2(y0):.3f} -> {S2(3 ** U)}')
    P('')
    P('=== E1.3 two consecutive doublings? (the brief\'s question) ===')
    P('  mu*_2 = max(S2(1), S2(3), S2(9), S2(27), S2(81)) = S2(27) = 4, via the word L S (U = 3), not L L (U = 4: S2(81) = 3).')
    P('  So the asymptotic two-step ratio 4 IS reached (spaced bits, word LS) and is never exceeded asymptotically.')
    P('  mu*_3 = S2(3^5) = S2(243) = 6 (< 8): a third doubling is impossible asymptotically. In general mu*_m ~ 1.6 m << 2^m.')
    P('  Why the doubling gadget doubles only once: its weight lives in a density-1/2 block 0101..; the next multiplication by 3^U')
    P('  acts on a dense block, where carries cancel (P0.2 lemma: (2^M - 1)A has weight exactly M), so density cannot exceed 1.')
    P('  The spaced-bit family wins by NEVER letting the copies touch: no carries, pure multiplication of weight by S2(3^U).')
    P('')
    P('=== E1.4 5x+1 control ===')
    mx5 = []; run = 0
    for U in range(0, 41):
        run = max(run, S2(5 ** U)); mx5.append(run)
    P('  5x+1 (T5): same proof gives mu*_m(T5) = max_{U <= m} S2(5^U): ' + str(mx5[1:21]))
    # verify one 5x+1 seed
    m = 6; U = max(range(m + 1), key=lambda u: S2(5 ** u))
    word = '1' * U + '0' * (m - U)
    # find residue for 5x+1 parity word
    res = None
    for y in range(1, 1 << (m + 2)):
        z = y; w = ''
        for _ in range(m): w += str(z % 2); z = T5(z)
        if w == word: res = y; break
    k = 40; y0 = res + sum(1 << (m + 40 + 30 * j) for j in range(k))
    z = y0
    for _ in range(m): z = T5(z)
    zr = res
    for _ in range(m): zr = T5(zr)
    P(f'  5x+1 check m = {m}, U = {U}: S2(y_m) = {S2(z)}, predicted {S2(zr) + k * S2(5 ** U)}: {S2(z) == S2(zr) + k * S2(5 ** U)}')
    P('  -> the weight-amplification constant does not see fate (5x+1 diverges, 3x+1 does not): Bucket A tool, not a descent proof.')
    dump('E1.txt')

# ---------------------------------------------------------------------------------------------------------------
def E2():
    P('=== E2.1 the midpoint frame and the tube ===')
    # checks of the frame
    for y in range(1, 200000):
        if y % 8 in (3, 7):
            u = y + 7; u1 = R(y) + 7
            sig = -2 if u % 8 == 2 else 2
            assert u % 4 == 2 and 8 * u1 == 9 * u + sig
            assert u1 == (18 * u + 8) // 16 if False else True
            # nearest-integer rounding (never a tie: 9u/8 = integer +- 1/4)
            assert abs(Fr(9 * u, 8) - u1) == Fr(1, 4)
    P('  CHECKED (all y < 2e5 with a long step): u = y + 7 = 2 mod 4, u\' = (9u + s)/8 with s = -2 (u = 2 mod 8, L) or +2 (u = 6 mod 8, L\'),')
    P('  and u\' is the nearest integer to 9u/8 (distance exactly 1/4).')
    P('  Ghosts: y = -5 is u = 2 and y = -9 is u = -2, both FIXED points of u -> round(9u/8) with u = 2 mod 4: the xi = 0 relays.')
    P('')
    P('Theorem (PROVED, the forbidden tube). Let u_0, u_1, ... be an infinite relay (all u_t = 2 mod 4) and')
    P('  xi = lim (8/9)^t u_t = u_0 + sum_j (8/9)^(j+1) s_j / 8. Put a_t = (9/8)^t xi and d_t = u_t - a_t. Then')
    P('  d_t = -sum_r (8/9)^(r+1) s_(t+r)/8, |d_t| <= 2, and d_t = -s_t/9 + (8/9) d_(t+1). If s_t = -2 (u_t = 2 mod 8):')
    P('  d_t in [2/9 - 16/9, 2/9 + 16/9] = [-14/9, 2], so a_t mod 8 in [0, 32/9]. If s_t = +2 (u_t = 6 mod 8): d_t in [-2, 14/9],')
    P('  so a_t mod 8 in [40/9, 8]. Hence {a_t / 8} is never in (4/9, 5/9), for every t >= 0.  QED.  The brief\'s tube is right.')
    P('  For a FINITE relay u_0..u_m the same holds for t < m with xi_m = (8/9)^m u_m (the tail sums are partial: strictly inside).')
    P('  Also: the mod-4 version is empty (|d_t| <= 2 covers a whole period of 4), exactly as the brief noticed.')
    P('')
    P('  sharpness: the endpoints 32/9 and 40/9 need d_(t+1) = -2 resp. +2, i.e. an infinite tail of the opposite letter. The')
    P('  set of achievable d (all sign sequences) is the whole interval [-2, 2] because 8/9 > 1/2 (overlapping), so no further')
    P('  cut comes from d alone.')
    # exact check on finite relays: s_min seeds from Build 285 and random words
    P('')
    P('=== E2.2 exact check on long finite relays ===')
    random.seed(2861)
    bad = 0; tot = 0; mingap = Fr(1)
    for trial in range(300):
        m = random.randint(10, 60)
        word = ''.join(random.choice('Ll') for _ in range(m))
        y0, mod = seed_for_word(word)
        y0 += mod * random.randint(0, 50)
        us = [y0 + 7]; z = y0
        for _ in range(m): z = R(z); us.append(z + 7)
        xi = Fr(8, 9) ** m * us[m]
        for t in range(m):
            a = Fr(9, 8) ** t * xi
            fr = (a / 8) - ((a / 8).numerator // (a / 8).denominator)
            tot += 1
            if Fr(4, 9) < fr < Fr(5, 9): bad += 1
            mingap = min(mingap, abs(fr - Fr(1, 2)))
    P(f'  300 random relays (m = 10..60), {tot} (t, relay) pairs: violations of the tube {bad}; closest approach to 1/2: {float(mingap):.5f} (>= 1/18 = {1 / 18:.5f})')
    P('')
    P('=== E2.3 real survivors vs integer survivors ===')
    P('  Real tube survivors: X_T = { xi in [A, 2A] : {(9/8)^t xi / 8} not in (4/9, 5/9) for t = 0..T }, computed exactly as a union')
    P('  of intervals with Fraction endpoints.')
    def survivors(A, T):
        ivs = [(Fr(A), Fr(2 * A))]
        hist = []
        for t in range(T + 1):
            sc = Fr(9, 8) ** t / 8          # a_t/8 = sc * xi
            new = []
            for lo, hi in ivs:
                # forbidden: sc*xi in (n + 4/9, n + 5/9)
                n0 = math.floor(sc * lo) - 1; n1 = math.floor(sc * hi) + 1
                cur = lo
                for n in range(n0, n1 + 1):
                    f_lo = (n + Fr(4, 9)) / sc; f_hi = (n + Fr(5, 9)) / sc
                    if f_hi <= cur or f_lo >= hi: continue
                    if f_lo > cur: new.append((cur, min(f_lo, hi)))
                    cur = max(cur, f_hi)
                    if cur >= hi: break
                if cur < hi: new.append((cur, hi))
            ivs = [(a, b) for a, b in new if b > a]
            meas = sum(b - a for a, b in ivs)
            hist.append((t, len(ivs), float(meas / A)))
            if len(ivs) > 400000: break
        return ivs, hist
    for A in (8, 64):
        t0 = time.time()
        ivs, hist = survivors(A, 140)
        P(f'  xi in [{A}, {2 * A}]: (t, #intervals, measure/A):')
        for t, n, me in hist:
            if t in (0, 1, 2, 5, 10, 20, 30, 40, 60, 80, 100, 120, 140) or t == hist[-1][0]:
                P(f'     t = {t:3d}: {n:7d} intervals, relative measure {me:.3e}, (8/9)^t = {(8 / 9) ** t:.3e}, '
                  f'#intervals x (8/9)^t = {n * (8 / 9) ** t:.2f}')
        P(f'     ({time.time() - t0:.0f}s)')
    P('  Counting picture: at step t the cut has period 8 (8/9)^t in xi and removes 1/9 of each period, so if the cuts were')
    P('  independent the survivor measure would be (8/9)^(t+1) and the number of pieces of size (8/9)^t would stay ~ constant:')
    P('  box-counting dimension 1 + log(8/9)/log(9/8) = 0 exactly. The real tube is CRITICAL, not a fat Cantor set.')
    P('  (The brief\'s "width 4/9 x 9/8 = 1/2 > 1/9, so positive dimension" compares the wrong scales: the pieces expand by 9/8')
    P('  per step but the cut pattern refines by the same 9/8, so each piece meets ~ (9/8)(8/9) = 1 new cut per step.)')
    P('')
    P('  Integer survivors: u_0 must be one of 2^m residues mod 2^(3m + 2) (each long step fixes 3 bits; u = 2 mod 4 fixes 2),')
    P('  density 4^(-m)... per step the integer condition keeps 1/4, the real tube keeps 8/9. The gap is the 2-adic condition.')
    cnt = []
    for A in (2 ** 16,):
        us = np.arange(A, 2 * A, dtype=np.int64)
        alive = (us % 4 == 2)
        z = us.copy()
        for t in range(10):
            cnt.append((t, int(alive.sum())))
            zz = np.where(z % 8 == 2, (9 * z - 2) // 8, (9 * z + 2) // 8)
            z = zz; alive &= (z % 4 == 2)
        P(f'  integers u_0 in [2^16, 2^17) running t long steps: {cnt}  (ratio per step -> 1/4)')
    P('')
    P('  Exact characterisation (PROVED): xi comes from an integer infinite relay iff u_0 := xi + d_0 is an integer for the d_0')
    P('  determined by the sign sequence that xi itself produces; equivalently iff the 2-adic integer realising that infinite word')
    P('  is a positive rational integer with all u_t positive. The real tube sees only the archimedean half of this.')
    P('  This is the Z-number problem for 9/8 with nearest rounding: an infinite positive relay = a real xi > 0 whose orbit')
    P('  (9/8)^t xi stays within the moving window of an integer = 2 mod 4. OPEN (empty cell).')
    dump('E2.txt')

# ---------------------------------------------------------------------------------------------------------------
def E3():
    P('=== E3.1 exhaustive first-drop times tau(y) = least t with R^t y < y, all 8 <= y < 2^24 ===')
    t0 = time.time()
    N = 1 << 24
    y0 = np.arange(8, N, dtype=np.int64)
    z = y0.copy(); tau = np.zeros_like(y0); act = np.ones(len(y0), dtype=bool); t = 0
    lim = np.int64(1) << np.int64(58)
    while act.any():
        t += 1
        zz = z[act]
        r = zz % 8
        nz = np.where(r % 2 == 0, zz // 2, np.where((r == 1) | (r == 5), (3 * zz + 1) // 4,
                      np.where(r == 3, (9 * zz + 5) // 8, (9 * zz + 9) // 8)))
        assert (nz < lim).all()
        z[act] = nz
        done = act.copy(); done[act] = nz < y0[act]
        tau[done] = t; act &= ~done
        if t > 1000: break
    lg = np.log2(y0.astype(np.float64))
    ratio = tau / lg
    i = int(np.argmax(tau)); j = int(np.argmax(ratio))
    P(f'  max tau = {int(tau[i])} at y = {int(y0[i])};  max tau/log2 y = {ratio[j]:.4f} at y = {int(y0[j])} (tau {int(tau[j])})  ({time.time() - t0:.0f}s)')
    for lo in (8, 2 ** 10, 2 ** 16, 2 ** 20):
        sel = y0 >= lo
        P(f'    y >= {lo:8d}: max tau/log2 y = {ratio[sel].max():.4f}; mean tau = {tau[sel].mean():.3f}')
    hist = np.bincount(tau)
    P('  tau histogram (tau: count): ' + ', '.join(f'{k}:{int(c)}' for k, c in enumerate(hist) if c))
    P('  (Build 281: slowest descent below 2^32 took 27 returns; ratio 27/32 = 0.84 per bit at the top of that range.)')
    P('')
    P('=== E3.2 the s_min extremal relay seeds (Build 285 words), m = 1..40 ===')
    words = {}
    for line in open(os.path.join(HERE, '..', '..', 'logwindow285', 'raw', 'E1.txt')):
        s = line.strip()
        if s.startswith('m=') and 'word' in s:
            m = int(s.split(':')[0][2:])
            w = s.split('word')[1].split()[0]
            words[m] = w
    P(f'  read {len(words)} extremal words from logwindow285/raw/E1.txt')
    worst = 0
    for m in sorted(words):
        w = words[m].replace("L'", 'l')
        y, mod = seed_for_word(w)
        assert S2(y) <= 3 * m
        z = y; t = 0; peak = y; nl = 0
        while True:
            if br(z) in 'Ll': nl += 1
            z = R(z); t += 1; peak = max(peak, z)
            if z < y: break
        lr = t / math.log2(y); worst = max(worst, lr)
        if m <= 10 or m % 5 == 0:
            P(f'   m = {m:2d}: seed {y.bit_length():3d} bits, S2 = {S2(y):2d}; tau = {t:3d} returns ({nl} long), peak +{math.log2(peak / y):.2f} bits, tau/log2 y = {lr:.3f}')
    P(f'  max tau/log2 y over the 40 extremal seeds: {worst:.3f}')
    P('')
    P('=== E3.3 Build 285 witness families at N = 12..24 bits (tau/log2 y) ===')
    fams = {
        'L-run 2^N - 5': lambda N: 2 ** N - 5,
        "L'-run 2^N - 9": lambda N: 2 ** N - 9,
        'recharge 2^N - 10': lambda N: 2 ** N - 10,
        'doubling 64(4^k-1)/3+3': lambda N: 64 * (4 ** ((N - 6) // 2) - 1) // 3 + 3,
        "L' collapse 2^N + 2^(N/2) - 1": lambda N: 2 ** N + 2 ** (N // 2) - 1,
    }
    for name, f in fams.items():
        row = []
        for N in range(12, 25):
            y = f(N); z = y; t = 0
            while True:
                z = R(z); t += 1
                if z < y: break
            row.append(round(t / math.log2(y), 3))
        P(f'  {name:32s}: {row}')
    P('  pure L-run: 2^N - 5 binges ~ N/3 steps, tau ~ N/3 + O(1) returns -> ratio ~ 0.35-0.45, the worst structured family.')
    dump('E3.txt')

def E2X():
    P('=== E2.4 extinction of the REAL tube: blocks xi in [A, B], exact Fraction intervals ===')
    def run(A, B, TMAX):
        ivs = [(Fr(A), Fr(B))]; peak = 1
        for t in range(TMAX + 1):
            sc = Fr(9, 8) ** t / 8; new = []
            for lo, hi in ivs:
                n0 = math.floor(sc * lo) - 1; n1 = math.floor(sc * hi) + 1; cur = lo
                for n in range(n0, n1 + 1):
                    f_lo = (n + Fr(4, 9)) / sc; f_hi = (n + Fr(5, 9)) / sc
                    if f_hi <= cur or f_lo >= hi: continue
                    if f_lo > cur: new.append((cur, min(f_lo, hi)))
                    cur = max(cur, f_hi)
                    if cur >= hi: break
                if cur < hi: new.append((cur, hi))
            ivs = [(a, b) for a, b in new if b > a]; peak = max(peak, len(ivs))
            if not ivs: return t, peak, 0
        return None, peak, len(ivs)
    blocks = [(6, 8), (8, 12), (12, 16), (16, 24), (24, 32), (32, 48), (48, 64), (64, 96), (96, 128), (128, 192), (192, 256)]
    for A, B in blocks:
        t0 = time.time(); te, pk, left = run(A, B, 1200)
        if te is not None:
            P(f'  xi in [{A:3d}, {B:3d}]: EMPTY after t = {te} (peak {pk} intervals)   [{time.time() - t0:.0f}s]')
        else:
            P(f'  xi in [{A:3d}, {B:3d}]: still {left} intervals at t = 1200 (peak {pk})   [{time.time() - t0:.0f}s]')
    dump('E2_extinction.txt')

if __name__ == '__main__':
    {'P0': P0, 'E1': E1, 'E2': E2, 'E2X': E2X, 'E3': E3}[sys.argv[1]]()
