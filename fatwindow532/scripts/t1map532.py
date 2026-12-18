#!/usr/bin/env python3
"""Build 532 P0/E1: the 1-to-1 return map T_1 on [1, 3/2) and its exact invariant density.
Full map (492): F(r) = (3/2)(r - g), g = [r >= 1], on [0, 3/2); g = the greedy word of r_0 = 3/2, r_t = N_t / 2^(t+1), N_t odd.
T_1 = first return of F to [1, 3/2):  T_1(r) = (3/2)^(L+1) (r - 1) on I_L = [1 + (2/3)^(L+1), 1 + (2/3)^L) (L >= 1; I_1 is cut at 3/2 and maps onto [1, 9/8)).
Density (PROVED in build532.md):  h(y) = sum_(t >= 0) (2/3)^t [y < r_t]  is F-invariant on [0, 3/2); its restriction to [1, 3/2) is T_1-invariant,
and only the t with g_t = 1 contribute there.  So the jumps of the T_1 density sit exactly on g's own 1-remainders (3/2, 9/8, 729/512, ...).
This script: (a) exact rational truncation at t <= TMAX with a tail bound; (b) checks P h = h for F and P_1 h = h for T_1 at random rational points;
(c) checks the queue's 2-piece guess and shows where it breaks; (d) predicts I_L shares, 1-density, mechanism shares, and compares with 492.
usage: t1map532.py TMAX NLET OUT.txt OUT.json"""
import sys, json, random, math
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
TMAX, NLET = int(sys.argv[1]), int(sys.argv[2]); out = []; say = lambda s: (print(s, flush=True), out.append(s))
H = Fr(3, 2); TW = Fr(2, 3)
# g and remainders, exact integers
N = 3; g = []; r = []
for t in range(max(TMAX, NLET) + 1):
    D = 1 << (t + 1); gt = 1 if N >= D else 0; g.append(gt)
    if t <= TMAX: r.append(Fr(N, D))
    N = 3 * (N - gt * D)
say(f'g: first 40 letters {"".join(map(str, g[:40]))}; ones among {NLET} letters: {sum(g[:NLET])} (density {sum(g[:NLET]) / NLET:.6f})')
ones = [t for t in range(TMAX + 1) if g[t]]
say(f'1-remainders of g (the jump points of the T_1 density): ' + ', '.join(str(r[t]) for t in ones[:6]) + ', ...')
tail = TW ** (TMAX + 1) * 3        # sum_(t > TMAX) (2/3)^t
def h(y):
    return sum(TW ** t for t in range(TMAX + 1) if y < r[t])
def h1(y):   # restricted to [1, 3/2): only the ones
    return sum(TW ** t for t in ones if y < r[t])
def PF(y):   # full-map transfer
    s = TW * h(TW * y)
    if y < Fr(3, 4): s += TW * h(1 + TW * y)
    return s
def P1(y, Lmax):
    s = Fr(0)
    for L in range(1, Lmax + 1):
        if L == 1 and not (y < Fr(9, 8)): continue
        s += TW ** (L + 1) * h1(1 + TW ** (L + 1) * y)
    return s
random.seed(532); worstF = worst1 = Fr(0)
for _ in range(40):
    y = Fr(random.randrange(1, 10 ** 6), 10 ** 6) * Fr(3, 2)
    worstF = max(worstF, abs(PF(y) - h(y)))
    y1 = 1 + Fr(random.randrange(0, 10 ** 6), 10 ** 6) / 2
    worst1 = max(worst1, abs(P1(y1, TMAX) - h1(y1)))
say(f'(b) F-invariance: max |P h - h| at 40 random rationals = {float(worstF):.2e} (truncation tail <= {float(tail):.2e})')
say(f'    T_1-invariance: max |P_1 h - h| at 40 random rationals in [1, 3/2) = {float(worst1):.2e}')
# (c) the 2-piece guess c1 on [1, 9/8), c2 on [9/8, 3/2): P_1 of it at y just below / above 729/512
def P1_2piece(y, c1, c2, Lmax=200):
    s = Fr(0)
    for L in range(1, Lmax + 1):
        if L == 1 and not (y < Fr(9, 8)): continue
        x = 1 + TW ** (L + 1) * y; s += TW ** (L + 1) * (c1 if x < Fr(9, 8) else c2)
    return s
