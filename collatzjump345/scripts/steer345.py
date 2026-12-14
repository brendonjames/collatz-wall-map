"""steer345.py: far-bit beam steering for long cone survivors.

State: an integer x (its set bits). Its cone life L(x) = number of steps the halved map T
(odd y -> (3y+1)/2, even y -> y/2) survives under the floor-cone rule: step t+1 is allowed
only if t+1 <= FL[U_(t+1)], FL[u] = floor(log2 3^u), U = number of odd steps so far.
That is exactly the census rule of the 329/345 engines, so popcount(x) = K and L(x) = L give a
census node at depth L with weight <= K, i.e. Emax(K) >= L.

Key mechanic: adding 2^b to x leaves the first b parities unchanged, and at time b
T^b(x + 2^b) = T^b(x) + 3^(U_b). So every candidate restarts from the stored low bits of the
parent's orbit at time b; only the continuation is new.

usage: python3 -I steer345.py MODE W KEND seeds...   MODE = far | any
"""
import sys, time
MODE = sys.argv[1]; W = int(sys.argv[2]); KEND = int(sys.argv[3]); SEEDS = [int(s) for s in sys.argv[4:]]
NB = 192; MASK = (1 << NB) - 1
UMAX = 60000
FL = [0] * (UMAX + 2); P3L = [1] * (UMAX + 2); p = 1
for u in range(UMAX + 2):
    FL[u] = p.bit_length() - 1; P3L[u] = p & MASK; p *= 3

def life(x):
    """exact cone life of x"""
    t = U = 0; y = x
    while True:
        o = y & 1; U2 = U + o
        if t + 1 > FL[U2]: return t
        y = (3 * y + 1) >> 1 if o else y >> 1; t += 1; U = U2

def record(x):
    """exact orbit with low-bit snapshots: lows[t] = T^t(x) mod 2^NB, Us[t] = U_t"""
    t = U = 0; y = x; lows = []; Us = []
    while True:
        lows.append(y & MASK); Us.append(U)
        o = y & 1; U2 = U + o
        if t + 1 > FL[U2]: return t, lows, Us
        y = (3 * y + 1) >> 1 if o else y >> 1; t += 1; U = U2

def cont(y, t, U):
    """continue from low bits y (NB valid) at time t; returns new life or None if bits ran out"""
    v = NB
    while v > 1:
        o = y & 1; U2 = U + o
        if t + 1 > FL[U2]: return t
        y = (3 * y + 1) >> 1 if o else y >> 1; t += 1; U = U2; v -= 1
    return None

def children(x):
    L, lows, Us = record(x)
    bits = {i for i in range(x.bit_length()) if x >> i & 1}
    lo = x.bit_length() if MODE == 'far' else 0
    out = []
    for b in range(lo, L + 1):
        if b in bits: continue
        if MODE == 'any' and x.bit_length() <= 38 and b < 39 and False: pass
        y = (lows[b] + P3L[Us[b]]) & MASK
        Lc = cont(y, b, Us[b])
        if Lc is None: Lc = life(x + (1 << b))
        out.append((Lc, x + (1 << b)))
    return out

beam = {}
for s in SEEDS: beam[s] = life(s)
K = bin(SEEDS[0]).count('1'); assert all(bin(s).count('1') == K for s in SEEDS)
print('# steer345 mode %s W %d seeds %s' % (MODE, W, SEEDS), flush=True)
best = max(beam.items(), key=lambda kv: kv[1])
print('K %d L %d bits %s' % (K, best[1], [i for i in range(best[0].bit_length()) if best[0] >> i & 1]), flush=True)
T0 = time.time()
while K < KEND:
    pool = {}
    for x in beam:
        for Lc, y in children(x):
            if y not in pool: pool[y] = Lc
    K += 1
    top = sorted(pool.items(), key=lambda kv: (-kv[1], kv[0]))[:W]
    beam = dict(top)
    x, L = top[0]
    print('K %d L %d K/L %.6f width %d pool %d t %.0fs bits %s' % (K, L, K / L, len(beam), len(pool), time.time() - T0,
          [i for i in range(x.bit_length()) if x >> i & 1]), flush=True)
