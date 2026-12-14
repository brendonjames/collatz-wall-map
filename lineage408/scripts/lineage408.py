"""lineage408.py (Build 408): far-bit beam with two-bit foresight (a line-for-line copy of Build 374's foresight beam, scorer copied to
fscore408.c) plus three optional pieces:
  HTB  = 2: headroom-weighted score S + LAM*H1 (env LAM, default 5.3 = the P0 regression weight).
  HTB  = 1: peak-headroom tie-break.  Pool key (score S, H1, L1) instead of (S, L1), H1 = max_{t in [L1-120, L1]} (FL[U_t] - t).
  NSTEM > 0: backpropagating lineage archive.  Every pool entry at level k gets the value v = max(L1, S - SREF) (S is a life one
       level deeper, so it is put back on level k's scale by one slope SREF); ancestors up to 3 levels back take
       max(own, v - d SREF).  Each round, the NSTEM best not-yet-burst stems of level K-2 (beam members and runner-ups alike) get an
       exhaustive three-bit burst (windows BW, C burst3) straight to level K+1; the top BTOP results per stem are scored with the
       same one-bit foresight scan and injected into the level-(K+1) pool before the beam is cut.
Census rule: step t+1 allowed iff t+1 <= FL[U_(t+1)]; S2(x) = K and life L give Emax(K) >= L (certified by verify345.py).
usage: python3 -I -B lineage408.py W KEND w1 w2 tag HTB NSTEM BW BTOP SREF seeds..."""
import sys, time, ctypes, numpy as np, math
W = int(sys.argv[1]); KEND = int(sys.argv[2]); W1 = int(sys.argv[3]); W2 = int(sys.argv[4]); TAG = sys.argv[5]
HTB = int(sys.argv[6]); NSTEM = int(sys.argv[7]); BW = int(sys.argv[8]); BTOP = int(sys.argv[9]); SREF = float(sys.argv[10])
SEEDS = [int(s) for s in sys.argv[11:]]
import os; LAM = float(os.environ.get('LAM', '5.3'))
lib = ctypes.CDLL('/tmp/w408/fscore.so'); NW = lib.nw(); NB = 64 * NW; MASK = (1 << NB) - 1
UMAX = 60000
FL = np.zeros(UMAX + 2, dtype=np.int32); P3 = np.zeros((UMAX + 2, NW), dtype=np.uint64); p = 1; pl = 1
for u in range(UMAX + 2):
    FL[u] = p.bit_length() - 1 if u < 4000 else 0; P3[u] = np.frombuffer(pl.to_bytes(8 * NW, 'little'), dtype=np.uint64); pl = pl * 3 & MASK
    if u < 4000: p *= 3
for u in range(4000, UMAX + 2): FL[u] = int(math.floor(u * math.log2(3)))
for u in list(range(4000, UMAX + 2, 997)) + [UMAX + 1]: assert FL[u] == (3 ** u).bit_length() - 1
FLl = FL.tolist()
I32 = ctypes.POINTER(ctypes.c_int); U64 = ctypes.POINTER(ctypes.c_uint64)
lib.score.restype = ctypes.c_longlong; lib.burst3.restype = ctypes.c_longlong
def life(x):
    t = U = 0; y = x
    while True:
        o = y & 1; U2 = U + o
        if t + 1 > FLl[U2]: return t
        y = (3 * y + 1) >> 1 if o else y >> 1; t += 1; U = U2
def life_h(x, hw=120):
    t = U = 0; y = x; hs = [0]
    while True:
        o = y & 1; U2 = U + o
        if t + 1 > FLl[U2]: return t, max(hs[max(0, t - hw):t + 1])
        y = (3 * y + 1) >> 1 if o else y >> 1; t += 1; U = U2; hs.append(FLl[U] - t)
def record(x, keep):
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
STEPS = [0]; BSTEPS = [0]; FALLBACK = [0, 0]; SKIP = ctypes.c_longlong(0)
def scan(x, lo_req, w1, w2):
    """score all b1 in [max(lo_req, L - w1), L]; returns list of (b1, L1, L2, b2, H1)"""
    L = life(x); b1lo = max(lo_req, L - w1 if w1 >= 0 else lo_req)
    if b1lo > L: return L, []
    Lr, t0, lows, Us = record(x, L - b1lo)
    n = L - b1lo + 1; o1 = (ctypes.c_int * n)(); o2 = (ctypes.c_int * n)(); ob = (ctypes.c_int * n)(); ov = (ctypes.c_int * n)(); oh = (ctypes.c_int * n)()
    STEPS[0] += lib.score(len(Us), t0, lows.ctypes.data_as(U64), Us.ctypes.data_as(I32), P3.ctypes.data_as(U64), FL.ctypes.data_as(I32),
                          b1lo, L, w2, o1, o2, ob, ov, oh)
    res = []
    for i in range(n):
        b1 = b1lo + i; L1, L2, b2, H1 = o1[i], o2[i], ob[i], oh[i]
        if L1 < 0 or ov[i] > 0:
            FALLBACK[0] += 1; xp = x + (1 << b1); L1, H1 = life_h(xp)
            if w2 >= 0:
                _, sub = scan(xp, b1 + 1, w2, -1); best = max(((r[1], r[0]) for r in sub), default=(-2, -1)); L2, b2 = best
        res.append((b1, L1, L2, b2, H1))
    return L, res
