#!/usr/bin/env python3
"""Build 504: write harness294/MASTER_BRIEF_278_504.md = MASTER_BRIEF_278_474.md verbatim (sections 0-10) + section 11 for 475-504.
Section 11 is raw/sec11_template.md with the Build 503 gate numbers filled in from cleangate503/raw/gate503/.
Usage: python3 -I -B lootbox504/scripts/brief504.py      (the only file it writes outside lootbox504/ is the authorized brief)"""
import os, re, json, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..'))
PF = '/mnt/project-files'
OLD = f'{PF}/harness294/MASTER_BRIEF_278_474.md'; NEW = f'{PF}/harness294/MASTER_BRIEF_278_504.md'
G = f'{PF}/cleangate503/raw/gate503'
info = json.load(open(f'{G}/gate/inner.json')); e2 = open(f'{G}/E2_clean_gate.txt').read()
files = re.search(r'real tree: (\d+) files', e2).group(1)
WHERE = [(475, 'cofactor475', 'word bijection, switch refund, gap-12 ladder'), (476, 'horizonfree476', 'sliding-height Q_k tables'),
         (477, 'rho4shot477', 'ρ⁴ shot bound, exact calendar'), (478, 'freecap8_478', 'size cap, exhaustive caps, τ\\* to 82'),
         (479, 'aperiodic479', 'projected switch cube'), (480, 'seamcheck480', '`seam55_check.py`'), (481, 'r5clash481', '3-adic window, a ≡ 0 mod 1458 sweep'),
         (482, 'fast108_482', 'weight 52 certificate'), (483, 'ray16_483', 'shadow ray ≥ 18'), (484, 'coweight12leaves_484', 'leaf-job profile'),
         (485, 'twobit10board_485', 'deep-prime hunt to 10¹²'), (486, 'sixbit480_486', 'six-bit stages A and B'), (487, 'nafpoly487', 'carry-machine polynomials'),
         (488, 'alldoverlap488', 'window theorem'), (489, 'highcoset489', 'FFT ρ_k to k = 14'), (490, 'dbnsdip490', 'largest-gap proof, 65..84 brackets'),
         (491, 'door971_491', 'the (971, 1539) door'), (492, 'greedyrise492', 'forbidden set to 199,600'), (493, 'halfk24prune_493', 'birth law, K = 24 partial'),
         (494, 'openpiece494', 'open growth > q/2'), (495, 'allLgap495', 'swap gap to L = 5000'), (496, 'reson98_496', 'three mirror machines'),
         (497, 'streambeam497', 'W = 131,072 beam, cone to B = 66'), (498, 'kinlattice498', 'kin-wall word pairs'), (499, 'exactgrid499', 'pair operator, decade-18 slices'),
         (500, 'key6milestone500', '`KEY6_SPEC.md`, `key6_arena.py`'), (501, 'hundreds501', '`ATLAS_1_500.md`'), (502, 'seampaper_v2_502', '`BI_ENDED_CARRY_SEAM_v2.tex` / `.md`'),
         (503, 'cleangate503', '`clean_gate503.py`, `raw/gate503/`'), (504, 'lootbox504', '`LOOTBOX_504.md`, `WRITEUPS_475_504.md`, this brief')]
sec = open(f'{B}/raw/sec11_template.md').read()
sec = (sec.replace('{GATE_TOT}', f"{info['tot']:,}").replace('{GATE_EXP}', f"{info['exp']:,}").replace('{GATE_SUITES}', str(len(info['suites'])))
          .replace('{GATE_FILES}', f'{int(files):,}').replace('{WHERE_ROWS}', '\n'.join(f'| {n} | `{d}/` | {a} |' for n, d, a in WHERE)))
assert not re.search(r'\{(GATE_[A-Z]+|WHERE_ROWS)\}', sec)
old = open(OLD).read()
t1 = '# Campaign document: Builds 278–474 (Volumes 5 and 6)\n'
assert old.startswith(t1)
note = ('# Campaign document: Builds 278–504 (Volumes 5 and 6, through the Build-500 milestone)\n\n'
        '**Build 504 note.** This file extends `MASTER_BRIEF_278_474.md` through Build 504. That file, `MASTER_BRIEF_278_444.md` and '
        '`MASTER_BRIEF_278_410.md` are all kept on disk unchanged. Everything from the next line down to the end of section 10 is the 278–474 brief, '
        'carried forward verbatim (its own title line excepted), so its "after N" columns stop at 474. Builds 475–504 are section 11, at the end.\n')
head = note + old[len(t1):]
open(NEW, 'w').write(head.rstrip('\n') + '\n\n' + sec.rstrip('\n') + '\n')
print(f'wrote {NEW}: {len(head) + len(sec):,} chars; gate {info["tot"]}/{info["exp"]} over {len(info["suites"])} suites, {files} files')
