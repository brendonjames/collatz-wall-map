#!/usr/bin/env python3
"""plant395.py -- planted 5-run controls: c 2^n (c odd > 1) with base-3 digits in {0,1}, lowest digit 1, exactly 5 runs.
Every prefix node of the planted digit path (with free boundaries left) must be ALIVE in the R = 5 engine with multiplier c;
the final node (all 9 boundaries pinned) must be the exact planted identity.  usage: plant395.py OUTDIR MODE"""
import sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/runfivetree395/scripts'); sys.path.insert(0, '/mnt/project-files/runfive363/scripts')
import eng395 as E5
import tree363 as T
PL = [(85, 16), (509, 15), (2155, 10), (2375, 11), (3125, 11), (3581, 9)]
mode = sys.argv[2]
o = open(sys.argv[1] + f'/CTRL_planted_{mode}.txt', 'w')
def w(x=''): o.write(x + '\n'); print(x, flush=True)
ok_all = 0
for c, n in PL:
    x = c << n; d = []
    while x: d.append(x % 3); x //= 3
    eng = E5.Engine395(q=3, kap=1, stages=(36, 72, 144, 432), J=4, A=7, c=c, maxbits=59) if mode == 'hot' else \
          E5.Engine395(q=3, kap=1, stages=(72, 144, 432), J=5, A=6, c=c, maxbits=40)
    ok = True; t0 = time.time(); line = []
    for k in range(1, len(d)):
        bits = tuple(d[:k + 1]); cn = len(T.boundaries(list(bits)))
        if cn >= 9: break
        res = T.run_node(eng, bits, 5, q=3, c=c)
        line.append('A' if res['alive'] else 'D'); ok &= bool(res['alive'])
    full = tuple(d + [0]); Es = T.boundaries(list(full)); V = -1 + sum(s * 3 ** e for e, s in Es)
    exact = V == c * 2 ** (n + 1)
    ok_all += ok and exact
    w(f'c = {c}, n = {n}: digits {"".join(map(str, d))}; path nodes {"".join(line)}; exact identity with 9 pinned boundaries: {exact}; survives: {ok}  [{time.time() - t0:.0f}s]')
w(f'planted controls surviving: {ok_all} / {len(PL)}')
o.close()
