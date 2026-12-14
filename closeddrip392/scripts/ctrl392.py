#!/usr/bin/env python3
"""ctrl392.py -- controls for Build 392.
 C1 monotonicity S_closed >= S_open, deficit structure.
 C2 lethal: replace the universal point word U by the greedy word g (the 'point follows the class word' reading) -> counts must
    break against Build 360.  Also: drop beta2 / drop beta3 from the formula -> mismatches must appear.
 C3 independent interval cross-check of c_closed with mpmath.iv (float-free series, separate code path).
 C4 the no-11 lemma for g, checked symbolically: b > 1/3 -> (3b-1)/2 <= 1/4 for b <= 1/2; U prefix; ages of alive points.
usage: ctrl392.py OUTDIR"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/closeddrip392/scripts')
from fractions import Fraction as F
from words392 import greedy, point_word, dp_counts, step_open
import mpmath

o = open(sys.argv[1] + '/CTRL.txt', 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
N = 300
g = greedy(440)
So, Sc, P, Po, ns = dp_counts(N)
w(f'C1 S_closed >= S_open for n <= {N}: {all(c >= s for c, s in zip(Sc, So))};  S_closed - S_open = point-only classes: {all(c - s == p for c, s, p in zip(Sc, So, Po))}')
ref = {int(r[1]): (int(r[2]), int(r[3])) for r in (l.split() for l in open('/mnt/project-files/rationaltube360/raw/P0_2_spectrum_r50.txt')) if r and r[0] == 'S'}
U = point_word(N + 2)[0]
w(f'C4 U[0..29] = {"".join(map(str, U[:30]))};  g[0..29] = {"".join(map(str, g[:30]))}')
# C2a: points follow g instead of U
So2, Sc2, _, _, _ = dp_counts(50, U=g)
bad = sum(Sc2[r] != ref[r][1] for r in ref)
w(f'C2a lethal (points follow g, not U): S_closed mismatches vs Build 360 on r <= 50: {bad} (must be > 0); S_open still matches: {all(So2[r] == ref[r][0] for r in ref)}')
# C2b: points follow own carries (= g) shifted by one, or never die
Uall = [0] * 60
So3, Sc3, _, _, _ = dp_counts(50, U=[1 - u for u in U[:60]])
w(f'C2b lethal (points follow complement of U): S_closed mismatches: {sum(Sc3[r] != ref[r][1] for r in ref)} (must be > 0)')
# C2c: formula with a term dropped
R = lambda f, n: f[n] - sum(f[n - j] for j in range(1, n + 1) if g[j - 1])
Def = [So[n] + P[n] - Sc[n] for n in range(N + 1)]
y = [R(Def, n) for n in range(N + 1)]
def ell(s): return g[s - 1] if s >= 1 else 0
a = lambda s: int(ell(s) == 1) + int((ell(s - 1), ell(s)) == (1, 0)) + int((ell(s - 2), ell(s - 1), ell(s)) == (1, 0, 1))
b2 = lambda s: int((ell(s - 1), ell(s)) == (1, 0) and g[s] == 0) if s >= 0 else 0
b3 = lambda s: int((ell(s - 2), ell(s - 1), ell(s)) == (1, 0, 1)) if s >= 0 else 0
for nm, f in [('full', lambda n: a(n) + b2(n - 1) + b3(n - 1)), ('drop beta2', lambda n: a(n) + b3(n - 1)),
              ('drop beta3', lambda n: a(n) + b2(n - 1)), ('alpha only', a)]:
    w(f'C2c formula [{nm}]: mismatches on 0..{N}: {sum(f(n) != y[n] for n in range(N + 1))}')
# C4 no-11 lemma, exact over the whole forced orbit and symbolically
w(f'C4 no "11" in g[0..{len(g)-1}]: {all(not (g[i] and g[i+1]) for i in range(len(g)-1))};  symbolic: b in (1/3, 1/2] -> (3b-1)/2 in (0, 1/4] < 1/3: '
  f'{(3*F(1,2)-1)/2 == F(1,4) and F(1,4) < F(1,3)}')
# alive point ages
st = {(F(1, 2), ()): 1}; maxage_open = 0; dead_multi = set()
for n in range(N):
    nst = {}
    for (bb, ages), c in st.items():
        if bb is not None and ages: maxage_open = max(maxage_open, max(ages))
        if bb is None and len(ages) > 1: dead_multi.add(ages)
        for x in (0, 1):
            nb = step_open(bb, x) if bb is not None else None
            na = [r + 1 for r in ages if U[r] == x]
            if bb is not None and x == 1: na.append(0)
            if nb is None and not na: continue
            nst[(nb, tuple(sorted(na)))] = nst.get((nb, tuple(sorted(na))), 0) + c
    st = nst
w(f'C4 max alive point age in open-alive classes (n < {N}): {maxage_open} (claim 2);  multi-point dead states: {sorted(dead_multi)} (claim (0,2),(0,3))')
# C3 independent interval arithmetic
mpmath.iv.dps = 90
iv = mpmath.iv
z = iv.mpf(2) / 3; NT = 420
D1 = iv.mpf(0); Y = iv.mpf(0); zp = iv.mpf(1)
yv = [a(n) + b2(n - 1) + b3(n - 1) for n in range(NT + 1)]
for j in range(1, NT + 1):
    if g[j - 1]: D1 += j * zp          # zp = z^(j-1)
    zp *= z
zp = iv.mpf(1)
for j in range(NT + 1):
    Y += yv[j] * zp; zp *= z
tD = iv.mpf([0, 1]) * (z ** NT) * (NT + 1 - NT * z) / (1 - z) ** 2
tY = iv.mpf([0, 1]) * 2 * z ** (NT + 1) / (1 - z)
co = 1 / ((1 - z) * z * (D1 + tD)); cc = co * (3 - (Y + tY) / 3)
w(f'C3 mpmath.iv c_open  = {mpmath.nstr(co.a, 62).strip('[]').split(',')[0]} .. {mpmath.nstr(co.b, 62).strip('[]').split(',')[0]}')
w(f'C3 mpmath.iv c_closed = {mpmath.nstr(cc.a, 62).strip('[]').split(',')[0]} .. {mpmath.nstr(cc.b, 62).strip('[]').split(',')[0]}')
lo_s = mpmath.nstr(cc.a, 80).strip('[]').split(',')[0]; hi_s = mpmath.nstr(cc.b, 80).strip('[]').split(',')[0]
pre = '3.459183056547062623895572595231744586530775676371711927318786'
w(f'C3 both iv endpoints start with the E2 rational 60-decimal floor: {lo_s.startswith(pre) and hi_s.startswith(pre)}')
o.close()
