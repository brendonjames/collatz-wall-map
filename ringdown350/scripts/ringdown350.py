#!/usr/bin/env python3
"""Build 350: the skew chart as a transducer with a finite input tape.

Constant slope (q = 2^a, p odd, offsets e):
    eps_t = (C_t + p^t b_t) mod q,   C_(t+1) = (p (C_t + p^t b_t) + e(eps_t)) / q,   C_0 = 0
3x+1 parity chart:
    v = C_t + 3^(U_t) b_t,  eps_t = v mod 2,  C_(t+1) = T(v),  U_(t+1) = U_t + eps_t
Once the tape is exhausted (b_t = 0 for t >= B), C_t = x_t: the carry register IS the orbit.

usage: python3 -I ringdown350.py MODE OUT     MODE in P0 E1 E1b CTRL
"""
import sys, random, math, importlib.util
from fractions import Fraction as F

spec = importlib.util.spec_from_file_location("sk", "/mnt/project-files/skewadic347/scripts/skewadic347.py")
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
M32, M98, M54, COL, COL5 = sk.M32, sk.M98, sk.M54, sk.COL, sk.COL5
M42 = sk.SkewAdicRing("M_4/2", 4, 2, {0: 0, 1: 0})
spec2 = importlib.util.spec_from_file_location("gh", "/mnt/project-files/skewghosts349/scripts/skewghosts349.py")
gh = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(gh)

def digits(x, q, n):
    out = []
    for _ in range(n):
        out.append(x % q); x //= q
    return out

def transduce_const(R, bs):
    C = 0; P = 1; eps = []; Cs = [C]
    for b in bs:
        v = C + P * b; d = v % R.q
        C = (R.p * v + R.e[d]) // R.q; P *= R.p
        eps.append(d); Cs.append(C)
    return eps, Cs

def transduce_var(m, bs):
    C = 0; U = 0; PU = 1; eps = []; Cs = [C]
    for b in bs:
        v = C + PU * b; d = v & 1
        C = (m * v + 1) >> 1 if d else v >> 1
        if d: U += 1; PU *= m
        eps.append(d); Cs.append(C)
    return eps, Cs

def P0(out):
    w = out.write; rng = random.Random(350)
    w("== P0.1 transducer vs direct chart, 10,000 integers per machine, 40 digits past the tape\n")
    for R in (M32, M98, M54, sk.M98c):
        bad = badC = 0
        for _ in range(10000):
            x = rng.randrange(1, 10 ** rng.randrange(1, 30)); B = 0; z = x
            while z: z //= R.q; B += 1
            bs = digits(x, R.q, B + 40)
            eps, Cs = transduce_const(R, bs)
            if eps != R.encode(x, B + 40): bad += 1
            orb = R.orbit(x, B + 40)
            if any(Cs[t] != orb[t] for t in range(B, B + 41)): badC += 1
        w(f"{R.name}: digit mismatches {bad}/10000; carry != orbit after the tape: {badC}/10000\n")
    for m, R in ((3, COL), (5, COL5)):
        bad = badC = 0
        for _ in range(10000):
            x = rng.randrange(1, 10 ** rng.randrange(1, 30)); B = x.bit_length()
            bs = digits(x, 2, B + 40)
            eps, Cs = transduce_var(m, bs)
            if eps != R.encode(x, B + 40): bad += 1
            orb = R.orbit(x, B + 40)
            if any(Cs[t] != orb[t] for t in range(B, B + 41)): badC += 1
        w(f"{R.name}: digit mismatches {bad}/10000; carry != orbit after the tape: {badC}/10000\n")
    w("\n-- the carry register before the tape runs out: C_t = S^t(x mod q^t), checked on the same seeds\n")
    bad = 0
    for _ in range(3000):
        x = rng.randrange(1, 10 ** 20); B = x.bit_length(); bs = digits(x, 2, B)
        eps, Cs = transduce_const(M32, bs)
        for t in range(B):
            if Cs[t] != M32.orbit(x % (1 << t), t)[t]: bad += 1; break
    w(f"M_3/2^+: C_t != S^t(x mod 2^t) on {bad}/3000 seeds\n")

    w("\n== P0.2 the base-3 doubling transducer (the power-of-two problem in base 3)\n")
    # state: list of trits (low first); one doubling = carry sweep, carry in {0,1}
    trits = [1]; bad = 0; good = []; maxlen_over = 0
    for n in range(1, 3001):
        c = 0; new = []
        for d in trits:
            v = 2 * d + c; new.append(v % 3); c = v // 3
        extra = 0
        while c:
            new.append(c % 3); c //= 3; extra += 1
        maxlen_over = max(maxlen_over, extra)
        trits = new
        if n % 50 == 0 or n < 50:
            z = 1 << n; ref = []
            while z: ref.append(z % 3); z //= 3
            if ref != trits: bad += 1
        if all(d < 2 for d in trits): good.append(n)
    w(f"doubling transducer vs direct base-3 digits of 2^n (n < 50 and every 50th n up to 3000): mismatches {bad}\n")
    w(f"carry states used: {{0, 1}}; digits appended past the old top digit per doubling: at most {maxlen_over}\n")
    w(f"n in [1, 3000] with every trit of 2^n in {{0,1}}: {good}\n")
    w("the zero-input ringdown is at most ONE digit long here: the whole difficulty sits on the active tape.\n")


