# Build 469 P0/E1b: the slot-by-slot load bound and the tail test for lim beta_p = 2.
# Exact bookkeeping: U(t+1) = 2 U(t) - M_t, so U(t)/2^t = 1 - sum_{s<t} M_s / 2^(s+1).
# If sum_{s >= t0} M_s / 2^(s+1) < U(t0)/2^t0 then U(t)/2^t stays above a positive floor, and since M_t <= B(t) = o(2^t),
# beta(t) = U(t+1)/U(t) = 2 - M_t/U(t) -> 2.
# Per slot, M_t(k) <= min(nE, nO) <= min(m_k, m_(k-1)), m_k = min(C(t,k), N_k), N_k = admissible values below p^k.  (PROVED)
# Birthday load bound (CONDITIONAL on pair correlation A): M_t(k) <= A m_k m_(k-1) / N_k.
# usage: load469.py T_MEAS OUT
import sys, math
sys.dont_write_bytecode = True
import numpy as np
TM = int(sys.argv[1]); OUT = sys.argv[2]
out = []
def say(s): out.append(s); print(s, flush=True)
def order(a, m):
    o, x = 1, a % m
    while x != 1: x = x * a % m; o += 1
    return o
# exact U(t) from Build 443's engine (read-only)
def load_U(path):
    U = {0: 1}
    for line in open(path):
        w = line.split()
        if w and w[0] == 't': U[int(w[1])] = int(w[3])
    return U
UX = {5: load_U('beta5merge443/raw/E1_U5_t32.txt'), 7: load_U('beta5merge443/raw/E1_U7.txt')}
def Nk(p, k): return 1 if k == 0 else order(2, p) * p ** (k - 1)
def B(p, t, A, mode):
    s = 0
    for k in range(1, t + 2):
        mk = min(math.comb(t, k), Nk(p, k)) if k <= t else 0
        mk1 = min(math.comb(t, k - 1), Nk(p, k - 1))
        if mode == 'trivial': s += min(mk, mk1)
        else: s += min(mk, mk1, A * mk * mk1 / Nk(p, k))
    return s
SMAX = 6000
from math import lgamma, log
L2 = 1 / log(2)
def Bnorm(p, s, A, mode):
    """B(s)/2^(s+1) in floating point via log-gamma (used only for the far tail, s > 32; relative error ~1e-12)."""
    k = np.arange(1, s + 2, dtype=np.float64)
    def lc(n, kk):
        out = np.full(kk.shape, -np.inf)
        ok = (kk >= 0) & (kk <= n)
        out[ok] = np.array([(lgamma(n + 1) - lgamma(x + 1) - lgamma(n - x + 1)) * L2 for x in kk[ok]])
        return out
    lN = np.log2(order(2, p)) + (k - 1) * np.log2(p)
    lN1 = np.where(k - 1 == 0, 0.0, np.log2(order(2, p)) + (k - 2) * np.log2(p))
    lm = np.minimum(lc(s, k), lN); lm1 = np.minimum(lc(s, k - 1), lN1)
    if mode == 'trivial': lt = np.minimum(lm, lm1)
    else: lt = np.minimum(np.minimum(lm, lm1), np.log2(A) + lm + lm1 - lN)
    return float(np.sum(np.exp2(lt - (s + 1))))
CACHE = {}
def tail(p, t0, A, mode):
    tot = 0.0; prev = None; r = None
    for s in range(t0, SMAX):
        key = (p, s, A, mode)
        if key not in CACHE: CACHE[key] = Bnorm(p, s, A, mode)
        term = CACHE[key]
        if prev and prev > 0: r = term / prev
        prev = term; tot += term
        if term < 1e-10 * tot and s > t0 + 50: break
    if r is not None and r < 1: tot += prev * r / (1 - r)
    return tot
for p in (5, 7):
    U = UX[p]; T0 = max(U)
    say(f'p = {p}: exact U(t) known to t = {T0}; U({T0})/2^{T0} = {U[T0] / 2 ** T0:.6f}')
    # actual collisions vs bounds at the known levels
    say('   t | actual M_t | trivial min-load bound | birthday load bound (A = 1) | M_t / birthday')
    for t in range(16, T0):
        M = 2 * U[t] - U[t + 1]
        bt = B(p, t, 1, 'trivial'); bb = B(p, t, 1.0, 'birthday')
        say(f'      {t} | {M} | {bt} | {bb:.0f} | {M / bb:.4f}')
    # growth exponent of the birthday bound: crossing x* where H(x) = x log2 p
    H = lambda x: -x * math.log2(x) - (1 - x) * math.log2(1 - x)
    lo, hi = 0.01, 0.99
    for _ in range(200):
        mid = (lo + hi) / 2
        if H(mid) > mid * math.log2(p): lo = mid
        else: hi = mid
    xs = lo; e = H(xs)
    say(f'   crossing x* = {xs:.5f}, exponent H(x*) = {e:.5f}: birthday bound B(t) ~ poly * 2^({e:.5f} t), so mu_p(t) = B/2^t ~ {2 ** (e - 1):.5f}^t  (CONDITIONAL on A bounded)')
    for t0 in (T0,):
        need = U[t0] / 2 ** t0
        for mode, A in (('trivial', None), ('birthday', 1.0), ('birthday', 0.5), ('birthday', 0.1)):
            tl = tail(p, t0, A if A else 1, mode)
            say(f'   tail test from t0 = {t0}: sum_(s>=t0) B(s)/2^(s+1) with {mode}{"" if A is None else f" A={A}"} = {tl:.4g}  vs  U(t0)/2^t0 = {need:.4f}  -> {"CLOSES" if tl < need else "does not close"}')
        # the largest uniform A that closes the bound from t0
        lo, hi = 0.0, 1.0
        for _ in range(22):
            mid = (lo + hi) / 2
            if tail(p, t0, mid, 'birthday') < need: lo = mid
            else: hi = mid
        say(f'   largest uniform correlation constant that closes from t0 = {t0}: A* = {lo:.4g}')
    # where would A = 1 close, if U(t)/2^t kept its measured drift? (HEURISTIC extrapolation of U)
    fr = [(t, U[t] / 2 ** t) for t in range(T0 - 4, T0 + 1)]
    say('   measured U(t)/2^t at the end: ' + ', '.join(f'{t}:{f:.5f}' for t, f in fr))
open(OUT, 'w').write('\n'.join(out) + '\n')
