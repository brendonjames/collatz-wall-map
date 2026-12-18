#!/usr/bin/env python3
"""Build 498 P0/E1: kin-wall word-pair counting.
Slot dynamics (443/469): slot k holds residues mod p^k; E: c -> c/2 (slot k), O: c' -> (p c' + 1)/2 (slot k-1 -> k).
A merge at step t -> t+1 in slot k is a pair (c in slot k, c' in slot k-1, both at depth t) with c = p c' + 1 mod p^k.
Kin wall (469, PROVED): if x (slot i = k - a, depth t - j) is a common ancestor and s, s' are the two j-letter words
(a and a-1 odd letters), then c - p c' - 1 = 2^-j D mod p^k with D = I_s - p I_s' - 2^j, independent of x.
This script:
 (1) exact slot simulation to depth T: m_k(t) (distinct residues per slot) and M_t(k) (merges), U(t) checked against 443;
 (2) W_{j,a}(p^k) = #{(s, s')} with D = 0 mod p^k, and W*_{j,a} = the same restricted to pairs whose first letters differ
     (so x is their most recent common ancestor), for j <= JMAX, all a, k = a..KMAX;
 (3) the ancestor-summed bound  M_t(k) <= sum_j sum_a m_{k-a}(t-j) W*_{j,a}(p^k)  (complete for t <= JMAX),
     compared with the actual M_t(k), the load-square count m_k m_{k-1} / N_k and A* = 0.8465 times it;
 (4) the uniform test  W_{j,a}(p^k) <= C * C(j,a) C(j,a-1) / p^k  (and / N_k).
usage: e1_498.py T JMAX"""
import sys, os, math, json
from collections import Counter
sys.dont_write_bytecode = True
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
T = int(sys.argv[1]); JMAX = int(sys.argv[2]); KMAX = T + 1
def order(a, m):
    o, x = 1, a % m
    while x != 1: x = x * a % m; o += 1
    return o
