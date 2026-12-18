"""Build 528 P0: the r = 6 masked reach mod 2^n + 1 for every even n, with 487's carry machine (reachauto487 imported read-only).
Mask: the seven-bit mod 3 pin for a >= 1 allows o in {2, 5} odd exponents among the 6 free powers (MASK = 36).
Proof pattern (as 487): A(m) obeys a linear recurrence of order K (minimal machine size) from m = 0; a degree-6 polynomial in n
obeys (x - 1)^7; so A(m) - (P(2m) - 1) obeys a recurrence of order K + 7 with leading coefficient 1, and vanishing on K + 7
consecutive m >= m0 forces it to vanish for every m >= m0.
usage: reach6_528.py OUT.txt OUT.json [masks]"""
import sys, json
from fractions import Fraction
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/nafpoly487/scripts')
import reachauto487 as RA
out = []; say = lambda s: (print(s, flush=True), out.append(s))
masks = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [36]
res = {}
def interp(points):
    """exact Lagrange interpolation -> coefficient list (Fractions), degree len(points) - 1"""
    n = len(points); coef = [Fraction(0)] * n
    for i, (xi, yi) in enumerate(points):
        num = [Fraction(1)]; den = Fraction(1)
        for j, (xj, _) in enumerate(points):
            if j == i: continue
            num = [Fraction(0)] + num
            for t in range(len(num) - 1): num[t] -= xj * num[t + 1]
            den *= (xi - xj)
        for t in range(n): coef[t] += yi * num[t] / den
    return coef
P = lambda coef, x: sum(c * x ** e for e, c in enumerate(coef))
for MASK in masks:
    tr, A = RA.build(6, MASK); T, AA, s0 = RA.minimise(tr, A); K = len(T)
    W = K + 7; MM = W + 40
    vals = RA.values(T, AA, s0, MM)
    # find the earliest start n0 (even) from which a degree-6 polynomial fits a window of W consecutive m
    proved = None
    for m0 in range(1, 30):
        pts = [(Fraction(2 * m), Fraction(vals[2 * m] - 1)) for m in range(m0, m0 + 7)]
        coef = interp(pts)
        if all(P(coef, 2 * m) == vals[2 * m] - 1 for m in range(m0, m0 + W)):
            proved = (2 * m0, coef); break
    if proved:
        n0, coef = proved
        den = 1
        for c in coef: den = den * c.denominator // __import__('math').gcd(den, c.denominator)
        ints = [int(c * den) for c in coef]
        say(f'r = 6, mask {MASK} (odd counts {[o for o in range(7) if MASK >> o & 1]}): subset machine {len(tr)} states, minimal K = {K}; window K + 7 = {W}')
        say(f'  PROVED for every even n >= {n0}: R(n) = 1 + ({" + ".join(f"{v}*n^{e}" for e, v in enumerate(ints) if v)}) / {den}')
        say(f'  values: n = 16 -> {vals[16]}, n = 32 -> {vals[32]}; sharp start: n = {n0 - 2} gives {vals[n0 - 2] if n0 > 2 else None} vs polynomial {1 + P(coef, n0 - 2) if n0 > 2 else None}')
        res[MASK] = dict(K=K, n0=n0, num=ints, den=den, v16=vals[16], v32=vals[32], states=len(tr))
    else:
        say(f'r = 6, mask {MASK}: minimal K = {K}; no degree-6 fit over a window of {W} from any start below 60 (not a polynomial yet)')
        res[MASK] = dict(K=K, n0=None, v16=vals[16])
json.dump({str(k): v for k, v in res.items()}, open(sys.argv[2], 'w'), indent=1)
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
