# Build 463 E1: exact greedy word g (greedy expansion of 3/2 in powers of 2/3), exact remainders r_q, and for every 1-position q the
# exact undershoot detour (crossing offsets J - q and lifetime), computed from r_q alone (one-parameter reduction, P0).
# Then the exact forbidden gap list, zero-run statistics, and the lifetime vs zero-run law.
# r_q = X_q / 2^q exactly with X_q an integer: r_0 = 3/2 -> X_0 = 3/2 is not integral, so we track r_q = X_q / 2^(q+1).
# usage: python3 -I -B scan463.py N OUT
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as F
N = int(sys.argv[1]); OUT = sys.argv[2]
H = F(3, 2)
# integer form: r_q = X_q / 2^(q+1); r_{q+1} = (3/2)(r_q - e) = 3 (X_q - e 2^(q+1)) / 2^(q+2)
X = 3; g = []; rs = []
for q in range(N):
    e = 1 if X >= (1 << (q + 1)) else 0      # r_q >= 1
    g.append(e); rs.append((X, q + 1))
    X = 3 * (X - e * (1 << (q + 1)))
assert all(0 <= x < 3 * (1 << (s - 1)) for x, s in rs[1:])    # every r_q in [0, 3/2)  (r_0 = 3/2 is the start; checked from q = 1)
def detour(r):
    """exact: returns (sorted crossing offsets, lifetime) for the undershoot at a 1-position with remainder r"""
    J = set(); life = 0
    stack = [(H * r, H, 1)]
    while stack:
        R0, mu, i = stack.pop()
        n0 = H * R0
        if n0 >= 3: life = max(life, i + 1)
        else: stack.append((n0, min(H * mu, H), i + 1))
        if min(R0, mu) <= 1: J.add(i + 1); life = max(life, i + 1)
        else:
            n1 = H * (R0 - 1)
            if n1 >= 3: life = max(life, i + 1)
            else: stack.append((n1, min(H * (mu - 1), H), i + 1))
        if i > 400: raise SystemExit('runaway detour')
    return sorted(J), life
ones = [q for q in range(N) if g[q] == 1]
reach = set(p + 1 for p in range(N) if g[p] == 0)   # overshoots
info = {}
for q in ones:
    X_q, s = rs[q]
    r = F(X_q, 1 << s) if q > 0 else F(3, 2)
    J, L = detour(r)
    info[q] = (J, L)
    for o in J: reach.add(q + o)
# a gap j <= N - 400 is settled (every detour that could land on it starts at q >= j - 400 > ... and is computed)
JM = N - 400
forb = [j for j in range(1, JM + 1) if j not in reach]
# zero runs after each 1
runs = []
for q in ones:
    k = q + 1; L = 0
    while k < N and g[k] == 0: L += 1; k += 1
    runs.append((q, L))
lifes = [info[q][1] for q in ones]
mxlife = max(lifes); qmx = ones[lifes.index(mxlife)]
by_run = {}
for (q, L) in runs:
    by_run.setdefault(L, []).append(info[q][1])
out = []
out.append(f'g computed exactly to N = {N} letters; ones {len(ones)}; gap list settled for j <= {JM}')
out.append(f'g prefix: ' + ''.join(map(str, g[:80])))
out.append(f'undershoot detours: max lifetime {mxlife} at q = {qmx} (zero run after it: {dict(runs)[qmx]}); first q with lifetime > 17: {next((q for q in ones if info[q][1] > 17), None)}')
out.append('lifetime vs the zero-run length L after the 1 (min..max lifetime, count): ' + ', '.join(f'L={L}: {min(v)}..{max(v)} ({len(v)})' for L, v in sorted(by_run.items())))
out.append('longest zero runs: ' + ', '.join(f'q={q} L={L}' for q, L in sorted(runs, key=lambda t: -t[1])[:8]))
rec = []; best = -1
for q, L in runs:
    if L > best: best = L; rec.append((q, L))
out.append('zero-run records (q, L): ' + ', '.join(f'({q}, {L})' for q, L in rec))
out.append(f'forbidden gaps j <= {JM}: {len(forb)}; first 70: {forb[:70]}')
for lo, hi in ((1, 1000), (1001, 5000), (5001, 10000), (10001, 20000), (20001, 50000), (50001, 100000)):
    if hi <= JM: out.append(f'   forbidden in [{lo}, {hi}]: {sum(1 for j in forb if lo <= j <= hi)} ({sum(1 for j in forb if lo <= j <= hi) / (hi - lo + 1):.4f})')
gaps = [b - a for a, b in zip(forb, forb[1:])]
out.append(f'largest gap between consecutive forbidden values: {max(gaps)} (after {forb[gaps.index(max(gaps))]})')
offs = sorted({o for q in ones for o in info[q][0]})
out.append(f'crossing offsets seen: {offs}')
open(OUT, 'w').write('\n'.join(out) + '\n')
import json
json.dump(dict(N=N, forb=forb, ones=ones[:5000], J={q: info[q][0] for q in ones[:3000]}, life={q: info[q][1] for q in ones[:3000]}), open(OUT.replace('.txt', '.json'), 'w'))
print('\n'.join(out))
