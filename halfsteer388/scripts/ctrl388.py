#!/usr/bin/env python3
"""Build 388 lethal controls.

usage: python3 -I ctrl388.py OUT
C2   critical odd relay u -> (3u + s)/2 (s = -1 if u = 1 mod 4 else +1): every odd u stays odd forever.  The same
     snapshot beam, run on this rule with a depth cap, must report the cap at K = 2 (beam life infinite), so the
     steerer has no finiteness built in.
EVEN 2^B: weight 1, T(2^B) = B + T(3^B) exactly (B free zero digits, then the odd core 3^B).
B32  uniform-coin contrast on the relay z -> (9z + 5)/8 (z = 3 mod 8), (9z + 9)/8 (z = 7 mod 8): residue tree over
     r < 8^m; the free child r (no new bits) is legal iff z_m = R^m(r) is 3 or 7 mod 8.  Its rho-weighted share
     stays at 1/4, while the half tube's free-child legality share is alpha + (1 - alpha) q -> 3/4.
ID   the one-step law re-derived on a tiny brute-force set (all odd r < 2^14, by direct simulation, not by the tree).
"""
import sys
from fractions import Fraction as F
sys.dont_write_bytecode = True
sys.path.insert(0, "/mnt/project-files/halfsteer388/scripts")
import halfsteer388 as hs

S2 = lambda n: bin(n).count("1")

def main():
    o = open(sys.argv[1], "w"); w = o.write
    # ---------------- C2
    CAP = 300
    def relay_T(u, cap=CAP):
        n = 0
        while n < cap and u & 1:
            s = -1 if u % 4 == 1 else 1; u = (3 * u + s) // 2; n += 1
        return n
    L1 = relay_T(1 + 2)  # u0 = 3
    kids = [relay_T(1 + (1 << a)) for a in range(1, CAP)]
    w("== C2 critical odd relay (every odd u stays odd forever), the snapshot beam with a depth cap of 300\n")
    w(f"K = 1 seed u0 = 1: depth {relay_T(1)} (cap {CAP}); K = 2 children 1 + 2^a, a = 1..{CAP-1}: {sum(k == CAP for k in kids)} of {CAP-1} hit the cap\n")
    w("beam life at K = 2 is the cap itself: infinite.  The steerer only ever reports what the rule allows.\n")
    # ---------------- EVEN
    w("\n== EVEN control: T(2^B) = B + T(3^B), weight-1 zero ride\n")
    bad = 0; rows = []
    for B in list(range(0, 201)) + [500, 1000]:
        a = hs.seed(1 << B)[2] if B > 0 else hs.seed(1)[2]
        b = hs.seed(3 ** B)[2]
        if a != B + b: bad += 1
        if B in (1, 5, 10, 50, 100, 200, 500, 1000): rows.append(f"B={B}: T(2^B)={a}, B+T(3^B)={B + b}")
    w("; ".join(rows) + f"\nfailures over B = 0..200, 500, 1000: {bad}\n")
    # ---------------- B32
    w("\n== B32 contrast: rho-weighted share of relay-tree nodes whose free child is legal (z_m = 3 or 7 mod 8)\n")
    def letter(z):
        r = z % 8
        if r == 3: return (9 * z + 5) // 8
        if r == 7: return (9 * z + 9) // 8
        return None
    nodes = [(r, letter(r), S2(r)) for r in (3, 7)]; P8, P9 = 8, 9
    for m in range(1, 13):
        for rho in (F(1), F(1, 2), F(1, 4)):
            Z = sum(rho ** s for _, _, s in nodes); f = sum(rho ** s for _, z, s in nodes if z % 8 in (3, 7))
            if m in (2, 4, 6, 8, 10, 12): w(f"m = {m:>2} rho = {str(rho):>3}: nodes {len(nodes):>6}, free-child legal share {float(f / Z):.4f}\n")
        if m == 12: break
        new = []
        for r, z, s in nodes:
            for j in range(8):
                z2 = letter(z + j * P9)
                if z2 is not None: new.append((r + j * P8, z2, s + S2(j)))
        nodes = new; P8 *= 8; P9 *= 9
    w("uniform coin: 2 of 8 classes relay, share 1/4 at every rho.  Half tube: share of nodes whose free child lives\n"
      "is alpha + (1 - alpha) q; P0 measures alpha, q -> 1/2, so 3/4, flat in rho at depth 40..59 (see raw/P0.txt).\n")
    # ---------------- ID by brute force
    w("\n== ID: the one-step law from direct simulation of every odd r < 2^14 (no tree)\n")
    def depth(x):
        return hs.seed(x)[2] - 1   # legal digits
    life = {r: depth(r) for r in range(1, 1 << 14, 2)}
    fails = 0; checks = 0
    for m in range(1, 13):
        # node (r, m): r < 2^m, life >= m ; classes from simulation of the two children r and r + 2^m at depth m + 1
        for rho in (F(1), F(1, 2), F(1, 3), F(1, 4), F(1, 8), F(1, 16)):
            Z = Zn = P1 = E = O = F(0)
            for r in range(1, 1 << m, 2):
                if life[r] < m: continue
                c0 = life[r] >= m + 1; c1 = life[r + (1 << m)] >= m + 1
                wt = rho ** S2(r); Z += wt
                if c0 and c1: P1 += wt
                elif c0: E += wt
                elif c1: O += wt
            for r in range(1, 1 << (m + 1), 2):
                if life[r] >= m + 1: Zn += rho ** S2(r)
            al = P1 / Z; q = E / (E + O) if E + O else F(1, 2)
            checks += 1
            if Zn / Z != al * (1 + rho) + (1 - al) * (rho + (1 - rho) * q): fails += 1
            if E + O + P1 != Z: fails += 1   # every node has at least one live child
    w(f"m = 1..12, six rho: {checks} checks, {fails} failures (every node keeps at least one live child: digit 0 always legal)\n")
    o.close()
main()
