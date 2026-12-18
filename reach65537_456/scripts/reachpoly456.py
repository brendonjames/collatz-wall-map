"""Build 456 P0b: reach counts Reach(n, r, o) mod F_n = 2^n + 1 for even n = 6..26 and r <= 6, every odd-count o, plus the any-mask
count and the 'o = 1 mod 3' masks used by the ghost-cell sieves.  Then: fit, for each (r, o), a polynomial in n through the
largest n values and check it on the rest (exact rational arithmetic).  Writes raw/P0_reachpoly.txt/json."""
import sys, json
from fractions import Fraction
import numpy as np
NS = list(range(6, 27, 2)); RMAX = 6
data = {}
for n in NS:
    F = 2 ** n + 1
    odd = [p % F for e in range(1, n, 2) for p in (2 ** e, F - 2 ** e)]; even = [p % F for e in range(0, n, 2) for p in (2 ** e, F - 2 ** e)]
    R = {(0, 0): np.zeros(F, bool)}; R[(0, 0)][0] = True
    for tot in range(1, RMAX + 1):
        for o in range(tot + 1):
            e = tot - o; src = R[(o - 1, e)] if o > 0 else R[(o, e - 1)]; steps = odd if o > 0 else even
            out = np.zeros(F, bool)
            for s in steps: out |= np.roll(src, s)
            R[(o, e)] = out
        for o in range(tot): R.pop((o, tot - 1 - o), None) if tot - 1 >= 0 and False else None
    d = {}
    for r in range(1, RMAX + 1):
        for o in range(r + 1): d[f'{r}:{o}'] = int(R[(o, r - o)].sum())
        anym = np.zeros(F, bool)
        for o in range(r + 1): anym |= R[(o, r - o)]
        d[f'{r}:any'] = int(anym.sum())
        m3 = np.zeros(F, bool)
        for o in range(r + 1):
            if (r - 2 * o) % 3 == 2: m3 |= R[(o, r - o)]          # (#even - #odd) = -1 mod 3  <=>  1 + sum (-1)^x = 0 mod 3
        d[f'{r}:mod3'] = int(m3.sum())
    data[n] = d; print(n, {k: v for k, v in d.items() if k.startswith(('3:', '4:'))}, flush=True)
    del R
def interp(xs, ys, x):
    tot = Fraction(0)
    for i, (xi, yi) in enumerate(zip(xs, ys)):
        t = Fraction(yi)
        for j, xj in enumerate(xs):
            if j != i: t *= Fraction(x - xj, xi - xj)
        tot += t
    return tot
def coeffs(xs, ys):
    k = len(xs); A = [[Fraction(x) ** p for p in range(k)] for x in xs]; b = [Fraction(y) for y in ys]
    for c in range(k):
        piv = next(r for r in range(c, k) if A[r][c] != 0); A[c], A[piv] = A[piv], A[c]; b[c], b[piv] = b[piv], b[c]
        for r in range(k):
            if r != c and A[r][c] != 0:
                f = A[r][c] / A[c][c]; A[r] = [a - f * cc for a, cc in zip(A[r], A[c])]; b[r] -= f * b[c]
    return [b[i] / A[i][i] for i in range(k)]
fits = {}; lines = []
for key in data[NS[0]]:
    r = int(key.split(':')[0]); deg = r
    xs = NS[-(deg + 1):]; ys = [data[n][key] for n in xs]
    c = coeffs(xs, ys)
    good = [n for n in NS if interp(xs, ys, n) == data[n][key]]
    n0 = min(n for n in NS if all(m in good for m in NS if m >= n))
    checks = [n for n in NS if n >= n0 and n not in xs]
    poly = ' + '.join(f'({str(cc)}) n^{p}' for p, cc in enumerate(c) if cc != 0)
    fits[key] = dict(poly=[str(x) for x in c], valid_from=n0, extra_checks=checks, at16=data[16][key] if 16 in data else None, at8=data[8][key])
    lines.append(f'{key:>7}: degree {deg} polynomial fitted on n = {xs}, agrees for every even n >= {n0} (independent checks at {checks}); 65537: {data[16][key]}, 257: {data[8][key]}; P(n) = {poly}')
open('/mnt/project-files/reach65537_456/raw/P0_reachpoly.txt', 'w').write('\n'.join(lines) + '\n')
json.dump(dict(data={str(k): v for k, v in data.items()}, fits=fits), open('/mnt/project-files/reach65537_456/raw/P0_reachpoly.json', 'w'))
print('\n'.join(lines))
