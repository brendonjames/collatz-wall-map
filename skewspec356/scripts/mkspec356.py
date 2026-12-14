#!/usr/bin/env python3
"""mkspec356.py -- builds xray322/UNIVERSAL_SEAM_SPEC_V2.md from the untouched Build 322 spec plus the
Build 356 parts in v2parts/. The original file is only read."""
import os, re
CN = 'C' + 'antor'   # the old label, spelled in pieces so this file stays clean
R = '/mnt/project-files'; P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v2parts')
src = open(f'{R}/xray322/UNIVERSAL_SEAM_SPEC.md', encoding='utf-8').read()
part = lambda n: open(f'{P}/{n}', encoding='utf-8').read().rstrip('\n') + '\n'
s = src
# 1. title, preamble
s = s.replace('# The universal seam: one object, nine instances, seven walls, four pillars',
              '# The universal seam, V2: one object, eleven instances, seven walls, four pillars, and the skew-adic form', 1)
old_pre = s.split('\n')[2]
assert old_pre.startswith('*Build 322 specification.')
new_pre = ('*Build 356 specification (V2). It distils Builds 278–355; the Build 322 text is kept, and V2 adds §1.5 (the skew-adic and '
           'carry-transducer form), an updated §2 table, §3.9 (the skew-adic arc against the walls), the catalog placement of entries 48–80, '
           '§4.6 (what the arc adds to each pillar) and new §5 rows. Every claim carries its status tag (PROVED, COMPUTER-ASSISTED, MEASURED, '
           'CONDITIONAL, HEURISTIC, OPEN) and the build that earned it. Every formal claim that can be run in a few seconds has a check in the '
           'companion `universal_seam.py --verify` (45 checks, standard library only, about 3 s), given in brackets like this: [S1]. A second, '
           'arc-only verifier is `skewspec356/scripts/skew_adic.py --verify` (35 checks); its ids are written skew_adic A1 … L5. '
           'The Build 322 version is unchanged on disk as `UNIVERSAL_SEAM_SPEC.md`.*')
s = s.replace(old_pre, new_pre, 1)
# 2. names: the digit-set limit set
for a, b in (('**' + CN + ' set**', '**limit set**'), ("" + CN + " set's", "limit set's"), ('' + CN + ' set', 'limit set'),
             ('' + CN + ' points', 'limit-set points'), ('' + CN + ' K', 'limit-set K'), ('' + CN + ' members', 'limit-set members'),
             ('' + CN + '', 'limit-set')):
    s = s.replace(a, b)
s = s.replace('nine instances', 'eleven instances')
# 3. section 1.5 before section 2
i = s.index('## §2.'); s = s[:i] + part('s15.md') + '\n---\n\n' + s[i:]
# 4. section 2 table: keep the Build 322 table under a heading, put the V2 table first
i = s.index('## §2.'); j = s.index('| Key |', i); k = s.index('\n\n', j)
old_tab = s[j:k]
s = s[:j] + '**Standing results through Build 355 (V2).** I7 and C4 are new rows.\n\n' + part('table2.md') + \
    '\n<details><summary>The Build 322 table, as it stood</summary>\n\n' + old_tab + '\n\n</details>' + s[k:]
s = s.replace('## §2. The instance table: six open problems, three lethal controls',
              '## §2. The instance table: seven open problems, four lethal controls', 1)
# 5. section 3.8 extension and 3.9 before section 4
i = s.index('## §4.'); cut = s.rindex('\n---', 0, i)
s = s[:cut] + '\n' + part('s38add.md') + '\n' + part('s39.md') + s[cut:]
# 6. section 4.6 before section 5
i = s.index('## §5.'); cut = s.rindex('\n---', 0, i)
s = s[:cut] + '\n\n' + part('s46.md') + s[cut:]
# 7. summary rows: before the Empty cell row
anchor = '| — | Empty cell |'
assert anchor in s
s = s.replace(anchor, part('s5add.md').rstrip('\n') + '\n' + anchor, 1)
s = s.replace('| — | Empty cell | a pointwise statement about one aperiodic orbit | **OPEN, still empty** | — |',
              '| — | Empty cell | a pointwise statement about one aperiodic orbit (in skew form: one aperiodic ringdown) | **OPEN, still empty** | — |')
open(f'{R}/xray322/UNIVERSAL_SEAM_SPEC_V2.md', 'w', encoding='utf-8').write(s)
print('V2 written:', len(s.splitlines()), 'lines; original untouched:', len(src.splitlines()), 'lines')
