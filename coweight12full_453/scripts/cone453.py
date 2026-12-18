"""Build 453 E1a: extend the shadow-ray cone (shadowray399's exact cone, s <= 4) to s = 5, 6 upper zeros (|Z| <= 14, 15).
Same question as 399: on the ray n = 8 mod R, which (e, X) with X a multiset of s powers of 3 (exponents mod L) can satisfy
   T = 256 + Q_e - X  passes every lens (2-part, odd-prime coset lenses H_p = <2^R mod p>) ?
New engine: meet-in-the-middle.  Every prime p | 3^L - 1 with |H_p| = 1 forces X = Q_e (mod p) exactly.  K = product of such primes
(capped below 2^62).  X = A + B with A a 3-multiset, B a (s-3)-multiset; A-sums mod K sorted once, then for each e and each B one
binary search.  Every candidate the key admits is re-checked on 399's full lens set and then exactly (A_L = 0 or not).
Sound superset: ordered splits cover every multiset (duplicates are deduplicated).  usage: cone453.py s L1,L2,..."""
import sys, os, json, time, itertools
sys.dont_write_bytecode = True
import numpy as np
from sympy import n_order
from math import gcd
sys.path.insert(0, '/mnt/project-files/carryjump371/scripts')
from lib341 import factor_3L
R = 1596218129234820
S = int(sys.argv[1]); LS = [int(x) for x in sys.argv[2].split(',')]
out = []; say = lambda s: (out.append(s), print(s, flush=True))
res = {}
for L in LS:
    t0 = time.time(); M = 3 ** L - 1; F = factor_3L(L); v = F.get(2, 0)
    Q = [(3 ** 13 * ((3 ** e - 1) // 2)) % M for e in range(2 * L)]
    lens = []; key = []
    for p in F:
        if p == 2: continue
        o = n_order(2, p); h = o // gcd(o, R)
        if h == 1: key.append(p)
        if p >= 2 ** 40 or h > 2 * 10 ** 6: continue
        g = pow(2, R, p); H = set(); x = 256 % p
        for i in range(h): H.add(x); x = x * g % p
        lens.append((h / p, p, H))
    lens.sort(key=lambda t: t[0])
    K = 1
    for p in sorted(key, reverse=True):
        if K * p < 2 ** 62: K *= p
    pw = np.array([pow(3, a, K) for a in range(L)], dtype=np.int64)
    A = np.array(list(itertools.combinations_with_replacement(range(L), 3)), dtype=np.int64)
    sA = (((pw[A[:, 0]] + pw[A[:, 1]]) % K) + pw[A[:, 2]]) % K
    order = np.argsort(sA); sA_s = sA[order]
    Bs = list(itertools.combinations_with_replacement(range(L), S - 3))
    sB = np.array([sum(int(pw[b]) for b in B) % K for B in Bs], dtype=np.int64)
    cands = set(); nlook = 0
    for e in range(2 * L):
        tgt = (Q[e] % K - sB) % K                              # need sA = Q_e - sB (mod K)
        lo = np.searchsorted(sA_s, tgt, 'left'); hi = np.searchsorted(sA_s, tgt, 'right'); nlook += len(Bs)
        for j in np.nonzero(hi > lo)[0].tolist():
            for i in order[lo[j]:hi[j]].tolist():
                cands.add((e, tuple(sorted(list(A[i]) + list(Bs[j])))))
    surv = []
    for e, X in sorted(cands):
        Xv = sum(3 ** int(a) for a in X); T = (256 + Q[e] - Xv) % M
        if v and T % (2 ** v): continue
        ok = all(T % p in H for _, p, H in lens)
        if ok: surv.append((e, [int(a) for a in X], T == 256 % M))
    non = [x for x in surv if not x[2]]
    res[str(L)] = dict(K=str(K), keyprimes=len(key), lookups=nlook * 1, key_cands=len(cands), surv=[(x[0], x[1]) for x in surv], offray=len(non))
    say(f'L = {L}: key K = {K} ({len(key)} primes with |H_p| = 1; {sum(1 for p in key if p < 2**62)} usable), lenses {len(lens)}; s = {S} (|Z| <= {9 + S}):'
        f' {2 * L * len(A) * len(Bs)} ordered (e, A, B) splits, key candidates {len(cands)}, lens survivors {len(surv)}, OFF exact ray {len(non)} {non[:4]} [{time.time() - t0:.0f}s]')
    say(f'    exact-ray survivors (e, X): {[(x[0], x[1]) for x in surv if x[2]]}')
open(os.environ.get('RAW453', '/mnt/project-files/coweight12full_453/raw') + f'/E1_cone_s{S}_{"_".join(map(str, LS))}.txt', 'w').write('\n'.join(out) + '\n')
json.dump(res, open(os.environ.get('RAW453', '/mnt/project-files/coweight12full_453/raw') + f'/E1_cone_s{S}_{"_".join(map(str, LS))}.json', 'w'))
