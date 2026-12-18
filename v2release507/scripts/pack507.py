#!/usr/bin/env python3
"""Build 507: write carry_seam_v4_507_supplement.zip (build 475's pack475.py, carried forward to the 1-507 archive).

Layout inside the zip:
  carry_seam_v4_507/            the headline files, flat, plus README_SUPPLEMENT.md and prepare_gate507.sh
  carry_seam_v4_507/archive/    the clean project tree (put it at /mnt/project-files to run the gate)
Excluded (the .gitignore rules, as in 475): .git, __pycache__/, *.pyc, *.pyo, *.o, *.so, *.dylib, *.dSYM/, *.out, a.out,
every ELF executable, editor scratch, uploads/, and every *.zip (the v1 supplement in zenodopack475/, the writeups zip,
and this build's own release/ folder). *.bin files are data, so only the ones a gate suite reads are kept (KEEPBIN).
Two narrow exceptions and trims, as in 475:
  KEEPPYC  the three bytecode files that 472's verifier V8 re-hashes in its seeded sample of 300 archive files;
  SKIPPATH large raw dumps that no gate suite reads and that 472's V8 sample does not include (475's list, plus
           sparsetape429's E1a_gcd.txt and rho4shot477's three j = 5 calendars, which only analysis scripts read).
usage: pack507.py OUTZIP [ROOT]"""
import os, re, sys, zipfile
sys.dont_write_bytecode = True
args = [a for a in sys.argv[1:] if not a.startswith('--')]
OUTZIP = args[0]
ROOT = args[1] if len(args) > 1 else '/mnt/project-files'
TOP = 'carry_seam_v4_507'
B = f'{ROOT}/v2release507'
HEAD = [f'{B}/BI_ENDED_CARRY_SEAM_v2.tex', f'{B}/BI_ENDED_CARRY_SEAM_v2.md', f'{B}/ATLAS_1_506.md',
        f'{ROOT}/harness294/MASTER_BRIEF_278_507.md', f'{ROOT}/lootbox504/LOOTBOX_504.md',
        f'{ROOT}/key6milestone500/KEY6_SPEC.md', f'{ROOT}/lootbox504/raw/E3_zenodo_v2_manifest.txt',
        f'{B}/release/README_SUPPLEMENT.md', f'{B}/scripts/prepare_gate507.sh', f'{B}/raw/gate507/E2_clean_gate.txt']
SKIPDIR = {'.git', '__pycache__', 'uploads'}
SKIPEXT = ('.pyc', '.pyo', '.o', '.so', '.dylib', '.bin', '.out', '.swp', '~', '.zip')
SKIPNAME = {'a.out', '.DS_Store'}
KEEPBIN = {'tankdisp435/raw/P0_b5_res.bin', 'tankdisp435/raw/P0_relay9_res.bin',
           'parkfree467/raw/E1_tank38_prefix.bin', 'slackspec134/raw/m_k13.bin',
           'reson98_496/raw/E1_m54_prefix.bin', 'reson98_496/raw/E1_m74_prefix.bin', 'reson98_496/raw/E1_m98_prefix.bin'}
KEEPPYC = {'thetacouple369/scripts/__pycache__/lib339.cpython-313.pyc',
           'threeswitch335/scripts/__pycache__/joint335.cpython-313.pyc',
           'primerelay333/scripts/__pycache__/expsolve333.cpython-313.pyc'}
SKIPPATH = re.compile(r'^(deeplean202/raw/long_K34\.txt|k30spike176/raw/long_K3[02]\.txt|zipper137/raw/scan_(hw|real)_K\d+\.npz'
                      r'|leakledger177/raw/A_j0\.txt|audit199/raw/fam_K32\.txt|shadowcyc141/raw/grid141\.txt'
                      r'|tuberenewal346/raw/E2_B5_steps\.txt\.gz'
                      r'|sparsetape429/raw/E1a_gcd\.txt|rho4shot477/raw/cal_B(32P|32|52)_j5\.txt)$')   # 507: two more, to stay under 95 MB
def is_elf(p):
    with open(p, 'rb') as f: return f.read(4) == b'\x7fELF'
def files():
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = sorted(d for d in dn if d not in SKIPDIR and not d.endswith('.dSYM'))
        for f in sorted(fn):
            p = os.path.join(dp, f); rel = os.path.relpath(p, ROOT)
            if os.path.islink(p) or is_elf(p) or SKIPPATH.match(rel): continue
            if f in SKIPNAME or f.endswith(SKIPEXT): continue
            yield p
    for rel in sorted(KEEPBIN | KEEPPYC): yield f'{ROOT}/{rel}'
n = 0; raw = 0
with zipfile.ZipFile(OUTZIP, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for p in HEAD:
        z.write(p, f'{TOP}/{os.path.basename(p)}'); n += 1; raw += os.path.getsize(p)
    for p in files():
        z.write(p, f'{TOP}/archive/{os.path.relpath(p, ROOT)}'); n += 1; raw += os.path.getsize(p)
print(f'{n} files, {raw/2**20:.1f} MiB raw, zip {os.path.getsize(OUTZIP)/2**20:.1f} MiB ({os.path.getsize(OUTZIP)/1e6:.1f} MB)')
