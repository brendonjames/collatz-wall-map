"""Build 406 shared engine (factored form of 372's V, exact integer phases, float exponentials).
Setting (372 at m = 1): A_t = A0 + 3t, 0 <= t < T = 3^(k-1), N = 3^(2k-1), a = A_t^-1 mod N, h = 2^-1.
V_t(B0) = e(alpha a B0 / N - alpha h a^2 B0^2 / 3^(k-1)) * G'_t,   G'_t = prod_{i<k-1} (1 + e(3^i u / 3^k)),  u = alpha a mod 3^k,
B0 in D_(k-1) = {0,1}-digit numbers with k-1 trits, index bit i <-> trit i (same order as 372's Dset).
Groups: 'low' r  -> label = bottom r trits of B0 (members differ in the TOP j = k-1-r trits);
        'top' r  -> label = top r trits of B0    (members differ in the BOTTOM j trits)."""
import numpy as np
def Dset(n):
    x = np.zeros(1 << n, dtype=np.int64)
    for i in range(n): x[np.arange(1 << n) >> i & 1 == 1] += 3**i
    return x
def inverses(k, A0, mod):
    return [pow(A0 + 3 * t, -1, mod) for t in range(3**(k - 1))]
def Vmat(k, al, A0, ai=None):
    N = 3**(2 * k - 1); M = 3**(k - 1); h = pow(2, -1, M); T = 3**(k - 1)
    if ai is None: ai = inverses(k, A0, N)
    B0 = Dset(k - 1); b0sq = (B0 * B0) % M
    u = np.array([al * a % N for a in ai], dtype=np.int64)              # alpha a mod N  (< 3^21 fits)
    w = np.array([al * h * a * a % M for a in ai], dtype=np.int64)      # alpha h a^2 mod 3^(k-1)
    lin = (u[:, None] * B0[None, :]) % N
    quad = (w[:, None] * b0sq[None, :]) % M
    ph = np.exp(2j * np.pi * (lin / N - quad / M))
    uk = u % 3**k; G = np.ones(T, dtype=complex)
    for i in range(k - 1): G *= 1 + np.exp(2j * np.pi * ((uk * 3**i) % 3**k) / 3**k)
    return ph * G[:, None], G
def groups(k, r, kind):
    idx = np.arange(2**(k - 1))
    return (idx & ((1 << r) - 1)) if kind == 'low' else (idx >> (k - 1 - r))
def grouped(V, k, r, kind):
    g = groups(k, r, kind); P = np.zeros((V.shape[1], 1 << r)); P[np.arange(V.shape[1]), g] = 1
    return V @ P
def diag_tr(W):
    e = (np.abs(W)**2).sum(axis=1); D = float((e**2).sum())
    M = W.conj().T @ W; tr = float((np.abs(M)**2).sum())
    return D, tr
