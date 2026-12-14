#!/usr/bin/env python3
"""Build 388 E1 analysis: benchmark vs 387's exact H_max(K <= 22), slopes, width law, witness certification.

usage: python3 -I analyze388.py RAWDIR OUT
Reads RAWDIR/E1_W*.txt (score T) and RAWDIR/E1s_W*.txt (score slack).
Certification of every witness at every K: popcount = K, odd, and the cell depth recomputed by 334's independent
engine (halftube334/scripts/champ334.py run(k0, closed=False)) equals the claimed L.  For K <= 40 a third, cell-free
check: the tail-sum rule (digit legal iff every tail sum a_t = sum_{j>=t} d_j 2^(n-1-j) obeys 2 a_t < 3^(n-t)).
"""
import sys, os, glob, math, importlib.util
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("champ334", "/mnt/project-files/halftube334/scripts/champ334.py")
champ334 = importlib.util.module_from_spec(spec); spec.loader.exec_module(champ334)

EXACT = [4, 10, 22, 36, 47, 66, 74, 86, 96, 114, 117, 127, 134, 150, 165, 172, 187, 203, 218, 222, 233, 253]

def load(fn):
    rows = {}
    for line in open(fn):
        p = line.split()
        if not p or not p[0].isdigit(): continue
        K, L = int(p[0]), int(p[1]); bits = list(map(int, p[4:]))
        rows[K] = (L, sum(1 << b for b in bits))
    return rows

def tailsum_depth(x, cap=100000):
    """legal-digit count of the integer x by the tail-sum rule (no cells); returns T = legal digits + 1"""
    k = x; A = []
    for n in range(cap):
        d = k & 1; k = (3 * k + d) >> 1
        A = [3 * a + d * (1 << (n - t)) for t, a in enumerate(A)] + [d]
        if d and not all(2 * a < 3 ** (n + 1 - t) for t, a in enumerate(A)): return n + 1
    return None

def lsq(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs); sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return sxy / sxx, my - sxy / sxx * mx

def main():
    D, OUT = sys.argv[1], sys.argv[2]; o = open(OUT, "w"); w = o.write
    files = sorted(glob.glob(os.path.join(D, "E1_W*.txt")), key=lambda f: int(f.split("_W")[1].split(".")[0]))
    sfiles = sorted(glob.glob(os.path.join(D, "E1s_W*.txt")), key=lambda f: int(f.split("_W")[1].split(".")[0]))
    data = {("T", int(f.split("_W")[1].split(".")[0])): load(f) for f in files}
    data.update({("slack", int(f.split("_W")[1].split(".")[0])): load(f) for f in sfiles})
    keys = sorted(data, key=lambda k: (k[0] != "T", k[1]))
    # ---- benchmark
    w("== E1.1 benchmark against 387's exhaustive H_max(K), K = 1..22 (beam L / exact)\n")
    w(f"{'K':>3} {'exact':>6} " + " ".join(f"{s[0][0]}{s[1]:>6}" for s in keys) + "\n")
    for K in range(1, 23):
        w(f"{K:>3} {EXACT[K-1]:>6} " + " ".join(f"{data[s][K][0]:>7}" for s in keys) + "\n")
    for s in keys:
        hit = sum(data[s][K][0] == EXACT[K - 1] for K in range(1, 23)); gap = max(EXACT[K - 1] - data[s][K][0] for K in range(1, 23))
        w(f"{s[0]} W = {s[1]}: exact at {hit}/22 weights, worst shortfall {gap} steps\n")
    # ---- certification
    w("\n== E1.2 certification of every witness (popcount, odd, 334 engine depth; tail-sum rule for K <= 40)\n")
    allbad = 0; nck = 0; ntail = 0
    for s in keys:
        bad = 0
        for K, (L, x) in data[s].items():
            ok = (x & 1) == 1 and bin(x).count("1") == K and champ334.run(x, False)[0] == L
            nck += 1
            if K <= 40 and s in (("T", 1024),):
                ntail += 1; ok = ok and tailsum_depth(x) == L
            if not ok: bad += 1
        allbad += bad
        w(f"{s[0]} W = {s[1]}: {len(data[s])} witnesses, {bad} failures\n")
    w(f"total: {nck} witness certifications ({ntail} also by the tail-sum rule), {allbad} failures\n")
    # ---- best lower bound per K
    best = {K: max((data[s][K] for s in keys if K in data[s]), key=lambda t: (t[0], -t[1])) for K in range(1, 151)}
    w("\n== E1.3 best certified lower bound H_max(K) >= L_half(K), K = 1..150 (all widths and scores)\n")
    for K in range(1, 151, 10):
        w("  " + "  ".join(f"{k}:{best[k][0]}" for k in range(K, min(K + 10, 151))) + "\n")
    xs = list(range(30, 151)); ys = [best[k][0] for k in xs]
    sl, ic = lsq(xs, ys)
    w(f"slope of best L_half over K = 30..150: {sl:.3f} steps per bit (intercept {ic:.1f})\n")
    w("witnesses at K = 50, 100, 150 (bit positions):\n")
    for K in (50, 100, 150):
        L, x = best[K]; w(f"  K = {K}: L = {L}, bits = {[i for i in range(x.bit_length()) if x >> i & 1]}\n")
    # ---- slopes vs width
    cstar = 0.083687
    w(f"\n== E1.4 slope vs beam width (least squares over K = 30..150 and 75..150); coin-model edge 1/c* = {1 / cstar:.3f}\n")
    rows = []
    for s in keys:
        d = data[s]
        if 150 not in d: continue
        s1, _ = lsq(list(range(30, 151)), [d[k][0] for k in range(30, 151)])
        s2, _ = lsq(list(range(75, 151)), [d[k][0] for k in range(75, 151)])
        w(f"{s[0]:>5} W = {s[1]:>6}: slope30 {s1:.3f}  slope75 {s2:.3f}  L(150) = {d[150][0]}\n")
        if s[0] == "T": rows.append((s[1], s1))
    if len(rows) >= 3:
        xs = [1 / math.log(W) ** 2 for W, _ in rows]; ys = [v for _, v in rows]
        b, a = lsq(xs, ys)
        w(f"fit slope30(W) = v_inf - C/(ln W)^2: v_inf = {a:.3f}, C = {-b:.2f}  (HEURISTIC extrapolation; coin edge {1 / cstar:.3f})\n")
    o.close()
main()
