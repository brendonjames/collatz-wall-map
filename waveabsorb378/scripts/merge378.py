#!/usr/bin/env python3
"""Build 378 E2: universal polynomial merges.  For T_m (x/2 even, (m x + 1)/2 odd), the template lemma gives
T^r(2^r n + z) = m^{U_r(z)} n + T^r(z) for every integer z >= 0 and n, where U_r counts odd steps.
So T^r(2^r n + y) == T^r(2^r n + y + d) identically in n  <=>  T^r(y) = T^r(y + d) and U_r(y) = U_r(y + d)
(when y + d >= 2^r the shift n -> n + carry is absorbed in the same identity).  Measure = fraction of y mod 2^r.
usage: merge378.py OUTFILE"""
import sys
import numpy as np

def orbit_r(z, m, r):
    U = np.zeros_like(z)
    for _ in range(r):
        odd = (z & 1) == 1
        U += odd
        z = np.where(odd, (m * z + 1) >> 1, z >> 1)
    return z, U

def main(fn):
    out = open(fn, 'w'); P = lambda *a: print(*a, file=out)
    P('# E2 universal merges T^r(2^r n + y + m^u) = T^r(2^r n + y): measure mu_r(m, u) = fraction of y mod 2^r')
    P('# (nested: a merge at depth r persists at every deeper r, so mu_r is nondecreasing)')
    res = {}
    for m in (3, 5, 7):
        for u in range(5):
            d = m ** u; row = []
            for r in range(1, 21):
                y = np.arange(1 << r, dtype=np.int64)
                a, Ua = orbit_r(y.copy(), m, r)
                b, Ub = orbit_r(y + d, m, r)
                # correct for y + d >= 2^r: T^r(y + d) is evaluated on the actual integer; identity in n needs equal U
                ok = (a == b) & (Ua == Ub)
                row.append(ok.mean())
            res[(m, u)] = row
            P('m=%d u=%d (d=%d): ' % (m, u, d) + ' '.join('%.4f' % v for v in row))
    P('')
    P('# value-merge without the slope condition (T^r(y) = T^r(y+d) only), for comparison at r = 20')
    for m in (3, 5, 7):
        for u in range(5):
            d = m ** u; r = 20
            y = np.arange(1 << r, dtype=np.int64)
            a, Ua = orbit_r(y.copy(), m, r); b, Ub = orbit_r(y + d, m, r)
            P('m=%d u=%d: value-merge %.4f, with equal slope %.4f, value-merge but unequal slope %d' %
              (m, u, (a == b).mean(), ((a == b) & (Ua == Ub)).mean(), int(((a == b) & (Ua != Ub)).sum())))
    P('')
    P('# smallest examples (y mod 2^r, r) per (m, u): first depth at which some class merges, and the classes there')
    for m in (3, 5, 7):
        for u in range(3):
            d = m ** u
            for r in range(1, 21):
                y = np.arange(1 << r, dtype=np.int64)
                a, Ua = orbit_r(y.copy(), m, r); b, Ub = orbit_r(y + d, m, r)
                ok = np.nonzero((a == b) & (Ua == Ub))[0]
                if len(ok):
                    ex = []
                    for y0 in ok[:4]:
                        A, UA = orbit_r(np.array([y0]), m, r)
                        ex.append('T^%d(%dn+%d) = T^%d(%dn+%d) = %dn+%d' % (r, 1 << r, y0, r, 1 << r, y0 + d, m ** int(UA[0]), int(A[0])))
                    P('m=%d u=%d first at r=%d (%d classes): %s' % (m, u, r, len(ok), '; '.join(ex)))
                    break
    out.close()

if __name__ == '__main__':
    main(sys.argv[1])
