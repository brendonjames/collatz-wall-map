#!/usr/bin/env python3
"""Build 551: combine the build reports 544-551 into milestone551/WRITEUPS_544_551.md (header, contents, each buildNNN.md verbatim,
in order).  Adapted from lootbox543/scripts/writeups543.py.  Folders are looked up next to this build first, then in /mnt/project-files.
Usage: python3 -I -B milestone551/scripts/writeups551.py"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); ARCH = os.path.abspath(os.path.join(B, '..'))
PF = '/mnt/project-files'
F = {}
for root in (ARCH, PF):
    for d in os.listdir(root):
        m = re.search(r'(\d{3})$', d)
        if m and 544 <= int(m.group(1)) <= 551 and os.path.isdir(f'{root}/{d}') and int(m.group(1)) not in F: F[int(m.group(1))] = (root, d)
def path(n): return f'{F[n][0]}/{F[n][1]}/build{n}.md'
L = ['# Write-ups for builds 544–551, in order', '',
     "Each build's own report (`buildNNN.md`), copied verbatim from its folder. Builds 544–550 are the eight-build heavyweight run "
     "(the calendar, Rung 3a, co-weight 12, the n = 70 dip, three-bit weight 4, weight 54 and the 47 cell, seven-bit weight 3); "
     "551 is Key 7.1, the atlas to 550, the clean gate and this bundle.", '', '## Contents', '']
have = [n for n in range(544, 552) if n in F and os.path.exists(path(n))]
for n in range(544, 552):
    L.append(f'- Build {n}: `{F[n][1]}/`' if n in have else f'- Build {n}: absent (no folder or no report)')
L += ['', '']
body = ['---\n\n' + open(path(n)).read().rstrip('\n') + '\n' for n in have]
open(os.path.join(B, 'WRITEUPS_544_551.md'), 'w').write('\n'.join(L) + '\n' + '\n'.join(body))
print(f'wrote WRITEUPS_544_551.md: {len(have)} reports, absent: {[n for n in range(544, 552) if n not in have]}')
