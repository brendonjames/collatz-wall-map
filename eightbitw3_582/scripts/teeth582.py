"""Build 582: the cheap-teeth killer (550's straggler method, as used in 581) for a = 0 states of eight-bit weight 3.
State: 'F<fixed bits> STATE e=b,c modA=MA x=x1,..,xm modX=480' for  3^b + 3^c - E = 2^x1 + ... + 2^xm,  E = sum of the fixed bits.
For primes p where each bit has <= 8 lifts (lcm(480, ord_p 2)/480) and each trit <= 8 lifts (lcm(MA, ord_p 3)/MA), cheapest first:
count lift tuples satisfying the equation mod p (meet in the middle: trits on one side, bits on the other).  0 tuples -> state dead.
Lethal control: genuine plants (exact identities with free bits >= 24) must keep >= 1 tuple at every prime used; nudged plants must die.
usage: teeth582.py STATESFILE OUT [PMAX]"""
import sys, itertools, math
sys.dont_write_bytecode = True
from sympy import primerange, n_order
X = 480; MA = 135 * 2 ** 22
PMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 3 * 10 ** 7
o = open(sys.argv[2], 'w')
def w(s): o.write(s + '\n'); o.flush(); print(s, flush=True)
cand = []
for p in primerange(5, PMAX):
    if pow(2, X * 840, p) != 1: continue
    o2 = n_order(2, p); m2 = (X * o2 // math.gcd(X, o2)) // X
    if m2 > 8: continue
    o3 = n_order(3, p); m3 = (MA * o3 // math.gcd(MA, o3)) // MA
    if m3 > 8: continue
    cand.append((m2 ** 4 * m3 ** 2, p, o2, o3))
cand.sort()
def survivors(bits, trits, E, p, o2, o3):
    L2 = X * o2 // math.gcd(X, o2); L3 = MA * o3 // math.gcd(MA, o3)
    bl = [[pow(2, x + X * t, p) for t in range(L2 // X)] for x in bits]; tl = [[pow(3, e + MA * t, p) for t in range(L3 // MA)] for e in trits]
    right = {}
    for c in itertools.product(*tl): v = sum(c) % p; right[v] = right.get(v, 0) + 1
    return sum(right.get((E + sum(c)) % p, 0) for c in itertools.product(*bl))
states = []
for l in open(sys.argv[1]):
    t = l.split(); tag = t[0]; t = t[t.index('STATE'):]
    assert int(t[2].split('=')[1]) == MA
    fixed = [int(v) for v in tag[1:].split('_')]
    states.append((tag, sum(2 ** v for v in fixed), tuple(sorted(int(v) for v in t[1].split('=')[1].split(','))), tuple(int(v) for v in t[3].split('=')[1].split(','))))
states = sorted(set(states))
# plants: genuine 3^b + 3^c - E = 2^x1 + .. + 2^x4 with x >= 24 (E arbitrary), and the same with E nudged
PL = [((7, 1001), (25, 40, 77, 300)), ((12, 31), (24, 29, 33, 88)), ((5, 777), (26, 131, 4000, 4001))]
plants = []
for (b, c), xs in PL:
    E = 3 ** b + 3 ** c - sum(2 ** x for x in xs)
    plants.append(('PLANT', E, (b % MA, c % MA), tuple(x % X for x in xs))); plants.append(('NUDGED', E + 2 ** 300, (b % MA, c % MA), tuple(x % X for x in xs)))
w(f'== cheap teeth (<= 8 lifts per bit and per trit), {len(cand)} primes below {PMAX:,}; {len(states)} distinct states')
used = set(); dead = 0
for tag, E, e, x in states:
    trail = []; alive = True
    for c in cand:
        if c[0] > 4 * 10 ** 6: break
        n = survivors(x, e, E, c[1], c[2], c[3]); trail.append(f'{c[1]}:{n}'); used.add(c)
        if n == 0: alive = False; break
    dead += not alive
    w(f'{tag} e={e} x={x}: {"DEAD" if not alive else "ALIVE"} after {len(trail)} primes; last {" ".join(trail[-2:])}')
pa = pn = 0
for tag, E, e, x in plants:
    ok = all(survivors(x, e, E, c[1], c[2], c[3]) >= 1 for c in sorted(used))
    if tag == 'PLANT': pa += ok
    else: pn += not ok
    w(f'{tag} e={e} x={x}: keeps >= 1 tuple at every prime used: {ok}')
w(f'STATES DEAD {dead}/{len(states)}; PLANTS ALIVE {pa}/{len(PL)}; NUDGED PLANTS DEAD {pn}/{len(PL)}')
