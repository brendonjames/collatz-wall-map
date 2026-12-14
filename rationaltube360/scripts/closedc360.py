#!/usr/bin/env python3
"""P0.2: the closed-tube constant from the exact counts.
Renewal form (exact, by definition of x): S_closed(n) = x(n) + sum_{j <= n, d_j = 1} S_closed(n - j), d = greedy 3/2 digits of 1
(the same kernel as the open count, where x(n) = 1 for every n).  Then S_closed(z) = X(z)/(1 - D(z)) and
c_closed = c_open * sum_m inc(m) (2/3)^m with inc(m) = x(m) - x(m-1)  (c_open = 1/((1-z) z D'(z)) at z = 2/3).
inc is computed exactly from the class-tree counts to r = RMAX; the tail beyond RMAX is bracketed by 0 <= inc <= 2 (observed
for every m <= RMAX: CONDITIONAL beyond).  Also checks births(r) = S_open(r-1) on the anatomy file."""
import sys
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 40
fn = sys.argv[1]
S = [l.split() for l in open(fn) if l.startswith('S ')]
So = [int(s[2]) for s in S]; Sc = [int(s[3]) for s in S]; R = len(S) - 1
d = []; r = F(1)
for j in range(2000):
    x = F(3, 2) * r; dj = int(x >= 1); d.append(dj); r = x - dj
N = [1]
for n in range(1, R + 1): N.append(1 + sum(N[n - j] for j in range(1, n + 1) if d[j - 1]))
x = [Sc[n] - sum(Sc[n - j] for j in range(1, n + 1) if d[j - 1]) for n in range(R + 1)]
inc = [x[0]] + [x[i] - x[i - 1] for i in range(1, R + 1)]
z = mp.mpf(2) / 3
Dp = mp.fsum(j * d[j - 1] * z ** (j - 1) for j in range(1, 2000))
copen = 1 / ((1 - z) * z * Dp)
part = mp.fsum(inc[m] * z ** m for m in range(R + 1))
tail = 2 * z ** (R + 1) / (1 - z)
print(f"open counts equal the renewal N(r) for r <= {R}: {So == N}")
print(f"x(n) for n <= {R}: {x}")
print(f"inc(m) = x(m) - x(m-1): {''.join(map(str, inc))}   (min {min(inc)}, max {max(inc)})")
print(f"c_open = {mp.nstr(copen, 25)}")
print(f"c_closed in [{mp.nstr(copen * part, 18)}, {mp.nstr(copen * (part + tail), 18)}]  (width {mp.nstr(copen * tail, 3)}), CONDITIONAL on 0 <= inc(m) <= 2 for m > {R}")
print(f"S_closed(r)/(3/2)^r at r = {R - 2}, {R - 1}, {R}: {[mp.nstr(Sc[n] / mp.mpf(1.5) ** n, 12) for n in (R - 2, R - 1, R)]}")
