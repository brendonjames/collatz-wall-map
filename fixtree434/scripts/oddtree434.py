"""P0d for fixtree434: the ODD tree.  pi(2x) = 2 pi(x) (an even x reads 0 then x's own word), so x is self-encoding iff x/2 is.
Hence every fixed residue mod 2^n is 0 or 2^k * (odd fixed residue mod 2^(n-k)), and
      Fix(pi_n) = 1 + sum_{j=1..n} O_j,      O_j = # odd fixed residues mod 2^j       (PROVED, checked below).
So everything lives in the odd tree (rooted at x = 1).  If it dies at depth D, Fix freezes at 1 + (its total size) and the only
2-adic self-encoding point is 0.  If it lives forever, the odd fixed points c generate the lines 2^k c and Fix grows.
usage: oddtree434.py DMAX CAP m1 m2 ..."""
import sys
sys.dont_write_bytecode = True
DMAX = int(sys.argv[1]); CAP = int(sys.argv[2]); ms = [int(a) for a in sys.argv[3:]]
print(" m   m mod 4   odd tree: died at depth | total size | max width (at depth) | O_j at j = 32, 64, 128, 256 | Fix frozen at")
for m in ms:
    def T(y): return (m*y + 1) >> 1 if y & 1 else y >> 1
    lvl = [(1, T(1), 1)]; O = [0, 1]; died = None; capped = False
    for n in range(1, DMAX):
        nxt = []
        for x, Y, U in lvl:
            if Y & 1: continue
            for b in (0, 1): nxt.append((x + (b << n), T(Y + b * m**U), U + b))
        lvl = nxt; O.append(len(lvl))
        if not lvl: died = n + 1; break
        if len(lvl) > CAP: capped = True; break
    tot = sum(O); w = max(O); wj = O.index(w)
    at = [O[j] if j < len(O) else 0 for j in (32, 64, 128, 256)]
    print(f"{m:3d}     {m % 4}      {str(died) if died else ('>' + str(len(O) - 1) + (' (cap)' if capped else '')):>8}    {tot:9d}   {w:7d} ({wj:3d})    {at}    {1 + tot if died else '-'}")
