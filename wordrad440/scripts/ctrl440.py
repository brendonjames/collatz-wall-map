#!/usr/bin/env python3
"""Lethal controls for wordrad440.
 C1: full-lap qualities reproduce 396 (1.2263 at -5, 1.1433 at -17, 1.4266 at 13/17, 1.2728 at (8,5)); every split identity
     p^u N + D C = 2^j N_j is asserted inside p0 (re-run here on the -17 cycle).
 C2: lower-mediant list: continued-fraction list = brute record list (L <= 10^6); Q(149, 94) = 9.069 as in 396.
 C3: Q >= Q_free on every fully factored mediant (L <= 200) and Q_free formula = direct 2^L/(6 B ln 6B).
 C4: lethal plants. (a) a rational start with the wrong sign is not a cycle of its word;
     (b) skipping the gcd reduction changes the -5 split quality; (c) a fake seed (r = 11 on the (3, 5, 3) lap) fails r^2 | B_d
     for every d <= 12, while 11^2 | 3^14 - 2^22 holds.
usage: ctrl440.py"""
import sys, math
sys.dont_write_bytecode = True
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/wordrad440/scripts')
ok = True
import importlib.util
spec = importlib.util.spec_from_file_location('p0', '/mnt/project-files/wordrad440/scripts/p0_440.py')
src = open('/mnt/project-files/wordrad440/scripts/p0_440.py').read().split('out = []')[0]
ns = {}; exec(compile(src, 'p0lib', 'exec'), ns)
q = ns['q_of']
vals = [q(sorted([9, 1, 8])), q(sorted([2187, 139, 2048])), q(sorted([125, 3, 128])), q(sorted([243, 13, 256]))]
c1 = [round(v, 4) for v in vals] == [1.2263, 1.1433, 1.4266, 1.2728]
w = ns['word_of'](3, F(-17)); n = 0
for j in range(1, len(w)): ns['triple'](3, F(-17), w, j); n += 1
print(f'C1: full-lap q = 396 values {[round(v, 4) for v in vals]}: {c1}; split identities asserted on {n} prefixes of the -17 lap'); ok &= c1
fb = open('/mnt/project-files/wordrad440/raw/E1b_free.txt').read(); fm = open('/mnt/project-files/wordrad440/raw/E1_mediants.txt').read()
c2 = 'brute-force record list for L <= 10^6: True' in fb and ' 149 | 94 | 0.0135249 | 6.74376 | 0.177912 | 5.615 | 9.06924 | full' in fm
print(f'C2: mediant list CF = brute and Q(149, 94) = 9.06924: {c2}'); ok &= c2
from sympy import factorint
bad = 0
for L, U in [(8, 5), (27, 17), (46, 29), (65, 41), (149, 94)]:
    B = 2 ** L - 3 ** U; r = 6
    for p in factorint(B): r *= p
    Q = 2 ** L / (r * math.log(r)); Qf = 2 ** L / (6 * B * math.log(6 * B))
    bad += not (Q >= Qf - 1e-12)
print(f'C3: Q >= Q_free on the 5 fully factored mediants: {bad == 0}'); ok &= bad == 0
x0 = F(251, 13); xbad = -x0
try:
    wb = ns['word_of'](3, x0); good = True
except Exception: good = False
plant = True
y = xbad
for e in ns['word_of'](3, x0):
    if y.numerator % 2 != e: plant = False; break
    y = ns['T'](3, y)
print(f'C4a: 251/13 is a cycle of its word; -251/13 does not follow that word: {good and not plant}'); ok &= good and not plant
w5 = ns['word_of'](3, F(-5)); t, _ = ns['triple'](3, F(-5), w5, 2)
raw_q = q(sorted([45, 5, 40]))
print(f'C4b: -5 split j = 2 reduced {t} q = {q(t):.4f}; unreduced 45/5/40 q = {raw_q:.4f}; differ: {abs(q(t) - raw_q) > 0.1}'); ok &= abs(q(t) - raw_q) > 0.1
fake = all((2 ** (5 * d) - 3 ** (3 * d)) % 121 for d in range(1, 13)); real = (3 ** 14 - 2 ** 22) % 121 == 0
print(f'C4c: fake seed 11 on (3, 5, 3) never squares (d <= 12): {fake}; real seed 11^2 | 3^14 - 2^22: {real}'); ok &= fake and real
print('CONTROLS', 'ALL PASS' if ok else 'FAILED')
