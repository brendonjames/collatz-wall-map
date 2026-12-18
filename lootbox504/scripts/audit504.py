#!/usr/bin/env python3
"""Build 504 P0: git-readiness audit of folders 475-504, the name scan of every new .md/.tex (475-504 + the new brief),
and a SHA-256 manifest for the Zenodo v2 upload. Reads the archive; writes only lootbox504/raw/. It runs no git command.
Usage: python3 -I -B lootbox504/scripts/audit504.py"""
import os, re, sys, fnmatch, hashlib, importlib.util
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(os.path.join(HERE, '..', 'raw'))
ROOT = '/mnt/project-files'; LIMIT = 95 * 1024 * 1024
def num(d):
    m = re.search(r'(\d{3})$', d); return int(m.group(1)) if m else None
folders = sorted((d for d in os.listdir(ROOT) if os.path.isdir(f'{ROOT}/{d}') and num(d) and 475 <= num(d) <= 504 and d != 'zenodopack475'), key=lambda d: (num(d), d))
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
L = ['# Build 504 P0: git readiness of folders 475-504 (audit only; no git command was run)',
     f'folders: {len(folders)} ({folders[0]} .. {folders[-1]}); zenodopack475/ is a staging folder from Build 475 and is listed separately below',
     f'files: {len(rows)}; bytes: {tot:,} ({tot/2**20:.1f} MiB)', f'files above 95 MB: {len(big)}' + ''.join(f'\n   {r[0]}  {r[1]:,} bytes' for r in big),
     f'.pyc / __pycache__ entries: {len(pyc)}', f'binary files (ELF or NUL in the first 8 KB): {len(binaries)}']
for r in binaries: L.append(f'   {"ignored by .gitignore" if ignored(r[0]) else "WOULD BE TRACKED"}  {r[2]:15s} {r[1]:>12,}  {r[0]}')
L += [f'binaries that the current .gitignore would let through: {len(bin_tracked)}', f'files above 95 MB that the current .gitignore would let through: {len(big_tracked)}',
      f'bytes git would track from 475-504 after .gitignore: {tot_tracked:,} ({tot_tracked/2**20:.1f} MiB)']
exe_tracked = [r for r in bin_tracked if r[2] == 'ELF executable' or not r[0].endswith(('.pkl', '.npy', '.json', '.gz'))]
if bin_tracked:
    L.append('\nOptional .gitignore lines, only if you want a text-only repo (exact paths; this build did not edit .gitignore):')
    L += [r[0] for r in bin_tracked]
ready = not exe_tracked and not big_tracked and not pyc
L.append('\nVERDICT: ' + ('READY: 0 stray executables, 0 .pyc and 0 files above 95 MB would be tracked' if ready else f'NOT READY: {len(exe_tracked)} executables/unknown binaries, {len(big_tracked)} oversize files, {len(pyc)} bytecode entries'))
zp = [os.path.relpath(os.path.join(dp, f), ROOT) for dp, dn, fn in os.walk(f'{ROOT}/zenodopack475') for f in fn] if os.path.isdir(f'{ROOT}/zenodopack475') else []
L.append(f'\nzenodopack475/: {len(zp)} files, {sum(os.path.getsize(f"{ROOT}/{p}") for p in zp):,} bytes (Build 475 staging pack; commit it with chapter 1 or leave it out, your call)')
ch = [('Volume 7 Arc I: Builds 475-489 (Key 6 gears, seam checkpoint, #406 weight 52 and ray 18)', [d for d in folders if num(d) <= 489]),
      ('Volume 7 Arc II: Builds 490-499 (gap proof, swap gap, mirror machines, streaming beam, kin lattice)', [d for d in folders if 490 <= num(d) <= 499]),
      ('Volume 7 Arc III: Builds 500-504 (Key 6.0, atlas, seam preprint v2, clean gate to 502, loot box)', [d for d in folders if num(d) >= 500])]
L += ['\n# Three chaptered commits, for you to review and run by hand inside your clone of the repository.',
      '# Nothing below was executed. Copy the folders from the project into the clone first (same layout as Build 411).', 'git status --short | head']
