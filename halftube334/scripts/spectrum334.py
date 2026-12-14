#!/usr/bin/env python3
"""E1.2  S(r) = number of residue classes R mod 2^r still alive after r steps (= number of admissible parity words of length r).
 (a) direct count by walking the class tree with exact template constants (half-open and closed), r <= RMAX;
 (b) the renewal count from the greedy 3/2-digit expansion of 1:  d_1 d_2 ... with r_0 = 1, d_j = floor(3 r_(j-1)/2),
     r_j = 3 r_(j-1)/2 - d_j.  A word of length n is admissible iff it is the n-prefix of that expansion, or it agrees with it
     up to a first place j where the word has 0 and the expansion has 1, followed by ANY admissible word of length n - j:
         N(n) = 1 + sum_{j <= n, d_j = 1} N(n - j).
 (c) the constant: N(n) ~ c (3/2)^n with c = 1 / ((1 - z) z D'(z)) at z = 2/3, D(z) = sum_j d_j z^j."""
import sys
from fractions import Fraction as F
RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 28
def count(closed, rmax):
    S = [0] * (rmax + 1)
    # node: list of branches (k, A, B) at step t, D = 2^(t+1); template: child c adds c*3^t to every k
    stack = [(0, [(0, 0, 1)])]
    while stack:
        t, br = stack.pop()
        S[t] += 1
        if t == rmax: continue
        D = 1 << (t + 1)
        for c in (0, 1):
            nb = []
            for (k, A, B) in br:
                k += c * 3 ** t; eps = k & 1
                if closed and eps == 1 and A == 0: nb.append(((3 * k - 1) // 2, D, D))
                A2 = max(3 * A - eps * D, 0); B2 = min(3 * B - eps * D, D)
                if (A2 <= B2) if closed else (A2 < B2): nb.append(((3 * k + eps) // 2, A2, B2))
            if nb: stack.append((t + 1, nb))
    return S
d = []; r = F(1)
for j in range(400):
    x = F(3, 2) * r; dj = int(x >= 1); d.append(dj); r = x - dj
N = [1]
for n in range(1, 401): N.append(1 + sum(N[n - j] for j in range(1, n + 1) if d[j - 1] == 1))
z = F(2, 3); Dp = sum(j * d[j - 1] * float(z) ** (j - 1) for j in range(1, 400))
c = 1 / ((1 - 2 / 3) * (2 / 3) * Dp)
So = count(0, RMAX); Sc = count(1, RMAX)
print("greedy 3/2 digits of 1 (first 80):", ''.join(map(str, d[:80])))
print(f"{'r':>3} {'S_open(r)':>12} {'renewal N(r)':>14} {'S_open/(3/2)^r':>16} {'S_closed(r)':>12} {'S_closed/(3/2)^r':>17} {'S(r+1)/S(r)':>12}")
for t in range(RMAX + 1):
    rat = So[t + 1] / So[t] if t < RMAX else float('nan')
    print(f"{t:>3} {So[t]:>12} {N[t]:>14} {So[t] / 1.5 ** t:>16.6f} {Sc[t]:>12} {Sc[t] / 1.5 ** t:>17.6f} {rat:>12.6f}")
print("direct count == renewal count for every r <= RMAX:", all(So[t] == N[t] for t in range(RMAX + 1)))
print("renewal N(r)/(3/2)^r at r = 50, 100, 200, 400:", [f"{N[n] / 1.5 ** n:.10f}" for n in (50, 100, 200, 400)])
print(f"closed-form constant c = 1/((1 - z) z D'(z)) at z = 2/3: {c:.10f}")
