#!/usr/bin/env python3
"""Build 530 E2: split mean_alpha |J(alpha)|^(2p) (p = 1..4) into the PAIR-LOCKED part and the rest.
Setting = 489's E1 (read-only recipe, rebuilt here): M = 3^(k+1), units cyclic with generator 2, N = |U| = 2*3^k,
S_A0 = {(A0 + 3t)^-1 mod M : t < 3^(k-1)},  F(x) = prod_(s=2..k) |1 + e(x/3^s)|^2 e(x/M),  J(alpha) = sum_(y in S) F(alpha y).
Expanding |J|^(2p) = sum over (y_1..y_p, y'_1..y'_p) of prod F(alpha y_i) conj F(alpha y'_i):
  PAIR-LOCKED = the terms where (y'_i) is a rearrangement of (y_i): each equals prod H(alpha y_i), H = |F|^2 >= 0, and
  D_p(alpha) = sum over multisets mu of size p of (p! / prod m!)^2 prod_(y in mu) H(alpha y)^(m_y)
             = (p!)^2 [z^p] exp( sum_m c_m P_m(alpha) z^m ),  P_m(alpha) = sum_(y in S) H(alpha y)^m,  log sum_m w^m/(m!)^2 = sum c_m w^m.
  Every P_m is one multiplicative correlation (one FFT), so D_p is exact for every alpha.
  REST = mean |J|^(2p) - mean D_p  (all terms whose two p-tuples are different multisets; it carries every phase).
Outputs per k: L_(2p) = (mean|J|^(2p))^(1/2p) / 6^(k-1), the pair-locked share, Dp^(1/2p)/6^(k-1), and per-k rates.
usage: e2_530.py KMIN KMAX OUT.txt OUT.json"""
import sys, json, time
from fractions import Fraction as Fr
import numpy as np
sys.dont_write_bytecode = True
KMIN, KMAX = int(sys.argv[1]), int(sys.argv[2]); out = []; say = lambda s: (print(s, flush=True), out.append(s))
# c_m: log of f(w) = sum w^m/(m!)^2, exact rationals up to m = 4
fact = [1, 1, 2, 6, 24]; f = [Fr(1, fact[m] ** 2) for m in range(5)]
c = [Fr(0)] * 5
for n in range(1, 5):   # n c_n = n f_n - sum_{i=1}^{n-1} i c_i f_{n-i}   (f_0 = 1)
    c[n] = (n * f[n] - sum(i * c[i] * f[n - i] for i in range(1, n))) / n
say('log sum w^m/(m!)^2 coefficients c_1..c_4 = ' + ', '.join(str(x) for x in c[1:]))
def zcoef(Pm, p):
    """(p!)^2 [z^p] exp(sum_m c_m P_m z^m) for arrays P_m (m = 1..p): exact polynomial exp by the recursion n e_n = sum m a_m e_(n-m)"""
    a = [None] + [float(c[m]) * Pm[m] for m in range(1, p + 1)]
    e = [np.ones_like(Pm[1])]
    for n in range(1, p + 1):
        e.append(sum(m * a[m] * e[n - m] for m in range(1, n + 1)) / n)
    return fact[p] ** 2 * e[p]