def Nk(p, k): return 1 if k == 0 else order(2, p) * p ** (k - 1)
out = open(os.path.join(RAW, f'E1_kin_T{T}_J{JMAX}.txt'), 'w')
def P(s): print(s, flush=True); out.write(s + '\n')
RES = {}
for p in (5, 7):
    # (1) slot simulation
    S = {0: np.array([0], dtype=np.int64)}; m = {0: {0: 1}}; M = {}
    for t in range(T):
        new = {}; M[t] = {}
        for k in range(0, t + 2):
            pk = p ** k; E = O = None
            if k in S: c = S[k]; E = np.unique(np.where(c % 2 == 0, c // 2, (c + pk) // 2))
            if k >= 1 and (k - 1) in S:
                c = S[k - 1]; pk1 = p ** (k - 1)
                O = np.unique(np.where(c % 2 == 1, (p * c + 1) // 2, (p * (c + pk1) + 1) // 2))
            if E is not None and O is not None: M[t][k] = int(len(np.intersect1d(E, O, assume_unique=True)))
            parts = [x for x in (E, O) if x is not None]
            if parts:
                u = np.unique(np.concatenate(parts))
                if len(u): new[k] = u
        S = new; m[t + 1] = {k: len(v) for k, v in S.items()}
    U = {t: sum(m[t].values()) for t in m}
    ref = {}
    fn = '/mnt/project-files/beta5merge443/raw/' + ('E1_U5_t32.txt' if p == 5 else 'E1_U7.txt')
    for l in open(fn):
        w = l.split()
        if w and w[0] == 't': ref[int(w[1])] = int(w[3])
    okU = all(U[t] == ref[t] for t in range(1, T + 1) if t in ref)
    P(f'p = {p}: slot simulation to depth {T}; U(t) equals 443 for t = 1..{T}: {okU}; U({T}) = {U[T]}')
    # (2) word tables
    W = {}; Ws = {}; cnt = {}
    for j in range(1, JMAX + 1):
        words = {}   # a -> list of (first letter, I)
        for w in range(1 << j):
            I = 0; a = 0
            for pos in range(j):
                if (w >> pos) & 1: I = p * I + (1 << pos); a += 1
            words.setdefault(a, []).append((w & 1, I))
        for a in range(1, j + 1):
            A1 = words.get(a, []); A0 = words.get(a - 1, [])
            cnt[(j, a)] = len(A1) * len(A0)
            maxD = 2 * p ** max(a - 1, 0) * 2 ** j
            for k in range(a, KMAX + 1):
                pk = p ** k
                if pk > maxD: W[(j, a, k)] = 0; Ws[(j, a, k)] = 0; continue
                c1 = Counter((f, I % pk) for f, I in A1); c0 = Counter((f, (p * I + (1 << j)) % pk) for f, I in A0)
                tot = sum(n * c0.get((f2, r), 0) for (f, r), n in c1.items() for f2 in (0, 1))
                star = sum(n * c0.get((1 - f, r), 0) for (f, r), n in c1.items())
                W[(j, a, k)] = tot; Ws[(j, a, k)] = star
    # exact-coincidence check: D = 0 never (PROVED by unique digit reading); verify directly for j <= 14
    zero = 0
    for j in range(1, min(JMAX, 14) + 1):
        byA = {}
        for w in range(1 << j):
            I = 0; a = 0
            for pos in range(j):
                if (w >> pos) & 1: I = p * I + (1 << pos); a += 1
            byA.setdefault(a, set()).add(I)
        for a in range(1, j + 1):
            S1 = byA.get(a, set())
            zero += sum(1 for I0 in byA.get(a - 1, set()) if p * I0 + (1 << j) in S1)
    P(f'p = {p}: exact coincidences D = 0 among all word pairs, j <= {min(JMAX, 14)}: {zero}')
    # (4) uniform test
    worst = (0, None); worstN = (0, None); sumr = []
    for (j, a, k), w in W.items():
        if cnt[(j, a)] == 0: continue
        r = w * p ** k / cnt[(j, a)]; rN = w * Nk(p, k) / cnt[(j, a)]
        if r > worst[0]: worst = (r, (j, a, k, w, cnt[(j, a)]))
        if rN > worstN[0]: worstN = (rN, (j, a, k, w, cnt[(j, a)]))
        if cnt[(j, a)] >= 1000 and p ** k <= cnt[(j, a)]: sumr.append(rN)
    P(f'p = {p}: sup W p^k / (C(j,a)C(j,a-1)) = {worst[0]:.3f} at (j, a, k, W, pairs) = {worst[1]}')
    P(f'p = {p}: sup W N_k / (C(j,a)C(j,a-1)) = {worstN[0]:.3f} at {worstN[1]}')
    P(f'p = {p}: in the well-filled range (pairs >= 1000, p^k <= pairs): W N_k / pairs runs {min(sumr):.3f} .. {max(sumr):.3f}, mean {np.mean(sumr):.3f} over {len(sumr)} cells')
    # where the sup lives: small cells
    big = sorted(((w * p ** k / cnt[(j, a)], j, a, k, w) for (j, a, k), w in W.items() if cnt[(j, a)] and w), reverse=True)[:6]
    P(f'p = {p}: largest ratios (ratio, j, a, k, W): ' + '; '.join(f'({r:.2f}, {j}, {a}, {k}, {w})' for r, j, a, k, w in big))
    # (3) ancestor-summed bound for t <= JMAX
    P(f'p = {p}: t | actual M_t | word-pair bound (min with trivial per slot) | load-square LS (actual m) | A* LS | bound/actual | bound/LS | B469(t) (m = min(C(t,k), N_k)) | bound/B469 | actual/B469')
    rows = {}
    for t in range(2, min(T - 1, JMAX) + 1):
        act = sum(M[t].values()) if t in M else None
        bnd = 0; LS = 0; triv = 0; bnd_raw = 0
        for k in range(1, t + 2):
            mk = m[t].get(k, 0); mk1 = m[t].get(k - 1, 0)
            tr = min(mk, mk1)
            b = 0
            for j in range(1, t + 1):
                for a in range(1, min(j, k) + 1):
                    i = k - a; mi = m[t - j].get(i, 0)
                    if mi: b += mi * Ws.get((j, a, k), 0)
            bnd_raw += b; bnd += min(b, tr); triv += tr
            LS += min(tr, mk * mk1 / Nk(p, k))
        B4 = 0.0
        for k in range(1, t + 2):
            mk = min(math.comb(t, k), Nk(p, k)) if k <= t else 0; mk1 = min(math.comb(t, k - 1), Nk(p, k - 1))
            B4 += min(mk, mk1, mk * mk1 / Nk(p, k))
        rows[t] = (act, bnd, LS, triv, bnd_raw, B4)
        P(f'  {t:2d} | {act} | {bnd} (raw {bnd_raw}, trivial {triv}) | {LS:.1f} | {0.8465 * LS:.1f} | {bnd / max(act, 1):.2f} | {bnd / LS:.2f} | {B4:.1f} | {bnd / B4:.3f} | {act / B4:.3f}')
    RES[p] = {'okU': okU, 'zero': zero, 'worst': worst[0], 'worstN': worstN[0], 'rows': {str(t): v for t, v in rows.items()},
              'W': {f'{j},{a},{k}': v for (j, a, k), v in W.items()}, 'Ws': {f'{j},{a},{k}': v for (j, a, k), v in Ws.items()},
              'M': {str(t): {str(k): v for k, v in M[t].items()} for t in M}, 'm': {str(t): {str(k): v for k, v in m[t].items()} for t in m}}
json.dump(RES, open(os.path.join(RAW, f'E1_kin_T{T}_J{JMAX}.json'), 'w'))
