"""Build 327 E1.1: zero-desert witnesses from Build 300's slice N = 2^(3m+2) - 9 on the B32 relay.
A depth-j node of the relay tree is an integer r < 8^j whose relay runs >= j steps; its zero desert is the number of further
steps the integer r itself relays (appended digits all 0, zero weight cost).  N < 8^(m+1) relays m + l steps (l = post-seam
overrun >= 2), so N is a depth-(m+1) node with desert l - 1, and M_k(N; rho) >= rho^0 = 1 for all k <= l - 1, every rho.
Checks: (a) relay length of N exactly, record overruns for m <= MMAX; (b) for m + 1 <= 22 the desert matches the C census
(desert_B32.txt holds a node with at least that desert at depth m+1); (c) M_k(N) >= 1 exactly with Fractions at rho = 1/2 for
the record witnesses (sum over the full subtree, k = desert)."""
import sys
from fractions import Fraction as Fr
RAW = sys.argv[1]; MMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
def ok(y): return y % 4 == 3
def step(y): return (9 * y + 5) // 8 if y % 8 == 3 else (9 * y + 9) // 8
def relay(y):
    n = 0
    while ok(y): y = step(y); n += 1
    return n
out = []
def say(s): print(s); out.append(s)
say('E1.1 zero-desert witnesses N = 2^(3m+2) - 9 (B32), relay length m + l, desert at depth m+1 = l - 1')
best = 0; recs = []
for m in range(1, MMAX + 1):
    N = (1 << (3 * m + 2)) - 9
    L = relay(N); l = L - m
    assert N < 8 ** (m + 1) and L >= m + 1, (m, L)
    if l - 1 > best: best = l - 1; recs.append((m, l - 1)); say(f'  m = {m}: relay {L} = m + {l}; node at depth {m+1} with desert {l-1}')
# (b) compare with C census
from collections import defaultdict
D = defaultdict(dict)
for line in open(f'{RAW}/desert_B32.txt'):
    j, d, c = map(int, line.split()); D[j][d] = c
chk = 0
for m in range(1, 22):
    N = (1 << (3 * m + 2)) - 9; d = relay(N) - (m + 1)
    assert d in D[m + 1] and max(D[m + 1]) >= d; chk += 1
say(f'  C census cross-check (depth <= 22): every witness desert appears in desert_B32.txt at its depth: {chk}/{chk} OK')
# (c) exact M_k >= 1 at rho = 1/2 for the small record witnesses: brute subtree sum
def Mk(r, j, k, rho):
    y = r
    for _ in range(j): y = step(y)          # image of the integer r after j steps (= exact node image)
    tot = Fr(0)
    def go(yy, dep, dw):
        nonlocal tot
        if dep == k: tot += rho ** dw; return
        for t in range(8):
            z = yy + t * 9 ** (j + dep)
            if ok(z): go(step(z), dep + 1, dw + bin(t).count('1'))
    go(y, 0, 0); return tot
for m, d in recs:
    if m + 1 + d > 16: break
    v = Mk((1 << (3 * m + 2)) - 9, m + 1, d, Fr(1, 2))
    assert v >= 1
    say(f'  exact M_{d}(N_{m}; 1/2) = {float(v):.6f} >= 1  ({v})')
open(f'{RAW}/E1_desert.txt', 'w').write('\n'.join(out) + '\n')
