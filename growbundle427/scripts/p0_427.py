#!/usr/bin/env python3
"""p0_427.py -- Build 427 P0: splitting the bundle weight |G'_t|^2 at the linearization height h = ceil((k+1)/2).
  J(alpha) = sum_t |G'_t|^2 e(alpha a_t / 3^(k+1)),  a_t = (A0 + 3t)^-1 mod 3^(k+1),  t < 3^(k-1),
  |G'_t|^2 = prod_{s=2..k} |1 + e(u_t / 3^s)|^2,  u_t = alpha a_t mod 3^k.          (406's setting)
  Split: LOW factors s = 2..h depend on u mod 3^h = alpha w^-1 (w = A mod 3^h) only -> kept as a weight W(t) >= 0;
         HIGH factors s = h+1..k are expanded: prod (2 + e(x) + e(-x)) = sum_c omega_c e(c u), l1(omega) = 4^(k-h),
         and e(c u) e(alpha a / 3^(k+1)) = e(alpha D_c a / 3^(k+1)), D_c = 3^(k+1) c + 1 = 1 mod 3 (a unit).
  IDENTITY (PROVED, checked):  J(alpha) = sum_c omega_c I^W_alpha(alpha D_c),  I^W_alpha(delta) = sum_t W(t) e(delta a_t/3^(k+1)).
  So rho_k = max|J|/6^(k-1) <= 4^(k-h) kappa_k sum_t W / 6^(k-1) = 2^(k-h) kappa_k,
     kappa_k = max over alpha, unit delta of |I^W_alpha(delta)| / sum_t W   (sum_t W = 3^(k-h) 6^(h-1), PROVED).
  This script: (1) checks the identity on small k; (2) computes kappa_k exactly (one FFT per alpha class mod 3^h), k = 3..12;
  (3) tabulates the resulting rigorous per-k bound 2^(k-h) kappa_k against 406's measured rho_k; (4) the Cauchy-Schwarz bound
  on kappa, to show where the proof breaks.
usage: p0_427.py OUT KMAX"""
import sys, json, math, itertools, time
import numpy as np
sys.dont_write_bytecode = True
o = open(sys.argv[1], 'w'); KMAX = int(sys.argv[2])
def w_(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
def e(x): return np.exp(2j * np.pi * x)
RHO406 = {3: 0.606, 4: 0.504, 5: 0.409, 6: 0.347, 7: 0.293, 8: 0.227, 9: 0.205, 10: 0.164, 11: 0.158, 12: 0.119}
def setup(k, A0):
    M = 3 ** (k + 1); T = 3 ** (k - 1)
    a = np.array([pow(A0 + 3 * t, -1, M) for t in range(T)], dtype=np.int64)
    return M, a
# (1) identity check
w_('== (1) the split identity J = sum_c omega_c I^W(alpha D_c), random alpha, A0 = 1, 2')
rng = np.random.default_rng(427); worst = 0.0; nchk = 0
for k in (3, 4, 5, 6):
    h = -(-(k + 1) // 2)
    for A0 in (1, 2):
        M, a = setup(k, A0)
        for _ in range(4):
            al = int(rng.integers(1, M)); al += (al % 3 == 0)
            u = (al * a) % 3 ** k
            Gfull = np.ones(len(a))
            for s in range(2, k + 1): Gfull *= np.abs(1 + e((u % 3 ** s) / 3 ** s)) ** 2
            J = (Gfull * e((al * a % M) / M)).sum()
            W = np.ones(len(a))
            for s in range(2, h + 1): W *= np.abs(1 + e((u % 3 ** s) / 3 ** s)) ** 2
            tot = 0
            for eps in itertools.product((-1, 0, 1), repeat=k - h):
                om = np.prod([2 if x == 0 else 1 for x in eps])
                Dc = 1 + sum(x * 3 ** (k + 1 - s) for x, s in zip(eps, range(h + 1, k + 1)))
                tot += om * (W * e(((al * Dc) % M * a % M) / M)).sum()
            worst = max(worst, abs(tot - J) / max(1, abs(J))); nchk += 1
            assert abs(W.sum() - 3 ** (k - h) * 6 ** (h - 1)) < 1e-6 * W.sum()
w_(f'   {nchk} checks, max relative error {worst:.2e}; sum_t W = 3^(k-h) 6^(h-1) exactly in every case')
w_()
w_('== (2)-(3) kappa_k = max over alpha (mod 3^h) and unit delta of |I^W_alpha(delta)| / sum W; rigorous bound rho_k <= 2^(k-h) kappa_k')
w_('   k  h   kappa_k     2^(k-h) kappa_k   406 measured rho_k   unweighted max|I|/3^(k-1)   secs')
res = {}
for k in range(3, KMAX + 1):
    h = -(-(k + 1) // 2); t0 = time.time(); kap = 0.0; unw = 0.0
    for A0 in (1, 2):
        M, a = setup(k, A0)
        units = np.array([d for d in range(M) if d % 3], dtype=np.int64)
        ind = np.zeros(M); np.add.at(ind, a, 1.0)
        F0 = np.fft.fft(ind); unw = max(unw, np.abs(F0[units]).max() / len(a))
        for al in range(1, 3 ** h):
            if al % 3 == 0: continue
            u = (al * a) % 3 ** h
            W = np.ones(len(a))
            for s in range(2, h + 1): W *= np.abs(1 + e((u % 3 ** s) / 3 ** s)) ** 2
            vec = np.zeros(M); np.add.at(vec, a, W)
            F = np.fft.fft(vec)          # F[d] = sum W e(-d a / M); |.| same as delta = -d
            kap = max(kap, np.abs(F[units]).max() / W.sum())
    res[k] = dict(h=h, kappa=kap, bound=2 ** (k - h) * kap, unweighted=unw)
    w_(f'  {k:2d} {h:2d}   {kap:.6f}    {2 ** (k - h) * kap:10.6f}         {RHO406.get(k, float("nan")):.3f}             {unw:.6f}             {time.time() - t0:.0f}')
w_()
w_('== (4) where a clean proof breaks: Cauchy-Schwarz on kappa (PROVED inequality)')
w_('   |I^W| <= sqrt(sum_w W^2) sqrt(sum_w |z-sum|^2), sum W^2 = 3^(k-h) 18^(h-1) per class (only the diagonal survives),')
w_('   sum |z-sum|^2 <= (3^h / P)(P^2 - 1)/4.  For k = 2h - 1 this gives 2^(k-h) kappa <= 1.5 * sqrt(2)^(h-1): GROWS.')
w_('   The l1 cost 4^(k-h) of expanding the high factors is 2^(k-h) relative to 6^(k-h); square-root cancellation in the')
w_('   weighted inverse sum must beat 2^-(k-h) ~ 0.707^k, and Cauchy-Schwarz only certifies 0.707^h.  The measured kappa does.')
for k in sorted(res):
    h = res[k]['h']; P = 3 ** (k + 1 - h)
    cs = math.sqrt(3 ** (k - h) * 18 ** (h - 1)) * math.sqrt(3 ** h / P * (P * P - 1) / 4) / (3 ** (k - h) * 6 ** (h - 1))
    w_(f'   k = {k:2d}: CS bound on 2^(k-h) kappa = {2 ** (k - h) * cs:.4f}   vs computed {res[k]["bound"]:.4f}')
json.dump(res, open(sys.argv[1].replace('.txt', '.json'), 'w'), indent=1)
o.close()
