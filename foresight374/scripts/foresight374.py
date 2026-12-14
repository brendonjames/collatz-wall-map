"""foresight374.py: far-bit beam with two-bit foresight for long 3x+1 cone survivors (scorer in fscore374.c).
State x (its set bits), cone life L(x) under the census rule (step t+1 allowed iff t+1 <= FL[U_(t+1)]), so S2(x) = K and life L
give Emax(K) >= L.  Far mode: a new bit b must satisfy bmax < b <= L(x).
Each round: for every beam member x and every b1 in its window, x' = x + 2^b1 gets life L1 and foresight score
S(x') = max over b2 in [L1 - w2, L1] (b2 > b1) of L(x' + 2^b2).  The beam keeps the W best x' by (S, L1).
Records: best L1 is a certified candidate at weight K+1, best L2 at weight K+2.
usage: python3 -I foresight374.py W KEND w1 w2 tag seeds...    (w1 = -1: full b1 window; w2 = -1: one-bit greedy, score = L1)"""
import sys, time, ctypes, numpy as np
W = int(sys.argv[1]); KEND = int(sys.argv[2]); W1 = int(sys.argv[3]); W2 = int(sys.argv[4]); TAG = sys.argv[5]; SEEDS = [int(s) for s in sys.argv[6:]]
lib = ctypes.CDLL('/tmp/w374/fscore.so'); NW = lib.nw(); NB = 64 * NW; MASK = (1 << NB) - 1
UMAX = 60000
FL = np.zeros(UMAX + 2, dtype=np.int32); P3 = np.zeros((UMAX + 2, NW), dtype=np.uint64); p = 1; pl = 1
for u in range(UMAX + 2):
    FL[u] = p.bit_length() - 1 if u < 4000 else 0; P3[u] = np.frombuffer(pl.to_bytes(8 * NW, 'little'), dtype=np.uint64); pl = pl * 3 & MASK
    if u < 4000: p *= 3
# exact floors for large u from the 3^u bit length via log (checked against exact at u < 4000 and spot-checked beyond)
import math
from fractions import Fraction
for u in range(4000, UMAX + 2): FL[u] = int(math.floor(u * math.log2(3)))
for u in list(range(4000, UMAX + 2, 997)) + [UMAX + 1]: assert FL[u] == (3 ** u).bit_length() - 1
FLl = FL.tolist()
I32 = ctypes.POINTER(ctypes.c_int); U64 = ctypes.POINTER(ctypes.c_uint64)
lib.score.restype = ctypes.c_longlong
def life(x):
    t = U = 0; y = x
    while True:
        o = y & 1; U2 = U + o
        if t + 1 > FLl[U2]: return t
        y = (3 * y + 1) >> 1 if o else y >> 1; t += 1; U = U2
def record(x, keep):
    """exact life L and snapshots (low NB bits, U) for the last `keep`+1 times t in [max(0, L - keep), L] (keep < 0: all)"""
    t = U = 0; y = x; buf = []
    while True:
        buf.append((y & MASK, U))
        if keep >= 0 and len(buf) > keep + 1: buf.pop(0)
        o = y & 1; U2 = U + o
        if t + 1 > FLl[U2]: break
        y = (3 * y + 1) >> 1 if o else y >> 1; t += 1; U = U2
    t0 = t - len(buf) + 1
    lows = np.frombuffer(b''.join(v.to_bytes(8 * NW, 'little') for v, _ in buf), dtype=np.uint64).copy()
    Us = np.array([u for _, u in buf], dtype=np.int32)
    return t, t0, lows, Us
STEPS = [0]; FALLBACK = [0, 0]
def scan(x, lo_req, w1, w2):
    """score all b1 in [max(lo_req, L - w1), L]; returns list of (b1, L1, L2, b2)"""
    L = life(x); b1lo = max(lo_req, L - w1 if w1 >= 0 else lo_req)
    if b1lo > L: return L, []
    Lr, t0, lows, Us = record(x, L - b1lo)
    n = L - b1lo + 1; o1 = (ctypes.c_int * n)(); o2 = (ctypes.c_int * n)(); ob = (ctypes.c_int * n)(); ov = (ctypes.c_int * n)()
    STEPS[0] += lib.score(len(Us), t0, lows.ctypes.data_as(U64), Us.ctypes.data_as(I32), P3.ctypes.data_as(U64), FL.ctypes.data_as(I32),
                          b1lo, L, w2, o1, o2, ob, ov)
    res = []
    for i in range(n):
        b1 = b1lo + i; L1, L2, b2 = o1[i], o2[i], ob[i]
        if L1 < 0 or ov[i] > 0:                 # out of bits somewhere: redo this b1 exactly
            FALLBACK[0] += 1; xp = x + (1 << b1); L1 = life(xp)
            if w2 >= 0:
                _, sub = scan(xp, b1 + 1, w2, -1); best = max(((r[1], r[0]) for r in sub), default=(-2, -1)); L2, b2 = best
        res.append((b1, L1, L2, b2))
    return L, res
def bits(x): return [i for i in range(x.bit_length()) if x >> i & 1]
out = open(f'/mnt/project-files/foresight374/raw/beam_{TAG}.txt', 'w')
def emit(s): print(s, flush=True); out.write(s + '\n'); out.flush()
K = bin(SEEDS[0]).count('1'); assert all(bin(s).count('1') == K for s in SEEDS)
beam = {s: (life(s), life(s)) for s in SEEDS}
rec = {}                                        # weight -> (L, x)
def note(k, L, x):
    if k not in rec or L > rec[k][0] or (L == rec[k][0] and x < rec[k][1]): rec[k] = (L, x)
for s in SEEDS: note(K, life(s), s)
emit(f'# foresight374 W {W} w1 {W1} w2 {W2} seeds {SEEDS}')
T0 = time.time()
while K < KEND:
    pool = {}
    for x in beam:
        L, res = scan(x, x.bit_length(), W1, W2)
        for b1, L1, L2, b2 in res:
            xp = x + (1 << b1)
            sc = L2 if W2 >= 0 and L2 >= 0 else L1
            if xp not in pool or (sc, L1) > pool[xp][:2]: pool[xp] = (sc, L1)
            note(K + 1, L1, xp)
            if W2 >= 0 and L2 >= 0: note(K + 2, L2, xp + (1 << b2))
    K += 1
    top = sorted(pool.items(), key=lambda kv: (-kv[1][0], -kv[1][1], kv[0]))[:W]
    beam = dict(top)
    L, x = rec[K]
    emit(f'K {K} L {L} K/L {K / L:.6f} pool {len(pool)} best_score {top[0][1][0]} steps {STEPS[0]} fallbacks {FALLBACK[0]} t {time.time() - T0:.0f}s bits {bits(x)}')
if W2 >= 0 and K + 1 in rec:
    L, x = rec[K + 1]; emit(f'K {K + 1} L {L} K/L {(K + 1) / L:.6f} (lookahead record only) bits {bits(x)}')
