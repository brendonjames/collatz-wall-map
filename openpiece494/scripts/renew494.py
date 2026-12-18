"""Build 494 P0/E1: an exact lower bound on the open growth at w = 1/2 by first returns to a full cell.
Open tube: delta -> (p delta - e)/q, e = 0..q-1, live set cut by the windows [d, d + 1/2).  Start: [0, 1/2).
Relabelling lemma (PROVED): from a full cell [d, d + 1/2) the tree of surviving continuations is the tree from [0, 1/2)
with letters relabelled e -> (e - p d) mod q (and an integer shift that the windows do not see).  So if f(k) = number of
words of length k whose live set first contains a full cell at step k, block concatenations give distinct surviving words and
  S_open(n) >= C(n),  C(n) = sum_k f(k) C(n - k),  C(0) = 1,
whose growth rate is the root x of sum_k f(k) x^(-k) = 1.  Certificate: sum_(k <= K) f(k) (2/q)^k > 1  =>  growth > q/2.
Exact integer arithmetic (scale S = 2 q^t).  Generalised reference: an anchored piece [d, d + l) with 0 < l <= 1/2 (l = 1/2 is the full cell).  The relabelling lemma
applies to any set translated by an integer, so first returns to "the live set contains some [d, d + l)" starting from
[0, l) give S_open(n) >= S_l(n) >= C_l(n), with the same certificate.
usage: python3 -I -B renew494.py p q K OUT [l_num l_den]"""
import sys, time
from fractions import Fraction as F
def main(p, q, K, out, ln=1, ld=2):
    t0 = time.time()
    f = [0] * (K + 1); unfinished = [0] * (K + 1); S_all = [0] * (K + 1)
    sys.setrecursionlimit(10000)
    def cut(a, b, S):
        """intersect [a, b) with the windows [dS, dS + S/2); also report whether a piece contains an anchored [dS, dS + l S)"""
        res = []; full = False; h = S // 2; ell = S * ln // ld
        d = a // S
        while d * S < b:
            lo = max(a, d * S); hi = min(b, d * S + h)
            if lo < hi:
                res.append((lo, hi)); full |= (lo == d * S and hi - lo >= ell)
            d += 1
        return res, full
    def dfs(pieces, S, t):
        # pieces: live set at step t (scale S); not yet containing a full cell (t >= 1) or the start (t = 0)
        if t == K: return
        S2 = q * S
        for e in range(q):
            nxt = []; full = False
            for a, b in pieces:
                r, fl = cut(p * a - e * S, p * b - e * S, S2); nxt += r; full |= fl
            if not nxt: continue
            if full: f[t + 1] += 1; continue
            unfinished[t + 1] += 1
            dfs(nxt, S2, t + 1)
    S0 = 2 * ld; dfs([(0, S0 * ln // ld)], S0, 0)
    L = []; say = lambda s: (L.append(s), print(s, flush=True))
    say(f'p/q = {p}/{q}, w = 1/2, reference [d, d + {ln}/{ld}), depth K = {K}  ({time.time() - t0:.1f} s)')
    say('first returns f(k): ' + ' '.join(f'{k}:{f[k]}' for k in range(1, K + 1)))
    say('still unfinished U(k): ' + ' '.join(f'{k}:{unfinished[k]}' for k in range(1, K + 1)))
    cert = sum(F(f[k]) * F(2, q) ** k for k in range(1, K + 1))
    say(f'certificate sum f(k) (2/q)^k = {float(cert):.6f}  ({"> 1: open growth > q/2 PROVED" if cert > 1 else "<= 1: not enough"})  exact = {cert}')
    lo, hi = F(q, 2) if cert > 1 else F(1), F(p)
    g = lambda x: sum(F(f[k]) / x ** k for k in range(1, K + 1))
    lo = F(1); hi = F(p)
    for _ in range(60):
        mid = (lo + hi) / 2
        if g(mid) > 1: lo = mid
        else: hi = mid
    say(f'renewal growth lower bound lambda_* in [{float(lo):.6f}, {float(hi):.6f}]  (q/2 = {q / 2})')
    C = [1] + [0] * K
    for n in range(1, K + 1): C[n] = sum(f[k] * C[n - k] for k in range(1, n + 1))
    say('block-concatenation counts C(n) (a lower bound for S_open(n)): ' + ' '.join(map(str, C[1:])))
    open(out, 'w').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    a = sys.argv
    main(int(a[1]), int(a[2]), int(a[3]), a[4], *(int(x) for x in a[5:7]))
