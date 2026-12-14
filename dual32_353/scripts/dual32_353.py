#!/usr/bin/env python3
"""Build 353: the 3-adic mirror ring M_2/3 on Z_3, the shared-denominator bridge, and the 2, 6, 18, 54 odometer.

usage: python3 -I dual32_353.py MODE OUT     MODE in P0 E1 CTRL
"""
import sys, random, math, itertools, importlib.util
from fractions import Fraction as F
spec = importlib.util.spec_from_file_location("lib", "/mnt/project-files/dual32_353/scripts/dual32_lib.py")
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
OUTF = None
def fl():
    if OUTF: OUTF.flush()

R23 = lib.SubRing(2, 3, "M_2/3 on Z_3")

def trits(x, n, b=3):
    out = []
    for _ in range(n): out.append(x % b); x //= b
    return out

# ------------------------------------------------------------------ P0
def P0(out):
    w = out.write; rng = random.Random(353)
    w("== P0.1 the ring M_2/3 on Z_3\n")
    bad = 0
    for k in range(1, 11):
        seen = set(tuple(R23.encode(x, k)) for x in range(3 ** k))
        if len(seen) != 3 ** k: bad += 1
    w(f"prefix bijection Z/3^k -> {{0,1,2}}^k, exhaustive k = 1..10: failures {bad}\n")
    bad = 0
    for _ in range(5000):
        x = rng.randrange(3 ** 40); wd = R23.encode(x, 40)
        if R23.decode(wd) != x: bad += 1
    w(f"decode(encode(x)) = x mod 3^40 on 5,000 random x: failures {bad}\n")
    bad = 0; n = 40; Q = 3 ** n
    one = R23.encode(1, n); zero = [0] * n
    for _ in range(5000):
        a, b, c = (R23.encode(rng.randrange(Q), n) for _ in range(3))
        checks = [R23.add(R23.add(a, b), c) == R23.add(a, R23.add(b, c)),
                  R23.mul(R23.mul(a, b), c) == R23.mul(a, R23.mul(b, c)),
                  R23.add(a, b) == R23.add(b, a), R23.mul(a, b) == R23.mul(b, a),
                  R23.mul(a, R23.add(b, c)) == R23.add(R23.mul(a, b), R23.mul(a, c)),
                  R23.add(a, zero) == a, R23.mul(a, one) == a, R23.add(a, R23.neg(a)) == zero]
        bad += checks.count(False)
    w(f"ring axioms (assoc +, assoc x, comm +, comm x, distributive, 0, 1, negatives) on 5,000 random triples, depth 40: failures {bad}\n")
    w(f"zero = 0^inf: {zero[:6]}...; one = T(1) = {one[:12]}...\n")
    bad = 0
    for _ in range(5000):
        x = rng.randrange(-10 ** 30, 10 ** 30); t0, x1 = R23.step(x)
        if 3 * x1 != 2 * x - t0: bad += 1
    w(f"shift law [3](x) sigma(alpha) = [2](x) alpha - [tau_0], i.e. 3 x_1 = 2 x_0 - tau_0: failures {bad}/5000\n")
    bad = 0
    for _ in range(500):
        x = rng.randrange(-10 ** 12, 10 ** 12); n = 60; wd = R23.encode(x, n); xn = R23.orbit(x, n)[n]
        s = sum(F(wd[s_], 2) * F(3, 2) ** s_ for s_ in range(n)) + F(3, 2) ** n * xn
        if s != x: bad += 1
    w(f"x_0 = sum_(s<n) (tau_s/2)(3/2)^s + (3/2)^n x_n, n = 60, 500 random x: failures {bad} "
      "(the tail (3/2)^n x_n -> 0 3-adically, blows up in the reals)\n")
    fl()

    w("\n== P0.2 the complete integer theorem: {W in Z : every digit of T(W) is 0 or 1} = {0, -1}\n")
    maxratio = 0; surv = []; badbound = 0
    for W in range(-10 ** 6, 10 ** 6 + 1):
        z = W; t = 0
        while t < 200:
            d, nz = R23.step(z)
            if d == 2: break
            z = nz; t += 1
        if t == 200: surv.append(W); continue
        if W >= 1 and t > math.log(W, 1.5) + 1e-9: badbound += 1
    w(f"every W in [-10^6, 10^6]: survivors of 200 digits: {surv}; positive W dying later than log_(3/2) W: {badbound}\n")
    w("(death is always at digit 2; 0 is 0^inf and -1 is 1^inf)\n")
    fl()
    w("\n-- the same box argument for other contractive rings (p < q), digits restricted to a set D\n")
    for p, q, D in ((2, 3, {0, 1}), (3, 4, {0, 1}), (3, 4, {0, 3}), (2, 5, {0, 1}), (4, 5, {0, 1, 2}), (3, 5, {0, 2})):
        R = lib.SubRing(p, q)
        box = (q - 1) // (q - p) + 1
        surv = [W for W in range(-20000, 20001) if set(R.encode(W, 80)) <= D]
        w(f"p/q = {p}/{q}, D = {sorted(D)}: integer survivors in [-20000, 20000]: {surv}  (all orbits enter |x| <= {box})\n")
    for p, q, D in ((9, 8, None),):
        pass
    w("expansive control (p > q): the 9/8 relay keeps its question open; see 305/335. Here no box exists: |x_t| grows like (9/8)^t.\n")
    fl()

    w("\n== P0.3 periodic words in M_2/3: x(W) = -C'_W/(3^L - 2^L), C'_W = sum_j 2^(L-1-j) 3^j tau_j\n")
    bad = 0; signs = {"neg": 0, "zero": 0, "pos": 0}
    for L in range(1, 11):
        for word in itertools.product(range(3), repeat=L):
            x = lib.periodic_point(R23, list(word))
            if R23.encode(x, 3 * L) != list(word) * 3: bad += 1
            signs["neg" if x < 0 else "zero" if x == 0 else "pos"] += 1
    w(f"every word over {{0,1,2}} of length L <= 10 (88,572 words): periodic point has that word: failures {bad}; signs {signs}\n")
    w("so every periodic point of M_2/3 is <= 0: the sign law again, here with the contracting direction.\n")

