#!/usr/bin/env python3
"""Build 543: combine the build reports 505-543 into lootbox543/WRITEUPS_505_543.md (header, contents, each buildNNN.md verbatim,
in order; a number with no folder or no report is listed as absent and skipped).  Adapted from lootbox504/scripts/writeups504.py.
Usage: python3 -I -B lootbox543/scripts/writeups543.py   (reads the archive, plus this folder's own build543.md)"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); PF = '/mnt/project-files'
F = {}
for d in os.listdir(PF):
    m = re.search(r'(\d{3})$', d)
    if m and 505 <= int(m.group(1)) <= 543 and os.path.isdir(f'{PF}/{d}'): F.setdefault(int(m.group(1)), []).append(d)
assert all(len(v) == 1 for v in F.values()), F
def path(n): return os.path.join(B, 'build543.md') if n == 543 else f'{PF}/{F[n][0]}/build{n}.md'
L = ['# Write-ups for builds 505–543, in order', '',
     "Each build's own report (`buildNNN.md`), copied verbatim from its folder. Builds 505–507 close weight 24 and six-bit weight 3 and ship version 2; "
     "508–521 are Keys 6.1 and 7.0; 522–539 are the harvest builds; 540–543 are the atlas v2, the seam preprint v3, the clean gate to 541 and this loot box.",
     '', '## Contents', '']
have = [n for n in range(505, 544) if n in F and os.path.exists(path(n))]
for n in range(505, 544):
    L.append(f'- Build {n}: `{F[n][0]}/`' if n in have else f'- Build {n}: absent (no folder or no report)')
L += ['', '']
body = ['---\n\n' + open(path(n)).read().rstrip('\n') + '\n' for n in have]
open(os.path.join(B, 'WRITEUPS_505_543.md'), 'w').write('\n'.join(L) + '\n' + '\n'.join(body))
print(f'wrote WRITEUPS_505_543.md: {len(have)} reports, absent: {[n for n in range(505, 544) if n not in have]}')
