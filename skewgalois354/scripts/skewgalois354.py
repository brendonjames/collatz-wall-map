#!/usr/bin/env python3
"""Build 354: affine mirrors, shift-commuting symmetries, and why they can't see positivity.

usage: python3 -I skewgalois354.py MODE OUT     MODE in P0 E1 E2 CTRL
"""
import sys, random, itertools
from fractions import Fraction as F
OUTF = None
def fl():
    if OUTF: OUTF.flush()

def res2(x, m):
    """x mod m for an int or a Fraction with denominator prime to m."""
    if isinstance(x, F): return (x.numerator * pow(x.denominator, -1, m)) % m
    return x % m

class Relay:
    """two-branch relay y -> (p y + e_i)/q on the class r_i = -e_i p^-1 mod q."""
    def __init__(self, name, p, q, e):
        self.name, self.p, self.q, self.e = name, p, q, list(e)
        self.r = [(-ei * pow(p, -1, q)) % q for ei in e]
    def branch(self, y):
        c = res2(y, self.q)
        return self.r.index(c) if c in self.r else None
    def f(self, i, y): return F(self.p * y + self.e[i], self.q)
    def word(self, y, n):
        out = []
        for _ in range(n):
            i = self.branch(y)
            if i is None: out.append(None); break
            out.append(i); y = self.f(i, y)
        return out
    def mirror(self):
        return F(-(self.e[0] + self.e[1]), self.p - self.q)

RINGS = [Relay("B_3,2 relay (9/8, e = 5, 9)", 9, 8, (5, 9)),
         Relay("3/2 ceiling ring (e = 0, 1)", 3, 2, (0, 1)),
         Relay("C2 critical odd relay on u (e = -1, +1, classes mod 4)", 3, 2, (-1, 1)),
         Relay("B_5 relay (5/4, e = 1, 3)", 5, 4, (1, 3)),
         Relay("B_5,2 relay (25/8, e = 1, 5)", 25, 8, (1, 5))]

# the odd relay acts on odd u with the branch read mod 4: u = 1 mod 4 -> (3u-1)/2, u = 3 mod 4 -> (3u+1)/2
class OddRelay(Relay):
    def __init__(self):
        super().__init__("C2 critical odd relay u -> (3u -+ 1)/2", 3, 2, (-1, 1))
    def branch(self, y):
        c = res2(y, 4)
        return {1: 0, 3: 1}.get(c)
RINGS[2] = OddRelay()

