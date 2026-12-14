#!/usr/bin/env python3
"""Build 386 E2: mirror-odd quantities on the B32 relay, pre-seam vs post-seam; the 3x+1 / 3x-1 sign dictionary.
Relay: y = 3 mod 8 -> (9y+5)/8 ; y = 7 mod 8 -> (9y+9)/8 ; mirror M(y) = -14 - y.
S2(y, m) = binary weight of (y mod 8^m) in [0, 8^m).  Identity: (M y) mod 8^m = 8^m - 1 - ((y + 13) mod 8^m),
so S2(My, m) = 3m - S2(y + 13, m).   mu_odd(y, m) = (3m - 2 S2(y, m)) / (3m).   Seam m*(y) = ceil(log_8(|y| + 14))."""
import sys, math
from fractions import Fraction as F
from collections import Counter
import numpy as np

def relay_len(y, cap=10**6):
    n = 0
    while n < cap:
        r = y % 8
        if r == 3: y = (9 * y + 5) // 8
        elif r == 7: y = (9 * y + 9) // 8
        else: return n
        n += 1
    return n
def S2(y, m): return bin(y % (8 ** m)).count("1")
def mu(y, m): return F(3 * m - 2 * S2(y, m), 3 * m)
def mstar(y):
    m = 0
    while 8 ** m < abs(y) + 14: m += 1
    return m
def Xi_m(y, m):
    """finite-depth real shadow along the first m relay steps"""
    z = y + 7; tau = F(0); yy = y
    for s in range(m):
        r = yy % 8; sg = -1 if r == 3 else 1
        tau += F(8, 9) ** (s + 1) * F(sg, 4)
        yy = (9 * yy + (5 if r == 3 else 9)) // 8
    return z + tau

def deep_seeds():
    path = "/mnt/project-files/pingpongtree319/raw/tree_K{}.txt"
    out = {}
    for K in (44, 45, 46, 48):
        for line in open(path.format(K)):
            if line.startswith("deep w"):
                d = list(map(int, line.split()[4:])); out[K] = sum(b * 8 ** i for i, b in enumerate(d))
    return out

