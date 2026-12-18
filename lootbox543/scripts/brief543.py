#!/usr/bin/env python3
"""Build 543: write harness294/MASTER_BRIEF_278_543.md = MASTER_BRIEF_278_504.md verbatim (sections 0-11, its title line excepted)
+ section 12 for 505-543.  Section 12 is raw/sec12_template.md with the Build 542 gate numbers, the verifier counts and the
B = 67 census filled in from the archive.  Adapted from lootbox504/scripts/brief504.py.
Usage: python3 -I -B lootbox543/scripts/brief543.py      (the only file it writes outside lootbox543/ is the authorized brief)"""
import os, re, json, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..'))
PF = '/mnt/project-files'
OLD = f'{PF}/harness294/MASTER_BRIEF_278_504.md'; NEW = f'{PF}/harness294/MASTER_BRIEF_278_543.md'
G = f'{PF}/cleangate542/raw/gate542'
info = json.load(open(f'{G}/gate/inner.json')); e2 = open(f'{G}/E2_clean_gate.txt').read()
files = re.search(r'real tree: (\d+) files', e2).group(1); sec_ = re.search(r'\((\d+) s\)\s*$', e2.strip()).group(1)
def vcount(folder):
    t = open(f'{PF}/{folder}/raw/verify.txt').read().strip().splitlines()[-1]
    m = re.search(r'(\d+) PASS,? (\d+) FAIL', t); return f'{m.group(1)}/{int(m.group(1)) + int(m.group(2))}'
E2 = open(f'{PF}/beam262k_537/raw/E2_table.txt').read()
r67 = [l for l in E2.splitlines() if l.startswith('67 |')][0].split('|')
tree = (f'The exact B₃,₂ cone census at B = 67 gives **Tmax(67) = {r67[1].strip()}** against T\\*(67) = {r67[5].strip()} '
        f'({r67[9].strip()}, COMPUTER-ASSISTED).')
F = {}
for d in os.listdir(PF):
    m = re.search(r'(\d{3})$', d)
    if m and 505 <= int(m.group(1)) <= 543 and os.path.isdir(f'{PF}/{d}'): F[int(m.group(1))] = d
ART = {505: 'weight-24 certificate', 506: 'stages C, D, E', 507: 'release v2 paper, PDF, supplement', 508: 'triangular join', 509: 'k-step identity',
       510: 'carry-relay identity', 511: 'all-s floor, anti-shadow', 512: 'drain recursion', 513: '`key61_arena.py`', 514: 'slack-factor theorem',
       515: 'compression wall', 516: 'τ\\* 83..86 certificates', 517: 'calendar period', 518: 'fuel gauge', 519: 'relay invariants', 520: 'ladder to K = 64',
       521: '`KEY7_SPEC.md`, `key7_arena.py`', 522: 'weight-54 batches', 523: 'sum-set sieve, ray 19', 524: 'co-weight 12 C join', 525: 'four-level lifter',
       526: '×17 lenses', 527: 'segmented three-lens join', 528: 'seven-bit census', 529: 'whole-line envelope', 530: 'fourth power sum',
       531: 'n = 69 bracket', 532: 'fat-window density, forbidden to 10⁶', 533: 'gate-pair landings', 534: 'anchored twins', 535: 'pins, strip sweep, MITM cycles',
       536: 'chain pruning bound, weight 25', 537: 'pool-free 262k beam, B = 67 census', 538: 'kin wall to t = 26, lineage chain', 539: 'atom ladder, 20 slices',
       540: '`ATLAS_1_540.md`', 541: '`BI_ENDED_CARRY_SEAM_v3.tex` / `.md`', 542: '`clean_gate542.py`, `raw/gate542/`', 543: '`LOOTBOX_543.md`, `WRITEUPS_505_543.md`, this brief'}
sec = open(f'{B}/raw/sec12_template.md').read()
rep = {'{G542_TOT}': f"{info['tot']:,}", '{G542_EXP}': f"{info['exp']:,}", '{G542_SUITES}': str(len(info['suites'])), '{G542_FILES}': f'{int(files):,}',
       '{G542_SEC}': sec_, '{B537_TREE}': tree, '{V537}': vcount('beam262k_537'), '{V541}': vcount('seampaper_v3_541'), '{V542}': vcount('cleangate542'),
       '{V543}': 'see `lootbox543/build543.md`',
       '{WHERE_ROWS}': '\n'.join(f'| {n} | `{F[n]}/` | {ART[n]} |' for n in sorted(F))}
for k, v in rep.items(): sec = sec.replace(k, v)
assert not re.search(r'\{(G542_[A-Z]+|V5\d\d|B537_TREE|WHERE_ROWS)\}', sec)
old = open(OLD).read()
t1 = '# Campaign document: Builds 278–504 (Volumes 5 and 6, through the Build-500 milestone)\n'
assert old.startswith(t1)
note = ('# Campaign document: Builds 278–543 (Volumes 5 to 8, through Key 7.0, the atlas v2 and the seam preprint v3)\n\n'
        '**Build 543 note.** This file extends `MASTER_BRIEF_278_504.md` through Build 543. That file, `MASTER_BRIEF_278_507.md` and every earlier '
        'brief are kept on disk unchanged. Everything from the next line down to the end of section 11 is the 278–504 brief, carried forward verbatim '
        '(its own title line excepted). Builds 505–543 are section 12, at the end.\n')
head = note + old[len(t1):]
open(NEW, 'w').write(head.rstrip('\n') + '\n\n' + sec.rstrip('\n') + '\n')
print(f'wrote {NEW}: {len(head) + len(sec):,} chars; gate {info["tot"]}/{info["exp"]} over {len(info["suites"])} suites, {files} files')
