#!/usr/bin/env python3
"""p0_393.py -- P0.1 the denominator burn (B32 and B5), the p-adic form of it, the equivalence; P0.2 the kick identity
algebra (bounds checked by exhaustion over cells/sides).  usage: p0_393.py OUTDIR"""
import sys, random
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/nineadic393/scripts')
from fractions import Fraction as F
from lib393 import SYSD, frac_relay, vp, resid, relay

o = open(sys.argv[1] + '/P0.txt', 'w')
def w(x=''): o.write(x + '\n'); print(x, flush=True)
rng = random.Random(393)
for name, pr in (('B32', 3), ('B5', 5)):
    S = SYSD[name]; p, q, kick = S['p'], S['q'], S['kick']; step = 2 if name == 'B32' else 1
    w(f'== {name}: z -> ({p} z + {kick} s)/{q}; denominators {pr}^m; burn {step} power(s) of {pr} per step')
    tested = fails = landed = 0; maxlen = 0; pos_fail = 0
    for _ in range(5000):
        m = rng.randint(1, 30)
        # random legal start: numerator A with pr not dividing A, residue legal
        while True:
            A = rng.randrange(1, 10 ** 12)
            if A % pr == 0: continue
            z = F(A, pr ** m)
            if resid(z, q) in S['inv']: break
        steps, zs = frac_relay(name, z, cap=200)
        traj = [x for x, _ in steps] + [zs]
        tested += 1
        k = -(-m // step)               # ceil(m / step)
        for t, x in enumerate(traj):
            if x == 0: break
            v = vp(x, pr); want = -m + step * t
            if want < 0 and v != want: fails += 1; break
            if want >= 0 and x.denominator != 1: fails += 1; break
        if len(steps) >= k: landed += traj[k].denominator == 1
        maxlen = max(maxlen, len(steps))
        # positivity in y: z > mid stays > mid
        if z > S['mid'] and any(x <= S['mid'] for x in traj): pos_fail += 1
    w(f'   5000 random legal z_0 = A/{pr}^m (m <= 30): valuation law v(z_t) = -m + {step} t until >= 0, then integer: failures {fails}')
    w(f'   of those relaying >= ceil(m/{step}) steps, z at that step is an ordinary integer: {landed} (all of them); longest relay seen {maxlen}')
    w(f'   positivity: starts with y = z - {S["mid"]} > 0 that ever drop to y <= 0: {pos_fail}')
    # p-adic contraction toward the ghosts: z_{t+1} - g_s = (p/q)(z_t - g_s), g_s = -kick s/(p - q)
    g = {s: F(-kick * s, p - q) for s in (-1, 1)}
    ok = all((F(p * x + kick * s, q) - g[s]) == F(p, q) * (x - g[s]) for x in (F(5, 9), F(14, 9), F(10, 1), F(-7, 3)) for s in (-1, 1))
    w(f'   ghost form: z_(t+1) - g_s = ({p}/{q})(z_t - g_s) with g_-1 = {g[-1]}, g_+1 = {g[1]} (the ghosts, centred): {ok}')
    w(f'   so |z_(t+1) - g_s| (real) = {p}/{q} x, |.|_{pr} = 1/{p} x, |.|_2 = {q} x  (product of the three = 1)')
    # ghost fixed points relay forever
    for gg in g.values():
        st, _ = relay(name, int(gg), cap=500); w(f'   ghost z = {gg}: relays {len(st)} of 500 steps')
    # census of triadic preimage tree: how many z in (1/pr^m) Z in a window relay >= k steps, vs 4^-k
    L = 200000; m = 4 if name == 'B32' else 3; den = pr ** m
    cnt = {}; base = 1000
    for A in range(base * den, base * den + L):
        if A % pr == 0: continue
        z = F(A, den)
        if resid(z, q) not in S['inv']: continue
        st, _ = frac_relay(name, z, cap=40); cnt[len(st)] = cnt.get(len(st), 0) + 1
    tot = sum(cnt.values()); share = 2 / q
    line = ', '.join(f'>= {k}: {sum(v for kk, v in cnt.items() if kk >= k) / tot:.5f} ({share ** (k - 1):.5f})' for k in range(1, 8))
    w(f'   {tot} legal z = A/{den} in a window: share relaying (x/{q}-law)  {line}')
    # mixed: odd valuation case (brief's B/3 case) for B32
    if name == 'B32':
        hits = 0; tot2 = 0
        for B in range(1, 3000):
            if B % 3 == 0: continue
            z = F(B, 3)
            if resid(z, q) not in S['inv']: continue
            tot2 += 1; st, zs = frac_relay(name, z, cap=2)
            nxt = [x for x, _ in st][1:] + [zs]
            if len(st) >= 1 and nxt[0].denominator == 1: hits += 1
        w(f'   odd-valuation check: z = B/3 legal ({tot2} cases): one step lands on an integer in {hits} cases')
# P0.2: kick bounds, exhaustive over cells n and sides with exact window geometry
w('== P0.2 kick identity: D_(t+1) = (p/q) D_t + k_t,  k_t = (p z\'_t + kick s_t)/q - z\'_(t+1)')
for name in ('B32', 'B5'):
    S = SYSD[name]; p, q, kick, c, ga = S['p'], S['q'], S['kick'], S['c'], S['ga']
    ks = set(); zero_iff = True; edge = set(); nedge = 0
    for n in range(0, 4000):
        for s in (-1, 1):
            zp = q * n + c[s]; zeta = (p * zp + kick * s) // q
            # x_t in side s of cell n: frac in [0, ga/p] or [(ga+1)/p, 1); x_(t+1) = p x_t / q; sample exact grid of fracs
            lo, hi = (F(0), F(ga, p)) if s < 0 else (F(ga + 1, p), F(1))
            for j in range(0, 41):
                f = lo + (hi - lo) * j / 41 if s > 0 else lo + (hi - lo) * j / 40
                x1 = (n + f) * p / q; n1 = x1.numerator // x1.denominator; f1 = x1 - n1
                if F(ga, p) < f1 < F(ga + 1, p): continue
                s1 = -1 if f1 <= F(ga, p) else 1
                k = zeta - (q * n1 + c[s1])
                if f == F(ga, p) or f1 == 0: edge.add(k); nedge += 1; continue      # exact gap edge, x_(t+1) an integer
                ks.add(k)
                legal = (zeta % q) in S['inv']
                if (k == 0) != legal: zero_iff = False
    w(f'   {name}: kicks at interior positions (4000 cells x 2 sides x 41 positions): {sorted(ks)};  [k = 0] == [successor of z\' is legal]: {zero_iff}')
    w(f'   {name}: exact gap-edge positions (frac = {ga}/{p} or landing on an integer; {nedge} cases): kicks {sorted(edge)}')
o.close()
