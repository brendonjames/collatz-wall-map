"""Build 412 E1.1: the exact two-number certificate for the k-step landing operator (k = 1..4, every depth phase P^m, m <= 28).
For a law pi on Z/2^(2+3k), cone mass eps = pi(F_k), bulk deviation delta = || pi|bulk / pi(bulk) - U_bulk ||_1.
Sharp frontier delta*(eps) = sup{ delta : every pi with pi(F_k) <= eps and bulk deviation <= delta has TV_3(nu) < bar },
bar = 1/18 (B32, B52) and 1/12 (B32P), from walshfive407's sharp 3-bit LP.
Method (exact): TV_3 >= bar is achievable iff for some bucket set S, max over pi of sum_u pi_u c_u >= 0 with
c_u = 8q L_S(u) - (q|S| + 8p) M_u (bar = p/q).  pi = (1 - e) beta + e gamma; gamma -> the best cone residue, beta -> greedy
(move delta/2 of bulk mass from the lowest c to the highest c).  Then the tree's actual (eps_n, delta_n) are placed against the frontier.
usage: python3 -I e1_twonorm412.py > raw/E1_twonorm.txt"""
import sys, json
sys.path.insert(0, '/mnt/project-files/key3ghost412/scripts'); sys.dont_write_bytecode = True
import numpy as np
from fractions import Fraction as Fr
from lib412 import MACH, landing, free_mask, Tree, MAXN
BARS = {'B32': (1, 18), 'B52': (1, 18), 'B32P': (1, 12)}
def frontier_data(L, F, bar):
    p, q = bar; M = L.sum(1); out = []
    for S in range(1, 255):
        sz = bin(S).count('1'); LS = L[:, [b for b in range(8) if S >> b & 1]].sum(1)
        c = 8 * q * LS - (q * sz + 8 * p) * M
        cb = np.sort(c[~F]); cF = int(c[F].max())
        G = int(cb.sum()) + np.arange(len(cb) + 1, dtype=np.int64) * int(cb[-1]) - np.concatenate([[0], np.cumsum(cb)])  # nb * Phi(j / nb)
        out.append((cb, cF, G))
    return out
def delta_star(fd, eps):
    """2 * min_S sup{x : Phi_S(x) < T_S}, exact Fraction (capped at 2)."""
    best = Fr(2)
    for cb, cF, G in fd:
        nb = len(cb); T = Fr(0) if cF <= 0 else -eps * cF / (1 - eps)
        tgt = T * nb
        if G[0] >= tgt: return Fr(0)
        idx = np.nonzero(G >= float(tgt) - 1)[0]          # coarse locate, then exact walk
        j = int(idx[0]) - 1 if len(idx) else nb - 1
        j = max(j, 0)
        while j + 1 <= nb - 1 and Fr(int(G[j + 1])) < tgt: j += 1
        while j > 0 and Fr(int(G[j])) >= tgt: j -= 1
        if j + 1 > nb - 1 or Fr(int(G[j + 1])) < tgt: continue   # never reaches T inside the simplex
        slope = int(cb[-1]) - int(cb[j])                    # d(nb*Phi)/d(nb*x) on segment j
        x = (Fr(j) + (tgt - int(G[j])) / slope) / nb
        best = min(best, 2 * x)
    return best
def eps_zero(fd):
    """largest cone mass with delta = 0 (bulk exactly uniform): min_S -Phi_S(0) / (cF - Phi_S(0))."""
    best = Fr(1)
    for cb, cF, G in fd:
        phi0 = Fr(int(G[0]), len(cb))
        if phi0 >= 0: return Fr(0)
        if cF > 0: best = min(best, -phi0 / (cF - phi0))
    return best
OUT = {}
for m in ('B32', 'B32P', 'B52'):
    P = MACH[m]; T = Tree(m); bar = BARS[m]; OUT[m] = {}
    print(f'[{m}] bar {bar[0]}/{bar[1]}')
    for k in range(1, 5):
        K = 2 + 3 * k; F = free_mask(m, k, K); nb = int((~F).sum()); rows = []
        for mm in range(0, MAXN - k + 2):
            n = mm + k - 1; L = landing(m, k, pow(P, mm, 1 << K)); fd = frontier_data(L, F, bar)
            pi = T.res(mm, K); tot = sum(pi); eF = Fr(sum(x for x, f in zip(pi, F) if f), tot)
            pb = sum(x for x, f in zip(pi, F) if not f)
            dn = sum(abs(Fr(x, pb) - Fr(1, nb)) for x, f in zip(pi, F) if not f) if pb else Fr(2)
            ds = delta_star(fd, eF) if eF < 1 else Fr(0); e0 = eps_zero(fd); d0 = delta_star(fd, Fr(0))
            rec = dict(n=n, eps=eF, delta=dn, dstar=ds, dstar0=d0, eps0=e0, safe=dn < ds)
            rows.append(rec); OUT[m].setdefault(k, []).append({a: str(b) for a, b in rec.items()})
        print(f'  k={k}: delta*(0) range {float(min(r["dstar0"] for r in rows)):.5f}..{float(max(r["dstar0"] for r in rows)):.5f}; '
              f'eps*(delta=0) range {float(min(r["eps0"] for r in rows)):.5f}..{float(max(r["eps0"] for r in rows)):.5f}; '
              f'tree points inside the safe region: {sum(r["safe"] for r in rows)}/{len(rows)}')
        for r in rows:
            if r['n'] >= 12 and (r['n'] % 4 == 0 or r['n'] >= 26):
                print(f'     n={r["n"]:2d}: eps_n {float(r["eps"]):.5f} (x4^k {float(r["eps"] * 4 ** k):.3f})  delta_n {float(r["delta"]):.4f}  delta*(eps_n) {float(r["dstar"]):.5f}  {"SAFE" if r["safe"] else "not certified"}')
json.dump(OUT, open('/mnt/project-files/key3ghost412/raw/E1_twonorm.json', 'w'), indent=0, default=str)
