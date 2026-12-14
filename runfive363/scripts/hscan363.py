# Build 363 E2: can a bigger clock kill the triple half-turn family?
# At a clock E = 256*m (m odd) with the depth-10 2-adic lens, the family  a = 0 mod E,  c1 = c2 = c3 = E/2,  x's free
# survives every lens prime whose 3-order has 2-part < 256 (there 3^(E/2) = 1), and every "top" prime (3-order 2-part
# exactly 256, so 3^(E/2) = -1) iff 3^x1 + 3^x2 + 3^x3 = 0 mod p.  Mod 1024 it is 3 * 512 = -512.  So the family dies at E
# exactly when  1 + 3^u + 3^v = 0  has no solution (u, v mod E) modulo every top prime of E simultaneously.
# Top primes: p = 1 mod 256, v2(ord3 p) = 8, lens at E (ord2 p | E and ord3 p | E).  We list them up to a bound and scan m.
import sys, json, numpy as np
from math import gcd
from sympy import n_order, primitive_root
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2 * 10 ** 7
MMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
def lcm(a, b): return a * b // gcd(a, b)
sieve = np.ones(PMAX + 1, dtype=bool); sieve[:2] = False
for i in range(2, int(PMAX ** 0.5) + 1):
    if sieve[i]: sieve[i * i::i] = False
tops = []
for p in range(257, PMAX + 1, 256):
    if not sieve[p]: continue
    o3 = n_order(3, p)
    if (o3 & -o3) != 256: continue
    o2 = n_order(2, p); Lp = lcm(lcm(o2, o3), 256)
    if Lp % 512 == 0: continue                      # needs a clock with 2-part 512 or more: not a depth-10 clock
    m = Lp // 256
    if m <= MMAX: tops.append((p, o2, o3, m))
print(f'top primes p <= {PMAX} usable at clocks 256*m, m <= {MMAX}: {len(tops)}')
for t in tops[:40]: print('  p=%d ord2=%d ord3=%d  needs m | %d' % t)
# per prime: the set S_p of (u mod o3, v mod o3) with 1 + 3^u + 3^v = 0 mod p, stored as a map u -> v (v is unique mod o3 if it exists)
def sol_map(p, o3):
    dl = {}; x = 1
    for k in range(o3): dl[x] = k; x = x * 3 % p
    return {u: dl.get((-1 - pow(3, u, p)) % p) for u in range(o3)}
maps = {p: sol_map(p, o3) for p, o2, o3, m in tops}
res = []
for m in range(1, MMAX + 1, 2):
    E = 256 * m; T = [(p, o3) for p, o2, o3, mm in tops if m % mm == 0]
    if not T: continue
    # u mod E: each top prime fixes v mod its o3 (or kills u); CRT-consistency of the v-residues decides
    alive_u = 0
    for u in range(E):
        vres = []
        ok = True
        for p, o3 in T:
            v = maps[p][u % o3]
            if v is None: ok = False; break
            vres.append((v, o3))
        if not ok: continue
        # consistency: v = r_i mod o3_i for all i
        r, M = 0, 1
        for v, o in vres:
            gg = gcd(M, o)
            if (v - r) % gg: ok = False; break
            # merge
            l = lcm(M, o); 
            for t in range(r, l, M):
                if t % o == v: r = t; break
            M = l
        if ok: alive_u += 1
    res.append((m, E, [p for p, _ in T], alive_u))
    print(f'm={m} E={E} top primes {[p for p, _ in T]}: u-classes with a half-turn solution {alive_u}{"  <-- HALF-TURN FAMILY KILLED" if alive_u == 0 else ""}', flush=True)
json.dump(res, open('/mnt/project-files/runfive363/raw/E2_halfturn_scan.json', 'w'))
