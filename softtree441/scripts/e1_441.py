# Build 441 E1: the backward 3x+1 tree priced by the drift product P(y) = prod over the odd values from y down to 1 (excluded) of (1 + 1/(3x)).
# Landing identity 3^n x0' + B = 2^K has 2^K/(3^n x0') = P(x0) exactly, so (seed odd part coprime to 6 with radical r):
#    free soft landing (q > 1 with no factoring) <=> 6 r (1 - rho) < 1 <=> P < 6r/(6r - 1).
# usage: e1_441.py T NRAND BITS GENN OUT
import sys, math, random
sys.dont_write_bytecode = True
from fractions import Fraction as F
import gmpy2
from gmpy2 import mpz
T = int(sys.argv[1]); NRAND = int(sys.argv[2]); BITS = int(sys.argv[3]); GENN = int(sys.argv[4]); OUT = sys.argv[5]
out = []
def say(s): out.append(s); print(s, flush=True)
LOG65 = math.log(1.2)
def nxt(x):
    y = 3 * x + 1
    while y % 2 == 0: y //= 2
    return y
memo = {1: 0.0}
def logP(y):
    """sum of log(1 + 1/(3x)) over odd x on the path from odd y to 1 (1 excluded)"""
    stack = []
    while y not in memo: stack.append(y); y = nxt(y)
    v = memo[y]
    for x in reversed(stack): v += math.log1p(1 / (3 * x)); memo[x] = v
    return v
def P_exact(y):
    p = F(1)
    while y != 1: p *= F(3 * y + 1, 3 * y); y = nxt(y)
    return p
# A. the soft subtree below T
odd = [y for y in range(1, T, 2)]
soft = []; near = 0
for y in odd:
    lp = logP(y)
    if abs(lp - LOG65) < 1e-9:
        near += 1; s = P_exact(y) < F(6, 5)
    else: s = lp < LOG65
    if s: soft.append(y)
S = set(soft)
closed = all((nxt(y) in S) or nxt(y) == 1 for y in soft if y != 1 and nxt(y) < T)
say(f'E1.A soft subtree: odd y < {T} with P(y) < 6/5: {len(soft)} of {len(odd)} (share {len(soft) / len(odd):.4f}); near-boundary exact rechecks {near}')
say(f'   closed toward the root (if y is soft so is its next odd value when that value is below T; P only loses factors): {closed}  [PROVED: P(next) = P(y)/(1 + 1/(3y)) < P(y)]')
say(f'   smallest soft odd values: {soft[:30]}')
for k, last in ((2, 5), (4, 85), (5, 341), (7, 5461)):
    say(f'   landing through {last} -> 2^{2 * k}: final factor 1 + 1/{3 * last} = {1 + 1 / (3 * last):.6f}, budget left for the rest of the orbit {1.2 / (1 + 1 / (3 * last)):.6f}')
for d in (1000, 10000, 100000, 1000000):
    if d <= T:
        so = sum(1 for y in soft if y < d); od = d // 2
        nd3 = sum(1 for y in soft if y < d and y % 3 != 0)
        say(f'   below {d}: soft {so}/{od} odd = {so / od:.4f}; soft and not a multiple of 3 (a node with a parent): {nd3}')
# B. entry pricing: an orbit from far above enters the region below T at its first odd value y < T; soft <=> bulk * P(y) < 6/5
def run_seed(x0):
    x = mpz(x0)
    while x % 2 == 0: x >>= 1
    bulk = 0.0
    while x >= T:
        bulk += math.log1p(1 / (3 * float(x))) if x < 10 ** 300 else 1 / (3 * float(min(x, mpz(10) ** 300)))
        y = 3 * x + 1; x = y >> gmpy2.bit_scan1(y)
    return int(x), bulk
def price(seeds, name):
    ent = {}; soft_direct = 0; bulk_max = 0.0; bulk_sum = 0.0
    for s in seeds:
        y, bulk = run_seed(s)
        ent[y] = ent.get(y, 0) + 1
        bulk_max = max(bulk_max, bulk); bulk_sum += bulk
        if bulk + logP(y) < LOG65: soft_direct += 1
    n = len(seeds)
    pred_tail_only = sum(c for y, c in ent.items() if y in S) / n
    top = sorted(ent.items(), key=lambda t: -t[1])[:8]
    say(f'   {name}: {n} seeds; distinct entry points {len(ent)}; soft share (exact tail + bulk) {soft_direct / n:.4f}; tail-only price sum mu(y) [y soft] = {pred_tail_only:.4f}; bulk drift mean {bulk_sum / n:.2e}, max {bulk_max:.2e}; top entries {top}')
    return soft_direct / n, pred_tail_only
say(f'E1.B entry pricing at cutoff T = {T}:')
rng = random.Random(441)
rand = [rng.getrandbits(BITS) | 1 | (1 << (BITS - 1)) for _ in range(NRAND)]
r1 = price(rand, f'random odd {BITS}-bit seeds')
pow3 = [3 ** b for b in range(1, 1501)]
r2 = price(pow3, 'seeds 3^b, b <= 1500 (with merge-class repetition)')
# C. general seeds: the radical tax
say(f'E1.C general seeds 2..{GENN}: free soft <=> P(x0) < 6r/(6r - 1), r = radical of the part of x0 coprime to 6')
def rad6(x):
    while x % 2 == 0: x //= 2
    while x % 3 == 0: x //= 3
    r = 1; p = 5
    while p * p <= x:
        if x % p == 0:
            r *= p
            while x % p == 0: x //= p
        p += 2
    return r * (x if x > 1 else 1)
for N in sorted({5000, GENN}):
    drift_only = 0; free = 0; nondeg = 0; tax = 0
    for x0 in range(2, N + 1):
        y = x0
        while y % 2 == 0: y //= 2
        if y == 1: continue
        nondeg += 1
        lp = logP(y); r = rad6(x0)
        thr = math.log(6 * r / (6 * r - 1))
        if abs(lp - thr) < 1e-9: ok = P_exact(y) < F(6 * r, 6 * r - 1)
        else: ok = lp < thr
        d0 = lp < LOG65
        drift_only += d0; free += ok; tax += (d0 and not ok)
    say(f'   N = {N}: non-degenerate {nondeg}; drift-only soft (P < 6/5, as if r = 1) {drift_only} = {drift_only / nondeg:.4f}; free with the radical tax {free} = {free / nondeg:.4f}; killed by the tax {tax}')
# D. the top of the window: seeds in [N/2, N] only, to see the drift-only share approach the entry price
for N in (10 ** 4, 10 ** 5, 10 ** 6):
    if N > T * 100: continue
    lo = N // 2; c = 0; tot = 0
    for y in range(lo | 1, N, 2):
        tot += 1; c += logP(y) < LOG65
    say(f'E1.D odd seeds in [{lo}, {N}): drift-only soft share {c / tot:.4f}')
open(OUT, 'w').write('\n'.join(out) + '\n')
