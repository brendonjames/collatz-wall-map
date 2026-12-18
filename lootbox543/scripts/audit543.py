#!/usr/bin/env python3
"""Build 543 P0 (copied from lootbox504/scripts/audit504.py, ranges and file lists adapted): git-readiness audit of folders 505-543,
the name scan of every new .md/.tex (505-543 + the new brief), and a SHA-256 manifest for a Zenodo v3 upload. Reads the archive; writes only lootbox543/raw/. It runs no git command.
Usage: python3 -I -B lootbox543/scripts/audit543.py"""
import os, re, sys, fnmatch, hashlib, importlib.util
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(os.path.join(HERE, '..', 'raw'))
ROOT = '/mnt/project-files'; LIMIT = 95 * 1024 * 1024
def num(d):
    m = re.search(r'(\d{3})$', d); return int(m.group(1)) if m else None
folders = sorted((d for d in os.listdir(ROOT) if os.path.isdir(f'{ROOT}/{d}') and num(d) and 505 <= num(d) <= 543), key=lambda d: (num(d), d))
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
big = [r for r in rows if r[1] > LIMIT]; binaries = [r for r in rows if r[2] != 'text']
bin_tracked = [r for r in binaries if not ignored(r[0])]; big_tracked = [r for r in big if not ignored(r[0])]
pyc = [r for r in rows if r[0].endswith('.pyc') or '__pycache__' in r[0]]
tot = sum(r[1] for r in rows); tot_tracked = sum(r[1] for r in rows if not ignored(r[0]))
L = ['# Build 543 P0: git readiness of folders 505-543 (audit only; no git command was run)',
     f'folders: {len(folders)} ({folders[0]} .. {folders[-1]})',
     f'files: {len(rows)}; bytes: {tot:,} ({tot/2**20:.1f} MiB)', f'files above 95 MB: {len(big)}' + ''.join(f'\n   {r[0]}  {r[1]:,} bytes' for r in big),
     f'.pyc / __pycache__ entries: {len(pyc)}', f'binary files (ELF or NUL in the first 8 KB): {len(binaries)}']
for r in binaries: L.append(f'   {"ignored by .gitignore" if ignored(r[0]) else "WOULD BE TRACKED"}  {r[2]:15s} {r[1]:>12,}  {r[0]}')
L += [f'binaries that the current .gitignore would let through: {len(bin_tracked)}', f'files above 95 MB that the current .gitignore would let through: {len(big_tracked)}',
      f'bytes git would track from 505-543 after .gitignore: {tot_tracked:,} ({tot_tracked/2**20:.1f} MiB)']
exe_tracked = [r for r in bin_tracked if r[2] == 'ELF executable' or not r[0].endswith(('.pkl', '.npy', '.json', '.gz', '.pdf', '.zip'))]
# Build 543: .pdf and .zip are known release artefacts (507's paper and supplement), not stray executables; they are listed, sized and left to you
rel = [r for r in bin_tracked if r[0].endswith(('.pdf', '.zip'))]
if rel: L.append(f'release artefacts (.pdf / .zip) that would be tracked: {len(rel)}, {sum(r[1] for r in rel):,} bytes; each is under 95 MB, so a plain push accepts them; Git LFS or the .gitignore lines below are your call')
if bin_tracked:
    L.append('\nOptional .gitignore lines, only if you want a text-only repo (exact paths; this build did not edit .gitignore):')
    L += [r[0] for r in bin_tracked]
ready = not exe_tracked and not big_tracked and not pyc
L.append('\nVERDICT: ' + ('READY: 0 stray executables, 0 .pyc and 0 files above 95 MB would be tracked' + (f' ({len(rel)} release artefacts listed above)' if rel else '') if ready else f'NOT READY: {len(exe_tracked)} executables/unknown binaries, {len(big_tracked)} oversize files, {len(pyc)} bytecode entries'))
ch = [('Volume 8 Arc I: Builds 505-521 (weight 24 and six-bit closures, release v2, Keys 6.1 and 7.0)', [d for d in folders if num(d) <= 521]),
      ('Volume 8 Arc II: Builds 522-539 (#406 floors, rays and lenses, tubes, swap strip, beams, kin wall, atom ladder)', [d for d in folders if 522 <= num(d) <= 539]),
      ('Volume 8 Arc III: Builds 540-543 (atlas v2, seam preprint v3, clean gate to 541, loot box)', [d for d in folders if num(d) >= 540])]
L += ['\n# Three chaptered commits, for you to review and run by hand inside your clone of the repository.',
      '# Nothing below was executed. Copy the folders from the project into the clone first (same layout as Build 411).', 'git status --short | head']
