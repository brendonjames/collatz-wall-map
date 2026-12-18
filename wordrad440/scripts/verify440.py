#!/usr/bin/env python3
"""Build gate for wordrad440. usage: verify440.py"""
import sys, subprocess, os
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; B = f'{PF}/wordrad440'; R = f'{B}/raw'; S = f'{B}/scripts'
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
def run(a): return subprocess.run(a, capture_output=True, text=True, env=env).stdout
p0 = run(['python3', '-I', '-B', f'{S}/p0_440.py'])
ck(p0 == open(f'{R}/P0_splits.txt').read(), 'P0 live rerun reproduces raw/P0_splits.txt')
ck('| 1.2728 | 0.5545' in p0 and '0/36' in p0 and '| 1.2359 | 0.6687' in p0 and '0/40744' in p0, 'P0: rational split triples all below 0.67')
fm = open(f'{R}/E1_mediants.txt').read(); fb = open(f'{R}/E1b_free.txt').read()
ck(' 301994 | 190537 | 9.30647e-8 | 23.886 | 12.3437 |' in fm and 'largest Q_free for L <= 10^40: 12.3437 at L = 301994' in fb, 'E1: floor 12.34 at (301994, 190537)')
ck(' 12079 | 7621 |' in fm and '| 6.6 | 3.56765 |' in fm, 'E1: 97^2 at L = 12079, Q = 3.568')
lv = run(['python3', '-I', '-B', f'{S}/e1b_440.py']); ck(lv == fb, 'E1b live rerun reproduces the gap-only table')
e2 = run(['python3', '-I', '-B', f'{S}/e2_440.py'])
ck(e2 == open(f'{R}/E2_seeds.txt').read() and '1395 seeds' in e2 and 'failures 0' in e2 and "(7, 'd=6', 'v=2')" in e2, 'E2 live: 1,395 seeds, lifting 0 failures, 7^2 on the 251/13 lap')
ct = run(['python3', '-I', '-B', f'{S}/ctrl440.py']); ck('CONTROLS ALL PASS' in ct, 'lethal controls C1-C4')
h = run(['python3', '-I', '-B', f'{PF}/harness294/blindspot_harness.py', '--selftest']); ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = run(['python3', '-I', '-B', f'{PF}/reposync411/scripts/namescan411.py', f'{B}/build440.md']); ck('NAME SCAN CLEAN' in n, 'namescan411 on build440.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
