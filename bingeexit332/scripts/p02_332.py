#!/usr/bin/env python3
"""P0.2: the tree state z_m (built digit by digit) equals the true forward image y_m of X = r_W after m long steps,
on every node of T_{<=K} (K <= 12 on B_{3,2}, K <= 12 on B_5) and on every record seed in Build 319's raw files."""
import re, glob
MAC = {'B32': dict(base=8, p=9, tgt={0: 3, 1: 7}, e={0: 5, 1: 9}),
       'B5':  dict(base=4, p=5, tgt={0: 3, 1: 1}, e={0: 1, 1: 3})}
def step(mac, y):
    M = MAC[mac]; r = y % M['base']
    for lp in (0, 1):
        if r == M['tgt'][lp]: return (M['p'] * y + M['e'][lp]) // M['base'], lp
    return None, None
def simulate(mac, X, m):
    y = X
    for _ in range(m):
        y2, lp = step(mac, y)
        if y2 is None: return None
        y = y2
    return y
def tree(mac, K):
    M = MAC[mac]; B = M['base']; nodes = 0; bad = 0
    stack = [(0, 0, 0, 0)]   # m, z, X, w
    while stack:
        m, z, X, w = stack.pop()
        if m >= 1:
            nodes += 1
            if simulate(mac, X, m) != z: bad += 1
        for lp in (0, 1):
            pm = M['p'] ** m
            b = ((M['tgt'][lp] - z) * pow(pm, -1, B)) % B
            w2 = w + bin(b).count('1')
            if w2 > K: continue
            t = z + pm * b; assert (M['p'] * t + M['e'][lp]) % B == 0
            stack.append((m + 1, (M['p'] * t + M['e'][lp]) // B, X + b * B ** m, w2))
    return nodes, bad
for mac, K in (('B32', 12), ('B5', 12)):
    n, bad = tree(mac, K); print(f"{mac} T_<={K}: {n} nodes, z_m == simulate(r_W, m) on all: {bad == 0} (mismatches {bad})")
for mac, pat, base in (('B32', '/mnt/project-files/pingpongtree319/raw/tree_K4[4-9].txt', 8), ('B5', '/mnt/project-files/pingpongtree319/raw/B5_K2[0-6].txt', 4)):
    for fn in sorted(glob.glob(pat)):
        for line in open(fn):
            if line.startswith('deep w'):
                d = list(map(int, line.split()[4:])); X = sum(b * base ** i for i, b in enumerate(d)); m = len(d)
                # rebuild z_m by the tree recursion
                M = MAC[mac]; z = 0; ok = True
                for i, b in enumerate(d):
                    t = z + M['p'] ** i * b; r = t % base; lp = 0 if r == M['tgt'][0] else (1 if r == M['tgt'][1] else None)
                    if lp is None: ok = False; break
                    z = (M['p'] * t + M['e'][lp]) // base
                y = simulate(mac, X, m)
                print(f"  {fn.split('/')[-1]}: m={m} weight={bin(X).count('1')} y_m == z_m: {ok and y == z}; runs exactly m steps: {step(mac, y)[0] is None}")