def main(out):
    w = out.write
    w("== E2.1 the identity S2(My, m) = 3m - S2(y + 13, m)\n")
    rng = np.random.default_rng(386); bad = 0
    for _ in range(20000):
        y = int(rng.integers(-10**12, 10**12)); m = int(rng.integers(1, 20))
        if S2(-14 - y, m) != 3 * m - S2(y + 13, m): bad += 1
    w(f"20,000 random (y, m): failures {bad}\n\n")

    w("== E2.2 the paired 4-step relays (354): positive y in [1, 99986] vs M(y) in [-100000, -15]\n")
    ex4 = [y for y in range(1, 99987) if relay_len(y) == 4]
    pos4 = [y for y in range(1, 99987) if relay_len(y) >= 4]
    neg4 = [y for y in range(-100000, -14) if relay_len(y) >= 4]
    w(f"relaying >= 4 steps: {len(pos4)} positive, {len(neg4)} negative; mirror pairing exact: {sorted(-14 - y for y in pos4) == sorted(neg4)}; "
      f"(exactly 4 steps: {len(ex4)} positive)\n")
    for label, mfun in (("m = 4 (the relay's own depth, pre-seam for y >= 4096)", lambda y: 4),
                        ("m = m*(y) + 2 (post-seam)", lambda y: mstar(y) + 2)):
        D = Counter(); mu_p = []; mu_n = []
        for y in pos4:
            m = mfun(y); D[S2(y, m) - S2(-14 - y, m)] += 1
            mu_p.append(float(mu(y, m))); mu_n.append(float(mu(-14 - y, m)))
        w(f"  {label}: Delta S2 = S2(y) - S2(My) distribution {dict(sorted(D.items()))}; mean mu_odd: positives {np.mean(mu_p):+.4f}, mirrors {np.mean(mu_n):+.4f}; "
          f"share Delta S2 < 0 (y lighter): {sum(v for k, v in D.items() if k < 0) / len(pos4):.3f}, > 0: {sum(v for k, v in D.items() if k > 0) / len(pos4):.3f}\n")
    pre = [y for y in pos4 if y >= 4096]
    D = Counter(S2(y, 4) - S2(-14 - y, 4) for y in pre)
    w(f"  pre-seam only (y >= 8^4, {len(pre)} pairs): Delta S2 at m = 4 {dict(sorted(D.items()))}  (symmetric: mean {np.mean([k for k in D.elements()]):+.4f})\n\n")

    w("== E2.3 relays of depth >= m on |y| < 2^30: mu_odd at the relay depth m vs at m = 12 (8^12 = 2^36 > 2^30, post-seam for all)\n")
    LIM = 2 ** 30
    for m in range(6, 13):
        # residue classes mod 8^m with relay depth >= m: build by lifting
        cls = [3, 7]; mod = 8
        for t in range(1, m):
            new = []
            for r in cls:
                for j in range(8):
                    c = r + j * mod
                    if relay_len(c, t + 1) >= t + 1: new.append(c)
            cls = new; mod *= 8
        assert len(cls) == 2 ** m
        ys = []
        for r in cls:
            lo = -((LIM + r) // mod)
            for j in range(lo, (LIM - r) // mod + 1):
                y = r + j * mod
                if -LIM < y < LIM: ys.append(y)
        P = [y for y in ys if y >= 0]; N = [y for y in ys if y < -14]
        mp = np.mean([float(mu(y, m)) for y in P]); mn = np.mean([float(mu(y, m)) for y in N])
        mp12 = np.mean([float(mu(y, 12)) for y in P]); mn12 = np.mean([float(mu(y, 12)) for y in N])
        w(f"  m={m:2d}: classes {len(cls)}; integers {len(P)} positive, {len(N)} below -14; mean mu_odd at m: {mp:+.4f} / {mn:+.4f}; "
          f"at 12: {mp12:+.4f} / {mn12:+.4f}\n")
    w("\n")

    w("== E2.4 the 319 champions X vs M(X) = -14 - X vs the negative twin X - 8^(L+1) (L = relay length)\n")
    for K, X in deep_seeds().items():
        L = relay_len(X); ms = mstar(X); MX = -14 - X; tw = X - 8 ** (L + 1)
        w(f"K={K}: X has {X.bit_length()} bits, weight {bin(X).count('1')}, relay {L} steps, seam m* = {ms}; relay(MX) = {relay_len(MX)}; "
          f"relay(twin) = {relay_len(tw)}\n")
        for m in sorted(set([10, 20, 40, 60, ms - 1, ms, ms + 1, L, L + 1, L + 5, 2 * L])):
            w(f"   m={m:3d}: S2(X) {S2(X, m):3d}  S2(MX) {S2(MX, m):3d}  S2(twin) {S2(tw, m):3d} | mu_odd X {float(mu(X, m)):+.3f}  MX {float(mu(MX, m)):+.3f}  twin {float(mu(tw, m)):+.3f}"
              f" | tilt 2^(S2(MX) - S2(X)) = 2^{S2(MX, m) - S2(X, m)}\n")
        first = next((m for m in range(1, 3 * L) if all(mu(X, mm) > F(1, 3) for mm in range(m, 3 * L))), None)
        w(f"   mu_odd(X, m) > 1/3 for every m >= {first}  (m / m* = {first / ms:.3f}); the twin X - 8^(L+1) agrees with X on every m <= L + 1\n")
        XiX = Xi_m(X, L); w(f"   Xi_L(X) = {float(XiX):.6e} ; Xi_L(MX) = {float(Xi_m(MX, L)):.6e} (exactly opposite: {Xi_m(MX, L) == -XiX}); "
                            f"Xi_L(twin) = {float(Xi_m(tw, L)):.6e}\n")
    w("\n")

    w("== E2.5 the 3x+1 / 3x-1 dictionary under x -> -x (shortcut maps)\n")
    T1 = lambda x: x // 2 if x % 2 == 0 else (3 * x + 1) // 2
    Tm = lambda x: x // 2 if x % 2 == 0 else (3 * x - 1) // 2
    bad = sum(1 for x in range(-10**5, 10**5 + 1) if Tm(x) != -T1(-x))
    w(f"T_(3x-1)(x) = -T_(3x+1)(-x) on [-10^5, 10^5]: failures {bad}\n")
    def cycles(T, xs, cap=10**4):
        found = set()
        for x0 in xs:
            seen = {}; x = x0; i = 0
            while x not in seen and abs(x) < 10**12 and i < cap:
                seen[x] = i; x = T(x); i += 1
            if x in seen:
                cyc = []; y = x
                while True:
                    cyc.append(y); y = T(y)
                    if y == x: break
                found.add(tuple(sorted(cyc)))
        return sorted(found, key=lambda c: (len(c), c))
    c1 = cycles(T1, range(-20000, 20001)); cm = cycles(Tm, range(-20000, 20001))
    w(f"3x+1 cycles from starts in [-20000, 20000]: {[c if len(c) < 6 else (c[0], '...', c[-1], f'len {len(c)}') for c in c1]}\n")
    w(f"3x-1 cycles from starts in [-20000, 20000]: {[c if len(c) < 6 else (c[0], '...', c[-1], f'len {len(c)}') for c in cm]}\n")
    w(f"negation maps the 3x+1 list onto the 3x-1 list exactly: {sorted(tuple(sorted(-v for v in c)) for c in c1) == sorted(cm)}\n")

if __name__ == "__main__":
    main(open(sys.argv[1], "w"))
