"""Build 494 route 1 + the births question: full exact enumeration of the open tube at w = 1/2 from [0, 1/2).
For every depth n: S_open(n), total live length (must equal (p/2)^n / 2 exactly), total pieces, max pieces of one word,
max |U_w| against the trivial ceiling (p/q)^n / 2, and left ends sitting exactly on a half-integer (the only way a closed
point can be born at w = 1/2: right ends never touch, see build494.md).  Optional width w = wn/wd (default 1/2); the half-integer column is only meaningful at w = 1/2.
usage: pieces494.py p q N OUT [wn wd]"""
import sys
from fractions import Fraction as F
def main(p, q, N, out, wn=1, wd=2):
    S = [0] * (N + 1); tot_len = [0] * (N + 1); tot_pc = [0] * (N + 1); max_pc = [0] * (N + 1); max_len = [0] * (N + 1)
    half_hits = [0] * (N + 1); scale = [wd * q ** t for t in range(N + 1)]
    from collections import Counter
    pc_hist = [Counter() for _ in range(N + 1)]
    def dfs(pieces, Sc, t):
        S[t] += 1; L = sum(b - a for a, b in pieces); tot_len[t] += L; tot_pc[t] += len(pieces)
        max_pc[t] = max(max_pc[t], len(pieces)); max_len[t] = max(max_len[t], L); pc_hist[t][len(pieces)] += 1
        if t == N: return
        S2 = q * Sc; h = S2 * wn // wd
        for e in range(q):
            nxt = []
            for a, b in pieces:
                A, B = p * a - e * Sc, p * b - e * Sc
                if A % S2 == h: half_hits[t + 1] += 1        # a left end lands exactly on d + 1/2
                d = A // S2
                while d * S2 < B:
                    lo = max(A, d * S2); hi = min(B, d * S2 + h)
                    if lo < hi: nxt.append((lo, hi))
                    d += 1
            if nxt: dfs(nxt, S2, t + 1)
    dfs([(0, wn)], wd, 0)
    L = []; say = lambda s: (L.append(s), print(s, flush=True))
    say(f'p/q = {p}/{q}, open tube w = {wn}/{wd} from [0, {wn}/{wd}), exact to n = {N}')
    say(' n  S_open        growth  avg pieces  max pieces  max|U_w|/((p/q)^n w)  total length = (p w)^n... (w = 1/2 only)  half-integer hits per word  pieces histogram')
    for n in range(N + 1):
        tl = F(tot_len[n], scale[n]); ml = F(max_len[n], scale[n])
        ok = (tl == F(p, 2) ** n / 2) if (wn, wd) == (1, 2) else '-'
        g = S[n] / S[n - 1] if n else 0
        say(f'{n:2d}  {S[n]:12d}  {g:6.4f}  {tot_pc[n] / S[n]:9.4f}  {max_pc[n]:9d}  {float(ml / (F(p, q) ** n * F(wn, wd))):10.6f}  {ok}  {half_hits[n] / S[n - 1] if n else 0:.4f}  {dict(sorted(pc_hist[n].items()))}')
    open(out, 'w').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    a = sys.argv
    main(int(a[1]), int(a[2]), int(a[3]), a[4], *(int(x) for x in a[5:7]))
