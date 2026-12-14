# Build 383 E1: family clustering of half-tube survivors inside [1, X], X = 2^B.
# Survivors of n steps: S_n = {m <= X : T_cell(m) >= n + 1} (sieve CAND lines).
# Chains: m and its child ceil(3m/2) both in S_n. Cluster index D = sum size^2 / sum size;
# a compound count with independent clusters has Var/mean = D, so E[Z^2] should sit near D.
# usage: halfclust383.py ./sieve BMIN BMAX half_disc.json out.txt
import sys, subprocess, json, math
from fractions import Fraction as F
SIEVE = sys.argv[1]; B0, B1 = int(sys.argv[2]), int(sys.argv[3]); H = json.load(open(sys.argv[4])); out = open(sys.argv[5], "w")
def w(s): print(s); out.write(s + "\n"); out.flush()
cellsD = []; cellsZ2 = []
for B in range(B0, B1 + 1):
    X = 1 << B
    p = subprocess.run([SIEVE, "1", str(X), "0", str(B + 2)], capture_output=True, text=True)
    T = {}
    for l in p.stdout.split("\n"):
        if l.startswith("CAND"):
            _, k, t = l.split(); T[int(k)] = int(t)
    rows = {n: (N, F(int(Vn), 2 ** n)) for (n, N, Vn) in H["B"][str(B)]["rows"]}
    line = []
    for r in range(1, 31):
        n = B + r
        Sn = {m for m, t in T.items() if t >= n + 1}
        N, V = rows.get(n, (0, F(0)))
        assert len(Sn) == N, (B, r, len(Sn), N)
        if V < 5: break
        # chain clusters: union via child links
        seen = set(); sizes = []
        for m in sorted(Sn):
            if m in seen: continue
            # walk to the chain head within Sn
            h = m
            while True:
                par = (2 * h) // 3 if h % 3 == 0 else ((2 * h - 1) // 3 if h % 3 == 2 else None)
                if par is not None and par in Sn: h = par
                else: break
            s = 0; c = h
            while c in Sn and c not in seen: seen.add(c); s += 1; c = (3 * c + 1) // 2
            sizes.append(s)
        Z = float(N - V) / math.sqrt(float(V))
        if N == 0:  # empty box: no clusters, Z still counts
            cellsZ2.append(Z * Z); continue
        D = sum(s * s for s in sizes) / sum(sizes)
        cellsD.append(D); cellsZ2.append(Z * Z)
        if r in (1, 5, 10, 20, 30): line.append("r=%d N=%d clusters=%d D=%.3f Z=%+.2f" % (r, N, len(sizes), D, Z))
    w("B=%d: " % B + " | ".join(line))
w("cells %d: mean cluster index D = %.3f, mean Z^2 = %.3f (same cells)" % (len(cellsD), sum(cellsD) / len(cellsD), sum(cellsZ2) / len(cellsZ2)))
