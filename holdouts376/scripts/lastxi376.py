#!/usr/bin/env python3
"""Last-survivor xi to all trusted digits: runs lastxi330 with many digits and keeps the common prefix of xi_L and xi_R
(the two window ends), minus one guard digit. usage: lastxi376.py <log> <A> [D]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lastxi330 import run
D = int(sys.argv[3]) if len(sys.argv) > 3 else 4000
for o in run(sys.argv[1], 9, 3, int(sys.argv[2]), D):
    a = o.split('xi_L=')[1].split()[0]; b = o.split('xi_R=')[1].split()[0]
    k = 0
    while k < len(a) and a[k] == b[k]: k += 1
    nd = k - a.index('.') - 2
    print(o.split()[0], 'trusted_digits', nd, 'xi', a[:a.index('.') + 1 + nd])
