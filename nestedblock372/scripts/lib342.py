"""Build 342 engine: polynomial fibers of the pinned pool.
Pool: A in P_k = {1 <= A < p^k, p does not divide A};  B = B0 + p^(k-1) B1, B0 in D_(k-1), B1 in D_k (digits {0,1});
N = p^(2k-1);  phi_A(B) = A^-1 B - p^k 2^-1 A^-2 B0^2 (mod N);  E_k(alpha) = sum_A |sum_B e(alpha phi_A(B)/N)|^2.
Fiber split: A = A0 + p^m t, 1 <= A0 < p^m, p does not divide A0, 0 <= t < p^(k-m).
B1 = B1low + p^(k-m) B1high, B1low in D_(k-m), B1high in D_m.  The B1high digits sit at positions r >= k-m of B1,
their phase alpha A^-1 p^(k-1+r) / N = alpha A^-1 / p^(k-r) only reads alpha A^-1 mod p^m = alpha A0^-1 mod p^m = u0:
frozen factor F(A0) = prod_{s=1..m} (1 + e(u0 / p^s))  (= G_m(u0) in base 3).
Remaining: b = B0 + p^(k-1) B1low (2^(k-1) * 2^(k-m) of them).  Per fiber the t x b matrix W[t,b] = e(alpha phi_{A0+p^m t}(b)/N).
Exact:  sum_{A in fiber} |QG|^2 = |F|^2 * sum_{b,b'} S(b,b'),  S = W^H W.
B2 bound: |F|^2 * sum_{b,b'} |S(b,b')|  >= exact.   Bound_k,m(alpha) = sum_A0 of that."""
import numpy as np
def Dset(n, p=3):
    d = np.zeros(1, dtype=np.int64)
    for i in range(n): d = np.concatenate([d, d + p**i])
    return d
def setup(k, m, p=3):
    N = p**(2 * k - 1)
    inv2 = pow(2, -1, N)          # raises ValueError when 2 is not a unit (base 4 control)
    B0 = Dset(k - 1, p); Bl = Dset(k - m, p)
    b = (B0[None, :] + p**(k - 1) * Bl[:, None]).ravel(); b0 = np.tile(B0, len(Bl))
    return N, inv2, b, b0
def frozen(k, m, alpha, A0, p=3):
    u0 = alpha * pow(A0, -1, p**m) % p**m
    return np.prod([1 + np.exp(2j * np.pi * u0 / p**s) for s in range(1, m + 1)])
def fiber(k, m, alpha, A0, p=3, pre=None):
    N, inv2, b, b0 = pre or setup(k, m, p)
    c = p**k * inv2 % N
    T = p**(k - m)
    ph = np.empty((T, len(b)), dtype=np.int64)
    b0sq = (b0 * b0) % N
    for t in range(T):
        A = A0 + p**m * t
        ai = pow(A, -1, N); c2 = c * ai % N * ai % N
        ph[t] = (alpha * (((ai * b) % N - (c2 * b0sq) % N) % N)) % N
    W = np.exp(2j * np.pi * ph / N)
    S = W.conj().T @ W
    F2 = abs(frozen(k, m, alpha, A0, p))**2
    return F2, float(S.sum().real), float(np.abs(S).sum())
def bound(k, m, alpha, p=3):
    pre = setup(k, m, p); ex = 0.0; bd = 0.0; per = []
    for A0 in range(1, p**m):
        if A0 % p == 0: continue
        F2, s, a = fiber(k, m, alpha, A0, p, pre)
        ex += F2 * s; bd += F2 * a; per.append((A0, F2, s, a))
    return ex, bd, per
def E_direct(k, alpha, p=3):
    N = p**(2 * k - 1); inv2 = pow(2, -1, N); c = p**k * inv2 % N
    B0 = Dset(k - 1, p); B1 = Dset(k, p)
    B = (B0[None, :] + p**(k - 1) * B1[:, None]).ravel(); b0 = np.tile(B0, len(B1)); b0sq = b0 * b0 % N
    tot = 0.0
    for A in range(1, p**k):
        if A % p == 0: continue
        ai = pow(A, -1, N); c2 = c * ai % N * ai % N
        ph = (alpha * (((ai * B) % N - (c2 * b0sq) % N) % N)) % N
        tot += abs(np.exp(2j * np.pi * ph / N).sum())**2
    return tot
