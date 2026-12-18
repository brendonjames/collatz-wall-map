#!/usr/bin/env python3
"""Build 444 P0: zero-eponym audit over every new report of the mill (build412.md .. build444.md, KEY4_SPEC.md,
LOOTBOX_444.md, harness294/MASTER_BRIEF_278_444.md) with reposync411/scripts/namescan411.py.  usage: namescan444.py OUT"""
import sys, subprocess, os, glob, re
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; OUT = sys.argv[1]
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
files = []
for n in range(412, 445):
    hit = sorted(glob.glob(f'{PF}/*/build{n}.md'))
    files.append(hit[0] if hit else f'MISSING build{n}.md')
files += [f'{PF}/key4synthesis419/KEY4_SPEC.md', f'{PF}/woodshop444/LOOTBOX_444.md', f'{PF}/harness294/MASTER_BRIEF_278_444.md']
out = []; total = 0; missing = 0
for f in files:
    if f.startswith('MISSING') or not os.path.exists(f):
        out.append(f'MISSING {f}'); missing += 1; continue
    r = subprocess.run(['python3', '-I', '-B', f'{PF}/reposync411/scripts/namescan411.py', f], capture_output=True, text=True, env=env).stdout
    m = re.search(r': (\d+) hits', r); h = int(m.group(1)) if m else -1
    total += h if h > 0 else (0 if h == 0 else 1)
    out.append(f'{os.path.relpath(f, PF)}: {h} hits')
out.append(f'files scanned: {len(files) - missing} of {len(files)}; missing {missing}; total hits {total}')
out.append('NAME AUDIT CLEAN' if total == 0 and missing == 0 else 'NAME AUDIT FAILED')
print('\n'.join(out)); open(OUT, 'w').write('\n'.join(out) + '\n')
sys.exit(0 if total == 0 and missing == 0 else 1)