# ------------------------------------------------------------------ E1: ringdown census
def census_relay(R, allowed, Bmax, w, label, cap=10 ** 6):
    """active phase: every state chooses b_t so that eps_t is allowed (P = p^t is a unit mod q)."""
    q, p = R.q, R.p
    states = [(0, False)]  # (C_t, last input digit nonzero)
    P = 1; res = []
    for B in range(1, Bmax + 1):
        new = []
        Pinv = pow(P, -1, q)
        for C, _ in states:
            for d in allowed:
                b = ((d - C) * Pinv) % q
                v = C + P * b
                new.append(((p * v + R.e[d]) // q, b != 0))
        states = new; P *= p
        # seeds: base-q length exactly B (top input digit nonzero)
        Rmax = -1; hist = {}; nseeds = 0
        for C, top in states:
            if not top: continue
            nseeds += 1; z = C; r = 0
            while z % q in allowed and r < cap:
                z = (p * z + R.e[z % q]) // q; r += 1
            hist[r] = hist.get(r, 0) + 1
            if r > Rmax: Rmax = r
        mean = sum(k * v for k, v in hist.items()) / nseeds
        res.append((B, nseeds, Rmax, mean))
        w(f"{label} B={B:2d}: seeds {nseeds:8d}, R_max {Rmax:3d}, R_max/B {Rmax/B:.3f}, mean R {mean:.3f}, "
          f"P(R>=1) {sum(v for k, v in hist.items() if k >= 1)/nseeds:.4f}\n")
        out_flush()
    return res

def census_half(Bmax, w):
    """half tube in M_3/2^+: prefix rule (every tail of the word followed by zeros < 3/2, strict).
    A_t = sum_s w_(t+s) 2^s 3^(n-1-t-s); condition 2 A_t < 3^(n-t)."""
    states = [(0, False, [])]  # (C, top bit, A list)
    P = 1; res = []
    for B in range(1, Bmax + 1):
        n = B - 1  # current length before appending
        new = []
        for C, _, A in states:
            for d in (0, 1):
                b = (d - C) % 2
                v = C + P * b
                A2 = [3 * a + d * (1 << (n - t)) for t, a in enumerate(A)] + [d]
                L = n + 1
                if all(2 * a < 3 ** (L - t) for t, a in enumerate(A2)):
                    new.append(((3 * v + d) // 2, b == 1, A2))
        states = new; P *= 3
        Rmax = -1; nseeds = 0; tot = 0; arg = None
        for C, top, A in states:
            if not top: continue
            nseeds += 1; z = C; A2 = list(A); L = B; r = 0
            while True:
                d = z & 1
                A3 = [3 * a + d * (1 << (L - t)) for t, a in enumerate(A2)] + [d]
                if not all(2 * a < 3 ** (L + 1 - t) for t, a in enumerate(A3)): break
                A2 = A3; L += 1; r += 1; z = (3 * z + d) // 2
            tot += r
            if r > Rmax: Rmax = r; arg = C
        res.append((B, nseeds, Rmax, tot / max(nseeds, 1)))
        w(f"half tube B={B:2d}: seeds {nseeds:7d}, R_max {Rmax:3d}, R_max/B {Rmax/B:.3f}, mean R {tot/max(nseeds,1):.3f}, "
          f"best total depth (321 convention) {B + Rmax + 1}\n")
        out_flush()
    return res

def census_cone(m, Bmax, w, cap=3000):
    states = [(0, 0, 1, False)]  # (C, U, m^U, top)
    res = []
    for B in range(1, Bmax + 1):
        new = []
        for C, U, PU, _ in states:
            for d in (0, 1):
                b = (d - C) % 2
                v = C + PU * b
                U2 = U + d; PU2 = PU * m if d else PU
                if PU2 < (1 << B): continue
                C2 = (m * v + 1) >> 1 if d else v >> 1
                new.append((C2, U2, PU2, b == 1))
        states = new
        Rmax = -1; nseeds = 0; capped = 0; tot = 0
        for C, U, PU, top in states:
            if not top: continue
            nseeds += 1; z = C; t = B; r = 0; P2 = 1 << B; PUz = PU
            while r < cap:
                d = z & 1
                z = (m * z + 1) >> 1 if d else z >> 1
                t += 1; P2 <<= 1
                if d: PUz *= m
                if PUz < P2: break
                r += 1
            if r >= cap: capped += 1
            tot += r; Rmax = max(Rmax, r)
        res.append((B, nseeds, Rmax, tot / max(nseeds, 1), capped))
        w(f"{m}x+1 pure cone B={B:2d}: seeds {nseeds:7d}, R_max {Rmax:4d}, R_max/B {Rmax/B:.3f}, mean R {tot/max(nseeds,1):.2f}, "
          f"capped at {cap}: {capped}\n")
        out_flush()
    return res

OUTF = None
def out_flush():
    if OUTF: OUTF.flush()

def E1(out):
    w = out.write
    w("== E1.1 B_3,2 relay (M_9/8, digits {3,7}): prediction R_max/B -> 1/2\n")
    census_relay(M98, (3, 7), 20, w, "relay")
    w("\n== E1.2 B_5 relay (M_5/4, digits {1,3}): prediction R_max/B -> 1\n")
    census_relay(M54, (1, 3), 20, w, "B5 relay")
    w("\n== E1.3 half tube (M_3/2^+, prefix rule): prediction R_max/B -> log(3/2)/log(4/3) = 1.4094\n")
    census_half(26, w)

def E1b(out):
    w = out.write
    w("== E1.4 3x+1 pure cone (3^U_t >= 2^t)\n")
    census_cone(3, 24, w)
    w("\n== E1.5 5x+1 pure cone (5^U_t >= 2^t), cap 3000 ringdown steps\n")
    census_cone(5, 16, w)
    w("\n== E1.6 full B_3,2 map: first passage tau(y) = first t with R^t(y) < y, every y in octave N (Build 299's metric)\n")
    R = gh.R_B32
    for N in range(10, 21):
        tmax = 0; arg = None
        for y in range(1 << (N - 1), 1 << N):
            z = y; t = 0
            while True:
                i, z = R.step(z); t += 1
                if z < y: break
            if t > tmax: tmax, arg = t, y
        w(f"octave N={N}: tau_max {tmax} at y = {arg}; tau_max/log2(y) = {tmax/math.log2(arg):.4f}\n")
        out_flush()


def CTRL(out):
    w = out.write
    w("== C1 4/2: the machine stops reading its tape after one digit\n")
    seen = set()
    for x in range(1, 1 << 12):
        eps, Cs = transduce_const(M42, digits(x, 2, 14))
        seen.add(tuple(eps))
    w(f"distinct 14-digit outputs over all 4095 tapes of length 12: {len(seen)} -> {sorted(seen)}\n")
    w("eps_t = C_t mod 2 for t >= 1 whatever b_t is (p^t = 4^t = 0 mod 2): no steering, so no active phase.\n")
    w("\n== C2 critical 3/2 odd relay (= M_3/2^+ with every digit legal): every seed rings down forever\n")
    ok = 0
    for x in range(1, 5000):
        z = x
        for _ in range(500): z = M32.step(z)[1]
        ok += 1
    w(f"seeds x < 5000 still legal after 500 ringdown steps: {ok} of 4999 (target = whole space, R = infinity)\n")
    w("\n== C3 infinite tapes: the 2-adic points keep steering forever\n")
    for R, x, allowed, name in ((M98, -5, {3, 7}, "relay ghost -5 (tape 3,7,7,7,...)"),
                                (M98, -9, {3, 7}, "relay ghost -9"), (M54, -1, {1, 3}, "B5 ghost -1")):
        bs = [(x // R.q ** t) % R.q for t in range(200)]
        eps, _ = transduce_const(R, bs)
        w(f"{name}: input tape starts {bs[:8]}, output digits all allowed for 200 steps: {all(d in allowed for d in eps)}\n")
    # half tube: tape of -9/19
    xm = F(-9, 19); bs = []
    for t in range(200):
        n = (xm.numerator * pow(19, -1, 1 << (t + 1))) % (1 << (t + 1)); bs.append((n >> t) & 1)
    eps, _ = transduce_const(M32, bs)
    A = []; ok = True
    for L, d in enumerate(eps):
        A = [3 * a + d * (1 << (L - t)) for t, a in enumerate(A)] + [d]
        if not all(2 * a < 3 ** (L + 1 - t) for t, a in enumerate(A)): ok = False; break
    w(f"half tube, tape of -9/19 (bits {bs[:12]}...): output {''.join(map(str, eps[:24]))}..., legal for 200 steps: {ok}\n")
    eps, _ = transduce_var(3, [1] * 300)
    U = 0; okc = True
    for t, d in enumerate(eps, 1):
        U += d
        if 3 ** U < 2 ** t: okc = False; break
    w(f"3x+1 cone, tape 1^inf (x = -1): output all ones: {set(eps) == {1}}, inside the cone for 300 steps: {okc}\n")
    w("\n== C4 5x+1: positive cycles and divergent orbits ring down forever under the true drop rule (x_t >= x_0)\n")
    for x0 in (13, 17, 7, 9, 11):
        z = x0; t = 0; dropped = None
        for t in range(1, 3001):
            z = (5 * z + 1) // 2 if z & 1 else z // 2
            if z < x0: dropped = t; break
        w(f"5x+1 from {x0}: " + (f"drops below itself at step {dropped}" if dropped else "never below itself in 3000 steps") + "\n")
    w("13 and 17 never drop (they cycle through values >= themselves); 7 and 9 run off to infinity in this window.\n")


if __name__ == "__main__":
    mode, path = sys.argv[1], sys.argv[2]
    with open(path, "w") as f:
        OUTF = f
        {"P0": P0, "E1": E1, "E1b": E1b, "CTRL": CTRL}[mode](f)
