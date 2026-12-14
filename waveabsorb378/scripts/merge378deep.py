#!/usr/bin/env python3
"""E2 deep tail: mu_r(m, 0) for r up to 26 (chunked), m = 3, 5, 7."""
import sys, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__))
from merge378 import orbit_r
out = open(sys.argv[1], 'w')
for m in (3, 5, 7):
    row = []
    for r in range(20, 27):
        tot = 0; CH = 1 << 22
        for s in range(0, 1 << r, CH):
            y = np.arange(s, min(s + CH, 1 << r), dtype=np.int64)
            a, Ua = orbit_r(y.copy(), m, r); b, Ub = orbit_r(y + 1, m, r)
            tot += int(((a == b) & (Ua == Ub)).sum())
        row.append(tot / (1 << r))
    print('m=%d u=0, r=20..26: %s' % (m, ' '.join('%.5f' % v for v in row)), file=out); out.flush()
