"""Build 317 E1.2: exact last-survivor interval of a record cell and the trajectory anatomy of frac(x_t).
usage: anatomy317.py LASTFILE   (output of the tube engine: 'LAST t=T Lhex jL Rhex jR' lines; B_{3,2}: p=9, q=8)"""
import sys
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 60
p, q, a = 9, 8, 4
def endpoint_x(hexX, j):            # x_T = X0 * p^(j-1) / q^j  (j >= 0; j = 0 is a cut born at T: X0 / p)
    X = int(hexX, 16); return F(X * p ** j, p * q ** j)
lines = [l.split() for l in open(sys.argv[1]) if l.startswith('LAST')]
T = int(lines[0][1][2:])
pieces = [(endpoint_x(l[2], int(l[3])), endpoint_x(l[4], int(l[5]))) for l in lines]
print(f'last surviving pieces at t = {T} (extinct at t = {T + 1}): {len(pieces)}')
for xL, xR in pieces:
    # xi = q * x_T * (q/p)^T
    sc = F(q ** (T + 1), p ** T)
    xiL, xiR = xL * sc, xR * sc
    print('  xi in [', mp.nstr(mp.mpf(xiL.numerator) / xiL.denominator, 40), ',', mp.nstr(mp.mpf(xiR.numerator) / xiR.denominator, 40), ']')
    print('  width at t = 0:', mp.nstr(mp.mpf((xiR - xiL).numerator) / (xiR - xiL).denominator, 5), '  width at t = T:', float(xR - xL))
xL = pieces[0][0]
xi = xL * F(q ** (T + 1), p ** T)
# trajectory: frac(x_t) for t <= T. Truncate xi to P = 3T + 96 binary places (error in x_t <= (9/8)^t 2^-P / 8 < 2^-90),
# then x_t = N 9^t / 2^(P + 3t + 3) has a power-of-two denominator: frac is a bit mask, each step one multiply by 9.
P = 3 * T + 96
N = (xi.numerator << P) // xi.denominator
fr = []
for t in range(T + 1):
    sh = P + 3 * t + 3
    r = N & ((1 << sh) - 1)
    fr.append((r >> (sh - 40)) / 2 ** 40)
    N *= 9
fr_ok = sum(1 for f in fr if f <= 4 / 9 or f >= 5 / 9)
print(f'trajectory of the left endpoint: {T + 1} steps, {fr_ok} outside the open gap (4/9, 5/9) (closed-endpoint semantics: it may touch the gap edge)')
bins = [0] * 9
for f in fr: bins[min(8, int(f * 9))] += 1
print('  ninths histogram of frac(x_t):', bins, ' (bin 4 is the gap)')
near0 = sum(1 for f in fr if f < 0.05); near1 = sum(1 for f in fr if f > 0.95)
print(f'  frac < 0.05: {near0} ({near0 / len(fr):.4f});  frac > 0.95: {near1} ({near1 / len(fr):.4f});  uniform-on-survivor-set baseline 0.05/(8/9) = {0.05 / (8 / 9):.4f} each')
def longest(cond):
    best = cur = 0
    for f in fr:
        cur = cur + 1 if cond(f) else 0; best = max(best, cur)
    return best
print('  longest run with frac < 0.05:', longest(lambda f: f < 0.05), ' with frac > 0.95:', longest(lambda f: f > 0.95),
      ' within 1/9 of 0 or 1:', longest(lambda f: f < 1 / 9 or f > 8 / 9))
# low/high halves balance (L vs L' analogue: below the gap vs above it)
lo = sum(1 for f in fr if f <= 4 / 9); hi = sum(1 for f in fr if f >= 5 / 9)
print(f'  below the gap: {lo}, above the gap: {hi}  (ratio {lo / max(1, hi):.4f})')
# expansions of xi
x = mp.mpf(xi.numerator) / xi.denominator
print('  xi =', mp.nstr(x, 40))
cf = []; y = xi
for _ in range(20):
    a0 = y.numerator // y.denominator; cf.append(a0); y = y - a0
    if y == 0: break
    y = 1 / y
print('  continued fraction (first 20):', cf)
d9 = []; y = xi - int(xi)
for _ in range(30): y *= 9; d9.append(int(y)); y -= int(y)
print('  base-9 fraction digits (30):', ''.join(map(str, d9)))
b2 = []; y = xi - int(xi)
for _ in range(60): y *= 2; b2.append(int(y)); y -= int(y)
print('  binary fraction digits (60):', ''.join(map(str, b2)), ' integer part', int(xi), '=', bin(int(xi)))
