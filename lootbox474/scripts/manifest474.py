#!/usr/bin/env python3
"""Build 474: release manifest for a v4.474 tag (text only; nothing is tagged, pushed or uploaded).
Writes lootbox474/raw/E3_release_manifest_v4_474.txt. Run from the project root after every other 474 file is final."""
import os, re, hashlib, sys
sys.dont_write_bytecode = True
ROOT = '/mnt/project-files'
key = ['seampaper473/BI_ENDED_CARRY_SEAM.tex', 'seampaper473/BI_ENDED_CARRY_SEAM.md', 'harness294/MASTER_BRIEF_278_474.md',
       'lootbox474/LOOTBOX_474.md', 'key5arena450/KEY5_SPEC.md', 'key4synthesis419/KEY4_SPEC.md',
       'readonlygate472/scripts/clean_gate472.py', 'reposync411/scripts/namescan411.py', 'harness294/blindspot_harness.py']
def num(d):
    m = re.search(r'(\d{3})$', d); return int(m.group(1)) if m else None
reports = sorted((f'{d}/build{num(d)}.md' for d in os.listdir(ROOT) if num(d) and 412 <= num(d) <= 474 and os.path.exists(f'{ROOT}/{d}/build{num(d)}.md')), key=lambda p: num(p.split('/')[0]))
L = ['# v4.474 release manifest (Volume 6, builds 412-474). SHA-256 of the files a reader needs; generated, not tagged.',
     '# Verify with: sha256sum -c (after stripping these comment lines), from the project root.', '', '## headline files']
for p in key: L.append(f'{hashlib.sha256(open(f"{ROOT}/{p}", "rb").read()).hexdigest()}  {p}')
L += ['', f'## build reports ({len(reports)})']
for p in reports: L.append(f'{hashlib.sha256(open(f"{ROOT}/{p}", "rb").read()).hexdigest()}  {p}')
L += ['', '## suggested release text',
      'v4.474: The Bi-Ended Carry Seam. Builds 412-474: Key 3.0-5.0 (5/7 strict), #406 weight >= 50 and co-weight <= D - 12,',
      'half tube H_max(23) = 258, mirror decade-17 T* = 135, four seam no-go theorems, and a zero-side-effect master gate',
      'replaying 1,285 live checks. Status tags on every claim; the two open sentences are stated, not claimed.']
open(f'{ROOT}/lootbox474/raw/E3_release_manifest_v4_474.txt', 'w').write('\n'.join(L) + '\n')
print(f'{len(key)} headline files, {len(reports)} reports')
