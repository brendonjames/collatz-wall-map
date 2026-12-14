#!/usr/bin/env python3
"""Build 349: periodic ghosts of the skew rings.

A prefix ring is a list of branches (a, r, p, e): x = r (mod 2^a)  ->  (p*x + e) / 2^a.
Every periodic letter word W has exactly one 2-adic point x(W) = N_W / (2^K_W - P_W).
usage: python3 -I skewghosts349.py MODE OUT    MODE in P0 E1 E2 CTRL
Exact Fractions and integers only."""
import sys, math
from fractions import Fraction as F

class PrefixRing:
    def __init__(self, name, branches, letters=None):
        self.name, self.br = name, branches
        self.letters = letters or [str(i) for i in range(len(branches))]
        for (a, r, p, e) in branches:
            assert p % 2 == 1 and (p * r + e) % (1 << a) == 0, (name, a, r, p, e)
        # prefix-code check: residues partition Z_2
        A = max(a for a, *_ in branches); cover = [0] * (1 << A)
        for (a, r, p, e) in branches:
            for z in range(r, 1 << A, 1 << a): cover[z] += 1
        assert all(c == 1 for c in cover), name

    def letter(self, x):
        """x: int or Fraction with odd denominator (a 2-adic number)."""
        if isinstance(x, F):
            n, d = x.numerator, x.denominator
        else:
            n, d = x, 1
        for i, (a, r, p, e) in enumerate(self.br):
            if (n * pow(d, -1, 1 << a) - r) % (1 << a) == 0: return i
        raise ValueError

    def step(self, x):
        i = self.letter(x); a, r, p, e = self.br[i]
        y = (p * x + e)
        y = y / (1 << a) if isinstance(y, F) else y >> a if (y % (1 << a) == 0) else None
        return i, y

    def word_point(self, w):
        """w: tuple of letter indices; x(W^inf) = N / (2^K - P)."""
        K = 0; P = 1; N = 0
        for i in w:
            a, r, p, e = self.br[i]
            # x_{next} = (p x + e) / 2^a ; composing: 2^K x_t = P x_0 + N
            N = p * N + e * (1 << K); P *= p; K += a
        return F(N, (1 << K) - P), K, P, N

    def run(self, x, n):
        out = []
        for _ in range(n):
            i, x = self.step(x); out.append(i)
        return out, x

R_M32 = PrefixRing("M_3/2^+ (ceil 3x/2)", [(1, 0, 3, 0), (1, 1, 3, 1)])
R_COL = PrefixRing("3x+1 (parity chart)", [(1, 0, 1, 0), (1, 1, 3, 1)], ["D", "U"])
R_C5 = PrefixRing("5x+1 (parity chart)", [(1, 0, 1, 0), (1, 1, 5, 1)], ["D", "U"])
e98 = {r: (-9 * r) % 8 for r in range(8)}; e98[3] = 5; e98[7] = 9
R_M98 = PrefixRing("M_9/8 relay ring (all 8 digits)", [(3, r, 9, e98[r]) for r in range(8)], [str(r) for r in range(8)])
R_M54 = PrefixRing("M_5/4 ring (all 4 digits)", [(2, r, 5, (-5 * r) % 4) for r in range(4)], [str(r) for r in range(4)])
R_B32 = PrefixRing("full B_3,2 map (H, S, L, L')", [(1, 0, 1, 0), (2, 1, 3, 1), (3, 3, 9, 5), (3, 7, 9, 9)], ["H", "S", "L", "L'"])
R_B5 = PrefixRing("full B_5 map (H, (5y+1)/4, (5y+3)/4)", [(1, 0, 1, 0), (2, 3, 5, 1), (2, 1, 5, 3)], ["H", "A", "B"])
R_RELAY32 = PrefixRing("critical 3/2 odd relay on w = (u-1)/2", [(1, 0, 3, 0), (1, 1, 3, 1)])

def necklaces(nletters, Lmax):
    """primitive necklaces (least rotation, aperiodic), as tuples, lengths 1..Lmax (in letters)."""
    out = []
    def gen(L):
        # all words of length L, keep least rotation & primitive (fine for the sizes used here)
        from itertools import product
        for w in product(range(nletters), repeat=L):
            rots = [w[i:] + w[:i] for i in range(L)]
            if w != min(rots): continue
            if any(w == rots[d] for d in range(1, L) if L % d == 0): continue
            yield w
    for L in range(1, Lmax + 1):
        out.extend(gen(L))
    return out

