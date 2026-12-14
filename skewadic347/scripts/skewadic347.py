#!/usr/bin/env python3
"""Build 347: skew-(p/q)-adic number systems, built from scratch.

A skew ring is Z_2 re-charted by the digit map
    eps_t = x_t mod q,   x_{t+1} = S(x_t) = (p*x_t + e(eps_t)) / q,
with q = 2^a, p odd, and p*r + e(r) = 0 (mod q) for every digit r.
The variable-slope ring uses x -> x/2 (even) and (m*x+1)/2 (odd).

Everything is exact integer arithmetic.  Modes:
    P0   bijection / digit-flip / collapse checks
    E1   transported ring, expansions, clash identity, influence tables
    E2   target subshifts, prefix counts, least positive entries, density
    CTRL lethal controls
usage: python3 -I skewadic347.py MODE OUTFILE
"""
import sys, random
from fractions import Fraction
import numpy as np

# ---------------------------------------------------------------- rings
class SkewAdicRing:
    """Constant-slope skew ring M_{p/q} with offset vector e."""
    def __init__(self, name, p, q, e):
        self.name, self.p, self.q = name, p, q
        self.e = [e[r] for r in range(q)]
        self.a = q.bit_length() - 1
        assert q == 1 << self.a
        self.axiom = all((p * r + self.e[r]) % q == 0 for r in range(q))
        self.coprime = (p % 2 == 1)

    def step(self, x):
        d = x % self.q
        return d, (self.p * x + self.e[d]) // self.q

    def encode(self, x, N):
        out = []
        for _ in range(N):
            d, x = self.step(x)
            out.append(d)
        return out

    def orbit(self, x, N):
        xs = [x]
        for _ in range(N):
            x = self.step(x)[1]
            xs.append(x)
        return xs

    def decode(self, digits):
        """Triangular lifting: x_t = (q*x_{t+1} - e(eps_t)) * p^{-1} mod q^{N-t}.
        O(N^2) bit work, no search."""
        N, q, p = len(digits), self.q, self.p
        if not self.coprime:
            raise ValueError("p not a unit mod q: no inverse chart")
        x = 0  # x_N is free; any value gives the same x_0 mod q^N
        for t in range(N - 1, -1, -1):
            M = q ** (N - t)
            x = ((q * x - self.e[digits[t]]) * pow(p, -1, M)) % M
            assert x % q == digits[t]
        return x


class VarSlopeRing:
    """Parity chart of x -> x/2 (even), (m*x+1)/2 (odd), m odd."""
    def __init__(self, name, m=3):
        self.name, self.m, self.q, self.p, self.a = name, m, 2, m, 1
        self.axiom = self.coprime = (m % 2 == 1)

    def step(self, x):
        d = x & 1
        return d, ((self.m * x + 1) >> 1) if d else (x >> 1)

    encode = SkewAdicRing.encode
    orbit = SkewAdicRing.orbit

    def decode(self, digits):
        N, x = len(digits), 0
        for t in range(N - 1, -1, -1):
            M = 1 << (N - t)
            x = ((2 * x - 1) * pow(self.m, -1, M)) % M if digits[t] else (2 * x) % M
            assert x & 1 == digits[t]
        return x


def e_canon(p, q):
    return {r: (-p * r) % q for r in range(q)}

M32 = SkewAdicRing("M_3/2^+ (ceiling, x->ceil(3x/2))", 3, 2, {0: 0, 1: 1})
COL = VarSlopeRing("M_3x+1 (parity chart)", 3)
e98 = e_canon(9, 8); e98[3] = 5; e98[7] = 9
M98 = SkewAdicRing("M_9/8 relay (e(3)=5, e(7)=9, rest canonical)", 9, 8, e98)
M98c = SkewAdicRing("M_9/8 ceiling (e(r) = -9r mod 8)", 9, 8, e_canon(9, 8))
M54 = SkewAdicRing("M_5/4 (e(1)=3, e(3)=1, e(2)=2)", 5, 4, e_canon(5, 4))
M42 = SkewAdicRing("M_4/2 commensurable control", 4, 2, {0: 0, 1: 0})
COL5 = VarSlopeRing("M_5x+1 (parity chart)", 5)
RINGS = [M32, COL, M98, M54]

