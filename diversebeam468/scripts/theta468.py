#!/usr/bin/env python3
"""Build 468 E2b: the D = 1 sibling-pack clustering index from the letter map, built from scratch.
(1) Inside the pure cone the FIRST letter of every seed is L or l (H needs 1 <= FL[0] = 0, S needs 2 <= FL[1] = 1: both dead).
    L-images are = 4 mod 9 and l-images = 0 mod 9, each injective, so two cone seeds NEVER share their first image:
    D = 1 kinship is exactly parent -> child (Y = T(X) also on the list).
(2) The child's cone budget: X lives on (U + 2, Kb + 3), the child on (U, Kb).  FL[U + 2] - 3 = FL[U] + [frac(U log2 3) >= 0.83007],
    so the child has the SAME budget except at the 'spare unit' U's.  p_cut = P(child lives exactly T - 1 | parent lives T)
    is computed by an exact DP over cone words that carries both budgets.
(3) Cluster model: above a high level the record overshoot G is geometric, P(G >= g) = rho^g; each generation keeps the chain
    with prob p = p_range * p_cut (p_range = P(child < 2^B) = 8/9).  E[cluster] = 1/(1 - rho p), theta = 1 - rho p.
Writes raw/E2_theta.txt; compares with 433's measured theta (0.70-0.88) and with the parent-child count on 433's top lists."""
import sys, os, math
sys.dont_write_bytecode = True
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
out = open(os.path.join(RAW, 'E2_theta.txt'), 'w')
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')
FL = [(3 ** u).bit_length() - 1 for u in range(400)]
LET = [(1, 0, Fr(1, 2)), (2, 1, Fr(1, 4)), (3, 2, Fr(1, 8)), (3, 2, Fr(1, 8))]   # (dK, dU, weight)
P(f'first letter: H alive? {1 <= FL[0]}  S alive? {2 <= FL[1]}  L/l alive? {3 <= FL[2]}')
P(f'L-images mod 9: {sorted({((9 * x + 5) // 8) % 9 for x in range(3, 8000, 8)})}; l-images mod 9: {sorted({((9 * x + 9) // 8) % 9 for x in range(7, 8000, 8)})}')
# DP: state (U, Kb, childalive) for the parent's word AFTER its first letter; parent at (U+2, Kb+3)
TM = 40
st = {(0, 0, 1): Fr(1)}   # child coordinates (U, Kb); parent = (U + 2, Kb + 3)
surv = []; both = []
for t in range(TM):
    nxt = {}
    for (u, k, ca), w in st.items():
        for dK, dU, lw in LET:
            u2, k2 = u + dU, k + dK
            if k2 + 3 > FL[u2 + 2]: continue        # parent dies
            ca2 = ca and (k2 <= FL[u2])
            key = (u2, k2, int(ca2)); nxt[key] = nxt.get(key, 0) + w * lw
    st = nxt
    s = sum(st.values()); b = sum(v for (u, k, ca), v in st.items() if ca)
    surv.append(s); both.append(b)
P('t (returns after the first)  P(parent alive)  P(child alive too | parent alive)')
for t in (4, 9, 14, 19, 24, 29, 34, 39):
    P(f'  {t + 1:2d}  {float(surv[t]):.6e}  {float(both[t] / surv[t]):.4f}')
rho = 0.5106658
pc = float(both[24] / surv[24])
for pr_name, pr in (('8/9', 8 / 9),):
    p = pr * pc
    P(f'p_cut(T ~ 25) = {pc:.4f}; p_range = {pr_name}; p = {p:.4f}; theta_pred = 1 - rho p = {1 - rho * p:.3f}; predicted record shift ln(theta)/ln(1/rho) = {math.log(1 - rho * p) / math.log(1 / rho):+.2f}')
# compare with the parent-child structure of 433's top lists
def step(y):
    if y % 2 == 0: return y // 2
    if y % 4 == 1: return (3 * y + 1) // 4
    if y % 8 == 3: return (9 * y + 5) // 8
    return (9 * y + 9) // 8
for l in open('/mnt/project-files/b32cone433/raw/E1_census_B32.txt'):
    if not l.startswith('TOP'): continue
    p = l.split(); key = p[1]; seeds = {int(a.split(':')[0]): int(a.split(':')[1]) for a in p[2:]}
    edges = sum(1 for x in seeds if step(x) in seeds)
    eq = sum(1 for x in seeds if step(x) in seeds and seeds[step(x)] == seeds[x] - 1)
    P(f'433 {key}: {len(seeds)} seeds, parent->child pairs inside the list {edges} (child life = parent - 1 in {eq}); families by pairs = {len(seeds) - edges} -> theta {(len(seeds) - edges) / len(seeds):.2f}')
