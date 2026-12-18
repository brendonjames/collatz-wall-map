#!/usr/bin/env python3
"""Build 504: combine the 30 build reports 475-504 into lootbox504/WRITEUPS_475_504.md (header, contents, each buildNNN.md verbatim, in order).
Usage: python3 -I -B lootbox504/scripts/writeups504.py   (reads the archive, plus this folder's own build504.md)"""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); PF = '/mnt/project-files'
F = ['cofactor475', 'horizonfree476', 'rho4shot477', 'freecap8_478', 'aperiodic479', 'seamcheck480', 'r5clash481', 'fast108_482', 'ray16_483',
     'coweight12leaves_484', 'twobit10board_485', 'sixbit480_486', 'nafpoly487', 'alldoverlap488', 'highcoset489', 'dbnsdip490', 'door971_491',
     'greedyrise492', 'halfk24prune_493', 'openpiece494', 'allLgap495', 'reson98_496', 'streambeam497', 'kinlattice498', 'exactgrid499',
     'key6milestone500', 'hundreds501', 'seampaper_v2_502', 'cleangate503', 'lootbox504']
def path(d, n): return os.path.join(B, f'build{n}.md') if d == 'lootbox504' else f'{PF}/{d}/build{n}.md'
L = ['# Write-ups for builds 475–504, in order', '',
     "Each build's own report (`buildNNN.md`), copied verbatim from its folder. Builds 500–504 are the Build-500 milestone: Key 6.0, the 40-entry atlas, the seam preprint v2, the clean gate to 502 and the loot box.",
     '', '## Contents', '']
L += [f'- Build {475 + i}: `{d}/`' for i, d in enumerate(F)]
L += ['', '']
body = []
for i, d in enumerate(F):
    body.append('---\n\n' + open(path(d, 475 + i)).read().rstrip('\n') + '\n')
open(os.path.join(B, 'WRITEUPS_475_504.md'), 'w').write('\n'.join(L) + '\n' + '\n'.join(body))
print(f'wrote WRITEUPS_475_504.md: {len(F)} reports')
