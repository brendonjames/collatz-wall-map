# Independent check of exitweight332.c: rebuild each terminal node's least residue X = sum b_i BASE^i,
# run the machine on X directly (no tree recursion), and recompute the dw histogram by depth.
import sys
from collections import Counter
def S2(n): return bin(n).count('1')
def run(mac, K):
    BASE, BITS = (8, 3) if mac == 0 else (4, 2)
    def islong(y): return (y % 8 in (3, 7)) if mac == 0 else (y % 2 == 1)
    def longstep(y):
        if mac == 0: return (9*y+5)//8 if y % 8 == 3 else (9*y+9)//8
        return (5*y+1)//4 if y % 4 == 3 else (5*y+3)//4
    hist = Counter(); bydepth = Counter(); nodes = 0
    # BFS over digit strings with weight <= K; node = (digits) -> X; node at depth m is valid iff X makes m consecutive long steps
    frontier = [(0, 0, 0)]  # (m, X, w)
    while frontier:
        nf = []
        for m, X, w in frontier:
            nodes += 1
            # run m long steps from X
            y = X
            for _ in range(m): assert islong(y); y = longstep(y)
            if m >= 1 and not islong(y):
                if y:
                    if mac == 0 and y % 2 == 1: y = (3*y+1)//4
                    while y % 2 == 0: y //= 2
                    dw = S2(y) - w; hist[(m, dw)] += 1; bydepth[m] += 1
            for b in range(BASE):
                X2 = X + b * BASE**m; w2 = w + S2(b)
                if w2 > K: continue
                y = X2; ok = True
                for _ in range(m+1):
                    if not islong(y): ok = False; break
                    y = longstep(y)
                if ok: nf.append((m+1, X2, w2))
        frontier = nf
    return nodes, hist, bydepth
mac, K = int(sys.argv[1]), int(sys.argv[2])
nodes, hist, bd = run(mac, K)
print("nodes", nodes)
agg = Counter()
for (m, dw), c in hist.items(): agg[dw] += c
for m in sorted(bd): print(m, bd[m], min(dw for (mm, dw) in hist if mm == m), sum(c for (mm, dw), c in hist.items() if mm == m and dw <= 0))
print("hist", " ".join(f"{k}:{agg[k]}" for k in sorted(agg)))