def burst(x, w):
    L = life(x); b1lo = max(x.bit_length(), L - w)
    if b1lo > L: return []
    Lr, t0, lows, Us = record(x, L - b1lo)
    out = (ctypes.c_int * (4 * BTOP))()
    st = lib.burst3(t0, lows.ctypes.data_as(U64), Us.ctypes.data_as(I32), P3.ctypes.data_as(U64), FL.ctypes.data_as(I32), b1lo, L, w, BTOP, out, ctypes.byref(SKIP))
    STEPS[0] += st; BSTEPS[0] += st
    return [tuple(out[4 * k:4 * k + 4]) for k in range(BTOP) if out[4 * k] >= 0]
def bits(x): return [i for i in range(x.bit_length()) if x >> i & 1]
out = open(f'/mnt/project-files/lineage408/raw/lin_{TAG}.txt', 'w')
def emit(s): print(s, flush=True); out.write(s + '\n'); out.flush()
K = bin(SEEDS[0]).count('1'); assert all(bin(s).count('1') == K for s in SEEDS)
beam = {s: (life(s), life(s)) for s in SEEDS}
rec = {}
def note(k, L, x):
    if k not in rec or L > rec[k][0] or (L == rec[k][0] and x < rec[k][1]): rec[k] = (L, x)
for s in SEEDS: note(K, life(s), s)
emit(f'# lineage408 W {W} w1 {W1} w2 {W2} HTB {HTB} LAM {LAM if HTB == 2 else "-"} NSTEM {NSTEM} BW {BW} BTOP {BTOP} SREF {SREF} seeds {SEEDS}')
arch = {}; parent = {}; burst_done = set(); inj_stats = [0, 0]      # injected, injected that entered the beam
def lift(x, v, k):
    """backprop value v of x (level k) to up to 3 ancestors"""
    d = 1; a = parent.get(x)
    while a is not None and d <= 3:
        lv = arch.get(k - d)
        if lv is None: break
        nv = v - d * SREF
        if a in lv and lv[a] >= nv: break
        lv[a] = max(lv.get(a, -1e18), nv); a = parent.get(a); d += 1
T0 = time.time()
while K < KEND:
    pool = {}
    for x in beam:
        L, res = scan(x, x.bit_length(), W1, W2)
        for b1, L1, L2, b2, H1 in res:
            xp = x + (1 << b1)
            sc = L2 if W2 >= 0 and L2 >= 0 else L1
            if HTB == 2: sc = sc + LAM * H1                   # headroom-weighted score: one headroom unit = LAM steps of life
            key = (sc, H1, L1) if HTB == 1 else (sc, L1)
            if xp not in pool or key > pool[xp]:
                pool[xp] = key
                if NSTEM > 0: parent[xp] = x               # lineage links are kept only when the archive is on (memory)
            note(K + 1, L1, xp)
            if W2 >= 0 and L2 >= 0: note(K + 2, L2, xp + (1 << b2))
    ninj = 0; injected = set()
    if NSTEM > 0:
        lv = arch.setdefault(K + 1, {})
        for xp, key in pool.items():
            v = max(key[-1], key[0] - SREF); lv[xp] = max(lv.get(xp, -1e18), v)
        for xp in pool: lift(xp, lv[xp], K + 1)
        stems = sorted(((v, -x, x) for x, v in arch.get(K - 2, {}).items() if x not in burst_done), reverse=True)[:NSTEM]
        for v, _, s in stems:
            burst_done.add(s)
            for L3, b1, b2, b3 in burst(s, BW):
                x3 = s + (1 << b1) + (1 << b2) + (1 << b3); note(K + 1, L3, x3)
                x1 = s + (1 << b1); x2 = x1 + (1 << b2); parent.setdefault(x1, s); parent.setdefault(x2, x1); parent.setdefault(x3, x2)
                Lc, sub = scan(x3, x3.bit_length(), W2, -1)
                best = max(((r[1], r[0]) for r in sub), default=(-2, -1)); sc = best[0] if best[0] >= 0 else L3
                if best[0] >= 0: note(K + 2, best[0], x3 + (1 << best[1]))
                _, H = life_h(x3)
                key = (sc, H, L3) if HTB else (sc, L3)
                if x3 not in pool or key > pool[x3]:
                    if x3 not in pool: injected.add(x3); ninj += 1
                    pool[x3] = key
                lv[x3] = max(lv.get(x3, -1e18), max(L3, sc - SREF)); lift(x3, lv[x3], K + 1)
        for k in list(arch):
            if k < K - 3: del arch[k]
    K += 1
    top = sorted(pool.items(), key=lambda kv: (tuple(-v for v in kv[1]), kv[0]))[:W]
    beam = dict(top); inb = sum(1 for x in beam if x in injected); inj_stats[0] += ninj; inj_stats[1] += inb
    if NSTEM > 0 and K - 5 > 0:
        keep = set(beam) | set(arch.get(K, {})) | set(arch.get(K - 1, {})) | set(arch.get(K - 2, {})) | set(arch.get(K - 3, {}))
        if len(parent) > 4 * len(keep) + 100000: parent = {x: a for x, a in parent.items() if x in keep}
    L, x = rec[K]
    emit(f'K {K} L {L} K/L {K / L:.6f} pool {len(pool)} best_score {top[0][1][0]} steps {STEPS[0]} burst_steps {BSTEPS[0]} injected {ninj} inbeam {inb} fallbacks {FALLBACK[0]} t {time.time() - T0:.0f}s bits {bits(x)}')
if W2 >= 0 and K + 1 in rec:
    L, x = rec[K + 1]; emit(f'K {K + 1} L {L} K/L {(K + 1) / L:.6f} (lookahead record only) bits {bits(x)}')
emit(f'# done: steps {STEPS[0]} burst_steps {BSTEPS[0]} skipped_walks {SKIP.value} injected_total {inj_stats[0]} injected_in_beam_total {inj_stats[1]} wall {time.time() - T0:.0f}s')
