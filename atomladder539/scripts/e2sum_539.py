#!/usr/bin/env python3
"""Build 539 E2 summary (copied from exactgrid499/scripts/e2sum_499.py, paths and labels adapted): resolve every candidate and overflow cell of the new decade-18 slices exactly (T* and T_cell, both
tubes, with d18sieve471's integer-bracket routines copied unchanged in tstar471_copy.py), and measure the gap T_cell - T* on the
top candidates of decades 12..17 (386's lower/upper sweeps and 471's decade-17 mirror list).  Writes raw/E2_summary.txt."""
import sys, os, glob, re
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); RAW = os.path.join(HERE, '..', 'raw')
from tstar471_copy import tstar, tcell
out = []
def say(s): out.append(s); print(s, flush=True)
bestc = (-1, 0, 0); bests = (-1, 0, 0); allrows = []
for f in sorted(glob.glob(os.path.join(RAW, 'E2_s*_m?.txt'))):
    s, mir = re.search(r'E2_s(\d+)_m(\d)\.txt', f).groups(); mir = int(mir)
    txt = open(f).read() + open(f.replace('.txt', '_ovf.txt')).read()
    head = [l for l in txt.split('\n') if l.startswith('mir')]
    if not head: say(f'slice {s} mir {mir}: INCOMPLETE'); continue
    h = head[0].split(); wall = re.search(r'wall ([\d.]+)', txt).group(1)
    rows = []
    for l in txt.split('\n'):
        w = l.split()
        if w and w[0] == 'CAND': m = int(w[1]); rows.append((m, int(w[2]), tstar(m, mir)))
        if w and w[0] == 'OVF': m = int(w[1]); rows.append((m, tcell(m, mir), tstar(m, mir)))
    allrows += [(r[0], r[1], r[2], mir, s) for r in rows]
    c = max(rows, key=lambda r: (r[1], -r[0])) if rows else None; t = max(rows, key=lambda r: (r[2], -r[0])) if rows else None
    say(f'slice [{s}e15, {int(s) + 1}e15) {"mirror" if mir else "lower "}: engine Tmax {h[8]}, overflow {h[10]}, cands+ovf {len(rows)}, wall {wall} s; '
        f'best T_cell {c[1] if c else "-"} (m {c[0] if c else "-"}), best T* {t[2] if t else "-"} (m {t[0] if t else "-"}); T* exact in slice: {bool(t) and t[2] >= 120}')
    if c and c[1] > bestc[0]: bestc = (c[1], c[0], mir)
    if t and t[2] > bests[0]: bests = (t[2], t[0], mir)
say(f'new slices: best T_cell {bestc[0]} (m {bestc[1]}, mir {bestc[2]}), best T* {bests[0]} (m {bests[1]}, mir {bests[2]})')
say(f'decade-18 certified lower bounds after 471 + 499 + 539: T_cell >= {max(137, bestc[0])}, T* >= {max(134, bests[0])}')
# gap law on deep cells: (i) every decade champion 12..17, both tubes (386's sweeps); (ii) every deep cell of 471's full
# decade-17 mirror list; (iii) every deep cell of the new decade-18 slices.  380's all-cells baseline: 38.6% at gap 2.
import collections
say('gap T_cell - T* (always >= 2):')
champ = []
for d in range(12, 18):
    for tube, mir in (('lower', 0), ('upper', 1)):
        fn = f'/mnt/project-files/mirrorbreak386/raw/E1_{tube}_d{d}.txt'
        if not os.path.exists(fn): continue
        m = int([l for l in open(fn) if l.startswith('champion')][0].split()[1])
        tc, ts = tcell(m, mir), tstar(m, mir); champ.append((d, tube, m, tc, ts))
        say(f'  decade {d} {tube} champion m {m}: T_cell {tc}, T* {ts}, gap {tc - ts}')
gc = collections.Counter(c[3] - c[4] for c in champ)
say(f'  decade champions 12..17 ({len(champ)} cells with a sweep file): gap law ' + ', '.join(f'{k}: {v}' for k, v in sorted(gc.items())) + f'; mean gap {sum(c[3] - c[4] for c in champ) / len(champ):.2f}')
def deep(rows, label):
    g = collections.Counter(r[1] - r[2] for r in rows); n = len(rows)
    say(f'  {label}: {n} cells, share gap 2 = {g[2] / n:.3f}, gap 3 = {g[3] / n:.3f}, gap >= 4 = {sum(v for k, v in g.items() if k >= 4) / n:.3f}, mean {sum(r[1] - r[2] for r in rows) / n:.2f}')
    return g
txt = open('/mnt/project-files/d18sieve471/raw/E1_d17_mirror.txt').read() + open('/mnt/project-files/d18sieve471/raw/E1_d17_mirror_ovf.txt').read()
r17 = []
for l in txt.split('\n'):
    w = l.split()
    if w and w[0] == 'CAND': m = int(w[1]); r17.append((m, int(w[2]), tstar(m, 1)))
    if w and w[0] == 'OVF': m = int(w[1]); r17.append((m, tcell(m, 1), tstar(m, 1)))
g17 = deep(r17, "decade-17 mirror, every cell with T_cell >= 118 (471's list)")
deep([r for r in r17 if r[1] >= 126], 'decade-17 mirror, T_cell >= 126')
g18 = deep([(r[0], r[1], r[2]) for r in allrows if r[1] >= 122], 'new decade-18 slices, every cell with T_cell >= 122')
deep([(r[0], r[1], r[2]) for r in allrows if r[1] >= 124], 'new decade-18 slices, every cell with T_cell >= 124')
pooled = g17 + g18; n = sum(pooled.values())
say(f'  pooled deep cells: share gap 2 = {pooled[2] / n:.3f} (380 all-cells baseline 0.386)')
open(os.path.join(RAW, 'E2_summary.txt'), 'w').write('\n'.join(out) + '\n')
