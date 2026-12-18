#!/usr/bin/env python3
"""Build 474 P0: git-readiness audit of folders 412-474 and the name scan of every new markdown file.
Writes lootbox474/raw/P0_git_ready_412_474.txt and lootbox474/raw/P0_namescan.txt only. It runs no git command.
Run from the project root: python3 -I -B lootbox474/scripts/audit474.py"""
import os, re, sys, fnmatch, subprocess, importlib.util
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
ROOT = '/mnt/project-files'; OUT = f'{ROOT}/lootbox474/raw'
LIMIT = 95 * 1024 * 1024
def num(d):
    m = re.search(r'(\d{3})$', d); return int(m.group(1)) if m else None
folders = sorted((d for d in os.listdir(ROOT) if os.path.isdir(f'{ROOT}/{d}') and num(d) and 412 <= num(d) <= 474), key=num)
ign = [l.strip() for l in open(f'{ROOT}/.gitignore') if l.strip() and not l.startswith('#')]
def ignored(rel):
    base = os.path.basename(rel); parts = rel.split('/')
    for p in ign:
        if p.endswith('/') and p[:-1] in parts[:-1]: return True
        if '/' in p.rstrip('/') and rel == p: return True
        if fnmatch.fnmatch(base, p): return True
    return False
files = []
for d in folders:
    for dp, dn, fn in os.walk(f'{ROOT}/{d}'):
        for f in fn: files.append(os.path.relpath(os.path.join(dp, f), ROOT))
def probe(rel):
    p = f'{ROOT}/{rel}'; sz = os.path.getsize(p)
    with open(p, 'rb') as fh: head = fh.read(8192)
    kind = 'ELF executable' if head[:4] == b'\x7fELF' else ('binary' if b'\0' in head else 'text')
    return rel, sz, kind
with ThreadPoolExecutor(32) as ex: rows = list(ex.map(probe, files))
big = [r for r in rows if r[1] > LIMIT]
binaries = [r for r in rows if r[2] != 'text']
bin_tracked = [r for r in binaries if not ignored(r[0])]
big_tracked = [r for r in big if not ignored(r[0])]
tot = sum(r[1] for r in rows); tot_tracked = sum(r[1] for r in rows if not ignored(r[0]))
L = []
L.append('# Build 474 P0: git readiness of folders 412-474 (audit only; no git command was run)')
L.append(f'folders: {len(folders)} ({folders[0]} .. {folders[-1]}); files: {len(rows)}; bytes: {tot:,} ({tot/2**20:.1f} MiB)')
L.append(f'files above 95 MB: {len(big)}' + ''.join(f'\n   {r[0]}  {r[1]:,} bytes' for r in big))
L.append(f'binary files (ELF or NUL in the first 8 KB): {len(binaries)}')
for r in binaries: L.append(f'   {"ignored by .gitignore" if ignored(r[0]) else "WOULD BE TRACKED"}  {r[2]:15s} {r[1]:>12,}  {r[0]}')
L.append(f'binaries that the current .gitignore would let through: {len(bin_tracked)}')
L.append(f'files above 95 MB that the current .gitignore would let through: {len(big_tracked)}')
L.append(f'bytes git would track from 412-474 after .gitignore: {tot_tracked:,} ({tot_tracked/2**20:.1f} MiB)')
if bin_tracked:
    L.append('\nOptional .gitignore lines, only if you want a text-only repo (exact paths; this build did not edit .gitignore):')
    for r in bin_tracked: L.append(f'{r[0]}')
exe_tracked = [r for r in bin_tracked if r[2] == 'ELF executable' or not r[0].endswith(('.pkl', '.npy', '.json', '.gz'))]
L.append(f'stray executables or unknown binaries that would be tracked: {len(exe_tracked)}; small binary DATA files (pickle / numpy certificates) that would be tracked: {len(bin_tracked) - len(exe_tracked)}, largest {max([r[1] for r in bin_tracked] or [0]):,} bytes')
L.append('\nVERDICT: ' + ('READY: 0 stray executables and 0 files above 95 MB would be tracked; the small binary files are data outputs (pickles and numpy arrays, not programs) and are fine to track (or ignore them by the exact paths above if you prefer a text-only repo)'
                         if not exe_tracked and not big_tracked else f'NOT READY until the {len(exe_tracked) + len(big_tracked)} paths above are ignored'))
ch = [('Volume 6 Arc I: Builds 412-444 (Key 3.x, Key 4.0, the woodshop mill)', [d for d in folders if num(d) <= 444]),
      ('Volume 6 Arc II: Builds 445-468 (Key 4.1-5.0, #406 floors, tubes, beams)', [d for d in folders if 445 <= num(d) <= 468]),
      ('Volume 6 Arc III: Builds 469-474 (kin wall, mirror sieve, clean gate, seam preprint, loot box)', [d for d in folders if num(d) >= 469])]
L.append('\n# Three chaptered commits, for you to review and run by hand inside your clone of the repository.')
L.append('# Nothing below was executed. Copy the folders from the project into the clone first (same layout as Build 411).')
L.append('git status --short | head')
for i, (msg, ds) in enumerate(ch, 1):
    extra = ' harness294/MASTER_BRIEF_278_474.md' if i == 3 else ''
    L.append(f'\n# chapter {i}: {len(ds)} folders')
    L.append('git add ' + ' '.join(f'{d}/' for d in ds) + extra)
    L.append(f'git diff --cached --stat | tail -1')
    L.append(f'git commit -m "{msg}"')
L.append('\n# after all three: check, then tag and push only if you want to')
L.append('git log --oneline -n 4')
L.append('git count-objects -vH')
L.append('# git tag -a v4.474 -m "Volume 6 through Build 474: seam preprint, clean gate 1,000+ checks"')
L.append('# git push origin HEAD --tags')
open(f'{OUT}/P0_git_ready_412_474.txt', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L[:12])); print('...'); print([l for l in L if 'VERDICT' in l][0].strip())
# name scan of every new markdown file 445-474 plus the specs, the paper, the brief and the loot box
spec = importlib.util.spec_from_file_location('ns', f'{ROOT}/reposync411/scripts/namescan411.py'); ns = importlib.util.module_from_spec(spec); spec.loader.exec_module(ns)
mds = []
for d in folders:
    if num(d) >= 445:
        for dp, dn, fn in os.walk(f'{ROOT}/{d}'):
            if '/raw' in dp: continue
            mds += [os.path.relpath(os.path.join(dp, f), ROOT) for f in fn if f.endswith('.md')]
for extra in ('harness294/MASTER_BRIEF_278_474.md',):
    if os.path.exists(f'{ROOT}/{extra}'): mds.append(extra)
mds = sorted(set(mds)); tot = 0; S = []
for p in mds:
    h = ns.scan(f'{ROOT}/{p}'); tot += len(h); S.append(f'{p}: {len(h)} hits' + ''.join(f'\n   line {a}: {b!r} in ...{c}...' for a, b, c in h[:20]))
S.append(f'files scanned: {len(mds)}'); S.append('NAME SCAN ' + ('CLEAN' if tot == 0 else f'FOUND {tot}'))
open(f'{OUT}/P0_namescan.txt', 'w').write('\n'.join(S) + '\n'); print('\n'.join(S[-3:]))
