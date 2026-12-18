# Build 471 E2 summary: resolve every decade-18 slice candidate/overflow exactly (T* and T_cell, both tubes) -> certified lower bounds.
# usage: e2sum_471.py OUT
import sys, glob, re
sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0])
from tstar471 import tstar, tcell
R = 'd18sieve471/raw/'; out = []
def say(s): out.append(s); print(s, flush=True)
bestc = (-1, 0, 0); bests = (-1, 0, 0)
for f in sorted(glob.glob(R + 'E2_s*_m?.txt')):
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
    c = max(rows, key=lambda r: (r[1], -r[0])) if rows else None; t = max(rows, key=lambda r: (r[2], -r[0])) if rows else None
    say(f'slice [{s}e15, {int(s) + 1}e15) {"mirror" if mir else "lower "}: engine Tmax {h[8]}, overflow {h[10]}, cands+ovf {len(rows)}, wall {wall} s; '
        f'best T_cell {c[1] if c else "-"} (m {c[0] if c else "-"}), best T* {t[2] if t else "-"} (m {t[0] if t else "-"}); T* exact in slice: {bool(t) and t[2] >= 114}')
    if c and c[1] > bestc[0]: bestc = (c[1], c[0], mir)
    if t and t[2] > bests[0]: bests = (t[2], t[0], mir)
say(f'decade-18 lower bounds: T_cell >= {bestc[0]} (m {bestc[1]}, mir {bestc[2]}), T* >= {bests[0]} (m {bests[1]}, mir {bests[2]})')
open(R + 'E2_summary.txt', 'w').write('\n'.join(out) + '\n')
