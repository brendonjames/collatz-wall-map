#!/usr/bin/env python3
"""Build 534 E2: a finite 3-state (pieces per word) model for the open tube of p/q = 3/2 at w = 5/9 (494's E2 setting).
Exact enumeration (494's DFS, open windows [d, d + w)), recording for every word at depth t its piece count i and, for each surviving
child, the child's piece count j.  The transfer matrix M_t[i][j] = (children with j pieces of parents with i pieces) / (parents with i pieces)
is measured for t = T0..N-1.  If it is stable, its top eigenvalue is the growth and its left top eigenvector is the piece mix.
Also: is the 3 x 3 'pieces only' state really Markov?  Split the parents by (pieces, total live length class) and compare rows.
usage: piece3_534.py N T0 OUT.txt OUT.json"""
import sys, json
import numpy as np
from collections import Counter
sys.dont_write_bytecode = True
p, q, wn, wd = 3, 2, 5, 9
N, T0 = int(sys.argv[1]), int(sys.argv[2]); out = []; say = lambda s: (print(s, flush=True), out.append(s))
S = [0] * (N + 1); pc = [Counter() for _ in range(N + 1)]; T = [Counter() for _ in range(N + 1)]
def dfs(pieces, Sc, t):
    S[t] += 1; k = len(pieces); pc[t][k] += 1
    if t == N: return
    S2 = q * Sc; h = S2 * wn // wd
    for e in range(q):
        nxt = []
        for a, b in pieces:
            A, B = p * a - e * Sc, p * b - e * Sc; d = A // S2
            while d * S2 < B:
                lo = max(A, d * S2); hi = min(B, d * S2 + h)
                if lo < hi: nxt.append((lo, hi))
                d += 1
        if nxt:
            T[t][(k, len(nxt))] += 1
            dfs(nxt, S2, t + 1)
dfs([(0, wn)], wd, 0)
say(f'p/q = 3/2, open windows of width 5/9, exact to n = {N}: S_open = {S[N]} (494: 8,972,477 at n = 30)')
say(' t   S_open     growth   mix 1 / 2 / 3 pieces')
for t in range(N - 6, N + 1):
    tot = S[t]; say(f'{t:2d}  {S[t]:9d}  {S[t] / S[t - 1]:.4f}   ' + ' / '.join(f'{pc[t][k] / tot:.4f}' for k in (1, 2, 3)))
Ms = []
for t in range(T0, N):
    M = np.zeros((3, 3))
    for (i, j), c in T[t].items(): M[i - 1, j - 1] += c / pc[t][i]
    Ms.append(M)
M = Ms[-1]
say('transfer matrix (rows: parent pieces 1, 2, 3; columns: child pieces), last step:')
for i in range(3): say('   ' + '  '.join(f'{M[i, j]:.5f}' for j in range(3)))
drift = max(float(np.abs(Ms[i] - Ms[-1]).max()) for i in range(len(Ms)))
say(f'stability: max entry change over t = {T0}..{N - 1}: {drift:.2e}')
w, V = np.linalg.eig(M.T); i0 = int(np.argmax(w.real)); lam = float(w[i0].real); v = np.abs(V[:, i0].real); v /= v.sum()
say(f'3-state model: top eigenvalue {lam:.5f} (measured growth {S[N] / S[N - 1]:.5f}); stationary mix ' + ' / '.join(f'{x:.4f}' for x in v)
    + f'  (494: 0.707 / 0.242 / 0.051); pieces per word {float((v * np.array([1, 2, 3])).sum()):.4f} (494: 1.3437)')
# integer structure of the matrix: children counts per parent are integers in {0, 1, 2}; show the distribution of child-count vectors
json.dump(dict(N=N, S=S, mix={t: {k: pc[t][k] / S[t] for k in (1, 2, 3)} for t in range(N - 6, N + 1)}, M=M.tolist(), drift=drift, lam=lam, stat=v.tolist()),
          open(sys.argv[4], 'w'), indent=1)
open(sys.argv[3], 'w').write('\n'.join(out) + '\n')
