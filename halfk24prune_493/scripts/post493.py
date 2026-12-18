"""Build 493 E1: what any remaining-bit pruning bound U would have to absorb.
Exact tree (same dynamics as p0birth493.py) to weight K.  For every integer r of weight w we record T(r), topbit(r) and the
post-top life P(r) = T(r) - topbit(r) - 1 (steps survived after the last bit); and for every node the one-bit gain
D1(r) = max over children of T(child) - T(r).  A sound bound must satisfy U(1) >= max D1 at every weight it is used on.
Also tests the candidate bound 'U(s) = s * c' fitted at small K against every node of the deeper tree (false prunes counted).
usage: python3 -I -B post493.py K OUT"""
import sys
from fractions import Fraction as Fr
from collections import defaultdict
def step(x, e):
    if e: return (3 * x - 1) / 2 if 3 * x > 1 else None
    return min(3 * x, Fr(1)) / 2
def main(K, out):
    L = []; say = lambda s: (L.append(s), print(s, flush=True))
    Pmax = defaultdict(int); Tmax = defaultdict(int); D1max = defaultdict(int); cnt = defaultdict(int)
    rec = []          # (w, T, best T of any descendant with s more bits) for s = 1..K-w
    def walk(k, x, t0):
        t = t0; st = {}
        while True:
            st[t] = (k, x); e = k & 1; nx = step(x, e)
            if nx is None: return t + 1, st
            x = nx; k = (3 * k + e) // 2; t += 1
    def dfs(w, tb, k0, x0, t0):
        T, st = walk(k0, x0, t0)
        cnt[w] += 1; Tmax[w] = max(Tmax[w], T); Pmax[w] = max(Pmax[w], T - tb - 1)
        best = [T] * (K - w + 1)          # best[s] = deepest T using <= s more bits
        for m in range(tb + 1, T):
            if w >= K: break
            k, x = st[m]; kc = k + 3 ** m; e = kc & 1; nx = step(x, e)
            if nx is None:
                cb = [m + 1] * (K - w)           # the child dies at step m: T = m + 1, no grandchildren
            else:
                cb = dfs(w + 1, m, (3 * kc + e) // 2, nx, m + 1)
            for s in range(1, K - w + 1): best[s] = max(best[s], cb[s - 1])
        if w < K: D1max[w] = max(D1max[w], best[1] - T)
        rec.append((w, T, best))
        return best
    dfs(1, 0, 1, Fr(1, 2), 0)
    say(f'exact tree to weight {K}: integers per weight ' + ', '.join(f'{w}:{cnt[w]}' for w in sorted(cnt)))
    say('H_max(w): ' + ', '.join(f'{w}:{Tmax[w]}' for w in sorted(Tmax)))
    say('max post-top life P(w) = max (T - topbit - 1): ' + ', '.join(f'{w}:{Pmax[w]}' for w in sorted(Pmax)))
    say('max one-bit gain D1(w) = max over weight-w integers of (best child T - own T): ' + ', '.join(f'{w}:{D1max[w]}' for w in sorted(D1max)))
    G = defaultdict(int)
    for w, T, best in rec:
        for s in range(1, len(best)): G[s] = max(G[s], best[s] - T)
    say('max s-bit gain G(s) over all nodes: ' + ', '.join(f'{s}:{G[s]}' for s in sorted(G)))
    # candidate: fit U(s) = G_small(s) from the tree cut at K - 3, then test on all nodes of this tree
    Ks = K - 3; Gs = defaultdict(int)
    for w, T, best in rec:
        for s in range(1, min(len(best), Ks - w + 1)): Gs[s] = max(Gs[s], best[s] - T)
    false = sum(1 for w, T, best in rec for s in range(1, len(best)) if s in Gs and best[s] - T > Gs[s])
    say(f'candidate U(s) = max gain seen in the weight-{Ks} tree; applied to every (node, s) of the weight-{K} tree: false prunes {false}')
    open(out, 'w').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    main(int(sys.argv[1]), sys.argv[2])
