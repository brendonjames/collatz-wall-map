#!/usr/bin/env python3
"""Build 550: the stage-A straggler.  Stripe 9 of the full stage A left ONE state alive after 241 (three lines, the same state with
its trits in three orders):  1 + 2^x1 + ... + 2^x6 = 3^e1 + 3^e2 + 3^e3 with x = (142, 157, 218, 226, 326, 365) mod 480 and
e = (3541363, 6638067, 971991) mod 8847360 (= 135 * 2^16, the stage-A trit clock).

Kill it the way 486/550 kill ghosts: find primes p whose clocks almost divide the state's clocks, so each free exponent has only a
few lifts: bit x lifts to x + 480 t mod L2 = lcm(480, ord_p 2), trit e to e + M t mod L3 = lcm(M, ord_p 3).  For each lift tuple test
1 + sum 2^bits == sum 3^trits mod p, meet-in-the-middle (bits on one side, trits on the other).  0 tuples -> the state is dead.
Lethal control: a genuine plant (528's first stage-A plant, an exact identity with E != 1) keeps >= 1 tuple at every prime, and the
same plant with E nudged by 2^200 dies.
usage: python3 -I -B straggler550.py OUT [PMAX]"""
import sys, itertools, math
sys.dont_write_bytecode = True
from sympy import primerange, n_order
OUT = sys.argv[1]; PMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 3 * 10 ** 7
M = 135 * 2 ** 16; X = 480
STATE = ((142, 157, 218, 226, 326, 365), (3541363, 6638067, 971991), 1)
abc, xs = (5, 41, 97), (18, 19, 25, 70, 72, 100)
Ep = 3 ** abc[0] + 3 ** abc[1] + 3 ** abc[2] - sum(2 ** x for x in xs)
PLANT = (tuple(x % X for x in xs), tuple(a % M for a in abc), Ep)
NUDGE = (PLANT[0], PLANT[1], Ep + 2 ** 200)
o = open(OUT, 'w')
def w(s): o.write(s + '\n'); o.flush(); print(s, flush=True)
# cheap primes: lifts per bit L2/480 <= 8 and per trit L3/M <= 8
cand = []
for p in primerange(7, PMAX):
    if pow(2, X * 840, p) != 1: continue              # ord_p 2 divides 480 * 840 (covers every m2 <= 8)
    o2 = n_order(2, p); L2 = X * o2 // math.gcd(X, o2); m2 = L2 // X
    if m2 > 8: continue
    o3 = n_order(3, p); L3 = M * o3 // math.gcd(M, o3); m3 = L3 // M
    if m3 > 8: continue
    cand.append((m2 ** 6 * m3 ** 3, p, o2, o3, m2, m3))
cand.sort()
w(f'== Build 550 stage-A straggler killer: primes p < {PMAX:,} with at most 8 lifts per bit and per trit: {len(cand)}')
for c in cand[:40]: w(f'   p {c[1]:>10}  ord2 {c[2]:>8}  ord3 {c[3]:>10}  lifts/bit {c[4]}  lifts/trit {c[5]}  tuples {c[0]:,}')
def survivors(st, p, o2, o3):
    bits, trits, E = st
    L2 = X * o2 // math.gcd(X, o2); L3 = M * o3 // math.gcd(M, o3)
    bl = [[pow(2, x + X * t, p) for t in range(L2 // X)] for x in bits]
    tl = [[pow(3, e + M * t, p) for t in range(L3 // M)] for e in trits]
    right = {}
    for combo in itertools.product(*tl):
        v = sum(combo) % p; right[v] = right.get(v, 0) + 1
    n = 0
    for combo in itertools.product(*bl):
        n += right.get((E + sum(combo)) % p, 0)
    return n
for name, st in (('STRAGGLER', STATE), ('PLANT', PLANT), ('PLANT+2^200', NUDGE)):
    trail = []; alive = True
    for c in cand:
        if c[0] > 3 * 10 ** 6: break
        n = survivors(st, c[1], c[2], c[3]); trail.append(f'{c[1]}:{n}')
        if n == 0: alive = False; break
    w(f'{name} x={st[0]} e={st[1]}: {"ALIVE" if alive else "DEAD"} after {len(trail)} primes; trail {" ".join(trail)}')
o.close()
