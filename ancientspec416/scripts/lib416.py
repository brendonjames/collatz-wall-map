"""Build 416 shared helpers: the j-step sibling kernel at a general tilt, the ancestor-law reader, transforms.
Kernel definition exactly as key3lca414 P0.2: an ancestor with image u at depth d (phase h = P^d) has coin c = (3 - u) mod 4;
its two sibling subtrees start with t = c and t = c + 4 and are pushed j - 1 more levels.  Every cross pair (one leaf from
each side) carries weight rho^S0 rho^S1, S counting the popcounts from the ancestor's own move down.  Tot_j(u) = (sum side 0)
(sum side 1); Coll_j(u) = sum over r of side0[r] side1[r], r = leaf image mod 32.  D_j = 32 Coll_j - Tot_j.
At rho = 1/2 the leaf weights are the integers 2^(3j - S) (exact, int64); at other tilts float64."""
import sys; sys.dont_write_bytecode = True
import numpy as np
from fractions import Fraction as Fr
MACH = {'B32': 9, 'B32P': 9, 'B52': 25}
MS = ['B32', 'B52', 'B32P']
PF = '/mnt/project-files'; ROOT = f'{PF}/ancientspec416'; RAW = f'{ROOT}/raw'; TMP = '/tmp/k416'
POP = np.array([bin(i).count('1') for i in range(8)], dtype=np.int64)
KA, DA = 21, 23
def step_np(m, y):
    if m == 'B32':  return np.where(y % 8 == 3, (9 * y + 5) // 8, (9 * y + 9) // 8)
    if m == 'B32P': return np.where(y % 8 == 3, (9 * y + 5) // 8, (9 * y - 7) // 8)
    return np.where(y % 8 == 3, (25 * y + 5) // 8, (25 * y + 1) // 8)
def kernel(m, j, h, rho=Fr(1, 2), u=None):
    """returns Tot, Coll over u (default all of Z/2^(3j)).  exact int64 at rho = 1/2, else float64."""
    P = MACH[m]; K = 5 + 3 * j; mod = 1 << K
    if u is None: u = np.arange(1 << (3 * j), dtype=np.int64)
    exact = rho == Fr(1, 2)
    wtab = (np.array([1 << (3 * j - s) if s <= 3 * j else 0 for s in range(3 * j + 1)], dtype=np.int64) if exact
            else np.array([float(rho) ** s for s in range(3 * j + 1)]))
    c = (3 - u) % 4; Ws = []
    for q in (0, 1):
        t = c + 4 * q; z = step_np(m, (u + t * (h % mod)) % mod); S = POP[t]; hh = h * P % mod
        layer = [(z, np.broadcast_to(S, u.shape))]
        for i in range(1, j):
            nl = []
            for z_, S_ in layer:
                cc = (3 - z_) % 4
                for qq in (0, 1):
                    tt = cc + 4 * qq; nl.append((step_np(m, (z_ + tt * hh) % mod), S_ + POP[tt]))
            layer = nl; hh = hh * P % mod
        B = np.zeros((len(u), 32), dtype=wtab.dtype); rows = np.arange(len(u))
        for z_, S_ in layer: np.add.at(B, (rows, z_ % 32), wtab[S_])
        Ws.append(B)
    return Ws[0].sum(1) * Ws[1].sum(1), (Ws[0] * Ws[1]).sum(1)
def kernel_chunked(m, j, h, rho=Fr(1, 2), chunk=1 << 16):
    N = 1 << (3 * j); T, C = [], []
    for s in range(0, N, chunk):
        t, c = kernel(m, j, h, rho, np.arange(s, min(N, s + chunk), dtype=np.int64)); T.append(t); C.append(c)
    return np.concatenate(T), np.concatenate(C)
_A = {}
def anc(m, which):
    """ancestor law at the squared tilt: which = 0 -> (1/4)^S, 1 -> (16/49)^S; array [24][2^21] doubles (memmap)."""
    if (m, which) not in _A:
        a = np.memmap(f'{TMP}/anc_{m}.bin', dtype=np.float64, mode='r', shape=(2, DA + 1, 1 << KA)); _A[(m, 0)] = a[0]; _A[(m, 1)] = a[1]
    return _A[(m, which)]
def anc_fold(m, which, d, bits):
    v = np.asarray(anc(m, which)[d]); return v.reshape(-1, 1 << bits).sum(0)
def wht(v):
    """unnormalized fast binary-character transform (+-1 characters), float."""
    a = np.array(v, dtype=np.float64).copy(); n = len(a); hlen = 1
    while hlen < n:
        a = a.reshape(-1, 2, hlen); x, y = a[:, 0, :].copy(), a[:, 1, :].copy(); a[:, 0, :] = x + y; a[:, 1, :] = x - y; a = a.reshape(n); hlen *= 2
    return a
