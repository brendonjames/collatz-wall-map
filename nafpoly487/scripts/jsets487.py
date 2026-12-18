#!/usr/bin/env python3
"""jsets487.py -- reach sets at clock 64 for three powers 2^x (x mod 64) with exactly one odd x:
mod 641, mod 6700417 alone, and jointly with 65537 (J2 mod 65537*641, J3 mod (2^16+1)(2^32+1)).  Writes J3 residues.
usage: jsets487.py OUT_TXT J3_FILE"""
import sys, itertools
sys.dont_write_bytecode = True
N3 = 65537 * 641 * 6700417; assert N3 == (2 ** 16 + 1) * (2 ** 32 + 1) and pow(2, 64, N3) == 1
from sympy import n_order
J3 = set()
for t in itertools.combinations_with_replacement(range(64), 3):
    if sum(x & 1 for x in t) == 1: J3.add(sum(pow(2, x, N3) for x in t) % N3)
o = open(sys.argv[1], 'w')
def w(x): o.write(x + '\n'); print(x)
w(f'multisets of 3 exponents mod 64 with exactly one odd: {32 * 33 * 32 // 2}; distinct residues mod N3 = (2^16+1)(2^32+1): {len(J3)}')
for p in (65537, 641, 6700417):
    s = {v % p for v in J3}; w(f'prime {p}: 2-clock {n_order(2, p)}, 3-clock {n_order(3, p)}; three-term one-odd reach {len(s)} of {p} = {len(s) / p:.6f}')
M2 = 65537 * 641; s2 = {v % M2 for v in J3}
w(f'joint 65537*641: {len(s2)} of {M2} = {len(s2) / M2:.3e}; cut versus 65537 alone = {(1761 / 65537) / (len(s2) / M2):.1f}x')
w(f'joint 65537*641*6700417: {len(J3)} of {N3} = {len(J3) / N3:.3e}; cut versus 65537 alone = {(1761 / 65537) / (len(J3) / N3):.3e}x')
open(sys.argv[2], 'w').write('\n'.join(map(str, sorted(J3))) + '\n')