def P0(out):
    w = out.write; rng = random.Random(354)
    w("== P0.1 the affine mirror M(y) = -y - (e_0 + e_1)/(p - q) on five rings\n")
    for R in RINGS:
        b = R.mirror(); M = lambda y: -y + b
        bad = 0; tested = 0
        for _ in range(4000):
            y = F(rng.randrange(-10 ** 12, 10 ** 12)) if R.p != 25 else F(rng.randrange(-10 ** 12, 10 ** 12), 17 ** rng.randrange(0, 2))
            i = R.branch(y)
            if i is None: continue
            tested += 1
            j = R.branch(M(y))
            if j != 1 - i or M(R.f(i, y)) != R.f(j, M(y)): bad += 1
        ghosts = [F(-R.e[0], R.p - R.q), F(-R.e[1], R.p - R.q)]
        w(f"{R.name}: M(y) = -y {'+' if b >= 0 else '-'} {abs(b)}; ghosts {ghosts[0]}, {ghosts[1]} swapped: "
          f"{M(ghosts[0]) == ghosts[1]}; intertwining + branch swap failures on {tested} points: {bad}; "
          f"M maps Z to Z: {b.denominator == 1}\n")
    fl()
    w("\n-- exhaustive search: integer pairs (a, b), |a|, |b| <= 60, intertwining up to a branch permutation on 300 test points\n")
    for R in RINGS[:4]:
        pts = [F(rng.randrange(-10 ** 9, 10 ** 9)) for _ in range(3000)]
        pts = [y for y in pts if R.branch(y) is not None][:300]
        found = []
        for a in range(-60, 61):
            if a == 0: continue
            for b in range(-60, 61):
                for perm in ((0, 1), (1, 0)):
                    ok = True
                    for y in pts:
                        i = R.branch(y); My = a * y + b
                        if R.branch(My) != perm[i] or a * R.f(i, y) + b != R.f(perm[i], My): ok = False; break
                    if ok: found.append((a, b, "swap" if perm == (1, 0) else "keep"))
        w(f"{R.name}: solutions {found}\n"); fl()
    w("\n== P0.2 rigidity: shift-commuting bijections of {0,1}^N\n")
    w("   (a) never-stretching ones: Phi(x)_0 depends only on x_0, so Phi(x)_t = phi(x_t): identity or flip (PROVED).\n")
    w("   (b) general sliding-block rules Phi(x)_t = phi(x_t .. x_(t+w-1)), w <= 4: which are bijective on every\n"
      "       periodic orbit set Fix(sigma^P), P <= 12, AND let the first input symbol be read back from a finite\n"
      "       stretch of output (shifts pass the first test but fail the second)?\n")
    for wdw in (1, 2, 3, 4):
        keep = []
        for rule in range(1 << (1 << wdw)):
            ok = True
            for P in range(1, 13):
                imgs = set()
                for v in range(1 << P):
                    bits = [(v >> i) & 1 for i in range(P)]
                    img = 0
                    for t in range(P):
                        idx = 0
                        for s in range(wdw): idx |= bits[(t + s) % P] << s
                        img |= ((rule >> idx) & 1) << t
                    imgs.add(img)
                if len(imgs) != (1 << P): ok = False; break
            if ok:
                # left-invertible: some n <= 10 such that the image of every word of length n + w - 1 determines its first symbol
                det = False
                for n in range(1, 11):
                    seen = {}
                    good = True
                    for v in range(1 << (n + wdw - 1)):
                        img = 0
                        for t in range(n):
                            idx = (v >> t) & ((1 << wdw) - 1)
                            img |= ((rule >> idx) & 1) << t
                        if seen.setdefault(img, v & 1) != (v & 1): good = False; break
                    if good: det = True; break
                if det: keep.append(rule)
        desc = []
        for rule in keep:
            ident = all(((rule >> idx) & 1) == (idx & 1) for idx in range(1 << wdw))
            flip = all(((rule >> idx) & 1) == 1 - (idx & 1) for idx in range(1 << wdw))
            desc.append("identity" if ident else "flip" if flip else f"rule {rule}")
        w(f"window {wdw}: {len(keep)} of {1 << (1 << wdw)} rules survive: {desc}\n"); fl()
    w("\n-- variable-slope maps (3x+1, 5x+1) have NO nontrivial affine mirror: a x/2 + b = (m(a x + b) + 1)/2 forces a = m a, so a = 0.\n"
      "   x -> -x conjugates 3x+1 to 3x-1 instead: checked below.\n")
    bad = 0
    for x in range(-5000, 5001):
        T1 = (3 * x + 1) // 2 if x & 1 else x // 2
        Tm = (3 * (-x) - 1) // 2 if (-x) & 1 else (-x) // 2
        if -T1 != Tm: bad += 1
    w(f"-T_(3x+1)(x) = T_(3x-1)(-x) for x in [-5000, 5000]: failures {bad}\n")

def tails_ok_incr(word):
    A = []; n = 0
    for n, d in enumerate(word):
        A = [3 * a + d * (1 << (n - t)) for t, a in enumerate(A)] + [d]
        if d and not all(2 * a < 3 ** (n + 1 - t) for t, a in enumerate(A)): return n
    return len(word)

def ceil_word(x, n):
    out = []
    for _ in range(n):
        d = x % 2; out.append(d); x = (3 * x + d) // 2
    return out

