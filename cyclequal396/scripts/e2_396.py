# Build 396 E2: k laps of a fixed (L, U) lap triple. B_k = |2^(kL) - p^(kU)| = prod_{d | k} Phi_d(2^L, p^U) (homogeneous pieces),
# each piece factored with a time budget; quality q_k, square excess log2(B_k / rad B_k), the lifting rule on B_1's primes,
# and the PROVED floor q_k > log C / (log C + log 2p).
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/radheight364/scripts')
from radlib364 import factor
from sympy import cyclotomic_poly, divisors, Poly, symbols, totient
import mpmath as mp
mp.mp.dps = 30
X = symbols('X')
out = []
def say(s): out.append(s); print(s, flush=True)
def phi_h(d, a, b):
    """homogeneous cyclotomic value b^phi(d) Phi_d(a/b) as an exact integer (sign for d = 1 is a - b)"""
    c = Poly(cyclotomic_poly(d, X), X).all_coeffs()     # highest first
    n = len(c) - 1
    return sum(int(ci) * a ** (n - i) * b ** i for i, ci in enumerate(c))
def vr(n, r):
    v = 0
    while n % r == 0: n //= r; v += 1
    return v
KMAX = int(sys.argv[2]); SECS = int(sys.argv[3])
cases = [('5x+1 cycle 13/17 and B5 4-cycles', 5, 3, 7), ('5x+1 cycle 1', 5, 2, 5), ('B3,2 {7, 9} and 3x+1 rational 19/5', 3, 3, 5),
         ('3x+1 rational 251/13 (near-collision (8, 5))', 3, 5, 8), ('3x-1 cycle 17 / 3x+1 cycle -17', 3, 7, 11)]
for name, p, U, L in cases:
    say(f'== {name}: p = {p}, U = {U}, L = {L}')
    a, b = 2 ** L, p ** U
    B1 = abs(a - b); f1 = factor(B1, 60)
    say(f'   B_1 = {B1} = {f1}')
    for k in range(1, KMAX + 1):
        Bk = abs(a ** k - b ** k); C = max(a ** k, b ** k)
        fk = {}; ok = True; pieces = []
        for d in divisors(k):
            v = abs(phi_h(d, a, b))
            g = factor(v, SECS)
            pieces.append((d, v.bit_length(), g is not None))
            if g is None: ok = False; continue
            for r, e in g.items(): fk[r] = fk.get(r, 0) + e
        prodcheck = 1
        for d in divisors(k): prodcheck *= abs(phi_h(d, a, b))
        assert prodcheck == Bk
        lift = all(vr(Bk, r) == f1[r] + vr(k, r) for r in f1 if r % 2 and r % p) if f1 else True
        floor = mp.log(C) / (mp.log(C) + mp.log(2 * p))
        if ok:
            r = 2 * p
            for q_ in fk: r *= q_
            q = mp.log(C) / mp.log(r)
            sqx = mp.log(mp.mpf(Bk) / (r // (2 * p)), 2)
            say(f'   k = {k:2d}: C bits {C.bit_length()}, q_k = {mp.nstr(q, 8)}, floor {mp.nstr(floor, 6)} [{"ok" if q > floor else "VIOLATED"}], '
                f'log2(B_k/rad B_k) = {mp.nstr(sqx, 5)}, lifting rule on B_1 primes: {lift}, largest exponent {max(fk.values(), default=0)}')
        else:
            say(f'   k = {k:2d}: C bits {C.bit_length()}, some cyclotomic piece unfactored in {SECS}s: {[pc for pc in pieces if not pc[2]]}; lifting rule: {lift}')
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
