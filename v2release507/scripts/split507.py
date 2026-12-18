#!/usr/bin/env python3
"""Build 507: split carry_seam_v4_507_supplement.zip into two zips of at most 60 MB each, for Zenodo's web uploader.

Part 1: the headline files, every archive folder without a build number, and builds 1-342.
Part 2: builds 343-507.
A folder's build is the number at the end of its name (zipper137 -> 137). Every member goes to exactly one part, byte for
byte (CRC-32 checked), so unzipping both into one folder gives back the full tree.
The split is at 342/343 and not at 444/445 because builds 1-444 come to about 71 MB compressed; 1-342 is about 56 MB.
usage: split507.py FULLZIP OUTDIR"""
import os, re, sys, zipfile
sys.dont_write_bytecode = True
full, outdir = sys.argv[1], sys.argv[2]
P1 = os.path.join(outdir, 'carry_seam_v4_507_part1_core_and_1_342.zip')
P2 = os.path.join(outdir, 'carry_seam_v4_507_part2_builds_343_507.zip')
def part(name):
    p = name.split('/')
    if len(p) > 3 and p[1] == 'archive' and (m := re.search(r'(\d+)$', p[2])) and int(m.group(1)) >= 343: return 2
    return 1
src = zipfile.ZipFile(full); n = {1: 0, 2: 0}
with zipfile.ZipFile(P1, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z1, zipfile.ZipFile(P2, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z2:
    for i in src.infolist():
        k = part(i.filename); (z1 if k == 1 else z2).writestr(i, src.read(i), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9); n[k] += 1
a, b = zipfile.ZipFile(P1), zipfile.ZipFile(P2)
names = {i.filename: i.CRC for i in src.infolist()}
got = {i.filename: i.CRC for i in a.infolist()}; got2 = {i.filename: i.CRC for i in b.infolist()}
assert not set(got) & set(got2) and {**got, **got2} == names, 'split lost or changed a member'
for p in (P1, P2):
    assert os.path.getsize(p) <= 60e6, f'{p} is over 60 MB'
    print(f'{os.path.basename(p)}: {len(zipfile.ZipFile(p).namelist())} files, {os.path.getsize(p)/1e6:.1f} MB')
print(f'all {len(names)} members of the full zip, each in exactly one part, CRC-32 identical')