# ------------------------------------------------------------------ E1
def f3_degree(vals, sets, pr):
    """polynomial degree over F_pr of a function on prod(sets) (each a list of distinct residues mod pr).
    vals: dict tuple -> value mod pr. Interpolate variable by variable through the inverse power-table matrix mod pr."""
    import numpy as np
    shape = [len(s) for s in sets]
    A = np.zeros(shape, dtype=np.int64)
    for key, v in vals.items(): A[key] = v % pr
    for ax, S in enumerate(sets):
        m = len(S)
        V = [[pow(s, e, pr) for e in range(m)] for s in S]
        Vi = matinv_mod(V, pr)
        A = np.tensordot(np.array(Vi, dtype=np.int64), A, axes=([1], [ax])) % pr
        A = np.moveaxis(A, 0, ax)
    nz = np.argwhere(A % pr != 0)
    return max((int(r.sum()) for r in nz), default=-1), A

def matinv_mod(M, pr):
    n = len(M); A = [list(r) + [int(i == j) for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        piv = next(r for r in range(c, n) if A[r][c] % pr)
        A[c], A[piv] = A[piv], A[c]
        inv = pow(A[c][c], -1, pr); A[c] = [(v * inv) % pr for v in A[c]]
        for r in range(n):
            if r != c and A[r][c] % pr:
                f = A[r][c]; A[r] = [(vr - f * vc) % pr for vr, vc in zip(A[r], A[c])]
    return [r[n:] for r in A]

def E1(out):
    w = out.write; rng = random.Random(3531)
    w("== E1.1 the shared-denominator bridge: one rational, two places, word reversed\n")
    w("   r_W = -C_W/(3^L - 2^L), C_W = sum_j 3^(L-1-j) 2^j eps_j.  Claim: ceiling-ring word of r_W in Z_2 = W^inf,\n"
      "   and M_2/3 word of the SAME r_W in Z_3 = (reverse W)^inf.\n")
    bad2 = bad3 = 0; nw = 0
    for L in range(1, 15):
        for W in itertools.product((0, 1), repeat=L):
            nw += 1
            C = sum(3 ** (L - 1 - j) * 2 ** j * W[j] for j in range(L)); r = F(-C, 3 ** L - 2 ** L)
            if lib.ceil32_word(r, 3 * L) != list(W) * 3: bad2 += 1
            if R23.encode(r, 3 * L) != list(reversed(W)) * 3: bad3 += 1
    w(f"all {nw} binary words with L <= 14: 2-adic word != W^inf: {bad2}; 3-adic word != (rev W)^inf: {bad3}\n")
    w("gcd(3^L - 2^L, 6) = 1 for every L (odd, and = -2^L mod 3): checked L <= 2000: "
      f"{all(math.gcd(3 ** L - 2 ** L, 6) == 1 for L in range(1, 2001))}\n")
    w("why: (2x - e)/3 is the inverse of x -> (3x + e)/2, so the 3-adic ring runs the ceiling map BACKWARD.\n")
    bad = 0
    for _ in range(20000):
        x = rng.randrange(-10 ** 9, 10 ** 9); d = x % 2; y = (3 * x + d) // 2
        if R23.digit(y) != d or R23.step(y)[1] != x: bad += 1
    w(f"backward check: for 20,000 integers x, y = ceil(3x/2) has M_2/3 digit = x mod 2 and steps back to x: failures {bad}\n")
    w("so: integers with an all-{0,1} M_2/3 word = integers with an infinite integer past under ceil(3x/2) = {0, -1}.\n")
    fl()

    w("\n== E1.2 the exponent odometer: n = r0 + 2 sum a_j 3^j, d_k = trit k of 2^n\n")
    for k in range(1, 9):
        period = 2 * 3 ** k; M = 3 ** (k + 1)
        # dependence only on n mod 2*3^k
        dep = all((pow(2, n, M) // 3 ** k) % 3 == (pow(2, n + period * rng.randrange(1, 10 ** 6), M) // 3 ** k) % 3
                  for n in range(0, period, max(1, period // 200)))
        words = set(tuple(trits(pow(2, n, M), k + 1)) for n in range(period))
        # children split: changing a_(k-1) by 1 adds 2*3^(k-1) to n: d_k must take 3 distinct values
        split = all(len({(pow(2, n + 2 * 3 ** (k - 1) * s, M) // 3 ** k) % 3 for s in range(3)}) == 3
                    for n in range(2 * 3 ** (k - 1)))
        w(f"k={k}: d_k depends only on n mod {period}: {dep}; n mod {period} -> (d_0..d_k) one-to-one onto units: "
          f"{len(words) == period and all(t[0] != 0 for t in words)}; every parent's 3 children get 3 different d_k: {split}\n")
    fl()
    w("\n-- polynomial degree of d_k over F_3 in the odometer digits (r0 in {0,1}; a_0..a_(k-1) in {0,1,2}); max possible 1 + 2k\n")
    for k in range(1, 9):
        M = 3 ** (k + 1); vals = {}
        for r0 in (0, 1):
            for a in itertools.product(range(3), repeat=k):
                n = r0 + 2 * sum(a[j] * 3 ** j for j in range(k))
                vals[(r0,) + a] = (pow(2, n, M) // 3 ** k) % 3
        deg, A = f3_degree(vals, [[0, 1]] + [[0, 1, 2]] * k, 3)
        # degree in the a's alone at fixed r0
        d0 = f3_degree({key[1:]: v for key, v in vals.items() if key[0] == 0}, [[0, 1, 2]] * k, 3)[0]
        w(f"k={k}: deg d_k = {deg} (max {1 + 2 * k}); at r0 = 0 (even n, the only C_3-relevant half): deg {d0} (max {2 * k})\n")
        fl()
    w("\n== E1.3 the powers-of-two census in odometer language: depth(n) = number of leading {0,1} trits of 2^n\n")
    rec = []; best = -1; cnt = {}
    for n in range(0, 60001):
        x = 1 << n; d = 0
        while x and x % 3 != 2: x //= 3; d += 1
        if x == 0: d = 10 ** 9
        if d > best and d < 10 ** 9: best = d; rec.append((n, d))
        if d >= 10 ** 9: rec.append((n, "ALL"))
    w("record depths (n, depth or ALL = every trit in {0,1}): " + ", ".join(map(str, rec)) + "\n")
    w("tree volume: residues n mod 2*3^K with d_0..d_K in {0,1}: 2^K of 2*3^K (d_0 = 1 forces n even, then 2 of 3 per level)\n")
    for K in range(1, 13):
        M = 3 ** (K + 1); c = sum(1 for n in range(2 * 3 ** K) if all(t < 2 for t in trits(pow(2, n, M), K + 1)))
        w(f"K={K:2d}: {c} (= 2^K: {c == 2 ** K})\n")
    w("expected record depth among n <= X: X (1/2)(2/3)^K = 1 -> K = log_(3/2)(X/2); X = 60000 -> %.1f\n" % (math.log(30000) / math.log(1.5)))

# ------------------------------------------------------------------ CTRL
def CTRL(out):
    w = out.write; rng = random.Random(3532)
    w("== C1 base 4 with multiplier 2 (2/4): 2 is not a unit mod 4, the chart collapses\n")
    R = lib.SubRing(2, 4)
    for k in (3, 5, 6):
        seen = set(tuple(R.encode(x, k)) for x in range(4 ** k))
        w(f"k={k}: distinct words over Z/4^k: {len(seen)} of {4 ** k}; digits used: {sorted(set(d for s in seen for d in s))}\n")
    w("\n== C2 full alphabet {0,1,2}: every integer is a survivor (no slivering)\n")
    w(f"integers in [-1000, 1000] whose 100 digits lie in {{0,1,2}}: {sum(1 for W in range(-1000, 1001) if set(R23.encode(W, 100)) <= {0, 1, 2})} of 2001\n")
    w("\n== C3a the 5-adic tower 4, 20, 100, 500: n = r0 + 4 sum a_j 5^j, d_k = digit k of 2^n in base 5\n")
    for k in range(1, 5):
        M = 5 ** (k + 1); period = 4 * 5 ** k
        dep = all((pow(2, n, M) // 5 ** k) % 5 == (pow(2, n + period * rng.randrange(1, 10 ** 5), M) // 5 ** k) % 5 for n in range(0, period, 7))
        split = all(len({(pow(2, n + 4 * 5 ** (k - 1) * s, M) // 5 ** k) % 5 for s in range(5)}) == 5 for n in range(4 * 5 ** (k - 1)))
        vals = {}
        for r0 in range(4):
            for a in itertools.product(range(5), repeat=k):
                n = r0 + 4 * sum(a[j] * 5 ** j for j in range(k))
                vals[(r0,) + a] = (pow(2, n, M) // 5 ** k) % 5
        deg, _ = f3_degree(vals, [[0, 1, 2, 3]] + [[0, 1, 2, 3, 4]] * k, 5)
        keep = sum(1 for n in range(period) if all(t < 2 for t in trits(pow(2, n, M), k + 1, 5)))
        w(f"k={k}: depends only on n mod {period}: {dep}; 5 children -> 5 digits: {split}; deg over F_5 = {deg} (max {3 + 4 * k}); "
          f"residues with digits 0..k in {{0,1}}: {keep}\n")
    w("\n== C3b fake exponents: every K in the {0,1}-trit set with K = 1 mod 3 has a 3-adic exponent n^(K) with 2^n^ = K\n")
    D = 30; M = 3 ** (D + 1); small = []
    for _ in range(300):
        K = 1 + sum(rng.randrange(2) * 3 ** j for j in range(1, D + 1))
        n = 0  # lift n mod 2*3^k one trit at a time (n even since K = 1 mod 3)
        for k in range(1, D + 1):
            for s in range(3):
                cand = n + 2 * 3 ** (k - 1) * s
                if pow(2, cand, 3 ** (k + 1)) == K % 3 ** (k + 1): n = cand; break
            else: raise RuntimeError
        assert pow(2, n, M) == K % M
        small.append(n)
    w(f"300 random K in the {{0,1}}-trit set (30 trits): every one has an exponent n mod 2*3^30 with 2^n = K mod 3^31 (asserted). "
      f"smallest such n found: {min(small)} (of a range 2*3^30 = {2 * 3 ** 30:.3e})\n")
    for K, n_true in ((1, 0), (4, 2), (256, 8)):
        n = 0
        for k in range(1, D + 1):
            for s in range(3):
                cand = n + 2 * 3 ** (k - 1) * s
                if pow(2, cand, 3 ** (k + 1)) == K % 3 ** (k + 1): n = cand; break
        w(f"K = {K}: exponent mod 2*3^30 = {n} (honest integer {n_true}: {n == n_true})\n")
    w("\n== C3c planted solutions: c = K* 2^(-n_p) mod 3^D, search n <= 200000 for c 2^n with its 40 low trits in {0,1} (random hits expected: 200000 (2/3)^40 = 0.02)\n")
    D = 40; M = 3 ** D
    for trial in range(3):
        n_p = rng.randrange(10 ** 4, 10 ** 5)
        Ks = 1 + sum(rng.randrange(2) * 3 ** j for j in range(1, D))
        c = Ks * pow(pow(2, n_p, M), -1, M) % M
        found = [n for n in range(200001) if all(t < 2 for t in trits(c * pow(2, n, M) % M, D))]
        w(f"planted n_p = {n_p}: found {found}\n")
    w("\n== C4 the contracting mirror of the half tube: the 2-adic ceiling ring vs the 3-adic ring on the same integers\n")
    for x in (1, 5, 53, 690773):
        w2 = lib.ceil32_word(x, 12); w3 = R23.encode(x, 12)
        w(f"x = {x}: 2-adic (future) word {''.join(map(str, w2))}; 3-adic (past) word {''.join(map(str, w3))}; "
          f"3-adic death at digit {next((i for i, d in enumerate(R23.encode(x, 60)) if d == 2), None)}\n")


if __name__ == "__main__":
    mode, path = sys.argv[1], sys.argv[2]
    with open(path, "w") as OUTF:
        {"P0": P0, "E1": E1, "CTRL": CTRL}[mode](OUTF)
