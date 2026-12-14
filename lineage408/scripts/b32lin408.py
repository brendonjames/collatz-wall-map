"""b32lin408.py (Build 408): B_{3,2} far-bit beam (a copy of Build 374's b32steer374.py logic: letters H: y/2, S: (3y+1)/4,
L: (9y+5)/8 at y = 3 mod 8, l: (9y+9)/8 at 7 mod 8; cone: 3^U >= 2^Kb after each return; restart identity at the last t* with
Kb_t* <= b) with a return counter (budget = returns walked), plus the same three Build 408 pieces as lineage408.py:
HTB = 1: key (S, H1, L1), H1 = max over the last HW returns of (FL[U_t] - Kb_t);  NSTEM stems of level K-2 per round, ranked by the
backpropagated value max(L, S - SREF) (ancestors: v - d SREF), get an exhaustive three-bit burst (windows BW bits) to level K+1;
the BTOP best are scored with the one-bit scan and injected.  Exact Python integers throughout.
usage: python3 -I -B b32lin408.py W KEND K0 w1 w2 tag HTB NSTEM BW BTOP SREF HW"""
import sys, time
W = int(sys.argv[1]); KEND = int(sys.argv[2]); K0 = int(sys.argv[3]); W1 = int(sys.argv[4]); W2 = int(sys.argv[5]); TAG = sys.argv[6]
HTB = int(sys.argv[7]); NSTEM = int(sys.argv[8]); BW = int(sys.argv[9]); BTOP = int(sys.argv[10]); SREF = float(sys.argv[11]); HW = int(sys.argv[12])
UM = 4000; FL = []; p = 1
for u in range(UM): FL.append(p.bit_length() - 1); p *= 3
P3 = [3 ** u for u in range(UM)]
RET = [0]
def stepc(y):
    if y & 1 == 0: return y >> 1, 1, 0
    if y & 3 == 1: return (3 * y + 1) >> 2, 2, 1
    return ((9 * y + 5) >> 3, 3, 2) if y & 7 == 3 else ((9 * y + 9) >> 3, 3, 2)
def walk(y, t, U, Kb, rec=None):
    while True:
        if rec is not None: rec.append((y, U, Kb))
        y2, sh, dU = stepc(y)
        if Kb + sh > FL[U + dU]: return t
        y, t, U, Kb = y2, t + 1, U + dU, Kb + sh; RET[0] += 1
def life(x): return walk(x, 0, 0, 0)
def hpeak(rec):
    return max(FL[U] - Kb for _, U, Kb in rec[-HW - 1:])
def restart(rec, b):
    lo, hi = 0, len(rec) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if rec[mid][2] <= b: lo = mid
        else: hi = mid - 1
    y, U, Kb = rec[lo]
    return lo, y + P3[U] * (1 << (b - Kb)), U, Kb
def expand(x, w1, w2):
    rec = []; L = walk(x, 0, 0, 0, rec); KbL = rec[-1][2]
    lo = x.bit_length(); hi = KbL + 2
    if w1 >= 0: lo = max(lo, KbL - w1)
    out = []
    for b1 in range(lo, hi + 1):
        ts, y, U, Kb = restart(rec, b1)
        rec1 = rec[:ts]; L1 = walk(y, ts, U, Kb, rec1); H1 = hpeak(rec1)
        best = -1; bb = -1
        if w2 >= 0:
            Kb1 = rec1[-1][2]
            for b2 in range(max(b1 + 1, Kb1 - w2), Kb1 + 3):
                ts2, y2, U2, Kbb = restart(rec1, b2)
                L2 = walk(y2, ts2, U2, Kbb)
                if L2 > best: best, bb = L2, b2
        out.append((b1, L1, best, bb, H1))
    return out
def burst(x, w):
    """exhaustive three new bits, each in the last w bits (+2) of its parent's consumed range; best b3 per (b1, b2); top BTOP"""
    rec = []; L = walk(x, 0, 0, 0, rec); KbL = rec[-1][2]; res = []
    for b1 in range(max(x.bit_length(), KbL - w), KbL + 3):
        ts, y, U, Kb = restart(rec, b1); rec1 = rec[:ts]; walk(y, ts, U, Kb, rec1); Kb1 = rec1[-1][2]
        for b2 in range(max(b1 + 1, Kb1 - w), Kb1 + 3):
            ts2, y2, U2, Kb2 = restart(rec1, b2); rec2 = rec1[:ts2]; walk(y2, ts2, U2, Kb2, rec2); KbB = rec2[-1][2]
            best = (-1, -1)
            for b3 in range(max(b2 + 1, KbB - w), KbB + 3):
                ts3, y3, U3, Kb3 = restart(rec2, b3); L3 = walk(y3, ts3, U3, Kb3)
                if L3 > best[0]: best = (L3, b3)
            if best[1] >= 0: res.append((best[0], b1, b2, best[1]))
    res.sort(key=lambda r: (-r[0], r[1], r[2], r[3])); return res[:BTOP]
