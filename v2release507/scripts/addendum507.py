#!/usr/bin/env python3
"""Build 507: write carry_seam_v4_475_507_addendum.zip, the delta between the version-1 supplement and the 507 tree.

It holds every archive file of the full 507 pack (pack507.py) that the version-1 zip (carry_seam_v4_474_supplement.zip)
does not hold or holds with a different CRC-32, under the version-1 top folder carry_seam_v4_474/archive/, so that
`unzip -q v1 && unzip -q -o addendum` gives the 507 tree. Plus README_ADDENDUM.md and prepare_gate507.sh at the top.
usage: addendum507.py V1ZIP FULL507ZIP OUTZIP"""
import os, sys, zipfile
sys.dont_write_bytecode = True
v1, full, outp = sys.argv[1:4]
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
a = {i.filename.split('/', 2)[2]: i for i in zipfile.ZipFile(v1).infolist() if i.filename.split('/')[1] == 'archive'}
fz = zipfile.ZipFile(full)
delta = [i for i in fz.infolist() if i.filename.split('/')[1] == 'archive' and not i.filename.endswith('/')
         and (i.filename.split('/', 2)[2] not in a or a[i.filename.split('/', 2)[2]].CRC != i.CRC)]
changed = sum(i.filename.split('/', 2)[2] in a for i in delta)
with zipfile.ZipFile(outp, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    z.write(os.path.join(B, 'release', 'README_ADDENDUM.md'), 'carry_seam_v4_474/README_ADDENDUM.md')
    z.write(os.path.join(B, 'scripts', 'prepare_gate507.sh'), 'carry_seam_v4_474/prepare_gate507.sh')
    for i in delta:
        z.writestr('carry_seam_v4_474/archive/' + i.filename.split('/', 2)[2], fz.read(i), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
print(f'{len(delta)} archive files ({changed} changed from version 1, {len(delta) - changed} new), zip {os.path.getsize(outp)/1e6:.2f} MB')
