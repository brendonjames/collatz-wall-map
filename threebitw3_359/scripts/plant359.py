#!/usr/bin/env python3
"""Planted controls for jbound359: pick a < b < c odd, j >= 18 and m = k - j >= 2 even, set E = 3^a + 3^b + 3^c - 2^j - 2^k,
so that E + 2^j + 2^k = 3^a + 3^b + 3^c holds exactly with j >= 18.  The planted cell (a mod 2^16, b mod 2^16) must survive,
with the planted (j, m) residues among its joint pairs."""
import subprocess, sys
PL = [(5, 41, 97, 26, 70), (13, 29, 100001, 34, 400), (1, 3, 70001, 18, 20), (65537 * 2 + 1, 7, 9, 40, 1000)]
for a, b, c, j, k in PL:
    E = 3 ** a + 3 ** b + 3 ** c - 2 ** j - 2 ** k
    assert E + 2 ** j + 2 ** k == 3 ** a + 3 ** b + 3 ** c
    args = [str(E % (1 << 18))] + [str(E % p) for p in (5, 17, 41, 193, 257, 59393, 65537)] + [str(a % 65536), str(b % 65536)]
    out = subprocess.run(['/tmp/jb359'] + args, capture_output=True, text=True, env={'OMP_NUM_THREADS': '3'}).stdout
    last = [l for l in out.splitlines() if 'planted cell' in l or 'stage-1' in l or 'BUG' in l]
    print(f"plant (a, b, c, j, k) = ({a}, {b}, {c}, {j}, {k}): j mod 13920 = {j % 13920}, m mod 13920 = {(k - j) % 13920}")
    for l in last: print("   ", l)
