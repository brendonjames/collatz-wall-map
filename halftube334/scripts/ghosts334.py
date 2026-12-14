#!/usr/bin/env python3
"""E2  Ghosts and periodic phantoms of k -> ceil(3k/2) = (3k + eps)/2, eps = k mod 2 (2-adic parity for 2-adic k).
 (1) negative integers: orbits, cycles, and how long their parity words keep a nonempty half-tube interval.
 (2) every periodic word W^inf of period L <= 15 (W of length L) admissible for the half tube (every tail sum
     sum_s eps_(t+s) (2/3)^s < 3/2, i.e. all L cyclic shifts) or for the closed tube (<= 3/2):
     its unique 2-adic realiser k(W) = -c_W / (3^L - 2^L), c_W = sum_s eps_s 3^(L-1-s) 2^s, checked by stepping;
     its real offset delta(W) = (1/2) sum_s eps_s (2/3)^(s+1) / (1 - (2/3)^L)... (u = 2 delta = sum eps_s (2/3)^(s+1) periodically).
 (3) the theorem's two lines are checked on every word: k(W) <= 0 with equality iff W = 0^L."""
from fractions import Fraction as F
import sys
def parity2(q):                       # parity of a 2-adic integer given as a fraction with odd denominator
    return (q.numerator * pow(q.denominator, -1, 2)) % 2
def admissible(W, closed):
    L = len(W); den = 3 ** L - 2 ** L
    for t in range(L):
        # tail sum * (1 - (2/3)^L) * 3^L  =  sum_s eps_(t+s) 2^s 3^(L-s);   compare with (3/2) * den
        num = sum(W[(t + s) % L] * 2 ** s * 3 ** (L - s) for s in range(L))
        if (2 * num > 3 * den) if closed else (2 * num >= 3 * den): return False
    return True
def primitive(W):
    L = len(W)
    return all(W != W[d:] + W[:d] for d in range(1, L) if L % d == 0)
out = []; P = out.append
# (1) negative integers
P("(1) negative integer orbits of k -> ceil(3k/2):")
P("    k = 0 -> 0 (word 0^inf);  k = -1 -> -1 (word 1^inf, tail sum 3 > 3/2: dies at step 2 in either tube)")
P("    for k <= -2, |k| -> floor(3|k|/2) >= |k| + 1, so the orbit runs to -inf: the only negative cycles are {0} and {-1}.")
best = (0, None)
for k0 in range(-1, -200001, -1):
    k, A, B, t = k0, 0, 1, 0
    while True:
        D = 1 << (t + 1); eps = k & 1
        A2 = max(3 * A - eps * D, 0); B2 = min(3 * B - eps * D, D)
        k = (3 * k + eps) // 2; t += 1; A, B = A2, B2
        if A >= B: break
    if t > best[0]: best = (t, k0)
P(f"    half-open survival of the negative cells k0 in [-200000, -1]: longest T = {best[0]} at k0 = {best[1]} (no negative eternal cell)")
# (2) periodic words
P("(2) periodic parity words W^inf, period L <= 15:")
tot = {0: 0, 1: 0}; intk = {0: [], 1: []}
for closed in (0, 1):
    P(f"  {'closed [0,1/2]' if closed else 'half-open [0,1/2)'}:  L : #admissible primitive words, max k(W), min k(W), all k(W) <= 0, integer k(W)")
    for L in range(1, 16):
        cnt = 0; ks = []
        for m in range(1 << L):
            W = [(m >> s) & 1 for s in range(L)]
            if not primitive(W) or not admissible(W, closed): continue
            cnt += 1
            c = sum(W[s] * 3 ** (L - 1 - s) * 2 ** s for s in range(L)); den = 3 ** L - 2 ** L
            kW = F(-c, den)
            # check by stepping 2-adically that kW really reads W twice over
            q = kW
            for s in range(2 * L):
                assert parity2(q) == W[s % L]
                q = (3 * q + W[s % L]) / 2
            assert q == kW
            ks.append(kW)
            if kW.denominator == 1: intk[closed].append((''.join(map(str, W)), int(kW)))
        tot[closed] += cnt
        if ks: P(f"    L={L:2d}: {cnt:5d}   max {float(max(ks)):+.6f}   min {float(min(ks)):+.6f}   all <= 0: {all(k <= 0 for k in ks)}")
        else: P(f"    L={L:2d}: {cnt:5d}")
    P(f"    total admissible primitive periodic words L <= 15: {tot[closed]}; integer realisers: {intk[closed]}")
# examples
P("  examples (half-open): W, k(W), offset delta(W) = u/2 with u = sum_s eps_s (2/3)^(s+1) over the periodic word")
for Ws in ('0', '100', '1000', '10100', '100100', '1001000'):
    W = list(map(int, Ws)); L = len(W)
    c = sum(W[s] * 3 ** (L - 1 - s) * 2 ** s for s in range(L)); kW = F(-c, 3 ** L - 2 ** L)
    u = sum(W[s] * F(2, 3) ** (s + 1) for s in range(L)) / (1 - F(2, 3) ** L)
    P(f"    ({Ws})^inf: admissible {admissible(W, 0)}; k(W) = {kW}; delta(W) = {u / 2} = {float(u / 2):.6f}")
print("\n".join(out))
