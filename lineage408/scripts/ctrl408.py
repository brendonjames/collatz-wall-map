"""ctrl408.py: lethal controls for Build 408's new pieces.
C1  exit scan (one 12-letter pattern lookup + exact FL test per letter, no arithmetic on the state) vs single steps, for the halved
    maps a = 3 and a = 5 (5x+1 cycles 13, 17 and the orbit of 7; every start x < 20000 for 5x+1 and x < 200000 for 3x+1).
C2  the 192-bit register window with a lagging big integer that catches up by one 12-step table jump every 12 steps (CHAIN=2):
    window == exact z mod 2^192 at every step and the caught-up big integer == exact z, on random big z, for a = 3 and a = 5.
C3  2-adic negative points -1, -5, -17 and rational ghosts 76/5, 251/13 as residues mod 2^400: exit-scan walker vs single steps.
C4  the C burst3 scorer (fscore408.c) vs a pure-Python exhaustive three-bit burst on real stems, and the C peak headroom H1 vs Python.
"""
import random, ctypes, math, sys, numpy as np
out = []
def P(*x):
    s = ' '.join(str(z) for z in x); print(s, flush=True); out.append(s)
def FLtab(a, N):
    o = []; p = 1
    for u in range(N): o.append(p.bit_length() - 1); p *= a
    return o
def pats(a):
    tab = []
    for r in range(4096):
        y = r; u = 0; pat = []; 
        for s in range(12): o = y & 1; pat.append(o); u += o; y = (a * y + 1) >> 1 if o else y >> 1
        tab.append((y, u, pat))
    return tab
def walk_single(a, FL, y, nbits=None, cap=10 ** 9):
    t = U = 0; v = nbits if nbits is not None else 10 ** 18; w = []
    while t < cap:
        if v < 1: return t, ''.join(w), 'bits'
        o = y & 1; U2 = U + o
        if t + 1 > FL[U2]: return t, ''.join(w), 'cone'
        w.append('U' if o else 'D'); y = (a * y + 1) >> 1 if o else y >> 1; t += 1; U = U2; v -= 1
    return t, ''.join(w), 'cap'
def walk_scan(a, FL, tab, y, nbits=None, cap=10 ** 9):
    """12-step blocks: the pattern of y mod 4096 is tested letter by letter against FL (exact); a full pass jumps, a failure ends the
    walk at the failing letter without touching y"""
    t = U = 0; v = nbits if nbits is not None else 10 ** 18; w = []
    while t < cap:
        if v >= 13 and t + 12 <= cap:
            T12, u12, pat = tab[y & 4095]; u = 0
            for s in range(12):
                u += pat[s]
                if t + s + 1 > FL[U + u]:
                    w += ['U' if q else 'D' for q in pat[:s]]; return t + s, ''.join(w), 'cone'
            w += ['U' if q else 'D' for q in pat]; y = (y >> 12) * a ** u12 + T12; t += 12; U += u12; v -= 12; continue
        if v < 1: return t, ''.join(w), 'bits'
        o = y & 1; U2 = U + o
        if t + 1 > FL[U2]: return t, ''.join(w), 'cone'
        w.append('U' if o else 'D'); y = (a * y + 1) >> 1 if o else y >> 1; t += 1; U = U2; v -= 1
    return t, ''.join(w), 'cap'
FL3 = FLtab(3, 6000); FL5 = FLtab(5, 6000); tab3 = pats(3); tab5 = pats(5)
for c in (13, 17, 7):
    a1 = walk_single(5, FL5, c, cap=3000); a2 = walk_scan(5, FL5, tab5, c, cap=3000)
    P('C1 5x+1 start %d: pure-cone life single %d word %s | exit-scan %d word %s | reason %s | agree %s' % (c, a1[0], a1[1][:40], a2[0], a2[1][:40], a1[2], a1 == a2))
dis = 0; mx = (0, 0)
for x in range(1, 20000):
    a1 = walk_single(5, FL5, x, cap=3000); a2 = walk_scan(5, FL5, tab5, x, cap=3000)
    dis += a1 != a2; mx = max(mx, (a1[0], x))
P('C1 5x+1 every start 1 <= x < 20000 (cap 3000): exit-scan vs single disagreements (life, word, reason)', dis, '; longest life', mx)
dis = 0; mx = (0, 0)
for x in range(1, 200000):
    a1 = walk_single(3, FL3, x); a2 = walk_scan(3, FL3, tab3, x)
    dis += a1 != a2; mx = max(mx, (a1[0], x))
P('C1 3x+1 every start 1 <= x < 200000: exit-scan vs single disagreements', dis, '; longest life', mx)
rng = random.Random(408)
for a, tab in ((3, tab3), (5, tab5)):
    bad = 0; steps = 0
    for trial in range(300):
        z = rng.getrandbits(rng.choice([200, 600, 2000])) | 1; zb = z; tb = 0; win = z % (1 << 192); ex = z
        for t in range(1, 121):
            o = ex & 1; ex = (a * ex + 1) >> 1 if o else ex >> 1
            ow = win & 1; win = ((a * win + 1) >> 1 if ow else win >> 1) % (1 << 192)
            # the window's top letters are garbage-tolerant only within its valid bits: 192 - (t - tb) >= 180 here
            if win % (1 << 180) != ex % (1 << 180): bad += 1
            if t - tb == 12:
                T12, u, _ = tab[zb & 4095]; zb = (zb >> 12) * a ** u + T12; tb = t
                if zb != ex: bad += 1
                win = zb % (1 << 192)
            steps += 1
    P('C2 a=%d register window + lagging 12-jump catch-up: 300 random z (200..2000 bits) x 120 steps = %d steps, mismatches %d' % (a, steps, bad))
