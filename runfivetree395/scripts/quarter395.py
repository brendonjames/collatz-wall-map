#!/usr/bin/env python3
"""quarter395.py -- E2: the triple QUARTER-turn at depth 11.
(1) At clocks E = 512, 1536, 2560, 7680 (2-part 2^9, so the mod-2048 lens is available): the half-turn c = E/2 fails mod 2048;
    the quarter-turn c_1 = c_2 = c_3 = E/4 (v2 = 7) with a = 0 is searched over x mod 512 and verified lens by lens with plain pow().
(2) 2-adic immunity: for every depth D <= 40 an explicit (x_1, x_2, x_3) with c = 128 solves sum 3^x (3^c - 1) = -512 mod 2^D.
(3) Kill scan over clocks 512 m (m odd): tops = lens primes whose 3-clock has 2-part 2^8 (3^(E/4) = -1) or 2^9 (3^(E/4) a primitive
    4th root); the all-c = E/4 family survives iff 1 + 3^u + 3^v = 0 is solvable mod all tops jointly (the mod-2048 sign condition
    is met by x_1's parity, shown in (1)).  usage: quarter395.py OUTDIR PMAX MMAX"""
import sys, math
sys.dont_write_bytecode = True
import numpy as np
from sympy import n_order
o = open(sys.argv[1] + '/E2_quarterturn.txt', 'w')
def w(x=''): o.write(x + '\n'); print(x, flush=True)
PMAX, MMAX = int(sys.argv[2]), int(sys.argv[3])
LENS = {512: [5, 17, 257], 1536: [5, 7, 13, 17, 97, 193, 257, 769], 2560: [5, 11, 17, 41, 257, 641],
        7680: [5, 7, 11, 13, 17, 31, 41, 61, 97, 193, 241, 257, 641, 769, 7681, 15361]}
def check(E, a, xs, cs, depth):
    bad = []
    for m in LENS[E] + [2 ** depth]:
        if m == 2 ** depth: lhs = (-512) % m
        else:
            assert pow(2, E, m) == 1 and pow(3, E, m) == 1
            lhs = (pow(2, a + 9, m) - 512) % m
        rhs = sum(pow(3, x, m) * (pow(3, c, m) - 1) for x, c in zip(xs, cs)) % m
        if lhs != rhs: bad.append(m)
    return bad
w('== (1) half-turn vs quarter-turn at depth 11 (mod 2048), a = 0')
for E in (512, 1536, 2560, 7680):
    h = E // 2; q = E // 4
    # half-turn: any x's: show it fails only at 2048 for a 257-solution
    sol = None
    for x2 in range(512):
        for x3 in range(x2, 512):
            if (1 + pow(3, x2, 257) + pow(3, x3, 257)) % 257 == 0:
                if not check(E, 0, (0, x2, x3), (q, q, q), 11): sol = (0, x2, x3); break
        if sol: break
    hsol = next((0, u, v) for u in range(256) for v in range(256) if (1 + pow(3, u, 257) + pow(3, v, 257)) % 257 == 0)
    w(f'   E = {E}: half-turn c = {h} (v2 {(h & -h).bit_length() - 1}), x = {hsol}: failing lenses {check(E, 0, hsol, (h, h, h), 11)};'
      f'  quarter-turn c = {q} (v2 {(q & -q).bit_length() - 1}) witness x = {sol}: failing lenses {check(E, 0, sol, (q, q, q), 11) if sol else "none found"}')
    if sol: w(f'      also at depth 10 / 12 (mod 1024 / mod 4096 lens if allowed): {check(E, 0, sol, (q, q, q), 10)} / (needs 1024 | E)')
