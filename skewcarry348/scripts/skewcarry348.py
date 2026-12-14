#!/usr/bin/env python3
"""Build 348: inside the skew chart.  Exact F2 normal forms of the skew digits, single-bit
avalanche waves, the shift-defect cocycle, the periodic balance identity and the 5x+1 cycle test.

usage: python3 -I skewcarry348.py MODE OUT      MODE in P0 E1a E1b E2 CTRL
Exact integer arithmetic throughout; the F2 normal form uses the subset-sum transform over F2
on full truth tables."""
import sys, random, importlib.util
from fractions import Fraction
import numpy as np

spec = importlib.util.spec_from_file_location(
    "sk", "/mnt/project-files/skewadic347/scripts/skewadic347.py")
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
SkewAdicRing, VarSlopeRing, np_encode = sk.SkewAdicRing, sk.VarSlopeRing, sk.np_encode
M32, COL, COL5, M98, M98c, M54 = sk.M32, sk.COL, sk.COL5, sk.M98, sk.M98c, sk.M54
M42 = SkewAdicRing("M_4/2 (e = 0: S(x) = 2x)", 4, 2, {0: 0, 1: 0})
WIREf = SkewAdicRing("halving wire, floor (e(1) = -1)", 1, 2, {0: 0, 1: -1})
WIREc = SkewAdicRing("halving wire, ceiling (e(1) = +1)", 1, 2, {0: 0, 1: 1})

POP = None
def popcount_table(n):
    a = np.zeros(1 << n, dtype=np.int64)
    for i in range(n):
        a[1 << i:1 << (i + 1)] = a[:1 << i] + 1
    return a

def anf(tt):
    """subset-sum transform over F2: truth table -> normal-form coefficients (in place copy)."""
    f = tt.astype(np.uint8).copy(); n = f.size.bit_length() - 1
    for i in range(n):
        g = f.reshape(-1, 2, 1 << i)
        g[:, 1, :] ^= g[:, 0, :]
    return f

def anf_stats(tt, pc):
    c = anf(tt); idx = np.nonzero(c)[0]
    if len(idx) == 0: return 0, 0, None
    degs = pc[idx]
    return int(degs.max()), len(idx), c

# ------------------------------------------------------------------ P0
def P0(out):
    w = out.write
    NB = 17; pc = popcount_table(NB)
    xs = np.arange(1 << NB, dtype=np.int64)
    w("== P0.1 exact F2 normal form of eps_t(b_0..b_t), q = 2 rings, t = 0..16\n")
    w("columns: t | degree | #monomials | top monomial b_0..b_t present | b_0..b_(t-1) present | eps_t xor b_t has degree\n")
    rings = [M32, COL, COL5, M42, WIREf, WIREc]
    summary = {}
    for R in rings:
        w(f"\n-- {R.name}\n")
        E = np_encode(R, xs, NB)
        rows = []
        for t in range(NB):
            n = t + 1
            tt = E[t][: 1 << n] & 1
            d, m, c = anf_stats(tt, pc[: 1 << n])
            full = int(c[(1 << n) - 1]) if c is not None else 0
            lowfull = int(c[(1 << t) - 1]) if (c is not None and t >= 1) else 0
            # eps_t xor b_t
            g = tt ^ ((np.arange(1 << n) >> t) & 1)
            dg, mg, cg = anf_stats(g, pc[: 1 << n])
            # does g depend on b_t?
            dep = bool(np.any(g[: 1 << t] != g[1 << t:])) if t >= 1 else bool(g[0] != g[1])
            rows.append((t, d, m, full, lowfull, dg, mg, dep))
            w(f"t={t:2d} | deg {d:2d} | {m:6d} monomials | b0..bt {full} | b0..b(t-1) {lowfull} | "
              f"g_t = eps_t+b_t: deg {dg}, {mg} monomials, depends on b_t: {dep}\n")
        summary[R.name] = rows
    w("\n== P0.2 B_3,2 relay ring M_9/8: the three bits of eps_t over 3(t+1) input bits, t = 0..5\n")
    for R in (M98, M98c, M54):
        a = R.a; T = 6 if R.q == 8 else 8
        nb = a * T; xs2 = np.arange(1 << nb, dtype=np.int64)
        E = np_encode(R, xs2, T); pc2 = popcount_table(nb)
        w(f"-- {R.name}\n")
        for t in range(T):
            n = a * (t + 1)
            for j in range(a):
                tt = (E[t][: 1 << n] >> j) & 1
                d, m, c = anf_stats(tt, pc2[: 1 << n])
                full = int(c[(1 << n) - 1]) if c is not None else 0
                w(f"t={t} bit {j}: deg {d:2d} of {n} inputs, {m:7d} monomials, all-inputs monomial {full}\n")
    w("\n== P0.3 parity-of-x_t identity check: eps_t xor b_t is a function of b_0..b_(t-1) only (flip lemma)\n")
    for R in rings[:3]:
        bad = sum(1 for row in summary[R.name] if row[7])
        w(f"{R.name}: rows where g_t depends on b_t: {bad} of {NB}\n")


