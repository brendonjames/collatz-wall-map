#!/usr/bin/env python3
"""Build 537: envelope of the W = 262,144 pool-free beam against every earlier certified floor (374, 408, 431, 468, 497
BEST files and their beam runs); writes raw/BEST_floors537.txt (beam-format lines of the strictly new floors) and
raw/E1_table.txt (L(150), slopes, and the gain per width doubling)."""
import sys, os, glob
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
P = '/mnt/project-files/'
def rows(fn):
    d = {}
    for l in open(fn):
        if l.startswith('K '): p = l.split(); d[int(p[1])] = (int(p[3]), l)
    return d
srcs = [P + 'foresight374/raw/BEST_floors.txt', P + 'lineage408/raw/BEST_floors408.txt', P + 'cbeam431/raw/BEST_floors431.txt',
        P + 'diversebeam468/raw/BEST_floors468.txt', P + 'streambeam497/raw/BEST_floors497.txt',
        P + 'streambeam497/raw/E1_W131072_peak.txt', P + 'streambeam497/raw/E1_W65536_stream.txt',
        P + 'diversebeam468/raw/E1_W65536_peak_cap0.txt'] + sorted(glob.glob(P + 'cbeam431/raw/E1_W*.txt'))
prev = {}
for fn in srcs:
    for k, (L, l) in rows(fn).items(): prev[k] = max(prev.get(k, 0), L)
runs = [('W=32768 (431)', P + 'cbeam431/raw/E1_W32768_h.txt'), ('W=65536 (468)', P + 'diversebeam468/raw/E1_W65536_peak_cap0.txt'),
        ('W=131072 (497)', P + 'streambeam497/raw/E1_W131072_peak.txt'), ('W=262144 (537, pool-free)', os.path.join(RAW, 'E1_W262144.txt'))]
tab = open(os.path.join(RAW, 'E1_table.txt'), 'w')
tab.write(f'previous envelope from {len(srcs)} files, levels {min(prev)}..{max(prev)}\n')
tab.write('run | L(150) | slope K=50..150 | slope K=100..150 | slope K=125..150\n')
L150 = []
for name, fn in runs:
    r = rows(fn); L150.append(r[150][0])
    s1 = (r[150][0] - r[50][0]) / 100; s2 = (r[150][0] - r[100][0]) / 50; s3 = (r[150][0] - r[125][0]) / 25
    tab.write(f'{name} | {r[150][0]} | {s1:.1f} | {s2:.1f} | {s3:.1f}\n')
tab.write('gain in L(150) per width doubling: ' + ', '.join(str(b - a) for a, b in zip(L150, L150[1:])) + '\n')
r = rows(os.path.join(RAW, 'E1_W262144.txt'))
new = [k for k in sorted(r) if r[k][0] > prev.get(k, 0)]
with open(os.path.join(RAW, 'BEST_floors537.txt'), 'w') as f:
    for k in new: f.write(r[k][1])
gain = [r[k][0] - prev.get(k, 0) for k in new]
tab.write(f'new floors from W=262144: {len(new)} levels' + (f', K = {new[0]}..{new[-1]}' if new else '') + '\n')
tab.write(f'gain over previous best: min {min(gain) if gain else 0}, max {max(gain) if gain else 0}, at K=150: {r[150][0] - prev.get(150, 0)}\n')
lost = [k for k in sorted(r) if r[k][0] < prev.get(k, 0)]
tab.write(f'levels where the wider beam is below the old envelope: {len(lost)}\n')
tab.close(); print(open(os.path.join(RAW, 'E1_table.txt')).read())