for i, (msg, ds) in enumerate(ch, 1):
    extra = ' harness294/MASTER_BRIEF_278_504.md' if i == 3 else ''
    L += [f'\n# chapter {i}: {len(ds)} folders', 'git add ' + ' '.join(f'{d}/' for d in ds) + extra, 'git diff --cached --stat | tail -1', f'git commit -m "{msg}"']
L += ['\n# after all three: check, then tag and push only if you want to', 'git log --oneline -n 4', 'git count-objects -vH',
      '# git tag -a v4.504 -m "Volume 7 through Build 504: Key 6.0, atlas, seam preprint v2, clean gate to 502"', '# git push origin HEAD --tags']
open(f'{OUT}/P0_git_ready_475_504.txt', 'w').write('\n'.join(L) + '\n')
print([l for l in L if l.startswith('\nVERDICT') or l.startswith('VERDICT')][0].strip())
# name scan: every .md and .tex in 475-504 (raw/ excluded) + the new brief; the author/DOI lines of seampaper_v2_502 are exempt by rule
spec = importlib.util.spec_from_file_location('ns', f'{ROOT}/reposync411/scripts/namescan411.py'); ns = importlib.util.module_from_spec(spec); spec.loader.exec_module(ns)
docs = sorted({r[0] for r in rows if r[0].endswith(('.md', '.tex')) and '/raw/' not in r[0]} | {'harness294/MASTER_BRIEF_278_504.md'})
S = []; hits = 0
for p in docs:
    h = ns.scan(f'{ROOT}/{p}'); hits += len(h); S.append(f'{p}: {len(h)} hits' + ''.join(f'\n   line {a}: {b!r}' for a, b, c in h[:20]))
S += [f'files scanned: {len(docs)} (.md and .tex in 475-504, raw/ excluded, plus harness294/MASTER_BRIEF_278_504.md)', 'NAME SCAN ' + ('CLEAN' if hits == 0 else f'FOUND {hits}')]
open(f'{OUT}/P0_namescan.txt', 'w').write('\n'.join(S) + '\n'); print(S[-2]); print(S[-1])
# SHA-256 manifest for the Zenodo v2 upload (concept 10.5281/zenodo.25303789; v1 10.5281/zenodo.25303790)
def sha(p): return hashlib.sha256(open(f'{ROOT}/{p}', 'rb').read()).hexdigest()
key = ['seampaper_v2_502/BI_ENDED_CARRY_SEAM_v2.tex', 'seampaper_v2_502/BI_ENDED_CARRY_SEAM_v2.md', 'seampaper473/BI_ENDED_CARRY_SEAM.tex',
       'key6milestone500/KEY6_SPEC.md', 'key6milestone500/scripts/key6_arena.py', 'hundreds501/ATLAS_1_500.md', 'hundreds501/scripts/atlas_verify501.py',
       'cleangate503/scripts/clean_gate503.py', 'harness294/MASTER_BRIEF_278_504.md', 'lootbox504/LOOTBOX_504.md', 'reposync411/scripts/namescan411.py', 'harness294/blindspot_harness.py']
reports = sorted((f'{d}/build{num(d)}.md' for d in folders if os.path.exists(f'{ROOT}/{d}/build{num(d)}.md')), key=lambda p: num(p.split('/')[0]))
M = ['# Zenodo v2 manifest: The Bi-Ended Carry Seam, version 2 (builds 278-504). SHA-256, generated, nothing uploaded.',
     '# Concept DOI 10.5281/zenodo.25303789; version 1 is 10.5281/zenodo.25303790. Author: Brendon James Thomson.',
     '# Verify with: sha256sum -c (after stripping comment lines), from the project root.', '', '## headline files']
M += [f'{sha(p)}  {p}' for p in key if os.path.exists(f'{ROOT}/{p}')]
M += ['', f'## build reports 475-504 ({len(reports)})'] + [f'{sha(p)}  {p}' for p in reports]
miss = [p for p in key if not os.path.exists(f'{ROOT}/{p}')]
if miss: M += ['', '## not yet present when this manifest was made'] + miss
open(f'{OUT}/E3_zenodo_v2_manifest.txt', 'w').write('\n'.join(M) + '\n')
print(f'manifest: {len(key) - len(miss)} headline files, {len(reports)} reports' + (f', missing {miss}' if miss else ''))
