#!/usr/bin/env python3
"""Build 497: envelope of the W = 131,072 beam against every earlier certified floor (408, 431, 468 BEST files and their
beam runs); writes raw/BEST_floors497.txt (beam-format lines of the strictly new floors) and raw/E1_table.txt (L(150), slopes)."""
import sys, os, glob
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
def rows(fn):
    d = {}
    for l in open(fn):
        if l.startswith('K '): p = l.split(); d[int(p[1])] = (int(p[3]), l)
    return d
prev = {}
srcs = ['/mnt/project-files/lineage408/raw/BEST_floors408.txt', '/mnt/project-files/cbeam431/raw/BEST_floors431.txt',
        '/mnt/project-files/diversebeam468/raw/BEST_floors468.txt'] + glob.glob('/mnt/project-files/cbeam431/raw/E1_W*.txt') \
       + glob.glob('/mnt/project-files/diversebeam468/raw/E1_W*.txt')
for fn in srcs:
    for k, (L, l) in rows(fn).items(): prev[k] = max(prev.get(k, 0), L)
tab = open(os.path.join(RAW, 'E1_table.txt'), 'w')
tab.write('run | L(150) | slope K=50..150 | slope K=100..150 | slope K=125..150\n')
runs = [('W=32768 (431)', sorted(glob.glob('/mnt/project-files/cbeam431/raw/E1_W32768*peak*.txt')) or sorted(glob.glob('/mnt/project-files/cbeam431/raw/E1_W32768*.txt'))),
        ('W=65536 (468)', ['/mnt/project-files/diversebeam468/raw/E1_W65536_peak_cap0.txt']),
        ('W=65536 (497 streaming rerun)', [os.path.join(RAW, 'E1_W65536_stream.txt')]),
        ('W=131072 (497)', [os.path.join(RAW, 'E1_W131072_peak.txt')])]
for name, fl in runs:
    if not fl: tab.write(f'{name} | missing\n'); continue
    r = rows(fl[0])
    s1 = (r[150][0] - r[50][0]) / 100; s2 = (r[150][0] - r[100][0]) / 50; s3 = (r[150][0] - r[125][0]) / 25
    tab.write(f'{name} [{os.path.basename(fl[0])}] | {r[150][0]} | {s1:.1f} | {s2:.1f} | {s3:.1f}\n')
r = rows(os.path.join(RAW, 'E1_W131072_peak.txt'))
new = [k for k in sorted(r) if r[k][0] > prev.get(k, 0)]
with open(os.path.join(RAW, 'BEST_floors497.txt'), 'w') as f:
    for k in new: f.write(r[k][1])
tab.write(f'new floors from W=131072: {len(new)} levels, K = {new[0] if new else None}..{new[-1] if new else None}\n')
gain = [r[k][0] - prev.get(k, 0) for k in new]
tab.write(f'gain over previous best: min {min(gain) if gain else 0}, max {max(gain) if gain else 0}, at K=150: {r[150][0] - prev.get(150, 0)}\n')
# per-doubling gain at K = 150 and late-slope trend
tab.close(); print(open(os.path.join(RAW, 'E1_table.txt')).read())
