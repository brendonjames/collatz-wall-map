"""Build 458 E2: the third-period profile of the ridge fiber R_d = F_d(.; 2), d = 6..14.
  e_d(s) = sup{ R_d(x) : dist(x, -1/2 + 3^d Z) >= s 3^d } / R_d(-1/2)   (rigorous UPPER envelope: cell maxima from the
  convolution engine over every cell meeting the region, divided by the exact peak value R_d(-1/2) from the recursion).
  Also exact point ratios at the third-period offsets x = -1/2 +- 3^(d-1) (the slide that the one-trit defect imposes) and
  the self-similarity test e_d(s) vs e_(d-1)(s).
  usage: e2_458.py OUT"""
import sys, math, json
sys.dont_write_bytecode = True
import numpy as np
o = open(sys.argv[1], 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
def Fpt(theta, n):           # exact F_n(theta; 2) via the ridge recursion (2^n leaves), float
    if n == 0: return 1.0
    return abs(2 * math.cos(math.pi * theta / 3)) * Fpt(theta / 3, n - 1) + abs(2 * math.cos(math.pi * (theta - 2) / 3)) * Fpt((theta - 2) / 3, n - 1)
def table(n, N):             # conv426 engine in numpy: U[c] >= sup over cell [c/N,(c+1)/N) of F_n(.;2)
    L = 3 ** n * N; a = np.arange(L) / N; b = (np.arange(L) + 1) / N; U = np.ones(L); P = 1
    for s in range(1, n + 1):
        P *= 3; ua = a / P; ub = b / P
        va = np.abs(2 * np.cos(np.pi * ua)); vb = np.abs(2 * np.cos(np.pi * ub))
        cm = np.where((np.floor(ua) != np.floor(ub)) | (ua == np.floor(ua)), 2.0, np.maximum(va, vb))
        U *= cm + 1e-12
    M = 3 ** n
    for i in range(n):
        U = U + np.roll(U, (2 * 3 ** i % M) * N)
    return U * (1 + 1e-9)
S = [1/243, 1/81, 1/27, 1/18, 1/9, 1/6, 2/9, 0.25, 0.30, 1/3 - 1e-9, 0.40, 0.5]
res = {}
w('== E2.1 rigorous upper envelope e_d(s) of R_d / R_d(-1/2) outside the radius s*3^d (s = fraction of the period)')
w('   d   N   peak R_d(-1/2)      ' + '  '.join(f's={s:.4f}' for s in S))
for d in range(6, 15):
    N = 64 if d <= 10 else (32 if d <= 12 else 8)
    U = table(d, N); P = 3 ** d; pk = Fpt(-0.5, d)
    c = np.arange(len(U)); lo = c / N; hi = (c + 1) / N
    # distance from the cell to the peak set -1/2 + P Z (cell [lo,hi], take the smallest distance of any point of the cell)
    def dist(x): y = np.mod(x + 0.5, P); return np.minimum(y, P - y)
    inside = (np.mod(-0.5 - lo, P) < (hi - lo))  # cell contains a peak point
    dmin = np.where(inside, 0.0, np.minimum(dist(lo), dist(hi)))
    row = []
    for s in S:
        m = U[dmin >= s * P - 1e-12].max() if (dmin >= s * P - 1e-12).any() else 0.0
        row.append(m / pk)
    res[d] = dict(N=N, peak=pk, env=row, cellmax=float(U.max()) / pk)
    w(f'  {d:2d}  {N:2d}  {pk:16.4f}   ' + '  '.join(f'{v:8.5f}' for v in row) + f'   (global cell max / peak {U.max() / pk:.5f})')
w()
w('== E2.2 exact point values at the third-period slide (what the one-trit defect does to the second copy)')
w('   d   R(-1/2+3^(d-1))/R(-1/2)   R(-1/2-3^(d-1))/R(-1/2)   R(-1/2-2/3-3^(d-1))/R(-1/2)   R(-1/2-2/3)/R(-1/2)')
pts = {}
for d in range(4, 19):
    pk = Fpt(-0.5, d); P1 = 3 ** (d - 1)
    v = [Fpt(-0.5 + P1, d) / pk, Fpt(-0.5 - P1, d) / pk, Fpt(-0.5 - 2 / 3 - P1, d) / pk, Fpt(-0.5 - 2 / 3, d) / pk]
    pts[d] = v
    w(f'  {d:2d}   {v[0]:.6f}                  {v[1]:.6f}                  {v[2]:.6f}                      {v[3]:.6f}')
w()
w('== E2.3 self-similarity: e_d(s) - e_(d-1)(s) (rigorous envelopes differ also by cell size, so read the trend)')
for d in range(7, 15):
    w(f'  d = {d:2d}: ' + '  '.join(f'{res[d]["env"][i] - res[d - 1]["env"][i]:+.4f}' for i in range(len(S))))
json.dump(dict(S=S, env={str(k): v for k, v in res.items()}, points={str(k): v for k, v in pts.items()}), open(sys.argv[1].replace('.txt', '.json'), 'w'), indent=1)
o.close()