# ------------------------------------------------------------------ E1a: avalanche
def strings_pair(R, x, y, N):
    A = []; B = []; xa, ya = x, y; merged_at = None
    for t in range(N):
        d1, xa = R.step(xa); d2, ya = R.step(ya)
        A.append(d1); B.append(d2)
        if merged_at is None and xa == ya: merged_at = t + 1
    return A, B, merged_at

def E1a(out):
    w = out.write; rng = random.Random(348)
    w("== E1.1 avalanche of adding 2^k: profile P(digit k'+s differs), s = digits after the flipped digit\n")
    rings = [M32, COL, COL5, M98, M98c, M54, M42, WIREf, WIREc]
    S = 64
    for R in rings:
        a = R.a
        for k in ((0, 8) if R.q == 2 else (0, 9) if R.q == 8 else (0, 8)):
            kd = k // a  # the flipped digit
            prof = np.zeros(S); weight = []; merged = 0; Nx = 1 << 16
            xs = range(Nx) if R.q == 2 else rng.sample(range(1 << 24), 8192)
            cnt = 0
            for x in xs:
                A, B, m = strings_pair(R, x, x + (1 << k), kd + S)
                diff = np.array(A[kd:], dtype=np.int64) != np.array(B[kd:], dtype=np.int64)
                prof += diff; weight.append(int(diff.sum())); cnt += 1
                if m is not None: merged += 1
            prof /= cnt
            pr = " ".join(f"{prof[s]:.3f}" for s in (0, 1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 63))
            w(f"{R.name} | k={k} (digit {kd}) | x-sample {cnt} | mean differing digits of {S}: {np.mean(weight):.2f} | "
              f"orbits merged (x_t = y_t) within {kd+S} steps: {merged}/{cnt}\n   profile s=0,1,2,3,4,6,8,12,16,24,32,48,63: {pr}\n")
    w("\n== E1.2 sparse 100-bit seeds (5 random bits below 2^100), random k < 100, 200 digits after the flip\n")
    for R in [M32, COL, COL5, M98, M54]:
        a = R.a; prof = np.zeros(200); merged = 0; K = 2000; wt = []
        for _ in range(K):
            x = sum(1 << b for b in rng.sample(range(100), 5)); k = rng.randrange(100)
            if (x >> k) & 1: x ^= 1 << k  # make it a 0 -> 1 flip
            kd = k // a
            A, B, m = strings_pair(R, x, x + (1 << k), kd + 200)
            diff = np.array(A[kd:]) != np.array(B[kd:]); prof += diff; wt.append(int(diff.sum()))
            if m is not None: merged += 1
        prof /= K
        w(f"{R.name}: mean differing of 200: {np.mean(wt):.1f}; merged {merged}/{K}; "
          f"profile s=0,1,2,4,8,16,50,100,199: " + " ".join(f"{prof[s]:.3f}" for s in (0, 1, 2, 4, 8, 16, 50, 100, 199)) + "\n")

    w("\n== E1.3 can sparse flips keep a string inside its target?  depth-n residues in the target, flipped at 1 or 2 bits\n")
    # Zbar_3/2: all residues mod 2^n whose n-prefix is in the closed half-tube set
    n = 20
    words = []
    def rec(wd, r):
        if len(wd) == n: words.append(wd[::-1]); return
        for d in (0, 1):
            r2 = d + Fraction(2, 3) * r
            if r2 <= Fraction(3, 2): rec(wd + [d], r2)
    rec([], Fraction(0))
    D = np.array(words, dtype=np.int64).T
    res = sk.np_decode(M32, D); inZ = set(int(r) for r in res); M = 1 << n
    # prefix-count table for baseline: number of target residues sharing first k digits with x
    def baseline(x, k, members, M, a):
        return sum(1 for y in members if (y - x) % (1 << (a * k)) == 0) / (M >> (a * k))
    single = {}; double = {}; base = {}
    xs = rng.sample(sorted(inZ), 300)
    for k in range(0, n, 2):
        s_hit = s_tot = d_hit = d_tot = 0; b = 0.0
        for x in xs:
            for sg in (1, -1):
                y = (x + sg * (1 << k)) % M; s_tot += 1; s_hit += y in inZ
            for j in range(k + 1, n):
                for sg in (1, -1):
                    for sh in (1, -1):
                        y = (x + sg * (1 << k) + sh * (1 << j)) % M; d_tot += 1; d_hit += y in inZ
        single[k] = s_hit / s_tot; double[k] = d_hit / d_tot if d_tot else float('nan')
    # simpler, exact baseline: conditional density of the target among residues with the same first k digits
    w("baseline (exact): fraction of residues agreeing with x on the first k digits that stay in the target, averaged over the same x\n")
    for k in range(0, n, 2):
        tot = 0.0
        for x in xs[:100]:
            m = 1 << k
            same = [y for y in inZ if (y - x) % m == 0]
            tot += len(same) / (M >> k)
        w(f"  k={k:2d}: baseline {tot/100:.4f}   1-flip {single[k]:.4f}   2-flip {double[k]:.4f}\n")
    # C_8/9 relay: depth 7 digits = 21 bits
    n8 = 7; members = set()
    for wd in range(1 << n8):
        digs = [3 if (wd >> i) & 1 == 0 else 7 for i in range(n8)]
        members.add(M98.decode(digs))
    M8 = 8 ** n8; xs8 = sorted(members)
    w(f"\nC_8/9 relay, depth {n8} digits ({len(members)} residues mod 8^{n8}):\n")
    for k in range(0, 3 * n8):
        s_hit = s_tot = d_hit = d_tot = 0; bt = 0.0
        for x in xs8:
            for sg in (1, -1):
                y = (x + sg * (1 << k)) % M8; s_tot += 1; s_hit += y in members
            for j in range(k + 1, 3 * n8):
                for sg in (1, -1):
                    for sh in (1, -1):
                        y = (x + sg * (1 << k) + sh * (1 << j)) % M8; d_tot += 1; d_hit += y in members
            kd = k // 3; m = 8 ** kd
            bt += sum(1 for y in members if (y - x) % m == 0) / (M8 // m)
        w(f"  lowest flipped bit k={k:2d} (digit {k//3}): baseline {bt/len(xs8):.5f}   1-flip {s_hit/s_tot:.5f}   2-flip {(d_hit/d_tot if d_tot else float("nan")):.5f}\n")


# ------------------------------------------------------------------ E1b: champions and settling chains
FL = [(3 ** u).bit_length() - 1 for u in range(12000)]

def cone_life(x, t0=0, U0=0, cap=100000):
    """returns L: last t with t <= FL[U_t] (inside the cone), starting from state x at time t0."""
    t, U = t0, U0
    while t < cap:
        if x & 1: x = (3 * x + 1) >> 1; U += 1
        else: x >>= 1
        t += 1
        if t > FL[U]: return t - 1
    return cap

def orbit_states(x, L):
    xs = [x]; Us = [0]; U = 0
    for t in range(L + 1):
        if x & 1: x = (3 * x + 1) >> 1; U += 1
        else: x >>= 1
        xs.append(x); Us.append(U)
    return xs, Us

def E1b(out):
    w = out.write
    w("== E1.4 consecutive record seeds of the 3x+1 cone: d(x_K, x_(K+1)) = (2/3)^v, v = lowest differing bit\n")
    census = {4: [0, 1, 3, 4], 5: [0, 1, 3, 4, 39], 6: [0, 1, 3, 4, 45, 49], 7: [0, 1, 2, 6, 39, 47, 98],
              8: [0, 1, 2, 6, 39, 47, 98, 339], 9: [0, 1, 2, 6, 39, 47, 98, 339, 440],
              10: [0, 1, 2, 6, 39, 47, 98, 339, 530, 592], 11: [0, 1, 2, 6, 39, 47, 98, 339, 501, 509, 518],
              12: [0, 1, 2, 6, 39, 47, 98, 339, 501, 509, 518, 950]}
    for K in range(4, 12):
        A, B = set(census[K]), set(census[K + 1]); sd = A ^ B; v = min(sd)
        xA = sum(1 << b for b in A); xB = sum(1 << b for b in B)
        sA = COL.encode(xA, v + 1); sB = COL.encode(xB, v + 1)
        first = next(i for i in range(v + 1) if sA[i] != sB[i])
        w(f"K={K}->{K+1}: symmetric difference {sorted(sd)}, v = {v}, first differing parity digit {first} "
          f"(agree: {first == v}), d = (2/3)^{v} = {float(Fraction(2,3)**v):.3e}, lives {cone_life(xA)} -> {cone_life(xB)}\n")
    # beam champions K = 4..150
    w("\n-- 345 far-bit beam champions (W = 64): v_K between consecutive champions\n")
    vs = []
    for line in open("/mnt/project-files/collatzjump345/raw/beam_far64.txt"):
        if line.startswith("K ") and "bits" in line:
            K = int(line.split()[1]); bits = eval(line.split("bits")[1].strip())
            vs.append((K, bits))
    prev = None; vlist = []
    for K, bits in vs:
        if prev is not None:
            sd = set(prev) ^ set(bits); v = min(sd); vlist.append((K, v))
        prev = bits
    w("K: v  " + ", ".join(f"{K}:{v}" for K, v in vlist) + "\n")
    mins = [min(v for K2, v in vlist if K2 >= K) for K, _ in vlist]
    w("running min of v over later K (settling needs this -> infinity): " +
      ", ".join(f"{K}:{m}" for (K, _), m in zip(vlist, mins) if K % 10 == 0 or K < 15) + "\n")

    w("\n== E1.5 a nested greedy chain: add one bit at a time at the place that lengthens the cone life most\n")
    for seed in (27, 71):
        x = seed; bits = [b for b in range(10) if (seed >> b) & 1]
        L = cone_life(x); chain = [(len(bits), L, None)]
        for step in range(36):
            xs, Us = orbit_states(x, L)
            best = (L, None)
            for k in range(max(0, L - 260), L + 1):
                if (x >> k) & 1: continue
                y_k = xs[k] + 3 ** Us[k]
                Ly = cone_life(y_k, k, Us[k])
                if Ly > best[0]: best = (Ly, k)
            if best[1] is None: break
            x += 1 << best[1]; bits.append(best[1]); chain.append((len(bits), best[0], best[1]))
            L = best[0]
        w(f"seed {seed}: chain (weight, life, new bit):\n")
        okp = True; prevL = None
        for wt, Lc, k in chain:
            note = ""
            if k is not None:
                note = f"  d(prev, this) = (2/3)^{k} = 10^{-k*0.17609125905568124:.1f}; bit <= parent life: {k <= prevL}"
                okp &= k <= prevL
            w(f"   K={wt:2d} life {Lc:5d} bit {k}{note}\n"); prevL = Lc
        # verify final chain element exactly from scratch
        Lfinal = cone_life(x)
        w(f"   final x has {x.bit_length()} bits, weight {bin(x).count('1')}, life from scratch {Lfinal} (chain says {L}); "
          f"every new bit sat at or before its parent's exit: {okp}\n")
        w(f"   new-bit positions strictly increase: {all(chain[i][2] < chain[i+1][2] for i in range(1, len(chain)-1))}\n")


# ------------------------------------------------------------------ E2: cocycle and balance
def E2(out):
    w = out.write; rng = random.Random(3480)
    w("== E2.1 the shift-defect cocycle omega(x, y) = S(x+y) - S(x) - S(y), and the 2-cocycle relation\n")
    for R in [M32, M54, M98, COL, COL5]:
        bad = 0; M = R.q ** 64; vals = set()
        for _ in range(5000):
            x, y, z = (rng.randrange(-10 ** 40, 10 ** 40) for _ in range(3))
            om = lambda a, b: R.step(a + b)[1] - R.step(a)[1] - R.step(b)[1]
            if om(x, y) + om(x + y, z) != om(x, y + z) + om(y, z): bad += 1
            if len(vals) < 50: vals.add(om(x, y) if isinstance(R, SkewAdicRing) else None)
        # in string coordinates
        bad2 = 0
        for _ in range(300):
            x, y, z = (rng.randrange(M) for _ in range(3))
            enc = lambda v: tuple(R.encode(v, 64)); dec = lambda X: R.decode(list(X))
            add = lambda X, Y: enc(dec(X) + dec(Y)); sub = lambda X, Y: enc(dec(X) - dec(Y))
            sig = lambda X: enc(R.step(dec(X))[1])
            X, Y, Z = enc(x), enc(y), enc(z)
            Om = lambda A, B: sub(sub(sig(add(A, B)), sig(A)), sig(B))
            lhs = add(Om(X, Y), Om(add(X, Y), Z)); rhs = add(Om(X, add(Y, Z)), Om(Y, Z))
            if lhs[:60] != rhs[:60]: bad2 += 1
        w(f"{R.name}: integer relation failures {bad}/5000; string-coordinate relation failures (60 digits) {bad2}/300; "
          f"defect values seen: {sorted(v for v in vals if v is not None) if isinstance(R, SkewAdicRing) else 'unbounded'}\n")
    w("omega = S(x+y) - S(x) - S(y) is the coboundary of the 1-cochain S: the relation holds for ANY map S.\n")
    w("variable slope m: defect = 0 (even,even); ((m-1)/2) x (x even, y odd); ((m-1)/2) y (x odd, y even); -((m-1)/2)(x+y) - 1 (odd,odd)\n")
    for R in (COL, COL5):
        bad = 0; h = (R.m - 1) // 2
        for _ in range(20000):
            x, y = rng.randrange(-10 ** 30, 10 ** 30), rng.randrange(-10 ** 30, 10 ** 30)
            c = R.step(x + y)[1] - R.step(x)[1] - R.step(y)[1]
            px, py = x & 1, y & 1
            pred = 0 if (px, py) == (0, 0) else h * x if (px, py) == (0, 1) else h * y if (px, py) == (1, 0) else -h * (x + y) - 1
            bad += c != pred
        w(f"   {R.name}: formula failures {bad}/20000\n")

    w("\n== E2.2 the periodic balance identity (2^L - p^U) x_0 = sum_t p^(U - u_(t+1)) 2^t e_t\n")
    w("(u_(t+1) = odd steps among 0..t; constant-slope rings use p each step and U = L)\n")
    def balance(R, x0, L):
        xs = R.orbit(x0, L)
        assert xs[L] == x0, (R.name, x0, xs)
        ds = [R.step(xx)[0] for xx in xs[:L]]
        if isinstance(R, VarSlopeRing):
            e = ds; slope = [R.m if d else 1 for d in ds]
        else:
            e = [R.e[d] for d in ds]; slope = [R.p] * L
        P = 1
        for s in slope: P *= s
        rhs = 0; acc = 1
        # term for step t carries the product of slopes of steps t+1..L-1
        for t in range(L):
            post = 1
            for s in slope[t + 1:]: post *= s
            rhs += post * (R.q ** t) * e[t]
        lhs = (R.q ** L - P) * x0
        return lhs, rhs, P, ''.join(map(str, ds))
    cases = [(COL, -1, 1), (COL, -5, 3), (COL, -17, 11), (COL, Fraction(19, 5), 5), (COL, Fraction(76, 5), 5),
             (COL, Fraction(251, 13), 8), (COL, 1, 2), (M32, Fraction(-9, 19), 3), (M32, -1, 1),
             (COL5, 13, 7), (COL5, 17, 7), (COL5, 1, 5), (M98, -5, 1), (M98, -9, 1), (M54, -3, 1)]
    for R, x0, L in cases:
        if isinstance(x0, Fraction):
            # rational x0: run on the exact rational with 2-adic parity (odd denominator)
            xs = [x0]; ds = []
            for _ in range(L):
                z = xs[-1]; d = (z.numerator * pow(z.denominator, -1, 2)) % 2 if True else 0
                d = z.numerator % 2  # denominator odd, so parity = numerator parity
                ds.append(d)
                if isinstance(R, VarSlopeRing):
                    xs.append((R.m * z + 1) / 2 if d else z / 2)
                else:
                    xs.append((R.p * z + R.e[d]) / R.q)
            assert xs[L] == x0, (x0, xs)
            if isinstance(R, VarSlopeRing):
                e = ds; slope = [R.m if d else 1 for d in ds]
            else:
                e = [R.e[d] for d in ds]; slope = [R.p] * L
            P = 1
            for s in slope: P *= s
            rhs = 0
            for t in range(L):
                post = 1
                for s in slope[t + 1:]: post *= s
                rhs += post * R.q ** t * e[t]
            lhs = (R.q ** L - P) * x0; word = ''.join(map(str, ds))
        else:
            lhs, rhs, P, word = balance(R, x0, L)
        w(f"{R.name}: x0 = {x0}, L = {L}, word {word}, q^L - p^U = {R.q**L - P}, lhs {lhs}, rhs {rhs}, equal {lhs == rhs}\n")

    w("\n== E2.3 cycle census: every periodic word of length L <= 22, x0 = N(word)/(2^L - m^U); which are integers?\n")
    for R in (COL, COL5):
        m = R.m; found = []; posden = 0; total = 0
        # DFS over words, carrying N_t = sum_{s<t} m^(U_t - u_(s+1)) 2^s e_s and U_t
        # N_(t+1) = m^(e_t) N_t + 2^t e_t
        def dfs(t, N, U, word, Lmax):
            nonlocal posden, total
            if t > 0:
                den = 2 ** t - m ** U; total += 1
                if den != 0 and N % den == 0:
                    x0 = N // den
                    found.append((t, U, word, x0, den))
                if den > 0: posden += 1
            if t == Lmax: return
            dfs(t + 1, N, U, word + "0", Lmax)
            dfs(t + 1, m * N + 2 ** t, U + 1, word + "1", Lmax)
        dfs(0, 0, 0, "", 22)
        # keep primitive words only, and verify each by running the map
        prim = []
        for (L, U, wd, x0, den) in found:
            if any(L % d == 0 and wd == wd[:d] * (L // d) for d in range(1, L)): continue
            xs = R.orbit(x0, L)
            ok = xs[L] == x0 and ''.join(str(R.step(z)[0]) for z in xs[:L]) == wd
            prim.append((L, U, wd, x0, den, ok))
        pos = sorted(set((min(R.orbit(x0, L)[:L]), L) for (L, U, wd, x0, den, ok) in prim if x0 > 0))
        neg = sorted(set((max(R.orbit(x0, L)[:L]), L) for (L, U, wd, x0, den, ok) in prim if x0 < 0))
        w(f"-- {R.name}: {total} words of length 1..22, {posden} with 2^L > m^U; primitive integer solutions {len(prim)} "
          f"(all verified by running the map: {all(p[5] for p in prim)})\n")
        w(f"   positive integer cycles (min element, length): {pos}\n   negative integer cycles (max element, length): {neg}\n")
        w(f"   zero: {[p for p in prim if p[3] == 0][:2]}\n")
        for (L, U, wd, x0, den, ok) in sorted(prim, key=lambda p: (p[0], p[3])):
            if True:
                w(f"   L={L:2d} U={U:2d} 2^L-m^U={den:>12d} word {wd} x0={x0}\n")

    w("\n== E2.4 the shift conjugacy h = T_5^(-1) o T_3 between 3x+1 and 5x+1 on Z_2 (isometric, not additive)\n")
    N = 64; M = 1 << N; bad = 0; add_bad = 0
    h = lambda x: COL5.decode(COL.encode(x, N))
    for _ in range(2000):
        x = rng.randrange(M)
        # h(S3 x) = S5 h(x) mod 2^(N-1)
        lhs = h(COL.step(x)[1]) % (1 << (N - 1)); rhs = COL5.step(h(x))[1] % (1 << (N - 1))
        bad += lhs != rhs
        y = rng.randrange(M)
        if (h(x) + h(y) - h(x + y)) % M != 0: add_bad += 1
    w(f"h S_3 = S_5 h mod 2^63 on 2000 random x: failures {bad}; h additive: fails on {add_bad}/2000\n")
    for x in (1, 2, -1, -5, 13, 17):
        img = h(x)
        w(f"   h({x}) mod 2^64 = {img}  (as a signed residue {img - M if img > M // 2 else img})\n")
    for x in (13, 17, 1):
        pre = COL.decode(COL5.encode(x, N))
        w(f"   h^-1({x}) mod 2^64 = {pre} (signed {pre - M if pre > M // 2 else pre})\n")
    # exact rational preimages of the 5x+1 cycles
    for x, L in ((13, 7), (17, 7), (1, 5)):
        wd = COL5.encode(x, L); U = sum(wd); Nn = 0
        for t, e in enumerate(wd): Nn = (3 if e else 1) * Nn + (2 ** t if e else 0)
        w(f"   word of {x} under 5x+1 = {''.join(map(str, wd))}; the 3x+1 point with that periodic word is "
          f"{Fraction(Nn, 2 ** L - 3 ** U)}\n")


# ------------------------------------------------------------------ CTRL
def CTRL(out):
    w = out.write; rng = random.Random(9)
    w("== C1 4/2 (S(x) = 2x): carry-free\n")
    bad = 0
    for _ in range(5000):
        x, y = rng.randrange(-10 ** 20, 10 ** 20), rng.randrange(-10 ** 20, 10 ** 20)
        bad += M42.step(x + y)[1] - M42.step(x)[1] - M42.step(y)[1] != 0
    w(f"defect nonzero on {bad}/5000 pairs: S is additive, omega = 0 identically\n")
    w("== halving wire, floor: defect values\n")
    vals = set(WIREf.step(x + y)[1] - WIREf.step(x)[1] - WIREf.step(y)[1]
               for x in range(-50, 50) for y in range(-50, 50))
    w(f"floor wire defect values {sorted(vals)} (the ordinary one-bit carry)\n")
    vals = set(WIREc.step(x + y)[1] - WIREc.step(x)[1] - WIREc.step(y)[1]
               for x in range(-50, 50) for y in range(-50, 50))
    w(f"ceiling wire defect values {sorted(vals)}\n")
    w("== ghosts in the 3x+1 ring and their strings\n")
    for g in (-1, -5, -17):
        w(f"T({g}) = {''.join(map(str, COL.encode(g, 33)))}\n")


if __name__ == "__main__":
    mode, path = sys.argv[1], sys.argv[2]
    with open(path, "w") as f:
        {"P0": P0, "E1a": E1a, "E1b": E1b, "E2": E2, "CTRL": CTRL}[mode](f)