a_, b_ = P1_2piece(Fr(13, 10), 1, 0), P1_2piece(Fr(145, 100), 1, 0)
say(f'(c) 2-piece guess: the c_1-weight that P_1 sends to y in [9/8, 3/2) is {float(a_):.6f} at y = 1.30 but {float(b_):.6f} at y = 1.45: '
    f'it jumps at y = 729/512 = {729 / 512:.6f} (where 1 + (2/3)^6 y crosses 9/8), so no 2-piece constant density is invariant')
# (d) predictions
Z1 = sum(TW ** t * (r[t] - 1) for t in ones)          # integral of h over [1, 3/2): sum (2/3)^t (r_t - 1)
Zf = sum(TW ** t * r[t] for t in range(TMAX + 1))     # integral over [0, 3/2)
def mass(lo, hi):   # integral of h1 over [lo, hi) within [1, 3/2)
    return sum(TW ** t * max(Fr(0), min(hi, r[t]) - lo) for t in ones if r[t] > lo)
def IL(L): return (max(Fr(1), 1 + TW ** (L + 1)), min(H, 1 + TW ** L))
mu = {L: mass(*IL(L)) / Z1 for L in range(1, 120)}
dens_kac = 1 / sum((L + 1) * m for L, m in mu.items())
dens_full = Z1 / Zf
say(f'(d) 1-density predicted: mass of [1, 3/2) under h = {float(dens_full):.6f}; return-time form 1/E[L+1] = {float(dens_kac):.6f}; '
    f'g measured {sum(g[:NLET]) / NLET:.6f}')
# observed I_L frequencies along g's 1s (L = zeros after the 1)
runs = {}; last = None
for t in range(NLET):
    if g[t]:
        if last is not None: runs[t - last - 1] = runs.get(t - last - 1, 0) + 1
        last = t
nr = sum(runs.values())
say('    run class L: predicted share mu(I_L) vs observed share of g\'s 1s (first NLET letters)')
for L in list(range(1, 12)) + [14, 16, 20, 26]:
    say(f'      L = {L:2d}: predicted {float(mu[L]):.6f}   observed {runs.get(L, 0) / nr:.6f}  ({runs.get(L, 0)} runs)')
# mechanism shares (492's classes): I_2 uncovered [4/3, 13/9); I_8 uncovered = I_8 minus [20195/19683, 6758/6561); I_11, I_14 all; I_16, I_26 by share
m2 = mass(Fr(4, 3), Fr(13, 9)) / Z1
lo8, hi8 = IL(8); m8 = (mass(lo8, hi8) - mass(Fr(20195, 19683), Fr(6758, 6561))) / Z1
m11, m14 = mu[11], mu[14]; m16, m26 = Fr(4630, 10000) * mu[16], Fr(5948, 10000) * mu[26]
rate = m2 + m8 + m11 + m14 + m16 + m26
say(f'    forbidding 1s per 1 of g: predicted {float(rate):.6f} (I_2 part {float(m2):.6f}, I_8 {float(m8):.6f}, I_11 {float(m11):.6f}, I_14 {float(m14):.6f}, I_16/26 by share)')
say(f'    two-zero share of F: predicted {float(m2 / rate):.4f}   (492 measured 8002 / 9511 = {8002 / 9511:.4f})')
say(f'    seeded share of F  : predicted {float((m11 + m14) / rate):.4f}   (492 measured 541 / 9511 = {541 / 9511:.4f})')
say(f'    forbidden gaps per letter: predicted {float(rate * dens_full):.6f}   (492: 9511 / 199600 = {9511 / 199600:.6f})')
res = dict(TMAX=TMAX, NLET=NLET, invF=float(worstF), inv1=float(worst1), tail=float(tail), dens=float(dens_full), dens_kac=float(dens_kac), dens_obs=sum(g[:NLET]) / NLET,
           mu={L: float(m) for L, m in mu.items() if L <= 40}, obs={L: runs.get(L, 0) / nr for L in range(1, 41)}, two=float(m2 / rate), seeded=float((m11 + m14) / rate),
           rate=float(rate), perletter=float(rate * dens_full), jumps=[str(r[t]) for t in ones[:8]], twopiece=(float(a_), float(b_)))
json.dump(res, open(sys.argv[4], 'w'), indent=1); open(sys.argv[3], 'w').write('\n'.join(out) + '\n')
