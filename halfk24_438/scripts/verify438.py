#!/usr/bin/env python3
"""Build gate for halfk24_438. usage: verify438.py"""
import sys, subprocess, os
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; B = f'{PF}/halfk24_438'; R = f'{B}/raw'; S = f'{B}/scripts'
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
def run(a): return subprocess.run(a, capture_output=True, text=True, env=env).stdout
os.makedirs('/tmp/h438', exist_ok=True)
for src, out in (('count438.c', 'count'), ('k23_438.c', 'k23')):
    subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'/tmp/h438/{out}', f'{S}/{src}'], check=True)
p0 = run(['python3', '-I', '-B', f'{S}/p0_438.py'])
ck(p0 == open(f'{R}/P0_cores.txt').read() and 'B + T(core) identity: True' in p0 and 'below the saddle line T = 11.949 K: 34 of 34' in p0,
   'P0 live: 34/34 champions reproduced and below 11.949 K')
tr = run(['python3', '-I', '-B', f'{S}/transfer438.py', '10', '46'])
ck('A(10): births of weight 11: 87496 (27 distinct cell states)  P = 1.479882' in tr and 'C(1/2) = 1.55104520' in tr, 'E1a live: transfer P(10) = 1.479882, C(1/2) = c_open')
st = open(f'{R}/E1_transfer.txt').read()
ck('A(13): births of weight 14: 2361434 (34 distinct cell states)  P = 1.481228' in st, 'E1a stored: P(13) = 1.481228, 34 birth states')
fz = open(f'{R}/E1_frozen.txt').read()
ck('cross-check vs 388\'s class counts (m <= 60, w <= 18): 687 of 687' in fz and "nodes(w) for w = 1..10, 12, 14, 16, 18: True" in fz, 'E1b: N[m][w] = 387 nodes and 388 classes')
ck('[36,150] slope 0.0877 (1/slope 11.40) rho = 1/256: measured 0.61439  rho^slope 0.61482' in fz, 'E1b: frozen edge = rho^(frontier slope)')
k = open(f'{R}/E2_K23_partial.txt').read()
ck('completed 922 stem_tasks 70 stem_completed 70' in k and 'w 23 ints 13447555541 nodes 40342420620 Hcell 258' in k, 'E2a: K = 23 partial certificate, best 258')
sys.path.insert(0, f'{PF}/pastfuture385/scripts'); from pastfuture385 import T_cell
x = sum(1 << b for b in [0, 2, 4, 5, 24, 37, 61, 70, 75, 90, 93, 106, 115, 121, 126, 159, 164, 179, 201, 211, 215, 221, 252])
ck(T_cell(x) == 258 and bin(x).count('1') == 23, 'E2a: the weight-23 witness re-walked: T = 258')
an = open(f'{R}/E2_analysis.txt').read()
ck(' 16384 | 11.315 | 1702 | 11.608 | 1724 | 22/22' in an and '132 of 132' in an, 'E2b: lookahead table and witness re-check')
ct = run(['python3', '-I', '-B', f'{S}/ctrl438.py', '/tmp/h438/count', '/tmp/h438/k23']); ck('CONTROLS ALL PASS' in ct, 'lethal controls C1-C4')
h = run(['python3', '-I', '-B', f'{PF}/harness294/blindspot_harness.py', '--selftest']); ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = run(['python3', '-I', '-B', f'{PF}/reposync411/scripts/namescan411.py', f'{B}/build438.md']); ck('NAME SCAN CLEAN' in n, 'namescan411 on build438.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
