"""Build 399 E1 (exact cone): on the ray n = 8 mod R, which (n, D) can have |Z| <= 9 + s ?
From e1_399: |Z| >= 9 + S3*(Q_e - A_L) for every L, where 2^n = 256 + A_L mod 3^L - 1.  So |Z| <= 9 + s at (n, D) forces
   2^n = 256 + Q_e - X  (mod 3^L - 1)   for some X in [1, 3^L - 1] with S3(X) <= s,  e = D - 13 mod 2L.
We enumerate every such (e, X) (as multisets of <= s powers of 3, a sound superset) and ask whether T = 256 + Q_e - X can be
2^n with n = 8 mod R, n > 8:  (i) 2-part: T = 0 mod 2^v (v = v2(3^L - 1) <= 8);  (ii) for each odd prime p | 3^L - 1, T/256 mod p must lie
in H_p = <2^R mod p> (a necessary condition: the lens).  Survivors of all lenses are then tested exactly: T = 256 mod 3^L - 1 (A_L = 0, the
exact ray) or not.  If every survivor has A_L = 0, then: |Z| <= 9 + s on the R-ray forces A_L = 0, i.e. n = 8 mod lcm(R, o_L) (COMPUTER-ASSISTED)."""
import sys, json, time, itertools
import numpy as np
from sympy import n_order
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/carryjump371/scripts')
from lib341 import factor_3L
from math import gcd
RAW = '/mnt/project-files/shadowray399/raw'
R = 1596218129234820
out = []; say = lambda s: (out.append(s), print(s, flush=True))
SMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 3
LS = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [72, 78, 84, 90, 96, 108, 120, 144]
res_all = {}
for L in LS:
    t0 = time.time(); M = 3 ** L - 1; F = factor_3L(L); v = F.get(2, 0)
    Q = [(3 ** 13 * ((3 ** e - 1) // 2)) % M for e in range(2 * L)]
    lens = []
    for p in F:
        if p == 2 or p >= 2 ** 40: continue
        o = n_order(2, p); h = o // gcd(o, R)
        if h > 2 * 10 ** 6: continue
        g = pow(2, R, p); H = np.empty(h, dtype=np.int64); x = 256 % p
        for i in range(h): H[i] = x; x = x * g % p
        H.sort(); lens.append((h / p, p, H))
    lens.sort(key=lambda t: t[0])
    sel = 1.0
    for s_, p, H in lens: sel *= s_
    say(f'L = {L}: v2 = {v}; {len(lens)} odd lens primes with |H_p| <= 2e6 (best {[(p, len(H)) for _, p, H in lens[:4]]}); joint lens selectivity {sel:.3g}')
    for s in range(1, SMAX + 1):
        surv = []; ncand = 0
        X = np.array(list(itertools.combinations_with_replacement(range(L), s)), dtype=np.int64)
        for e in range(2 * L):
            keep = np.ones(len(X), dtype=bool); ncand += len(X)
            # 2-part: T = 256 + Q_e - X = 0 mod 2^v
            if v:
                m2 = 2 ** v; pw2 = np.array([pow(3, a, m2) for a in range(L)], dtype=np.int64)
                t = ((256 + Q[e]) % m2 - pw2[X].sum(axis=1)) % m2; keep &= (t == 0)
            idx = np.nonzero(keep)[0]
            for _, p, H in lens:
                if len(idx) == 0: break
                pwp = np.array([pow(3, a, p) for a in range(L)], dtype=np.int64)
                t = ((256 + Q[e]) % p - pwp[X[idx]].sum(axis=1)) % p
                pos = np.searchsorted(H, t); pos[pos >= len(H)] = 0
                idx = idx[H[pos] == t]
            for i in idx.tolist():
                Xv = sum(3 ** int(a) for a in X[i]); T = (256 + Q[e] - Xv) % M
                surv.append((e, [int(a) for a in X[i]], T == 256))
        nontriv = [x for x in surv if not x[2]]
        res_all[f'{L}_{s}'] = dict(cand=ncand, surv=len(surv), nontrivial=nontriv[:20])
        say(f'  s = {s} (|Z| <= {9 + s}): {ncand} (e, X) candidates; lens survivors {len(surv)}, of them on the exact L-ray (A_L = 0): '
            f'{sum(x[2] for x in surv)}, NOT on it: {len(nontriv)} {nontriv[:5]}  [{time.time()-t0:.0f}s]')
        if surv and all(x[2] for x in surv):
            say(f'    exact-ray survivors (e, X): {[(x[0], x[1]) for x in surv][:12]}')
json.dump(res_all, open(f'{RAW}/E1_cone_{"_".join(map(str, LS))}_s{SMAX}.json', 'w'))
open(f'{RAW}/E1_cone_{"_".join(map(str, LS))}_s{SMAX}.txt', 'w').write('\n'.join(out) + '\n')
