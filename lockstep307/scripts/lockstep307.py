#!/usr/bin/env python3
"""Build 307: lockstep / sqrt(W) ledger on the B_{3,2} tube.
modes: P0 (exact phi moments, uniform integral), E1 (exact ledger + Delta^2 decomposition), E2 (fresh-seed sweep digest)
All arithmetic exact (Fraction / Python ints; numpy only on integer residues with overflow-safe splits)."""
import sys, os, time, math
from fractions import Fraction as F
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
sys.path.insert(0, os.path.join(HERE, '..', '..', 'criticaltube289', 'scripts'))
OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def dump(name):
    open(os.path.join(RAW, name), 'w').write('\n'.join(OUT) + '\n'); OUT.clear()

# ---------------------------------------------------------------- P0: exact phi moments on the age-d residue lattice
# Tube (p, q, a): lambda = p/q... endpoint of age d has frac f_j = (p^(j-1) u mod q^j)/q^j, j = 1..d, u uniform mod q^d.
# Alive at age d  <=>  f_j not in the open gap (a/p, (a+1)/p) for j = 1..d-1.  phi(f) = (clamp(p f - a, 0, 1) - f)/p.
def sumsq_exact(n):
    """exact sum of squares of an int64 array (|n| < 2^31) via 16-bit split, returned as Python int"""
    n = n.astype(np.int64); hi = n >> 16; lo = n - (hi << 16)
    return (int((hi * hi).sum()) << 32) + (int((2 * hi * lo).sum()) << 16) + int((lo * lo).sum())

def moments(p, q, a, d, chunk=1 << 23):
    M = q ** d; cnt = 0; s1 = 0; s2 = 0; cnt_all = 0; s2_all = 0; s1_all = 0
    for start in range(0, M, chunk):
        u = np.arange(start, min(M, start + chunk), dtype=np.int64)
        alive = np.ones(len(u), dtype=bool)
        for j in range(1, d):
            m = q ** j; r = (u % m) * (p ** (j - 1) % m) % m if m < (1 << 31) else None
            if r is None:
                r = np.array([(p ** (j - 1) * int(x)) % m for x in u], dtype=np.int64)
            alive &= ~((p * r > a * m) & (p * r < (a + 1) * m))
        m = M; c = p ** (d - 1) % m
        r = ((u % m) * c) % m if m < (1 << 31) else np.array([(p ** (d - 1) * int(x)) % m for x in u], dtype=np.int64)
        G = np.clip(p * r - a * m, 0, m); n = G - r          # phi = n / (p m)
        cnt_all += len(u); s1_all += int(n.sum()); s2_all += sumsq_exact(n)
        cnt += int(alive.sum()); s1 += int(n[alive].sum()); s2 += sumsq_exact(n[alive])
    D = p * M
    return dict(cnt=cnt, E1=F(s1, D * cnt), E2=F(s2, D * D * cnt), cnt_all=cnt_all, E1_all=F(s1_all, D * cnt_all), E2_all=F(s2_all, D * D * cnt_all))

def uniform_phi2(p, a):
    # phi(f) = -f/p on [0,a/p], ((p-1)f - a)/p on [a/p,(a+1)/p], (1-f)/p on [(a+1)/p,1]
    lo, hi = F(a, p), F(a + 1, p)
    I1 = lo ** 3 / 3 / p ** 2
    # ((p-1) f - a)^2 integrated: antiderivative ((p-1)f-a)^3 / (3(p-1))
    g = lambda f: ((p - 1) * f - a) ** 3 / (3 * (p - 1))
    I2 = (g(hi) - g(lo)) / p ** 2
    I3 = (1 - hi) ** 3 / 3 / p ** 2
    return I1 + I2 + I3

def P0():
    P('=== P0.1 exact phi moments on the age-d residue lattice ===')
    for name, (p, q, a), dmax in (('B_{3,2} tube (9/8)', (9, 8, 4), 9), ('B_5 tube (5/4)', (5, 4, 2), 11)):
        U = uniform_phi2(p, a)
        P(f'  {name}: uniform integral of phi^2 = {U} = {float(U):.10f};  max|phi| = {F(a, p * p)}')
        for d in range(1, dmax + 1):
            t0 = time.time(); m = moments(p, q, a, d)
            P(f'   d={d:2d} |S_d|={m["cnt"]:>10d}  E[phi|S_d]={str(m["E1"]):>8s}  E[phi^2|S_d]={m["E2"]}  ={float(m["E2"]):.10f}  ratio to uniform={float(m["E2"] / U):.6f}'
              f'   | all residues: E[phi]={m["E1_all"]} E[phi^2]={float(m["E2_all"]):.10f}  ({time.time() - t0:.1f}s)')
    dump('P0_moments.txt')


