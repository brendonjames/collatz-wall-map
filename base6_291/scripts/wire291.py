#!/usr/bin/env python3
"""Build 291 wire control + 3^n equidistribution in base 6 (feeds the conditional no-go)."""
import sys, collections, math
sys.path.insert(0, '/mnt/project-files/base6_291/scripts')
from base6_291 import digits, feat1, feat2, lp
out = open('/mnt/project-files/base6_291/raw/CTRL_wire.txt', 'w')
def say(s): print(s); out.write(s + '\n'); out.flush()
say('# wire x -> floor(x/2): block potentials on [16, 2^18)')
for W in (1, 2, 3, 4):
    r2 = set(); r2l = set()
    for y in range(16, 1 << 18):
        z = y >> W
        a, b = feat2(y), feat2(z); d = tuple(b[k] - a[k] for k in range(36))
        r2.add(d); r2l.add(d + (len(digits(z, 6)) - len(digits(y, 6)),))
    e2 = lp(list(r2), 36, [0])[0]; e2l = lp(list(r2l), 37, [0])[0]
    say(f'  W={W}: eps* K2 {e2:+.4f}   K2L {e2l:+.4f}')
say('\n# base-6 pair statistics of 3^n and 2^n interiors, n <= 2000 (chi^2 against uniform, 35 dof)')
for base_n in (2, 3, 5):
    c = collections.Counter(); w = 0
    for n in range(10, 2001, 7):
        d = digits(base_n**n, 6)
        for j in range(3, len(d) - 4): c[(d[j], d[j + 1])] += 1
    T = sum(c.values()); chi = sum((c[(a, b)] - T / 36)**2 / (T / 36) for a in range(6) for b in range(6))
    say(f'  {base_n}^n: {T} pairs, chi^2 = {chi:.1f}')
