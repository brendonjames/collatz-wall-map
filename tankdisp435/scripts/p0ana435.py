"""P0 analysis for tankdisp435: from the exact tank histograms (tankres435.c) for the 9/8 relay and B5, B = 10..30:
 (1) reproduce 383's post-tape E[Z^2] (cells with V >= 5), Z = (N - V)/sqrt(V), V = 2^B p^r (1 - q^-B);
 (2) E[Z^2] by B and by r; with the resonant boxes removed; deep cells only;
 (3) the tank residue law C_B mod q^k, k = 1..5: dispersion index across residues;
 (4) the mod-4 tank law of the 9/8 relay: counts mod 4 = tot/4 + (x+1, -x, -x, x-1) with one integer x_B (checked every B);
 (5) chain factor: a survivor of n+1 steps has a child surviving n; continuation p -> cluster index (1+p)/(1-p) (5/3 relay, 3 B5).
usage: p0ana435.py"""
import sys, math
import numpy as np
sys.dont_write_bytecode = True
D = "/mnt/project-files/tankdisp435/raw/"
out = []
def w(s=""): print(s); out.append(s)
for nm, q, p in (("relay9", 8, 0.25), ("b5", 4, 0.5)):
    H = {}
    for l in open(D + f"P0_{nm}_ring.txt"):
        _, B, r, c = l.split(); H.setdefault(int(B), {})[int(r)] = int(c)
    Z = {}
    for B in range(10, 31):
        for r in range(1, 64):
            N = sum(c for rr, c in H[B].items() if rr >= r); V = 2**B * p**r * (1 - q**(-B))
            if V >= 5: Z[(B, r)] = (N - V) / math.sqrt(V)
    z = np.array(list(Z.values()))
    w(f"== {nm}: {len(z)} cells (V >= 5), mean Z {z.mean():+.3f}, E[Z^2] {np.mean(z**2):.3f}   (383: relay 171 cells +0.48 / 4.84; B5 351 cells -0.02 / 1.23)")
    byB = {}; byr = {}
    for (B, r), v in Z.items(): byB.setdefault(B, []).append(v * v); byr.setdefault(r, []).append(v * v)
    w("   E[Z^2] by B: " + " ".join(f"{B}:{np.mean(v):.1f}" for B, v in sorted(byB.items())))
    w("   E[Z^2] by r: " + " ".join(f"{r}:{np.mean(v):.2f}" for r, v in sorted(byr.items())))
    tot2 = sum(v * v for v in Z.values())
    for excl in ((23, 24, 25), (23, 24, 25, 26)):
        zz = [v for (B, r), v in Z.items() if B not in excl]
        share = sum(v * v for (B, r), v in Z.items() if B in excl) / tot2
        w(f"   without B in {excl}: {len(zz)} cells, mean Z {np.mean(zz):+.3f}, E[Z^2] {np.mean(np.square(zz)):.3f}; those boxes carry {100*share:.1f}% of sum Z^2")
    for rmin in (6, 8, 10):
        zz = [v for (B, r), v in Z.items() if r >= rmin]
        if zz: w(f"   deep cells r >= {rmin}: {len(zz)} cells, E[Z^2] {np.mean(np.square(zz)):.3f}   (chain cluster index (1+p)/(1-p) = {(1+p)/(1-p):.3f})")
    R = np.fromfile(D + f"P0_{nm}_res.bin", dtype=np.uint64).reshape(21, q**5).astype(np.int64)
    w("   tank residue law C_B mod q^k: dispersion index var/mean across the q^k residues (1 = independent throws)")
    w("    B   " + "  ".join(f"k={k}" for k in range(1, 6)))
    for B in range(10, 31):
        h = R[B - 10]; row = []
        for k in range(1, 6):
            hk = np.bincount(np.arange(q**5) % q**k, weights=h, minlength=q**k); row.append(hk.var() / hk.mean())
        w(f"   {B:2d}  " + "  ".join(f"{x:6.2f}" for x in row))
    if nm == "relay9":
        w("   mod-4 tank law: counts(C_B mod 4 = 0,1,2,3) - tot/4 = (x+1, -x, -x, x-1)?   x_B and Z(r=1) = (legal count - tot/4)/sqrt(tot/4 * 3/4 ...)")
        allok = True
        for B in range(10, 31):
            h = R[B - 10]; tot = int(h.sum())
            m4 = np.bincount(np.arange(q**5) % 4, weights=h, minlength=4).astype(np.int64) - tot // 4
            x = -int(m4[1]); ok = list(m4) == [x + 1, -x, -x, x - 1]; allok &= ok
            leg = int(h[np.arange(q**5) % 8 == 3].sum() + h[np.arange(q**5) % 8 == 7].sum()) - tot // 4
            w(f"    B {B:2d}: x_B = {x:7d}   pattern {'exact' if ok else 'BROKEN ' + str(list(m4))}   legal excess {leg:7d}   x_B / sqrt(2^B) = {x / math.sqrt(tot):+.2f}")
        w(f"   pattern (x+1, -x, -x, x-1) exact on every B = 10..30: {allok}")
open(D + "P0_analysis.txt", "w").write("\n".join(out) + "\n")
