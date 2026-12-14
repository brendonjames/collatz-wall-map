#!/usr/bin/env python3
"""Build 387 E1/E2 analysis of a sparsehalf387 output file: per-K tables, champion re-verification in exact big ints
(champ334.run), s_min^odd(m), coin-model constants vs the measured free/paid survival.  usage: analyze387.py IN OUT closed"""
import sys, re, math
sys.dont_write_bytecode = True
sys.path.insert(0, "/mnt/project-files/halftube334/scripts")
from champ334 import run

def H2(c): return 0.0 if c in (0, 1) else -c * math.log2(c) - (1 - c) * math.log2(1 - c)
def root_small(f, lo=1e-9, hi=0.5):
    # smallest c in (0, hi) with f(c) = 0, f(lo) < 0 assumed; bisection on a sign change found by scanning
    xs = [lo + (hi - lo) * i / 20000 for i in range(20001)]
    for a, b in zip(xs, xs[1:]):
        if f(a) < 0 <= f(b):
            for _ in range(200):
                mdl = (a + b) / 2
                if f(mdl) < 0: a = mdl
                else: b = mdl
            return (a + b) / 2
    return None

def main(inp, out, closed):
    w = out.write; txt = open(inp).read().split("\n")
    rows = {}; hist = {}; smin = []; sarg = []
    for line in txt:
        if line.startswith("w "):
            p = line.split(); W = int(p[1])
            i = p.index("champ_bits"); j = p.index("|")
            bits = list(map(int, p[i + 1:j]))
            d = dict(zip(p[j + 1::2], map(int, p[j + 2::2])))
            rows[W] = dict(ints=int(p[3]), nodes=int(p[5]), H=int(p[7]), bits=bits, **d)
        elif line.startswith("hist w"):
            p = line.split(); hist[int(p[2].rstrip(":"))] = list(map(int, p[3:]))
        elif line.startswith("smin"):
            smin = list(map(int, line.split()[1:]))
        elif line.startswith("sarg"):
            p = line.split(); sarg.append((int(p[2]), int(p[4]), list(map(int, p[6:]))))
        elif line.startswith("wall"): w(line + "\n")
    Kt = max(rows)
    w(f"== E1 per-weight table (closed = {closed}), K <= {Kt}\n")
    w(" K | odd ints of weight K visited | nodes of weight K | |T_<=K| | R(K) | H(K) exact weight | H_max(K) | legal digits | K/H_max | H_max increment | champion bits\n")
    cum = 0; prevcum = None; Hmax = 0; prevH = 0; Hm = {}
    for K in sorted(rows):
        r = rows[K]; cum += r["nodes"]; Hmax = max(Hmax, r["H"]); Hm[K] = Hmax
        R = cum / prevcum if prevcum else float("nan")
        w(f"{K:2d} | {r['ints']:>14,} | {r['nodes']:>15,} | {cum:>15,} | {R:6.3f} | {r['H']:4d} | {Hmax:4d} | {Hmax - 1:4d} | {K / Hmax:.4f} | {Hmax - prevH:+3d} | {r['bits']}\n")
        prevcum = cum; prevH = Hmax
    w("\n== coin-model comparison: expected weight-K nodes at depth m = C(m-1, K-1)(3/4)^m, total 3^K;\n"
      "   m_model(K) = last depth where that expectation is >= 1\n")
    for K in sorted(rows):
        mm = max([m for m in range(1, 600) if math.comb(m - 1, K - 1) * 0.75 ** m >= 1] or [0])
        w(f"  K={K:2d}: nodes / 3^K = {rows[K]['nodes'] / 3 ** K:.4f}; H(K) - 1 = {rows[K]['H'] - 1} vs m_model = {mm}\n")
    w("\n== exact big-integer re-verification of every champion (champ334.run, independent of the C limbs)\n")
    bad = 0
    for K in sorted(rows):
        k0 = sum(1 << b for b in rows[K]["bits"]); t = run(k0, closed)[0]
        ok = (t == rows[K]["H"]) and bin(k0).count("1") == K
        bad += not ok
        if K >= Kt - 3 or not ok: w(f"  K={K}: k0 = {k0} ({k0.bit_length()} bits), T = {t}, engine {rows[K]['H']}: {'ok' if ok else 'MISMATCH'}\n")
    w(f"  champions verified: {len(rows) - bad} of {len(rows)}\n")
    w("\n== s_min^odd(m): first depth m at which the minimum odd weight reaches s (exact for every m < H_max(K_top))\n")
    for m, s, bits in sarg:
        k0 = sum(1 << b for b in bits)
        w(f"  m = {m:3d}: s = {s:2d}, least minimizer {k0 if k0 < 10**30 else 'bits ' + str(bits)}\n")
    firsts = [(s, m) for m, s, _ in sarg]
    w("  increments in m between successive s: " + ", ".join(f"{b[1] - a[1]}" for a, b in zip(firsts, firsts[1:])) + "\n")
    # linear fit of first-reach depth vs s over the upper half
    import numpy as np
    S = np.array([s for s, m in firsts]); M = np.array([m for s, m in firsts])
    sel = S >= max(3, S.max() // 2)
    sl, ic = np.polyfit(S[sel], M[sel], 1)
    w(f"  least-squares slope of first-reach depth vs s over s = {S[sel].min()}..{S.max()}: {sl:.3f} steps per unit weight\n")
    ls, lic = np.polyfit(np.log2(M[1:]), S[1:], 1)
    w(f"  (for comparison: fit s ~ a log2 m + b gives a = {ls:.3f}; linear fit residual vs log fit residual below)\n")
    lin_res = float(np.sqrt(np.mean((np.polyval(np.polyfit(S[1:], M[1:], 1), S[1:]) - M[1:]) ** 2)))
    log_res = float(np.sqrt(np.mean((np.polyval(np.polyfit(S[1:], np.log2(M[1:]), 1), S[1:]) - np.log2(M[1:])) ** 2)))
    w(f"  rms residual: m linear in s: {lin_res:.2f} steps; log2 m linear in s: {log_res:.3f} (in log2 units = x{2 ** log_res:.2f} in m)\n")

    w("\n== E2 coin model vs the true tree\n")
    c_ind = root_small(lambda c: H2(c) + math.log2(3 / 4))
    w(f"independent coins: G(x) = (3/4)(1 + x): pole x* = 1/3 (1/x* = 3.000); G(0) = 3/4; "
      f"weight-K paths at depth m ~ C(m, K)(3/4)^m: linear price c* = {c_ind:.6f} bits/step = {1 / c_ind:.4f} steps/bit\n")
    w(" w | p(free child digit 0) | s_free = P(free child alive) | s_paid = P(paid child alive) | pole (1 - s_free)/s_paid | 1/pole | biased c* | steps/bit\n")
    for K in sorted(rows):
        r = rows[K]
        if r["free_total"] == 0 or r["paid_total"] == 0: continue
        p0 = r["free_zero"] / r["free_total"]; sf = r["free_alive"] / r["free_total"]; sp = r["paid_alive"] / r["paid_total"]
        pole = (1 - sf) / sp
        cb = root_small(lambda c: H2(c) + (1 - c) * math.log2(sf) + c * math.log2(sp))
        w(f"{K:2d} | {p0:.4f} | {sf:.4f} | {sp:.4f} | {pole:.4f} | {1 / pole:.3f} | {cb if cb is None else f'{cb:.5f}'} | {'' if cb is None else f'{1 / cb:.3f}'}\n")
    w("Z_m(rho) growth per step in the biased model: s_free + rho s_paid (independent: (3/4)(1 + rho)); rho = 1/4 and 1/3 at the top weight:\n")
    r = rows[Kt - 1]; sf = r["free_alive"] / r["free_total"]; sp = r["paid_alive"] / r["paid_total"]
    for rho in (1 / 2, 1 / 3, 1 / 4, 1 / 8):
        w(f"   rho = {rho:.4f}: biased {sf + rho * sp:.4f}, independent {0.75 * (1 + rho):.4f}\n")
    w("\n== depth histograms by weight (cell depth T: count), top weight\n")
    hK = hist.get(Kt, [])
    w("  " + ", ".join(f"{t}: {c}" for t, c in enumerate(hK) if c) + "\n")

if __name__ == "__main__":
    main(sys.argv[1], open(sys.argv[2], "w"), int(sys.argv[3]))