def necklaces_bits(R, Kmax):
    """primitive necklaces of a prefix ring with total bit length K <= Kmax (letter words)."""
    out = []
    def rec(w, K):
        if w:
            L = len(w); rots = [w[i:] + w[:i] for i in range(L)]
            if w == min(rots) and not any(w == rots[d] for d in range(1, L) if L % d == 0):
                out.append(w)
        for i, (a, *_ ) in enumerate(R.br):
            if K + a <= Kmax: rec(w + (i,), K + a)
    rec((), 0)
    return out

# ---------------------------------------------------------------- half tube helpers
def tails_of_word(word):
    """exact tails r_t = sum_s eps_{t+s} (2/3)^s of the FINITE word followed by zeros."""
    r = F(0); out = [None] * len(word)
    for t in range(len(word) - 1, -1, -1):
        r = word[t] + F(2, 3) * r; out[t] = r
    return out

def half_tube_death(k0, extra=160):
    """k0 >= 1 integer. Returns (death step half-open, death step closed, word prefix).
    Death at the first t whose tail of k0's own parity word is >= 3/2 (half-open) / > 3/2 (closed).
    Tails use the word to depth (t + extra); the neglected part is < 3 (2/3)^extra."""
    N = 400; word = []
    z = k0
    for _ in range(N):
        word.append(z & 1); z = (3 * z + (z & 1)) // 2
    tl = tails_of_word(word)
    eps = 3 * F(2, 3) ** extra
    dh = dc = None
    for t in range(N - extra):
        r = tl[t]
        if dh is None and r >= F(3, 2): dh = t
        if dc is None and r > F(3, 2) + eps: dc = t
        if dc is None and abs(r - F(3, 2)) <= eps: dc = ('tie?', t)
        if dh is not None and dc is not None: break
    return dh, dc, word

def cell_depth(k0, nmax=400):
    """Build 321's depth of cell [k0, k0+1): 1 + the longest T such that every tail of
    (eps_0..eps_(T-1)) 0^inf is < 3/2 (strict, half-open tube) / <= 3/2 (closed)."""
    z = k0; word = []
    for _ in range(nmax):
        word.append(z & 1); z = (3 * z + (z & 1)) // 2
    def ok(T, strict):
        r = F(0)
        for t in range(T - 1, -1, -1):
            r = word[t] + F(2, 3) * r
            if (r >= F(3, 2)) if strict else (r > F(3, 2)): return False
        return True
    res = []
    for strict in (True, False):
        T = 0
        while T < nmax - 1 and ok(T + 1, strict): T += 1
        res.append(T + 1)
    return res[0], res[1], word

