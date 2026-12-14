"""realcov409.py (Build 409): where does a real family's negative covariance live?
Reads windowtube375 piece dumps (DUMPT, full H: line 'D t e1 e2 Hhex MLhex aL MRhex aR', pieces already stretched to x_{t+1},
x = p^e1 q^e2 H + M / 2^(s age)).  Per snapshot: S_i(j) = surviving width of piece i under the common shift j (exactly as
Build 375's shared375.py), centred over j; the pair covariances 2 Cov_j(S_i, S_k) are binned
  (a) by rank distance |i - k| in the spatial order of the pieces, and
  (b) by the separation age: the oldest edge age among the gaps between them, max over consecutive gaps of max(aR_i, aL_(i+1)).
      PROVED: separation age <= the true age of the split that separated their lineages (every edge between them was born at or
      after that split), with equality unless both edges of the original split gap were later renewed.
All shares are per unit of the independent variance sum_i Var_j(S_i).  usage: realcov409.py p s < dump"""
import sys, os, numpy as np
PROG = os.environ.get('PROG')
p, s = int(sys.argv[1]), int(sys.argv[2]); q = 1 << s; a = q // 2 if p != 3 else 1
gl, gr = a / p, (a + 1) / p; lam = p / q
EDGES = [1, 2, 3, 4, 6, 8, 16, 32, 64, 1 << 30]; NAMES = ['1', '2', '3', '4', '5-6', '7-8', '9-16', '17-32', '33-64', '>64']
def surv(u, L):
    e = u + L; tot = np.zeros_like(u)
    for k in (-1, 0, 1, 2):
        lo = np.maximum(u, k + gr); hi = np.minimum(e, k + 1 + gl); tot += np.clip(hi - lo, 0, None)
    return tot
acc_age = np.zeros(len(EDGES)); acc_rank = np.zeros(len(EDGES)); acc_var = 0.0; acc_shared = 0.0; nsnap = 0; npc_tot = 0
rows = []
def process(t, P):
    global acc_var, acc_shared, nsnap, npc_tot
    P.sort(key=lambda r: (r[0], r[1]))
    u0 = np.array([r[1] for r in P]); L = np.array([r[2] for r in P]); aL = np.array([r[3] for r in P]); aR = np.array([r[4] for r in P])
    N = len(P)
    S = np.stack([surv((u0 + j / q) % 1.0, L) for j in range(q)], axis=1)
    Sc = S - S.mean(1, keepdims=True); var = (Sc ** 2).mean(1).sum(); shared = Sc.sum(0).var() if False else ((Sc.sum(0)) ** 2).mean()
    gap = np.maximum(aR[:-1], aL[1:])               # gap between piece i and i+1
    byage = np.zeros(len(EDGES)); byrank = np.zeros(len(EDGES)); E = np.array(EDGES)
    for i in range(N - 1):
        c = 2 * (Sc[i + 1:] @ Sc[i]) / q
        sep = np.maximum.accumulate(gap[i:])         # separation age for (i, i+1..N-1)
        bi = np.searchsorted(E, sep); np.add.at(byage, bi, c)
        rk = np.arange(1, N - i); br = np.searchsorted(E, rk); np.add.at(byrank, br, c)
    acc_age[:] += byage; acc_rank[:] += byrank; acc_var += var; acc_shared += shared; nsnap += 1; npc_tot += N
    rows.append((t, N, shared / var, byage[:4].sum() / var, byage[:8].sum() / var))
    if PROG: open(PROG, 'a').write(f'{t} {N}\n')
cur_t = None; P = []
for ln in sys.stdin:
    f = ln.split()
    if f[0] != 'D': continue
    t = int(f[1])
    if cur_t is not None and t != cur_t: process(cur_t, P); P = []
    cur_t = t; e1, e2 = int(f[2]), int(f[3]); H = int(f[4], 16); ML, aLv, MR, aRv = int(f[5], 16), int(f[6]), int(f[7], 16), int(f[8])
    den = 1 << (s * aLv); ip = p ** e1 * q ** e2 * H + (ML >> (s * aLv)); u = (ML & (den - 1)) / den
    e = max(aLv, aRv); lnum = (MR << (s * (e - aRv))) - (ML << (s * (e - aLv)))
    Lst = lnum / float(1 << (s * e)) if s * e < 1000 else float(lnum >> (s * e - 200)) / 2.0 ** 200
    P.append((ip, u, Lst, aLv, aRv))
if P: process(cur_t, P)
print(f'snapshots {nsnap}, mean pieces {npc_tot / max(nsnap, 1):.0f}; shared/indep pooled = {acc_shared / acc_var:.4f}')
print('pair covariance 2 sum Cov / sum Var by SEPARATION AGE (lower bound on split age) | by RANK DISTANCE')
ca = cr = 0
for k, nm in enumerate(NAMES):
    ca += acc_age[k]; cr += acc_rank[k]
    print(f'  {nm:>6}: age {acc_age[k] / acc_var:+.4f} (cum {ca / acc_var:+.4f})   | rank {acc_rank[k] / acc_var:+.4f} (cum {cr / acc_var:+.4f})')
print('check: 1 + all pairs =', round(1 + ca / acc_var, 4))
for r in rows[:3] + rows[-3:]: print('  t %d N %d shared/indep %.4f  age<=4 %+.4f  age<=8 %+.4f' % r)