def halftube_residues(nmax):
    states = [(0, 0, [])]; P = 1
    for n in range(1, nmax + 1):
        L = n - 1; new = []
        for C, x, A in states:
            for d in (0, 1):
                b = (d - C) % 2; v = C + P * b
                A2 = [3 * a + d * (1 << (L - t)) for t, a in enumerate(A)] + [d]
                if all(2 * a < 3 ** (n - t) for t, a in enumerate(A2)):
                    new.append(((3 * v + d) // 2, x + (b << L), A2))
        states = new; P *= 3
    return sorted(x for _, x, _ in states)

def E1(out):
    w = out.write
    w("== E1.1 the flip identity: eps_t(-1 - k) = 1 - eps_t(k), hence delta_t(-1 - k) = 1 - delta_t(k)\n")
    bad = 0
    for k in range(-20000, 20001):
        a, b = ceil_word(k, 64), ceil_word(-1 - k, 64)
        if any(x + y != 1 for x, y in zip(a, b)): bad += 1
    w(f"k in [-20000, 20000], 64 digits: failures {bad}\n")
    w("so: k >= 1 in the lower half tube (every tail < 3/2) <=> -1 - k <= -2 in the upper half tube (every tail > 3/2,\n"
      "    with the complementary completion 1^inf), and negative k in the lower tube <=> -1 - k >= 0 in the upper tube.\n\n")
    fl()
    NB = 26; X = 1 << NB
    w(f"== E1.2 lower-tube depth of every integer 1 <= |k| < 2^{NB}: positives vs negatives (= upper tube of positives)\n")
    res = halftube_residues(NB)
    w(f"legal residues mod 2^{NB}: {len(res)}\n")
    for side, ks in (("positive k = r", [r for r in res if r >= 1]), ("negative k = r - 2^26", [r - X for r in res if r - X <= -2])):
        deps = []
        for k in ks:
            wd = ceil_word(k, 200); d = tails_ok_incr(wd)
            deps.append((d, k))
        deps.sort(reverse=True)
        hist = {}
        for d, _ in deps: hist[d] = hist.get(d, 0) + 1
        w(f"-- {side}: {len(ks)} integers reach depth {NB}; top 6 (depth, k): {deps[:6]}\n")
        w("   depth histogram (depth: count) for depth >= 40: " + ", ".join(f"{d}: {hist[d]}" for d in sorted(hist) if d >= 40) + "\n")
        # records by |k| octave
        rec = []
        for o in range(10, NB + 1):
            lo, hi = 1 << (o - 1), 1 << o
            best = max(((d, k) for d, k in deps if lo <= abs(k) < hi), default=None)
            rec.append((o, best[0] if best else None))
        w("   best depth among |k| in [2^(o-1), 2^o): " + ", ".join(f"o={o}: {d}" for o, d in rec) + "\n")
        fl()
    w("depth = number of legal leading digits (321's cell depth minus 1). Integers that fail before digit 26 are not listed.\n")

def T3(x, m=3):
    d = res2(x, 2)
    return (((m * x + 1) / 2) if isinstance(x, F) else (m * x + 1) // 2) if d else (x / 2 if isinstance(x, F) else x // 2), d

def E2(out):
    w = out.write
    w("== E2.1 the cycles every symmetry-or-identity argument must survive\n")
    for m, x0 in ((3, F(-1)), (3, F(-5)), (3, F(-17)), (3, F(76, 5)), (3, F(251, 13)), (3, F(1, 5)), (3, F(23, 5)), (5, F(13)), (5, F(17)), (5, F(1))):
        x = x0; wd = []
        for t in range(1, 60):
            x, d = T3(x, m); wd.append(d)
            if x == x0: break
        L = len(wd); U = sum(wd)
        # periodic point formula: 2^L x = m^U x + C
        C = 0; xx = x0
        a = F(1); b = F(0); z = x0
        for d in wd:
            if d: a, b = a * F(m, 2), b * F(m, 2) + F(1, 2)
            else: a, b = a / 2, b / 2
        pp = b / (1 - a)
        w(f"{m}x+1 from {x0}: period {L if x == x0 else None}, parity word {''.join(map(str, wd))}, U = {U}, "
          f"2^L - {m}^U = {2 ** L - m ** U}, periodic point of the word = {pp} (matches: {pp == x0})\n")
    w("the brief listed -17's word as 11101101000; the exact word is 11110111000 (a rotation of neither: the brief's word has U = 6, the true one U = 7).\n")
    fl()
    w("\n== E2.2 identities in the difference ring hold on every 2-adic point, so on every cycle above\n")
    w("   test identities: (i) 2 sigma(x) = (1 + 2 e_0) x + e_0 [3x+1 step, e_0 = parity; the brief's (2 + e_0) x + e_0 is wrong when e_0 = 0]; (ii) e_0^2 = e_0; (iii) e_0 = x mod 2;\n"
      "   (iv) 2^L sigma^L(x) = 3^(U_L) x + C_L(e_0..e_(L-1)) for L = 1..40\n")
    pts = [F(-1), F(-5), F(-17), F(76, 5), F(251, 13), F(27), F(97), F(7, 3)]
    bad = 0
    for x0 in pts:
        x = x0; es = []; xs = [x0]
        for t in range(40):
            x1, d = T3(x); es.append(d)
            if 2 * x1 != (1 + 2 * d) * x + d or d * d != d or d != res2(x, 2): bad += 1
            x = x1; xs.append(x)
        for L in range(1, 41):
            U = sum(es[:L]); C = 0
            for j in range(L):
                if es[j]: C += 3 ** sum(es[j + 1:L]) * 2 ** j
            if 2 ** L * xs[L] != 3 ** U * x0 + C: bad += 1
    x = F(7, 3); d = res2(x, 2); w(f"brief's form at an even point: x = 4: (2 + 0) 4 / 2 = 4, but sigma(4) = 2 -> the brief's form fails; corrected form gives 2\n")
    w(f"8 points (negative cycles, rational cycles, 27, 97, 7/3), 40 steps: failures {bad}\n")
    w("every identity is a statement about every point of the 2-adic completion; -1, -5, -17, 76/5, 251/13 are such points\n"
      "with periodic words, so no identity can rule out a positive cycle without also ruling out these (PROVED meta no-go).\n")
    fl()
    w("\n== E2.3 the mirror never preserves positivity\n")
    for R in RINGS:
        b = R.mirror()
        w(f"{R.name}: M(y) = -y + ({b}); M(y) for y = 1..5: {[str(-y + b) for y in range(1, 6)]}; "
          f"M(Z_>0) inside Z_<0: {b <= 0}\n")
    w("every negative integer has a 1^inf binary tail, so infinite binary weight: M(y) for y >= 1 always has infinite weight\n"
      "on the four integer-midpoint rings; on B_5,2 M(y) is not even an integer.\n")
    w("\n-- mirror images of survivors are survivors: B_3,2 relay words of y and -14 - y\n")
    R = RINGS[0]; bad = 0; cnt = 0
    for y in range(-200000, 200001):
        a = R.word(F(y), 12); b = R.word(F(-14 - y), 12)
        if len(a) != len(b) or any((u is None) != (v is None) or (u is not None and u + v != 1) for u, v in zip(a, b)): bad += 1
        cnt += 1
    w(f"y in [-200000, 200000]: relay word of -14 - y = flipped relay word of y, same length: failures {bad}/{cnt}\n")
    neg = [y for y in range(-100000, -14) if None not in R.word(F(y), 4)]
    w(f"negative y in [-100000, -15] relaying 4 steps: {len(neg)} (each the mirror of a positive one); positive y in [1, 99986] relaying 4 steps: "
      f"{sum(1 for y in range(1, 99987) if None not in R.word(F(y), 4))}\n")

def CTRL(out):
    w = out.write
    w("== C1 base 4 relay (4/2, e = 0, 2): both branches live on every class, so there is no two-digit shift to mirror\n")
    R = Relay.__new__(Relay); R.p, R.q, R.e = 4, 2, [0, 2]
    w(f"residue classes of the two branches: {[(-e * 1) % 2 for e in R.e]} (4 is not a unit mod 2: the class formula needs 4^-1 mod 2, which doesn't exist)\n")
    w("formula would give M(y) = -y + (0+2)/(2-4) = -y - 1; the 'branch' of every y is ambiguous, so intertwining is meaningless.\n")
    w("\n== C2 odd relay mirror u -> -u: covered in P0.1 (0 failures); its fixed points +1 and -1 are swapped, and the\n"
      "   positive survivor +1 maps to the negative survivor -1: the mirror is blind to sign by construction.\n")
    w("\n== C3 ghosts: -5 <-> -9 (B_3,2), 0 <-> -1 (ceiling), -1 <-> -3 (B_5), -1/17 <-> -5/17 (B_5,2): see P0.1\n")
    w("\n== C4 rational ghost -9/19 of the half tube and its mirror -1 + 9/19 = -10/19\n")
    def cw(x, n):
        out_ = []
        for _ in range(n):
            d = res2(x, 2); out_.append(d); x = (3 * x + d) / 2
        return out_
    a, b = cw(F(-9, 19), 24), cw(F(-10, 19), 24)
    w(f"-9/19: {''.join(map(str, a))}\n-10/19: {''.join(map(str, b))}\nflipped: {all(x + y == 1 for x, y in zip(a, b))}\n")

if __name__ == "__main__":
    mode, path = sys.argv[1], sys.argv[2]
    with open(path, "w") as OUTF:
        {"P0": P0, "E1": E1, "E2": E2, "CTRL": CTRL}[mode](OUTF)