NB = 400; M = 1 << NB
for name, val in [('-1', -1), ('-5', -5), ('-17', -17), ('76/5', 76 * pow(5, -1, M)), ('251/13', 251 * pow(13, -1, M))]:
    y = val % M; a1 = walk_single(3, FL3, y, NB); a2 = walk_scan(3, FL3, tab3, y, NB)
    P('C3 2-adic %-7s single life %4d (%s) | exit-scan life %4d (%s) | words equal %s' % (name, a1[0], a1[2], a2[0], a2[2], a1[1] == a2[1]))
# C4: burst3 and H1 against Python
lib = ctypes.CDLL('/tmp/w408/fscore.so'); NW = lib.nw(); NB2 = 64 * NW; MASK = (1 << NB2) - 1
UMAX = 4000; FLn = np.array(FL3[:UMAX + 2], dtype=np.int32); P3 = np.zeros((UMAX + 2, NW), dtype=np.uint64); pl = 1
for u in range(UMAX + 2): P3[u] = np.frombuffer(pl.to_bytes(8 * NW, 'little'), dtype=np.uint64); pl = pl * 3 & MASK
I32 = ctypes.POINTER(ctypes.c_int); U64 = ctypes.POINTER(ctypes.c_uint64); lib.burst3.restype = ctypes.c_longlong; lib.score.restype = ctypes.c_longlong
def orbit(x):
    t = U = 0; y = x; buf = [(y, 0)]
    while True:
        o = y & 1; U2 = U + o
        if t + 1 > FL3[U2]: return t, buf
        y = (3 * y + 1) >> 1 if o else y >> 1; t += 1; U = U2; buf.append((y, U))
def life(x): return orbit(x)[0]
def py_burst(s, w, M):
    L = life(s); res = []
    for b1 in range(max(s.bit_length(), L - w), L + 1):
        x1 = s + (1 << b1); L1 = life(x1)
        for b2 in range(max(b1 + 1, L1 - w), L1 + 1):
            x2 = x1 + (1 << b2); L2 = life(x2); best = (-1, -1)
            for b3 in range(max(b2 + 1, L2 - w), L2 + 1):
                L3 = life(x2 + (1 << b3))
                if L3 > best[0]: best = (L3, b3)
            if best[1] >= 0: res.append((best[0], b1, b2, best[1]))
    res.sort(key=lambda r: (-r[0], r[1], r[2], r[3])); return res[:M]
def c_burst(s, w, M):
    L, buf = orbit(s); b1lo = max(s.bit_length(), L - w); seg = buf[b1lo:L + 1]
    lows = np.frombuffer(b''.join((v & MASK).to_bytes(8 * NW, 'little') for v, _ in seg), dtype=np.uint64).copy(); Us = np.array([u for _, u in seg], dtype=np.int32)
    o = (ctypes.c_int * (4 * M))(); sk = ctypes.c_longlong(0)
    lib.burst3(b1lo, lows.ctypes.data_as(U64), Us.ctypes.data_as(I32), P3.ctypes.data_as(U64), FLn.ctypes.data_as(I32), b1lo, L, w, M, o, ctypes.byref(sk))
    return [tuple(o[4 * k:4 * k + 4]) for k in range(M) if o[4 * k] >= 0], sk.value
stems = [sum(1 << b for b in bl) for bl in ([0, 1, 2, 6, 39, 47, 98], [0, 1, 2, 6, 39, 47, 98, 339], [0, 1, 2, 6, 39, 47, 98, 339, 501], [0, 1, 3, 4, 45, 49])]
for s in stems:
    for w in (12, 25):
        a = py_burst(s, w, 16); b, sk = c_burst(s, w, 16)
        P('C4 burst3 stem %s w %d: top-16 C == Python %s (C skipped walks %d) best %s' % ([i for i in range(s.bit_length()) if s >> i & 1][-3:], w, a == b, sk, a[0] if a else None))
# H1 from score() vs Python on the children of one stem
s = stems[1]; L, buf = orbit(s); b1lo = L - 60; seg = buf[b1lo:L + 1]
lows = np.frombuffer(b''.join((v & MASK).to_bytes(8 * NW, 'little') for v, _ in seg), dtype=np.uint64).copy(); Us = np.array([u for _, u in seg], dtype=np.int32)
n = L - b1lo + 1; o1 = (ctypes.c_int * n)(); o2 = (ctypes.c_int * n)(); ob = (ctypes.c_int * n)(); ov = (ctypes.c_int * n)(); oh = (ctypes.c_int * n)()
lib.score(n, b1lo, lows.ctypes.data_as(U64), Us.ctypes.data_as(I32), P3.ctypes.data_as(U64), FLn.ctypes.data_as(I32), b1lo, L, -1, o1, o2, ob, ov, oh)
bad = 0
for i in range(n):
    b1 = b1lo + i; L1, ob1 = orbit(s + (1 << b1)); H = max(FL3[U] - t for t, (_, U) in enumerate(ob1) if t >= max(b1, L1 - 120))
    bad += (L1 != o1[i]) or (H != oh[i])
P('C4 score(): L1 and peak headroom H1 vs Python for %d children of the K=8 champion: mismatches %d' % (n, bad))
open('/mnt/project-files/lineage408/raw/CTRL408.txt', 'w').write('\n'.join(out) + '\n')
