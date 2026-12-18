"""Build 412 shared library.  Machines, coin rule and tilt exactly as walshfive407 (lib407.py / tree407.c).
Exact integers throughout: the k-step landing operator N_k(h) is an 8 x 2^(2+3k) integer matrix scaled by 2^(3k-1);
tree accumulators from e2_desertmass412.c are read as Python ints."""
import numpy as np
MACH = {'B32': 9, 'B32P': 9, 'B52': 25}
MAXN, W, KM, RB = 28, 90, 8, 14
POP = np.array([bin(i).count('1') for i in range(8)], dtype=np.int64)
def step_np(m, y):
    if m == 'B32':  return np.where(y % 8 == 3, (9 * y + 5) // 8, (9 * y + 9) // 8)
    if m == 'B32P': return np.where(y % 8 == 3, (9 * y + 5) // 8, (9 * y - 7) // 8)
    return np.where(y % 8 == 3, (25 * y + 5) // 8, (25 * y + 1) // 8)
def step_int(m, y):
    if m == 'B32':  return (9 * y + 5) // 8 if y % 8 == 3 else (9 * y + 9) // 8
    if m == 'B32P': return (9 * y + 5) // 8 if y % 8 == 3 else (9 * y - 7) // 8
    return (25 * y + 5) // 8 if y % 8 == 3 else (25 * y + 1) // 8
def ghosts(m, bits):
    mod = 1 << bits
    if m == 'B32': g = (-5, -9)
    elif m == 'B32P': g = (7, -5)
    else: i17 = pow(17, -1, mod); g = (-5 * i17, -1 * i17)
    return tuple(x % mod for x in g)
def landing(m, k, h):
    """N_k(h): returns L (2^K x 8 int64, L[u, b] = N[b][u]) with K = 2 + 3k, scale 2^(3k-1).
    Column u: the 2^(k-1) paths of k-1 steps from image u at phase h (children t = c, c + 4, tilt 2^-pop(t)), then the landing
    point y = z + c h at phase h P^(k-1) with weight 2^-pop(c); b = bits 2..4 of y."""
    P = MACH[m]; K = 2 + 3 * k; mod = 1 << K
    u = np.arange(mod, dtype=np.int64); zs = [u]; ws = [np.zeros(mod, dtype=np.int64)]; hh = h % mod
    for _ in range(k - 1):
        nz, nw = [], []
        for z, w in zip(zs, ws):
            c = (3 - z) % 4
            for q in (0, 1):
                t = c + 4 * q; nz.append(step_np(m, z + t * hh)); nw.append(w + POP[t])
        zs, ws = nz, nw; hh = hh * P % mod
    L = np.zeros((mod, 8), dtype=np.int64); E = 3 * k - 1; rows = np.arange(mod)
    for z, w in zip(zs, ws):
        c = (3 - z) % 4; y = z + c * hh; b = (y >> 2) & 7
        np.add.at(L, (rows, b), np.left_shift(1, E - w - POP[c]))
    return L
def free_mask(m, k, bits):
    """u mod 2^bits with k consecutive zero coins legal (z = 3 mod 4 at each of k steps of the t = 0 path); needs bits >= 3k - 1."""
    z = np.arange(1 << bits, dtype=np.int64); ok = np.ones(1 << bits, dtype=bool)
    for _ in range(k): ok &= (z % 4 == 3); z = step_np(m, z)
    return ok
def ghost_mask(m, k, bits):
    u = np.arange(1 << bits, dtype=np.int64); msk = (1 << (3 * k - 1)) - 1; g = ghosts(m, 3 * k - 1)
    return ((u & msk) == g[0]) | ((u & msk) == g[1])
# ---------------------------------------------------------------- tree accumulators
def _u128(buf, off, n):
    a = np.frombuffer(buf, dtype=np.uint64, count=2 * n, offset=off).reshape(n, 2)
    return [int(lo) | (int(hi) << 64) for lo, hi in a]
class Tree:
    """Exact accumulators of e2_desertmass412.c.  All values are returned as Python ints with an explicit scale."""
    def __init__(self, m, path=None):
        self.m = m; buf = open(path or f'/tmp/k412/A_{m}.bin', 'rb').read(); N1 = MAXN + 1; K1 = KM + 1
        o = 0
        res = np.frombuffer(buf, dtype=np.uint64, count=2 * N1 * (1 << RB), offset=o).reshape(N1, 1 << RB, 2); o += 16 * N1 * (1 << RB)
        self._res = res
        def u64blk():
            nonlocal o; a = np.frombuffer(buf, dtype=np.uint64, count=N1 * K1 * W, offset=o).reshape(N1, K1, W); o += 8 * N1 * K1 * W; return a
        self.F, self.FC, self.G = u64blk(), u64blk(), u64blk()
        def u128blk(extra):
            nonlocal o; n = N1 * K1 * W * extra
            a = np.frombuffer(buf, dtype=np.uint64, count=2 * n, offset=o).reshape(N1, K1, W, extra, 2) if extra > 1 else \
                np.frombuffer(buf, dtype=np.uint64, count=2 * n, offset=o).reshape(N1, K1, W, 2)
            o += 16 * n; return a
        self.AA, self.AF, self.AG = u128blk(8), u128blk(8), u128blk(8)
        self.SM, self.SQ, self.SMB, self.SMBF = u128blk(1), u128blk(1), u128blk(1), u128blk(1)
        assert o == len(buf), (o, len(buf))
    @staticmethod
    def _int(a):  # (...,2) uint64 -> python int
        return int(a[0]) | (int(a[1]) << 64)
    def res(self, n, bits):
        """tilted residue vector of depth n mod 2^bits, scaled by 2^84 (exact ints)."""
        r = self._res[n]; v = [int(lo) | (int(hi) << 64) for lo, hi in r]
        out = [0] * (1 << bits)
        for u, x in enumerate(v):
            if x: out[u & ((1 << bits) - 1)] += x
        return out
    def mass(self, cnt, n, k):
        """sum_w cnt[n][k][w] 2^(84 - w): tilted node mass, scale 2^84."""
        return sum(int(cnt[n][k][w]) << (84 - w) for w in range(W) if cnt[n][k][w])
    def agg(self, A, n, k):
        """8-vector sum_w A[n][k][w][b] 2^(84 - w), scale 2^(84 + 3k - 1)."""
        return [sum(self._int(A[n][k][w][b]) << (84 - w) for w in range(W) if A[n][k][w][b].any()) for b in range(8)]
    def scal(self, A, n, k):
        return sum(self._int(A[n][k][w]) << (84 - w) for w in range(W) if A[n][k][w].any())
