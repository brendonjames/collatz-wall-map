#!/usr/bin/env python3
"""Build 355: the binary-weight potential pulled onto the skew shift.

usage: python3 -I skewgibbs355.py MODE OUT     MODE in P0 E1 E1h CTRL
"""
import sys, math, random
from fractions import Fraction as F
import numpy as np
OUTF = None
def fl():
    if OUTF: OUTF.flush()
S2 = lambda n: bin(n).count("1")

# ------------------------------------------------------------------ machines
def relay_letter(z, mach):
    """B32: 3 mod 8 -> L (e=5), 7 mod 8 -> L' (e=9). B32P: 7 mod 8 uses -7 (positive ghost 7)."""
    r = z % 8
    if r == 3: return 0, (9 * z + 5) // 8
    if r == 7: return 1, (9 * z + (9 if mach == "B32" else -7)) // 8
    return None, None

def relay_tree(mach, M, rho_list, k_list, mstat):
    """level by level: nodes (r, z, s2, letters) with r < 8^m, z = R^m(r).
    returns Z_m(rho) for m <= M and, at depths in mstat, the context statistics for A_k."""
    nodes = []
    for r in (3, 7):
        a, z = relay_letter(r, mach); nodes.append((r, z, S2(r), (a,)))
    Z = {rho: [None, sum(rho ** s for _, _, s, _ in nodes)] for rho in rho_list}
    stats = {(rho, k): {} for rho in rho_list for k in k_list}
    P8, P9 = 8, 9
    for m in range(1, M):
        new = []
        for r, z, s, lets in nodes:
            c = (3 - z) % 4
            for t in (c, c + 4):
                zz = z + t * P9; a, z2 = relay_letter(zz, mach)
                new.append((r + t * P8, z2, s + S2(t), lets + (a,)))
                if m in mstat:
                    for rho in rho_list:
                        wgt = rho ** s; g = rho ** S2(t)
                        for k in k_list:
                            ctx = lets[-k:] if k else ()
                            d = stats[(rho, k)].setdefault(ctx, [0.0, [0.0, 0.0]])
                            d[1][a] += wgt * g
                    # node weight counted once per node (not per child)
            if m in mstat:
                for rho in rho_list:
                    for k in k_list:
                        ctx = lets[-k:] if k else ()
                        stats[(rho, k)][ctx][0] += rho ** s
        nodes = new; P8 *= 8; P9 *= 9
        for rho in rho_list: Z[rho].append(sum(rho ** s for _, _, s, _ in nodes))
    return Z, stats

def Ak_eig(stat, k):
    if k == 0:
        tot = sum(v[0] for v in stat.values()); g = sum(sum(v[1]) for v in stat.values())
        return g / tot, None
    idx = {}
    for ctx in stat: idx[ctx] = len(idx)
    n = 1 << k; A = np.zeros((n, n))
    code = lambda ctx: sum(b << i for i, b in enumerate(ctx))
    for ctx, (wt, g) in stat.items():
        if wt == 0: continue
        for a in (0, 1):
            nxt = ctx[1:] + (a,)
            A[code(ctx), code(nxt)] += g[a] / wt
    ev = np.linalg.eigvals(A); ev = sorted(ev, key=lambda z: -abs(z))
    return abs(ev[0]), (abs(ev[1]) / abs(ev[0]) if len(ev) > 1 and abs(ev[0]) > 0 else None)

# ------------------------------------------------------------------ P0
def ceil_inverse_word(word, n):
    """the 2-adic integer (mod 2^n) whose ceiling-ring word starts with `word` padded by zeros."""
    w = list(word) + [0] * (n - len(word)); x = 0
    for t in range(n - 1, -1, -1):
        M = 1 << (n - t)
        x = ((2 * x - w[t]) * pow(3, -1, M)) % M
    return x

