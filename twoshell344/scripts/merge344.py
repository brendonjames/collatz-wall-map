"""Merge chunk outputs of twoshell344 (sum per-weight / per-depth counts, max Emax, min emin, deepest = max depth then min weight, ties -> lowest chunk)."""
import sys, glob, re
files = sorted(sys.argv[1:], key=lambda f: int(re.search(r'chunk_(\d+)', f).group(1)) if 'chunk_' in f else 0)
Wc = {}; Wem = {}; Mc = {}; Me = {}; deep = None; ctr = {}
for f in files:
    for l in open(f):
        p = l.split()
        if l.startswith('W '): k = int(p[1]); Wc[k] = Wc.get(k, 0) + int(p[2]); Wem[k] = max(Wem.get(k, -1), int(p[4]))
        elif l.startswith('M '): m = int(p[1]); Mc[m] = Mc.get(m, 0) + int(p[2]); e = int(p[3]); Me[m] = min(Me.get(m, 1 << 30), e)
        elif l.startswith('deepest'):
            m = int(p[3]); w = int(p[5]); word = p[7] if len(p) > 7 else ''
            if deep is None or m > deep[0] or (m == deep[0] and w < deep[1]): deep = (m, w, word)
        elif l.startswith('twoshell344'):
            for k, v in re.findall(r'(shell nodes|roots|shell fallbacks|walks128|walk128 fallbacks) (\d+)', l): ctr[k] = ctr.get(k, 0) + int(v)
        elif l.startswith('fastcone328'):
            for k, v in re.findall(r'(capped|ffnodes) (\d+)', l): ctr[k] = ctr.get(k, 0) + int(v)
            for k, v in re.findall(r'(low-word walks|big walks) (\d+)', l): ctr[k] = ctr.get(k, 0) + int(v)
            ctr['wall'] = ctr.get('wall', 0) + float(re.search(r'wall ([\d.]+)', l).group(1))
print('merged', len(files), 'files;', ' '.join(f'{k} {v}' for k, v in ctr.items()))
cum = 0; em = -1
print('# K  nodes_w=K  nodes_<=K  Emax(K)')
for k in sorted(Wc): cum += Wc[k]; em = max(em, Wem[k]); print(f'W {k} {Wc[k]} {cum} {em}')
print('# m  nodes  emin(m)')
for m in sorted(Mc):
    if Mc[m]: print(f'M {m} {Mc[m]} {Me[m]}')
print(f'deepest m = {deep[0]} weight {deep[1]} word {deep[2]}')