for i, (msg, ds) in enumerate(ch, 1):
    extra = ' harness294/MASTER_BRIEF_278_543.md' if i == 3 else ''
    L += [f'\n# chapter {i}: {len(ds)} folders', 'git add ' + ' '.join(f'{d}/' for d in ds) + extra, 'git diff --cached --stat | tail -1', f'git commit -m "{msg}"']
L += ['\n# after all three: check, then tag and push only if you want to', 'git log --oneline -n 4', 'git count-objects -vH',
      '# git tag -a v5.543 -m "Volume 8 through Build 543: Keys 6.1 and 7.0, atlas v2, seam preprint v3, clean gate to 541"', '# git push origin HEAD --tags']
open(f'{OUT}/P0_git_ready_505_543.txt', 'w').write('\n'.join(L) + '\n')
print([l for l in L if l.startswith('\nVERDICT') or l.startswith('VERDICT')][0].strip())
# name scan: every .md and .tex in 505-543 (raw/ excluded) + the new brief; the author/DOI lines of seampaper_v3_541 are exempt by rule
spec = importlib.util.spec_from_file_location('ns', f'{ROOT}/reposync411/scripts/namescan411.py'); ns = importlib.util.module_from_spec(spec); spec.loader.exec_module(ns)
docs = sorted({r[0] for r in rows if r[0].endswith(('.md', '.tex')) and '/raw/' not in r[0]} | {'harness294/MASTER_BRIEF_278_543.md'})
S = []; hits = 0
for p in docs:
    h = ns.scan(f'{ROOT}/{p}'); hits += len(h); S.append(f'{p}: {len(h)} hits' + ''.join(f'\n   line {a}: {b!r}' for a, b, c in h[:20]))
S += [f'files scanned: {len(docs)} (.md and .tex in 505-543, raw/ excluded, plus harness294/MASTER_BRIEF_278_543.md)', 'NAME SCAN ' + ('CLEAN' if hits == 0 else f'FOUND {hits}')]
open(f'{OUT}/P0_namescan.txt', 'w').write('\n'.join(S) + '\n'); print(S[-2]); print(S[-1])
# SHA-256 manifest for a Zenodo v3 upload (concept 10.5281/zenodo.25303789; v1 10.5281/zenodo.25303790)
def sha(p): return hashlib.sha256(open(f'{ROOT}/{p}', 'rb').read()).hexdigest()
key = ['seampaper_v3_541/BI_ENDED_CARRY_SEAM_v3.tex', 'seampaper_v3_541/BI_ENDED_CARRY_SEAM_v3.md', 'seampaper_v2_502/BI_ENDED_CARRY_SEAM_v2.tex',
       'key7arena521/KEY7_SPEC.md', 'key7arena521/scripts/key7_arena.py', 'key61arena513/scripts/key61_arena.py', 'atlasv2_540/ATLAS_1_540.md', 'atlasv2_540/scripts/atlas_verify540.py',
       'cleangate542/scripts/clean_gate542.py', 'harness294/MASTER_BRIEF_278_543.md', 'lootbox543/LOOTBOX_543.md', 'lootbox543/WRITEUPS_505_543.md', 'reposync411/scripts/namescan411.py', 'harness294/blindspot_harness.py']
reports = sorted((f'{d}/build{num(d)}.md' for d in folders if os.path.exists(f'{ROOT}/{d}/build{num(d)}.md')), key=lambda p: num(p.split('/')[0]))
M = ['# Zenodo v3 manifest: The Bi-Ended Carry Seam, version 3 (builds 278-543). SHA-256, generated, nothing uploaded.',
     '# Concept DOI 10.5281/zenodo.25303789; version 1 is 10.5281/zenodo.25303790. Author: Brendon James Thomson.',
     '# Verify with: sha256sum -c (after stripping comment lines), from the project root.', '', '## headline files']
M += [f'{sha(p)}  {p}' for p in key if os.path.exists(f'{ROOT}/{p}')]
M += ['', f'## build reports 505-543 ({len(reports)})'] + [f'{sha(p)}  {p}' for p in reports]
miss = [p for p in key if not os.path.exists(f'{ROOT}/{p}')]
if miss: M += ['', '## not yet present when this manifest was made'] + miss
open(f'{OUT}/E3_zenodo_v3_manifest.txt', 'w').write('\n'.join(M) + '\n')
print(f'manifest: {len(key) - len(miss)} headline files, {len(reports)} reports' + (f', missing {miss}' if miss else ''))
