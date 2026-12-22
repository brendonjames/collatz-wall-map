"""Build 551: derive ATLAS_1_550.md from atlasv2_540/ATLAS_1_540.md by anchored edits.

    python3 -I -B make_atlas551.py        writes ../ATLAS_1_550.md

Every Build-540 entry (I.1 .. V.10) is carried word for word. New entries are appended as .11/.12 in
their chapters, the freshness table and the one table gain rows, and Chapter VI is updated where a
Build 544-550 run moved a sentence. The 548/549/550 blocks are read from those builds' own reports'
outcomes (filled in by hand below, then cross-checked by atlas_verify551.py)."""
import sys
sys.dont_write_bytecode = True
import os
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.abspath(os.path.join(HERE, '..'))
ARCH = os.path.abspath(os.path.join(BASE, '..'))
def A(*a):
    p = os.path.join(ARCH, *a)
    return p if os.path.exists(p) else os.path.join('/mnt/project-files', *a)
src = open(A('atlasv2_540', 'ATLAS_1_540.md')).read()
sys.path.insert(0, HERE)
from atlas551_text import NEW, FRESH, VI_REPLACE, VI_ADD, TABLE, HEAD, INTRO, REPRO

def sub(s, old, new, count=1):
    assert s.count(old) == count, (old[:60], s.count(old))
    return s.replace(old, new)

s = src
s = sub(s, s.split('\n', 1)[0], HEAD)
intro_old = s.split('\n')[2]
nnew = sum(len(v) for v in NEW.values())
s = sub(s, intro_old, INTRO.replace('NNEW', ['no', 'one', 'two', 'three', 'four', 'five', 'six'][nnew]))
# new entries: insert before the '---' that closes each chapter
for chap, nxt in (('II', '## Chapter III.'), ('III', '## Chapter IV.'), ('V', '## Freshness')):
    block = ''.join(NEW.get(chap, []))
    if not block: continue
    i = s.index(nxt); j = s.rindex('\n---\n', 0, i)
    s = s[:j] + '\n' + block.rstrip('\n') + '\n' + s[j:]
# freshness rows
i = s.index('## Freshness'); j = s.index('\n\n## Chapter VI', i)
s = s[:j] + '\n' + '\n'.join(FRESH) + s[j:]
for old, new in VI_REPLACE: s = sub(s, old, new)
i = s.index('## One table')
s = s[:i] + ''.join(VI_ADD) + s[i:]
# one table rows go right after the chapter's last row
for after, rows in TABLE:
    s = sub(s, after, after + '\n' + '\n'.join(rows))
i = s.index('## Reproducing the atlas')
s = s[:i] + REPRO
open(os.path.join(BASE, 'ATLAS_1_550.md'), 'w').write(s)
print('wrote ATLAS_1_550.md', len(s), 'chars')
