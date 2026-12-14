"""P0 add-on (Build 408): does peak headroom predict the future beyond a candidate's own life?
For each stem (the 374 beam's record setters at K = 8..60), every one-bit child x' = x + 2^b1 (b1 in [L - 250, L]) gets its life L1,
its peak headroom H1 = max_{t in [L1-120, L1]} (FL[U_t] - t), and its best two-bit future L2 (best child life, window 250), all exact
from the C scorer.  Per stem: standardise within the stem, then pool: correlation of L2 with L1, with H1, and the partial correlation
of L2 with H1 given L1 (the part of headroom that the own life does not already carry)."""
import ctypes, numpy as np, math, ast
lib = ctypes.CDLL('/tmp/w408/fscore.so'); NW = lib.nw(); MASK = (1 << 64 * NW) - 1; lib.score.restype = ctypes.c_longlong
UM = 30000; FLl = []; p = 1
for u in range(4000): FLl.append(p.bit_length() - 1); p *= 3
FLl += [int(math.floor(u * math.log2(3))) for u in range(4000, UM)]
FL = np.array(FLl, dtype=np.int32); P3 = np.zeros((UM, NW), dtype=np.uint64); pl = 1
for u in range(UM): P3[u] = np.frombuffer(pl.to_bytes(8 * NW, 'little'), dtype=np.uint64); pl = pl * 3 & MASK
I32 = ctypes.POINTER(ctypes.c_int); U64 = ctypes.POINTER(ctypes.c_uint64)
def orbit(x):
    t = U = 0; y = x; buf = [(y, 0)]
    while True:
        o = y & 1; U2 = U + o
        if t + 1 > FLl[U2]: return t, buf
        y = (3 * y + 1) >> 1 if o else y >> 1; t += 1; U = U2; buf.append((y, U))
stems = []
for l in open('/mnt/project-files/foresight374/raw/beam_f256w250.txt'):
    if l.startswith('K ') and 'lookahead' not in l:
        K = int(l.split()[1])
        if 8 <= K <= 60: stems.append((K, sum(1 << b for b in ast.literal_eval(l[l.index('bits') + 5:].strip()))))
Z = []; RAW = []; out = []
def say(s): print(s); out.append(s)
for K, x in stems:
    L, buf = orbit(x); b1lo = max(x.bit_length(), L - 250); seg = buf[b1lo:L + 1]
    lows = np.frombuffer(b''.join((v & MASK).to_bytes(8 * NW, 'little') for v, _ in seg), dtype=np.uint64).copy(); Us = np.array([u for _, u in seg], dtype=np.int32)
    n = L - b1lo + 1; o1 = (ctypes.c_int * n)(); o2 = (ctypes.c_int * n)(); ob = (ctypes.c_int * n)(); ov = (ctypes.c_int * n)(); oh = (ctypes.c_int * n)()
    lib.score(n, b1lo, lows.ctypes.data_as(U64), Us.ctypes.data_as(I32), P3.ctypes.data_as(U64), FL.ctypes.data_as(I32), b1lo, L, 250, o1, o2, ob, ov, oh)
    rows = [(o1[i], oh[i], o2[i]) for i in range(n) if o1[i] >= 0 and o2[i] >= 0 and ov[i] == 0]
    a = np.array(rows, dtype=float)
    if len(a) < 10: continue
    s = a.std(0); s[s == 0] = 1; Z.append((a - a.mean(0)) / s); RAW.append(a - a.mean(0))
Z = np.vstack(Z); c = np.corrcoef(Z.T)
r12, r1h, r2h = c[0, 2], c[0, 1], c[1, 2]
part = (r2h - r12 * r1h) / math.sqrt((1 - r12 ** 2) * (1 - r1h ** 2))
say(f'stems {len(stems)} (374 record setters K = 8..60), children pooled {len(Z)}')
say(f'corr(L2, L1) = {r12:.3f}   corr(L2, H1) = {r2h:.3f}   corr(L1, H1) = {r1h:.3f}   partial corr(L2, H1 | L1) = {part:.3f}')
R = np.vstack(RAW); A = np.c_[R[:, 0], R[:, 1]]; coef, *_ = np.linalg.lstsq(A, R[:, 2], rcond=None)
say(f'raw within-stem regression L2 ~ {coef[0]:.3f} L1 + {coef[1]:.3f} H1   => one headroom unit is worth {coef[1] / coef[0]:.2f} steps of own life')
# top-decile view: among children in the top 10% by L1 within their stem, does H1 split the future?
open('/mnt/project-files/lineage408/raw/P0_hpredict.txt', 'w').write('\n'.join(out) + '\n')
