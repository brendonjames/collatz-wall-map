#!/usr/bin/env python3
"""Build 388 P0.2: why small-weight node pools are 'hot' (digit 1 legal more often), and the large-deviation view.

usage: python3 -I weightpools388.py COUNTS_FILE OUT
Part A: enumerate every node (r, m) of weight K <= 8 (exact integer DFS, half-open cells) and pool, by weight:
  alpha (share where digit 1 is legal), the share of 1 digits in the prefix word, the mean cell height x = B/D,
  and alpha split by whether the previous digit was 0 or 1.
Part B: the weight profile at depth m against the independent-bit profile N_ind[m][w] = C(m-1, w-1) (3/4)^(m-1).
"""
import sys, math
from fractions import Fraction as F

def nodes_of_weight(KMAX):
    """yield (K, m, one_legal, ones_in_prefix, x, prev_digit) for every node of weight <= KMAX."""
    out = []
    # stack entries: integer r with weight K, state at step = topbit+1 ... we just run each integer from scratch
    def life(r):
        k, B, t, ones, prev = r, 1, 0, 0, None
        rec = []
        while True:
            D = 1 << (t + 1); e = k & 1
            if t >= r.bit_length():          # node (r, m = t): alive after t steps, r < 2^t
                rec.append((t, 3 * B > D, ones, F(B, D), prev))
            if e and 3 * B <= D: return t + 1, rec
            B = min(3 * B - e * D, D); k = (3 * k + e) // 2; t += 1; ones += e; prev = e
    frontier = [1]
    for K in range(1, KMAX + 1):
        nxt = []
        for r in frontier:
            T, rec = life(r)
            for (m, one, ones, x, prev) in rec: out.append((K, m, one, ones, x, prev))
            for a in range(r.bit_length(), T):     # children p + 2^a, a in [topbit+1, T-1]
                nxt.append(r + (1 << a))
        frontier = nxt
    return out

def main():
    fn, outp = sys.argv[1], sys.argv[2]; o = open(outp, "w"); w = o.write
    KM = 8
    allnodes = nodes_of_weight(KM)
    w(f"== A. node pools by weight (exact DFS over all odd integers of weight <= {KM})\n")
    w(f"{'K':>3} {'nodes':>7} {'alpha':>7} {'1-share':>8} {'mean x':>8} {'a|prev0':>8} {'a|prev1':>8}\n")
    for K in range(1, KM + 1):
        P = [t for t in allnodes if t[0] == K]
        n = len(P); al = sum(t[2] for t in P) / n
        sh = sum(t[3] / t[1] for t in P) / n; mx = float(sum(t[4] for t in P) / n)
        p0 = [t for t in P if t[5] == 0]; p1 = [t for t in P if t[5] == 1]
        a0 = sum(t[2] for t in p0) / len(p0) if p0 else float('nan'); a1 = sum(t[2] for t in p1) / len(p1) if p1 else float('nan')
        w(f"{K:>3} {n:>7} {al:>7.4f} {sh:>8.4f} {mx:>8.4f} {a0:>8.4f} {a1:>8.4f}\n")
    # B. profile vs independent bits
    N = {}
    for line in open(fn):
        if line.startswith("N "):
            _, m, ww, a, b, c = line.split(); N.setdefault(int(m), {})[int(ww)] = int(a) + int(b) + int(c)
    w("\n== B. weight profile at depth m: N[m][w] / N_ind[m][w],  N_ind = C(m-1, w-1) (3/4)^(m-1)  (independent bits, exact Z = rho (3(1+rho)/4)^(m-1))\n")
    for m in (20, 30, 40, 50, 60):
        if m not in N: continue
        row = []
        for ww in range(1, m + 1):
            if ww not in N[m]: continue
            ind = math.comb(m - 1, ww - 1) * 0.75 ** (m - 1)
            row.append(f"{ww}:{N[m][ww] / ind:.3g}")
        w(f"m = {m} (s_min {min(N[m])}; c* m = {m * 0.083687:.2f}): " + " ".join(row) + "\n")
    w("\n== C. frozen-edge prediction: if true growth h(c) equals the independent h(c) = H(c) + log(3/4) for c >= c* = 0.083687\n"
      "   (where h_ind(c*) = 0) and is -inf below, the rate is Lambda(rho) = indep (3/4)(1+rho) for rho >= c*/(1-c*) = %.5f,\n"
      "   and rho^c* below it (sum frozen on the sparse frontier).\n" % (0.083687 / (1 - 0.083687)))
    cs = 0.083687
    for rho in (0.5, 1 / 3, 0.25, 0.125, 0.0914, 1 / 16, 1 / 32, 1 / 64):
        pred = 0.75 * (1 + rho) if rho >= cs / (1 - cs) else rho ** cs
        M = max(N); lo = M - 20
        Za = sum(c * rho ** ww for ww, c in N[lo].items()); Zb = sum(c * rho ** ww for ww, c in N[M].items())
        w(f"rho = {rho:.5f}: predicted asymptotic rate {pred:.5f}; independent {0.75 * (1 + rho):.5f}; measured m {lo}..{M}: {(Zb / Za) ** (1 / 20):.5f}\n")
    o.close()
main()
