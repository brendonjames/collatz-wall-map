#!/usr/bin/env python3
"""ctrl393.py -- controls for Build 393.
C1 base 4: p = 4 shares its prime with q = 2, so no denominator is a unit: no burn clock exists (and 4^m is a {0,1} word).
C2 critical 3/2 (z -> (3z + s)/2 on odd z, letters 1 / 3 mod 4): triadic starts A/3^m with A odd burn ONE 3 per step and
   every one relays forever (100% handoff); the kick of a C2 window integer is always 0.
C3 ghosts: centred fixed points are the 3-adic (5-adic) attractors: v_p(z_t - g) grows by 2 (1) per step on any relay that
   keeps the ghost's letter; the ghosts' own ancestors are all integers.
PLANT (lethal for the kick detector): a real point in the deep shadow of Build 319's K = 48 record integer (78 steps) must show
   k_t = 0 for t < 77, a nonzero kick at 77, z'_0 relaying 78 steps, and integer step-0 ancestors for t <= 77 only.
usage: ctrl393.py OUTDIR"""
import sys, random
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/nineadic393/scripts')
sys.path.insert(0, '/mnt/project-files/threeswitch335/scripts')
from fractions import Fraction as F
from lib393 import SYSD, relay, Tube, exact_orbit, kicks, vp, resid, frac_relay
from lib361 import y_relay
from bridge335 import relay_z

o = open(sys.argv[1] + '/CTRL.txt', 'w')
def w(x=''): o.write(x + '\n'); print(x, flush=True)
w(f'C1 base 4: 4^m is a {{0,1}} word for m <= 400: {all(set(format(4 ** m, "b")[1:]) <= {"0"} for m in range(401))};'
  f' gcd(4, 2) = 2, so no odd denominator survives a step as a unit power: there is no p-adic clock to read')
# C2
rng = random.Random(393); fails = 0; forever = 0; N = 2000
for _ in range(N):
    m = rng.randint(1, 20)
    A = rng.randrange(1, 10 ** 9) | 1
    while A % 3 == 0: A = rng.randrange(1, 10 ** 9) | 1
    z = F(A, 3 ** m); steps = 0; ok = True
    for t in range(m + 60):
        r = resid(z, 4)
        if r not in (1, 3): break
        s = -1 if r == 1 else 1
        if z.denominator != 1 and vp(z, 3) != -m + t: ok = False
        z = (3 * z + s) / 2; steps += 1
    fails += not ok; forever += steps == m + 60
w(f'C2 critical 3/2: {N} odd triadic starts A/3^m (m <= 20): valuation burns 1 per step (failures {fails}); relay all m + 60 steps: {forever} of {N}')
ints = all(len(relay_z('C2', z, 200)[0]) == 200 for z in range(1, 4001, 2))
w(f'   every odd integer z < 4000 relays 200 of 200 steps: {ints}  -> the window integer always hands off to the next one: k == 0, P(k = 0) = 1')
# C3
for name, gs in (('B32', (2, -2)), ('B5', (1, -1))):
    S = SYSD[name]; p, q, kick = S['p'], S['q'], S['kick']; pr = 3 if name == 'B32' else 5; st = 2 if name == 'B32' else 1
    for g in gs:
        s = S['inv'][g % q]
        z = F(g) + F(1, pr ** 4); vals = []
        for t in range(6):
            vals.append(vp(z - g, pr)); z = (p * z + kick * s) / q
        w(f'C3 {name} ghost z = {g} (letter {s}): start g + {pr}^-4, v_{pr}(z_t - g) = {vals}  (grows by {st} per step)')
# PLANT
d = None
for line in open('/mnt/project-files/pingpongtree319/raw/tree_K48.txt'):
    if line.startswith('deep w'): d = list(map(int, line.split()[4:]))
X = sum(x * 8 ** i for i, x in enumerate(d)); S = SYSD['B32']; q = 8; M = S['M']
sig, zm = y_relay('B32', X); m = len(sig)
Tb = Tube('B32', F(zm - M, q), F(zm + M, q)); Tb.run(300)
a, b, it, ln = Tb.P[len(Tb.P) // 2]
xi = q * F(a + b, 2 * Tb.den) * S['r'] ** Tb.t * S['r'] ** m
ns, ss, fr = exact_orbit('B32', xi.numerator, xi.denominator, m + Tb.t)
zp, ks = kicks('B32', ns, ss)
first_nz = next(t for t, k in enumerate(ks) if k != 0)
anc_int = []
for t in (1, 10, 40, 77, 78, 79, 85):
    z = F(zp[t])
    for u in range(t - 1, -1, -1): z = (8 * z - 2 * ss[u]) / 9
    anc_int.append((t, z.denominator == 1, vp(z, 3) if z.denominator != 1 else 0))
w(f'PLANT 319 K=48 record ({X.bit_length()} bits, relays {m} steps); real point from the depth-{m} shadow, {len(ns)} certified steps:')
w(f'   z\'_0 == record z_0: {zp[0] == X + 7};  first nonzero kick at t = {first_nz} (expect {m - 1}), k = {ks[first_nz]};  relay of z\'_0: {len(relay("B32", zp[0])[0])} steps')
w(f'   step-0 ancestor of z\'_t (t, integer?, v_3): {anc_int}')
o.close()