res = {}
say(' k  A0   L2       L4       L6       L8      | pair-locked share of mean|J|^2p: p=1  p=2    p=3    p=4   | D4^(1/8)/6^(k-1)   rest4^(1/8)/6^(k-1)   s')
for k in range(KMIN, KMAX + 1):
    t0 = time.time(); M = 3 ** (k + 1); N = 2 * 3 ** k; mass = 6.0 ** (k - 1)
    pw = np.empty(N, dtype=np.int64); pw[0] = 1; blk = 1
    while blk < N:
        m = min(blk, N - blk); pw[blk:blk + m] = (pw[:m] * pow(2, blk, M)) % M; blk += m
    lg = np.full(M, -1, dtype=np.int64); lg[pw] = np.arange(N)
    H = np.ones(N)
    for s in range(2, k + 1): H *= 4 * np.cos(np.pi * (pw % 3 ** s) / 3 ** s) ** 2
    Fv = H * np.exp(2j * np.pi * pw.astype(np.float64) / M)
    HH = H / mass  # normalised so that sums stay O(1)
    FF = np.fft.fft(Fv / mass); HP = {m: np.fft.fft(HH ** (2 * m)) for m in range(1, 5)}   # |F/mass|^2 = HH^2
    row = {}
    for A0 in (1, 2):
        t = np.arange(3 ** (k - 1), dtype=np.int64); vals = A0 + 3 * t
        inv = pw[(-lg[vals % M]) % N]
        s_ind = np.zeros(N); np.add.at(s_ind, lg[inv], 1.0); SS = np.conj(np.fft.fft(s_ind))
        J = np.fft.ifft(SS * FF); aJ2 = np.abs(J) ** 2
        Pm = [None] + [np.real(np.fft.ifft(SS * HP[m])) for m in range(1, 5)]
        tot = {p: float((aJ2 ** p).mean()) for p in range(1, 5)}
        Dp = {p: float(zcoef(Pm, p).mean()) for p in range(1, 5)}
        row[A0] = dict(L={p: tot[p] ** (1 / (2 * p)) for p in tot}, share={p: Dp[p] / tot[p] for p in tot},
                       D={p: Dp[p] ** (1 / (2 * p)) for p in tot}, rest={p: tot[p] - Dp[p] for p in tot})
        a8 = np.sort(aJ2 ** 4)[::-1]; cs = np.cumsum(a8) / a8.sum()
        row[A0]['top'] = {'0.1%': float(cs[max(1, N // 1000) - 1]), '1%': float(cs[max(1, N // 100) - 1]), 'top16': float(cs[15])}
        row[A0]['maxJ'] = float(aJ2.max() ** 0.5); row[A0]['rms'] = float(aJ2.mean() ** 0.5)
        r = row[A0]; r4 = r['rest'][4]
        say(f'{k:2d}  {A0}   ' + '  '.join(f'{r["L"][p]:.6f}' for p in range(1, 5)) + '  |  ' + '  '.join(f'{r["share"][p]:.4f}' for p in range(1, 5))
            + f'  |  {r["D"][4]:.6f}           {"+" if r4 >= 0 else "-"}{abs(r4) ** 0.125:.6f}        {time.time() - t0:.1f}')
        say(f'          spikes: share of mean|J|^8 from the top 16 alphas {r["top"]["top16"]:.4f}, top 0.1% {r["top"]["0.1%"]:.4f}, top 1% {r["top"]["1%"]:.4f};  max/RMS = {r["maxJ"] / r["rms"]:.2f}')
    res[k] = row
say('')
say('per-k rates (geometric, k -> k+1, A0 = 1 / A0 = 2), last five steps:')
ks = sorted(res)
for p in range(1, 5):
    for A0 in (1, 2):
        Lr = [res[ks[i + 1]][A0]['L'][p] / res[ks[i]][A0]['L'][p] for i in range(len(ks) - 1)][-5:]
        Dr = [res[ks[i + 1]][A0]['D'][p] / res[ks[i]][A0]['D'][p] for i in range(len(ks) - 1)][-5:]
        say(f'  p = {p}, A0 = {A0}:  L_2p rate ' + ' '.join(f'{x:.4f}' for x in Lr) + f'   pair-locked rate ' + ' '.join(f'{x:.4f}' for x in Dr)
            + f'   threshold 3^(-1/2p) = {3 ** (-1 / (2 * p)):.4f}')
json.dump({str(k): {str(a): v for a, v in r.items()} for k, r in res.items()}, open(sys.argv[4], 'w'), indent=1)
open(sys.argv[3], 'w').write('\n'.join(out) + '\n')
