#!/usr/bin/env python3
"""e1b_393.py -- (1) the 9-adic size of the step-0 ancestor of every mid-flight integer z'_t along xi***:
pull z'_t back exactly along xi's own sides, z_(s-1) = (8 z_s - 2 s_(s-1))/9, and compare v_3 with -2 j(t), where
j(t) = start of the current k = 0 run (1 + last s < t with k_s != 0, or 0); plus 1 when that kick is +-3 (B32).  (2) P(k_t = 0) profiled by D_t bin, B32 and B5.
usage: e1b_393.py OUTDIR NSAMPLE TMAX"""
import sys, random
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/nineadic393/scripts')
from fractions import Fraction as F
from lib393 import SYSD, exact_orbit, kicks, defects_f, vp

o = open(sys.argv[1] + '/E1b_ancestors.txt', 'w')
def w(x=''): o.write(x + '\n'); print(x, flush=True)
NS, TMAX = int(sys.argv[2]), int(sys.argv[3])
s3 = open('/mnt/project-files/windowtube330/raw/E1_xi3_digits.txt').read().split('\n')[1].strip()[:1200]
recs = [('xi***', 'B32', s3), ('xi_B5*', 'B5', '108252.642333682934135227927238155186822053825321102429383616707194')]
for tag, name, s in recs:
    S = SYSD[name]; p, q, kick = S['p'], S['q'], S['kick']; pr = 3 if name == 'B32' else 5; st = 2 if name == 'B32' else 1
    ip, fp = s.split('.'); ns, ss, fr = exact_orbit(name, int(ip + fp), 10 ** len(fp), 10 ** 6, err=F(1, 10 ** len(fp)))
    zp, ks = kicks(name, ns, ss)
    j = [0] * len(zp)
    for t in range(1, len(zp)): j[t] = j[t - 1] if ks[t - 1] == 0 else t
    rng = random.Random(393)
    T = min(TMAX, len(zp) - 1)
    samp = sorted(set(rng.sample(range(1, T), min(NS, T - 1)) + [t for t in range(1, T) if j[t] < t][:NS]))
    ok = 0; ints = 0
    for t in samp:
        z = F(zp[t])
        for u in range(t - 1, -1, -1): z = (q * z - kick * ss[u]) / p
        v = vp(z, pr) if z != 0 else 10 ** 9
        want = -st * j[t] + (1 if (pr == 3 and j[t] > 0 and ks[j[t] - 1] % 3 == 0) else 0)   # a kick of +-3 carries one 3
        ok += (v == want) if j[t] > 0 else (z.denominator == 1)
        ints += z.denominator == 1
    w(f'{tag}: step-0 ancestor of z\'_t pulled back exactly, {len(samp)} sampled t <= {T}: v_{pr}(ancestor) == -{st} j(t) (+1 if the kick that opened the run is +-3) in {ok} of {len(samp)};'
      f' integer ancestors: {ints} (those with j(t) = 0: {sum(j[t] == 0 for t in samp)})')
    w(f'   j(t) = 0 (no nonzero kick before t) holds up to t = {max([t for t in range(len(j)) if j[t] == 0])}  (k_0.. = {ks[:6]})')
    D = defects_f(name, ss, fr, 200 if len(ss) > 2000 else 60)
    W = float(S['W']); nb = 16; cnt = [[0, 0] for _ in range(nb)]
    for t in range(len(D) - 1):
        b = min(nb - 1, max(0, int((D[t] + W) / (2 * W) * nb))); cnt[b][0] += 1; cnt[b][1] += ks[t] == 0
    w(f'   P(k_t = 0 | D_t bin), {nb} bins on (-{S["W"]}, {S["W"]}): ' + ' '.join(f'{c[1] / c[0]:.2f}' if c[0] else '  - ' for c in cnt))
    w(f'   bin counts: ' + ' '.join(str(c[0]) for c in cnt))
o.close()
