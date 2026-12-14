#!/usr/bin/env python3
"""Re-run every M2 witness on the real map (no tree): count long steps in the first two binges, binge 1 opening at step 0.
The word only certifies a prefix, so the real count must be >= the claimed M2; also checks S2(X) <= K."""
import sys, re
def S2(n): return bin(n).count('1')
def step(mac, y):
    if y % 2 == 0: return y // 2, 0
    if mac == 'B32':
        r = y % 8
        if r == 3: return (9*y+5)//8, 1
        if r == 7: return (9*y+9)//8, 1
        return (3*y+1)//4, 0
    return ((5*y+1)//4 if y % 4 == 3 else (5*y+3)//4), 1
def two(mac, X, cap=100000):
    y = X; nb = 0; inb = False; cnt = 0; runs = []
    for _ in range(cap):
        n, lg = step(mac, y)
        if lg:
            if not inb:
                if nb == 2: break
                nb += 1; inb = True; runs.append(0)
            cnt += 1; runs[-1] += 1
        else:
            if nb == 0: return 0, []
            inb = False
        y = n
    return cnt, runs
bad = 0
for fn in sys.argv[1:]:
    mac = 'B5' if 'B5' in open(fn).readline() else 'B32'
    for line in open(fn):
        m = re.match(r'\s*(\d+)\s+(\d+)\s+(\d+)\s+\d+\s+\S+\s+X=(\d+) binges \[([\d, ]+)\]', line)
        if not m: continue
        K, M1, M2, X = int(m[1]), int(m[2]), int(m[3]), int(m[4])
        c, runs = two(mac, X); ok = c >= M2 and S2(X) <= K
        bad += not ok
        print(f"{fn.split('/')[-1]} K={K:2d} M2={M2:3d} X weight {S2(X):2d}  real two-binge count {c:3d} runs {runs}  {'OK' if ok else 'FAIL'}")
print("failures:", bad)