def P0(out):
    w = out.write; rng = random.Random(355)
    w("== P0.1 ceiling ring: the bit b_m of T^-1(word) as a function of the skew word\n")
    n = 64
    a = ceil_inverse_word([1], n); b = ceil_inverse_word([0], n)
    w(f"T^-1(1 0^63) mod 2^64 = {a} ; equals -1/3 mod 2^64: {a == (-pow(3, -1, 1 << n)) % (1 << n)}\n")
    w(f"its bits b_0..b_63: {''.join(str((a >> i) & 1) for i in range(n))}\n")
    w(f"T^-1(0^64) = {b}: all bits 0. Bits that differ between the two at depth m: every even m (b_m = 1 at m = 0, 2, 4, ...)\n")
    # variation: for each m, over random contexts, does flipping eps_0 flip b_m?
    w("\n-- flipping the OLDEST skew digit eps_0 with the next m digits random: fraction of words where b_m changes\n")
    for m in (4, 8, 16, 32, 64, 128):
        cnt = 0; N = 2000
        for _ in range(N):
            wd = [rng.randrange(2) for _ in range(m + 1)]
            x1 = ceil_inverse_word(wd, m + 1); wd[0] ^= 1; x2 = ceil_inverse_word(wd, m + 1)
            cnt += ((x1 >> m) & 1) != ((x2 >> m) & 1)
        w(f"m = {m:3d}: {cnt / N:.4f}\n")
    w("no decay: the increment b_m keeps full dependence on a digit m steps in the past (var_m = |log rho| for every m).\n")
    fl()
    w("\n== P0.2 B_3,2 relay: flipping the oldest letter w_0 and keeping w_1..w_(m-1): does the coin c_m change?\n")
    for m in (4, 8, 12, 16, 24, 32):
        diff = 0; N = 1000
        for _ in range(N):
            let = [rng.randrange(2) for _ in range(m)]
            cs = []
            for flip in (0, 1):
                L = list(let); L[0] ^= flip
                # build the residue r < 8^m with these letters (two lifts per letter, choose the first with that letter)
                r = 3 if L[0] == 0 else 7; z = relay_letter(r, "B32")[1]; P8, P9 = 8, 9
                for t_ in range(1, m):
                    c = (3 - z) % 4
                    for tt in (c, c + 4):
                        a, z2 = relay_letter(z + tt * P9, "B32")
                        if a == L[t_]: r += tt * P8; z = z2; break
                    P8 *= 8; P9 *= 9
                cs.append((3 - z) % 4)
            diff += cs[0] != cs[1]
        w(f"m = {m:2d}: coin c_m differs in {diff / N:.3f} of words\n")
    w("no decay: the oldest letter keeps moving the current coin in about 45-48% of words at every depth, so the potential has infinite range on the skew shift.\n")

# ------------------------------------------------------------------ E1 relay
def E1(out):
    w = out.write
    M = 18; ks = list(range(0, 11)); rhos = [0.5, 0.25]
    for mach in ("B32", "B32P"):
        Z, st = relay_tree(mach, M, rhos, ks, mstat={14, 15, 16, 17})
        w(f"== {mach}: Z_m(rho) and step ratios, m = 1..{M}\n")
        for rho in rhos:
            zs = Z[rho]
            w(f"rho = {rho}: Z_m = " + ", ".join(f"{zs[m]:.4g}" for m in range(1, M + 1)) + "\n")
            w(f"   step ratios m = 10..{M - 1}: " + ", ".join(f"{zs[m + 1] / zs[m]:.4f}" for m in range(10, M)) + "\n")
        w(f"-- projected transfer matrices A_k (contexts = last k letters, statistics pooled over m = 14..17)\n")
        for rho in rhos:
            row = []
            for k in ks:
                lam, gap = Ak_eig(st[(rho, k)], k)
                lam_full = lam * (1 if k else 1)
                row.append(f"k={k}: {lam:.4f}" + (f" (|l2/l1| {gap:.3f})" if gap is not None else ""))
            w(f"rho = {rho}: " + "; ".join(row) + "\n")
        # context of the ghost suffix
        for rho in rhos:
            stt = st[(rho, 10)]
            ghost = tuple([1] * 10) if mach == "B32P" else tuple([0] * 10)
            if ghost in stt:
                wt, g = stt[ghost]; tot = sum(v[0] for v in stt.values())
                lab = "(L')^10" if mach == "B32P" else "L^10"
                w(f"rho = {rho}: weight share of the context {lab}: {wt / tot:.4f}; "
                  f"its local growth g_L + g_L' = {sum(g) / wt:.4f}\n")
        w("\n"); fl()
    w("k = 0 is (1 + rho) E[rho^S2(c)] pooled; 27/32 = 0.84375 at rho = 1/2 for a uniform coin.\n")