w('== (2) 2-adic immunity of the v2(c) = 7 triple: c = 128, solve sum 3^x_r (3^128 - 1) = -512 mod 2^D')
c = 128
for D in (10, 11, 12, 14, 16, 20, 24, 30, 40):
    MD = 2 ** D; t = (pow(3, c, MD) - 1) % MD; found = None
    for x2 in range(64):
        for p1 in (0, 1):
            T1 = pow(3, p1, MD) * t % MD; T2 = pow(3, x2, MD) * t % MD
            rest = (-512 - T1 - T2) % MD
            if rest % 512: continue
            # need 3^x3 * t = rest  -> 3^x3 = rest / t ; t = 512 * odd
            odd = t // 512; g = (rest // 512) * pow(odd, -1, MD // 512) % (MD // 512)
            if g % 8 not in (1, 3): continue
            # lift g to mod 2^D: 3^x3 = g mod 2^(D-9): find x3 mod 2^(D-11) by successive doubling (dlog in <3>)
            M2 = MD // 512
            x = 0 if g % 8 == 1 else 1                     # 3 generates the units = 1, 3 mod 8; lift bit by bit
            for j in range(4, M2.bit_length()):
                if pow(3, x, 2 ** j) != g % 2 ** j: x += 2 ** (j - 3)
            x3 = x if pow(3, x, M2) == g % M2 else None
            if x3 is not None:
                xs = (p1, x2, x3); ok = (sum(pow(3, x, MD) * t for x in xs) + 512) % MD == 0
                if ok: found = xs; break
        if found: break
    w(f'   depth D = {D}: x = {found}  (check sum + 512 = 0 mod 2^{D}: {found is not None})')
w('== (3) kill scan for the all-c = E/4 quarter-turn family at clocks E = 512 m, m odd <= %d (tops: 3-clock 2-part 2^8 or 2^9)' % MMAX)
sieve = np.ones(PMAX + 1, dtype=bool); sieve[:2] = False
for i in range(2, int(PMAX ** 0.5) + 1):
    if sieve[i]: sieve[i * i::i] = False
tops = []
for p in range(257, PMAX + 1, 256):
    if not sieve[p]: continue
    o3 = n_order(3, p); t2 = o3 & -o3
    if t2 not in (256, 512): continue
    o2 = n_order(2, p); Lp = math.lcm(o2, o3, 512)
    if (Lp & -Lp) != 512: continue
    m = Lp // 512
    if m <= MMAX: tops.append((p, o2, o3, m, t2))
w(f'   tops p <= {PMAX} usable at 512 m, m <= {MMAX}: {len(tops)}: ' + ', '.join(f'{p}(2-part {t2}, needs m | {m})' for p, o2, o3, m, t2 in tops[:30]))
def sol_map(p, o3):
    dl = {}; x = 1
    for k in range(o3): dl[x] = k; x = x * 3 % p
    return {u: dl.get((-1 - pow(3, u, p)) % p) for u in range(o3)}
maps = {p: sol_map(p, o3) for p, o2, o3, m, t2 in tops}
first_kill = None
for m in range(1, MMAX + 1, 2):
    E = 512 * m; T = [(p, o3) for p, o2, o3, mm, t2 in tops if m % mm == 0]
    if len(T) <= 1: continue
    L = 1
    for p, o3 in T: L = math.lcm(L, o3)
    alive = 0
    for u in range(L):
        vres = []; ok = True
        for p, o3 in T:
            v = maps[p][u % o3]
            if v is None: ok = False; break
            vres.append((v, o3))
        if not ok: continue
        r, M = 0, 1
        for v, oo in vres:
            g = math.gcd(M, oo)
            if (v - r) % g: ok = False; break
            l = math.lcm(M, oo)
            for tt in range(r, l, M):
                if tt % oo == v: r = tt; break
            M = l
        if ok: alive += 1
    w(f'   m = {m}, E = {E}: tops {[p for p, _ in T]}: u-classes (mod {L}) with a solution {alive}{"  <-- QUARTER-TURN FAMILY KILLED" if alive == 0 else ""}')
    if alive == 0 and first_kill is None: first_kill = E
w(f'   first killing clock 512 m (m <= {MMAX}): {first_kill}')
o.close()
