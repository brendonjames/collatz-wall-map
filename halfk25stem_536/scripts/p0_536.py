"""Build 536 P0: is there a sound pruning bound that actually cuts?  Exact half-tube tree (464's rules, integers only):
  state (k, B) at step t, D_t = 2^(t+1); e = k mod 2; e = 1: dies iff 3B <= D, else B -> 3B - D; e = 0: B -> min(3B, D);
  k -> (3k + e)/2.  Seed: integer x, k = x, B = 1, t = 0.  Children of r: r + 2^a, topbit(r) < a <= T(r) - 1, whose state at
  step a is r's state with k += 3^a.  P(r) = T(r) - topbit(r) - 1 (post-top life).
Bounds tested on every (node r of weight w, s more bits), against the true best[s] = deepest T among descendants of weight w + s:
  CHAIN (sound, PROVED): best[s] <= T(r) + sum_{j=w+1}^{w+s} P*(j), P*(j) = max post-top life over the whole weight-j tree.
  PRED  (fitted): best[s] <= T(r) + G_fit(s), G_fit = max s-bit gain seen in the tree cut at weight K - 3.
For each we count false prunes (bound < truth) and bite = share of (node, s) whose bound is below H_max(w + s) + 1,
i.e. nodes a record hunt at weight w + s could skip.  Also prints per-weight rows for the engine regression, and the
free-path T of every weight-8 root (for the root-level test against the C engine's TASK lines, K = 13..16).
usage: python3 -I -B p0_536.py K OUT [ROOTS_OUT]"""
import sys, json
from collections import defaultdict
sys.setrecursionlimit(10000)
def walk(k, B, t):
    """run from state (k, B) at step t to death; return T and the list of states from step t on"""
    st = []
    while True:
        st.append((k, B)); D = 1 << (t + 1); e = k & 1
        if e and 3 * B <= D: return t + 1, st
        B = min(3 * B - (D if e else 0), D); k = (3 * k + e) >> 1; t += 1
def main(K, out, roots_out=None):
    cnt = defaultdict(int); nodes = defaultdict(int); H = defaultdict(int); Pst = defaultdict(int); roots = {}
    G = defaultdict(int); Gf = defaultdict(int); Kf = K - 3
    acc = defaultdict(int)
    def dfs(w, tb, k, B, t0, path, mode):
        """mode 1: census, P*, gains.  mode 2: score the bounds (needs P*, H, G_fit from mode 1).
        returns (best list, leaves at weight K, leaves walked under CHAIN pruning, under PRED pruning)"""
        T, st = walk(k, B, t0)
        if mode == 1:
            cnt[w] += 1; nodes[w] += max(0, T - 1 - tb); H[w] = max(H[w], T); Pst[w] = max(Pst[w], T - tb - 1)
            if w == 8: roots[' '.join(map(str, path))] = T
        best = [T] + [0] * (K - w); leaves = 1 if w == K else 0; wc = wp = leaves
        if mode == 2 and w < K:
            bc = T + sum(Pst[j] for j in range(w + 1, K + 1)); bp = T + Gf.get(K - w, 10 ** 9)
        if w < K:
            for a in range(tb + 1, T):
                kk, BB = st[a - t0]
                cb, cl, cwc, cwp = dfs(w + 1, a, kk + 3 ** a, BB, a, path + [a], mode)
                for s in range(1, K - w + 1): best[s] = max(best[s], cb[s - 1])
                leaves += cl; wc += cwc; wp += cwp
        if mode == 1:
            for s in range(1, K - w + 1):
                if best[s]:
                    G[s] = max(G[s], best[s] - T)
                    if w + s <= Kf: Gf[s] = max(Gf[s], best[s] - T)
        if mode == 2:
            for s in range(1, K - w + 1):
                if not best[s]: continue
                acc['tot'] += 1; b = T + sum(Pst[j] for j in range(w + 1, w + s + 1))
                acc['fpC'] += b < best[s]; acc['biteC'] += b < H[w + s] + 1
                if s in Gf:
                    acc['tot2'] += 1; b2 = T + Gf[s]; acc['fpP'] += b2 < best[s]; acc['biteP'] += b2 < H[w + s] + 1
            if w < K:
                # record hunt at weight K: skip this subtree if its bound cannot beat H_max(K)
                if bc <= H[K]: wc = 0
                if bp <= H[K]:
                    if best[K - w] > bp: acc['missP'] += 1
                    wp = 0
        return best, leaves, wc, wp
    dfs(1, 0, 1, 1, 0, [0], 1)
    _, leavesK, wc, wp = dfs(1, 0, 1, 1, 0, [0], 2)
    L = []; say = lambda s: (L.append(s), print(s, flush=True))
    say(f'exact tree to weight {K} (integers only)')
    for w in sorted(cnt): say(f'w {w} ints {cnt[w]} nodes {nodes[w]} H {H[w]} Pstar {Pst[w]}')
    say(f'CHAIN bound T(r) + sum P*(j): (node, s) pairs {acc["tot"]}; false prunes {acc["fpC"]}; bite (bound <= H_max(w+s)) {acc["biteC"]} ({acc["biteC"] / acc["tot"]:.4f})')
    say(f'PRED bound T(r) + G_fit(s), G_fit from the weight-{Kf} tree: pairs {acc["tot2"]}; false prunes {acc["fpP"]}; bite {acc["biteP"]} ({acc["biteP"] / acc["tot2"]:.4f})')
    say(f'record hunt at weight {K} (skip a subtree whose bound <= H_max({K}) = {H[K]}): CHAIN walks {wc} of {leavesK} leaves ({wc / leavesK:.4f}); '
        f'PRED walks {wp} ({wp / leavesK:.4f}) and its skipped subtrees hide a deeper leaf {acc["missP"]} times')
    say('true max s-bit gain G(s): ' + ', '.join(f'{s}:{G[s]}' for s in sorted(G)))
    say('chain allowance sum P*(j) from weight 8, s = 1..' + str(K - 8) + ': ' + ', '.join(f'{s}:{sum(Pst[j] for j in range(9, 9 + s))}' for s in range(1, K - 7)))
    open(out, 'w').write('\n'.join(L) + '\n')
    if roots_out: json.dump({'roots': roots, 'G': {str(s): G[s] for s in G}, 'Pstar': {str(w): Pst[w] for w in Pst}, 'H': {str(w): H[w] for w in H}}, open(roots_out, 'w'))
if __name__ == '__main__':
    main(int(sys.argv[1]), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
