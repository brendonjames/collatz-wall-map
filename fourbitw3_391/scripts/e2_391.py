#!/usr/bin/env python3
"""e2_391.py -- three-bit weight 4: 2^i + 2^j + 2^k = 3^a + 3^b + 3^c + 3^d.
Pinned slices through Build 318's lens (w = 4): C = -(2^i + 2^j), 2^k = C + four powers of 3, all k >= max(6, j + 1),
plus direct small k.  Runs the (1, 2) slice the brief names, and every (i, j) with i <= 2 < j <= JMAX as a probe.
usage: e2_391.py OUT JMAX"""
import sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/twobit318/scripts')
import lens318 as L
def tern(n):
    d = []
    while n: d.append(n % 3); n //= 3
    return d
o = open(sys.argv[1], 'w'); JMAX = int(sys.argv[2])
def w(x): o.write(x + '\n'); o.flush(); print(x, flush=True)
pairs = [(1, 2)] + [(i, j) for i in (1, 2) for j in range(3, JMAX + 1)]
for i, j in pairs:
    C = -(2 ** i + 2 ** j); JMIN = max(6, j + 1)
    small = [k for k in range(j + 1, JMIN) if (lambda d: all(x < 2 for x in d) and sum(d) == 4)(tern(2 ** i + 2 ** j + 2 ** k))]
    t = time.time()
    try:
        Lz = L.Lens(C, 4, JMIN, log=lambda s: None); r = Lz.run(2, 40, 3000)
        w(f"(i, j) = ({i}, {j}): lens w = 4, k >= {JMIN}: certified {r['cert']}, open {len(r['open'])}, solutions {r['sols']}; direct k < {JMIN}: {small}; {time.time() - t:.1f} s")
    except Exception as e:
        w(f"(i, j) = ({i}, {j}): lens raised {type(e).__name__}: {e}")
o.close()
