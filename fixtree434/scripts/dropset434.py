"""E2b for fixtree434: the exact exceptional set E_s = {x >= 0 : parity predicts a drop (m^U < 2^s) but T^s(x) >= x}.
On the residue class x = r mod 2^s (fixed parity vector): T^s(x) = (m^U x + c)/2^s with c = 2^s T^s(r) - m^U r >= 0, so
x is in E_s iff m^U < 2^s and x <= c / (2^s - m^U).  Counting k >= 0 with r + 2^s k <= floor(c/(2^s - m^U)) gives |E_s| exactly
for ALL x (no size cap).  Then leak(N) * 2^N = |E_s| - 2^(s-N) sum_r (#E_s in class r)^2  for N large enough that E_s < 2^N.
usage: dropset434.py SMAX"""
import sys
import numpy as np
sys.dont_write_bytecode = True
SMAX = int(sys.argv[1])
for m in (3, 5):
    print(f"== {m}x+1:  s | |E_s| | max x in E_s | classes hit (residues mod 2^s that contribute)")
    for s in range(1, SMAX + 1):
        r = np.arange(1 << s, dtype=object); y = r.copy(); U = np.zeros(1 << s, dtype=np.int64)
        for _ in range(s):
            odd = (y % 2 == 1); y = np.where(odd, (m * y + 1) // 2, y // 2); U += odd.astype(np.int64)
        tot = 0; mx = -1; hit = 0
        mU = [m ** int(u) for u in U]
        for i in range(1 << s):
            if mU[i] >= (1 << s): continue
            c = (1 << s) * int(y[i]) - mU[i] * i
            bound = c // ((1 << s) - mU[i])
            if bound >= i:
                cnt = (bound - i) // (1 << s) + 1; tot += cnt; hit += 1; mx = max(mx, i + (cnt - 1) * (1 << s))
        print(f"   {s:2d} | {tot:5d} | {mx:7d} | {hit:5d}")
