"""Build 413 shared library.  Machines, coin rule and tilt exactly as walshfive407 / key3ghost412 (lib412.py), copied here
so that nothing is imported from (or written into) the read-only folders.  Exact integers / Fractions throughout.

landing_paths(m, k, h, u) walks the 2^(k-1) paths of the k-step landing operator for an arbitrary array of residues u
(one path at a time, so memory is O(len(u))) and yields, per path, (coin code, bucket, integer weight exponent)."""
import numpy as np
from fractions import Fraction as Fr
MACH = {'B32': 9, 'B32P': 9, 'B52': 25}
MAXN, W, RB = 28, 90, 14
POP = np.array([bin(i).count('1') for i in range(8)], dtype=np.int64)
def step_np(m, y):
    if m == 'B32':  return np.where(y % 8 == 3, (9 * y + 5) // 8, (9 * y + 9) // 8)
    if m == 'B32P': return np.where(y % 8 == 3, (9 * y + 5) // 8, (9 * y - 7) // 8)
    return np.where(y % 8 == 3, (25 * y + 5) // 8, (25 * y + 1) // 8)
def ghosts(m, bits):
    mod = 1 << bits
    if m == 'B32': g = (-5, -9)
    elif m == 'B32P': g = (7, -5)
    else: i17 = pow(17, -1, mod); g = (-5 * i17, -1 * i17)
    return tuple(x % mod for x in g)
def mU(k): return Fr(27, 32) ** (k - 1) * Fr(9, 16)
def landing_paths(m, k, h, u):
    """yields (coins, b, e) per path: coins = int code of (c_0..c_{k-1}) (2 bits each), b = landing bucket, e = 3k-1 - S
    (the path's integer weight is 2^e at scale 2^(3k-1))."""
    P = MACH[m]; K = 2 + 3 * k; mod = 1 << K
    def rec(z, s, code, hh, j):
        c = (3 - z) % 4
        if j == k - 1:
            y = z + c * (hh % mod); yield code | (c << (2 * j)), (y >> 2) & 7, 3 * k - 1 - s - POP[c]; return
        for q in (0, 1):
            t = c + 4 * q
            yield from rec(step_np(m, z + t * (hh % mod)), s + POP[t], code | (c << (2 * j)), hh * P % mod, j + 1)
    yield from rec(np.asarray(u, dtype=np.int64), np.zeros(len(u), dtype=np.int64), np.zeros(len(u), dtype=np.int64), h % mod, 0)
def landing(m, k, h, u=None):
    """integer landing matrix L (len(u) x 8), L[i, b] = 2^(3k-1) N_k(h)[b][u_i]."""
    K = 2 + 3 * k
    if u is None: u = np.arange(1 << K, dtype=np.int64)
    L = np.zeros((len(u), 8), dtype=np.int64); rows = np.arange(len(u))
    for _, b, e in landing_paths(m, k, h, u): np.add.at(L, (rows, b), np.left_shift(1, e))
    return L
def phase(m, depth, K): return pow(MACH[m], depth, 1 << K)
# ---------------------------------------------------------------- tree accumulators of tree413.c
class Tree:
    def __init__(self, m, path=None):
        buf = open(path or f'/tmp/k413/A_{m}.bin', 'rb').read(); N1 = MAXN + 1
        o = 16 * N1 * (1 << RB)
        r = np.frombuffer(buf, dtype=np.uint64, count=2 * N1 * (1 << RB), offset=0).reshape(N1, 1 << RB, 2)
        self.lo, self.hi = r[:, :, 0], r[:, :, 1]
        self.CNT = np.frombuffer(buf, dtype=np.uint64, count=N1 * W, offset=o).reshape(N1, W); o += 8 * N1 * W
        self.CNTL = np.frombuffer(buf, dtype=np.uint64, count=N1 * W, offset=o).reshape(N1, W); o += 8 * N1 * W
        assert o == len(buf)
    def res(self, n, bits):
        """tilted residue masses of depth n mod 2^bits, scale 2^84, exact Python ints."""
        v = [int(a) | (int(b) << 64) for a, b in zip(self.lo[n], self.hi[n])]
        out = [0] * (1 << bits); msk = (1 << bits) - 1
        for u, x in enumerate(v):
            if x: out[u & msk] += x
        return out
    def Z(self, n, rho, landing=False):
        C = self.CNTL if landing else self.CNT
        return sum(int(C[n][s]) * rho ** s for s in range(W) if C[n][s])
def autocorr_top(x, K):
    """R(d) = sum_u x(u) x(u + 2^(K-3) d), d = 0..7 (exact ints)."""
    s = 1 << (K - 3); N = 1 << K
    return [sum(x[u] * x[(u + s * d) % N] for u in range(N)) for d in range(8)]
SQ2_LO, SQ2_HI = Fr(14142135623730950, 10 ** 16), Fr(14142135623730951, 10 ** 16)
def qs2_hi(a, b): return a + b * (SQ2_HI if b > 0 else SQ2_LO)      # rigorous upper bound of a + b sqrt2
def qs2_lo(a, b): return a + b * (SQ2_LO if b > 0 else SQ2_HI)
def circ_eigs(g):
    """exact eigenvalues of the symmetric circulant with first row g (g_d = g_{8-d}); returns {j: (a, b)} meaning a + b sqrt2."""
    g0, g1, g2, g3, g4 = g[0], g[1], g[2], g[3], g[4]
    return {0: (sum(g), 0), 1: (g0 - g4, g1 - g3), 7: (g0 - g4, g1 - g3), 3: (g0 - g4, -(g1 - g3)), 5: (g0 - g4, -(g1 - g3)),
            2: (g0 + g4 - 2 * g2, 0), 6: (g0 + g4 - 2 * g2, 0), 4: (g0 - 2 * g1 + 2 * g2 - 2 * g3 + g4, 0)}
def fv(x, d=6):
    return f'{float(x):.{d}g}'
