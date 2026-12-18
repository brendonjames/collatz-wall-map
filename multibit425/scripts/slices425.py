#!/usr/bin/env python3
"""slices425.py -- E1 stage D: every slice 1 <= h < i < j <= 17 (680 slices).  C = -(1 + 2^h + 2^i + 2^j); solve
2^k = C + 3^a + 3^b + 3^c for all k >= max(6, j + 1) with Build 318's weight-3 lens (twobit318/scripts/lens318.py, imported
unchanged, read-only), plus a direct check of j < k < max(6, j + 1).  All a, b, c >= 0, so both branches are covered.
usage: slices425.py OUT"""
import sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/twobit318/scripts')
import lens318 as L
def tern(n):
    d = []
    while n: d.append(n % 3); n //= 3
    return d
o = open(sys.argv[1], 'w'); T0 = time.time(); allsol = []; nopen = 0; ns = 0
for h in range(1, 18):
    for i in range(h + 1, 18):
        for j in range(i + 1, 18):
            ns += 1; C = -(1 + 2 ** h + 2 ** i + 2 ** j); JMIN = max(6, j + 1)
            small = [k for k in range(j + 1, JMIN) if (lambda d: all(x < 2 for x in d) and sum(d) == 3)(tern(1 + 2 ** h + 2 ** i + 2 ** j + 2 ** k))]
            t = time.time(); Lz = L.Lens(C, 3, JMIN, log=lambda s: None); r = Lz.run(2, 40, 1500)
            nopen += len(r['open'])
            sols = [(h, i, j, k) for k in small] + [(h, i, j, s) for s in r['sols']]
            allsol += sols
            o.write(f"(h, i, j) = ({h:>2}, {i:>2}, {j:>2}): lens k >= {JMIN}: certified {r['cert']}, open {len(r['open'])}, solutions {r['sols']}; direct k < {JMIN}: {small}; {time.time() - t:.2f} s\n"); o.flush()
vals = sorted(1 + sum(2 ** e for e in s[:3]) + 2 ** (s[3] if isinstance(s[3], int) else s[3][0]) for s in allsol)
o.write(f'TOTAL: {ns} slices, open leaves {nopen}, solutions {allsol}\nVALUES: {vals}\n{time.time() - T0:.1f} s\n'); o.close()
print(open(sys.argv[1]).read()[-1500:])
