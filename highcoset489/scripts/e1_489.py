#!/usr/bin/env python3
"""e1_489.py -- the whole high half at once: J(alpha) as a multiplicative correlation on the unit group.
Setting (406/427/459): M = 3^(k+1), S_A0 = {(A0 + 3t)^-1 mod M : t < 3^(k-1)}, A0 in {1, 2},
  F(x) = prod_(s=2..k) |1 + e(x/3^s)|^2 * e(x/M)   (depends on x mod M only),   J(alpha) = sum_(y in S) F(alpha y),
  rho_k = max over units alpha and A0 of |J| / 6^(k-1).
Units mod 3^(k+1) form a cyclic group (2 generates it).  In log coordinates J = (1_S correlated with F), so ONE FFT of size
2*3^k gives J for every alpha exactly.  From the same transform:
  (a) exact rho_k (k = 3..14), plus the RMS and the 4th-moment average of |J|/6^(k-1) over all units (PROVED identities, exact FFT);
  (b) SPECTRAL bound (PROVED inequality):  |J(alpha)| <= (1/|U|) sum_chi |S^(chi)| |F^(chi)|  for every alpha;
  (c) ADDITIVE-SHIFT bound (the 'all 4^(k-1) high+low shifts grouped by their |I| profile'):  F = sum_xi w_xi e(xi x / M),
      xi = 1 + sum_s eps_s 3^(k+1-s), w = 2^(#zeros);  |J(alpha)| <= sum_xi w_xi |I(alpha xi)|,  I = plain inverse sum
      (again one multiplicative correlation).  This is 459's conv bound extended from the low half to every factor.
usage: e1_489.py KMAX OUT"""
import sys, json, time, itertools
sys.dont_write_bytecode = True
import numpy as np
KMAX = int(sys.argv[1]); o = open(sys.argv[2], 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
RHO406 = {3: 0.606, 4: 0.504, 5: 0.409, 6: 0.347, 7: 0.293, 8: 0.227, 9: 0.205, 10: 0.164, 11: 0.158, 12: 0.119}
res = {}
w(' k   rho_k exact   (406)    argmax alpha   RMS |J|/6^(k-1)   L4 avg   spectral bound   additive-shift bound   2^(k-1) U_k   wall')
for k in range(3, KMAX + 1):
    t0 = time.time(); M = 3 ** (k + 1); N = 2 * 3 ** k; mass = 6.0 ** (k - 1)
    # log table: g^i mod M, i < N
    pw = np.empty(N, dtype=np.int64); x = 1
    # vectorized powers by doubling blocks
    pw[0] = 1
    blk = 1
    while blk < N:   # pw[blk:2blk] = pw[:blk] * 2^blk
        m = min(blk, N - blk); pw[blk:blk + m] = (pw[:m] * pow(2, blk, M)) % M; blk += m
    lg = np.full(M, -1, dtype=np.int64); lg[pw] = np.arange(N)
    xs = pw.astype(np.float64)
    Fv = np.exp(2j * np.pi * xs / M)
    for s in range(2, k + 1): Fv *= 4 * np.cos(np.pi * (pw % 3 ** s) / 3 ** s) ** 2
    FF = np.fft.fft(Fv)
    # additive-shift weights on units: xi = 1 + sum eps_s 3^(k+1-s), weight 2^(#zeros)  (xi always a unit, = 1 mod 3)
    wxi = np.zeros(N)
    base = np.array([0]); wt = np.array([1.0])
    for s in range(2, k + 1):
        st = 3 ** (k + 1 - s)
        base = np.concatenate([base - st, base, base + st]); wt = np.concatenate([wt, 2 * wt, wt])
    np.add.at(wxi, lg[(1 + base) % M], wt)
    WX = np.fft.fft(wxi)
    best = 0; arg = None; rms = 0; l4 = 0; l6 = 0; l8 = 0; spec = 0; addb = 0; U = 0
    for A0 in (1, 2):
        t = np.arange(3 ** (k - 1), dtype=np.int64); vals = A0 + 3 * t
        inv = np.array([pow(int(v), -1, M) for v in vals], dtype=np.int64) if k <= 9 else None
        if inv is None:   # vectorized inverse via log table: inv = g^(-log v)
            inv = pw[(-lg[vals % M]) % N]
        s_ind = np.zeros(N); np.add.at(s_ind, lg[inv], 1.0)
        SS = np.fft.fft(s_ind)
        J = np.fft.ifft(np.conj(SS) * FF)                       # J[i] = sum_j s[j] F[i+j]  -> alpha = g^i
        aJ = np.abs(J) / mass
        if aJ.max() > best: best = float(aJ.max()); arg = (int(pw[int(np.argmax(aJ))]), A0)
        rms = max(rms, float(np.sqrt((aJ ** 2).mean()))); l4 = max(l4, float(((aJ ** 4).mean()) ** 0.25)); l6 = max(l6, float(((aJ ** 6).mean()) ** (1 / 6))); l8 = max(l8, float(((aJ ** 8).mean()) ** 0.125))
        spec = max(spec, float((np.abs(SS) * np.abs(FF)).sum() / N / mass))
        # plain inverse sum on units: I(delta) = sum_y e(delta y / M) -> additive FFT of the indicator on Z/M
        ind = np.zeros(M); np.add.at(ind, inv, 1.0); Iall = np.abs(np.fft.fft(ind))
        Iu = Iall[pw]; U = max(U, float(Iu.max() / 3 ** (k - 1)))
        B = np.real(np.fft.ifft(np.conj(WX) * np.fft.fft(Iu)))   # B[i] = sum_j w[j] |I|[i+j]  (alpha xi = g^(i+j))
        addb = max(addb, float(B.max() / mass))
    w(f'      moments: L6 {l6:.6f}  L8 {l8:.6f};  moment bounds (|U| mean|J|^2p)^(1/2p): p=2 {N ** 0.25 * l4:.4f}  p=3 {N ** (1 / 6) * l6:.4f}  p=4 {N ** 0.125 * l8:.4f}')
    res[k] = dict(rho=best, arg=arg, rms=rms, l4=l4, l6=l6, l8=l8, N=N, spec=spec, add=addb, U=U, closed=2 ** (k - 1) * U)
    w(f'{k:2d}   {best:.6f}    {RHO406.get(k, float("nan")):.3f}   {arg[0]:>9d} (A0={arg[1]})   {rms:.6f}          {l4:.6f}   {spec:12.4f}   {addb:12.4f}          {2 ** (k - 1) * U:10.4f}   {time.time() - t0:.1f} s')
json.dump(res, open(sys.argv[2].replace('.txt', '.json'), 'w'), indent=1)
