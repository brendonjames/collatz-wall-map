"""P0 leaf-share audit (Build 408): exact node counts per weight level w = 0..K of the K = 10, 11, 12 census cones (from the census
outputs), the share of the top level w = K, and how the top level splits into walk-entry nodes (one per costly child of a
weight-(K-1) node) and fast-forward walk steps."""
import re, sys
from fractions import Fraction as F
files = {10: '/tmp/w408/r_10.txt', 11: '/tmp/w408/k11_408.txt', 12: __import__('glob').glob('/mnt/project-files/*jump345')[0] + '/raw/E1_K12_merged.txt'}
out = []
def say(s): print(s); out.append(s)
for K, f in files.items():
    W = {}; ff = lw = None
    for line in open(f):
        if line.startswith('W '): p = line.split(); W[int(p[1])] = int(p[2])
        m = re.search(r'ffnodes (\d+) \(low walks (\d+), big walks (\d+)\)', line)
        if m: ff, lw, bw = map(int, m.groups())
    tot = sum(W.values())
    say(f'K = {K}: total nodes {tot:,}')
    for w in range(K + 1):
        say(f'   level w={w:2d}: {W[w]:>18,}  share {float(F(W[w], tot)) * 100:9.5f}%  ratio to level below {W[w] / W[w-1] if w and W[w-1] else float("nan"):8.3f}')
    say(f'   top level w=K share: {W[K] * 100 / tot:.4f}%   top two levels: {(W[K] + W[K-1]) * 100 / tot:.4f}%')
    if ff is not None:
        entries = W[K] - ff
        say(f'   top level split: walk steps {ff:,} ({ff * 100 / tot:.3f}% of all nodes), walk-entry nodes {entries:,} ({entries * 100 / tot:.3f}%), walks launched {lw + bw:,} (big {bw:,}); mean walk length {ff / (lw + bw):.2f}')
        say(f'   walk entries per weight-(K-1) node: {entries / W[K-1]:.4f}')
open('/mnt/project-files/lineage408/raw/P0_leafshare.txt', 'w').write('\n'.join(out) + '\n')