# ---------------------------------------------------------------- vectorised (int64) chart, exhaustive checks
def np_encode(R, xs, N):
    x = xs.copy(); out = np.empty((N, len(xs)), dtype=np.int64)
    for t in range(N):
        d = x % R.q; out[t] = d
        if isinstance(R, VarSlopeRing):
            x = np.where(d == 1, (R.m * x + 1) // 2, x // 2)
        else:
            e = np.array(R.e, dtype=np.int64)[d]
            num = R.p * x + e
            assert np.all(num % R.q == 0)
            x = num // R.q
    return out

def np_decode(R, D):
    N, n = D.shape; x = np.zeros(n, dtype=np.int64)
    for t in range(N - 1, -1, -1):
        M = R.q ** (N - t)
        if isinstance(R, VarSlopeRing):
            inv = pow(R.m, -1, M)
            x = np.where(D[t] == 1, ((2 * x - 1) % M) * inv % M, (2 * x) % M)
        else:
            inv = pow(R.p, -1, M)
            e = np.array(R.e, dtype=np.int64)[D[t]]
            x = ((R.q * x - e) % M) * inv % M
    return x


def P0(out):
    w = out.write
    w("== P0.1 axiom check p*r + e(r) = 0 mod q\n")
    for R in RINGS + [M98c, M42, COL5]:
        w(f"{R.name}: axiom {R.axiom}, p unit mod q {R.coprime}"
          + (f", e = {R.e}" if hasattr(R, 'e') else "") + "\n")
    w("\n== P0.1 digit-flip lemma, exhaustive: x in [0, q^6) (q^16 for q = 2), every t < 6 (16), every Delta in 1..q-1\n")
    for R in RINGS + [M98c, COL5]:
        q = R.q; N = 6 if R.q > 2 else 16; base = np.arange(q ** N, dtype=np.int64)
        E0 = np_encode(R, base, N + 1)
        bad_keep = bad_change = 0; cases = 0
        for t in range(N):
            for De in range(1, q):
                y = base + De * q ** t
                E1 = np_encode(R, y, N + 1)
                bad_keep += int(np.sum(np.any(E0[:t] != E1[:t], axis=0))) if t else 0
                bad_change += int(np.sum(E0[t] == E1[t]))
                cases += len(base)
        w(f"{R.name}: {cases} flips, prefix disturbed {bad_keep}, digit t unchanged {bad_change}\n")
    w("\n== P0.2 decode(encode(x)) = x mod q^8, all x in [0, q^8)\n")
    for R in RINGS + [M98c, COL5]:
        N = 8; xs = np.arange(R.q ** N, dtype=np.int64)
        E = np_encode(R, xs, N); back = np_decode(R, E)
        fails = int(np.sum(back != xs))
        # bijection: distinct digit words
        key = np.zeros(len(xs), dtype=np.int64)
        for t in range(N): key = key * R.q + E[t]
        w(f"{R.name}: {len(xs)} residues, decode failures {fails}, distinct words {len(np.unique(key))} of {R.q**N}\n")
    w("\n== P0.2 extended: 3/2 rings and 5x+1 at q^20 = 2^20, and big-int reference at 256 digits\n")
    for R in [M32, COL, COL5]:
        N = 20; xs = np.arange(1 << N, dtype=np.int64)
        E = np_encode(R, xs, N); back = np_decode(R, E)
        w(f"{R.name}: 2^20 residues, decode failures {int(np.sum(back != xs))}\n")
    rng = random.Random(347)
    for R in RINGS + [M98c, COL5]:
        f = 0
        for _ in range(300):
            x = rng.randrange(-10 ** 80, 10 ** 80); N = 256
            if R.decode(R.encode(x, N)) != x % (R.q ** N): f += 1
        w(f"{R.name}: 300 random |x| < 10^80, 256 digits, big-int decode failures {f}\n")
    w("\n== P0.1 commensurable collapse M_4/2: number of distinct n-digit prefixes over all x mod 2^n\n")
    for n in range(1, 13):
        xs = range(1 << n)
        words = {tuple(M42.encode(x, n)) for x in xs}
        w(f"n={n}: {len(words)} distinct prefixes of {2**n}; words: {sorted(words)[:2]}\n")
    w("flip bit 1 of x: x_1 = 2x shifts by 4*1 = 0 mod 2, digit 1 is always 0: rank 2 at every n\n")
    try:
        M42.decode([1, 0, 0]); w("decode on M_4/2: no error (unexpected)\n")
    except ValueError as ex:
        w(f"decode on M_4/2 refused: {ex}\n")
    w("\n== P0.1 metric: strong triangle inequality and shift stretch factor, random triples\n")
    for R in RINGS:
        base = Fraction(R.q, R.p) if R.p != R.q else None
        viol = 0; lip_bad = 0; N = 60
        for _ in range(3000):
            a, b, c = (rng.randrange(1 << 200) for _ in range(3))
            # make some close pairs
            b = a + rng.randrange(1 << 40) * (R.q ** rng.randrange(0, 20)) if rng.random() < 0.5 else b
            c = b + rng.randrange(1 << 40) * (R.q ** rng.randrange(0, 20)) if rng.random() < 0.5 else c
            A, B, C = (R.encode(z, N) for z in (a, b, c))
            v = lambda X, Y: next((i for i in range(N) if X[i] != Y[i]), N)
            d = lambda X, Y: base ** v(X, Y)
            if d(A, C) > max(d(A, B), d(B, C)): viol += 1
            vab = v(A, B)
            if 1 <= vab < N - 1:
                if d(A[1:], B[1:]) != Fraction(R.p, R.q) * d(A, B): lip_bad += 1
        w(f"{R.name}: base q/p = {base}, strong-triangle violations {viol}/3000, "
          f"shift stretch != p/q on v>=1 pairs: {lip_bad}\n")


# ---------------------------------------------------------------- E1
def E1(out):
    w = out.write
    w("== E1.1 skew expansions of n in [-20, 20], 32 digits (digits of q > 2 rings written in base q)\n")
    for R in RINGS + [M98c]:
        w(f"\n-- {R.name}\n")
        for n in range(-20, 21):
            ds = R.encode(n, 32)
            orb = R.orbit(n, 40)
            # detect eventual period on the integer orbit
            seen = {}; per = None
            for i, z in enumerate(orb):
                if z in seen: per = (seen[z], i - seen[z]); break
                seen[z] = i
            tag = f"preperiod {per[0]}, period {per[1]}" if per else "aperiodic (orbit grows)"
            w(f"{n:4d}: {''.join(map(str, ds))}   [{tag}]\n")
    w("\n== E1.2 ring axioms transported (random checks, 64 digits)\n")
    rng = random.Random(1)
    for R in RINGS:
        N = 64; M = R.q ** N; f = 0
        enc = lambda z: tuple(R.encode(z, N)); dec = lambda X: R.decode(list(X))
        add = lambda X, Y: enc(dec(X) + dec(Y)); mul = lambda X, Y: enc(dec(X) * dec(Y))
        zero, one = enc(0), enc(1)
        iso_bad = lip_bad = 0
        for _ in range(400):
            X, Y, Z = (enc(rng.randrange(M)) for _ in range(3))
            if add(X, Y) != add(Y, X) or mul(X, Y) != mul(Y, X): f += 1
            if add(add(X, Y), Z) != add(X, add(Y, Z)): f += 1
            if mul(X, add(Y, Z)) != add(mul(X, Y), mul(X, Z)): f += 1
            if add(X, zero) != X or mul(X, one) != X: f += 1
            # translation isometry and multiplication non-stretching
            Y2 = enc((dec(X) + rng.randrange(1 << 30) * R.q ** rng.randrange(1, 30)) % M)
            v = lambda A, B: next((i for i in range(N) if A[i] != B[i]), N)
            if v(add(X, Z), add(Y2, Z)) != v(X, Y2): iso_bad += 1
            if v(mul(X, Z), mul(Y2, Z)) < v(X, Y2): lip_bad += 1
        w(f"{R.name}: 0_M = {''.join(map(str, zero[:16]))}..., 1_M = {''.join(map(str, one[:16]))}..., "
          f"axiom failures {f}/1600, translation non-isometric {iso_bad}/400, mult expanding {lip_bad}/400\n")
    w("\n== E1.3 shift-addition clash: c(x,y) = S(x+y) - S(x) - S(y), carry table and range over all residues\n")
    for R in [M32, M98, M54, M98c]:
        tab = {}
        for r in range(R.q):
            for s in range(R.q):
                c = Fraction(R.e[(r + s) % R.q] - R.e[r] - R.e[s], R.q)
                tab[(r, s)] = c
        # verify on integers
        bad = 0
        for _ in range(20000):
            x, y = rng.randrange(-10 ** 30, 10 ** 30), rng.randrange(-10 ** 30, 10 ** 30)
            if R.step(x + y)[1] - R.step(x)[1] - R.step(y)[1] != tab[(x % R.q, y % R.q)]: bad += 1
        vals = sorted(set(tab.values()))
        w(f"{R.name}: carry values {[str(v) for v in vals]}, identity failures {bad}/20000\n")
        for c in vals:
            w(f"   T(c = {c}) = {''.join(map(str, R.encode(int(c), 24)))}...\n")
    # variable slope: unbounded
    w(f"{COL.name}: S(x+y) - S(x) - S(y) = 0 (even,even); x (x even, y odd); y (x odd, y even); -(x+y)-1 (odd,odd)\n")
    bad = 0
    for _ in range(20000):
        x, y = rng.randrange(-10 ** 30, 10 ** 30), rng.randrange(-10 ** 30, 10 ** 30)
        c = COL.step(x + y)[1] - COL.step(x)[1] - COL.step(y)[1]
        px, py = x & 1, y & 1
        pred = 0 if (px, py) == (0, 0) else x if (px, py) == (0, 1) else y if (px, py) == (1, 0) else -(x + y) - 1
        if c != pred: bad += 1
    w(f"   identity failures {bad}/20000 (the carry is the size of the inputs: no finite carry table)\n")

    w("\n== E1.4 carry cascade: how many of the first 64 digits change when the carry T(c) is added\n")
    w("ring | c | mean digits changed / 64 | mean first-difference index | mean last-difference index | Z_2 analogue\n")
    for R in [M32, M98, M54]:
        cs = sorted(set(Fraction(R.e[(r + s) % R.q] - R.e[r] - R.e[s], R.q) for r in range(R.q) for s in range(R.q)))
        for c in cs:
            if c == 0: continue
            ch = fi = la = 0; K = 2000
            for _ in range(K):
                z = rng.randrange(1 << 400)
                A, B = R.encode(z, 64), R.encode(z + int(c), 64)
                diff = [i for i in range(64) if A[i] != B[i]]
                ch += len(diff); fi += diff[0] if diff else 64; la += diff[-1] if diff else -1
            # Z_2 (or Z_q) analogue: plain base-q digits of z vs z + c
            ch2 = 0
            for _ in range(K):
                z = rng.randrange(1 << 400)
                A = [(z >> (R.a * i)) % R.q for i in range(64)]; zz = z + int(c)
                B = [(zz >> (R.a * i)) % R.q for i in range(64)]
                ch2 += sum(1 for i in range(64) if A[i] != B[i])
            w(f"{R.name} | {c} | {ch/K:.2f} | {fi/K:.2f} | {la/K:.2f} | plain base-{R.q}: {ch2/K:.2f}\n")

    w("\n== E1.5 influence of digit j of xi on digit k of xi (+) eta: P(digit k changes | digit j re-drawn)\n")
    for R in [M32, COL, M98]:
        N = 24; K = 3000; inf = np.zeros((N, N))
        infZ = np.zeros((N, N))
        for _ in range(K):
            x, y = rng.randrange(R.q ** N), rng.randrange(R.q ** N)
            X = R.encode(x, N); Y = R.encode(y, N)
            S0 = R.encode(R.decode(X) + R.decode(Y), N)
            Zx = [(x >> (R.a * i)) % R.q for i in range(N)]
            s0 = x + y
            for j in (0, 4, 8, 12):
                X2 = list(X); X2[j] = (X2[j] + rng.randrange(1, R.q)) % R.q
                S1 = R.encode(R.decode(X2) + R.decode(Y), N)
                for k in range(N): inf[j, k] += S0[k] != S1[k]
                x2 = x + (((Zx[j] + rng.randrange(1, R.q)) % R.q) - Zx[j]) * R.q ** j
                s1 = x2 + y
                for k in range(N): infZ[j, k] += ((s0 >> (R.a * k)) % R.q) != ((s1 >> (R.a * k)) % R.q)
        inf /= K; infZ /= K
        w(f"-- {R.name} (skew chart)   vs   plain base-{R.q} chart\n")
        for j in (0, 4, 8, 12):
            ks = [j, j + 1, j + 2, j + 4, j + 8, min(j + 11, N - 1)]
            w(f"  j={j:2d}: " + "  ".join(f"k={k}: {inf[j,k]:.3f}/{infZ[j,k]:.3f}" for k in ks) + "\n")


# ---------------------------------------------------------------- E2
def z_prefix_counts(nmax, strict):
    """Words w in {0,1}^n with every tail of w0^inf having sum_s w_{t+s}(2/3)^s <= 3/2 (or < 3/2).
    Build words backwards: prepending d gives new head tail r' = d + (2/3) r; old tails unchanged."""
    lim = Fraction(3, 2)
    ok = (lambda r: r < lim) if strict else (lambda r: r <= lim)
    states = {Fraction(0): 1}; counts = []
    for n in range(1, nmax + 1):
        new = {}
        for r, c in states.items():
            for d in (0, 1):
                r2 = d + Fraction(2, 3) * r
                if ok(r2): new[r2] = new.get(r2, 0) + c
        states = new; counts.append(sum(states.values()))
    return counts

def cone_counts(nmax, m=3):
    """parity prefixes of length n with m^U_t >= 2^t for every t <= n."""
    dist = {0: 1}; counts = []
    for t in range(1, nmax + 1):
        new = {}
        for U, c in dist.items():
            for d in (0, 1):
                U2 = U + d
                if m ** U2 >= 2 ** t: new[U2] = new.get(U2, 0) + c
        dist = new; counts.append(sum(dist.values()))
    return counts

def least_positive_entries(R, allowed, nmax):
    """least positive integer whose first n skew digits all lie in `allowed`, for n <= nmax.
    Level-by-level residues: a residue r mod q^n with allowed prefix lifts to r + j q^n."""
    res = np.array([r for r in range(R.q) if r in allowed], dtype=np.int64)
    out = []
    for n in range(1, nmax + 1):
        if n > 1:
            Mprev = R.q ** (n - 1)
            cand = (res[None, :] + np.arange(R.q, dtype=np.int64)[:, None] * Mprev).ravel()
            z = cand.copy()
            for _ in range(n - 1):
                d = z % R.q
                z = (R.p * z + np.array(R.e, dtype=np.int64)[d]) // R.q
            keep = np.isin(z % R.q, list(allowed))
            res = cand[keep]
        M = R.q ** n
        pos = np.where(res > 0, res, M)
        out.append((n, len(res), int(pos.min())))
    return out

def E2(out):
    w = out.write
    w("== E2.1 prefix counts of the target subshifts and their uniform 2-adic mass\n")
    zc = z_prefix_counts(26, False); zs = z_prefix_counts(26, True)
    cc = cone_counts(400)
    w("n | C_8/9 (2^n of 8^n) | C_4/5 (2^n of 4^n) | Zbar_3/2 (<=) | Z_3/2 (<) | Cone_3x+1\n")
    for n in list(range(1, 27)):
        w(f"{n} | 2^{n} mass {(1/4)**n:.3g} | 2^{n} mass {(1/2)**n:.3g} | {zc[n-1]} mass {zc[n-1]/2**n:.3g} | "
          f"{zs[n-1]} | {cc[n-1]} mass {cc[n-1]/2**n:.3g}\n")
    for n in (50, 100, 200, 400):
        w(f"Cone_3x+1 n={n}: count {cc[n-1]}, mass {cc[n-1]/2**n:.4g}, per-step growth {(cc[n-1]/cc[n-2]):.5f}\n")
    w(f"Zbar growth ratio at n=26: {zc[25]/zc[24]:.5f}; strict growth {zs[25]/zs[24]:.5f}\n")
    w("\n== E2.2 the strict set Z_3/2 (<) is not closed: the greedy expansion of 3/2\n")
    r = Fraction(3, 2); g = []; tails_ok = True
    for i in range(60):
        d = 1 if r >= 1 else 0; g.append(d); r = (r - d) * Fraction(3, 2)
    def tails(word):
        T = []
        for t in range(len(word)):
            T.append(sum(Fraction(word[t + s]) * Fraction(2, 3) ** s for s in range(len(word) - t)))
        return T
    w(f"greedy word of 3/2: {''.join(map(str, g))}\n")
    for L in (10, 20, 40, 60):
        T = tails(g[:L])
        w(f"truncation to {L} digits (then zeros): max tail {float(max(T)):.12f}, tail_0 = 3/2 - {float(Fraction(3,2)-T[0]):.3e}, all < 3/2: {all(x < Fraction(3,2) for x in T)}\n")
    w("each truncation lies in the strict set; they converge to the greedy word, whose tail_0 is exactly 3/2\n")
    w("(the remainder recursion r -> (3/2)(r - d) keeps every later tail <= 3/4 or < 3/2, so the limit lies in the closed set only).\n")

    w("\n== E2.3 least positive integer whose first n digits sit inside the target (density, made concrete)\n")
    for R, allowed, nmax, nm in [(M98, {3, 7}, 18, "C_8/9 in M_9/8 relay"), (M54, {1, 3}, 22, "C_4/5 in M_5/4")]:
        w(f"-- {nm}\n")
        for n, cnt, least in least_positive_entries(R, allowed, nmax):
            w(f"n={n}: {cnt} residues (= 2^n: {cnt == 2**n}), least positive entry {least}, "
              f"log_q(least)/n = {np.log(least)/np.log(R.q)/n:.3f}, least/4^n or 2^n = {least/((R.q//2)**n):.3f}\n")
    # Z_3/2 and cone: backward enumeration of allowed words, decode, min positive
    w("-- Zbar_3/2 in M_3/2^+ (closed version) and Cone in M_3x+1: least positive entry by exhaustive word decode\n")
    for n in range(4, 25, 2):
        words = []
        def rec(word, rr):
            if len(word) == n: words.append(word[::-1]); return
            for d in (0, 1):
                r2 = d + Fraction(2, 3) * rr
                if r2 <= Fraction(3, 2): rec(word + [d], r2)
        rec([], Fraction(0))
        D = np.array(words, dtype=np.int64).T
        xs = np_decode(M32, D); xs = np.where(xs > 0, xs, 2 ** n)
        cw = []
        def rc(word, U):
            t = len(word)
            if t == n: cw.append(word); return
            for d in (0, 1):
                if 3 ** (U + d) >= 2 ** (t + 1): rc(word + [d], U + d)
        rc([], 0)
        D2 = np.array(cw, dtype=np.int64).T
        x2 = np_decode(COL, D2); x2 = np.where(x2 > 1, x2, x2 + 2 ** n)
        w(f"n={n}: Zbar words {len(words)}, least positive {int(xs.min())}  |  cone words {len(cw)}, least x>=2 {int(x2.min())}\n")

    w("\n== E2.4 how far do positive integers actually run inside each target (all x <= X)\n")
    X = 2_000_000
    for R, allowed, nm in [(M98, {3, 7}, "C_8/9 relay"), (M54, {1, 3}, "C_4/5")]:
        xs = np.arange(1, X + 1, dtype=np.int64); run = np.zeros(X, dtype=np.int64); alive = np.ones(X, bool)
        x = xs.copy(); obj = object
        # exact big ints needed once x grows: use python ints for survivors only
        surv = []
        for t in range(20):
            d = x % R.q
            ok = np.isin(d, list(allowed)) & alive
            run += ok; alive = ok
            e = np.array(R.e, dtype=np.int64)[d]
            x = (R.p * x + e) // R.q
        idx = np.nonzero(alive)[0]
        best = run.copy()
        for i in idx:
            z = int(x[i]); k = 20
            while z % R.q in allowed: z = R.step(z)[1]; k += 1
            best[i] = k
        hist = np.bincount(best)
        rec = []; m = -1
        for i in range(X):
            if best[i] > m: m = best[i]; rec.append((i + 1, int(best[i])))
        w(f"-- {nm}, x in [1, {X}]: run-length histogram {hist.tolist()}\n   record ladder {rec}\n")
    # half tube: tail condition along ceil orbit, and cone along T
    for nm in ("Zbar_3/2 (<=)", "Cone_3x+1"):
        recs = []; m = -1; hist = {}
        for x0 in range(1, X + 1):
            if nm.startswith("Z"):
                # run until first t where w0^inf tail would exceed: check forward with prefix: maintain
                # exact condition via 321's interval engine is heavier; here: longest n with prefix in closed set
                z = x0; word = []
                while True:
                    d, z = M32.step(z); word.append(d)
                    # every tail of word0^inf <= 3/2: add (2/3)^(n-1-t) d to each tail
                    if len(word) == 1: tl = []
                    n_ = len(word)
                    tl = [x_ + d * Fraction(2, 3) ** (n_ - 1 - i) for i, x_ in enumerate(tl)] + [Fraction(d)]
                    okp = max(tl) <= Fraction(3, 2)
                    if not okp: L = len(word) - 1; break
                    if len(word) > 200: L = 200; break
            else:
                z = x0; P3 = 1; P2 = 1; t = 0
                while True:
                    d, z = COL.step(z); t += 1; P2 <<= 1
                    if d: P3 *= 3
                    if P3 < P2: L = t - 1; break
                    if t > 2000: L = 2000; break
            hist[L] = hist.get(L, 0) + 1
            if L > m: m = L; recs.append((x0, L))
            if nm.startswith("Z") and x0 >= 200000: break
        w(f"-- {nm}, x in [1, {x0}]: prefix-length histogram {sorted(hist.items())}\n   record ladder {recs}\n")


# ---------------------------------------------------------------- controls
def CTRL(out):
    w = out.write
    w("== C1 commensurable p/q = 4/2: see P0 (2^n -> 2 prefixes, decode refused)\n")
    for e1 in (0, 2, 4):
        R = SkewAdicRing(f"M_4/2, e(1)={e1}", 4, 2, {0: 0, 1: e1})
        cnt = len({tuple(R.encode(x, 10)) for x in range(1 << 10)})
        w(f"{R.name}: axiom {R.axiom}, distinct 10-digit prefixes over 2^10 residues: {cnt}\n")
    w("\n== C2 the critical 3/2 odd relay u -> (3u -+ 1)/2 (keep odd) is M_3/2^+ in disguise\n")
    bad = 0
    for u in range(-9999, 10000, 2):
        R_ = (3 * u - 1) // 2 if u % 4 == 1 else (3 * u + 1) // 2
        assert R_ % 2 == 1
        wv = (u - 1) // 2; w2 = (R_ - 1) // 2
        if w2 != M32.step(wv)[1]: bad += 1
    w(f"w = (u-1)/2 satisfies w' = ceil(3w/2) for all odd |u| < 10^4: mismatches {bad}\n")
    w("so the relay's target subshift is ALL of M_3/2^+ (both lifts kept, no slivering): every odd integer survives.\n")
    w("contrast: the all-ones subshift of M_3/2^+ itself is the single point T(-1), since x_t + 1 = (3/2)^t (x_0 + 1)\n")
    ok = all(M32.orbit(x, 12)[12] + 1 == (3 ** 12) * (x + 1) // (2 ** 12) for x in [2 ** 12 * k - 1 for k in range(-50, 50)])
    w(f"   check x = 2^12 k - 1: 12 ones then x_12 + 1 = 3^12 k: {ok}\n")
    w("\n== C3 negative ghosts and the polynomial family -5 + 8^K t\n")
    for R in [M98, M98c, M32, COL, M54]:
        for g in (-1, -3, -5, -9):
            orb = R.orbit(g, 12)
            w(f"{R.name}: T({g}) = {''.join(map(str, R.encode(g, 24)))}..., orbit {orb[:8]}\n")
    w("\n-- -5 + 8^K t in M_9/8 relay: number of leading {3,7} digits (it shares K digits with the ghost 3^inf)\n")
    for K in (2, 4, 8, 16, 32):
        lens = []
        for t in range(1, 41):
            z = -5 + 8 ** K * t; L = 0
            while z % 8 in (3, 7): z = M98.step(z)[1]; L += 1
            lens.append(L)
        w(f"K={K}: t=1..40 runs {lens}; extra beyond K: mean {np.mean(lens) - K:.2f}; d(T(x), T(-5)) = (8/9)^{K} = {(8/9)**K:.3e}\n")
    w("x_K = -5 + 9^K t exactly (PROVED: each L step sends -5 + 8^j s to -5 + 9 * 8^(j-1) s)\n")
    ok = all(M98.orbit(-5 + 8 ** K * t, K)[K] == -5 + 9 ** K * t for K in range(1, 20) for t in range(1, 30))
    w(f"   checked K<20, t<30: {ok}\n")
    w("\n== C4 5x+1 parity ring: same bijection, positive cycles 13 and 17\n")
    for x in (13, 17, 7, 1):
        ds = COL5.encode(x, 28); orb = COL5.orbit(x, 10)
        U = 0; life = None
        for t, d in enumerate(COL5.encode(x, 400), 1):
            U += d
            if life is None and 5 ** U < 2 ** t: life = t
        w(f"T5({x}) = {''.join(map(str, ds))}..., orbit {orb}, leaves the 5-cone 5^U >= 2^t at step {life}\n")
    w("13 and 17 are positive integers that are periodic points of the shift on M_5x+1: the ring, the shift and the\n"
      "ultrametric are built exactly as for 3x+1, so no argument made only of those three pieces can forbid positive\n"
      "periodic points in M_3x+1.  x = 7 stays in the 5-cone for 400 steps (it diverges): positive integers do live in\n"
      "the 5x+1 cone subshift.\n")


if __name__ == "__main__":
    mode, path = sys.argv[1], sys.argv[2]
    with open(path, "w") as f:
        {"P0": P0, "E1": E1, "E2": E2, "CTRL": CTRL}[mode](f)
