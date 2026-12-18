#!/usr/bin/env python3
"""e2_425.py -- E2 scout: three-bit weight 4, o = 2 (i >= 3):  2^i + 2^j + 2^k = (3^a + 3^c) + (3^b + 3^d), a, b odd, c, d even.
Question: does the "pair + pair" split (two 2-adic pieces P = 3^a + 3^c, Q = 3^b + 3^d, joined by a hash on
(P mod M, P mod 2^T)) avoid the d = 3 ghost-cell explosion?
Method: a toy rung where both routes can be run to completion and compared survivor-for-survivor, then the cost laws are
scaled to the real rung (exponents mod 2^16, 2-adic precision 2^18, M = 5*17*257*65537).
  toy: exponents of 3 mod N = 2^8, precision 2^10 (all free 2-exponents >= 10), primes 5, 17, 257 (3-clocks | 256,
       2-clocks | 16), joint modulus M' = 21845, free tuples (i, j, k) mod 16.
  route G (ghost cells): cells (a, c, b), d = 2-adic log of (E - 3^a - 3^c - 3^b) mod 2^10; keep if P + Q - E mod M' is a
       three-power sum.
  route PP (pair + pair): for every free tuple x mod 16, hash the left pairs (a, c) by (P mod M', P mod 2^10), and look up
       (T(x) + E - Q mod M', E - Q mod 2^10) for every right pair (b, d).
  E = 0 is the real problem; a planted E' = 3^a + 3^b + 3^c + 3^d - 2^i - 2^j - 2^k must surface its own quadruple.
usage: e2_425.py OUT"""
import sys, time, itertools
sys.dont_write_bytecode = True
N, T, MP = 256, 1024, 5 * 17 * 257
P3M = [pow(3, t, MP) for t in range(N)]; P3T = [pow(3, t, T) for t in range(N)]
LOGT = {pow(3, t, T): t for t in range(N)}
P2M = [pow(2, t, MP) for t in range(16)]
TUP = list(itertools.combinations_with_replacement(range(16), 3))
REACH = {}
for x in TUP: REACH.setdefault(sum(P2M[t] for t in x) % MP, []).append(x)
def routeG(E):
    out = set(); EM, ET = E % MP, E % T; t0 = time.time(); ncell = 0
    for a in range(1, N, 2):
        for c in range(0, N, 2):
            pa = P3M[a] + P3M[c]; ta = P3T[a] + P3T[c]
            for b in range(1, N, 2):
                ncell += 1
                R = (ET - ta - P3T[b]) % T; d = LOGT.get(R)
                if d is None or d % 2: continue
                s = (pa + P3M[b] + P3M[d] - EM) % MP
                if s in REACH: out.add((a, c, b, d))
    return out, ncell, time.time() - t0
def routePP(E):
    out = set(); EM, ET = E % MP, E % T; t0 = time.time(); ops = 0
    L = {}
    for a in range(1, N, 2):
        for c in range(0, N, 2): L.setdefault(((P3M[a] + P3M[c]) % MP, (P3T[a] + P3T[c]) % T), []).append((a, c))
    tvals = sorted(REACH)
    R = [((P3M[b] + P3M[d]) % MP, (P3T[b] + P3T[d]) % T, b, d) for b in range(1, N, 2) for d in range(0, N, 2)]
    for tv in tvals:
        for qm, qt, b, d in R:
            ops += 1
            hit = L.get(((tv + EM - qm) % MP, (ET - qt) % T))
            if hit:
                for a, c in hit: out.add((a, c, b, d))
    return out, ops, time.time() - t0
o = open(sys.argv[1], 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
w('== E2 toy rung: exponents of 3 mod 2^8, precision 2^10, joint modulus 21845 (5 * 17 * 257), free tuples mod 16')
w(f'   distinct three-power sums mod 21845: {len(REACH)} of 21845 (from {len(TUP)} tuples)')
for label, E, plant in [('real (E = 0)', 0, None),
                        ('plant (a, c, b, d) = (5, 8, 41, 100), x = (12, 37, 70)', 3 ** 5 + 3 ** 8 + 3 ** 41 + 3 ** 100 - 2 ** 12 - 2 ** 37 - 2 ** 70, (5, 8, 41, 100))]:
    g, nc, tg = routeG(E); p, ops, tp = routePP(E)
    w(f'-- {label}')
    w(f'   route G: {nc} cells visited, {len(g)} quadruples survive, {tg:.1f} s')
    w(f'   route PP: {ops} probes ({len(REACH)} target values x {128 * 128} right pairs), {len(p)} quadruples survive, {tp:.1f} s')
    w(f'   same survivor set: {g == p}')
    if plant: w(f'   planted quadruple (mod 2^8) found by G: {tuple(x % N for x in plant) in g}, by PP: {tuple(x % N for x in plant) in p}')
    pred = (128 ** 4) * len(REACH) / MP / (T // 8)
    w(f'   prediction (pairs^2 * reach / M / 2-adic classes): {pred:.0f}; observed / predicted = {len(g) / pred:.2f}')
w()
w('== scaling to the real rung (exponents mod 2^16, precision 2^18, M = 5*17*257*65537 = 1431655765, free tuples mod 32)')
Mreal = 1431655765; n_tup = len(list(itertools.combinations_with_replacement(range(32), 3)))
P2R = [pow(2, t, Mreal) for t in range(32)]
reach_real = len({sum(P2R[t] for t in x) % Mreal for x in itertools.combinations_with_replacement(range(32), 3)})
cellsG = (2 ** 15) ** 3; probesPP = reach_real * (2 ** 15) ** 2; table = (2 ** 15) ** 2
surv = (2 ** 15) ** 4 * reach_real / Mreal / 2 ** 15
w(f'   distinct three-power sums mod M (clock 32): {reach_real} (of {n_tup} tuples)')
w(f'   route G cell visits: 2^45 = {cellsG:.3e}')
w(f'   route PP probes: {reach_real} x 2^30 = {probesPP:.3e}, plus a 2^30-entry pair table ({table * 16 / 2 ** 30:.0f} GiB at 16 bytes/entry)')
w(f'   PP / G work ratio: {probesPP / cellsG:.3f}')
w(f'   predicted joint survivors at clock 32 (either route; this is information, not method): {surv:.3e}')
w('   verdict: the split reorganizes the same 2^45-sized search (it cannot shrink the survivor count, which is fixed by')
w('   pairs^2 * reach / M / 2-adic classes); it only pays if the right pairs can be bucketed by target, i.e. if the reach set')
w('   at the joint modulus is tiny.  At clock 32 it is not.')
o.close()
