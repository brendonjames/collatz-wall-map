"""E2 (Build 409): exact rational atom ladders in the independent-digit lattice model (Build 375's full model).
State of a post-cut piece: (y, l) = (phase of its left end, length), exact Fractions.  One step with digit d (uniform on 0..q-1):
the piece stretches to [u, u + lambda l], u = frac(lambda y + d/q), and the open gaps k + (a/p, (a+1)/p) are cut out.
LADDER LEMMA (PROVED): the piece survives UNCUT with probability s(y, l) = #{d : [u_d, u_d + lambda l] misses every gap} / q, and
then becomes (u_d, lambda l).  So if length lambda l has no other source, pi(lambda l) = sum_y pi(y, l) s(y, l) exactly.
ROOTS: a cut makes one fresh edge at a/p (right end) or b/p = (a+1)/p (left end); an age-j edge sits on the q^-j lattice (375).
So the both-edges-young atoms are born as [z, a/p] (z < a/p on the q^-j lattice) or [b/p, z] (z > b/p), their mirror images.
This script (1) lists the roots with j <= 3, (2) runs every root's ladder exactly to depth 6 (phase sets, survival products),
(3) checks which lattice lengths have a second source (another root or another ladder landing on the same length),
(4) compares predicted ladder ratios with Build 375's real and model atom shares."""
from fractions import Fraction as F
from collections import defaultdict
import re
def tube(p, q, a):
    lam = F(p, q); gl, gr = F(a, p), F(a + 1, p)
    def uncut(u, L):                                     # [u, u+L] (u in [0,1)) misses every open gap (k + gl, k + gr)?
        for k in range(-1, 3):
            if u < k + gr and u + L > k + gl: return False
        return True
    def fr(x): return x - (x.numerator // x.denominator)
    def step_uncut(y, l):
        out = []
        for d in range(q):
            u = fr(lam * y + F(d, q))
            if uncut(u, lam * l): out.append(u)
        return out
    return lam, gl, gr, fr, step_uncut
out = []
def say(s): print(s); out.append(s)
def shares375(fn):
    d = {}
    for l in open(fn):
        m = re.match(r'\s*l = (\S+)\s+= \S+\s+real (\S+)\s+model (\S+)', l)
        if m: d[F(m.group(1))] = (float(m.group(2)), float(m.group(3)))
    return d
for name, p, q, a, fn in [('B5', 5, 4, 2, '/mnt/project-files/agerenewal375/raw/E1_atoms_B5.txt'), ('B32', 9, 8, 4, '/mnt/project-files/agerenewal375/raw/E1_atoms_B32.txt')]:
    lam, gl, gr, fr, stepu = tube(p, q, a); sh = shares375(fn)
    say(f'===== {name}: (p, q, a) = ({p}, {q}, {a}), lambda = {lam}, gap ({gl}, {gr})')
    roots = []
    for j in range(1, 4):
        for k in range(q ** j):
            z = F(k, q ** j)
            if F(k % q ** (j - 1) if j > 1 else 0, 1) and False: pass
            if j > 1 and k % q == 0: continue            # exact age j: not on the coarser lattice
            if z < gl: roots.append((j, z, gl - z, 'R-cut [z, a/p]'))
            if z > gr: roots.append((j, gr, z - gr, 'L-cut [b/p, z]'))
    bylen = defaultdict(list)
    for j, y, l, kind in roots: bylen[l].append((j, y, kind))
    say(f'roots with edge age <= 3: {len(roots)} (distinct lengths {len(bylen)}); the age-1 roots:')
    for j, y, l, kind in roots:
        if j == 1: say(f'   {kind:16s} edge age 1  phase {str(y):>6}  length {str(l):>6} = {float(l):.4f}')
    # ladders: equal weight on mirror channels of one root length (the tube is symmetric under x -> -x)
    sources = defaultdict(set)                           # length -> set of (root length, depth)
    say('ladders (all roots of one length pooled with equal weight; product = exact fraction of root mass still uncut):')
    for l0 in sorted(bylen, key=lambda L: min(j for j, _, _ in bylen[L])):
        js = min(j for j, _, _ in bylen[l0])
        if js > 2: continue
        phases = {y: F(1, len(bylen[l0])) for j, y, kind in bylen[l0]}
        line = []; prod = F(1); l = l0; sources[l0].add((l0, 0))
        for depth in range(1, 7):
            newp = defaultdict(F); tot = F(0)
            for y, w in phases.items():
                us = stepu(y, l)
                for u in us: newp[u] += w / q
                tot += w * len(us) / q
            if tot == 0: line.append(f'-> dies'); break
            ratio = tot / sum(phases.values()); prod *= ratio; l = lam * l
            sources[l].add((l0, depth))
            # phase independence: is s(y, l) the same for every phase in the set?
            svals = {F(len(stepu(y, l / lam)), q) for y in phases}
            line.append(f'-> {l} x{ratio}{"" if len(svals) == 1 else " (phase-dependent " + ",".join(map(str, sorted(svals))) + ")"}')
            phases = dict(newp)
        say(f'  root {str(l0):>7} (edge age {js}): ' + ' '.join(line))
    say('lengths reached by more than one (root, depth): ' + (', '.join(f'{L}: {sorted(v)}' for L, v in sources.items() if len(v) > 1) or 'none'))
    say("ladder ratios against Build 375's atom shares (real snapshot t = 50,049 / model 10^6 sample):")
    for l0 in sorted(bylen):
        l = l0
        for depth in range(1, 5):
            L2 = lam * l
            if l in sh and L2 in sh:
                # exact predicted ratio from the pooled ladder at this depth
                say(f'   {str(l):>8} -> {str(L2):>8}: real {sh[L2][0] / sh[l][0]:.3f}  model {sh[L2][1] / sh[l][1]:.3f}')
            l = L2
open('/mnt/project-files/packcov409/raw/E2_ladders.txt', 'w').write('\n'.join(out) + '\n')
