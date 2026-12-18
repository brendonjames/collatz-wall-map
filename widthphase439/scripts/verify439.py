#!/usr/bin/env python3
"""Build gate for widthphase439. usage: verify439.py"""
import sys, subprocess, os
sys.dont_write_bytecode = True
from fractions import Fraction as F
PF = '/mnt/project-files'; B = f'{PF}/widthphase439'; R = f'{B}/raw'; S = f'{B}/scripts'
sys.path.insert(0, S); from tube439 import counts
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
def run(a): return subprocess.run(a, capture_output=True, text=True, env=env).stdout
p0 = run(['python3', '-I', '-B', f'{S}/p0_439.py'])
ck(p0 == open(f'{R}/P0_patterns.txt').read() and '201 of 201 agree' in p0 and '55 decimals): True' in p0, 'P0 live: pattern formula, ratio = 62/27 - (2/9) S_101')
e1 = open(f'{R}/E1_widths.txt').read()
ck(' 13/27 | 40 | 5736961 | 8407924 |' in e1 and ' 35/81 | 40 | 571388 | 788673 |' in e1 and ' 12/25 | 40 | 5736961 | 5736961 |' in e1, 'E1: resonant 13/27, 35/81 vs generic 12/25')
ck(e1.count('prediction = engine S_closed: True') == 7, 'E1: resonance law exact at 7 widths')
ck("w = 1/2: (3w-1)/2 = 0.2500 <= 1/3;  first-'11' words found up to n = 14: 0" in e1 and "w = 0.55: (3w-1)/2 = 0.3250 <= 1/3;  first-'11' words found up to n = 14: 538" in e1, 'E1: no-11 edge at w = 1/2')
a = counts(3, 2, F(12, 25), False, 40)[0]; b = counts(3, 2, F(13, 27), False, 40)[0]
ck(a == b, 'E1 live: 12/25 and 13/27 share the open counts at every n <= 40')
s3 = counts(3, 2, F(1, 3), False, 30)[0]; c3 = counts(3, 2, F(1, 3), True, 30)[0]
ck(all(x == 1 for x in s3) and c3 == list(range(1, 32)), 'E1 live: w = 1/3 open = 1 word, closed = n + 1')
e2 = open(f'{R}/E2_ratios.txt').read()
ck(' 5/3 | 16 | 8396264 | 8396264 |' in e2 and ' 5/4 | 16 | 8159220 | 13445958 |' in e2, 'E2: 5/3 closed = open; 5/4 resonant')
ct = run(['python3', '-I', '-B', f'{S}/ctrl439.py']); ck('CONTROLS ALL PASS' in ct, 'lethal controls C1-C4')
h = run(['python3', '-I', '-B', f'{PF}/harness294/blindspot_harness.py', '--selftest']); ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = run(['python3', '-I', '-B', f'{PF}/reposync411/scripts/namescan411.py', f'{B}/build439.md']); ck('NAME SCAN CLEAN' in n, 'namescan411 on build439.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
