#!/usr/bin/env python3
"""e2_393.py -- E2: which surviving pieces of a unit cell contain a point with D_t = 0 (a 9^-t Z ancestor).
Exact tube on xi in [c, c+1] (x = xi/8) to horizon T.  For each surviving piece J and each look-back L (t = T - L):
  D_t(J) = [8 x_t - c(s_t) - tau_t] over the piece, with tau_t = sum_(k < L) r^(k+1) s_(t+k) h  +-  r^L M (future past T free).
A_t = #pieces whose D_t interval contains 0; width = 8|x_t range| + 2 r^L M.  Compared with rho(0) * sum of widths.
Also t = 0 (L = T): pieces whose D_0 interval contains 0, and the longest relay of any legal integer near the cell.
Aggregates over every checkpoint (every STEP cuts) and prints full tables at the listed horizons.
usage: e2_393.py OUTDIR CELL T1,T2,... STEP"""
import sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/nineadic393/scripts')
from fractions import Fraction as F
from lib393 import SYSD, Tube, relay

name = 'B32'; S = SYSD[name]; p, q, kick, c_, ga = S['p'], S['q'], S['kick'], S['c'], S['ga']
r = float(S['r']); h = float(S['h']); M = float(S['M']); RHO0 = 0.28
cell = int(sys.argv[2]); show = sorted(map(int, sys.argv[3].split(','))); STEP = int(sys.argv[4])
Ts = sorted(set(show) | set(range(STEP, max(show) + 1, STEP)))
agg = {}
o = open(sys.argv[1] + f'/E2_ancestors_{cell}.txt', 'w')
def w(x=''): o.write(x + '\n'); print(x, flush=True)
Ls = [0, 1, 2, 3, 5, 8, 10, 15, 20, 30, 40, 60, 80]
best = max(len(relay(name, z, cap=10 ** 4)[0]) for z in range(8 * cell - 8, 8 * cell + 16) if z % 8 in (2, 6))
w(f'== cell [{cell}, {cell + 1}]: longest relay of a legal integer z in [8c - 8, 8c + 16): {best} steps')
Tb = Tube(name, F(cell, q), F(cell + 1, q)); t0 = time.time(); k = 0
for T in Ts:
    while k < T:
        n = Tb.cut(); k += 1
        if n == 0: w(f'   cell dies at cut {k}'); break
        if k < T: Tb.advance()
    # pieces now hold x_(T-1) after T cuts; horizon index: sides s_0..s_(T-1) known
    Tn = T - 1; N = len(Tb.P)
    rows = []
    for L in Ls + [Tn]:
        if L > Tn: continue
        t = Tn - L; A = 0; wsum = 0.0
        for a, b, it, ln in Tb.P:
            sig = [1 if (it >> i) & 1 else -1 for i in range(t, ln)]
            tau = 0.0; rk = 1.0
            for s in sig: rk *= r; tau += rk * s * h
            # x_t = x_Tn * (q/p)^L ; 8 x_t - 8 n_t - c(s_t), exact then float
            X0, X1, Y = q * a * q ** L, q * b * q ** L, Tb.den * p ** L
            n8 = q * (X0 // (q * Y))
            u0 = float(F(X0 - n8 * Y, Y)) - c_[sig[0]]; u1 = float(F(X1 - n8 * Y, Y)) - c_[sig[0]]
            tl = rk * M
            lo, hi = u0 - tau - tl, u1 - tau + tl
            wsum += hi - lo; A += lo <= 0 <= hi
        rows.append((L, t, A, wsum))
        if L in Ls:
            g = agg.setdefault(L, [0, 0, 0.0]); g[0] += A; g[1] += N; g[2] += RHO0 * wsum
    if T not in show: continue
    w(f'-- horizon T = {T} cuts ({N} surviving pieces, {time.time() - t0:.0f} s)')
    for L, t, A, ws in rows:
        w(f'   L = {L:5d} (t = {t:6d}): pieces with 0 in D_t interval A = {A:4d}  A/N = {A / N:.4f}   rho(0)*sum(width) = {RHO0 * ws:8.3f}  mean width {ws / N:.3e}')
w(f'== aggregate over {len(Ts)} horizons (every {STEP} cuts): sum A / sum N  vs  rho(0) * mean width')
for L in Ls:
    if L in agg: A, N, e = agg[L]; w(f'   L = {L:3d}: A/N = {A / N:.4f}   predicted {e / N:.4f}   (pieces counted {N})')
o.close()
