#!/usr/bin/env python3
"""stats392.py -- y(n) straight from the greedy word (no automaton): timing to n = 500 and 100000, value frequencies,
the 0/2 bookkeeping of Build 360's inc string.  usage: stats392.py OUTDIR"""
import sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/closeddrip392/scripts')
from words392 import greedy
o = open(sys.argv[1] + '/E1_stats.txt', 'w')
def w(x=''): o.write(x + '\n'); print(x)
for N in (500, 100000):
    t0 = time.time(); g = greedy(N + 2)
    l = lambda s: g[s - 1] if s >= 1 else 0
    y = [int(l(n) == 1) + int((l(n - 1), l(n)) == (1, 0)) + int((l(n - 2), l(n - 1), l(n)) == (1, 0, 1))
         + (int((l(n - 2), l(n - 1)) == (1, 0) and g[n - 1] == 0) + int((l(n - 3), l(n - 2), l(n - 1)) == (1, 0, 1)) if n >= 1 else 0)
         for n in range(N + 1)]
    dt = time.time() - t0
    w(f'y(0..{N}) from the greedy word in {dt:.3f} s (incl. building g exactly); frequencies 0/1/2: '
      + ' / '.join(f'{y.count(v) / (N + 1):.4f}' for v in (0, 1, 2)) + f';  ones-density of g: {sum(g[:N]) / N:.5f}')
    if N == 500: y500 = y
inc = [1 - y500[0]] + [(m + 1 - y500[m]) - (m - y500[m - 1]) for m in range(1, 52)]
s = ''.join(map(str, inc[1:51]))
w(f'inc(1..50) = {s};  zeros at {[m for m in range(1, 51) if inc[m] == 0]};  twos at {[m for m in range(1, 51) if inc[m] == 2]};  inc(51) = {inc[51]}')
w(f'y(50) = {y500[50]}, y(51) = {y500[51]}  (#zeros - #twos on 1..m equals y(m) - y(0))')
o.close()
