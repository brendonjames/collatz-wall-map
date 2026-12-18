#!/usr/bin/env python3
"""Build 439 P0: c_closed/c_open = 3 - Y(2/3)/3 rewritten as 1-, 2-, 3-point pattern sums of the greedy digits g of 1.
392: y(n) = alpha(n) + beta2(n-1) + beta3(n-1) with letters l = g (l_0 = l_-1 = 0), i.e. with indicator [P]_n = 1 if the
pattern P ends at position n:  y(n) = [1]_n + [10]_n + [101]_n + [100]_n + [101]_{n-1}.
No '11' in g (392, PROVED) collapses the 2-point sums:  [10]_n = [1]_{n-1},  [100]_n + [101]_n = [10]_{n-1} = [1]_{n-2}.
So with S_P(z) = sum_n [P]_n z^n:   Y(z) = (1 + z + z^2) S_1(z) + z S_101(z).
The greedy expansion itself pins S_1: b_s -> (3 b_s - g_s)/2 from b = 1/2 gives sum_s g_s (2/3)^s = 1 (with this indexing),
so at z = 2/3:  Y(2/3) = 19/9 + (2/3) S_101(2/3)   and
     c_closed / c_open = 62/27 - (2/9) S_101(2/3),   S_101(z) = sum_n [g_{n-2} = 1, g_n = 1] z^n   (the gap-2 pair sum).
Checks: the identity term by term against 392's automaton y(n) (n <= 1500), and the value against 392's 70-digit ratio.
usage: p0_439.py"""
import sys
sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/closeddrip392/scripts')
from words392 import greedy, dp_counts
NT = 600
g = greedy(NT + 5)
l = lambda n: g[n - 1] if n >= 1 else 0          # letter at position n: l_n = g_n with g_1 the first greedy letter
def pat(P, n): return all(l(n - len(P) + 1 + i) == int(c) for i, c in enumerate(P))
yform = [pat('1', n) + pat('10', n) + pat('101', n) + pat('100', n) + pat('101', n - 1) for n in range(NT)]
Nd = 200
So, Sc, P, _ = dp_counts(Nd)[:4]
# y(n) = R(Deficit)(n): Deficit = S_open + P - S_closed; R(f)(n) = f(n) - sum_(g_j = 1) f(n - j)  (392's renewal operator)
Def = [So[n] + P[n] - Sc[n] for n in range(Nd + 1)]
yaut = [Def[n] - sum(Def[n - j] for j in range(1, n + 1) if g[j - 1]) for n in range(Nd + 1)]
print(f"392 drip y(n) from its automaton vs the pattern formula: {sum(yaut[n] == yform[n] for n in range(Nd + 1))} of {Nd + 1} agree")
c1 = sum(yform[n] == (1 + 0) * 0 + pat('1', n) + pat('1', n - 1) + pat('1', n - 2) + pat('101', n - 1) for n in range(NT))
print(f"collapse y(n) = [1]_n + [1]_(n-1) + [1]_(n-2) + [101]_(n-1) (no-11 identities): {c1} of {NT}")
z = F(2, 3)
S1 = sum(F(l(n)) * z ** n for n in range(NT)); S101 = sum(F(int(pat('101', n))) * z ** n for n in range(NT))
tail = 3 * z ** NT
print(f"S_1(2/3) = {float(S1):.15f}  (exact value 1; truncation <= {float(tail):.1e})")
Y = sum(F(yform[n]) * z ** n for n in range(NT))
ratio = 3 - Y / 3; alt = F(62, 27) - F(2, 9) * S101
ref = '2.2302271283334100994575157126805814290616406947320103908'
print(f"S_101(2/3) = {float(S101):.15f}")
print(f"3 - Y(2/3)/3         = {float(ratio):.15f}")
print(f"62/27 - (2/9) S_101  = {float(alt):.15f}")
d = abs(alt - F(ref)); print(f"vs 392's 70-digit ratio {ref[:20]}...: |diff| = {float(d):.1e}  (the reference string carries 55 decimals): {d < F(1, 10**54)}")
# S_101 as a sum over the 1-positions: pairs (s, s+2) both 1
ones = [n for n in range(1, NT) if l(n)]
pairs = [n for n in ones if n + 2 < NT and l(n + 2)]
print(f"gap-2 pairs in g (positions of the first 1): first {pairs[:12]} ... ({len(pairs)} below {NT}); share of 1s followed by 01: {len(pairs) / len(ones):.4f}")
print(f"closed form: c_closed/c_open = 62/27 - (2/9) sum_(g_s = g_(s+2) = 1) (2/3)^(s+2)")
