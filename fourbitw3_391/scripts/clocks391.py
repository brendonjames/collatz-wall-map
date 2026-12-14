#!/usr/bin/env python3
"""clocks391.py -- primes whose 3-clock divides 2^T AND whose 2-clock is small (<= NMAX), found exactly:
p | gcd(2^n - 1, 3^(2^T) - 1) for some n <= NMAX.  usage: clocks391.py T NMAX"""
import sys
sys.dont_write_bytecode = True
from math import gcd
from sympy import factorint, n_order
T, NMAX = int(sys.argv[1]), int(sys.argv[2])
B = 3 ** (2 ** T) - 1
found = {}
for n in range(1, NMAX + 1):
    g = gcd(2 ** n - 1, B)
    if g > 1:
        for p in factorint(g):
            if p not in found and p > 3:
                found[p] = (n_order(2, p), n_order(3, p))
for p in sorted(found):
    o2, o3 = found[p]
    print(f'p {p} ord2 {o2} ord3 {o3} = 2^{o3.bit_length() - 1}  ord2^3/p {o2 ** 3 / p:.4g}')
