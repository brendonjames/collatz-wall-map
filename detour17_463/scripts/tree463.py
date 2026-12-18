# Build 463 P0/E1: the undershoot detour as a one-parameter exact interval tree in r = r_q.
# Reduction (PROVED in build463.md): at an undershoot at a 1-position q the detour state is exactly R0 = (3/2) r_q, mu = 3/2,
# where R0 is the start window's remainder and mu the smallest remainder among windows started after q (incl. the fresh one).
# Step with bit e: cross iff min(R0, mu) - e <= 0; else R0 <- (3/2)(R0 - e), mu <- min((3/2)(mu - e), 3/2); dead iff R0 >= 3.
# A crossing on bit index i (undershoot = index 0) is a crossing at offset j - q = i + 1.
# R0 = a r + b is affine in r, so every branch condition splits the r-interval at an exact rational point.
# Modes:
#   L LMAX      : for each zero-run length L = 1..LMAX after the 1 (r in I_L = [1 + (2/3)^(L+1), 1 + (2/3)^L) cut to [1, 3/2]),
#                 the full tree (it terminates because r stays away from 1): max lifetime and the set of crossing offsets.
#   depth D     : the whole range r in [1, 3/2], tree cut at bit index D: every crossing offset <= D that any r can produce.
# usage: python3 -I -B tree463.py MODE ARG OUT
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as F
H = F(3, 2)
MODE, ARG, OUT = sys.argv[1], int(sys.argv[2]), sys.argv[3]
def cut(I, x, side):
    lo, lc, hi, hc = I
    if side in ('lt', 'le'):
        if x < hi: hi, hc = x, side == 'le'
        elif x == hi: hc = hc and side == 'le'
    else:
        if x > lo: lo, lc = x, side == 'ge'
        elif x == lo: lc = lc and side == 'ge'
    if lo < hi or (lo == hi and lc and hc): return (lo, lc, hi, hc)
    return None
def run(I0, DMAX):
    offs = set(); life = 0; nodes = 0; cut_hit = False
    stack = [(I0, H, F(0), H, 1)]
    while stack:
        I, a, b, mu, i = stack.pop(); nodes += 1
        if i > DMAX: cut_hit = True; continue
        x = (2 - b) / a
        if cut(I, x, 'ge'): life = max(life, i + 1)
        A = cut(I, x, 'lt')
        if A: stack.append((A, H * a, H * b, min(H * mu, H), i + 1))
        if mu <= 1: offs.add(i + 1); life = max(life, i + 1); continue
        x1 = (1 - b) / a
        if cut(I, x1, 'le'): offs.add(i + 1); life = max(life, i + 1)
        Rm = cut(I, x1, 'gt')
        if Rm:
            x3 = (3 - b) / a
            if cut(Rm, x3, 'ge'): life = max(life, i + 1)
            A1 = cut(Rm, x3, 'lt')
            if A1: stack.append((A1, H * a, H * (b - 1), min(H * (mu - 1), H), i + 1))
    return offs, life, nodes, cut_hit
out = []
if MODE == 'L':
    for L in range(1, ARG + 1):
        lo = 1 + F(2, 3) ** (L + 1); hi = min(1 + F(2, 3) ** L, H)
        hc = (hi == H)
        if lo > H: continue
        offs, life, nodes, ch = run((lo, True, hi, hc), 10 ** 6)
        out.append(f'L={L:2d} r in [{float(lo):.12f}, {float(hi):.12f}{"]" if hc else ")"}: max lifetime {life} = L + {life - L}; offsets {sorted(offs)}; nodes {nodes}')
        print(out[-1], flush=True)
else:
    offs, life, nodes, ch = run((F(1), True, H, True), ARG)
    out.append(f'depth {ARG}: every r in [1, 3/2]; tree nodes {nodes}; crossing offsets <= {ARG} that occur: {sorted(offs)}')
    out.append(f'   offsets in [2, {ARG}] that NEVER occur for any r: {[o for o in range(2, ARG + 1) if o not in offs]}')
    print('\n'.join(out))
open(OUT, 'w').write('\n'.join(out) + '\n')
