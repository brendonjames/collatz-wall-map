#!/usr/bin/env python3
"""Build 362 P0 + E1 replay: the machine-to-cyclic inequality and the odd-base proof, step by step, with exact checks.
S1  |D_B(2^W P_k(b)) - D_B(P_k(b))| <= W + 2, independent of k (300 random (B, r, L, W, b));
S2  Psi(2^W P_k(b)) - k psi(b'') is exactly independent of k (any weights) -> the k -> infinity limit gives psi(b) <= psi(T b);
S3  odd L: v2(B^L - 1) = v2(B - 1) =: u; L = 2^t: v2 = v2(B^2 - 1) + t - 1;
S4  the attractor A_L = 2^v Z/(B^L - 1): x 2^W is a bijection on A_L (cycle equality), transient depth <= ceil(v/W) outside;
S5  cyclic separation psi(B^s0 2^u y + 2^u) = psi(2^u y) + psi(2^u) (random weights), and the covering condition 2^(v-u) >= B^(s0+r-1);
S6  the splice: for every m < 10^4, some 1 <= y <= 2^u has 2^u | B^K y + m, and Psi(B^K y + m) = Psi(y) + Psi(m) (random weights)."""
import sys, random
sys.path.insert(0, '/mnt/project-files/invariance323/scripts')
from invariance323 import counts, cyc_counts, digits

def v2(n): return (n & -n).bit_length() - 1
def Psi(x, w, B, r): return sum(w.get(k, 0) * c for k, c in counts(x, B, r).items())
def psi(b, L, w, B, r): return sum(w.get(k, 0) * c for k, c in cyc_counts(b, L, B, r).items())
def P(b, L, k, B): return b * (B ** (L * k) - 1) // (B ** L - 1)
rnd = random.Random(362)
ODD = (3, 5, 7, 9, 15)

# S1, S2
bad1 = bad2 = 0; maxdd = 0
for it in range(300):
    B = rnd.choice((2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 16)); r = rnd.randint(1, 3); L = rnd.randint(2 * r, 2 * r + 6); W = rnd.randint(1, 12)
    M = B ** L - 1; b = rnd.randint(1, M); w = {k: rnd.randint(-9, 9) for k in range(1, B ** r)}
    b2 = (2 ** W * b) % M or M
    diffs = []; dds = []
    for k in (3, 5, 8):
        x = P(b, L, k, B); y = 2 ** W * x
        dds.append(len(digits(y, B)) - len(digits(x, B)))
        diffs.append(Psi(y, w, B, r) - k * psi(b2, L, w, B, r))
    maxdd = max(maxdd, max(abs(d) for d in dds))
    if any(abs(d) > W + 2 for d in dds) or len(set(dds)) > 1: bad1 += 1
    if len(set(diffs)) > 1: bad2 += 1
print(f"S1 length drift: 300 random (B, r, L, W, b), k = 3, 5, 8: |D(2^W P_k) - D(P_k)| <= W + 2 and independent of k fails on {bad1} (max drift seen {maxdd})")
print(f"S2 Psi(2^W P_k(b)) - k psi(2^W b mod B^L - 1) independent of k (arbitrary weights): fails on {bad2} of 300")

# S3
ok3 = True
for B in ODD:
    u = v2(B - 1)
    for L in range(1, 40, 2): ok3 &= v2(B ** L - 1) == u
    for t in range(1, 8): ok3 &= v2(B ** (2 ** t) - 1) == v2(B * B - 1) + t - 1
print(f"S3 odd L: v2(B^L - 1) = v2(B - 1) (L < 40); L = 2^t: v2 = v2(B^2 - 1) + t - 1 (t <= 7); B in {ODD}: {ok3};  u = v2(B-1): " + ", ".join(f"B={B}: u={v2(B-1)}" for B in ODD))

# S4 attractor dynamics
ok4 = True; rows = []
for B in ODD:
    for L in (1, 2, 3, 4, 5, 6) if B ** 6 < 10 ** 7 else (1, 2, 3, 4):
        M = B ** L - 1; v = v2(M)
        for W in (1, 2, 3):
            A = [a for a in range(2 ** v, M + 1, 2 ** v)]
            img = sorted({(2 ** W * a) % M or M for a in A})
            ok4 &= img == A
            depth = 0
            for b in range(1, M + 1):
                x = b; d = 0
                while x % (2 ** v): x = (2 ** W * x) % M or M; d += 1
                depth = max(depth, d)
            ok4 &= depth <= -(-v // W)
            rows.append((B, L, v, W, depth))
print(f"S4 x2^W permutes A_L = 2^v Z/(B^L - 1) and every residue enters A_L within ceil(v/W) doublings: {ok4} ({len(rows)} (B, L, W) cases)")

# S5 separation + covering
bad5 = 0; cover = []
for B in ODD:
    u = v2(B - 1); c = 2 ** u; dc = len(digits(c, B))
    for r in (1, 2, 3):
        s0 = dc + r - 1
        t = 1
        while 2 ** (v2(B * B - 1) + t - 1 - u) < B ** (s0 + r - 1) + 1: t += 1
        L = 2 ** t; cover.append((B, r, L))
        if B ** L > 10 ** 60: continue
        M = B ** L - 1
        for it in range(20):
            w = {k: rnd.randint(-9, 9) for k in range(1, B ** r)}
            y = rnd.randint(1, (B ** (L - s0 - r + 1) - 1) // c)
            lhs = psi(B ** s0 * c * y + c, L, w, B, r); rhs = psi(c * y, L, w, B, r) + psi(c, L, w, B, r)
            bad5 += lhs != rhs
print(f"S5 cyclic separation psi(B^s0 2^u y + 2^u) = psi(2^u y) + psi(2^u) on random weights: fails on {bad5}; first L = 2^t with 2^(v-u) > B^(s0+r-1): {cover}")

# S6 splice
bad6 = 0
for B in ODD:
    u = v2(B - 1); c = 2 ** u
    for r in (1, 2):
        w = {k: rnd.randint(-9, 9) for k in range(1, B ** r)}
        for m in range(1, 10 ** 4):
            d = len(digits(m, B)); K = d + r - 1
            ys = [y for y in range(1, c + 1) if (B ** K * y + m) % c == 0]
            if not ys: bad6 += 1; continue
            y = ys[0]
            if Psi(B ** K * y + m, w, B, r) != Psi(y, w, B, r) + Psi(m, w, B, r): bad6 += 1
print(f"S6 splice: for every m < 10^4 (B odd, r = 1, 2) some 1 <= y <= 2^u has 2^u | B^K y + m, and gap additivity holds: fails on {bad6}")
