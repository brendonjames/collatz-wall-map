#!/usr/bin/env python3
"""E2: fixed-j slices.  For each j in J, solve 2^k = -(1 + 2^j) + 3^a + 3^b + 3^c for all k >= max(6, j + 1) with Build 318's
weight-3 lens (twobit318/scripts/lens318.py, unchanged, imported), plus a direct check of every k < 6.
usage: slices359.py j1 j2 ... [--plant E] """
import sys, time
sys.path.insert(0, '/mnt/project-files/twobit318/scripts')
import lens318 as L
def tern(n):
    d = []
    while n: d.append(n % 3); n //= 3
    return d
args = sys.argv[1:]
for j in map(int, args):
    C = -(1 + 2 ** j); JMIN = max(6, j + 1)
    small = [k for k in range(j + 1, JMIN) if (lambda d: all(x < 2 for x in d) and sum(d) == 3)(tern(1 + 2 ** j + 2 ** k))]
    t = time.time(); Lz = L.Lens(C, 3, JMIN, log=lambda s: print('    ', s, flush=True)); r = Lz.run(2, 40, 1500)
    print(f"j={j:>2}: lens k >= {JMIN}: leaves certified {r['cert']}, open {len(r['open'])}, solutions {r['sols']}; direct k < {JMIN}: {small}; {time.time() - t:.1f} s", flush=True)
