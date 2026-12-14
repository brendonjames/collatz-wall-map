#!/usr/bin/env python3
"""Build 387 P0 + controls in pure Python (independent of the C engine).
Cell rules are imported from 334's champ334.run (the reference big-integer stepper): T(k0) = cell depth (step of death),
legal digits = T - 1.  usage: p0_387.py OUT KBRUTE"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "/mnt/project-files/halftube334/scripts")
from champ334 import run
from math import comb

def T(k, closed=0): return run(k, closed)[0]

def trace(k0):
    A, B, t, k, out = 0, 1, 0, k0, []
    while True:
        D = 1 << (t + 1); e = k & 1
        A2, B2 = max(3 * A - e * D, 0), min(3 * B - e * D, D)
        out.append(f"t={t}: k={k} eps={e} [{A}/{D}, {B}/{D}) -> [{A2}/{2*D}, {B2}/{2*D})")
        k = (3 * k + e) // 2; t += 1; A, B = A2, B2
        if A >= B: out.append(f"dead at step {t}"); return out

def residue_tree(K, closed):
    """355-style residue tree, every node checked from scratch: node (r, m) alive iff T(r) > m, r odd, r < 2^m.
    Root (1, 1); children (r, m+1) and (r + 2^m, m+1), the second only if popcount < K."""
    nodes = {}; H = {}; champ = {}; smin = {}
    stack = [(1, 1)]
    cache = {}
    def TT(r):
        if r not in cache: cache[r] = T(r, closed)
        return cache[r]
    if TT(1) <= 1: return nodes, H, champ, smin
    while stack:
        r, m = stack.pop(); w = bin(r).count("1")
        nodes[w] = nodes.get(w, 0) + 1
        if m not in smin or (w, r) < smin[m]: smin[m] = (w, r)
        t = TT(r)
        if t > H.get(w, 0) or (t == H.get(w, 0) and r < champ[w]): H[w] = t; champ[w] = r
        for c in (r, r + (1 << m)):
            if c != r and w >= K: continue
            if TT(c) > m + 1: stack.append((c, m + 1))
    # integers whose deepest node is shallower than their own depth record: H from nodes covers T(r) > m >= topbit+1
    return nodes, H, champ, smin

def main(out, KB):
    w = out.write
    w("== P0.1 hand proofs, half-open [0, 1/2)\n")
    for k in (1, 3, 5, 9):
        w(f"k0 = {k}:\n" + "".join("   " + l + "\n" for l in trace(k)))
    w(f"cell depth T (legal digits = T - 1): 1 -> {T(1)}, 3 -> {T(3)}, 5 -> {T(5)}, 9 -> {T(9)}\n")
    bad = [a for a in range(4, 301) if T(1 + (1 << a)) != T(1)]
    w(f"k0 = 1 + 2^a for a = 4..300: T = T(1) = {T(1)} except at {bad}  (flip lemma: k0 = 1 mod 16, same first 4 steps)\n")
    w("closed [0, 1/2]:\n")
    for k in (1, 3, 5, 9): w(f"   T_closed({k}) = {T(k, 1)}\n")
    badc = [a for a in range(5, 301) if T(1 + (1 << a), 1) != T(1, 1)]
    w(f"   1 + 2^a, a = {T(1,1)}..300: T_closed = T_closed(1) = {T(1, 1)} except at {[a for a in range(T(1,1), 301) if T(1 + (1 << a), 1) != T(1, 1)]}\n")
    w(f"   1 + 2^a for a < {T(1,1)}: {[(a, 1 + (1 << a), T(1 + (1 << a), 1)) for a in range(1, T(1, 1))]}\n")

    w("\n== P0.2 even starts: T(2^B u) = B + T(3^B u) (first B digits are 0 and keep the whole cell)\n")
    bad = 0
    for B in range(0, 60):
        for u in (1, 3, 5, 9, 265):
            if T((1 << B) * u) != B + T(3 ** B * u): bad += 1
    w(f"B = 0..59, u in {{1, 3, 5, 9, 265}}: failures {bad}\n")
    # max over B of T(3^B), using 3^B mod 2^R (exact as long as T < R)
    R = 256; M = 1 << R; x = 1; best = 0; recs = []
    for B in range(0, 1_000_001):
        t = T(x)
        if t >= R - 2: raise RuntimeError("raise R")
        if t > best: best = t; recs.append((B, t))
        x = (x * 3) % M
    w(f"records of T(3^B) for B <= 10^6 (exact via 3^B mod 2^{R}): {recs}\n")
    w(f"so T(2^B) - B = T(3^B) <= {best} for every B <= 10^6; weight of 3^B grows like 0.79 B\n")
    import math
    w("log growth check: record T vs log_(4/3) B: " + ", ".join(f"B={b}: T={t}, log_4/3(B+1)={math.log(b + 1) / math.log(4 / 3):.1f}" for b, t in recs[-6:]) + "\n")

    w(f"\n== independent Python residue tree, K <= {KB} (every node re-checked from scratch with champ334.run)\n")
    for closed in (0, 1):
        nodes, H, champ, smin = residue_tree(KB, closed)
        w(f"closed={closed}: nodes by weight {dict(sorted(nodes.items()))}\n")
        w(f"   H (cell depth) by weight {dict(sorted(H.items()))}\n")
        w(f"   least champions by weight {dict(sorted(champ.items()))}\n")
        steps = []; prev = None
        for m in sorted(smin):
            if smin[m][0] != prev: steps.append((m, smin[m][0], smin[m][1])); prev = smin[m][0]
        w(f"   s_min^odd(m) first reaches (m, s, least minimizer): {steps}\n")
        w(f"   deepest node m = {max(smin)}\n")

    w("\n== brute force over ALL odd integers below 2^N with popcount <= 4 (N = 64), half-open\n")
    N = 64; best = {}
    import itertools
    for K in range(1, 5):
        for pos in itertools.combinations(range(1, N), K - 1):
            k = 1 + sum(1 << p for p in pos); t = T(k)
            if t > best.get(K, (0, 0))[0] or (t == best[K][0] and k < best[K][1]): best[K] = (t, k)
    w(f"   integers checked: {sum(comb(N - 1, K - 1) for K in range(1, 5))}; best (T, least k) by exact popcount: {best}\n")

    w("\n== C2 control: the critical odd relay u -> (3u + sigma)/2 keeps EVERY odd u odd forever\n")
    def relay_len(u, cap):
        n = 0
        while n < cap and u % 2 == 1:
            s = -1 if u % 4 == 1 else 1; u = (3 * u + s) // 2; n += 1
        return n
    CAP = 200
    w(f"   weight-2 integers 1 + 2^a, a = 1..199, reaching the depth cap {CAP}: {sum(1 for a in range(1, 200) if relay_len(1 + (1 << a), CAP) == CAP)} of 199; "
      f"u0 = 3: {relay_len(3, CAP)} steps (cap)\n")
    w("   the same weight-capped tree is infinite here: the induction 'a < T(parent)' has no finite T to stop it.\n")

if __name__ == "__main__":
    main(open(sys.argv[1], "w"), int(sys.argv[2]))
