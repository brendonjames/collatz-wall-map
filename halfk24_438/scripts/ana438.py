#!/usr/bin/env python3
"""Build 438 E2 analysis: K = 23 partial certificate summary; lookahead beam slopes vs 388's plain beam; witness re-check
(odd, popcount K, cell depth re-run by the independent big-integer walk of pastfuture385). usage: ana438.py"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/pastfuture385/scripts')
from pastfuture385 import T_cell
R = '/mnt/project-files/halfk24_438/raw/'; R388 = '/mnt/project-files/halfsteer388/raw/'
NODES387 = {18: 764626497, 19: 2294201457 * 0, 22: 61934488325}
k = open(R + 'E2_K23_partial.txt').read().split('\n')
print('== E2a K = 23 capped audit:', k[0])
for ln in k:
    if ln.startswith('w 22 ') or ln.startswith('w 23 ') or ln.startswith('w 21 '):
        f = ln.split(); print(f'  weight {f[1]}: ints {f[3]} nodes {f[5]} best cell depth {f[7]} champion bits {" ".join(f[9:f.index("|")])}')
w22 = int([l for l in k if l.startswith('w 22 ')][0].split()[5])
print(f'  fraction of the weight-22 layer covered: {w22} / 61934488325 = {w22 / 61934488325:.4f}')
def load(fn):
    d = {}
    for ln in open(fn):
        f = ln.split()
        if f and f[0].isdigit() and len(f) > 3: d[int(f[0])] = (int(f[1]), [int(x) for x in f[3 if 'look' in fn else 4:]])
    return d
def slope(d, a, b):
    xs = list(range(a, b + 1)); ys = [d[x][0] for x in xs]; mx = sum(xs) / len(xs); my = sum(ys) / len(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
print('\n== E2b lookahead beam vs plain T beam (388)')
print(' W | plain slope30 | plain L(150) | lookahead slope30 | lookahead L(150) | lookahead hits 387 H_max K<=22')
HM = [None, 4, 10, 22, 36, 47, 66, 74, 86, 96, 114, 117, 127, 134, 150, 165, 172, 187, 203, 218, 222, 233, 253]
bad = 0; nw = 0
for W in (1024, 4096, 16384):
    p = load(R388 + f'E1_W{W}.txt'); q = load(R + f'E2_look_W{W}.txt')
    hits = sum(q[K][0] == HM[K] for K in range(1, 23))
    print(f' {W} | {slope(p, 30, 150):.3f} | {p[150][0]} | {slope(q, 30, 150):.3f} | {q[150][0]} | {hits}/22')
    for K in list(range(1, 41)) + [60, 90, 120, 150]:
        T, bits = q[K]; x = sum(1 << b for b in bits); nw += 1
        bad += not (x & 1 and bin(x).count('1') == K and T_cell(x) == T)
p65 = load(R388 + 'E1_W65536.txt')
print(f' 388 plain W = 65536: slope30 {slope(p65, 30, 150):.3f}, L(150) {p65[150][0]}')
print(f'witness re-check (odd, popcount K, cell depth by the independent big-integer walk): {nw - bad} of {nw}')
print(f'K = 23 lower bound from the lookahead beams: {max(load(R + f"E2_look_W{W}.txt")[23][0] for W in (1024, 4096, 16384))}')
