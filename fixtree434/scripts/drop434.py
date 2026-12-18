"""E2 for fixtree434: cross-grade leakage of the drop indicator d_s(x) = 1[T^s(x) < x] on x in [0, 2^N) (integers, Archimedean order).
Character basis w_S(x) = (-1)^popcount(x & S); grade = top bit of S.  Coefficients h(S) = 2^-N sum_x d(x) w_S(x) (fast transform).
A function of x mod 2^s lives on grades < s.  The parity-only predictor r_s(x) = 1[m^U_s(x) < 2^s] is such a function.
T^s(x) = (m^U x + c_s(x)) / 2^s with c_s >= 0, so d_s and r_s can differ only where m^U < 2^s and x <= c_s / (2^s - m^U):
a finite set of small x per residue class (PROVED).  So all mass at grades >= s ('leak') is carried by the mismatch e_s = d_s - r_s,
and leak <= |mismatch| / 2^N.
Machines: 3x+1, 5x+1, and C1 (T(x) = 2x; it never drops, so d_s = 0: a zero-leak control).
usage: drop434.py"""
import sys
import numpy as np
sys.dont_write_bytecode = True
def fwht(a):
    a = a.astype(np.float64).copy(); h = 1; n = len(a)
    while h < n:
        a = a.reshape(-1, 2 * h); x = a[:, :h].copy(); y = a[:, h:].copy(); a[:, :h] = x + y; a[:, h:] = x - y; a = a.reshape(-1); h *= 2
    return a
def run(name, N, s):
    x = np.arange(1 << N, dtype=object)
    y = x.copy(); U = np.zeros(1 << N, dtype=np.int64)
    for _ in range(s):
        if name == "C1": y = 2 * y; continue
        m = 3 if name == "3x+1" else 5
        odd = (y % 2 == 1)
        y = np.where(odd, (m * y + 1) // 2, y // 2); U += odd.astype(np.int64)
    d = (y < x).astype(np.int64)
    if name == "C1": r = np.zeros_like(d)
    else:
        m = 3 if name == "3x+1" else 5
        r = np.array([1 if m ** int(u) < 2 ** s else 0 for u in U], dtype=np.int64)
    h = fwht(d) / (1 << N)
    S = np.arange(1 << N); top = np.zeros(1 << N, dtype=np.int64); top[1:] = np.floor(np.log2(S[1:])).astype(np.int64)
    leak = float((h[top >= s] ** 2).sum()); tot = float((h ** 2).sum())
    mis = int((d != r).sum()); misx = np.nonzero(d != r)[0]
    he = fwht(d - r) / (1 << N); leak_e = float((he[top >= s] ** 2).sum())
    return tot, leak, mis, (int(misx.max()) if mis else -1), leak_e
print("machine  N   s  |  |d|^2     leak(grades>=s)   leak*2^N   mismatches  largest mismatch x   leak of e_s (must equal leak)")
rows = []
for name in ("3x+1", "5x+1", "C1"):
    for s in (4, 6, 8, 10):
        for N in range(10, 15):
            if s > N: continue
            tot, leak, mis, mx, le = run(name, N, s)
            rows.append((name, N, s, leak, mis))
            print(f"{name:6s} {N:3d} {s:3d}  | {tot:.5f}   {leak:.3e}      {leak*2**N:8.3f}   {mis:6d}      {mx:8d}           {le:.3e}")