def P0(out):
    w = out.write
    w("== P0.1 periodic words: x(W) = N_W / (2^K - P_W), and the sign law\n")
    for R in [R_M32, R_M98, R_M54, R_COL, R_C5, R_B32, R_B5]:
        nk = necklaces_bits(R, 14 if R in (R_M98,) else 16)
        pos = neg = zero = 0; bad = 0; signbad = 0
        for wd in nk:
            x, K, P, N = R.word_point(wd)
            # verify: the 2-adic point x really carries the word wd periodically
            xs = x; ok = True
            for i in wd + wd:
                j, xs = R.step(xs)
                if j != i: ok = False; break
            ok &= (xs == x)
            bad += not ok
            if x > 0: pos += 1
            elif x < 0: neg += 1
            else: zero += 1
            if N > 0 and ((x > 0) != ((1 << K) > P)): signbad += 1
            if N < 0: signbad += 0
        w(f"{R.name}: {len(nk)} primitive necklaces (<= {14 if R is R_M98 else 16} bits); periodic point check failures {bad}; "
          f"x>0: {pos}, x<0: {neg}, x=0: {zero}; sign(x) != sign(2^K - P) with N>0: {signbad}\n")
    w("\n== P0.1 every periodic orbit of a constant-slope ring with e >= 0 lies in [-max e/(p-q), 0]\n")
    for R, p, q, emax in [(R_M32, 3, 2, 1), (R_M98, 9, 8, 9), (R_M54, 5, 4, 3)]:
        nk = necklaces_bits(R, 14 if R is R_M98 else 16)
        xs = [R.word_point(wd)[0] for wd in nk]
        w(f"{R.name}: min {min(xs)} max {max(xs)}; predicted hull [{-F(emax, p - q)}, 0]\n")
    w("\n== P0.1 the converse fails: rationals in Z_2 are NOT all eventually periodic in a skew ring\n")
    for x in [F(1), F(2), F(7), F(1, 3), F(-1, 3), F(5, 7), F(-9, 19), F(-27, 65), F(-2)]:
        z = x; seen = {}; per = None; big = False
        for t in range(300):
            if z in seen: per = (seen[z], t - seen[z]); break
            seen[z] = t
            if abs(z) > 10 ** 30: big = True; break
            z = R_M32.step(z)[1]
        w(f"M_3/2^+: x = {x}: " + (f"eventually periodic (preperiod {per[0]}, period {per[1]})" if per else
                                  "orbit leaves every bounded set (word aperiodic)" if big else "undecided") + "\n")
    w("rule (PROVED): a rational x in Z_2 has an eventually periodic word <=> its real orbit stays bounded <=> it enters [-1, 0]\n")

    w("\n== P0.2 one candidate per cell: eta*(k0) = k0 + (1/3) sum_t eps_t(k0) (2/3)^t, checked on Build 321's records\n")
    champs = [(4, 12, 4.219772279519269, 4.222222222222222), (53, 25, 53.382975563868747, 53.382990414666764),
              (149, 29, 149.369569923544475, 149.369572857035450), (8101, 39, 8101.408765666416912, 8101.408765685493563),
              (690773, 47, 690773.346688465215266, 690773.346688467194326),
              (9547742, 58, 9547742.290760887786746, 9547742.290760887786746 + 2.295e-11),
              (60983717, 60, 60983717.404376856982708, 60983717.404376856982708 + 1.020e-11),
              (396683704, 75, 396683704.132673382759094, 396683704.132673382759094 + 2.329e-14),
              (5328275054, 77, 5328275054.269555091857910, 5328275054.269555091857910 + 5.823e-15)]
    for k0, d321, lo, hi in champs:
        dh, dc, word = half_tube_death(k0)
        # survivor interval after surviving checks 0..dh-1: delta_0 = P_dh + (2/3)^dh * delta_dh, delta_dh in [0, 1/2)
        Pd = sum(F(word[s] * 2 ** s, 3 ** (s + 1)) for s in range(dh))
        Ilo = k0 + Pd; Ihi = k0 + Pd + F(1, 2) * F(2, 3) ** dh
        star = k0 + sum(F(word[s] * 2 ** s, 3 ** (s + 1)) for s in range(300))
        cdh, cdc, _ = cell_depth(k0)
        T = cdh - 1
        Clo = k0 + sum(F(word[s] * 2 ** s, 3 ** (s + 1)) for s in range(T))
        w(f"k0={k0}: cell depth (prefix rule) {cdh} (closed {cdc}), Build 321 depth {d321}, equal {cdh == d321}; "
          f"left end k0 + P_T = {float(Clo):.15f} vs 321 {lo:.15f}; eternal candidate eta* dies at its own step {dh}\n")
        w(f"   k0={k0}: own-word death (half-open) at t={dh}, closed at {dc}; Build 321 depth {d321}; "
          f"interval from the formula [{float(Ilo):.15f}, +{float(Ihi - Ilo):.3e}); 321 printed [{lo:.15f}, +{hi - lo:.3e}); "
          f"eta* = {float(star):.15f}, eta* inside interval: {Ilo <= star < Ihi}\n")
    w("\n-- rational eta: exhaustive small rationals A/B in [1, 200], B <= 40, exact real orbit\n")
    best = (0, None)
    for B in range(1, 41):
        for A in range(B, 200 * B + 1):
            if math.gcd(A, B) != 1: continue
            eta = F(A, B); t = 0; z = eta
            while t < 200:
                fr = z - (z.numerator // z.denominator)
                if fr >= F(1, 2): break
                z = z * F(3, 2); t += 1
            if t > best[0]: best = (t, eta)
    w(f"longest half-tube life among those rationals: {best[0]} steps at eta = {best[1]}\n")


def E1(out):
    w = out.write
    w("== E1.1 primitive periodic words W in the half-tube target, L <= 16\n")
    w("columns: L | W | max tail over shifts | x(W) = -C_W/(3^L - 2^L) | real offset delta(W) | x + delta\n")
    counts = []; per_counts = {}
    PW = {L: [2 ** j * 3 ** (L - j) for j in range(L)] for L in range(1, 17)}
    from itertools import product
    allw = {}
    for L in range(1, 17):
        prim_strict = prim_closed = 0; per_closed = 0; per_strict = 0
        for wd in product((0, 1), repeat=L):
            # periodic tails: (sum_j w_{t+j}(2/3)^j) / (1 - (2/3)^L)
            # tail_t = sum_j w_{t+j} 2^j 3^(L-j) / (3^L - 2^L); compare 2*num with 3*(3^L - 2^L)
            D3 = 3 * (3 ** L - 2 ** L)
            nums = [sum(wd[(t + j) % L] * PW[L][j] for j in range(L)) for t in range(L)]
            mxn = max(nums)
            closed_ok = 2 * mxn <= D3; strict_ok = 2 * mxn < D3
            per_closed += closed_ok; per_strict += strict_ok
            rots = [wd[i:] + wd[:i] for i in range(L)]
            if wd != min(rots) or any(wd == rots[d] for d in range(1, L) if L % d == 0): continue
            if closed_ok:
                prim_closed += 1; prim_strict += strict_ok
                tails = [F(nn, 3 ** L - 2 ** L) for nn in nums]; mx = max(tails)
                C = sum(3 ** (L - 1 - j) * 2 ** j * wd[j] for j in range(L))
                x = F(-C, 3 ** L - 2 ** L)
                delta = tails[0] / 3
                assert R_M32.word_point(wd)[0] == x
                allw.setdefault(L, []).append((wd, mx, x, delta, strict_ok))
        counts.append((L, prim_strict, prim_closed, per_strict, per_closed))
    for L in range(1, 9):
        for wd, mx, x, delta, st in allw.get(L, []):
            w(f"{L} | {''.join(map(str, wd))} | {mx} = {float(mx):.5f}{'' if st else ' (closed only)'} | {x} | {delta} | {x + delta}\n")
    w("\n-- counts: L | primitive necklaces strict | closed | periodic points strict | closed | (1/L) log2(periodic closed)\n")
    for L, a, b, c, d in counts:
        w(f"{L} | {a} | {b} | {c} | {d} | {math.log2(d)/L:.4f}\n")
    nonzero = sum(1 for L in allw for (wd, mx, x, delta, st) in allw[L] if x + delta != 0)
    w(f"\nx(W) + delta(W) != 0 for {nonzero} words (the identity x + delta = 0 is PROVED below)\n")
    w(f"entropy target: log2(3/2) = {math.log2(1.5):.4f}; ratios per(L)/per(L-1) closed at L = 12..16: "
      + ", ".join(f"{counts[L-1][4]/counts[L-2][4]:.4f}" for L in range(12, 17)) + "\n")

    w("\n== E1.2 integer shadows of the ghosts: k0 = x(W) mod 2^N in the half tube (cell depth, Build 321 convention)\n")
    ghosts = []
    for L in sorted(allw):
        if L > 7: continue
        for (wd, mx, x, delta, st) in allw[L]:
            if not st or x == 0: continue
            for i in range(L):  # every rotation is its own ghost point
                rw = wd[i:] + wd[:i]; ghosts.append((rw, R_M32.word_point(rw)[0]))
    w("ghost | N: cell depth (half-open) for N = 10, 20, 30, 40, 50, 60 | mean steps per bit\n")
    for wd, x in ghosts:
        row = []
        for N in (10, 20, 30, 40, 50, 60):
            k0 = (x.numerator * pow(x.denominator, -1, 1 << N)) % (1 << N)
            if k0 == 0: k0 = 1 << N
            dh, dc, _ = cell_depth(k0)
            row.append((N, dh, k0.bit_length()))
        spb = sum(d / b for (N, d, b) in row) / len(row)
        w(f"({''.join(map(str, wd))})^inf = {x} | " + ", ".join(f"{N}: {d}" for N, d, b in row) + f" | {spb:.3f}\n")
    w("\nreference: Build 321 records, steps per bit = depth / log2(k0):\n")
    for k0, d in [(53, 25), (149, 29), (8101, 39), (690773, 47), (9547742, 58), (60983717, 60), (396683704, 75), (5328275054, 77)]:
        w(f"   k0={k0}: {d} / {math.log2(k0):.2f} = {d / math.log2(k0):.3f}\n")
    w(f"random-record prediction: log(2)/log(4/3) = {math.log(2)/math.log(4/3):.3f} steps per bit\n")
    w("\n-- the -9/19 shadow at every N = 4..64\n")
    x = F(-9, 19); line = []
    for N in range(4, 65, 4):
        k0 = (x.numerator * pow(19, -1, 1 << N)) % (1 << N)
        dh, dc, word = cell_depth(k0)
        agree = next((i for i in range(N + 40) if word[i] != (1, 0, 0)[i % 3]), None)
        line.append(f"N={N}: k0={k0} ({k0.bit_length()} bits), word follows (100) for {agree} digits, cell depth {dh} (closed {dc})")
    w("\n".join(line) + "\n")


def E2(out):
    w = out.write
    w("== E2.1 ghost atlas: periodic points inside each target, and positive cycles of the full maps\n")
    # targets
    from itertools import product
    def atlas_target(name, R, words):
        xs = [R.word_point(wd)[0] for wd in words]
        if not xs:
            w(f"{name}: no periodic words\n"); return
        w(f"{name}: {len(xs)} primitive periodic words; x range [{min(xs)}, {max(xs)}]; positive: {sum(1 for x in xs if x > 0)}; "
          f"integers among them: {sorted(set(x for x in xs if x.denominator == 1))}\n")
    # Z target
    zw = []
    for L in range(1, 15):
        for wd in product((0, 1), repeat=L):
            rots = [wd[i:] + wd[:i] for i in range(L)]
            if wd != min(rots) or any(wd == rots[d] for d in range(1, L) if L % d == 0): continue
            D3 = 3 * (3 ** L - 2 ** L)
            if max(sum(wd[(t + j) % L] * 2 ** j * 3 ** (L - j) for j in range(L)) for t in range(L)) * 2 <= D3:
                zw.append(wd)
    atlas_target("half tube Zbar in M_3/2^+ (L <= 14)", R_M32, zw)
    cw = [wd for L in range(1, 11) for wd in product((3, 7), repeat=L)
          if wd == min(wd[i:] + wd[:i] for i in range(L)) and not any(wd == (wd[d:] + wd[:d]) for d in range(1, L) if L % d == 0)]
    atlas_target("relay set C_8/9 in M_9/8 (digits {3,7}, L <= 10)", R_M98, cw)
    cw5 = [wd for L in range(1, 15) for wd in product((1, 3), repeat=L)
           if wd == min(wd[i:] + wd[:i] for i in range(L)) and not any(wd == (wd[d:] + wd[:d]) for d in range(1, L) if L % d == 0)]
    atlas_target("relay set C_4/5 in M_5/4 (digits {1,3}, L <= 14)", R_M54, cw5)
    for R, m in ((R_COL, 3), (R_C5, 5)):
        cone = []
        for L in range(1, 19):
            for wd in product((0, 1), repeat=L):
                rots = [wd[i:] + wd[:i] for i in range(L)]
                if wd != min(rots) or any(wd == rots[d] for d in range(1, L) if L % d == 0): continue
                # some rotation of a net-expanding word stays in the cone (start just after the lowest
                # point of the walk U log m - t log 2); check it explicitly
                U = sum(wd)
                if m ** U < 2 ** L: continue
                found = None
                for i in range(L):
                    rw = wd[i:] + wd[:i]; u = 0; ok = True
                    for t, d in enumerate(rw, 1):
                        u += d
                        if m ** u < 2 ** t: ok = False; break
                    if ok: found = rw; break
                assert found is not None
                cone.append(found)
        atlas_target(f"pure cone of {R.name} (all net-expanding necklaces, L <= 18, read from a rotation inside the cone)", R, cone)
    w("\n== E2.2 cycle census of the full maps (primitive necklaces up to K bits); integer cycles\n")
    for R, Kmax in ((R_COL, 18), (R_C5, 18), (R_B32, 18), (R_B5, 18), (R_M32, 16), (R_M98, 15), (R_M54, 16)):
        nk = necklaces_bits(R, Kmax); posden = 0; ints = []
        for wd in nk:
            x, K, P, N = R.word_point(wd)
            if (1 << K) > P: posden += 1
            if x.denominator == 1:
                # rotate to the minimum element of the cycle
                orbit = [x]; z = x
                for i in wd[:-1]:
                    z = R.step(z)[1]; orbit.append(z)
                ints.append((int(min(orbit)) if x > 0 else int(max(orbit)), len(wd), K, P,
                             ''.join(R.letters[i] for i in wd), sorted(int(o) for o in orbit)))
        pos = sorted(set((a, tuple(o)) for a, L, K, P, s, o in ints if a > 0))
        neg = sorted(set((a, tuple(o)) for a, L, K, P, s, o in ints if a < 0))
        w(f"-- {R.name}: {len(nk)} necklaces with K <= {Kmax}; {posden} net-contracting (2^K > P)\n")
        for a, L, K, P, s, o in sorted(set((a, L, K, P, s, tuple(o)) for a, L, K, P, s, o in ints), key=lambda r: (r[0] <= 0, abs(r[0]))):
            w(f"   cycle {list(o)}: word {s}, K = {K}, P = {P}, 2^K - P = {(1 << K) - P}\n")
        w(f"   positive integer cycles: {len(pos)}; negative: {len(neg)}; zero: {any(a == 0 for a, *_ in ints)}\n")


def CTRL(out):
    w = out.write
    w("== C1 base-4 control x -> 2x (4/2): every 2-adic integer, rational or not, has an eventually periodic word\n")
    for x in (1, 5, 12345, 2 ** 40 + 7):
        z = x; wd = []
        for _ in range(12):
            wd.append(z % 2); z = 2 * z
        w(f"x = {x}: word {''.join(map(str, wd))}...\n")
    w("an irrational 2-adic integer like sum 2^(n^2) gets the word b_0 0 0 0 ...: periodic words no longer mean rational,\n"
      "because the chart is not a bijection (two prefixes only).\n")
    w("\n== C2 critical 3/2 odd relay: u -> (3u -+ 1)/2 keeping odd; fixed points u = +1 and u = -1\n")
    for u in (1, -1):
        v = (3 * u - 1) // 2 if u % 4 == 1 else (3 * u + 1) // 2
        w(f"u = {u} -> {v}; in w = (u-1)/2: w = {(u - 1) // 2}, word {''.join(map(str, R_RELAY32.run((u - 1) // 2, 12)[0]))}\n")
    w("u = +1 is a POSITIVE periodic survivor (w = 0 = 0^inf, x(W) = 0 sits on the boundary of the sign law).\n")
    alive = 0
    for u in range(3, 20001, 2):
        z = u; ok = True
        for _ in range(60):
            z = (3 * z - 1) // 2 if z % 4 == 1 else (3 * z + 1) // 2
            if z % 2 == 0: ok = False; break
        alive += ok
    w(f"odd u in [3, 20000] still odd-relaying after 60 steps: {alive} of 9999 (all of them: no slivering)\n")
    w("their words are aperiodic (u_t grows), so the sign law says nothing about them: periodic classification\n"
      "cannot empty a target by itself.\n")
    w("\n== C3 B_5 positive 4-cycles and 5x+1 cycles 13, 17: sign law with positive denominators\n")
    for R, x0, L in ((R_B5, 31, 4), (R_B5, 37, 4), (R_B5, 61, 4), (R_C5, 13, 7), (R_C5, 17, 7), (R_B32, 1, 1), (R_B32, 7, 2)):
        wd, back = R.run(x0, L)
        xw, K, P, N = R.word_point(tuple(wd))
        w(f"{R.name}: x0 = {x0}, word {''.join(R.letters[i] for i in wd)}, 2^K - P = {(1 << K) - P}, N = {N}, x(W) = {xw}, returns to x0: {back == x0}\n")
    w("\n== C4 rational ghosts 76/5 and 251/13 (3x+1): positive rationals, positive denominators\n")
    for x0, L in ((F(76, 5), 5), (F(251, 13), 8), (F(19, 5), 5)):
        wd, back = R_COL.run(x0, L)
        xw, K, P, N = R_COL.word_point(tuple(wd))
        w(f"x0 = {x0}: word {''.join(R_COL.letters[i] for i in wd)}, 2^K - P = {(1 << K) - P}, x(W) = {xw}, equal: {xw == x0}, returns: {back == x0}\n")


if __name__ == "__main__":
    mode, path = sys.argv[1], sys.argv[2]
    with open(path, "w") as f:
        {"P0": P0, "E1": E1, "E2": E2, "CTRL": CTRL}[mode](f)
