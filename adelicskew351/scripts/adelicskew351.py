#!/usr/bin/env python3
"""Build 351: the product space A_{p/q} = M_hat_{p/q} x R with the diagonal iota(n) = (T(n), n).

usage: python3 -I adelicskew351.py MODE OUT      MODE in P0 E1 E2 CTRL
All decisions are exact integer / Fraction arithmetic. Floats only in printed ratios and in the
E2 discrepancy scan (its argmax is then re-checked exactly).
"""
import sys, random, math, importlib.util
from fractions import Fraction as F

spec = importlib.util.spec_from_file_location("sk", "/mnt/project-files/skewadic347/scripts/skewadic347.py")
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
M32, M98, M42, COL5 = sk.M32, sk.M98, sk.SkewAdicRing("M_4/2", 4, 2, {0: 0, 1: 0}), sk.COL5
OUTF = None
def fl():
    if OUTF: OUTF.flush()

# ---------------------------------------------------------------- half-tube prefix rule
def tails_ok(word):
    """every tail of word + 0^inf has value sum w_(t+s) (2/3)^s < 3/2 (strict). Exact."""
    r = F(0)
    for d in reversed(word):
        r = d + F(2, 3) * r
        if r >= F(3, 2): return False
    return True

def halftube_residues(nmax):
    """R[n] = set of residues x mod 2^n whose M_3/2^+ word of length n obeys the prefix rule."""
    states = [(0, 0, [])]; P = 1; R = {0: {0}}
    for n in range(1, nmax + 1):
        L = n - 1; new = []
        for C, x, A in states:
            for d in (0, 1):
                b = (d - C) % 2; v = C + P * b
                A2 = [3 * a + d * (1 << (L - t)) for t, a in enumerate(A)] + [d]
                if all(2 * a < 3 ** (n - t) for t, a in enumerate(A2)):
                    new.append(((3 * v + d) // 2, x + (b << L), A2))
        states = new; P *= 3
        R[n] = {x for _, x, _ in states}
    return R

# ---------------------------------------------------------------- P0
def P0(out):
    w = out.write; rng = random.Random(351)
    w("== P0.1 cylinder counting: #{m in [A,B] : T(m)|_n = w} vs the single residue class r_w mod q^n\n")
    for R, nmax, legal in ((M32, 14, None), (M98, 5, (3, 7))):
        Q = R.q; bad_exact = bad_bound = 0; maxcount = 0
        for _ in range(1000):
            n = rng.randint(1, nmax)
            wd = [rng.choice(legal) if legal and rng.random() < 0.5 else rng.randrange(Q) for _ in range(n)]
            rw = R.decode(wd) % Q ** n
            assert R.encode(rw, n) == wd
            A = rng.randint(-10 ** 5, 10 ** 5); B = A + rng.randint(0, 3 * Q ** n + 50)
            cnt = sum(1 for m in range(A, B + 1) if R.encode(m, n) == wd)
            pred = (B - rw) // Q ** n - (A - 1 - rw) // Q ** n
            if cnt != pred: bad_exact += 1
            if not ((B - A) // Q ** n <= cnt <= (B - A) // Q ** n + 1): bad_bound += 1
            maxcount = max(maxcount, cnt)
        w(f"{R.name}: 1000 random boxes Cyl(w) x [A,B], n <= {nmax}: count != residue-class count: {bad_exact}; "
          f"outside [floor((B-A)/q^n), floor((B-A)/q^n)+1]: {bad_bound}\n")
    fl()
    w("\n== P0.2 translation x -> x+n carried to the skew side is an isometry (permutes depth-k cylinders)\n")
    for R, K in ((M32, 12), (M98, 4)):
        Q = R.q; bad_wd = bad_bij = 0
        for _ in range(200):
            n = rng.randint(-10 ** 6, 10 ** 6); k = rng.randint(1, K)
            img = {}
            for r in range(Q ** k):
                src = tuple(R.encode(r, k))
                # well-definedness: two lifts of the same prefix must map to the same image prefix
                for lift in (r, r + Q ** k * rng.randint(1, 10 ** 4)):
                    im = tuple(R.encode(lift + n, k))
                    if img.setdefault(src, im) != im: bad_wd += 1
            if len(set(img.values())) != Q ** k: bad_bij += 1
        w(f"{R.name}: 200 random (n, k): image prefix depends on more than the source prefix: {bad_wd}; "
          f"not a bijection of the q^k cylinders: {bad_bij}\n")
    w("so each translation moves every depth-k cylinder onto a depth-k cylinder: it preserves the uniform 2-adic mass.\n")
    fl()
    w("\n== P0.3 fundamental domain M_hat x [0,1): every point has exactly one translate in it\n")
    bad = 0
    for _ in range(1000):
        y = F(rng.randint(-10 ** 9, 10 ** 9), rng.randint(1, 1000)); n = math.floor(y)
        if not (0 <= y - n < 1) or (0 <= y - (n + 1) < 1) or (0 <= y - (n - 1) < 1): bad += 1
    w(f"1000 random real coordinates: translate count != 1: {bad}  (volume = 1 x 1 = 1)\n")
    w("discreteness: two lattice points (T(m), m), (T(m'), m') have real distance |m - m'| >= 1 whenever m != m'.\n")


# ---------------------------------------------------------------- E1
def word32(x, n):
    return M32.encode(x, n)

def ghost(word, p=3, q=2):
    n = len(word)
    C = sum(word[t] * p ** (n - 1 - t) * q ** t for t in range(n))
    return F(-C, p ** n - q ** n), C

def v2(z):
    z = abs(z); k = 0
    while z % 2 == 0: z //= 2; k += 1
    return k

def E1(out):
    w = out.write
    if len(sys.argv) > 3 and sys.argv[3] == "only4": return E1_4(out)
    champs = [4, 53, 149, 8101, 690773, 9547742, 13272845, 60983717, 396683704, 5328275054]
    w("== E1.1 the identities, exact, on the half-tube champions (M_3/2^+: x_(t+1) = (3 x_t + eps_t)/2)\n")
    w("   3^n x_0 + C_W = 2^n x_n,  g_n = -C_W/(3^n - 2^n),  3^n (x_0 - g_n) = 2^n (x_n - g_n)\n")
    bad = 0
    for k0 in champs:
        for n in range(1, 101):
            wd = word32(k0, n); g, C = ghost(wd); xn = M32.orbit(k0, n)[n]
            if 3 ** n * k0 + C != 2 ** n * xn: bad += 1
            if 3 ** n * (k0 - g) != 2 ** n * (xn - g): bad += 1
            if (3 ** n - 2 ** n) * k0 + C != 2 ** n * (xn - k0): bad += 1
            r = k0 - g
            if v2(r.numerator) - v2(r.denominator) < n: bad += 1
    w(f"failures over 10 champions x n = 1..100 (four identities each): {bad}\n")
    w("the brief's (3^n - 2^n) x_0 + C_W = 2^n x_n is off by one term: the right left side gives 2^n (x_n - x_0).\n\n")
    fl()
    w("== E1.2 where do the ghosts go in the real line?  G = lim g_n = -(1/3) sum eps_t (2/3)^t\n")
    w(f"{'k0':>11} {'g_20':>12} {'g_60':>12} {'G (n=400)':>12} {'x0 - G':>16} {'min_n |x0-g_n|':>15}\n")
    for k0 in champs:
        G, _ = ghost(word32(k0, 400))
        g20, _ = ghost(word32(k0, 20)); g60, _ = ghost(word32(k0, 60))
        mind = min(abs(k0 - ghost(word32(k0, n))[0]) for n in range(1, 101))
        w(f"{k0:>11} {float(g20):>12.8f} {float(g60):>12.8f} {float(G):>12.8f} {float(k0 - G):>16.6f} {float(mind):>15.6f}\n")
    w("every ghost is <= 0, so the real distance |x_0 - g_n| >= x_0 >= 1 for every n: real approximation never starts.\n\n")
    fl()
    w("== E1.3 approximation exponent of the ghost sequence toward its own real limit G (the half-tube twin of 304)\n")
    w("   mu_n = -log|g_n - G| / log(denominator bound 3^n - 2^n); prediction log(3/2)/log 3 = %.5f\n" % (math.log(1.5) / math.log(3)))
    for k0 in (690773, 9547742, 5328275054):
        G, _ = ghost(word32(k0, 600)); row = []
        for n in (10, 20, 40, 80, 160, 320):
            g, _ = ghost(word32(k0, n)); d = abs(g - G)
            if d == 0: row.append(f"n={n}: exact"); continue
            ld = math.log(d.numerator) - math.log(d.denominator)
            row.append(f"n={n}: {-ld / math.log(3 ** n - 2 ** n):.4f}")
        w(f"k0 = {k0}: " + ", ".join(row) + "\n")
    w("(the 9/8 relay version: log(9/8)/log 9 = %.4f, which is 304's 0.054)\n\n" % (math.log(9 / 8) / math.log(9)))
    fl()
    E1_4(out)

def E1_4(out):
    w = out.write
    champs = [4, 53, 149, 8101, 690773, 9547742, 13272845, 60983717, 396683704, 5328275054]
    w("== E1.4 the adelic product on r = x_0 - g_n: |r|_inf * |r|_2 * den(r) = odd part of |num(r)| >= 1, for EVERY integer\n")
    rows = []
    for name, step, x0s, P_of in (
            ("half tube M_3/2^+", lambda z: ((3 * z + (z & 1)) // 2, z & 1), champs[:6] + [2, 3, 5, 6], None),
            ("C2 odd relay (3u -+ 1)/2", None, [3, 5, 7, 99, 12345], None),
            ("5x+1 parity chart", None, [13, 17, 7, 9, 11], None)):
        worst = None; fails = 0; tot = 0; cyc = 0
        for x0 in x0s:
            for n in range(1, 61):
                if name.startswith("half"):
                    wd = word32(x0, n); g, C = ghost(wd); xn = M32.orbit(x0, n)[n]; Pn, Qn = 3 ** n, 2 ** n
                elif name.startswith("C2"):
                    z = x0; a = F(1); b = F(0)  # x_n = a x0 + b along the word
                    for _ in range(n):
                        if z % 4 == 1: z = (3 * z - 1) // 2; a, b = a * F(3, 2), b * F(3, 2) - F(1, 2)
                        else: z = (3 * z + 1) // 2; a, b = a * F(3, 2), b * F(3, 2) + F(1, 2)
                    xn = z; g = b / (1 - a); Pn, Qn = 3 ** n, 2 ** n
                else:
                    z = x0; a = F(1); b = F(0)
                    for _ in range(n):
                        if z & 1: z = (5 * z + 1) // 2; a, b = a * F(5, 2), b * F(5, 2) + F(1, 2)
                        else: z //= 2; a, b = a / 2, b / 2
                    xn = z; g = b / (1 - a) if a != 1 else None
                    if g is None: continue
                    Pn, Qn = a.numerator, a.denominator
                tot += 1
                r = x0 - g
                if Pn * (x0 - g) != Qn * (xn - g): fails += 1
                if r == 0:
                    cyc += 1; continue  # x0 is itself the periodic point of its word (a true cycle)
                odd = abs(r.numerator) >> v2(r.numerator)
                prod = abs(r) * F(1, 2 ** v2(r.numerator)) * r.denominator
                if prod != odd or prod < 1: fails += 1
        w(f"{name}: {tot} (x0, n) pairs; failures of P(x0-g) = Q(x_n-g) or of the product identity: {fails}; x0 = its own ghost (true cycle): {cyc}\n")
    w("the inequality holds identically for survivors, non-survivors, eternal odd points and 5x+1 runaways alike.\n")


# ---------------------------------------------------------------- E2
def relay_depths(X, cap):
    """depth L(m) = number of leading M_9/8 digits in {3,7}, m = 1..X, capped at cap. numpy int64 is safe:
    m <= 2^20 grows by at most 9/8 + 9/8 per step."""
    import numpy as np
    e = np.array([M98.e[r] for r in range(8)], dtype=np.int64)
    z = np.arange(1, X + 1, dtype=np.int64); L = np.zeros(X, dtype=np.int64); alive = np.ones(X, dtype=bool)
    for t in range(cap):
        d = z % 8; ok = alive & ((d == 3) | (d == 7))
        L[ok] += 1; alive = ok
        z = (9 * z + e[d]) // 8
    return L

def E2(out):
    import numpy as np
    w = out.write; X = 1 << 20; NMAX = 24
    w("== E2.1 tube volume V_n(X) = mu(D|_n) (X - 1) vs lattice count N_n(X) = #{1 <= m <= X : T(m)|_n in D|_n}\n")
    # half tube
    Rh = halftube_residues(NMAX)
    ms = np.arange(1, X + 1, dtype=np.int64)
    Lh = np.zeros(X, dtype=np.int64)
    for n in range(1, NMAX + 1):
        res = np.array(sorted(Rh[n]), dtype=np.int64)
        inset = np.isin(ms & ((1 << n) - 1), res)
        Lh[inset] = n  # sets are nested (prefix-closed), so the last n that hits is the depth
    Lr = relay_depths(X, NMAX)
    for name, L, sizes, Q in (("9/8 relay {3,7}", Lr, [2 ** n for n in range(NMAX + 1)], 8),
                              ("3/2 half tube", Lh, [len(Rh[n]) for n in range(NMAX + 1)], 2)):
        w(f"\n-- {name}\n")
        w(f"{'n':>3} {'|D_n|':>9} {'mu(D_n)':>11} {'V_n(2^20)':>12} {'N_n(2^20)':>10} {'max_X |N-V|':>12} {'at X':>9} {'|D_n| bound':>11} {'exact recheck':>13}\n")
        for n in range(1, NMAX + 1):
            mu = F(sizes[n], Q ** n)
            ind = (L >= n).astype(np.int64)
            Ncum = np.cumsum(ind)
            V = float(mu) * (ms - 1).astype(np.float64)
            diff = np.abs(Ncum - V); i = int(np.argmax(diff))
            Xs = i + 1; Nex = int(Ncum[i]); disc = abs(Nex - mu * (Xs - 1))
            okb = disc <= sizes[n]
            w(f"{n:>3} {sizes[n]:>9} {float(mu):>11.3e} {float(mu * (X - 1)):>12.4f} {int(Ncum[-1]):>10} {float(disc):>12.4f} {Xs:>9} {sizes[n]:>11} {'ok' if okb else 'FAIL':>13}\n")
            fl()
        w(f"deepest survivor among m <= 2^20: depth {int(L.max())} (m = {int(np.argmax(L)) + 1}; capped at {NMAX})\n")
    fl()
    w("\n== E2.2 volume crossover vs deepest lattice survivor, X = 2^k\n")
    w(f"{'k':>3} {'relay n_V':>9} {'relay n_N':>9} {'half n_V':>9} {'half n_N':>9}\n")
    for k in range(4, 21):
        Xk = 1 << k; row = []
        for L, sizes, Q in ((Lr, [2 ** n for n in range(NMAX + 1)], 8), (Lh, [len(Rh[n]) for n in range(NMAX + 1)], 2)):
            nV = next((n for n in range(1, NMAX + 1) if F(sizes[n], Q ** n) * (Xk - 1) < 1), None)
            nN = int(L[:Xk].max())
            row += [nV, nN]
        w(f"{k:>3} {str(row[0]):>9} {row[1]:>9} {str(row[2]):>9} {row[3]:>9}\n")
    w("n_V = first depth where the tube volume over [1, X] drops below 1; n_N = deepest integer survivor in [1, X].\n")


# ---------------------------------------------------------------- E2h: half tube to full depth
def halftube_counts(nmax):
    """S(n) = number of legal half-tube words of length n, exact, by the backward recursion
    r <- d + (2/3) r < 3/2 kept as integers N_k = r_k 3^(k-1): N_k = d 3^(k-1) + 2 N_(k-1), legal iff 2 N_k < 3^k.
    (Legal words <-> residues mod 2^n one-to-one, so S(n) = |D_n|.)  int64 is exact for k <= 39."""
    import numpy as np
    S = [1]; N = np.zeros(1, dtype=np.int64)
    for k in range(1, nmax + 1):
        p3 = 3 ** (k - 1)
        cand = np.concatenate([2 * N, 2 * N + p3])
        N = cand[2 * cand < 3 ** k]
        S.append(int(N.size))
    return S

def halftube_depths(X, cap):
    import numpy as np
    Rh = halftube_residues(20)
    ms = np.arange(1, X + 1, dtype=np.int64); L = np.zeros(X, dtype=np.int64)
    for n in range(1, 21):
        res = np.array(sorted(Rh[n]), dtype=np.int64)
        L[np.isin(ms & ((1 << n) - 1), res)] = n
    # tape exhausted at depth 20 (m < 2^20): finish the deep ones exactly
    for i in np.nonzero(L == 20)[0]:
        m = int(i) + 1; wd = M32.encode(m, cap); r_ok = 20
        for n in range(21, cap + 1):
            if tails_ok(wd[:n]): r_ok = n
            else: break
        L[i] = r_ok
    return L

def E2h(out):
    import numpy as np
    w = out.write; X = 1 << 20; NMAX = 39
    S = halftube_counts(NMAX)
    Rh = halftube_residues(24)
    w("== E2h.0 S(n) by the backward-recursion count vs the residue census (n <= 24): " +
      ("agree" if all(S[n] == len(Rh[n]) for n in range(1, 25)) else "DISAGREE") + "\n")
    w("S(n), n = 1..39: " + ", ".join(map(str, S[1:])) + "\n")
    w("S(n) / (3/2)^n at n = 10, 20, 30, 39: " + ", ".join(f"{S[n] / 1.5 ** n:.5f}" for n in (10, 20, 30, 39)) + "\n\n")
    L = halftube_depths(X, 120)
    ms = np.arange(1, X + 1, dtype=np.float64)
    w("== E2h.1 half tube, X up to 2^20, n = 1..39 (exact |D_n|)\n")
    w(f"{'n':>3} {'|D_n|':>9} {'V_n(2^20)':>12} {'N_n(2^20)':>10} {'N-V':>10} {'max_X |N-V|':>12} {'at X':>9} {'sqrt|D_n|':>9}\n")
    for n in range(1, NMAX + 1):
        mu = F(S[n], 2 ** n)
        Ncum = np.cumsum((L >= n).astype(np.int64))
        diff = np.abs(Ncum - float(mu) * (ms - 1)); i = int(np.argmax(diff))
        disc = abs(int(Ncum[i]) - mu * i)
        assert disc <= S[n]
        w(f"{n:>3} {S[n]:>9} {float(mu * (X - 1)):>12.4f} {int(Ncum[-1]):>10} {float(int(Ncum[-1]) - mu * (X - 1)):>10.3f} {float(disc):>12.4f} {i + 1:>9} {math.sqrt(S[n]):>9.1f}\n")
        fl()
    w(f"deepest survivor among m <= 2^20: depth {int(L.max())} (m = {int(np.argmax(L)) + 1})\n")
    c = S[NMAX] / 1.5 ** NMAX
    w(f"\n== E2h.2 volume crossover vs deepest survivor, X = 2^k (n_V exact for n <= 39, else from S(n) ~ {c:.5f} (3/2)^n, marked ~)\n")
    w(f"{'k':>3} {'n_V':>5} {'n_N':>5} {'n_N - n_V':>9} {'2.4094 k':>9}\n")
    for k in range(4, 21):
        Xk = 1 << k; nV = None; mark = ""
        for n in range(1, 200):
            Sn = F(S[n]) if n <= NMAX else F(c) * F(3, 2) ** n
            if Sn * (Xk - 1) < 2 ** n: nV = n; mark = "" if n <= NMAX else "~"; break
        nN = int(L[:Xk].max())
        w(f"{k:>3} {str(nV) + mark:>5} {nN:>5} {nN - nV:>9} {2.4094 * k:>9.2f}\n")

# ---------------------------------------------------------------- CTRL
def CTRL(out):
    w = out.write
    w("== C1 base 4 (4/2): the diagonal collapses onto two points of M_hat\n")
    words = {}
    for m in range(1, 4097):
        words.setdefault(tuple(M42.encode(m, 10)), []).append(m)
    w(f"distinct depth-10 cylinders hit by m = 1..4096: {len(words)} (of 4^10); sizes {[len(v) for v in words.values()]}\n")
    w("a depth-10 cylinder should hold about 4096/4^10 < 1 integers; here two cylinders hold ~2048 each: no lattice, no fundamental domain.\n")
    w("\n== C2 critical 3/2 odd relay: V_n(X) never decays (target = odd u, eternal)\n")
    for X in (100, 1000, 10000):
        Nn = []
        for n in (1, 10, 40):
            c = 0
            for u in range(1, X + 1, 2):
                z = u; ok = True
                for _ in range(n):
                    z = (3 * z - 1) // 2 if z % 4 == 1 else (3 * z + 1) // 2
                    if z % 2 == 0: ok = False; break
                c += ok
            Nn.append(c)
        w(f"X = {X}: N_n(X) for n = 1, 10, 40: {Nn};  V_n(X) = (X-1)/2 = {(X - 1) / 2}\n")
    w("\n== C3 negative ghosts sit in D x (-inf, 0]\n")
    for x in (-5, -9):
        wd = M98.encode(x, 300)
        w(f"iota({x}) in A_9/8: first 300 digits all in {{3,7}}: {set(wd) <= {3, 7}}; real coordinate {x} in [-9, -5]: {-9 <= x <= -5}\n")
    for xq in (F(-9, 19), F(0), F(-1, 2)):
        z = xq; wd = []
        for _ in range(300):
            d = z.numerator % 2; wd.append(d); z = (3 * z + d) / 2
        w(f"iota({xq}) in A_3/2^+: word {''.join(map(str, wd[:18]))}..., prefix rule holds for 300 digits: {tails_ok(wd)}; real coordinate <= 0\n")
    w("\n== C4 5x+1: cycles and runaways satisfy the same identity (E1.4), and real size never drops\n")
    for x0 in (13, 17, 7, 9):
        z = x0; mn = x0
        for _ in range(500):
            z = (5 * z + 1) // 2 if z & 1 else z // 2; mn = min(mn, z)
        w(f"5x+1 from {x0}: min over 500 steps = {mn} (never below x0: {mn >= x0})\n")


if __name__ == "__main__":
    mode, path = sys.argv[1], sys.argv[2]
    with open(path, "w") as OUTF:
        {"P0": P0, "E1": E1, "E2": E2, "E2h": E2h, "CTRL": CTRL}[mode](OUTF)
