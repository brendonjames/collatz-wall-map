"""Build 339 shared helpers."""
import numpy as np, itertools, math
def Dset(n):
    return np.array([sum(e * 3**i for i, e in enumerate(b)) for b in itertools.product((0, 1), repeat=n)], dtype=np.int64)
def Cset(m):   # 1 + sum_{i=1}^{m-1} e_i 3^i
    return 1 + 3 * Dset(m - 1) if m > 1 else np.array([1], dtype=np.int64)
def Gabs(x, n):  # |G_n(x)| = prod_{t=1..n} |2cos(pi x/3^t)|, x real array
    x = np.asarray(x, dtype=np.float64); p = np.ones_like(x)
    for t in range(1, n + 1): p *= np.abs(2 * np.cos(np.pi * np.mod(x, 2 * 3**t) / 3**t))
    return p
def powtable(g, M, order):
    out = np.empty(order, dtype=np.int64); v = 1
    for i in range(order): out[i] = v; v = v * g % M
    return out
def Vexact(m):
    """V_m = max over units beta mod 3^m of sum_{A in C_m} |G_m(beta A^-1)|, by FFT in discrete-log coordinates (generator 2).
    Returns (V, argbeta, full array over beta)."""
    M = 3**m; phi = 2 * 3**(m - 1)
    if m == 1:
        C = Cset(1); vals = [float(Gabs(np.array([b * pow(1, -1, 3) % 3]), 1)[0]) for b in (1, 2)]; return max(vals), 1 + vals.index(max(vals)), np.array(vals)
    pw = powtable(2, M, phi); dlog = np.empty(M, dtype=np.int64); dlog[pw] = np.arange(phi)
    g = Gabs(pw, m)                       # g[k] = |G(2^k)|
    ind = np.zeros(phi); ind[dlog[Cset(m)]] = 1
    # V[b] = sum_a g[b - a] ind[a]
    V = np.fft.irfft(np.fft.rfft(g) * np.fft.rfft(ind), phi)
    b = int(np.argmax(V)); beta = int(pw[b])
    direct = float(Gabs(beta * np.array([pow(int(A), -1, M) for A in Cset(m)]) % M, m).sum())
    return direct, beta, V
def exactM(s):
    """max over primitive h of |F_s(h)|/2^(s-1), F_s(h) = sum_{x in C_s} chi_h(x), via dlog base 4 on U = 1 mod 3."""
    M = 3**s; order = 3**(s - 1)
    pw = powtable(4, M, order); dl = np.full(M, -1, dtype=np.int64); dl[pw] = np.arange(order)
    ind = np.zeros(order); ind[dl[Cset(s)]] = 1
    F = np.fft.fft(ind)        # F[h] = sum_x e(-h dlog x / 3^(s-1)); |.| same as chi_h
    h = np.arange(order); prim = (h % 3) != 0
    return float(np.abs(F[prim]).max() / 2**(s - 1))
