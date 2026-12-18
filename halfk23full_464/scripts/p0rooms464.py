# Build 464 P0: birth rooms and the 1.4802.
# (a) exact ratios R(K) = nodes(K) / (4 3^(K-1)) for K <= 23 (387 to 22, this build's full K = 23), and their tail.
# (b) birth-state census from births464 (exact dyadic states), the room count per weight, mass concentration, and the
#     transfer prefactor P(K0) = 3^-K0 sum_births C(x) with C(x) = N_n(x)/(3/2)^n (438's definition) at n = 46 and 40.
# usage: python3 -I -B p0rooms464.py BIRTHS_FILE K23_FILE OUT
import sys, re
sys.dont_write_bytecode = True
from fractions import Fraction as Fr
BF, KF, OUT = sys.argv[1:4]
out = []
def say(s): out.append(s); print(s, flush=True)
ref = open('/mnt/project-files/sparsehalf387/raw/E1_halfopen_K22.txt').read()
nodes = {int(w): int(n) for w, n in re.findall(r'^w (\d+) ints \d+ nodes (\d+)', ref, re.M)}
k23 = open(KF).read()
n23 = {int(w): int(n) for w, n in re.findall(r'^w (\d+) ints \d+ nodes (\d+)', k23, re.M)}
full = 'completed 4255' in k23
if full and 23 in n23:
    for w in range(1, 23): assert n23[w] == nodes[w], w
    nodes[23] = n23[23]
say('P0.A exact ratios R(K) = nodes(K)/(4 3^(K-1)):' + (' (K = 23 from this build\'s complete run)' if 23 in nodes else ''))
R = {K: Fr(nodes[K], 4 * 3 ** (K - 1)) for K in sorted(nodes)}
for K in sorted(R):
    if K >= 12: say(f'   K={K}: {float(R[K]):.10f}' + (f'   diff from K-1: {float(R[K] - R[K - 1]):+.3e}' if K - 1 in R else ''))
# (b) births
N = {}; B = {}
for ln in open(BF):
    p = ln.split()
    if p[0] == 'N': N[int(p[1])] = int(p[2])
    elif p[0] == 'B': B.setdefault(int(p[1]), []).append((int(p[2]), int(p[3], 16)))
K0 = max(N)
ok = all(N[w] == nodes[w] for w in N)
say(f'P0.B birth census to K0 = {K0}: node counts equal 387 for every w <= {K0}: {ok}')
memo = {}
def Nn(x, n):
    if n == 0: return 1
    key = (x, n)
    if key in memo: return memo[key]
    v = Nn(min(3 * x, Fr(1)) / 2, n - 1)
    if 3 * x > 1: v += Nn((3 * x - 1) / 2, n - 1)
    memo[key] = v; return v
Cc = {}
def C(x, n):
    if (x, n) not in Cc: Cc[(x, n)] = Fr(Nn(x, n)) / Fr(3, 2) ** n
    return Cc[(x, n)]
allx = set()
for w in sorted(B):
    rows = B[w]; tot = sum(c for c, _ in rows)
    xs = sorted(((c, Fr(X, 1 << 300)) for c, X in rows), key=lambda t: -t[0])
    allx |= {x for _, x in xs}
    top = sum(c for c, _ in xs[:34]) / tot
    P46 = sum(c * C(x, 46) for c, x in xs) / 3 ** (w - 1); P40 = sum(c * C(x, 40) for c, x in xs) / 3 ** (w - 1)
    say(f'   births of weight {w}: {tot} births, {len(xs)} distinct rooms; share in the 34 biggest rooms {float(top):.6f}; P(K0={w - 1}) = {float(P46):.6f} (n = 40: {float(P40):.6f})')
say(f'   all rooms ever seen (weights <= {K0 + 1}): {len(allx)}; denominators of the rooms (log2): ' + str(sorted({x.denominator.bit_length() - 1 for x in allx})[:40]))
w = max(B); xs = sorted(((c, Fr(X, 1 << 300)) for c, X in B[w]), key=lambda t: -t[0])
tot = sum(c for c, _ in xs)
say(f'   the biggest rooms at weight {w} (x, share, C(x)): ' + '; '.join(f'{x} ({c / tot:.4f}, {float(C(x, 46)):.5f})' for c, x in xs[:12]))
open(OUT, 'w').write('\n'.join(out) + '\n')