def bits(x): return [i for i in range(x.bit_length()) if x >> i & 1]
cands = [x for x in range(10, 1 << 16) if bin(x).count('1') == K0]
seeds = sorted(cands, key=lambda x: (-life(x), x))[:W]
RET[0] = 0
beam = {s: 0 for s in seeds}; rec_best = {K0: (life(seeds[0]), seeds[0])}; RET[0] = 0
o = open(f'/mnt/project-files/lineage408/raw/b32lin_{TAG}.txt', 'w')
def emit(s): print(s, flush=True); o.write(s + '\n'); o.flush()
emit(f'# b32lin408 W {W} K0 {K0} w1 {W1} w2 {W2} HTB {HTB} NSTEM {NSTEM} BW {BW} BTOP {BTOP} SREF {SREF} HW {HW}; seeds = the {W} longest-lived x < 2^16 with S2 = {K0}')
emit(f'K {K0} L {rec_best[K0][0]} bits {bits(rec_best[K0][1])}')
def note(k, L, x):
    if k not in rec_best or L > rec_best[k][0] or (L == rec_best[k][0] and x < rec_best[k][1]): rec_best[k] = (L, x)
arch = {}; parent = {}; done = set(); BR = [0]
def lift(x, v, k):
    d = 1; a = parent.get(x)
    while a is not None and d <= 3:
        lv = arch.get(k - d)
        if lv is None: break
        nv = v - d * SREF
        if a in lv and lv[a] >= nv: break
        lv[a] = max(lv.get(a, -1e18), nv); a = parent.get(a); d += 1
K = K0; T0 = time.time()
while K < KEND:
    pool = {}
    for x in beam:
        for b1, L1, L2, b2, H1 in expand(x, W1, W2):
            xp = x + (1 << b1); sc = L2 if W2 >= 0 and L2 >= 0 else L1
            key = (sc, H1, L1) if HTB else (sc, L1)
            if xp not in pool or key > pool[xp]: pool[xp] = key; parent[xp] = x
            note(K + 1, L1, xp)
            if W2 >= 0 and L2 >= 0: note(K + 2, L2, xp + (1 << b2))
    ninj = 0; inj = set()
    if NSTEM > 0:
        lv = arch.setdefault(K + 1, {})
        for xp, key in pool.items(): lv[xp] = max(lv.get(xp, -1e18), max(key[-1], key[0] - SREF))
        for xp in pool: lift(xp, lv[xp], K + 1)
        stems = sorted(((v, -x, x) for x, v in arch.get(K - 2, {}).items() if x not in done), reverse=True)[:NSTEM]
        for v, _, s in stems:
            done.add(s); r0 = RET[0]
            for L3, b1, b2, b3 in burst(s, BW):
                x3 = s + (1 << b1) + (1 << b2) + (1 << b3); note(K + 1, L3, x3)
                x1 = s + (1 << b1); x2 = x1 + (1 << b2); parent.setdefault(x1, s); parent.setdefault(x2, x1); parent.setdefault(x3, x2)
                sub = expand(x3, W2, -1); best = max(((r[1], r[0]) for r in sub), default=(-1, -1))
                sc = best[0] if best[0] >= 0 else L3
                if best[0] >= 0: note(K + 2, best[0], x3 + (1 << best[1]))
                rr = []; walk(x3, 0, 0, 0, rr); H = hpeak(rr)
                key = (sc, H, L3) if HTB else (sc, L3)
                if x3 not in pool or key > pool[x3]:
                    if x3 not in pool: inj.add(x3); ninj += 1
                    pool[x3] = key
                lv[x3] = max(lv.get(x3, -1e18), max(L3, sc - SREF)); lift(x3, lv[x3], K + 1)
            BR[0] += RET[0] - r0
        for k in list(arch):
            if k < K - 3: del arch[k]
    K += 1
    top = sorted(pool.items(), key=lambda kv: (tuple(-v for v in kv[1]), kv[0]))[:W]; beam = dict(top)
    L, x = rec_best[K]
    emit(f'K {K} L {L} K/L {K / L:.5f} pool {len(pool)} returns {RET[0]} burst_returns {BR[0]} injected {ninj} inbeam {sum(1 for x in beam if x in inj)} t {time.time() - T0:.0f}s bits {bits(x)}')