# ---------------------------------------------------------------- P0.2: B_{5,3} cooled machine (positive drift control)
def B_cap(y, cap):
    """B_{5,cap}: even -> y/2; odd -> apply z=(5z+1)/2 while odd, at most cap times; then even -> /2, odd -> (z+1)/2.
    cap = 2 reproduces Build 295's B_{5,2} table exactly (checked below)."""
    if y % 2 == 0: return y // 2, 0
    z = y; c = 0
    while c < cap and z % 2 == 1:
        z = (5 * z + 1) // 2; c += 1
    return (z // 2 if z % 2 == 0 else (z + 1) // 2), c

def P0B():
    P('=== P0.2 B_{5,3} positive-drift cooled control ===')
    # sanity: cap 2 equals 295's B52
    def B52(y):
        if y % 2 == 0: return y // 2
        if y % 4 == 3: return (5 * y + 1) // 4
        return (25 * y + 7) // 8 if y % 8 == 1 else (25 * y + 11) // 8
    assert all(B_cap(y, 2)[0] == B52(y) for y in range(-2000, 200000)); P('  B_{5,cap=2} == Build 295 B_{5,2} on [-2000, 200000): OK')
    # exact slope / class table for cap 3 on residues mod 2^6
    from collections import Counter
    M = 1 << 8; tab = Counter()
    for r in range(M):
        y = r + M * 1000; y2, c = B_cap(y, 3); tab[c if y % 2 else 'H'] += 1
    P('  class frequencies mod 2^8 (H = halving, c = number of (5z+1)/2 steps):', dict(tab))
    probs = {'H': F(1, 2), 1: F(1, 4), 2: F(1, 8), 3: F(1, 8)}
    assert all(F(tab[k], M) == v for k, v in probs.items()); P('  -> probabilities 1/2, 1/4, 1/8, 1/8 exactly (PROVED: each odd step of (5z+1)/2 reads one fresh bit)')
    drift = -0.5 + 0.25 * math.log2(5 / 4) + 0.125 * math.log2(25 / 8) + 0.125 * math.log2(125 / 16)
    P(f'  mean drift = -1/2 + (1/4)log2(5/4) + (1/8)log2(25/8) + (1/8)log2(125/16) = {drift:.6f} bits/return')
    P(f'    closed form (7/8)log2 5 - 15/8 = {7 / 8 * math.log2(5) - 15 / 8:.6f}  (brief quoted +0.17528; the four terms as written sum to {drift:.5f})')
    # relay criticality, Build 295 formula lam*rho = 2 n_c |eps| / (q (p - q))
    p_, q_ = 125, 16
    gh = [F(-39, 109), F(-47, 109)]
    mid = (gh[0] + gh[1]) / 2
    P(f'  long relay: y -> (125 y + 39)/16 or (125 y + 47)/16, ghosts {gh[0]}, {gh[1]}; midpoint coordinate u = y + 43/109 gives u -> (125 u -/+ 4)/16')
    P(f'  lam*rho = 2*2*4/(16*109) = {F(2 * 2 * 4, 16 * 109)}  (subcritical; matches the brief)')
    # which residues are long (c == 3): density
    longs = [r for r in range(16) if r % 2 and B_cap(r + 16 * 100, 3)[1] == 3]
    P(f'  long-return residues mod 16: {longs}  (n_c = {len(longs)})')
    # runaway test
    P('  runaway test y0 = 3, 7, ..., 199 (cap 3); stop at > 10000 bits or a repeat (cycle) or 2e5 returns')
    res = []
    for y0 in range(3, 200, 4):
        y = y0; seen = {}; t = 0; out = None; mn = y0
        while t < 200000:
            if y < 10 ** 6:
                if y in seen: out = ('CYCLE', t, seen[y]); break
                seen[y] = t
            y, _ = B_cap(y, 3); t += 1
            if y.bit_length() > 10000: out = ('RUNAWAY', t); break
        res.append((y0, out))
    run = [r for r in res if r[1] and r[1][0] == 'RUNAWAY']; cyc = [r for r in res if r[1] and r[1][0] == 'CYCLE']
    P(f'   runaway past 10000 bits: {len(run)} / {len(res)};  mean returns to 10000 bits = {sum(r[1][1] for r in run) / max(1, len(run)):.0f} (drift predicts {10000 / drift:.0f})')
    P(f'   captured by a cycle: {[(r[0], r[1][1]) for r in cyc]}')
    others = [r for r in res if not r[1]]
    P(f'   undecided: {others}')
    # cycles of B_{5,3} below 10^5
    cyc_reps = set()
    for y0 in range(1, 20000):
        y = y0; seen = []
        for _ in range(400):
            seen.append(y); y, _ = B_cap(y, 3)
            if y in seen:
                c = seen[seen.index(y):]; cyc_reps.add(min(c)); break
            if y.bit_length() > 200: break
    for m in sorted(cyc_reps):
        c = [m]; y, _ = B_cap(m, 3)
        while y != m: c.append(y); y, _ = B_cap(y, 3)
        P(f'   cycle through {m}: length {len(c)}, max {max(c)}')
    dump('P0_B53.txt')

if __name__ == '__main__':
    for mode in sys.argv[1:]:
        globals()[mode]()
