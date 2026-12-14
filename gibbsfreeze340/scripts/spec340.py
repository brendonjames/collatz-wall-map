"""Build 340: the exact weight-depth spectrum N_m(w) from Build 319's tree files, plus loaders for full histograms.
tree_K.txt 'count' line = #{nodes at depth m with S2(r_W) <= K}, m = 0..M(K).  N_m(w) = count_w(m) - count_(w-1)(m).
Weights below the smallest K file come from the full histograms (they only touch depths m <= 2)."""
import os
D319 = '/mnt/project-files/pingpongtree319/raw/'
def tree_counts(prefix, K):
    for line in open(D319 + f'{prefix}_K{K}.txt'):
        if line.startswith('count '): return [int(x) for x in line.split()[1:]]
def load_hist(path):
    """returns dict m -> dict w -> count (summed over coins)"""
    H = {}
    for line in open(path):
        m, w, c, n = map(int, line.split()); H.setdefault(m, {}); H[m][w] = H[m].get(w, 0) + n
    return H
def spectrum(prefix, Kmax, Hsmall):
    """N[m][w] for w <= Kmax, every depth the K = Kmax tree reaches.  Hsmall: a full histogram for small m (to seed w < 2)."""
    cnt = {K: tree_counts(prefix, K) for K in range(2, Kmax + 1)}
    Mmax = len(cnt[Kmax]) - 1
    # count_1 and count_0 from the full histogram (s_min(m) >= 2 beyond the histogram's first levels)
    def low(K, m):
        if m in Hsmall: return sum(v for w, v in Hsmall[m].items() if w <= K)
        return 0
    N = []
    for m in range(Mmax + 1):
        row = []
        for w in range(Kmax + 1):
            cw = (cnt[w][m] if m < len(cnt[w]) else 0) if w >= 2 else low(w, m)
            cw1 = 0 if w == 0 else ((cnt[w - 1][m] if m < len(cnt[w - 1]) else 0) if w - 1 >= 2 else low(w - 1, m))
            row.append(cw - cw1)
        N.append(row)
    return N
