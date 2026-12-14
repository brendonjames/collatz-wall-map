"""b32steer374.py: far-bit beam steering on B_{3,2} (letters H: y/2, S: (3y+1)/4, L: (9y+5)/8 at y = 3 mod 8, l: (9y+9)/8 at 7 mod 8).
Cone life of x = number of returns R taken while 3^U >= 2^Kb holds after each return (the census rule of 316/328/344), so
S2(x) = K and life L give Emax_B32(K) >= L.
Restart identity (PROVED, same shape as 3x+1): the letter at time t reads exactly the consumed bits Kb_t .. Kb_(t+1) - 1 of x's
affine image, so adding 2^b leaves every letter with Kb_(t+1) <= b unchanged, and at t* = last time with Kb_t <= b:
R^t*(x + 2^b) = R^t*(x) + 3^(U_t*) 2^(b - Kb_t*).  All arithmetic here is exact Python integers.
usage: python3 -I b32steer374.py W KEND K0 w1 w2 tag     (w2 = -1: one-bit greedy; w1 = -1: full far window)"""
import sys, time
W = int(sys.argv[1]); KEND = int(sys.argv[2]); K0 = int(sys.argv[3]); W1 = int(sys.argv[4]); W2 = int(sys.argv[5]); TAG = sys.argv[6]
UM = 4000; FL = []; p = 1
for u in range(UM): FL.append(p.bit_length() - 1); p *= 3
P3 = [3 ** u for u in range(UM)]
def stepc(y):
    if y & 1 == 0: return y >> 1, 1, 0
    if y & 3 == 1: return (3 * y + 1) >> 2, 2, 1
    return ((9 * y + 5) >> 3, 3, 2) if y & 7 == 3 else ((9 * y + 9) >> 3, 3, 2)
def walk(y, t, U, Kb, rec=None):
    while True:
        if rec is not None: rec.append((y, U, Kb))
        y2, sh, dU = stepc(y)
        if Kb + sh > FL[U + dU]: return t
        y, t, U, Kb = y2, t + 1, U + dU, Kb + sh
def life(x): return walk(x, 0, 0, 0)
def restart(rec, b):
    """index t* = last t with Kb_t <= b, and the restarted state"""
    lo, hi = 0, len(rec) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if rec[mid][2] <= b: lo = mid
        else: hi = mid - 1
    y, U, Kb = rec[lo]
    return lo, y + P3[U] * (1 << (b - Kb)), U, Kb
STEPS = [0]
def expand(x):
    rec = []; L = walk(x, 0, 0, 0, rec); KbL = rec[-1][2]
    lo = x.bit_length(); hi = KbL + 2
    if W1 >= 0: lo = max(lo, KbL - W1)
    out = []
    for b1 in range(lo, hi + 1):
        ts, y, U, Kb = restart(rec, b1)
        rec1 = rec[:ts]; L1 = walk(y, ts, U, Kb, rec1)
        best = -1; bb = -1
        if W2 >= 0:
            Kb1 = rec1[-1][2]
            for b2 in range(max(b1 + 1, Kb1 - W2), Kb1 + 3):
                ts2, y2, U2, Kbb = restart(rec1, b2)
                L2 = walk(y2, ts2, U2, Kbb)
                if L2 > best: best, bb = L2, b2
        out.append((b1, L1, best, bb))
    return out
def bits(x): return [i for i in range(x.bit_length()) if x >> i & 1]
cands = [x for x in range(10, 1 << 16) if bin(x).count('1') == K0]
seeds = sorted(cands, key=lambda x: (-life(x), x))[:W]
beam = {s: 0 for s in seeds}; rec_best = {K0: (life(seeds[0]), seeds[0])}
o = open(f'/mnt/project-files/foresight374/raw/b32beam_{TAG}.txt', 'w')
def emit(s): print(s, flush=True); o.write(s + '\n'); o.flush()
emit(f'# b32steer374 W {W} K0 {K0} w1 {W1} w2 {W2}; seeds = the {W} longest-lived x < 2^16 with S2 = {K0}')
emit(f'K {K0} L {rec_best[K0][0]} bits {bits(rec_best[K0][1])}')
def note(k, L, x):
    if k not in rec_best or L > rec_best[k][0] or (L == rec_best[k][0] and x < rec_best[k][1]): rec_best[k] = (L, x)
K = K0; T0 = time.time()
while K < KEND:
    pool = {}
    for x in beam:
        for b1, L1, L2, b2 in expand(x):
            xp = x + (1 << b1); sc = L2 if W2 >= 0 and L2 >= 0 else L1
            if xp not in pool or (sc, L1) > pool[xp]: pool[xp] = (sc, L1)
            note(K + 1, L1, xp)
            if W2 >= 0 and L2 >= 0: note(K + 2, L2, xp + (1 << b2))
    K += 1
    top = sorted(pool.items(), key=lambda kv: (-kv[1][0], -kv[1][1], kv[0]))[:W]; beam = dict(top)
    L, x = rec_best[K]
    emit(f'K {K} L {L} K/L {K / L:.5f} pool {len(pool)} t {time.time() - T0:.0f}s bits {bits(x)}')
