#!/usr/bin/env python3
"""Build 551: write harness294/MASTER_BRIEF_278_551.md = a Build 551 note + MASTER_BRIEF_278_543.md carried verbatim (minus its own
title line) + section 13 (Builds 544-551).  The 548 line is read from that build's own raw record.
Usage: python3 -I -B milestone551/scripts/brief551.py [OUT]   (default: harness294/MASTER_BRIEF_278_551.md next to this build)"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); ARCH = os.path.abspath(os.path.join(B, '..'))
def A(*a):
    p = os.path.join(ARCH, *a)
    return p if os.path.exists(p) else os.path.join('/mnt/project-files', *a)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ARCH, 'harness294', 'MASTER_BRIEF_278_551.md')
old = open(A('harness294', 'MASTER_BRIEF_278_543.md')).read()
title_old, rest = old.split('\n', 1)
sys.path.insert(0, HERE)
from brief551_text import S13, note, NEWTITLE
s = NEWTITLE + '\n\n' + note() + '\n' + rest.rstrip('\n') + '\n\n' + S13()
open(OUT, 'w').write(s)
print(f'wrote {OUT}: {len(s)} chars, {s.count(chr(10))} lines')
