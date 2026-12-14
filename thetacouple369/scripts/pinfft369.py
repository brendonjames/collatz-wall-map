"""Build 369 E2 (from 339's engine): adds the second moment of the cross part over all units alpha.
Build 339 E2: the pinned energy E_k(alpha) = sum_{A in P_k} |Q_alpha(A) G_alpha(A)|^2 for EVERY alpha at once, by FFT.
Q*G at v = alpha A^-1 is one sum over B = B0 + 3^(k-1) B1 in D_(2k-1):  sum_B e(alpha phi_A(B)/N),
  phi_A(B) = A^-1 B - 3^k 2^-1 A^-2 B0^2 (mod N = 3^(2k-1))   [the a-dependence of Build 326 collapses: c a v^2 = 3^k 2^-1 alpha A^-2].
So with h_A = histogram of phi_A over D_(2k-1),  E_k(alpha) = sum_A |FFT(h_A)(alpha)|^2.  rfft covers alpha and -alpha (same modulus).
Fiber diagonal D_fiber = pairs with B0 = B0' = 12^k/6 for every alpha (Build 326, PROVED); O_cross = E - D_fiber.
usage: pinfft339.py k [workers]"""
import sys, json, time, numpy as np
from multiprocessing import Pool
k = int(sys.argv[1]); W = int(sys.argv[2]) if len(sys.argv) > 2 else 1
N = 3**(2 * k - 1); inv2 = pow(2, -1, N)
def Dset(n):
    d = np.zeros(1, dtype=np.int64)
    for i in range(n): d = np.concatenate([d, d + 3**i])
    return d
B0 = Dset(k - 1); B1 = Dset(k)
B = (B0[None, :] + 3**(k - 1) * B1[:, None]).ravel(); B0r = np.tile(B0, len(B1))
B0sq = (B0r * B0r) % N
Ps = [A for A in range(1, 3**k) if A % 3]
def work(chunk):
    acc = np.zeros(N // 2 + 1)
    for A in chunk:
        ai = pow(A, -1, N); ai2 = ai * ai % N; c2 = (3**k * inv2 % N) * ai2 % N
        ph = ((ai * B) % N - (c2 * B0sq) % N) % N
        h = np.bincount(ph, minlength=N).astype(np.float64)
        F = np.fft.rfft(h); acc += F.real**2 + F.imag**2
    return acc
if __name__ == '__main__':
    t0 = time.time()
    chunks = [Ps[i::W * 4] for i in range(W * 4)]
    if W > 1:
        with Pool(W) as p: parts = p.map(work, chunks, chunksize=1)
        E = sum(parts)
    else: E = work(Ps)
    al = np.arange(N // 2 + 1); unit = al % 3 != 0
    Eu = E[unit]; idx = np.argmax(Eu); amax = int(al[unit][idx]); Emax = float(Eu[idx])
    D = 12**k / 6
    res = dict(k=k, s=3 * k - 1, N=N, nP=len(Ps), E_max=Emax, argmax_alpha=amax, E_max_over_12k=Emax / 12**k,
               E_min_over_12k=float(Eu.min()) / 12**k, E_mean_over_12k=float(Eu.mean()) / 12**k,
               D_fiber_over_12k=1 / 6, O_over_D_max=(Emax - D) / D, O_over_D_min=(float(Eu.min()) - D) / D,
               frac_alpha_O_negative=float((Eu < D).mean()), seconds=round(time.time() - t0, 1),
               M_bound_r2=float(np.sqrt(2**(k - 1) * Emax) / 2**(3 * k - 2)))
    O = Eu - D
    # rfft half-spectrum: alpha and -alpha share |.|, so each listed unit stands for a pair except alpha = 0 (not a unit) and alpha = N/2 (N odd: none)
    res.update(mean_O_over_D=float(O.mean() / D), M2_O_over_D2=float((O * O).mean() / D**2), rms_O_over_D=float(np.sqrt((O * O).mean()) / D),
               M4_O_over_D4=float((O**4).mean() / D**4), kurtosis=float((O**4).mean() / (O * O).mean()**2),
               frac_O_gt_D=float((O > D).mean()), frac_O_gt_2rms=float((np.abs(O) > 2 * np.sqrt((O * O).mean())).mean()))
    print(json.dumps(res), flush=True)
