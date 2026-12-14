# Build 383 E1 analysis: Z(B, r) = (N_{B+r} - V_{B+r}) / sqrt(V_{B+r}) on the half tube (X = 2^B)
# and both relays (X = q^B), exact N and exact rational V; mean, spread and sign counts over B for each r.
# usage: discan383.py half_disc.json relay9.txt relay5.txt out.txt
import sys, json, math
from fractions import Fraction as F
out = open(sys.argv[4], "w")
def w(s=""): print(s); out.write(s + "\n")
H = json.load(open(sys.argv[1])); S = H["S"]
def relay(path, q):
    res = {}
    for l in open(path):
        p = l.split(); B = int(p[1]); h = {int(a): int(b) for a, b in (x.split(":") for x in p[4:])}
        tot = sum(h.values())
        rows = {}
        for r in range(0, 40):
            N = sum(c for R, c in h.items() if R >= r)  # legal for B + r digits
            n = B + r; V = F(2 ** n * (q ** B - 1), q ** n)
            rows[r] = (N, V)
        res[B] = rows
    return res
grids = {}
g = {}
for Bs, d in H["B"].items():
    B = int(Bs)
    if B < 12: continue
    rows = {}
    for (n, N, Vn) in d["rows"]:
        if n > B: rows[n - B] = (N, F(int(Vn), 2 ** n))
    g[B] = rows
grids["half tube 3/2 (X = 2^B)"] = g
grids["9/8 relay (X = 8^B)"] = relay(sys.argv[2], 8)
grids["5/4 B5 relay (X = 4^B)"] = relay(sys.argv[3], 4)
for name, g in grids.items():
    Bs = sorted(g)
    w("== %s, B = %d .. %d" % (name, Bs[0], Bs[-1]))
    w("  r  #B  mean Z   sd Z   #(N>V) #(N<V)  mean (N-V)/V   [Z at the largest B]")
    allZ = []
    for r in range(1, 36):
        Z = []; rel = []
        for B in Bs:
            if r in g[B]:
                N, V = g[B][r]
                if V >= 5:
                    z = float(N - V) / math.sqrt(float(V)); Z.append(z); rel.append(float(N - V) / float(V))
        if len(Z) < 4: continue
        m = sum(Z) / len(Z); sd = (sum((z - m) ** 2 for z in Z) / (len(Z) - 1)) ** .5
        pos = sum(1 for z in Z if z > 0); neg = sum(1 for z in Z if z < 0)
        allZ += Z
        w("%3d %3d %+7.2f %6.2f %5d %5d   %+.5f   [%+.2f]" % (r, len(Z), m, sd, pos, neg, sum(rel) / len(rel), Z[-1]))
    m = sum(allZ) / len(allZ); v = sum(z * z for z in allZ) / len(allZ)
    w("  pooled over (B, r) with V >= 5: %d cells, mean Z %+.3f, E[Z^2] %.3f" % (len(allZ), m, v))
    w()
# the exact first post-tape step
w("exact first post-tape step N_{B+1} - V_{B+1}:")
for name, g in grids.items():
    w("  %s: " % name + " ".join("B=%d:%+.3f" % (B, float(g[B][1][0] - g[B][1][1])) for B in sorted(g)[-6:]))