# ------------------------------------------------------------------ E1h half tube
def E1h(out):
    w = out.write; NM = 28
    states = [(0, 0, [])]; P = 1
    rhos = [1.0, 0.5, 1 / 3, 0.25, 0.125]
    w("== E1h half tube: Z_m(rho) = sum over ODD legal residues k0 < 2^m of rho^S2(k0); s_min^odd(m)\n")
    w(f"{'m':>3} {'#odd':>8} " + " ".join(f"{'Z(' + str(round(r, 3)) + ')':>12}" for r in rhos) + f" {'s_min_odd':>9} {'argmin':>12}\n")
    prevZ = None
    for n in range(1, NM + 1):
        L = n - 1; new = []
        for C, x, A in states:
            for d in (0, 1):
                b = (d - C) % 2; v = C + P * b
                A2 = [3 * a + d * (1 << (L - t)) for t, a in enumerate(A)] + [d]
                if all(2 * a < 3 ** (n - t) for t, a in enumerate(A2)):
                    new.append(((3 * v + d) // 2, x + (b << L), A2))
        states = new; P *= 3
        odd = [x for _, x, _ in states if x & 1]
        wts = np.array([S2(x) for x in odd])
        Zs = [float(np.sum(r ** wts)) for r in rhos]
        smin = int(wts.min()); arg = min(x for x in odd if S2(x) == smin)
        w(f"{n:>3} {len(odd):>8} " + " ".join(f"{z:>12.5g}" for z in Zs) + f" {smin:>9} {arg:>12}\n"); fl()
        if n == NM:
            hist = np.bincount(wts)
            w("weight histogram at m = 28 (S2: count): " + ", ".join(f"{i}: {c}" for i, c in enumerate(hist) if c) + "\n")
    w("independent-bit prediction: Z_m(rho) ~ ((1 + rho)/2 * 3/2)^m, critical rho_c = 1/3; rho = 1/4 -> (15/16)^m.\n")

# ------------------------------------------------------------------ CTRL
def CTRL(out):
    w = out.write
    w("== C1 even control: k0 = 2^B has weight 1 and survives B + O(1) digits (leading zeros are free)\n")
    def depth(x, cap=400):
        wd = []; z = x; A = []
        for n in range(cap):
            d = z % 2; z = (3 * z + d) // 2
            A = [3 * a + d * (1 << (n - t)) for t, a in enumerate(A)] + [d]
            if d and not all(2 * a < 3 ** (n + 1 - t) for t, a in enumerate(A)): return n
        return cap
    w("B, depth(2^B): " + ", ".join(f"{B}: {depth(1 << B)}" for B in (5, 10, 20, 40, 80, 160)) + "\n")
    w("after B steps 2^B becomes 3^B (odd): depth(3^B) for the same B: " + ", ".join(f"{B}: {depth(3 ** B)}" for B in (5, 10, 20, 40, 80, 160)) + "\n")
    w("S2(3^B): " + ", ".join(f"{B}: {S2(3 ** B)}" for B in (5, 10, 20, 40, 80, 160)) + "  (odd cores carry weight about 0.5 log2(3^B))\n")
    w("\n== C2 full alphabet (every 3/2 word legal): Z_m(rho) over odd k0 < 2^m = rho (1 + rho)^(m-1)\n")
    for rho in (F(1, 2), F(1, 4)):
        for m in (5, 10):
            Zm = sum(rho ** S2(k) for k in range(1, 1 << m, 2))
            w(f"rho = {rho}, m = {m}: {Zm} vs rho (1+rho)^(m-1) = {rho * (1 + rho) ** (m - 1)}: {Zm == rho * (1 + rho) ** (m - 1)}\n")
    w("\n== C3 B32P ghost: the lone path r = 7 (letters (L')^inf) and its weight\n")
    r = 7; z = relay_letter(7, "B32P")[1]
    w(f"B32P: 7 -> {z} (fixed point 7: {z == 7}); residue path of 7 has S2(7) = 3 forever, so it pins Z_m(rho) >= rho^3\n")
    w("\n== C4 steered zero-desert slice N = 2^(3m+2) - 9 (Build 300): relay length vs m\n")
    for m in (2, 4, 8, 16):
        N = 2 ** (3 * m + 2) - 9; y = N; L = 0
        while True:
            a, y2 = relay_letter(y, "B32")
            if a is None: break
            y = y2; L += 1
        w(f"m = {m}: N = 2^{3 * m + 2} - 9 relays {L} steps; S2(N) = {S2(N)}\n")

if __name__ == "__main__":
    mode, path = sys.argv[1], sys.argv[2]
    with open(path, "w") as OUTF:
        {"P0": P0, "E1": E1, "E1h": E1h, "CTRL": CTRL}[mode](OUTF)
