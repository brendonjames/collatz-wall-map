#!/usr/bin/env python3
"""Build 468: envelope of this build's beam runs vs the previous certified best (max of 408's and 431's BEST floor files);
writes raw/BEST_floors468.txt (lines in beam format) and raw/E1_table.txt (L(150), slopes per run)."""
import sys, os, glob
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
def rows(fn):
    d = {}
    for l in open(fn):
        if l.startswith('K '): p = l.split(); d[int(p[1])] = (int(p[3]), l)
    return d
prev = {}
for fn in ['/mnt/project-files/lineage408/raw/BEST_floors408.txt', '/mnt/project-files/cbeam431/raw/BEST_floors431.txt']:
    for k, (L, l) in rows(fn).items(): prev[k] = max(prev.get(k, 0), L)
for fn in glob.glob('/mnt/project-files/cbeam431/raw/E1_W*.txt'):
    for k, (L, l) in rows(fn).items(): prev[k] = max(prev.get(k, 0), L)
env = {}
tab = open(os.path.join(RAW, 'E1_table.txt'), 'w')
tab.write('run | L(150) | slope K=50..150 | slope K=100..150\n')
for fn in sorted(glob.glob(os.path.join(RAW, 'E1_W*.txt'))):
    r = rows(fn)
    if 150 not in r: continue
    s1 = (r[150][0] - r[50][0]) / 100; s2 = (r[150][0] - r[100][0]) / 50
    tab.write(f'{os.path.basename(fn)} | {r[150][0]} | {s1:.1f} | {s2:.1f}\n')
    for k, v in r.items():
        if k not in env or v[0] > env[k][0]: env[k] = v
tab.close()
new = [k for k in sorted(env) if env[k][0] > prev.get(k, 0)]
with open(os.path.join(RAW, 'BEST_floors468.txt'), 'w') as f:
    for k in new: f.write(env[k][1])
print(f'new floors: {len(new)} levels; e.g. ' + ', '.join(f'K={k}: {env[k][0]} (was {prev.get(k)})' for k in new[-5:]))
print(open(os.path.join(RAW, 'E1_table.txt')).read())
